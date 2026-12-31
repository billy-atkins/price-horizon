"""Select the applicable readings for each audit family and size complete target assignments."""
from collections import defaultdict, deque
import itertools
from functools import lru_cache
from pathlib import PurePosixPath
import posixpath
import re
from urllib.parse import unquote, urlsplit

import audit_selection
import design_evidence
import spec_checks
import search
import reading

# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Classification of Reading Checks
MATCH = "candidate-equivalence"
OWNER = "rule-ownership"
ADDITION = "citation-addition"
SUPPORT = "Supporting documentation"

# Only questions the existing discovery methods actually establish. The larger
# inventory also describes questions for which discovery supplies no target yet.
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Classification of Reading Checks
LOCAL = {
    "Ordinals and counts": ("count-usage", "directional-reference"),
    "Markup": ("literal-markup", "italic-stress", "lead-in-case"),
    "Finished style": ("drafting-residue", "stated-reason"),
    "Glossary terms": ("term-usage", "abbreviation-usage"),
    "Agent agnostic": ("agent-dependency",),
    "Feedback received": ("feedback-place-cites-the-instruction", "feedback-citation-order", "feedback-restatement"),
    "Scenario coverage": ("scenario-presence", "scenario-agreement"),
}


def rows(text, title, key, level=3):
    table = spec_checks.first_table(text, title, key, level)
    if not table:
        raise ValueError("Missing reading table " + title)
    fields, values = table
    result = {}
    for cells in values:
        record = dict(zip(fields, cells, strict=True))
        name = record[key]
        if not name or name in result:
            raise ValueError("Missing or duplicate " + key + " in " + title)
        result[name] = record
    return result


def citations(record, *fields):
    for field in fields:
        for match in spec_checks.CITATION.finditer(record[field]):
            yield match.group(1)


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check
class Connections:
    """Index references by source and destination before expanding annotations. Uncertainty retains the work."""

    def __init__(self, texts, inventory):
        self.texts = texts
        self.complete = inventory.get("completeness") == "complete"
        self.by_file = defaultdict(lambda: defaultdict(list))
        for host, first, last, target in inventory.get("edges", ()):
            path = target.split(" § ")[0].split(" [")[0]
            self.by_file[host][path].append((first, last, target))
        self.links = lru_cache(maxsize=None)(self.links)
        self.annotation = lru_cache(maxsize=None)(self.annotation)

    def annotation(self, host, line):
        return self.texts.place(self.texts.annotated(f"{host}:{line}"))[1]

    def links(self, host):
        from markdown_it import MarkdownIt
        for_host = []
        body = "\n".join(self.texts.lines(host))
        for token in MarkdownIt("commonmark").enable("table").parse(body):
            if not token.map:
                continue
            for child in token.children or ():
                if child.type != "link_open":
                    continue
                try:
                    url = urlsplit(child.attrGet("href"))
                except ValueError:
                    return None
                if url.scheme or url.netloc:
                    continue
                target = unquote(url.path)
                path = posixpath.join(posixpath.dirname(host), target) if target else host
                for_host.append((posixpath.normpath(path).lstrip("/"), range(token.map[0]+1, token.map[1]+1)))
        return for_host

    def references(self, host, lines, destination):
        paths = self.by_file.get(host, {})
        for path in (destination, *(str(p) + "/" for p in PurePosixPath(destination).parents)):
            for first, last, name in paths.get(path, ()):
                if not lines.isdisjoint(range(first, last + 1)):
                    yield first, name
                elif not host.endswith(".md"):
                    extent = self.annotation(host, first)
                    if extent is None or not lines.isdisjoint(extent):
                        yield first, name

    def possible(self, source, destination):
        host, lines = self.texts.place(source)
        path, target = self.texts.place(destination)
        if not self.complete or not host or not path or not lines or not target:
            return True
        if any(self.references(host, lines, path)):
            return True
        if host.endswith(".md"):
            links = self.links(host)
            if links is None or any(p == path and not lines.isdisjoint(span) for p, span in links):
                return True
        body = self.texts.lines(host)
        for n in lines:
            if not 0 < n <= len(body):
                return True
            line = body[n-1]
            if path in line or (host == path and " § " in destination and destination.split(" § ")[-1] in line):
                return True
            if host != path and PurePosixPath(path).name in line:
                if not (host.endswith("/index.md") and line.lstrip().startswith("|")):
                    return True
        return False

    def connected(self, a, b):
        return self.possible(a, b) or self.possible(b, a)


def inventory(root):
    engine = search.search_of(root, verify_contents=True)
    try:
        result = engine.cited_sections()
        edges = []
        for item in result.places:
            match = search.PLACE.fullmatch(str(item))
            if not match or not match["target"]:
                return {}
            host = match["cited"].split(" § ")[0].split(" [")[0]
            edges.append((host, int(match["line"] or match["first"]),
                          int(match["line"] or match["last"]), match["target"]))
        return dict(edges=edges, completeness=result.completeness)
    finally:
        if hasattr(engine, "close"):
            engine.close()


def supporting(path, body):
    return (path.startswith("tests/spec-of-record/") and path.endswith(".md")
            and "/fixtures/" not in path and not path.endswith("/index.md")
            and not re.search(r"(?im)^\s*(?:```|~~~|@(?:pytest|canon-spec)|def |class |"
                              r"\*\*(?:Records|Construct|Fixture|Holds|Workflow):|"
                              r"#+\s+(?:Workflow|Semantic Checks|Script Checks|Fixtures)\b)", body))


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Classification of Reading Checks
class Families:
    def __init__(self, run, body, selected=None, references=None):
        self.run = run
        self.texts = run.texts
        self.checks = rows(body, "Classification of Reading Checks", "Check ID")
        self.families = rows(body, "Semantic Families", "Semantic Family")
        self.readings = rows(body, "Reading a Check", "Check ID")
        self.documents = rows(body, "Reading the Files of the Tests", "Material", 4)
        self.selected = selected
        self.references = references
        self.connections = None
        self.ids = defaultdict(list)
        self.identity = audit_selection.evidence_digest(body)
        groups = {}
        for slug, row in self.checks.items():
            family = row["Semantic Family"]
            group = row["Class"].rsplit(".", 1)[0]
            if not self.families.get(family, {}).get("Description") or groups.setdefault(family, group) != group:
                raise ValueError("Missing or incompatible semantic family " + family)
            chain = {slug}
            previous = row["Requires"]
            while previous:
                if previous not in self.checks or previous in chain:
                    raise ValueError("Missing or cyclic prerequisite for " + slug)
                chain.add(previous)
                previous = self.checks[previous]["Requires"]
            if selected is None or slug in selected:
                self.ids[row["Audit"]].append(slug)
        self.routes = run.data.setdefault("routes", {})
        self.parents = run.data.setdefault("parent questions", {})
        self.bind()

    def bind(self):
        for key, route in self.routes.items():
            if key in self.run.data["judgments"]:
                label = self.run.data["judgments"][key][0]
                self.run.held[label] = self.run.held[route[3]]

    # @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Classification of Reading Checks
    def applicable(self, method, unit, place):
        if place and place.startswith((audit_selection.REPLACED, audit_selection.EARLIER)):
            if method == "Principles held" and place.startswith(audit_selection.REPLACED):
                return ["change-revised-whole", "case-decided-whole"]
            return []
        if method == audit_selection.RULE_LIVES:
            if not place:
                return ["rule-placement", "local-duplication", "citation-needed", "one-case"]
            if self.connections is None:
                source = self.references if self.references is not None else inventory(self.run.root)
                self.connections = Connections(self.texts, source)
            return [MATCH, OWNER] + ([ADDITION] if self.connections.connected(unit, place) else [])
        if method == audit_selection.HOME_HOLDS:
            return ["citation-support"]
        if method == audit_selection.INDEX_DESCRIPTIONS:
            return ["index-accuracy"]
        if method == audit_selection.SUMMARIES:
            return ["overview-accuracy"]
        if method == "Placement":
            return ["authoring-skill-terms" if place == search.STACK_TERMS else "directory-placement"]
        if method == "Principles held":
            return [i for i in self.ids[method] if self.checks[i]["Class"].startswith("1.")]
        if method == audit_selection.CONSTRUCT_READING:
            return ["construct-selection"]
        if method == audit_selection.SKILL_FORM:
            if place == audit_selection.READERS:
                return ["fixture-use"]
            if " [Fixture: " in unit:
                return ["fixture-description"]
            if ".py" in unit:
                if unit.startswith("tests/"):
                    return ["script-wording", "test-behavior", "test-runner", "test-isolation"]
                return ["script-wording", "script-follows-the-canon"]
            return []
        if method == "Counterpart currency":
            return ["listed-counterpart"] if place else ["unlisted-counterpart"]
        if method == "Diagram currency":
            return ["diagram-host" if design_evidence.unit_file(unit) == design_evidence.unit_file(place or "") else "diagram-accuracy"]
        return LOCAL.get(method, ())

    def distribute(self, keys):
        data = self.run.data
        for old in self.routes.keys() - data["judgments"].keys():
            del self.routes[old], self.parents[old]
        for key in list(keys):
            if key in self.routes:
                continue
            method, unit, place = data["judgments"][key]
            groups = defaultdict(list)
            for slug in self.applicable(method, unit, place):
                if slug not in self.ids[method]:
                    raise ValueError("Missing reading for " + slug)
                check = self.checks[slug]
                if check["Requires"] and (check["Requires"] != MATCH or MATCH not in self.ids[method]):
                    raise ValueError("Unresolved prerequisite for " + slug)
                group = check["Class"].rsplit(".", 1)[0]
                groups[group, check["Semantic Family"], check["Requires"]].append(slug)
            if not groups:
                groups["2.1" if place else "1", "complete-method-" + method, ""] = []
            jobs = []
            for (group, family, requires), slugs in groups.items():
                # A controlled comparison keeps the original obligations. In a regular
                # audit compatible checks share evidence but retain separate answers.
                questions = [[slug] for slug in slugs] if self.selected is None and slugs else [slugs]
                for question in questions:
                    suffix = question[0] if requires or len(questions) > 1 else family
                    jobs.append((group, family, requires, question, suffix))
            for i, (group, family, requires, slugs, suffix) in enumerate(jobs):
                label = method if not i else method + " [" + suffix + "]"
                job = audit_selection.key_of(label, unit, place)
                if i:
                    if job in data["judgments"]:
                        raise ValueError("Overlapping audit questions " + job)
                    data["judgments"][job] = [label, unit, place]
                self.routes[job] = [group, family, slugs, method, requires]
                self.parents[job] = key
        self.bind()

    # @canon-spec: specs/methodology/semantic-check-methods/skill-form.md § Skill Form § Script Behavior
    def annotations(self, key):
        """Return the governing sections cited by this script unit in source order."""
        if "script-follows-the-canon" not in self.routes[key][2]:
            return ()
        unit = self.run.data["judgments"][key][1]
        path, numbers = self.texts.place(unit, "alone")
        if not path or not path.endswith(".py"):
            return ()
        lines = self.texts.lines(path)
        references = {}
        for n in sorted(numbers):
            line = lines[n - 1]
            marker = audit_selection.ANNOTATION.match(line)
            if not marker:
                continue
            name = line[marker.end():].strip()
            cite = reading.parse_citation(name)
            if not cite or not cite.file or "\\" in cite.file or ":" in cite.file:
                continue
            location = self.texts.root / cite.file
            if location.resolve().is_relative_to(self.texts.root.resolve()) and self.texts.place(name, "rule")[1]:
                references[name] = None
        return tuple(references)

    def relation(self, key):
        source = self.parents[key]
        answers = self.run.answers(self.run.fp(source))
        values = {a.get("relationship") for a in answers}
        return next(iter(values)) if len(values) == 1 else None

    def condition(self, key):
        if key not in self.routes or not self.routes[key][4]:
            return "ask"
        return {"same": "ask", "different": "inapplicable"}.get(self.relation(key), "open")

    def signature(self, key):
        group, family, slugs, method, _ = self.routes[key]
        label, unit, place = self.run.data["judgments"][key]
        mode = "method"
        if method == audit_selection.SKILL_FORM:
            if slugs and all(slug in self.readings for slug in slugs):
                mode = "check"
            elif not place:
                path, ns = self.texts.place(unit, "alone")
                if path and ns and supporting(path, self.texts.text(unit, "alone")):
                    mode = SUPPORT
        return label, method, tuple(slugs), mode

    def members(self, record):
        return sorted({self.signature(k) for k, _ in record["judgments"].values()})

    def passages(self, record, label, names, taken, rules):
        group, family = record["bundle"]
        selected = set()
        for check, method, slugs, mode in self.members(record):
            if check != label:
                continue
            for slug in slugs:
                selected.update(citations(self.checks[slug], "Rule"))
            if method == audit_selection.CONSTRUCT_READING:
                selected.update(names)
            elif mode == "method":
                selected.update(names[:2])
                if method == audit_selection.RULE_LIVES and family == "source-attribution":
                    selected.update(name for name in names[2:] if name.split(" § ")[0].endswith(
                        ("/one-home-per-fact.md", "/keeping-specs-in-sync.md", "/which-references-are-allowed.md")))
                elif method != audit_selection.RULE_LIVES or family != "rule-expression":
                    selected.update(names[2:])
            else:
                selected.add(names[0])
                taken(rules, names[1] + " § Skill Form", "alone")
                if mode == SUPPORT:
                    selected.update(citations(self.documents[SUPPORT], "Instructions", "Rules"))
                for slug in slugs:
                    selected.update(citations(self.readings[slug], "Instructions", "Additional Rules"))
        for name in sorted(selected):
            if not self.texts.place(name, "rule")[1]:
                raise ValueError("Missing governing rule " + name)
            taken(rules, name, "rule")

    def instructions(self, record):
        lines = []
        for label, method, slugs, mode in self.members(record):
            lines.append("Check: " + label)
            if not slugs:
                lines.append("Use " + ("the complete method." if mode == "method" else mode + "."))
            for slug in slugs:
                row = self.checks[slug]
                lines.append(slug + " — " + row["Question"] + " Target: " + row["Target"] +
                             (" Evidence: " + row["Other Evidence"] if row["Other Evidence"] else ""))
                if slug == MATCH:
                    lines.append('For each pair give {"kind":"relationship","judgment":"J…",'
                                 '"result":"same|different|open","basis":"…"}.')
                if slug == OWNER:
                    lines.append("Candidate equivalence established the same rule for each assigned ownership pair.")
        return lines


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share § Dividing the Targets
def allocate(plan, keys, render, within_limit):
    """Compare compatible assignments by the costs of their final rendered shares."""
    def target(key):
        return plan.run.data["judgments"][key][1]

    def signature(block):
        return tuple(sorted({plan.signature(k) for k in block}))

    groups = defaultdict(lambda: defaultdict(list))
    for key in keys:
        groups[(*plan.routes[key][:2], plan.allowance(key))][target(key)].append(key)

    def divide(blocks, position):
        """Use exact delivered bytes and headers. Split a target only after trying it alone."""
        waiting = deque(blocks)
        ready, large = [], []
        while waiting:
            def attempt(count):
                keys = list(itertools.chain.from_iterable(itertools.islice(waiting, count)))
                share = {"keys":keys, "checks":{plan.run.data["judgments"][k][0] for k in keys}}
                return render(share, position + len(ready))

            # Try the remaining group together. Reuse successful renders throughout the search.
            hi = len(waiting)
            trial = attempt(hi)
            if within_limit(trial[0]):
                ready.append(trial)
                break
            lo, chosen = 0, None
            while hi - lo > 1:
                mid = (lo + hi) // 2
                trial = attempt(mid)
                if within_limit(trial[0]):
                    lo, chosen = mid, trial
                else:
                    hi = mid
            if chosen:
                ready.append(chosen)
                for _ in range(lo):
                    waiting.popleft()
                continue
            # One complete target, with its own exact package, exceeds an empty share.
            keys = waiting.popleft()
            if len(keys) == 1:
                large.append(keys[0])
            else:
                # Keep the target's comparisons adjacent. Recompute the bundle for each part.
                waiting.extendleft(reversed([[key] for key in keys]))
        return ready, large

    def score(result):
        rows, large = result
        texts = set()
        sizes = []
        visits = 0
        for record, _, _ in rows:
            texts.add(record["prefix"])
            sizes.append(record["input"])
            visits += len({target(k) for k,_ in record["judgments"].values()})
        return len(large), visits, sum(sizes), len(texts), max(sizes, default=0)

    def companions(keys):
        """Group targets sharing companion evidence without changing the target's identity."""
        return tuple(sorted({plan.run.data["judgments"][k][2] or "" for k in keys}))

    deliveries, oversized = [], []
    for group, by_target in sorted(groups.items()):
        # Try equal check sets together and a grouping by shared companions. Compare final,
        # deduplicated reading costs. Neither order can cut a target across a capacity boundary.
        bundles = defaultdict(list)
        for block in by_target.values():
            bundles[signature(block)].append(block)
        def by_evidence(keys):
            return companions(keys), target(keys[0])
        blocks = [keys for _,cluster in sorted(bundles.items()) for keys in sorted(cluster, key=by_evidence)]
        start = len(deliveries) + 1
        best = divide(blocks, start)
        if len(bundles) > 1:
            alternate = sorted(blocks, key=by_evidence)
            if alternate != blocks and len(best[0]) > 1:
                best = min(best, divide(alternate, start), key=score)
            separate, too_large = [], []
            for _, cluster in sorted(bundles.items()):
                rows, large = divide(sorted(cluster, key=by_evidence), start + len(separate))
                separate.extend(rows)
                too_large.extend(large)
            best = min(best, (separate, too_large), key=score)
        deliveries.extend(best[0])
        oversized.extend(best[1])
    assigned = [key for record, _, _ in deliveries for key, _ in record["judgments"].values()]
    if sorted(assigned + oversized) != sorted(keys):
        raise ValueError("Each family judgment needs one owner or an explicit gap")
    return deliveries, oversized

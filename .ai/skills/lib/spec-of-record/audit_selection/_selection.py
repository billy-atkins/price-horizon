"""Selection for audit run."""

import itertools

import design_evidence
import library_inputs
from . import _comparison as audit_comparison
from . import _inputs as audit_inputs
from . import _reuse as audit_reuse
from . import _revisions as audit_revisions
from . import _texts as audit_texts
import constructs
from functools import lru_cache
from pathlib import Path
import search
import spec_text
import reading
import record_checks
import hashlib
import json


def part_pairs(texts, check, unit, place):
    """-> for each side of a pair that is a file whole, the pairs holding each unit of the file in its place."""
    if audit_revisions.companion_kind(place) != "source":
        return []
    if texts.script_reading(check, unit, place):
        return []
    sides = [[(check, part, place) for part in sorted(part_names(texts, unit))] if audit_revisions.partable(texts, unit) else [],
             [(check, unit, part) for part in sorted(part_names(texts, place))] if audit_revisions.partable(texts, place) else []]
    return [side for side in sides if side]


def part_names(texts, path):
    """-> {the name of each unit of a file as a pair's side: its lines}. The file's text outside its sections and
    named units is named by its lines, since in a pair the file's own name is the file whole."""
    out = {}
    for unit, value in texts.units_of(path).items():
        numbers = set(value[1])
        if numbers and not texts.records_alone(unit):
            out["%s:%s" % (path, ",".join("%d-%d" % run for run in design_evidence.ranges(numbers))) if unit == path else unit] = numbers
    return out


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def stack_context(root, edits):
    """Keep current stack passages and earlier definitions, including tasks defined by a different choice."""
    current = search.stack_sources(root)
    prior = current.copy()
    for path, ((old, _), _) in edits.items():
        if search.stack_path(path):
            if old:
                prior[path] = old
            else:
                prior.pop(path, None)
    _, passages = search.stack_readings(current)
    _, earlier = search.stack_readings(prior)
    # Match by role, path and text. A new line number alone does not remove a definition.
    lost = {name: rows for name, (kind, path, rows) in earlier.items()
            if (kind, path, rows) not in passages.values()}
    missing = sorted({"parts", "dependencies"} - {kind for kind, _, _ in passages.values()})
    return {"passages": sorted(passages), "missing": missing, "lost": lost}, list(passages.values()) != list(earlier.values())


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
class Selection:
    """Classify by the citing passage for a citation, by the subject for every other judgment."""

    def __init__(self, root, depth=None, include=(), all_options=False, targeted=False):
        # @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
        file = spec_text.own_files() / audit_inputs.READING_UNITS
        body = spec_text.audit_read(file.read_text, encoding="utf-8")
        tables = [({key: value for _, key, value in fields}, table)
                  for _, kind, fields, declared, _ in constructs.declarations(body, {})
                  if kind == "Decision Table" for table in declared if table["header"][-1:] == ["Reading"]]
        if len(tables) != 1:
            raise ValueError("Reading Units must declare one reading decision table")
        values, table = tables[0]
        conditions = [name.strip() for name in values["Conditions"].split(",")]
        rows = [dict(zip(table["header"], cells)) for _, cells in table["rows"]]
        # @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
        self.table = {}
        for check in (audit_inputs.RULE_LIVES, audit_inputs.HOME_HOLDS, audit_inputs.SKILL_FORM, audit_inputs.SUMMARIES, audit_inputs.INDEX_DESCRIPTIONS, "another"):
            choices = {}
            for material in ("test material", "script", "other"):
                inputs = {"Check": check, "Cites from tests?": check == audit_inputs.HOME_HOLDS and material == "test material",
                          "Cites from script?": check == audit_inputs.HOME_HOLDS and material == "script",
                          "Test unit?": check == audit_inputs.SKILL_FORM and material == "test material",
                          "Script unit?": check == audit_inputs.SKILL_FORM and material == "script"}
                try:
                    facts = {field: inputs[field] for field in conditions}
                    reading_name = constructs.evaluate(values, rows, conditions, ["Reading"], facts)["Reading"]
                except (KeyError, constructs.Undecided, constructs.Overlapping) as error:
                    raise ValueError(f"expected one reading for {check} and {material}") from error
                choices[material] = reading_name.replace(" ", "-")
            if len(set(choices.values())) == 1:
                self.table[check, "-"] = choices["other"]
            else:
                self.table.update(((check, material), name) for material, name in choices.items())
        self.options = sorted(set(self.table.values()) - {"standard"})
        self.catalog = hashlib.sha256(json.dumps(sorted(self.table.items())).encode()).hexdigest()
        self.kind = "targeted" if targeted else depth or "standard"
        if (targeted and depth) or (not targeted and self.kind not in ("standard", "deep")):
            raise ValueError("a change base takes no depth, otherwise choose standard or deep")
        if self.kind == "deep":
            if bool(include) == bool(all_options):
                raise ValueError("Deep requires --include or --all, not both")
        elif include or all_options:
            raise ValueError("only Deep takes additional readings")
        if set(include) - set(self.options):
            raise ValueError("choose additions from " + ", ".join(self.options))
        self.selected = sorted(set(self.options if all_options else include))
        self.all = bool(all_options)
        self.excluded = (sorted(self.table[method, "-"] for method in (audit_inputs.SUMMARIES, audit_inputs.INDEX_DESCRIPTIONS))
                         if targeted else sorted(set(self.options) - set(self.selected)))

    def label(self, check, unit):
        path = design_evidence.unit_file(unit.split(":", 1)[0])
        material = ("test material" if path.startswith(spec_text.TESTS + "/") else
                    "script" if path.endswith(".py") and path.startswith(".ai/skills/") else "other")
        return self.table.get((check, material), self.table.get((check, "-"), self.table["another", "-"]))

    def includes(self, check, unit):
        return self.label(check, unit) not in self.excluded

    def needs(self, check):
        return any(self.includes(check, p) for p in ("README.md", library_inputs.SHARED_CODE + "x.py", spec_text.TESTS + "/test.py"))

    def record(self):
        return {"kind": self.kind, "catalog": self.catalog, "include": self.selected, "all": self.all,
                "excluded": self.excluded}


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists
def changed_check_owners(edits):
    """Select coverage on a group or reference edit without declaring the owner's own text rewritten."""
    affected = set()
    for path, versions in edits.items():
        if not path.endswith(".md"):
            continue
        for text, numbers in versions:
            if path.startswith(record_checks.CHECK_DIRECTORY):
                _, owner = record_checks.group_rule(path, text)
                if owner:
                    affected.add(owner)
            else:
                for owner, _, heading in record_checks.check_references(path, text):
                    if any(heading.line <= n < heading.subtree_ends for n in numbers):
                        affected.add(owner)
    return affected


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
@audit_inputs.measured
def judgments(root, texts, scope, base=None, comparisons=(), selection=None, support=(), repairs=()):
    """-> ({key: (check, unit, place)}, the revision the list is taken over, the scope, {a section's comparison:
    the pairs of that section with the passages depending on it}), from the files alone, over the sub-scopes given.
    A current reading lists its selected judgments. Targeted lists every obligation raised by the change.
    `comparisons` are the design script's of a fixture with a test reading it, none where the sub-scopes hold no tests."""
    root = Path(root)
    full = base is None
    scope = sorted(scope)
    readings = audit_inputs.measured(design_evidence.independent_readings)
    if not full and selection is None:
        selection = Selection(root, targeted=True)
    listed = readings(root, scope, selection=selection) if selection is not None else readings(root, scope)
    # Explicit verification keeps a previous finding in play without scheduling an entire release check.
    verifying = {item["key"] for item in repairs if item["subjects"][0] in (audit_inputs.SUMMARIES, audit_inputs.INDEX_DESCRIPTIONS)}
    if not full and verifying:
        checks = {item["subjects"][0] for item in repairs if item["key"] in verifying}
        only = Selection(root, targeted=True)
        only.needs = lambda method: method in checks
        only.includes = lambda method, unit: method in checks
        extra = readings(root, scope, selection=only)
        for method in checks:
            listed[method] = extra.get(method, set())
    texts.subjects = listed.pop("Scope membership", ())
    touched, edits = {}, {}
    if not full:
        touched, _ = audit_inputs.measured(design_evidence.change_since)(root, base, edits)
        for path, ((old, _), _) in edits.items():
            prior = audit_texts.Texts(root)
            prior.held[path] = old.split("\n") if old else None
            texts.before[base, path] = prior
        texts.callers = audit_comparison.script_callers(texts, base, edits, touched)
    coverage = changed_check_owners(edits) if audit_inputs.SKILL_FORM in listed else set()
    added = {path for path, (old, _) in edits.items() if not old[0]}
    tree = spec_text.scope_tree(root)

    def inside(name):
        path = texts.place(name)[0]
        return path is None or bool(set(tree.sub_scopes_of(path)) & set(scope))

    def hit(name, role="pair"):
        path, numbers = texts.place(name, role)
        return path in touched and bool(numbers & set(touched[path]))

    # A changed dependency can require the same current question even where
    # neither subject was edited. A missing unit cannot narrow a file comparison.
    # Prior answers identify questions to look for. Only a current relation can authorize one.
    affected = {}
    for answer in itertools.chain(repairs, (item for item in support if item.get("subjects")
                                           and any(not audit_reuse.valid_support(texts, s) for s in item.get("support", [])))):
        check, unit, place = answer["subjects"]
        method = check.partition(" [")[0]
        affected[audit_texts.key_of(method, unit, place)] = method, unit, place
    rule_units = {side for check, unit, place in affected.values() if check == audit_inputs.RULE_LIVES for side in (unit, place)}
    cited_files = {(texts.place(unit)[0], place) for check, unit, place in affected.values() if check == audit_inputs.HOME_HOLDS}
    audit_inputs.count_work("prior_questions", len(affected))

    def own_row(path):
        """-> (the index of a file's directory, the lines of the file's own row there), a directory's index
        described by its directory's row of the index above."""
        folder, _, label = path.rpartition("/")
        if label == "index.md":
            folder, _, label = folder.rpartition("/")
            label += "/"
        return folder + "/index.md", texts.row(folder + "/index.md", label)

    def wrote_row(path):
        index, row = own_row(path)
        return bool(row & set(touched.get(index, ())))

    def bears(side, other):
        """-> whether the change bears on a pair through this side."""
        path = texts.place(side)[0]
        if path is None:
            return False
        file = texts.place(other)[0]
        if file and path.endswith("/index.md") and (side == path or side.endswith("/")) and own_row(file)[0] == path:
            return wrote_row(file)
        return hit(side)

    # @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists
    @lru_cache(maxsize=None)
    def file_reading(added_file, complete, whole_effect, companion):
        table = design_evidence.draft_decision_table("What a Targeted Audit of the Specs Lists", design_evidence.UNIT_HOME, 6)
        facts = {"The judgment": "a file whole with another place",
                 "File removed?": False, "File added or moved?": added_file,
                 "Unit rewritten?": True, "Current judgment affected?": True, "Citing passage touched?": False,
                 "Complete unit proof?": complete, "File-wide effect?": whole_effect,
                 "Companion preserved?": companion, "No effect proved?": False}
        return constructs.evaluate(*table, ["Listed"], facts)["Listed"]

    def stands(side, other):
        """Select the current addresses that preserve this comparison."""
        if not audit_revisions.partable(texts, side):
            return [side]
        parts = part_names(texts, side)
        written = set(touched.get(side, ()))
        selected = sorted(u for u, lines in parts.items() if lines & written)
        complete = bool(selected) and written.issubset(set().union(*parts.values()))
        if complete and side in edits:
            prior = texts.before[base, side]
            removed = edits[side][0][1]
            current = texts.units_of(side)
            complete = not any(removed & lines and (name not in current or not current[name][1] & written)
                               for name, (_, lines) in prior.units_of(side).items())
        module = texts.units_of(side).get(side)
        whole_effect = bool(side.endswith(".py") and module and written & module[1])
        companion = bool(other and texts.place(other)[0] is not None and not hit(other))
        result = file_reading(side in added, complete, whole_effect, companion)
        if result == "once per affected unit":
            return selected
        if result == "with the file whole":
            return [side]
        raise ValueError(f"unexpected listing for an affected file: {result}")

    out, passages, whole, depending = {}, set(), set(), {}
    revisit = set()
    texts.discovered = out
    texts.expected = set()

    def require(check, unit, place):
        identity = audit_texts.key_of(check, unit, place)
        obligation = (check, unit, place)
        texts.expected.add(identity)
        if out.setdefault(identity, obligation) != obligation:
            raise ValueError("ambiguous judgment identity: " + identity)
    texts.readers = audit_comparison.fixture_readers(texts, comparisons) if audit_inputs.SKILL_FORM in listed else {}
    prior_fixtures = audit_revisions.earlier_fixtures(edits, texts) if audit_inputs.SKILL_FORM in listed else set()
    stack_changed = False
    if any(item.endswith(" -> " + search.STACK_TERMS) for item in listed.get("Placement", ())):
        texts.stack, stack_changed = stack_context(root, edits)

    def pair(check, unit, place):
        if full or audit_texts.key_of(check, unit, place) in affected:
            require(check, unit, place)
            return
        found = {(part, place) for part in (stands(unit, place) if bears(unit, place) else ())}
        found |= {(unit, part) for part in (stands(place, unit) if bears(place, unit) else ())}
        for a, b in ({(unit, place)} if (unit, place) in found else found):
            require(check, a, b)
    replaced = audit_revisions.REPLACED + str(base)
    reads_a_change = set() if full else design_evidence.change_reading_checks(root, False)
    for check, items in listed.items():
        if full and selection and not selection.needs(check):
            continue
        for item in items:
            if full and selection and not selection.includes(check, item.partition(" -> ")[0]):
                continue
            unit, _, place = item.partition(" -> ")
            if not place:
                names = [unit]
                if texts.lines(unit) is not None:  # a file judged alone is judged unit by unit
                    names = sorted(u for u, v in texts.units_of(unit).items() if v[1]) or [unit]
                    if check == audit_inputs.SKILL_FORM and audit_revisions.holds_fixtures(unit):  # its units are its fixtures, not what stands around them
                        names = [u for u in names if u.endswith("]")] or names
                for name in names:
                    if texts.records_alone(name):
                        continue
                    own = full or hit(name, "alone")
                    tests = ()
                    support_changed = name in texts.callers
                    if check == audit_inputs.SKILL_FORM:
                        tests = texts.readers.get(name, ())
                        support_changed |= name in coverage or any(hit(test) for test in tests)
                        if " [Fixture: " in name:
                            file, key = Path(unit).name, name.rpartition(" [Fixture: ")[2][:-1]
                            support_changed |= prior_fixtures is None or bool(prior_fixtures & {(file, key), (file, None), (None, key)})
                    with_ = audit_revisions.READERS if tests else None
                    if own or support_changed or audit_texts.key_of(check, name, with_) in affected:
                        require(check, name, with_)
                        if own and check in reads_a_change:
                            require(check, name, replaced)
            elif place == search.STACK_TERMS:
                if full or stack_changed or audit_texts.key_of(check, unit, place) in affected:
                    require(check, unit, place)
            elif check == audit_inputs.RULE_LIVES:
                if full or hit(unit):
                    passages.add(unit)
                elif rule_units:
                    path, numbers = texts.place(unit)
                    if path and texts.saying(path, numbers)[0] in rule_units:
                        revisit.add(unit)
            elif check == audit_inputs.HOME_HOLDS:
                if design_evidence.is_working_file(reading.titles(place)[0]):
                    continue  # no audit reads a working file
                unit, place = place, texts.annotated(unit)  # the section referred to is the unit, read once with each passage referring to it
                if unit == spec_text.ROOT_INSTRUCTIONS:  # referred to whole, the file is the part an audit reads
                    unit = "%s:%s" % (unit, ",".join("%d-%d" % run for run in design_evidence.ranges(set(texts.reached(unit)))))
                parts = texts.place(unit)[0] == unit and len(texts.units_of(unit)) > 1  # a file referred to whole
                if parts and (unit, place) in cited_files:
                    whole.add((unit, place))
                elif audit_texts.key_of(check, unit, place) in affected:
                    require(check, unit, place)
                if not full and hit(unit) and not hit(place):
                    # the passage depends on text it did not see change, so the section's comparison decides it
                    for section in (stands(unit, place) if parts else [unit]):
                        depending.setdefault(section, set()).add(place)
                elif audit_texts.key_of(check, unit, place) in affected:
                    continue
                elif parts and (full or hit(place)):
                    whole.add((unit, place))  # judged by the file's parts saying what the passage says
                elif full or hit(place):
                    require(check, unit, place)
            elif check in (audit_inputs.SUMMARIES, audit_inputs.INDEX_DESCRIPTIONS):
                if check == audit_inputs.SUMMARIES:
                    if not unit.endswith("/architecture.md") or not place.endswith((".md", "/")):
                        continue
                    companion = unit
                else:
                    folder = unit.rsplit("/", 1)[0] + "/"
                    label = place[len(folder):].removesuffix("/index.md")
                    if place.endswith("/index.md"):
                        label += "/"
                    companion = f"{unit} row `{label}`"
                if full or audit_texts.key_of(check, place, companion) in verifying:
                    require(check, place, companion)
            else:
                pair(check, unit, place)
    texts.eligible = lambda path: not spec_text.navigation_index(path) and inside(path)
    if getattr(texts, "resume_comparisons", False):
        texts.comparison_scope = scope
    # Check both origins of prior rule pairs, without assigning unrelated neighbors.
    for sides in audit_comparison.same_saying(root, texts, revisit) if revisit else ():
        unit, place = sorted(sides)
        if audit_texts.key_of(audit_inputs.RULE_LIVES, unit, place) in affected and inside(unit) and inside(place):
            require(audit_inputs.RULE_LIVES, unit, place)
    for sides in audit_comparison.same_saying(root, texts, passages) if passages else ():
        unit, place = sorted(sides)  # one judgment and one fingerprint, whichever side the search was asked by
        if inside(unit) and inside(place):
            require(audit_inputs.RULE_LIVES, unit, place)
    for unit, place in audit_comparison.cited_parts(root, texts, whole) if whole else ():
        require(audit_inputs.HOME_HOLDS, unit, place)
    texts.dependents = {unit: sorted(places) for unit, places in depending.items()}
    earlier, comparisons = audit_revisions.EARLIER + str(base), {}
    for section in sorted(depending):
        cited = earlier + audit_revisions.DEPENDING
        key = audit_texts.key_of(audit_inputs.HOME_HOLDS, section, cited)
        require(audit_inputs.HOME_HOLDS, section, cited)
        comparisons[key] = [[audit_inputs.HOME_HOLDS, section, passage] for passage in sorted(depending[section])]
    if not full:
        prescribed = design_evidence.prescribed_readings(root, scope)
        for name in design_evidence.rule_comparisons(root, edits, prescribed, False):
            check, _, source = name.removeprefix("Rule comparison: ").partition(" / ")
            # A change to the rule itself still needs its comparison with the earlier rule.
            if check in prescribed:
                require(check, source, earlier)
    # Count relationships at their original locations, independently of any later grouping into questions.
    if full and audit_inputs.HOME_HOLDS in listed:
        linked = {(u, p) for check, u, p in out.values() if check == audit_inputs.HOME_HOLDS}
        by_file = {(texts.place(u)[0], p) for u, p in linked}
        missing = []
        for item in listed[audit_inputs.HOME_HOLDS]:
            caller, _, target = item.partition(" -> ")
            if not target or design_evidence.is_working_file(reading.titles(target)[0]):
                continue
            if selection is not None and not selection.includes(audit_inputs.HOME_HOLDS, caller):
                continue
            whole_file = target == spec_text.ROOT_INSTRUCTIONS or texts.place(target)[0] == target
            if (target, texts.annotated(caller)) not in (by_file if whole_file else linked):
                missing.append(item)
        if missing:
            raise ValueError("missing citation comparisons: " + ", ".join(sorted(missing)))
    return out, audit_inputs.measured(design_evidence.evidence_revision)(root), scope, comparisons

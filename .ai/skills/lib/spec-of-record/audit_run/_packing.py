"""Plan a pass of compatible reader assignments within the evidence budget."""

import reading
import audit_selection
import design_evidence
import search

from . import _assignments as audit_assignments
import itertools
import time


class Packing:
    # @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
    # @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
    def pack(self, *, publish=True):
        """Pack a pass. The first pass waits for the caller to verify its revision before publication."""
        limit, work, _ = audit_selection.limits(self.root)
        number = self.data.get("pass", 0) + 1
        packed_at = time.time_ns()
        attempts = {}
        for prior in self.data.get("shares", []):
            for j in prior["judgments"]:
                for key in audit_assignments.asked_as(prior, j):
                    attempts[key] = attempts.get(key, 0) + 1

        def allowance(key):
            return 0.5 ** attempts.get(key, 0)

        blocked = self.data.get("size blocks", {})
        size_details = {}
        entry = sum(audit_selection.tokens("\n".join(self.texts.lines(p) or [])) for p in audit_selection.ENTRY)
        brief = "\n".join(self.texts.lines(audit_selection.LIMITS_HOME) or ()).partition("### A Reader's Brief")[2]
        template = brief.partition("```text\n")[2].partition("\n```")[0]
        cost = {c: audit_selection.tokens(m) + sum(audit_selection.tokens(e) for e in enforced) for c, (_, m, enforced) in self.held.items()}
        order = self.owed()
        if self.packages:
            order = [k for k in order if self.packages.condition(k) == "ask"]
        if blocked:
            order = [k for k in order if k not in blocked or
                     (self.fp(k), limit, work, allowance(k)) !=
                     (blocked[k]["fingerprint"], blocked[k]["limit"], blocked[k]["work"], blocked[k]["factor"])]
            if not order and self.data.get("pass"):
                return []
        self.data["pass"] = number
        self.data["added"] = 0
        shares, now = [], None  # the shares filled, and the one being filled
        alike = {}  # each judgment packed: the other judgments of its fingerprint, which its one answer closes

        sizes = {}

        def size(reads):
            total = 0
            for path, numbers in reads.items():
                if path in audit_selection.ENTRY:
                    continue
                if path not in sizes:
                    sizes[path] = [0] + [len(line) + len(str(n)) + 3
                                         for n, line in enumerate(self.texts.lines(path), 1)]
                total += sum(sizes[path][n] for n in numbers if n < len(sizes[path]))
            return (total + 3) // 4

        def depending_on(key):
            """-> the passages depending on a changed section, at each place a judgment stands for."""
            held = self.data.get("comparisons", {})
            return list(dict.fromkeys(passage for k in [key] + alike[key] for _, _, passage in held.get(k, ())))

        def also(key, jid="J"):
            """Show local answer names without duplicating the reading."""
            if not alike[key]:
                return ""
            names = ["%s.%d `%s`%s" % (jid, n, self.data["judgments"][k][1],
                     " read with " + beside_it(k) if beside_it(k) else "") for n, k in enumerate(alike[key], 2)]
            return " | first location %s.1 | same reading at %s" % (jid, "; ".join(names))

        def companion(key):
            """Return the share label and the current passages that accompany this unit."""
            _, unit, place = self.data["judgments"][key]
            kind = audit_selection.companion_kind(place)
            if kind == audit_selection.READERS:
                tests = self.texts.readers.get(unit, ())
                return "%s, %s" % (place, audit_selection.readers_named(tests)), tests
            if kind == search.STACK_TERMS:
                stack = self.texts.stack
                missing = " (absent tables: " + ", ".join(stack["missing"]) + ")" if stack["missing"] else ""
                return place + missing, stack["passages"]
            if kind == "source":
                return "`%s`" % place, [place]
            if kind in (audit_selection.EARLIER, audit_selection.REPLACED):
                return "`%s`" % place, depending_on(key) if key in alike else ()
            return "", ()

        def reads_of(key):
            check, unit, place = self.data["judgments"][key]
            got = {}
            script_read = self.texts.script_reading(check, unit, place)
            path, numbers = self.texts.place(unit, audit_selection.role_of(place))
            if path:
                got[path] = set(script_read.current if script_read else numbers)
            for name in (*companion(key)[1], *(script_read.entries if script_read else ())):
                path, numbers = self.texts.place(name)
                if path:
                    got.setdefault(path, set()).update(numbers)
            return got

        def beside_it(key):
            return companion(key)[0]

        # the checks whose rules are light judge a unit in one reading, file by file; a check whose rules take a
        # tenth of the reader's limit or more is packed with its own check's, so no other share loads them
        def band(key):
            check = self.data["judgments"][key][0]
            return check if cost.get(check, 0) >= limit / 10 else ""

        def beside(key):
            """Group comparisons by the file and unit being judged."""
            unit = self.data["judgments"][key][1]
            return design_evidence.unit_file(unit), unit

        def holding(share, keys):
            """-> the share with the judgments added."""
            reads = dict(share["reads"])
            for key in keys:
                for path, numbers in reads_of(key).items():
                    reads[path] = reads.get(path, set()) | numbers
            lines = sum(audit_selection.tokens(" | ".join(self.data["judgments"][k][:2] + [beside_it(k), also(k)])) for k in keys)
            return {"keys": share["keys"] + keys, "checks": share["checks"] | {self.data["judgments"][k][0] for k in keys},
                    "reads": reads, "lines": share["lines"] + lines}

        def fits(share):
            if len(alike) <= 24:
                return within_limit(render(share, len(shares) + 1)[0])
            taken = entry + max(audit_selection.BRIEF_TOKENS, audit_selection.tokens(template)) + share["lines"] + sum(
                cost.get(c, 0) for c in share["checks"])
            return size(share["reads"]) <= (limit - taken) / (1 + work) * allowance(share["keys"][0])

        def put(keys, levels):
            """Put judgments in the share being filled, or in a fresh one where together they fit only that. A group no
            share holds is parted by the next level, and one judgment no share holds is a share of its own."""
            nonlocal now
            grown, alone = holding(now, keys), holding(nothing, keys)
            if fits(grown):
                now = grown
            elif len(keys) == 1 or within_limit(render(alone, len(shares) + 1)[0]):
                if now["keys"]:
                    shares.append(now)
                now = alone
            else:
                for _, group in itertools.groupby(keys, levels[0] if levels else None):
                    put(list(group), levels[1:])
        nothing = {"keys": [], "checks": set(), "reads": {}, "lines": 0}
        levels = (lambda k: self.data["judgments"][k][0], beside)  # a check's judgments over a file, then a unit's
        order.sort(key=lambda k: (band(k), beside(k)[0] or "", self.data["judgments"][k][0], beside(k), k))
        asked = {}
        for key in order:
            identity = (self.fp(key) or key, allowance(key))
            if self.packages:
                identity = (self.packages.signature(key), identity)
            asked.setdefault(identity, []).append(key)
        candidates = self.candidate_index() if order else {}
        alike.update((group[0], group[1:]) for group in asked.values())
        table_owners = audit_selection.whole_table_owners(self.texts, self.data, alike)
        def partition(keys, family, levels):
            nonlocal now, shares
            shares = []
            for _, banded in itertools.groupby(keys, family):
                now = nothing
                for _, over_file in itertools.groupby(banded, lambda k: beside(k)[0]):
                    for _, group in itertools.groupby(over_file, levels[0]):
                        put(list(group), levels[1:])
                if now["keys"]:
                    shares.append(now)
            return shares

        folder = self.report.with_suffix(".shares")
        folder.mkdir(parents=True, exist_ok=True)

        def render(share, position, *, fixture_keys=False):
            name = "share-%d-%d" % (number, position)
            def candidates_of(keys):
                judged = {}
                for k in keys:
                    check, unit, place = self.data["judgments"][k]
                    path, numbers = self.texts.place(unit, audit_selection.role_of(place))
                    judged.setdefault((check, path), set()).update(numbers or ())
                return [text for f in sorted({path for _, path in judged if path}) for line, named, text in candidates.get(f, [])
                        if any(line in judged.get((check, f), ()) for check in named)]
            own = candidates_of(share["keys"])
            # another place a judgment stands for holds the candidates of the place read, so only one said otherwise is given
            said = {text.partition(" ")[2] for text in own}
            own += [text for text in candidates_of([k for key in share["keys"] for k in alike[key]])
                    if text.partition(" ")[2] not in said]
            given = {"C%d" % (i + 1): text for i, text in enumerate(own)}
            def file_of(k):
                return self.texts.place(self.data["judgments"][k][1])[0] or ""
            ids = {"J%d" % (i + 1): [k, self.fp(k)] for i, k in enumerate(sorted(share["keys"], key=lambda k: (file_of(k), k)))}
            lines = ["# Share %s" % name]
            if not self.packages:
                lines += ["", "## Checks", ""]
            for check in sorted(share["checks"]) if not self.packages else ():
                if check == audit_selection.CONSTRUCT_READING and audit_selection.construct_readings(self.texts):
                    lines.append("- **%s.** Use the method and rule ranges below." % check)
                else:
                    lines.append("- **%s.** %s" % (
                        check, ", ".join("`%s`" % w for w in self.held[check][0]) if check in self.held else "its row"))
            lines += ["", "## Judgments", "", "Use the file heading for `satisfied`. Each J names a separate judgment."]
            changed = [j for j, (key, _) in ids.items() if key in self.data.get("comparisons", {})]
            if changed:
                lines += ["", "Changed source (" + ", ".join(changed) + "): compare revisions only. "
                          "Use `satisfied` for a completed comparison. If a claim could change, add `further` "
                          "with its J, reason and searches covering every affected passage, or \"all\". "
                          "Reserve findings for the resulting pairs. Use `open` if evidence is missing."]
            for file, group in itertools.groupby(ids, lambda j: file_of(ids[j][0])):
                lines += ["", "### %s" % file, ""]
                rows, detail = {}, []
                for jid in group:
                    k = ids[jid][0]
                    check, unit, place = self.data["judgments"][k]
                    rest = audit_selection.role_of(place) == "alone" and self.texts.lines(unit) is not None and len(self.texts.units_of(unit)) > 1
                    citing = depending_on(k)
                    dependencies = self.texts.callers.get(unit, ()) if not place else ()
                    if not (place or rest or citing or dependencies or alike[k]) and reading.beneath(unit, file):
                        rows.setdefault(unit, {})[check] = jid
                    detail.append("- %s | %s | unit: `%s`%s%s%s%s" % (
                        jid, check, unit, " (its text outside its sections and named units)" if rest else "",
                        " | read with: " + beside_it(k) if place else "",
                        " | the passages depending on it: %s" % ", ".join("`%s`" % p for p in citing) if citing else "",
                        (" | changed or removed definitions: " + ", ".join("`%s`" % p for p in dependencies)
                         if dependencies else "") + also(k, jid)))
                columns = list(next(iter(rows.values()), {}))
                if (len(rows) >= 3 and len(columns) * len(rows) == len(detail)
                        and all(list(row) == columns for row in rows.values())
                        and all("|" not in value for value in [*columns, *rows])):
                    lines.append(" | ".join(["Unit in this file", *columns]))
                    lines.append(" | ".join(["---"] * (1 + len(columns))))
                    lines.extend(" | ".join(["`" + unit[len(file) + 3:] + "`", *row.values()]) for unit, row in rows.items())
                else:
                    lines.extend(detail)
            if given:
                lines += ["", "## Candidates", ""] + ["- %s | %s" % c for c in given.items()]
            manifest = "\n".join(lines) + "\n"
            rel = folder.relative_to(self.root).as_posix() + "/" + name
            record = {"pass": number, "share": rel + ".md", "answers": rel + ".answers.jsonl", "judgments": ids,
                      "alike": {j: alike[k] for j, (k, _) in ids.items() if alike[k]}, "candidates": given, "taken": False}
            if table_owners and audit_selection.CONSTRUCT_READING in share["checks"]:
                record["whole tables"] = {j: table_owners[k] for j, (k, _) in ids.items() if k in table_owners}
            if self.packages:
                record["bundle"] = self.packages.routes[share["keys"][0]][:2]
            if fixture_keys:
                record["fixture line keys"] = True
            pieces, references, opening, subjects = audit_assignments.delivery(self.texts, self.data, record, self.held,
                                                            plan=self.packages)
            manifest += "\n" + "\n".join(references) + "\n"
            instructions = template.replace("{share file}", record["share"]).replace("{answers file}", record["answers"])
            fixed = entry + max(audit_selection.BRIEF_TOKENS, audit_selection.tokens(instructions)) + audit_selection.tokens(manifest) + opening
            fixed += sum(audit_selection.tokens("Piece %d of %d of %s\n" % (
                i, len(pieces), record["share"])) + 1 for i in range(1, len(pieces) + 1))
            record.update(input=fixed + subjects, entry=fixed, body=subjects, limit=limit, factor=allowance(share["keys"][0]),
                          assigned=packed_at, work=work, pieces=len(pieces))
            if len(share["keys"]) == 1 and not within_limit(record):
                import audit_evidence
                key = share["keys"][0]
                if not fixture_keys and self.data["judgments"][key][2] == audit_selection.READERS:
                    return render(share, position, fixture_keys=True)
                size_details[key] = audit_evidence.size_issue(record, self.texts, self.data["judgments"][key])
            return record, manifest, pieces

        def within_limit(record):
            return record["entry"] < limit and record["body"] * (1 + work) <= record["factor"] * (limit - record["entry"])

        @audit_selection.measured
        def prepared(plan, *, by_target=False):
            from collections import deque
            waiting = deque(plan)
            ready, large = [], []
            while waiting:
                share = waiting.popleft()
                rendered = render(share, len(ready) + 1)
                if within_limit(rendered[0]):
                    ready.append(rendered)
                    continue
                group = share["keys"]
                if len(group) == 1:
                    large.append(group[0])
                    continue
                # Split on the same boundaries the candidate used to group its work.
                middle = split = len(group) // 2
                boundaries = (beside,) if by_target else (lambda k: (beside(k)[0], levels[0](k)), beside)
                for boundary in boundaries:
                    cuts = [n for n in range(1, len(group)) if boundary(group[n - 1]) != boundary(group[n])]
                    if cuts:
                        split = min(cuts, key=lambda n: abs(n - middle))
                        break
                waiting.extendleft(reversed([holding(nothing, group[:split]), holding(nothing, group[split:])]))
            if sorted([k for r, _, _ in ready for k, _ in r["judgments"].values()] + large) != sorted(alike):
                raise ValueError("each owed question must have exactly one owner or be explicitly open")
            return (len(large), sum(r["input"] for r, _, _ in ready), len(ready)), ready, large

        keys = list(alike)
        if self.packages:
            import audit_packages
            self.packages.allowance = allowance
            rows, large = audit_packages.allocate(self.packages, keys, render, within_limit)
            best = ((len(large), sum(r["input"] for r, _, _ in rows), len(rows)), rows, large)
            self.data.setdefault("packing costs", []).append({"by family": best[0]})
        else:
            best = prepared(partition(keys, lambda k: (band(k), allowance(k)), levels))
            self.data.setdefault("packing costs", []).append({"by check": best[0]})
        if not self.packages and best[0][2] > 1 and len({self.data["judgments"][k][0] for k in keys}) > 1:
            together = sorted(keys, key=lambda k: (allowance(k), beside(k)[0] or "", beside(k)[1], levels[0](k), k))
            combined = prepared(partition(together, allowance, (beside, levels[0])), by_target=True)
            self.data["packing costs"][-1]["by source"] = combined[0]
            best = min((best, combined), key=lambda choice: choice[0])
        _, deliveries, oversized = best
        for key in oversized:
            detail = size_details[key]
            self.data.setdefault("oversized", []).append(key)
            why = ("the complete comparison exceeds the reader limit "
                   "(entry {entry}, current {target}, earlier {earlier}, companions {companions}, "
                   "body {body} of {allowance}, over by {over} source tokens, fixed excess {fixed_excess}, "
                   "limit {limit}, work {work}, factor {factor}). "
                   "Retry only after the evidence, package or budget changes.").format(**detail)
            for k in [key] + alike[key]:
                self.data.setdefault("size blocks", {})[k] = dict(detail, fingerprint=self.fp(k), attempt=number)
                self.data["unanswered"][k] = {"why": why, "fingerprint": self.fp(k)}
        written = []
        audit_selection.count_work("shares", len(deliveries))
        audit_selection.count_work("input_estimate", sum(row["input"] for row, _, _ in deliveries))
        for record, manifest, pieces in deliveries:
            for j in record["judgments"]:
                for key in audit_assignments.asked_as(record, j):
                    if key in blocked:
                        blocked.pop(key)
                        self.data["unanswered"].pop(key, None)
            path = self.root / record["share"]
            path.write_text(manifest, encoding="utf-8", newline="\n")
            audit_assignments.save_delivery(path, pieces, self.data["revision"], record)
            self.data.setdefault("shares", []).append(record)
            written.append(record)
        if self.data.get("afresh"):
            audit_selection.save(self.boundary_file, self.boundaries)
            self.boundary_file.with_suffix(".receipt").write_text(audit_selection.evidence_digest(self.boundaries), encoding="ascii", newline="\n")
        if publish:
            audit_selection.save(self.file, self.data)
        return written

"""Assignments for audit run."""

import reading
from audit_evidence import runs_of

import audit_selection
import design_evidence
import constructs
from pathlib import Path
import record_checks
import search
import hashlib


def asked_as(share, j):
    """-> the judgments one judgment of a share stands for: the one its line names, and each other of its fingerprint."""
    return [share["judgments"][j][0]] + share.get("alike", {}).get(j, [])



def printed(texts, wanted):
    """-> [(path, a line to print)] for the lines wanted of each file, each after its number, a line naming the file and
    them opening each file's."""
    out = []
    for path, numbers in wanted.items():
        lines = texts.lines(path)
        numbers = sorted(n for n in numbers if 0 < n <= len(lines))
        out.append((path, "== %s, lines %s" % (path, runs_of(numbers))))
        out += [(path, "%d: %s" % (n, lines[n - 1])) for n in numbers]
    return out


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
@audit_selection.measured
def share_pieces(root, share):
    """Reconstruct the descriptive index and deduplicated evidence for a share."""
    root, share = Path(root).resolve(), Path(share)
    data = audit_selection.load((root / share.parent).with_suffix(audit_selection.RUN))
    record = next((s for s in data.get("shares", []) if s["share"] == share.as_posix()), None)
    if record is None:
        raise ValueError("no run packed the share " + share.as_posix())
    if "bundle" in record:
        return [read_piece(root, share, i)[1] for i in range(1, record["pieces"] + 1)]
    texts = audit_selection.Texts(root, data)
    pieces, references, _, _ = delivery(texts, data, record, audit_selection.methods(root, texts), descriptive=True)
    index = "\n".join(references)
    return [index[n:n + audit_selection.PIECE] for n in range(0, len(index), audit_selection.PIECE)] + pieces


@audit_selection.measured
def save_delivery(path, pieces, revision, record):
    directory = path.with_suffix(".pieces")
    directory.mkdir(exist_ok=True)
    digests = []
    for n, piece in enumerate(pieces, 1):
        raw = piece.encode("utf-8")
        (directory / str(n)).write_bytes(raw)
        digests.append(hashlib.sha256(raw).hexdigest())
    info = {"revision": revision, "index": hashlib.sha256(path.read_bytes()).hexdigest(),
            "pieces": digests, "share": record["share"], "input": record["input"], "limit": record["limit"]}
    audit_selection.save(directory / "index.json", info)
    record["receipt"] = hashlib.sha256((directory / "index.json").read_bytes()).hexdigest()
    path.with_suffix(".receipt").write_text(record["receipt"], encoding="ascii", newline="\n")


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@audit_selection.measured
def read_piece(root, share, number):
    """Seek directly to one prepared piece. Every part belongs to the same immutable delivery."""
    path = Path(root) / share
    directory = path.with_suffix(".pieces")
    info = audit_selection.load(directory / "index.json")
    if not info or info.get("share") != Path(share).as_posix():
        raise ValueError("no run packed the share " + Path(share).as_posix())
    if hashlib.sha256((directory / "index.json").read_bytes()).hexdigest() != path.with_suffix(".receipt").read_text(encoding="ascii"):
        raise ValueError("the share no longer matches the prepared reading")
    count = len(info["pieces"])
    if not 1 <= number <= count:
        raise ValueError("%s has %d pieces, and no piece %d" % (share, count, number))
    raw = (directory / str(number)).read_bytes()
    if (hashlib.sha256(raw).hexdigest() != info["pieces"][number - 1]
            or hashlib.sha256(path.read_bytes()).hexdigest() != info["index"] or info["input"] > info["limit"]):
        raise ValueError("share or piece does not match the prepared reading")
    return count, raw.decode("utf-8")


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
@audit_selection.measured
def delivery(texts, data, record, held, descriptive=False, plan=None):
    share = Path(record["share"])
    rules, judged, before, previous = {}, {}, [], {}
    owners, earlier, earlier_lines = {}, {}, {}
    participants = set()

    def taken(into, name, role, selected=None):
        path, numbers = texts.place(name, role)
        if path is None:
            return "names no file"
        if selected is not None:
            numbers = selected
        into.setdefault(path, set()).update(numbers)
        for n in numbers:
            owners.setdefault((path, n), set()).update(participants)
        spans.append(runs_of(numbers))
        return "`%s` lines %s" % (path, spans[-1])
    index = ["Line ranges in the order named above. Entry files are read separately."]

    def previous_lines(jid, address, old, heading, show_empty=False, numbered=False):
        """Give each earlier source line to all its readers and print it only once."""
        seen = previous.setdefault(address, {})
        for number in old:
            earlier.setdefault((address, number), set()).update(participants)
        reused = sorted({seen[n] for n in old if n in seen})
        fresh = [(n, line) for n, line in old.items() if n not in seen]
        if fresh or not old and show_empty:
            before.append((jid, heading))
            for n, line in fresh:
                seen[n] = jid
                earlier_lines[len(before)] = (address, n)
                before.append((jid, f"{n}: {line}" if numbered else line))
        if not reused:
            return ""
        spans.append("reuse earlier lines from " + ", ".join(reused))
        return "; " + spans[-1]

    spans = []
    asked = {j: data["judgments"][key] for j, (key, _) in
             sorted(record["judgments"].items(), key=lambda one: int(one[0][1:]))}  # J2 before J10, as the share has them
    related = {}
    for check in sorted({check for check, _, _ in asked.values()} & set(held)):
        participants = {int(j[1:]) for j, item in asked.items() if item[0] == check}
        names = held[check][0]
        passages = []
        if check == audit_selection.CONSTRUCT_READING and (readings := audit_selection.construct_readings(texts)):
            forms, complete = set(), False
            for j, (method, unit, place) in asked.items():
                if method != check:
                    continue
                blocks = readings.blocks(unit) if not place else None
                if blocks is None:
                    complete = True
                    continue
                path = texts.place(unit, "alone")[0]
                for start, end, form, _ in blocks:
                    forms.add(form)
                    related.setdefault((path, start, end, form), []).append(j)
            if not complete:
                opening = names[1] + " § Construct Choice and Form"
                if not texts.place(opening, "alone")[1]:
                    raise ValueError("Missing method opening " + opening)
                passages.append(taken(rules, opening, "alone"))
                names = [names[0]] + readings.package(frozenset(forms))
        method = check
        if plan:
            method = check.split(" [", 1)[0]
            plan.passages(record, check, names, taken, rules)
        else:
            passages.extend(taken(rules, name, "rule") for name in names)
            index.append("%s, its method and rules: %s" % (check, "; ".join(passages)))
        rows = {n for n, line in texts.table_lines(audit_selection.READING_CHECKS).items() if method in constructs.cells(line)}
        rules.setdefault(audit_selection.READING_CHECKS, set()).update(rows)
        for n in rows:
            owners.setdefault((audit_selection.READING_CHECKS, n), set()).update(participants)
    shared_ranges = {}
    for j, (check, unit, place) in asked.items():
        participants = {int(j[1:])}
        citing = dict.fromkeys(p for k in asked_as(record, j) for _, _, p in data.get("comparisons", {}).get(k, ()))
        spans.clear()
        kind = audit_selection.companion_kind(place)
        script_read = texts.script_reading(check, unit, place)
        change = None
        if kind in (audit_selection.EARLIER, audit_selection.REPLACED) and (plan or script_read):
            import audit_evidence
            revision = place[len(kind):].partition(",")[0]
            change = audit_evidence.comparison(texts, check, unit, place, revision, audit_selection.role_of(place))
        said = "%s, %s, unit `%s`: %s" % (
            j, check, unit, taken(judged, unit, audit_selection.role_of(place), script_read.current if script_read else None))
        if reading.nested(unit) and not unit.endswith("]"):
            reference = unit + reading.MARK + record_checks.CHECK_REFERENCE
            path = design_evidence.unit_file(unit)
            if reference in texts.units_of(path):
                said += "; check reference " + taken(judged, reference, "alone")
                if check.split(" [", 1)[0] == audit_selection.SKILL_FORM and not place:
                    body = "\n".join(texts.lines(path))
                    for owner, group, _ in record_checks.check_references(path, body):
                        if owner == unit and group:
                            said += "; checks " + taken(judged, group, "rule")
        if plan:
            for citation in plan.annotations(record["judgments"][j][0]):
                address = taken(judged, citation, "rule")
                spans[-1] = "annotation " + address
                said += "; annotation " + address
        if script_read:
            spans.append("Script reference. Check the claim's scope. Name additional support or leave it open")
            for entry in script_read.entries:
                taken(judged, entry, "pair")
                spans[-1] = f"entry `{entry}` lines {spans[-1]}"
        if kind == audit_selection.READERS:
            said += "; read with " + "; ".join("`%s`: %s" % (t, taken(judged, t, "pair")) for t in texts.readers.get(unit, ()))
        elif kind in (audit_selection.EARLIER, audit_selection.REPLACED):
            said += "; read with %s, printed last" % place
            revision = place[len(kind):].partition(",")[0]
            if change:
                source, old, mapping, note = change
                record.setdefault("revision maps", {})[j] = mapping
                spans.append(note)
            else:
                source, old = texts.earlier_lines(revision, unit, audit_selection.role_of(place))
            heading = "== %s, %s" % (j, place)
            if source != design_evidence.unit_file(unit):
                spans.append("earlier file `%s`" % source)
                said += "; " + spans[-1]
                heading += ", " + spans[-1]
            definition = unit.startswith(source + "::")
            said += previous_lines(j, revision + ":" + source, old, heading, show_empty=not definition and not change, numbered=bool(change))
            if old:
                spans.append("earlier " + runs_of(old))
            elif definition and not change:
                spans.append("no earlier lines replaced by this definition")
            if citing:
                said += "; the passages depending on it " + "; ".join("`%s`: %s" % (p, taken(judged, p, "pair")) for p in citing)
        elif kind == search.STACK_TERMS:
            said += "; stack context: " + "; ".join(taken(judged, name, "pair") for name in texts.stack["passages"])
            if texts.stack["missing"]:
                spans.append("absent tables: " + ", ".join(texts.stack["missing"]))
                said += "; " + spans[-1]
            for name, rows in texts.stack["lost"].items():
                source, _, lines = name.rpartition(":")
                first = int(lines.partition("-")[0])
                spans.append("earlier stack definition " + name)
                said += "; " + spans[-1]
                said += previous_lines(j, data["base revision"] + ":" + source, dict(enumerate(rows, first)),
                                       "== earlier stack definition removed, moved or changed: " + name)
        elif kind == "source":
            said += "; read with `%s`: %s" % (place, taken(judged, place, "pair"))
        if descriptive:
            index.append(said)
        elif not place:
            shared_ranges.setdefault((unit, tuple(spans)), []).append(j)
        else:
            index.append("%s: %s" % (j, "; ".join(spans)))
    for (_, ranges), names in shared_ranges.items():
        index.append("%s: %s" % (", ".join(names), "; ".join(ranges)))
    for (path, start, end, form), jobs in related.items():
        if form == "Basic Table" and "whole tables" in record:
            owner = next((j for j in jobs if start in record["whole tables"].get(j, ())), None)
            if owner:
                index.append("%s covers the whole table in `%s` lines %d-%d." % (owner, path, start, end))
            else:
                # The owner has all rows. Other readers still need the declaration and the column names.
                end = next(n for n in range(start, end + 1) if texts.lines(path)[n-1].startswith("|")) + 1
                index.append("Only judge the assigned parts of the table in `%s` starting at line %d." % (path, start))
        missing = set(range(start, end + 1)) - judged.get(path, set())
        if missing:
            participants = {int(j[1:]) for j in jobs}
            judged.setdefault(path, set()).update(missing)
            for n in missing:
                owners.setdefault((path, n), set()).update(participants)
            index.append("Read `%s` lines %d-%d with judgments %s." % (path, start, end, runs_of(participants)))
    for path in audit_selection.ENTRY:
        rules.pop(path, None)
        judged.pop(path, None)
    for path, numbers in rules.items():
        if path in judged:
            judged[path].difference_update(numbers)
            if not judged[path]:
                del judged[path]
    if not descriptive:
        record["ranges"] = {kind: {p: list(design_evidence.ranges(set(numbers))) for p, numbers in ranges.items()}
                            for kind, ranges in (("method", rules), ("source", judged), ("earlier", previous))}
    methods_lines = [(None, "=== The methods and the rules they enforce")] + printed(texts, rules)
    prefix = []
    if plan:
        opening = "\n".join(plan.instructions(record) + [line for _, line in methods_lines]) + "\n"
        block = ""
        for line in opening.splitlines(keepends=True):
            if block and len(block) + len(line) > audit_selection.PIECE:
                prefix.append(block)
                block = ""
            while len(line) > audit_selection.PIECE:
                prefix.append(line[:audit_selection.PIECE])
                line = line[audit_selection.PIECE:]
            block += line
        if block:
            prefix.append(block)
        record["package pieces"] = len(prefix)
        record["prefix"] = hashlib.sha256(opening.encode()).hexdigest()
        methods_lines = []
    source = []
    if plan and asked and all(check == audit_selection.SUMMARIES for check, _, _ in asked.values()):
        import audit_evidence
        for path, numbers in judged.items():
            rows = printed(texts, {path: numbers})
            key, compact = audit_evidence.citation_key([line for _, line in rows[1:]])
            source.append(rows[0])
            start = len(source)
            if key:
                source.append((path, audit_evidence.KEY_TITLE))
                source.extend((path, short + " = " + original) for short, original in key.items())
            source.extend((path, line) for line in compact)
            if key:
                record.setdefault("citation savings", {})[path] = (
                    sum(len(line) + 1 for _, line in rows[1:]) - sum(len(line) + 1 for _, line in source[start:]))
    elif record.get("fixture line keys"):
        import audit_evidence
        source = audit_evidence.fixture_lines(printed(texts, judged))
        index.append("Repeated test lines use a share-wide key. After the line number, ⟦n⟧ followed by a space "
                     "defines the exact text after that space. ⟦n⟧ alone repeats that line, including indentation.")
    else:
        source.extend(printed(texts, judged))
    lines = methods_lines + [(None, "=== The units and the places read with them")] + source + before
    pieces, now, length = [], [], 0
    support, prior_numbers = {}, {}
    for pos, (of, line) in enumerate(lines):
        old_address = earlier_lines.get(pos - len(lines) + len(before))
        if old_address:
            relevant = earlier[old_address]
        else:
            number = line.partition(": ")[0]
            relevant = owners.get((of, int(number)), ()) if number.isdigit() else ()
        for part in [line[n:n + audit_selection.PIECE] for n in range(0, len(line), audit_selection.PIECE)] or [""]:
            if now and length + len(part) + 1 > audit_selection.PIECE:
                pieces.append("\n".join(now))
                now = ["== %s, continued" % of] if of else []
                length = sum(len(l) + 1 for l in now)
            piece = len(pieces) + 1
            support.setdefault(piece, set()).update(relevant)
            if old_address:
                prior_numbers.setdefault((piece, of), set()).add(old_address[1])
            now.append(part)
            length += len(part) + 1
    pieces.append("\n".join(now))
    index[0] = ("Piece 1 supports every judgment below. Read entry files separately." if len(pieces) == 1 else
                "Line ranges by judgment. Entry files are separate.")
    if len(pieces) > 1:
        index.append("Piece numbers and the judgments they support (J numbers):")
    for piece, numbers in support.items():
        names = "all" if len(numbers) == len(asked) else runs_of(numbers) or "delivery heading"
        if len(pieces) > 1:
            index.append(f"Piece {piece + len(prefix)}: {names}")
        for (part, owner), previous_lines in prior_numbers.items():
            if part == piece:
                index.append(f"  {owner} earlier lines in delivery order: {runs_of(previous_lines)}")
    # The labels and continuation controls occupy input, but require no source judgments.
    body = sum(len(line) + 1 for _, line in lines[len(methods_lines) + 1:len(lines) - len(before)]
               if not line.startswith("== "))
    body += sum(len(line) + 1 for j, line in before if not line.startswith("== %s, " % j))
    subjects = (body + 3) // 4
    if prefix:
        if len(pieces) == 1:
            index[0] = "The final piece supports every judgment. Entry files are separate."
        index.insert(0, "Read the first %d pieces as the common package." % len(prefix))
        pieces = prefix + pieces
    return pieces, index, sum(audit_selection.tokens(s) + 1 for s in pieces) - subjects, subjects


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage

@audit_selection.measured
def script_tests(root, report, scope):
    """-> ({check: [the script cases a run of these sub-scopes owes it]}, the comparisons of a fixture with a test
    reading it), both empty where they do not cover the tests. The run's record holds the cases, and the design
    script's `--check-tests` runs them for the run."""
    cases, comparisons = {}, set()
    if design_evidence.covers_the_tests(root, scope):
        report.parent.mkdir(parents=True, exist_ok=True)
        scripts, comparisons, issue = audit_selection.measured(design_evidence.scoped_script_cases)(root, report, scope)
        audit_selection.count_work("test_cases", len(scripts))
        audit_selection.count_work("fixture_links", len(comparisons))
        if issue:
            raise SystemExit(issue)
        for case, checks in sorted(scripts.items()):
            for check in checks:
                cases.setdefault(check, []).append(case)
    return cases, comparisons

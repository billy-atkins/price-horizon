"""Collect candidate places and unresolved current references before a step exists."""

from pathlib import Path
import json

import design_evidence as evidence
import reading
import search
import spec_text

from . import _check_citations
from . import _decisions
from . import _revisions


def around(text, place):
    path, lineage, _ = place
    heads = list(reading.headings(text))
    names = reading.titles(lineage) if lineage else []
    if lineage and not any(list(h.lineage) == names for h in heads):
        raise ValueError("unknown heading " + lineage)
    # Read the parent whole, including nested siblings. At the top level
    # read the neighboring sections. A keyed part has its own exact citers.
    if not names:
        within = [h.title for h in heads if len(h.lineage) == 1]
    elif len(names) == 1:
        roots = [h.title for h in heads if len(h.lineage) == 1]
        at = roots.index(names[0])
        within = roots[max(0, at - 1):at + 2]
    else:
        within = [reading.MARK.join(names[:-1])]
    sections = {reading.MARK.join(names[:i]) for i in range(1, len(names) + 1)}
    for h in heads:
        title = reading.MARK.join(h.lineage)
        if any(title == root or reading.beneath(title, root) for root in within):
            sections.add(title)
    result = [(path, None, None)] + [(path, title, None) for title in sorted(sections)]
    rows = search.markdown_lines(text)
    parts = search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search.markdown_headings(rows))
    result.extend((path, title, key) for title, key, _, _ in parts if title in sections)
    if place[2] and place not in result:
        raise ValueError("unknown part " + place[2])
    return list(dict.fromkeys(result))


def operative_problems(path, text, citations):
    """Resolve current destinations with the same draft and baseline rules as the heading check."""
    root = Path.cwd()
    kept = evidence.uncommitted_changes(root) if evidence.is_applying(text) else evidence.kept_changes(root, text)
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, a destination the kept changes removed resolves in the copy
    earlier = evidence.before(root) if kept else None
    head = earlier.tree if earlier else None
    drafts = _check_citations.draft_readings(text, root, head)
    offsets = [0]
    for line in text.split("\n"):
        offsets.append(offsets[-1] + len(line) + 1)
    files = {}
    for c in citations:
        target = c.file
        source = Path(target)
        if source.is_absolute() or ".." in source.parts or source.resolve() != source.absolute():
            yield [path, c.line, target, c.written, "indirect target"]
            continue
        at = offsets[c.line - 1]
        draft = next((d for d in drafts if d["start"] <= at < d["end"]), None)
        if draft and (draft["own"] == (target, c.path) or any(a <= at < b for a, b in draft["skip"])):
            continue
        other = draft["files"].get(target) if draft else None
        if other is None:
            key = (target, c.path)
            if key not in files:
                found, note = evidence.citation_file(target, root, c.path or "", head, kept)
                files[key] = (spec_text.read(found) if found is not None else None, note)
            other, note = files[key]
            if other is None:
                yield [path, c.line, target, c.written, note]
                continue
        if c.path:
            count = sum(reading.MARK.join(h.lineage) == c.path for h in reading.headings(other))
            if count != 1:
                yield [path, c.line, target, c.path, "ambiguous heading" if count else "missing heading"]
                continue
        if c.selector:
            rows = search.markdown_lines(other)
            parts = search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search.markdown_headings(rows))
            count = sum(key == c.selector and (not c.path or title == c.path) for title, key, _, _ in parts)
            if count != 1:
                yield [path, c.line, target, c.selector, "ambiguous part" if count else "missing part"]


def reference_problems(path, text):
    heads = list(reading.headings(text))
    operative = []
    for c in reading.citations(text):
        target = c.file or path
        if not c.file and (not c.lineage or c.lineage[0] not in evidence.SECTIONS):
            continue
        if c.lineage and c.lineage[0] in (evidence.LOG, "Steering Decisions", "Name Bindings"):
            continue
        if any(h.title in (evidence.LOG, "Steering Decisions", "Name Bindings") and h.line < c.line < h.subtree_ends
               for h in heads):
            continue
        if not evidence.is_plans_folder(Path(target).parent):
            if c.file and not target.endswith("/") and not evidence.is_working_file(target):
                operative.append(c)
            continue
        source = Path(target)
        if (source.resolve() != source.absolute() or source.is_absolute()
                or not source.is_file() or source.suffix != ".md"):
            yield [path, c.line, target, c.written, "missing target"]
            continue
        other = text if target == path else evidence.expanded(source.read_text(encoding="utf-8"))
        if c.selector:
            key = c.selector.split(": ", 1)[-1]
            if c.path in ("Design Goals", "Design Plan Steps") and c.selector.startswith("Name: "):
                plan = evidence.read_plan(other)
                names = {"Design Goals": plan["goals"], "Design Plan Steps": [s["name"] for s in plan["steps"]] + list(plan["objectives"])}
                n = names[c.path].count(key)
                if n != 1:
                    yield [path, c.line, target, c.selector, "ambiguous" if n else "missing"]
                continue
            if not evidence.holds_part(other, c.path, c.selector):
                yield [path, c.line, target, c.selector, "missing part"]
        elif c.path and c.path not in spec_text.lineages(other):
            yield [path, c.line, target, c.path, "missing heading"]
    if operative:
        yield from operative_problems(path, text, operative)


def open_work(design, proposed, problems):
    overlaps, refs = [], []
    for name, fields, _, text in evidence.read_designs(design.parent):
        if dict(fields).get("Status") in evidence.FINISHED:
            continue
        path = (design.parent if "/" not in name else design.parent.parent) / (name + ".md")
        rel = path.relative_to(Path.cwd()).as_posix()
        try:
            text = evidence.expanded(text)
            refs.extend(reference_problems(rel, text))
            if path != design:
                for p in _decisions.places_of(text):
                    for q in proposed:
                        if _decisions.overlaps(p, q):
                            overlaps.append([rel, evidence.cite(p), evidence.cite(q)])
        except (ValueError, OSError) as error:
            problems.append([rel, str(error)])
    return overlaps, refs


def reach(design, data):
    text = design.read_text(encoding="utf-8")
    kept = evidence.kept_changes(Path.cwd(), text) if not evidence.is_applying(text) else []
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # kept changes stand in the files, so the reach is read before them, from the last commit or the copy
    earlier = evidence.before(Path.cwd(), design) if kept else None
    if kept and not earlier:
        raise ValueError("nothing kept the files before the kept work, neither a last commit nor a copy")
    baseline = earlier.commit if earlier else None
    if data.get("baseline", baseline) != baseline:
        raise ValueError("requested commit differs from the design's reading")
    target = search.COMMITTED_OPERATIVE if earlier else search.CURRENT_OPERATIVE
    if not isinstance(data.get("places"), list) or not data["places"]:
        raise ValueError("expected proposed places")
    proposed = [evidence.place_of(reading.code_span(p.strip(chr(96)))) for p in data["places"]]
    if not all(proposed):
        raise ValueError("invalid proposed place")
    problems, found, code = [], {}, {}
    overlaps, refs = open_work(design, proposed, problems)
    root = Path.cwd()
    tree = earlier.tree if earlier else root

    def read(p):
        if not p or not (root / p).resolve().is_relative_to(root):
            raise ValueError("expected a project file")
        return (tree / p).read_bytes().decode("utf8")

    def add(p, why):
        found.setdefault(evidence.cite(p), set()).add(why)

    def across(response, why, complete="complete"):
        if response.completeness != complete:
            problems.append([why, response.completeness])
        for raw in response.places:
            other = evidence.search_place(raw)
            if not other:
                problems.append([why, str(raw)])
                continue
            add(other, why)
            if other[0].endswith(".md"):
                for neighbour in around(read(other[0]), other):
                    add(neighbour, why + " context")

    engine = search.search_of(root, target=target, commit=baseline)
    try:
        for p in proposed:
            path = p[0]
            try:
                source = read(path)
                add(p, "proposed")
                bases = around(source, p)
                for parent in Path(path).parents:
                    index = (parent / "index.md").as_posix()
                    if (tree / index).is_file():
                        add((index, None, None), "index")
                for c in reading.citations(source):
                    add((c.file or path, c.path or None, c.selector), "local" if not c.file else "dependency")
                for base in bases:
                    add(base, "context")
                    across(engine.citers(evidence.cite(base).strip(chr(96)), []), "citer")
                if not path.endswith(".md"):
                    code[path] = range(1, len(source.splitlines()) + 1)
            except (OSError, ValueError, KeyError, search.CannotSearch) as error:
                problems.append([path, str(error)])
        for term in data.get("wording", []):
            across(engine.terms(term), "wording")
        for meaning in data.get("meaning", []):
            across(engine.meaning(meaning, [], start=1, limit=20), "ranked meaning", "ranked")
        if code:
            if earlier:
                scripts = {p: read(p) for p in tree.tracked() if p.endswith(".py") and not evidence.is_working_file(p)}
                related = search.script_reach(root, code, scripts)
                if any(not p.endswith(".py") for p in code):
                    problems.append(["earlier non-Python callers require separate reading"])
            else:
                related = search.zoom_out_reach(root, code, code=str(evidence.PLANS).endswith("/implement-specs"))
            for path in sorted(related):
                add((path, None, None), "unit, caller or dependency")
    finally:
        engine.close()
    if not data.get("wording") or not data.get("meaning"):
        problems.append(["wording or meaning unasked"])
    if refs:
        problems.append(["unresolved current references", len(refs)])
    names = evidence.read_plan(text)["goals"]
    goals = data.get("goals", names)
    if not isinstance(goals, list) or not goals or any(g not in names for g in goals):
        raise ValueError("expected applicable goals of this design")
    result = {"baseline": baseline or (earlier.name if earlier else "current operative files"), "open designs": overlaps, "unresolved": refs,
              "Assignments": [{"Place": p, "Goals": goals} for p in sorted(found)],
              "directions": {p: sorted(v) for p, v in found.items()}, "limits": problems}
    return result


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
def show_proposed_reach(value):
    try:
        result = reach(_revisions.design_at(value[0]), _revisions.request(value[1]))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return int(bool(result["limits"]))
    except (OSError, ValueError, KeyError, TypeError, search.CannotSearch, search.NotServed) as error:
        print("Incomplete reach:", error)
        return 1

"""Check citations for design documents."""

import design_evidence
from . import _canon_tables as design_canon_tables
from . import _stand_step as design_stand_step
from pathlib import Path
import spec_text
import layout
import reading


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back
def check_citations(proposal, root, kept=(), extra=""):
    """-> [(ok, path, target, note)] for each cross-file reference, in order, of the proposal and of extra, the file it
    names found and read by citation_file, or, for a reference a step's Draft makes, as draft_readings reads it."""
    text = spec_text.read(Path(proposal)).replace("\r\n", "\n")
    if design_evidence.is_design(Path(proposal)):
        text = design_evidence.review_text(text)
    text += "\n" + extra
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, a heading the kept changes removed resolves in the copy
    earlier = design_evidence.before(root) if kept else None
    head = earlier.tree if earlier else None
    seen, results = set(), []
    readings = draft_readings(text, root, head) if design_evidence.is_design(Path(proposal)) else []
    # a record reference's [...] selector names a record; only its section resolves here. A reference is read once for
    # each place it stands in, a Draft's Place or its Snippet, or another part of the design
    for at, path, target in design_evidence.cross_file_citations(text):
        within = next((rd for rd in readings if rd["start"] <= at < rd["end"]), None)
        if within is not None and any(a <= at < b for a, b in within["skip"]):
            continue
        key = (path, target, id(within) if within is not None else None)
        if key in seen:
            continue
        seen.add(key)
        if within is not None:
            p = path.lstrip("/")
            if (p, target) == within["own"]:
                results.append((True, path, target, "the place its step's Draft creates"))
                continue
            if p in within["files"]:
                found = spec_text.lineages(within["files"][p])
                if target not in found:
                    results.append((False, path, target, design_evidence.citation_miss(target, found)))
                    continue
                stands, _ = design_evidence.citation_file(path, root, target, head, kept)
                results.append((True, path, target, "" if stands is not None and target in spec_text.lineages(spec_text.read(stands)) else
                                "a heading the design's Drafts create" if stands is not None else
                                "a heading in a file the design's Drafts create"))
                continue
        target_file, note = design_evidence.citation_file(path, root, target, head, kept)
        if target_file is None:
            results.append((False, path, target, note))
            continue
        found = spec_text.lineages(spec_text.read(target_file))
        results.append((True, path, target, "") if target in found else
                       (False, path, target, design_evidence.citation_miss(target, found)))
    return results


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
def draft_readings(text, root, head=None):
    """-> a reading for each place a step's Draft refers from, {"start", "end", "files", "own", "skip"}, its offsets in
    the design's text: its Place, read in the files as the steps before it leave them, "own" the place its Draft
    creates where it stands and those files hold none, so the Place of a place the step creates resolves; and its
    Snippet, read in the
    files as its own step and the steps before it leave them, a fixture's Snippet a Draft of the fixture files holds
    skipped, its contents no references to resolve; the files those stood_steps gives."""
    starts = [0] + [i + 1 for i, c in enumerate(text) if c == "\n"] + [len(text) + 1]
    out = []
    for s, before, after, drafts, outside in design_stand_step.stood_steps(text, root, head):
        for d, where in drafts + [(d, None) for d in s["drafts"] if id(d) in outside]:
            made = isinstance(where, tuple) and (d["path"] not in before or (
                d["lineage"] is not None and d["lineage"] not in spec_text.lineages(before[d["path"]])))
            out.append({"start": starts[d["place_line"]], "end": starts[d["place_line"] + 1], "files": before,
                        "own": (d["path"], d["lineage"]) if made else None, "skip": []})
            if not d["lines"]:
                continue
            first = min(d["lines"])
            skip = []
            if d["info"] == layout.MARKDOWN_INFO:
                selected = None
                if isinstance(where, tuple) and d.get("selector") and d["lineage"] == "Test Fixtures":
                    selected = reading.parse_citation(d["place"]).part[0][1]
                source = head if head is not None else Path(root)
                for start, end, literals in design_canon_tables.fixture_examples(d["path"], d["text"], after, source, selected):
                    begin = starts[first + 1 + start]
                    finish = starts[first + 1 + end]
                    if literals is None:
                        skip.append((begin, finish))
                    else:
                        skip.extend((begin + at, begin + at + 1)
                                    for at, held in reading.spans(text[begin:finish]) if held in literals)
            out.append({"start": starts[first], "end": starts[max(d["lines"]) + 1], "files": after, "own": None,
                        "skip": skip})
    return out

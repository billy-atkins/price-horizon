"""Briefs for design documents."""

import design_evidence
from . import _assessments as design_assessments
from . import _cold_parts_problems as design_cold_parts_problems
from . import _comparisons as design_comparisons
from . import _current_support as design_current_support
from . import _stamp_problems as design_stamp_problems
from . import _with_entry as design_with_entry
from pathlib import Path
import spec_text
import json
import re
import reading


# @canon-spec: specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep
# @canon-spec: specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief
# @canon-spec: specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § Research Assignment
def research_brief(design, text, plan, entries, root, selection):
    """Fill the canonical brief for a selected share with the current assignments and evidence."""
    if not isinstance(selection, dict) or set(selection) - {
            "Number", "Research Scope", "Cause", "Assignments", "Searches", "Share"}:
        raise ValueError("expected a research selection with known fields")
    scope, cause = selection.get("Research Scope"), selection.get("Cause")
    pairs = selection.get("Assignments", [])
    searches, share = selection.get("Searches", []), selection.get("Share", [])
    first = design_with_entry.next_count(text, design_evidence.JUDGMENT)
    number = selection.get("Number", first)
    if type(number) is not int or number < first or design_evidence.report_file(design, design_evidence.JUDGMENT, number).exists():
        raise ValueError("expected an unused report number")
    if scope not in ("initial sweep", "focused research") or not isinstance(cause, str) or not cause.strip():
        raise ValueError("expected Research Scope and Cause")
    for rows in (share, searches):
        if not isinstance(rows, list) or any(not isinstance(x, str) or not x.strip() for x in rows):
            raise ValueError("expected a list of nonempty lines")
    if not isinstance(pairs, list) or not (pairs or searches):
        raise ValueError("expected a direct assignment or a search")
    among = design_evidence.binding(entries, design)
    if scope == "focused research" and not design_evidence.research_indexes(design, entries, among) and not design_evidence.major_starts(entries):
        raise ValueError("the first sweep must be initial")
    views, assignments, comparisons, readings, state = [], {}, {}, {}, None
    for pair in pairs:
        if not isinstance(pair, dict) or not {"Place", "Goals"} <= set(pair) <= {"Place", "Goals", "Comparison Only"}:
            raise ValueError("each assignment takes Place and Goals, and Comparison Only where a comparison is asked for")
        area = design_evidence.place_of(pair["Place"]) if isinstance(pair["Place"], str) else None
        goals = pair["Goals"]
        if (not area or area in assignments or not isinstance(goals, list) or not goals
                or not all(isinstance(g, str) and g in plan["goals"] for g in goals)
                or len(goals) != len(set(goals))):
            raise ValueError("invalid or duplicate place or goal")
        if scope == "initial sweep" and set(goals) != set(plan["goals"]):
            raise ValueError("an initial sweep must assign every goal at each place")
        compared = pair.get("Comparison Only", [])
        if not isinstance(compared, list) or not all(g in goals for g in compared) or len(compared) != len(set(compared)):
            raise ValueError("Comparison Only takes goals of its own assignment")
        if compared and scope == "initial sweep":
            raise ValueError("comparison-only assignments require focused research")
        row = assignments[area] = {"Place": design_evidence.cite(area), "Goals": goals}
        if compared:
            row["Comparison Only"] = compared
        for goal in goals:
            state = state or research_state(design, text, plan, entries, among, root, False)
            view = design_evidence.research_view(plan, state, goal, area, goal in compared)
            packet = view["handoff"]
            if goal in compared and not packet.get(design_evidence.COMPARISONS):
                raise ValueError("no change to compare with a finished answer for %s at %s" % (goal, design_evidence.cite(area)))
            comparisons.update((item["Comparison"], item) for item in packet.get(design_evidence.COMPARISONS, []))
            readings.update(packet.get("readings", {}))
            views.append({"Place": design_evidence.cite(area), "Goal": goal, "evidence": view})
    handoff = {"Assignments": list(assignments.values()), design_evidence.COMPARISONS: list(comparisons.values()), "readings": readings}
    evidence = "none"
    if views:
        filename = design_evidence.design_folder(design) / "scratch" / "research" / (design_evidence.input_key(views) + ".json")
        design_evidence.save_attempt(filename, views)
        evidence = design_evidence.rel_to(filename, root)
    fields = {"Design": design_evidence.rel_to(design, root), "Report": design_evidence.rel_to(design_evidence.report_file(design, design_evidence.JUDGMENT, number), root),
              "Entry": "%s-%d" % (design_evidence.JUDGMENT, number), "Research Scope": scope, "Cause": cause,
              "Assigned places and goals": json.dumps(handoff, ensure_ascii=False) if pairs else "none",
              "Change evidence": evidence, "Share": "\n".join(share) or "none",
              "Searches": "\n".join(searches) or "none"}
    home = "specs/methodology/design-workflow/cold-agent-briefs.md"
    body = design_evidence.section(spec_text.canon_texts()[home], "A Research Brief") or ""
    template = re.search(r"^```text\n(.*?)\n```$", body, re.M | re.S)
    if not template:
        raise ValueError("missing research brief")
    def fill(match):
        name = match[1]
        if name not in fields:
            raise ValueError("unexpected research brief field " + name)
        return name + ": " + fields.pop(name)
    result = re.sub(r"^([^:\n]+): \{[^\n]*\}$", fill, template[1], flags=re.M)
    if fields:
        raise ValueError("missing research brief fields: " + ", ".join(fields))
    return result


# @canon-spec: specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep
def show_research(value):
    """Reconstruct the selected answer without reading a previous derived file."""
    filename, goal, citation = value
    design = design_evidence.design_file(filename)
    if design is None:
        return 2
    area = design_evidence.place_of(reading.code_span(citation.strip("`")))
    _, fields, _, text = design_evidence.read_design(design)
    entries, plan, root = design_evidence.log_entries(text), design_evidence.read_plan(text), design_evidence.repo_root()
    if goal == "@brief":
        try:
            selection = json.loads(Path(citation).read_text(encoding="utf-8-sig"), object_pairs_hook=design_evidence.unique_evidence_fields)
            print(research_brief(design, text, plan, entries, root, selection))
        except (OSError, ValueError) as error:
            print("Cannot prepare research brief: " + str(error))
            return 1
        return 0
    if not area or goal not in plan["goals"]:
        print("Expected a current goal and one place")
        return 2
    frozen = dict(fields).get("Status") in ("applying", "directed", "complete") or design_evidence.captured_research(text)
    unavailable = frozen and design_evidence.validation(text, fields)[0] != "validated"
    if unavailable:
        print("Missing or changed approval evidence")
    saved = design_evidence.read_entries(entries, design_evidence.steer_changes(text), design)
    if unavailable:
        result = {"answers": [], "gaps": ["No verified approval snapshot"], "frozen": True}
    else:
        result = design_evidence.research_view(plan, research_state(design, text, plan, entries, saved, root, frozen), goal, area)
    if dict(fields).get("Status") in ("applying", "directed"):
        live = research_state(design, text, plan, entries, design_evidence.binding(entries, design), root, False)
        result["live"] = design_evidence.research_view(plan, live, goal, area)
    filename = design_evidence.fingerprint([goal, design_evidence.cite(area)]) + ".json"
    design_evidence.save_attempt(design_evidence.design_folder(design) / "scratch" / "research" / filename, result)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    selected = result["answers"]
    return int(bool(result["gaps"]) or not selected or any(row["decision"] != "verified" for row in selected))


def research_state(design, text, plan, entries, among, root, frozen):
    """Read the reports and run their searches once, for every question asked of the same design and files.

    Keep the approved answer independent of work still to do in the applying design."""
    ctx = design_comparisons.research_context(design, text, root) if not frozen else {
        "root": root, "kept": False, "kept_paths": (), "approved": design_current_support.approval_routes(design, text)}
    body = design_evidence.carried_forward(design_evidence.frame_parts(text))
    details, issues, notes = [], [], []
    if body and "**Links:**" in body:
        _, _, issues = design_assessments.linked_research(design, text, plan, design_evidence.question_links(body), details=details, ctx=ctx, frozen=frozen)
    reports = []
    for i in design_evidence.research_indexes(design, entries, among):
        kind, number, _ = entries[i]
        path = design_evidence.report_file(design, kind, number)
        if not path.is_file() or design_stamp_problems.stamp_problems(root, text, kind, entries[:i], path):
            issues.append("missing or unverified report " + str(path))
            continue
        rep = design_evidence.load_report(design, kind, number)
        if design_cold_parts_problems.cold_parts_problems(rep, kind):
            issues.append("unverified hand-back " + str(path))
            continue
        reports.append((design_evidence.rel_to(path, root), rep))
    work = None
    if design_comparisons.has_research_inputs(reports, design, text):
        details.clear()
        try:
            work = design_comparisons.checked_work(design, text, plan, reports, ctx, frozen=frozen)
            work.combine({}, details)
            issues += work.gaps
            notes = work.notes
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
    else:
        design_current_support.current_support(plan, reports, ctx, details, frozen=frozen)
    first = not reports and not design_evidence.major_starts(entries)
    return {"answers": details, "gaps": issues, "notes": notes, "frozen": frozen, "work": work, "first": first}

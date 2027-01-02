"""Research view for design documents."""

from . import _carried_forward as design_carried_forward
from . import _part_span as design_part_span
from . import _report_fields as design_report_fields
from . import _vocabulary as design_vocabulary
import re
import reading


def research_view(plan, state, goal, area, compare=False):
    """Select one question's answers and assignment from the research already read, with the comparisons offered."""
    details, work = state["answers"], state["work"]
    selected = [row for row in details if row["goal"] == goal and design_report_fields.covers(design_report_fields.place_of(row["area"]), area)]
    selected = [row for row in selected if not any(row["area"] != other["area"] and
                design_report_fields.covers(design_report_fields.place_of(row["area"]), design_report_fields.place_of(other["area"])) for other in selected)]
    result = {"answers": selected, "gaps": state["gaps"], "notes": state["notes"], "frozen": state["frozen"]}
    if work:
        result.update(work.view())
        result["handoff"] = work.handoff(goal, area, compare)
    else:
        goals = plan["goals"] if state["first"] else [goal]
        result["handoff"] = {"Assignments": [{"Place": design_report_fields.cite(area), "Goals": goals}]}
    return result


def with_admissions(text, part):
    """-> a design's text with its frame's Question Links written as given, in place of the research it carries forward
    under either title or, where it carries none, right after its Assessed Areas; None where the frame holds neither."""
    heads = {h.title: h for h in reading.headings(text) if h.level == 3 and h.lineage[0] == "The Design Frame"}
    held, areas = design_carried_forward.carried_forward(heads), heads.get("Assessed Areas")
    if not held and not areas:
        return None
    start, end = (held.line, held.subtree_ends) if held else (areas.subtree_ends, areas.subtree_ends)
    lines = text.split("\n")
    return "\n".join(lines[:start - 1] + part.split("\n") + [""] + lines[end - 1:])


def at_place(evidence, place):
    """Most specific covering verdict, independently for each goal. Keep explicit none for shadowing."""
    selected = {}
    for (area, goal), verdict in evidence.items():
        if design_report_fields.covers(area, place) and (goal not in selected or design_report_fields.covers(selected[goal][0], area)):
            selected[goal] = (area, verdict)
    return {goal: verdict for goal, (_, verdict) in selected.items()}


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def own_at(evidence, place):
    """-> {goal: verdict} the place holds of its own, given at that place itself, none it inherits among them."""
    return {goal: verdict for (area, goal), verdict in evidence.items() if area == place}


def contributions(evidence, place):
    """-> {goal: verdict} of the verdicts the place holds of its own whose impact is other than `none`."""
    return {goal: verdict for goal, verdict in own_at(evidence, place).items() if verdict[0] - {"none"}}


def combined_impact(verdicts):
    """-> the impacts, other than `none`, of the verdicts a place holds by goal."""
    return set().union(*(impact for impact, _ in verdicts.values())) - {"none"}


def declined_places(text):
    """-> the places an item of the Out of Scope, or of the Impact on the Application Specs, names after its lead-in."""
    items = (design_part_span.section(text, "Out of Scope") or "") + "\n" + (design_part_span.section(text, design_vocabulary.IMPACT) or "")
    return {design_report_fields.place_of(m.group(1)) for m in design_report_fields.LEAD_IN_PLACE.finditer(items)}


def beside_records(lines):
    """-> (the lines before, the lines after) the Records field a section's lines hold, the builder's own prose, blank
    lines at their ends aside; a section holding none is prose whole, but for `Not yet stated.`."""
    start = next((n for n, l in enumerate(lines) if l.startswith("**Records:**")), None)
    if start is None:
        before, after = [l for l in lines if l.strip() != design_vocabulary.NOT_YET_STATED], []
    else:
        end = next((n for n in range(start + 1, len(lines)) if lines[n].strip() and not re.match(r"\s|- \*\*Area:\*\*", lines[n])),
                   len(lines))
        before, after = lines[:start], lines[end:]
    return tuple("\n".join(part).strip("\n").split("\n") + [""] if any(l.strip() for l in part) else [] for part in (before, after))


def names_of_text(value):
    """-> the items of a list field's value as the one reader gives it, one to a line, backticks and list markers aside."""
    return [l.strip(" -`") for l in str(value or "").split("\n") if l.strip(" -`")]

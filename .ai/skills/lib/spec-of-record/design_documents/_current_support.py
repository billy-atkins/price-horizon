"""Current support for design documents."""

import design_evidence
import constructs
import json


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def earlier_research(design, text, plan, entries, root):
    """-> (sources, eligible, judged_names) of the research each major version of a design bound: sources each report's
    path to (its entry's index, its file, the report read); eligible each (major, area, goal record) to the path of the
    last report judging it in that major; judged_names the same key to the goal's spelling there."""
    sources, eligible, judged_names = {}, {}, {}
    for end in design_evidence.major_starts(entries) + [len(entries)]:
        for i in design_evidence.read_entries(entries[:end], design_evidence.steer_changes(text), design):
            kind, n, _ = entries[i]
            path = design_evidence.report_file(design, kind, n)
            if not path.is_file():
                continue
            rel = design_evidence.rel_to(path, root)
            rep = design_evidence.load_report(design, kind, n)
            sources[rel] = (i, path, rep)
            for a in rep["records"]["Read Assessments"]:
                for goal in (design_evidence.names_of_text(a.get("Goals")) or [v.get("Goal") for v in design_evidence.assessment_verdicts(a)]):
                    resolved = design_evidence.resolve_report_name(plan, "goal", goal, design_evidence.report_version(rep))
                    record = resolved[0] if resolved else goal
                    eligible[design_evidence.entry_version(entries[i])[0], design_evidence.place_of(a.get("Area", "")), record] = rel
                    judged_names[design_evidence.entry_version(entries[i])[0], design_evidence.place_of(a.get("Area", "")), record] = (
                        resolved[1] if resolved else goal)
    return sources, eligible, judged_names


def report_set(value):
    return {value} if isinstance(value, str) else set(value)


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Effective Impact
def combine_answer(evidence, key, impacts, path):
    """Keep every contributor, including an explicit exception to a broader judgment."""
    previous, paths = evidence.get(key, (set(), ()))
    impacts = previous | set(impacts)
    paths = report_set(paths) | {path}
    evidence[key] = (impacts - {"none"} or {"none"}, path if len(paths) == 1 else frozenset(paths))


def approval_routes(design, text):
    path = next((p for p in design_evidence.receipt_paths(text) if p.parent.parent == design_evidence.design_folder(design).resolve()), None)
    if path is None or not path.is_file():
        return {}
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return saved if isinstance(saved, dict) else {}


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def carries_search(search, original_goal):
    """Evaluate carry eligibility in the version that owns the search."""
    table = design_evidence.draft_decision_table("Research Carried Forward", design_evidence.AREA_HOME[0], level=3)
    facts = {"Assigned to original goal?": original_goal in design_evidence.names_of_text(search.get("Goals")),
             "Navigation?": design_evidence.navigation(search)}
    return constructs.evaluate(*table, ["Carry search?"], facts)["Carry search?"] == "true"


def answer_detail(path, area, goal, verdict, routes, why, basis, since=None):
    return {"goal": goal, "area": design_evidence.cite(area), "question": verdict["Goal"], "report": path,
            "impact": design_evidence.names_of_text(verdict["Impact"]), "reason": verdict.get("Reason"), "basis": basis,
            "context": verdict.get("Context"), "facts": verdict.get("Search Evidence"),
            "routes": routes, "decision": why or "verified", **({"since": since} if since else {})}


def discovery_routes(reports, area, question, ctx, frozen):
    """Find surviving ways to the same question, including hits new to a different share."""
    routes = []
    for path, rep in reports:
        if design_evidence.directly_assigned(rep, area, question):
            routes.append(path + " direct")
        for search in rep["records"]["Searches"]:
            if design_evidence.navigation(search) or question not in design_evidence.names_of_text(search.get("Goals")):
                continue
            if frozen:
                recorded = ctx.get("approved", {}).get(path, {}).get(search["Search"])
                if recorded is None:
                    continue
                places = [design_evidence.place_of(p) for p in recorded]
            else:
                places, nothing, why, _ = design_evidence.run_search(search, ctx)
                if why or nothing:
                    continue
            if any(design_evidence.covers(area, hit) or design_evidence.covers(hit, area) for hit in places):
                routes.append(path + " " + search["Search"])
    return routes


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def current_support(plan, reports, ctx, details, *, frozen=False):
    """Detail the effective answer for each place and question of reports that saved no inputs, with what has changed
    since it was given. Each stands. A verdict kept_verdicts passes over is no answer and is left out."""
    latest = {}
    for path, rep in reports:
        for area, verdict in design_evidence.kept_verdicts(rep):
            goal = design_evidence.resolve_report_name(plan, "goal", verdict.get("Goal"), design_evidence.report_version(rep))
            if goal and goal[1] and area:
                latest[area, goal[1]] = path, rep, verdict
    for (area, goal), (path, rep, verdict) in latest.items():
        if "Context" not in verdict and "Search Evidence" not in verdict:
            # Earlier reports retain their original reading within the plan that took them up.
            details.append(answer_detail(path, area, goal, verdict, [], "historical evidence only", "original plan"))
            continue
        routes = discovery_routes(reports, area, verdict["Goal"], ctx, frozen)
        details.append(answer_detail(path, area, goal, verdict, routes, None, "current judgment",
                                     design_evidence.check_answer(rep, area, verdict, ctx, frozen)))

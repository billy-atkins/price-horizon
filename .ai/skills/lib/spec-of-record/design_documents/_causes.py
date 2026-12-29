"""Causes for design documents."""

import record_types

import design_evidence
import constructs
from . import _assessments as design_assessments
from . import _comparisons as design_comparisons
from . import _coverage as design_coverage
from . import _current_support as design_current_support
from . import _fold_verdicts as design_fold_verdicts
from . import _report_research as design_report_research
from . import _research_inputs as design_research_inputs
import spec_text
import re
import reading


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments
def cause_problems(rep, ctx, design, entries, named):
    """Check first and repeated verdicts against eligible earlier answers. For a comparison or direct loss,
    replay verifies each assignment against its protected source. Another replacement names the builder's choice, which
    its assignment of a full reading makes, or a finding no earlier report the verdict supersedes could have weighed."""
    if ctx["kind"] != design_evidence.JUDGMENT or not rep["records"]["Read Assessments"]:
        return []
    root, by_area = ctx["root"], {}
    plan = design_evidence.read_plan(ctx["design_text"])
    admitted, _, _ = design_coverage.admitted_research(design, ctx["design_text"], plan)
    for (area, name), (_, source) in admitted.items():
        for i, (k, n, _) in enumerate(entries):
            if k == design_evidence.JUDGMENT and design_evidence.rel_to(design_evidence.report_file(design, k, n), root) in design_current_support.report_set(source):
                identity = design_evidence.resolve_report_name(plan, "goal", name, design_evidence.report_version(rep))
                if identity:
                    by_area.setdefault((design_evidence.place_key(area), identity[0]), []).append(
                        (i, design_evidence.rel_to(design_evidence.report_file(design, k, n), root), design_evidence.load_report(design, k, n)))
    for i in design_evidence.research_indexes(design, entries, design_evidence.binding(entries, design)):
        k, n, _ = entries[i]
        erep = design_evidence.load_report(design, k, n)
        for p, verdict in design_evidence.kept_verdicts(erep):
            if p:
                identity = design_evidence.resolve_report_name(plan, "goal", verdict.get("Goal"), design_evidence.report_version(erep))
                if identity:
                    by_area[design_evidence.place_key(p), identity[0]] = [(i, design_evidence.rel_to(design_evidence.report_file(design, k, n), root), erep)]
    out = []
    findings = design_research_inputs.research_findings(design, ctx["design_text"], root, entries, named)

    table = design_evidence.draft_decision_table("Of a Report Holding Read Assessments",
                                 "specs/methodology/working-files/checks-report/what-the-design-script-checks.md", level=3)

    def chosen(area, goal):
        """Whether the report's assignment gives the goal a full reading at the place."""
        for row in assigned if isinstance(assigned, list) else []:
            row = design_evidence.as_record(row)
            where = design_evidence.place_of(row.get("Place", ""))
            if (where and (design_evidence.covers((where[0], where[1], None), area) or design_evidence.beneath(where, area))
                    and goal in design_evidence.names_of_text(row.get("Goals", "")) and goal not in design_evidence.names_of_text(row.get("Comparison Only", ""))):
                return True
        return False

    assigned = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}.get("Assignments")

    def why_not(cause, area, goal, epath, erep):
        choice = qualifies = available = False
        if cause == design_research_inputs.BUILDERS_CHOICE:
            choice = chosen(area, goal)
            refusal = "names the builder's choice, and its assignments give %s no full reading there" % goal
        else:
            place = design_evidence.place_of(reading.code_span(cause.strip("`")))
            if not place or place[1] != "Findings" or not (place[2] or "").startswith("Finding: "):
                return "names %s, neither `%s` nor a finding named as a place" % (cause, design_research_inputs.BUILDERS_CHOICE)
            fpath, key = place[0], place[2][len("Finding: "):]
            qualifies = (fpath, key) in findings
            available = fpath == epath or fpath in design_evidence.earlier_paths(erep)
            refusal = ("names a finding of %s, which %s could have weighed, its Earlier Reports naming it" % (fpath, epath)
                       if qualifies else "names no qualifying finding of a current check or returned round: %s, %s" %
                       (fpath, key))
        facts = {"Builder's choice assigned?": choice, "Qualifying finding?": qualifies, "Already available?": available}
        return None if constructs.evaluate(*table, ["Cause counts?"], facts)["Cause counts?"] == "true" else refusal

    for assessment in rep["records"]["Read Assessments"]:
        area = design_evidence.place_of(assessment.get("Area", ""))
        for verdict in design_evidence.assessment_verdicts(assessment):
            cause = verdict.get(design_evidence.ASSESSED_AGAIN_FOR, "").strip().strip("`")
            if "Answers" in verdict or cause.startswith("loss-"):
                if not design_evidence.modern_research(rep):
                    out.append((design_evidence.CAUSE_RULE, "an assigned answer requires a research assignment"))
                continue
            identity = design_evidence.resolve_report_name(plan, "goal", verdict.get("Goal"), design_evidence.report_version(rep))
            earlier = by_area.get((design_evidence.place_key(area), identity[0]), []) if area and identity else []
            if not earlier:
                if design_evidence.ASSESSED_AGAIN_FOR in verdict:
                    out.append((ctx["rule"]("Read Assessments"), "a first verdict cannot name a replacement cause"))
            elif not cause:
                out.append((design_evidence.CAUSE_RULE, "Read Assessment %s assesses again an Area %s already assess%s, and names no cause in its %s: "
                            "name `%s` where this reading was assigned whole, or the finding that shows the answer wrong"
                            % (design_evidence.cite(area), ", ".join(e[1] for e in earlier), "es" if len(earlier) == 1 else "", design_evidence.ASSESSED_AGAIN_FOR,
                               design_research_inputs.BUILDERS_CHOICE)))
            else:
                reasons = dict.fromkeys(why_not(cause, area, verdict.get("Goal"), *entry[1:]) for entry in earlier)
                out += [(design_evidence.CAUSE_RULE, "Read Assessment %s %s" % (design_evidence.cite(area), why)) for why in reasons if why]
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def union_coverage_problems(root, design, design_text, entries, ctx=None, among=None, approval=None, shown=None):
    """Hold every place the research was pointed at, and every place referring to a place to change when it was read, to
    a judgment. A match first appearing since is told in shown and owes none. Navigation contributes no proof."""
    shown = [] if shown is None else shown
    idx = design_evidence.research_indexes(design, entries, design_evidence.binding(entries, design)) if among is None else among
    reports = [(design_evidence.rel_to(design_evidence.report_file(design, entries[i][0], entries[i][1]), root),
                design_evidence.load_report(design, entries[i][0], entries[i][1])) for i in idx]
    plan = design_evidence.read_plan(design_text)
    if ctx is None:
        fields = dict(design_evidence.read_design(design)[1])
        kept = [] if design_evidence.over_applied(entries) else design_evidence.kept_changes(root, design_text)
        ctx = {"ground": design_evidence.search_ground(root, design_evidence.rel_to(design, root), design_text, sorted(design_evidence.step_places(design_text)), kept),
               "kept": bool(kept), "root": root,
               "steps": design_evidence.step_lines(design_text), "design_rel": design_evidence.rel_to(design, root)}
    body = design_evidence.carried_forward(design_evidence.frame_parts(design_text)) or ""
    if "**Links:**" in body:
        evidence, renewed, issues = design_assessments.linked_research(design, design_text, plan, design_evidence.question_links(body), ctx=ctx)
    else:
        evidence, renewed, issues = design_coverage.admitted_research(design, design_text, plan)
    if not reports and not renewed and not design_comparisons.has_research_inputs(reports, design, design_text):
        return [(design_evidence.RESEARCH_COVERS_RULE, issue) for issue in issues]
    if "kept_paths" not in ctx:
        ctx["kept_paths"] = design_evidence.kept_changes(root, design_text) if ctx.get("kept") else ()
    if design_comparisons.has_research_inputs(reports, design, design_text):
        try:
            work = design_comparisons.checked_work(design, design_text, plan, reports, ctx, approval=approval)
            evidence.clear()
            work.combine(evidence)
            issues += work.gaps
            shown += work.notes
            ctx["discovery_covers"], ctx["referred_then"] = work.covers_match, work.referred_then
            ctx["referring_then"] = work.referring_then
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
    else:
        design_fold_verdicts.fold_verdicts(plan, reports, evidence)
    out, seen = [(design_evidence.RESEARCH_COVERS_RULE, issue) for issue in issues], set()
    historical = [(path, rep, rep["records"]["Searches"]) for path, rep in reports]
    for path, rep, searches in historical + [(path, None, [search]) for path, search in renewed]:
        for s in searches:
            if design_evidence.navigation(s):
                continue
            lost, given = [], set()
            if design_evidence.logged_form(s):
                gave, verb = design_report_research.search_matches(s, ctx), "matches in"
                if isinstance(gave, re.error):
                    out.append((design_evidence.RESEARCH_COVERS_RULE, "Invalid historical search in %s: %s" % (path, gave)))
                    continue
            elif design_evidence.unquoted(s.get("Kind", "")) == design_evidence.MEANING and not design_evidence.requested_window(s):
                out.append((design_evidence.RESEARCH_COVERS_RULE, "Missing Requested Window for historical search %s of %s" %
                            (s.get("Search", ""), path)))
                gave, verb = design_evidence.place_list(s.get("Places", "")), "holds"
            elif design_evidence.search_target(s)[0] == design_evidence.WORKING_FILES_TARGET and rep and not design_evidence.modern_research(rep):
                continue
            else:
                places, nothing, why, refused = design_evidence.run_search(s, ctx)
                current = not rep or design_evidence.modern_research(rep)
                recorded = design_evidence.place_list(s.get("Places", "")) if current else []
                if (why or nothing) and current:
                    shown.append("Search %s of %s no longer runs as it was asked: %s" % (s.get("Search", ""), path, why or nothing))
                    places = recorded
                elif why and not refused:
                    out.append((design_evidence.RESEARCH_COVERS_RULE, "Search %s of %s cannot be run: %s" % (s.get("Search", ""), path, why)))
                gave, verb = list(places or []), "gives"
                given = {design_evidence.place_key(p) for p in gave}
                lost = [p for p in recorded if design_evidence.place_key(p) not in given or why or nothing]
            if approval is not None and (not rep or design_evidence.modern_research(rep)) and not design_evidence.logged_form(s):
                approval.setdefault(path, {})[s["Search"]] = [design_evidence.cite(hit) for hit in gave]
            then = {design_evidence.place_key(p) for p in design_evidence.place_list(s["Places"])} if "Places" in s else None
            for p in lost:
                if stands(p, ctx):
                    gave += [] if design_evidence.place_key(p) in given else [p]
                elif not design_evidence.at_place(evidence, p):
                    shown.append("%s, which Search %s of %s gave, was removed before anyone read it" % (design_evidence.cite(p), s.get("Search", ""), path))
                    gave = [q for q in gave if q != p]
            for p in gave:
                if p[0] == ctx["design_rel"]:
                    continue
                if then is not None and design_evidence.place_key(p) not in then:
                    if not design_evidence.at_place(evidence, p):
                        shown.append("%s now matches Search %s of %s, made before it did" % (design_evidence.cite(p), s.get("Search", ""), path))
                    continue
                for name in design_evidence.names_of_text(s.get("Goals")):
                    resolved = design_evidence.resolve_report_name(plan, "goal", name, design_evidence.report_version(rep)) if rep else (name, name)
                    goal = resolved[1] if resolved else name
                    if (not goal or goal in design_evidence.at_place(evidence, p) or (design_evidence.place_key(p), goal) in seen
                            or "discovery_covers" in ctx and ctx["discovery_covers"](goal, p, s)):
                        continue
                    seen.add((design_evidence.place_key(p), goal))
                    out.append((design_evidence.RESEARCH_COVERS_RULE, "Search %s of %s %s %s, which no binding research report's "
                                "Read Assessment's Area covers for %s" % (s.get("Search", ""), path, verb, design_evidence.cite(p), goal)))
    if any(design_evidence.modern_research(rep) for _, rep in reports) or "**Links:**" in body:
        includes = design_evidence.sweep_includes(root, design_text)
        out.extend((design_evidence.RESEARCH_COVERS_RULE, issue) for issue in citer_gaps(evidence, ctx, includes, shown))
    return out


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def citer_gaps(evidence, ctx, includes, shown=None):
    """Require coverage of each in-scope place that referred to a place to change when it was read, including a later
    correction's. A reference written since is told in shown."""
    seen, shown = set(), [] if shown is None else shown
    for (area, goal), (impact, _) in evidence.items():
        if "changes" not in impact:
            continue
        target = design_evidence.CURRENT_FIXTURES if spec_text.durable_kind(area[0]) == spec_text.FIXTURE else design_evidence.CURRENT_FILES
        search = {"Kind": "citers", "Query": design_evidence.cite(area).strip("`"), "Target": target}
        places, nothing, why, _ = design_evidence.run_search(search, ctx)
        gone = bool(nothing) and not why and not stands(area, ctx)
        if gone:
            # the reading's take-up held the place's text, so one that is gone was removed since and never misspelled
            shown.append("%s, a place to change, was removed since it was researched" % design_evidence.cite(area))
        # a place that referred to the area when it was read owes its reading though its reference has gone since
        for place in ctx["referring_then"](area, gone) if "referring_then" in ctx and not why else ():
            if (place[0] != ctx["design_rel"] and includes(place[0]) and (place, goal) not in seen
                    and stands(place, ctx) and place not in (places or ()) and goal not in design_evidence.at_place(evidence, place)):
                seen.add((place, goal))
                yield "%s referred to %s when it was researched, and needs coverage for %s" % (design_evidence.cite(place), design_evidence.cite(area), goal)
        if nothing and not why:
            continue
        if why:
            yield "cannot check citers of %s: %s" % (design_evidence.cite(area), why)
            continue
        for place in places:
            if place[0] == ctx["design_rel"] or not includes(place[0]) or (place, goal) in seen:
                continue
            seen.add((place, goal))
            if goal in design_evidence.at_place(evidence, place) or (
                    "discovery_covers" in ctx and ctx["discovery_covers"](goal, place, search)):
                continue
            if "referred_then" in ctx and not ctx["referred_then"](place, area):
                shown.append("%s now refers to %s, researched before it did" % (design_evidence.cite(place), design_evidence.cite(area)))
                continue
            yield "citer %s of %s needs coverage for %s" % (design_evidence.cite(place), design_evidence.cite(area), goal)

# the kinds of search a goal is named by over the sweep's bound, each with how it is told: by terms, which gives
# every place and so searches every file it is asked over, and by meaning, which ranks every file it is asked over and
# counts as searching only the files its places show
COVERING_KINDS = (("terms", "by terms"), (design_evidence.MEANING, "by meaning"))


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def stands(area, ctx):
    """Whether a place's text stands, whether or not a Spec of Record address can name it."""
    text = design_evidence.text_at(ctx["root"], area[0], ctx.get("kept_paths", ()))
    return text is not None and design_evidence.words_at(text, area[1], area[2]) is not None

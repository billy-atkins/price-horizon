"""Lineage for design documents."""

import design_evidence
from . import _coverage as design_coverage
import record_types
import collections


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def lineage_problems(design, text, plan=None):
    """-> each break of the lineage from research to the steps, read against the Read Assessments of the reports of the
    handed-off judgments the design's log names, but those read_entries leaves out. None where the frame holds no
    Assessed Areas yet, its form reported apart.

    verdict_lineage holds a design that gives each goal its own verdict: one whose frame carries earlier research
    forward or whose Assessed Areas hold Assessments, one whose research holds Verdicts, and one not yet approved with
    a Read Assessment naming more than one goal, which must say what it found for each.

    Any other design breaks the lineage by:
    - a place a step's What names reaching no Assessed Area whose Impact holds `changes`;
    - past the proposal, such an Assessed Area no step's What reaches;
    - an Assessed Area whose Impact and Assessment are not those of the latest Read Assessment of its Area, an
      Assessment naming a report the review does not read reported once for the report;
    - an Area whose latest Read Assessment holds an Impact other than `none` and which is no Assessed Area, unless its
      Impact holds `changes` and it is named right after the bold lead-in of an item of the Out of Scope or of the
      Impact on the Application Specs, a section a canon design alone holds."""
    body = design_evidence.frame_parts(text).get(design_evidence.AREAS)
    if body is None or body.strip() == design_evidence.NOT_YET_STATED or design_evidence.records_read(body) is None:
        return []
    plan = plan or design_evidence.read_plan(text)
    root = design_evidence.repo_root()
    entries = design_evidence.log_entries(text)
    reports = design_evidence.research_reports(design, text)
    frozen = dict(design_evidence.read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    needs_attribution = not frozen and any(len(design_evidence.names_of_text(a.get("Goals"))) > 1 for _, rep in reports
                                          for a in rep["records"]["Read Assessments"])
    if (design_evidence.carried_forward(design_evidence.frame_parts(text)) is not None or any("Assessments" in design_evidence.values_of(it) for it in design_evidence.records_read(body))
            or needs_attribution
            or any("Verdicts" in a for _, rep in reports for a in rep["records"]["Read Assessments"])):
        return design_coverage.verdict_lineage(design, text, plan, reports)
    latest = {}
    for path, rep in reports:
        for ra in rep["records"].get("Read Assessments", []):
            place = design_evidence.place_of(ra.get("Area", ""))
            if place:
                latest[design_evidence.place_key(place)] = (path, sorted(design_evidence.names_of_text(ra.get("Impact", ""))), place)
    problems = []
    areas = [(design_evidence.place_of(a), a, impact, design_evidence.place_of(assessment)) for a, impact, assessment in plan["areas"]]
    changing = [p for p, _, impact, _ in areas if p and "changes" in impact]
    # a directory a step's What names is a place created under, holding no text to assess, so it reaches no Assessed
    # Area, is reported for none and answers for none
    whats = [(s["name"], design_evidence.standing_places(str(record_types.value_of(s["fields"]["What"]))))
             for s in plan["steps"] if "What" in s["fields"]]
    for step, places_ in whats:
        problems += ["design plan step %s's What names %s, which reaches no Assessed Area whose Impact holds changes"
                     % (step, design_evidence.cite(p)) for p in dict.fromkeys(places_) if not any(design_evidence.reaches(p, a) for a in changing)]
    named_anywhere = [p for _, ps in whats for p in ps]
    problems += ["assessed area %s holds changes, and no step's What reaches it" % design_evidence.cite(p)
                 for p in changing if design_evidence.review_stage(text) != "proposal" and not any(design_evidence.reaches(w, p) for w in named_anywhere)]
    read = {path for path, _ in reports}
    unread = collections.OrderedDict()
    for p, area, impact, assessment in areas:
        if not p:
            continue
        if assessment and assessment[0] not in read:
            unread.setdefault(assessment[0], []).append(area)
            continue
        found = latest.get(design_evidence.place_key(p))
        if found is None:
            problems.append("assessed area %s has no Read Assessment of its Area in the reports the validation review reads" % design_evidence.cite(p))
            continue
        if sorted(impact) != found[1]:
            problems.append("assessed area %s's Impact is %s, not %s, the Impact of the latest Read Assessment of its Area, in %s"
                            % (design_evidence.cite(p), ", ".join(impact) or "none", ", ".join(found[1]) or "none", found[0]))
        if assessment and assessment[0] != found[0]:
            problems.append("assessed area %s's Assessment is %s, not %s, the report holding the latest Read Assessment of its Area"
                            % (design_evidence.cite(p), assessment[0], found[0]))
    problems += ["%d assessed area%s rest%s on %s, a report the validation review does not read: no handed-off-judgment "
                 "entry of the design's current major version names it, its check was cut short, or its entry stands "
                 "after the last plan-approval entry with neither an entered entry nor a steer entry changing the goals "
                 "or a part of the frame after that"
                 % (len(a), "" if len(a) == 1 else "s", "s" if len(a) == 1 else "", path) for path, a in unread.items()]
    held = {design_evidence.place_key(p) for p, _, _, _ in areas if p}
    items = (design_evidence.section(text, "Out of Scope") or "") + "\n" + (design_evidence.section(text, design_evidence.IMPACT) or "")
    left_out = {design_evidence.place_key(p) for p in (design_evidence.place_of(m.group(1)) for m in design_evidence.LEAD_IN_PLACE.finditer(items)) if p}
    for key, (path, impact, place) in latest.items():
        if impact and impact != ["none"] and key not in held and not ("changes" in impact and key in left_out):
            problems.append("%s, assessed %s in %s, is neither an Assessed Area nor, its Impact holding changes, named right "
                            "after the bold lead-in of an item of the Out of Scope or of the Impact on the Application "
                            "Specs" % (design_evidence.cite(place), ", ".join(impact), path))
    return problems

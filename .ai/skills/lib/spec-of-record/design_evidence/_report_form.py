"""Report form for design documents."""

import constructs
from . import _application_research_chosen as design_application_research_chosen
from . import _canon_rule as design_canon_rule
from . import _drafts as design_drafts
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _judgments as design_judgments
from . import _legacy_places as design_legacy_places
from . import _owes_ending as design_owes_ending
from . import _part_span as design_part_span
from . import _plan as design_plan
from . import _read_report as design_read_report
from . import _report_ending as design_report_ending
from . import _report_fields as design_report_fields
from . import _require as design_require
from . import _research_view as design_research_view
from . import _rows_as_written as design_rows_as_written
from . import _search_evidence as design_search_evidence
from . import _step_form as design_step_form
from . import _what_paths as design_what_paths
import record_types
import collections
import hashlib
import layout
import re


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
def form_problems(rep, ctx, types, parts):
    """-> [(rule, message)]: a report out of the form the canon gives a report: its title, its parts in their order
    and those its kind and its settling require, its Reading's and its Settlement's fields, and each record of the type
    its part or field names, with each field its conditions require and no other. Which hand's parts it holds turns on
    when it reads the report: ctx["reviewer"], as a cold agent's report is handed back or taken up, holds the parts
    that agent wrote, and no check after the take-up holds them again, each line ctx["taken_up"] gives being passed
    over, so such a report is then held in the builder's parts and in the order of its parts alone. A report the
    builder writes alone is held whole. A report the log holds is read under the form it was written with, as
    written_before gives it. A round the user ended, by the plan's approval or by a set of steers changing the goals or
    the frame, is settled with no Causes."""
    import spec_checks
    if not rep["in_form"]:
        return [(design_report_fields.FORM_RULE, "the report does not open with its title, %s" % design_report_fields.REPORT_TITLE)]
    taken_up, at = ctx["taken_up"], dict(rep["parts"])
    out = [(design_canon_rule.canon_rule(rule), "line %d: %s" % (line, msg)) for rule, line, msg in rep["problems"] if line - 1 not in taken_up]
    reviewer, kind, review, rule = ctx["reviewer"], ctx["kind"], ctx["kind"] in design_report_fields.REVIEWS, ctx["rule"]
    # its title, which opens the report at its first line
    titled = 0 not in taken_up
    title = rep["title"] if titled else {}
    if titled:
        extra = [key for key in (design_report_fields.STOPPED_AT, design_report_fields.GOAL_COMPARISON, design_report_fields.FRAME_COMPARISON) if key in title]
        if list(title) != list(design_report_fields.TITLE_FIELDS) + extra:
            out.append((design_report_fields.FORM_RULE, constructs.block_refusal("its title", list(title), list(design_report_fields.TITLE_FIELDS) + extra,
                                                          design_report_fields.TITLE_FIELDS, owner="its form")))
    for key, want in (("Design", ctx["design"]), ("Entry", ctx["entry"])):
        if key in title and title[key][0] != want:
            out.append((design_report_fields.FORM_RULE, "its title's %s is %s, not %s" % (key, title[key][0], want)))
    if titled:
        out += design_judgments.goal_judgment_problems(rep, ctx)
    # its parts, in their order, each once, and those required: the order is the whole report's, held at every check
    order = [p for p, _, _, _ in parts]
    held = [p for p, _ in rep["parts"]]
    out += [(design_report_fields.FORM_RULE, "a part the form does not give: " + p) for p in held if p not in order]
    known = [p for p in held if p in order]
    if known != sorted(known, key=order.index) or len(set(known)) != len(known):
        out.append((design_report_fields.FORM_RULE, constructs.block_refusal("the report", known, order, noun="part", owner="its form")))
    # recs, every record the report holds, which a check of another part reads; own, the records this reading holds to
    # the form
    recs = rep["records"]
    own = {plural: [r for r in found if r["_line"] not in taken_up] for plural, found in recs.items()}
    settlements = rep["settlements"] + ctx["judgment_settlements"]
    required = {"Reading"} if reviewer else {"Settlement"} if taken_up else {"Reading", "Settlement"}
    # whether the round ended other than by its own settling: read from its Ending where it states one, else, for a
    # report written before the statement, from the log
    ending = design_report_ending.report_ending(rep)
    ended = ctx.get("ended", False) if ending is None else ending != design_report_fields.OWN_SETTLING
    if not reviewer:
        if kind == "self-review":
            required.add("Script Output")
        if review and ended is False and any(s.get("Verdict") in design_report_fields.MARKS for s in settlements):
            required.add("Causes")
    for p in sorted(required - set(held), key=order.index):
        out.append((rule(p), "it holds no %s part, which its form requires of it" % p))
    if ended and "Causes" in held:
        out.append((rule("Causes"), "it holds a Causes part, though its round ended %s" % (
            "by the user" if ending is None else "`%s`" % ending)))
    # its Reading's field, and its Settlement's fields, in their order
    earlier = ctx.get("written_before", ())
    keys = [f["key"] for f in rep["blocks"].get("Reading", [])]
    want = [design_report_fields.READ_VERSION, design_report_fields.REVIEW_READING if review else design_report_fields.OWN_READING]
    if "Assignments" in keys or ("Read Assessments" in held or design_what_paths.COMPARISONS in held) and reviewer:
        if reviewer or "Research Scope" in keys:
            want.append("Research Scope")
        want.append("Assignments")
    reading = "Reading" in held and at["Reading"] not in taken_up
    if reading and keys != (want[1:] if design_report_fields.READ_VERSION in earlier else want):
        out.append((rule("Reading"), constructs.block_refusal("its Reading", keys, want, want, owner="its form")))
    elif reading and design_report_fields.READ_VERSION in keys and design_report_fields.report_version(rep) is None:
        out.append((rule("Reading"), "its Reading's %s is not major.minor.revision" % design_report_fields.READ_VERSION))
    cond = []
    if "Settlement" in held and not reviewer:
        keys = [f["key"] for f in rep["blocks"].get("Settlement", [])]
        if keys != [k for k in design_report_fields.SETTLEMENT_FIELDS if k in keys]:
            out.append((rule("Settlement"), constructs.block_refusal("its Settlement", keys, design_report_fields.SETTLEMENT_FIELDS, owner="its form")))
        has = dict.fromkeys(keys)
        design_require.require(cond, "its Settlement", has, "Ending", design_owes_ending.owes_ending(kind) and "Ending" not in earlier,
                "where the report owes the statement of how its check ended")
        if "Ending" in keys and design_owes_ending.owes_ending(kind):
            if ending is None:
                cond.append("its Settlement's Ending is neither `%s` nor `%s` or `%s` followed by a comma and what ended it"
                            % (design_report_fields.OWN_SETTLING, design_report_fields.DECIDED, design_report_fields.CUT_SHORT))
            elif ending == design_report_fields.DECIDED and not review:
                cond.append("its Settlement's Ending is `%s`, which only a review's round is" % design_report_fields.DECIDED)
        design_require.require(cond, "its Settlement", has, "Earlier Reports", True, "always")
        design_require.require(cond, "its Settlement", has, "Settling Reads", review, "where the report is a review's")
        design_require.require(cond, "its Settlement", has, "Settlements", bool(recs["Findings"]), "where the report holds a Finding")
    out += [(rule("Settlement"), c) for c in cond]
    # each record of its type, a part's or a field's, its required fields and its values
    found, raw = [], rep["raw"]
    for plural in design_read_report.RECORD_PARTS + (design_report_fields.REVIEW_READING, "Settlements"):
        if reviewer and plural not in design_read_report.REVIEWER_PARTS + (design_report_fields.REVIEW_READING,):
            continue
        if plural in raw and plural in types:
            rows = [r for r in raw[plural] if not r or r[0][2] not in taken_up]
            got = []
            for read_as, spec in design_rows_as_written.rows_as_written(plural, rows, types[plural], earlier, ctx.get("logged")):
                if plural == "Findings" and AUDIT_FINDING in earlier:
                    spec = dict(spec, fields=[AUDIT_FINDINGS if k == AUDIT_FINDING else k for k in spec["fields"]])
                spec_checks.check_records(read_as, spec, design_report_fields.REPORT_FORM, "the report", lambda i: i + 1, got, "its %s" % plural)
            found += [g for g in got if not ("Order" in earlier and plural == "Causes" and design_legacy_places.legacy_places(g[3]))]
    out += [(design_canon_rule.canon_rule(r), "line %d: %s" % (line, msg)) for r, _, line, msg in found]
    # each field its conditions require, and no other
    cond = []
    for f in own["Findings"]:
        where, mark = "line %d, Finding %s" % (f["_line"] + 1, f.get("Finding", "")), f.get("Verdict") in design_report_fields.MARKS
        for key in ("Decision", "Possible Fix"):
            design_require.require(cond, where, f, key, mark, "where its Verdict is a mark")
        observation = f.get("Verdict") == "review observation"
        audit = kind in design_forms.AUDITS
        sourced = audit and not observation and AUDIT_FINDING not in earlier
        design_require.require(cond, where, f, "Description", not sourced, "for an observation or a finding without an audit source")
        design_require.require(cond, where, f, "Evidence", not observation and not sourced,
                               "for a finding without an audit source")
        design_require.require(cond, where, f, "Lies In", mark and ctx["applied"], "where its Verdict is a mark and the report lies over applied work")
        if AUDIT_FINDINGS not in earlier:
            field = AUDIT_FINDINGS if AUDIT_FINDING in earlier else AUDIT_FINDING
            design_require.require(cond, where, f, field, audit and not observation,
                    "where the report is an audit's triage and its Verdict is not a review observation")
        for fix in f.get("Possible Fix") or []:
            if isinstance(fix, dict):
                design_require.require(cond, where + "'s Possible Fix", fix, "Fix", fix.get("Kind") == "tactical fix", "where its Kind is tactical fix")
                design_require.require(cond, where + "'s Possible Fix", fix, "Delivers", fix.get("Kind") in design_report_fields.FIXES_OF_THE_PLAN, "where its Kind is design fix or step fix")
    out += [(rule("Findings"), c) for c in cond]
    members = design_forms.impact_members()[0]
    plan = design_plan.read_plan(ctx["design_text"])
    for assessment in own["Read Assessments"]:
        area = assessment.get("Area", "")
        for verdict in design_application_research_chosen.assessment_verdicts(assessment):
            goal = verdict.get("Goal", "")
            if not design_step_form.resolve_report_name(plan, "goal", goal, design_report_fields.report_version(rep)):
                out.append((rule("Read Assessments"), "%s's Goals name %s, which is no design goal's Name" % (area, goal)))
            impact = design_research_view.names_of_text(verdict.get("Impact", ""))
            if not impact or set(impact) - set(members) or len(set(impact)) != len(impact) or "none" in impact and len(impact) > 1:
                out.append((rule("Read Assessments"), "%s for %s: Impact is not a list holding none alone or one or both of applies and changes" % (area, goal)))
    cond = []
    for s in own["Searches"]:
        where = "line %d, Search %s" % (s["_line"] + 1, s.get("Search", ""))
        named = design_research_view.names_of_text(s.get("Goals", ""))
        if design_search_evidence.logged_form(s):
            design_require.require(cond, where, s, "Goals", design_application_research_chosen.research_report(rep), "where it stands in a report of research")
        else:
            cond += design_search_evidence.search_form_problems(s, where)
            if design_search_evidence.navigation(s) and (not design_application_research_chosen.research_report(rep) or named != ["none"]):
                # An evidence search cannot be relabeled to avoid its coverage obligations.
                cond.append(where + " needs research navigation with Goals none")
            if "Requested Window" in s and (not design_application_research_chosen.research_report(rep) or design_search_evidence.unquoted(s.get("Kind", "")) != design_search_evidence.MEANING or not design_search_evidence.requested_window(s)):
                cond.append(where + " needs a positive Requested Window for research by meaning")
            if named == ["none"]:
                if not design_search_evidence.serves_no_goal(s, rep, ctx):
                    cond.append("%s's Goals hold none, which a reviewer's Search, one in the report of an audit's triage and one a "
                                "tactical fix names whose settled Findings each name no goal alone may hold" % where)
                continue
            if "none" in named:
                cond.append("%s's Goals hold none beside a goal, where none stands alone" % where)
        cond += ["%s's Goals name %s, which is no design goal's Name" % (where, g)
                 for g in named if g != "none" and not design_step_form.resolve_report_name(plan, "goal", g, design_report_fields.report_version(rep))]
    out += [(rule("Searches"), c) for c in cond]
    cond = []
    for t in own["Traces"]:
        design_require.require(cond, "line %d, Trace %s" % (t["_line"] + 1, t.get("Trace", "")), t, "Outcome", ctx["trace_outcome"],
                "where the report is a self-review's before the apply, and no plan-approval entry of the phase stands "
                "before it but one an another-round entry follows")
        design_require.require(cond, "line %d, Trace %s" % (t["_line"] + 1, t.get("Trace", "")), t, "Paths", ctx["applied"],
                "where the report lies over applied work")
    out += [(rule("Traces"), c) for c in cond]
    cond = []
    for check in own["Builder Checks"]:
        if design_report_fields.CONSTRUCT not in earlier:
            design_require.require(cond, "line %d, Builder Check %s" % (check["_line"] + 1, check.get("Check", "")), check, design_report_fields.CONSTRUCT,
                    check.get("Kind") == design_report_fields.CONSTRUCT_CHOICE, "where its Kind is construct choice")
    out += [(rule("Builder Checks"), c) for c in cond]
    # the parts the builder writes, which a report handed back does not hold yet
    if reviewer:
        return out
    cond = []
    for c in recs["Causes"]:
        where = "line %d, Cause %s" % (c["_line"] + 1, c.get("Cause", ""))
        naming = [s for s in settlements if design_judgments.cause_key(s.get("Cause", ""), ctx["report_rel"]) == c.get("Cause")]
        flaw = any(s.get("Verdict") in design_report_fields.FLAWS for s in naming)
        unwritten = kind == design_report_fields.REVIEWS[1] and any(s.get("Lies In") in ("the design plan", "handed on") for s in naming)
        design_require.require(cond, where, c, "Outcome", "Continues" in c, "where Continues is held")
        # Earlier rounds did not record membership. Their own Settlements can establish that Misses
        # is required, but cannot establish that no judgment justified a Misses already present.
        if flaw or design_forms.SETTLED_JUDGMENTS not in earlier:
            design_require.require(cond, where, c, "Misses", flaw, "where it settles a design flaw or an implementation flaw")
        # a Cause settling only nits may hold the change that fixes them, but no Cause holds one its round does not write
        if flaw or unwritten or "Proposed Change" not in c:
            design_require.require(cond, where, c, "Proposed Change", flaw and not unwritten,
                    "where it settles a flaw, no Settlement naming it giving Lies In the design plan or handed on in a post-apply round")
        for miss in c.get("Misses") or []:
            if isinstance(miss, dict):
                asked, at = miss.get("Kind") == "question not asked", where + "'s Miss " + miss.get("Miss", "")
                for k in ("Place", "Reads"):
                    design_require.require(cond, at, miss, k, not asked, "where its Kind is not question not asked")
                for k in ("Question", "Answer"):
                    design_require.require(cond, at, miss, k, asked, "where its Kind is question not asked")
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict):
                for k in ("Search", "Reason"):
                    design_require.require(cond, where + "'s Proposed Change", change, k, change.get("Kind") == "tactical fix", "where its Kind is tactical fix")
                design_require.require(cond, where + "'s Proposed Change", change, "Decision Rewritten", change.get("Kind") in design_report_fields.FIXES_OF_THE_PLAN, "where its Kind is design fix or step fix")
    out += [(rule("Causes"), c) for c in cond]
    cond = []
    for s in rep["settlements"]:
        where, mark = "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", "")), s.get("Verdict") in design_report_fields.MARKS
        design_require.require(cond, where, s, "Lies In", mark and ctx["applied"], "where its Verdict is a mark and the report lies over applied work")
        # a Settlement answers each earlier change a finding it settles names, a change or none
        if any(f.get(design_report_fields.LANDS_ON, "").strip("` ") not in ("", "none") for f in design_legacy_places.findings_of(rep, s)):
            design_require.require(cond, where, s, design_report_fields.LANDS_ON, True, "where a finding it settles names an earlier change it lands on")
        # a judgment's Settlement names the round's Cause where it is settled with a round, checked at the round's entry
        if kind != design_report_fields.JUDGMENT or "Cause" not in s:
            design_require.require(cond, where, s, "Cause", mark and "Causes" in held, "where the report holds Causes and its Verdict is a mark")
        # a fix made with no Cause carrying it, as an audit's triage, a self-review and a pass make one, records its places;
        # a nit's fix, or a design flaw's the user triaged, may
        if "Order" not in earlier:
            implementation = (s.get("Verdict") == design_report_fields.FLAWS[1] and "Causes" not in held
                              and kind not in design_report_fields.REVIEWS + (design_report_fields.JUDGMENT,)
                              and s.get("Lies In") not in ("the design plan", "handed on"))
            repair = ctx["applied"] and (s.get("Sift") == "required repair" or (
                s.get("Verdict") == "not caused" and s.get("Required By") != "nothing"))
            fixed = ((implementation or repair) and "Cause" not in s and "Carried By" not in s
                     and s.get("User Decision") not in design_report_fields.UNFIXED)
            if fixed or "Places" not in s or "Cause" in s:
                design_require.require(cond, where, s, "Places", fixed, "where its findings' fix is made and no Cause of the report carries it")
    causes = {c.get("Cause") for c in recs["Causes"]}
    for settlement in ctx["judgment_settlements"]:
        subject = "a handed-off judgment's Settlement %s, settled with the round" % settlement.get("Settlement", "")
        citation = settlement.get("Cause", "")
        if "Causes" not in held:
            if "Cause" in settlement:
                cond.append(subject + ", names a Cause although the round holds no Causes")
        elif settlement.get("Verdict") in design_report_fields.MARKS and not (design_report_fields.place_of(citation) and design_judgments.cause_key(citation, ctx["report_rel"]) in causes):
            cond.append(subject + ", names no Cause of its report by the report and the Cause's key")
    out += [(rule("Settlement"), c) for c in cond]
    return out


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]
def layout_problems(rep, root, taken_up=frozenset()):
    """-> [(rule, message)]: the report laid out otherwise than the canon's rules of a block of fields and of blank
    lines have a block of fields laid out, each line taken_up gives passed over."""
    found = record_types.block_findings(rep["text"]) + layout.findings(rep["text"], layout.rules()[0])
    return [(design_report_fields.FIELDS_RULE if "Fields" in rule else design_report_fields.BLANK_LINES_RULE, "line %d: %s" % (line, msg)) for rule, line, msg in found
            if line - 1 not in taken_up]


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
def settled_problems(rep, ctx):
    """-> [(rule, message)]: a Finding settled by no Settlement, or by more than one."""
    times = collections.Counter(k for s in rep["settlements"] for k in design_judgments.settled_findings(s))
    out = [(ctx["rule"]("Settlement"), "Finding %s is settled by %d Settlements, not exactly one" % (f.get("Finding", ""), times[f.get("Finding", "")]))
           for f in rep["records"]["Findings"] if times[f.get("Finding", "")] != 1]
    return out

# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report
RUN_OBSERVATIONS = "Review Observations"
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report
AUDIT_FINDING = "Audit Finding"
AUDIT_FINDINGS = "Audit Findings"  # standing reports from before source references

# a finding as the report of an audit of the specs writes it: a judgment in bold, or, among its Script Checks, a place and
# a rule, a colon within the rule's own keyed part no end of it
JUDGED_FINDING = re.compile(r"^- \*\*(.+?)\.\*\* ", re.M)
SCRIPT_FINDING = re.compile(r"^- (`[^`]+` (?:\[[^\]]*\]|[^\[\n])*?): ", re.M)


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
def triage_read(rep):
    """Identify exactly one audit report across all current and historical report directories."""
    names = "|".join(re.escape(name) for name in sorted({*design_forms.AUDIT_SKILLS.values(), *design_forms.HISTORICAL_TRIAGES}))
    # a run's own folder, or the one an earlier form kept within a design's
    of_a_run = re.compile(r"\.ai/tmp/(?:(?:design|implement)-specs/[^/]+/)?(?:%s)/" % names)
    runs = [p for f in rep["blocks"].get("Reading", []) if f["key"] == "Reads"
            for p, *_ in design_report_fields.place_list(record_types.value_of(f)) if of_a_run.match(p)]
    if not runs:
        raise ValueError("the triage names in its Reads no report of the audit run it triages, one under "
                         + " or ".join(".ai/tmp/%s/" % name for name in design_forms.AUDIT_SKILLS.values()))
    if len(runs) != 1:
        raise ValueError("the triage must identify one audit run in its Reads")
    return runs[0]


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def triaged_report(root, rep, run):
    path = triage_read(rep)
    if run.path and path != run.path:
        raise ValueError(f"the triage must read the exact Audit Report of {run.entry}: {run.path}")
    skill = design_forms.AUDIT_SKILLS[run.audit] if run.path else run.kind
    return design_plan.audit_destination(root, skill, path)


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
def audit_finding_problems(rep, audit, run, text, earlier=False):
    """Compare occurrences against the completed report, including its version in each reference."""
    if earlier:
        return legacy_finding_problems(rep, audit, run, text)
    text = text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if audit == "code":
        records = design_field_of.records(design_part_span.section(text, "Check Evidence Records") or "") or []
        counts = {"a Check Evidence Record of the code audit, its Result a finding": sum(dict(r).get("Result") == "finding" for r in records)}
    else:
        readers = design_part_span.section(text, "Findings") or ""
        checks = design_part_span.section(text, "Script Checks") or ""
        counts = {"the Findings of an audit of the specs": len(re.findall(r"^- ", readers, re.M)),
                  "the Script Checks part of an audit of the specs": len(re.findall(r"^- ", checks.split("\n### Warnings")[0], re.M))}
    table = design_drafts.draft_decision_table("An Audit Run's Own Report", design_report_fields.REPORT_FORM, level=3)
    expected = {}
    for part, count in counts.items():
        prefix = constructs.evaluate(*table, ["Prefix"], {"Held in": part})["Prefix"].strip("`")
        for i in range(1, count + 1):
            expected[f"{prefix}{i}@{digest}"] = None
    out = []
    for finding in rep["records"]["Findings"]:
        if AUDIT_FINDING not in finding:
            continue
        source = finding[AUDIT_FINDING]
        key = finding.get("Finding", "")
        if not isinstance(source, str) or source not in expected:
            out.append(f"Finding {key} names an Audit Finding absent from {run}: {source}")
        elif expected[source] is not None:
            out.append(f"Finding {key} repeats the Audit Finding of {expected[source]}: {source}")
        else:
            expected[source] = key
    return out + [f"missing Audit Finding of {run}: {ref}" for ref, key in expected.items() if key is None]


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
def legacy_finding_problems(rep, audit, run, text):
    """Identify missing and unknown names in a standing triage written before source references."""
    bare = lambda name: " ".join(name.replace("`", "").split())
    if audit == "code":
        names = [r["Judgment"] for r in map(dict, design_field_of.records(design_part_span.section(text, "Check Evidence Records") or "") or []) if r.get("Result") == "finding"]
    else:
        names = JUDGED_FINDING.findall(design_part_span.section(text, "Findings") or "") + SCRIPT_FINDING.findall(
            (design_part_span.section(text, "Script Checks") or "").split("\n### ")[0])
    names = {bare(n): n for n in names}
    given = {bare(n): f.get("Finding", "") for f in rep["records"]["Findings"] for n in design_research_view.names_of_text(f.get(AUDIT_FINDINGS))}
    return ["the triage names in no Finding's %s the finding %s of %s" % (AUDIT_FINDINGS, names[n], run) for n in names if n not in given] + [
        "Finding %s names in its %s a finding %s does not hold: %s" % (given[n], AUDIT_FINDINGS, run, n) for n in given if n not in names]

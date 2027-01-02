"""Settlement for design documents."""

import audit_requests
import constructs
import design_evidence
from . import _actions as design_actions
from . import _causes as design_causes
from . import _cold_parts_problems as design_cold_parts_problems
from . import _coverage as design_coverage
from . import _goals_searched_problems as design_goals_searched_problems
from . import _questions as design_questions
from . import _report_research as design_report_research
from . import _required_checks as design_required_checks
from . import _stamp_problems as design_stamp_problems
from . import _stamped_digests as design_stamped_digests
from . import _triaged_run as design_triaged_run
from . import _verification as design_verification
from pathlib import Path
import spec_text


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]
def miss_read_problems(rep, ctx):
    """-> [(rule, message)]: a place a Miss of the phase names that the Reads of a self-review following a round's
    change leave out."""
    if not ctx["follows_change"]:
        return []
    reads = design_verification.own_reads(rep)
    missed = [design_evidence.place_of(m.get("Place", "")) for _, r in ctx["record"] for c in r["records"]["Causes"]
              for m in c.get("Misses") or [] if isinstance(m, dict)]
    return [(ctx["rule"]("Reading"), "its Reads leave out %s, a place a Miss of the phase names" % design_evidence.cite(p))
            for p in sorted(set(p for p in missed if p), key=design_evidence.place_key) if not design_evidence.covered(reads, p)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
def earlier_report_problems(rep, ctx):
    """-> [(rule, message)]: a report of the phase's record a round's Earlier Reports leave out."""
    earlier = design_evidence.place_list(design_evidence.settlement_block(rep).get("Earlier Reports", ""))
    return [(ctx["rule"]("Settlement"), "its Earlier Reports leave out `%s`, a report of the phase's record" % p)
            for p, _ in ctx["record"] if not design_evidence.covered(earlier, (p, None, None))]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
def settling_read_problems(rep, ctx):
    """Return uncovered evidence places and their rule for this settlement."""
    reads = design_evidence.place_list(design_evidence.settlement_block(rep).get("Settling Reads", "")) + ctx["assessed"]()
    evidence = {p for f in rep["records"]["Findings"] if f.get("Verdict") in design_evidence.MARKS for ev in f.get("Evidence") or []
                if isinstance(ev, dict) for p in design_evidence.place_list(ev.get("Places", ""))}
    out = []
    kept = None
    for p in sorted(evidence, key=design_evidence.place_key):
        if p[1] is None and p[2] is None and (Path(ctx["root"]) / p[0]).is_dir():
            # the reading the hand-back tells a folder's unreadable files by, read once
            kept = design_evidence.kept_changes(ctx["root"], ctx["design_text"]) if kept is None else kept
            out += [(ctx["rule"]("Settlement"), "its Settling Reads leave out `%s`, a file beneath %s, a folder the Evidence of a marked "
                                                "Finding names, and no Read Assessment taking effect in a logged handed-off judgment's report covers it" % (f, design_evidence.cite(p)))
                    for f in design_actions.folder_files(ctx["root"], p[0])
                    if not any(a[0] == f for a in reads) and design_evidence.text_at(ctx["root"], f, kept) is not None]
        elif not design_evidence.covered(reads, p):
            out.append((ctx["rule"]("Settlement"), "its Settling Reads leave out %s, a place the Evidence of a marked Finding names, "
                                                   "and no Read Assessment taking effect in a logged handed-off judgment's report covers it" % design_evidence.cite(p)))
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
def tactical_fix_problems(rep, ctx):
    """Check the required targets, narrowing and coverage of each tactical search.
    Older records without a Kind supply only matches."""
    home = "specs/methodology/working-files/checks-report/what-the-design-script-checks.md"
    searches_table = design_evidence.draft_decision_table("A Tactical Fix's Searches", home, 4)
    coverage_table = design_evidence.draft_decision_table("Accounting for Matches", home, 5)
    out, searches = [], {s.get("Search"): s for s in rep["records"]["Searches"]}
    for c in rep["records"]["Causes"]:
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict) and change.get("Kind") == "tactical fix" and change.get("Search") in searches:
                s, where, also = searches[change["Search"]], "Cause %s's tactical fix" % c.get("Cause"), []
                if not design_evidence.logged_form(s):
                    target, _, narrowed = design_evidence.search_target(s)
                    targets = constructs.evaluate(*searches_table, ["The Search the Fix Names", "A Second Search Beside It"], {
                        "Over applied work?": ctx["applied"],
                        "Work reaches a fixture?": design_evidence.holds_fixture_file(ctx.get("reach", ()))})
                    expected = targets["The Search the Fix Names"].split("`")[1]
                    companion = targets["A Second Search Beside It"]
                    if design_evidence.unquoted(s.get("Kind", "")) == design_evidence.MEANING:
                        out.append((ctx["rule"]("Causes"), "%s names Search %s, a search by meaning, which gives a part of a ranking and "
                                                           "never every place its defect stands in" % (where, s.get("Search"))))
                    elif expected == design_evidence.CURRENT_FILES and (target != expected or narrowed):
                        out.append((ctx["rule"]("Causes"), "%s names Search %s, which over applied work is to name %s and be narrowed "
                                                           "to no path, so it reads every operative file" % (where, s.get("Search"), design_evidence.CURRENT_FILES)))
                    elif companion != "none":
                        # the Search of the fixture files standing beside it: one asking the same of them, narrowed to no path
                        beside = [b for b in searches.values() if not design_evidence.logged_form(b) and design_evidence.search_target(b)[0] == companion.split("`")[1] and not design_evidence.search_target(b)[2]
                                  and design_evidence.unquoted(b.get("Kind", "")) == design_evidence.unquoted(s.get("Kind", "")) and design_evidence.unquoted(b.get("Query", "")) == design_evidence.unquoted(s.get("Query", ""))]
                        if not beside:
                            out.append((ctx["rule"]("Causes"), "%s names Search %s of the operative files with no Search of %s asking the same "
                                                               "beside it, though the applied work reaches a fixture file or a directory holding one" % (where, s.get("Search"), design_evidence.CURRENT_FIXTURES)))
                        also += [p for b in beside for p in design_evidence.place_list(b.get("Places", ""))]
                    elif expected == design_evidence.WORKING_FILES_TARGET and (target != expected or ctx["design_rel"] not in narrowed):
                        out.append((ctx["rule"]("Causes"), "%s names Search %s, which before the apply is to name %s with the design "
                                                           "document among the paths it is narrowed to" % (where, s.get("Search"), design_evidence.WORKING_FILES_TARGET)))
                    if ctx["applied"] and target == design_evidence.CURRENT_FILES and not narrowed:
                        root = ctx["root"]
                        paths = design_evidence.step_files(ctx["reach"],
                                                          design_evidence.created_paths())
                        try:
                            if design_evidence.unquoted(s.get("Kind", "")) == "terms":
                                query = design_evidence.unquoted(s["Query"])
                                also += [(p, None, None) for p, *_ in design_evidence.additional_matches(root, paths, [(query, "", [])])]
                            else:
                                # Without the query's index, the whole file remains a candidate for judgment.
                                reviewed = design_verification.own_reads(rep) + list(design_evidence.change_places(change))
                                for p, _ in design_evidence.additional_files(root, paths):
                                    if not design_evidence.covered(reviewed, (p, None, None)):
                                        out.append((ctx["rule"]("Causes"), "%s needs a reading of unindexed %s" % (where, p)))
                        except (OSError, ValueError, KeyError) as error:
                            out.append((ctx["rule"]("Causes"), "%s cannot establish coverage: %s" % (where, error)))
                wrote = design_evidence.change_places(change)
                for place in design_evidence.place_list(s.get("Places", "")) + list(dict.fromkeys(also)):
                    if design_evidence.covered(wrote, place):
                        continue
                    cited = design_evidence.cite(place)
                    explanation = change.get("Reason", "").partition("Unrelated %s because " % cited)[2]
                    required = constructs.evaluate(*coverage_table, ["Include in Places?"], {
                        "Over applied work?": ctx["applied"], "Unrelated match explained?": bool(explanation.strip())})
                    if required["Include in Places?"] == "false":
                        continue
                    out.append((ctx["rule"]("Causes"), "%s leaves out %s, a place its Search found" % (where, cited)))
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec: specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record
def delivery_problems(rep, plan):
    """-> each goal, step Objective and Frame Outcome of the plan an applied self-review's report leaves without a
    Delivery Record naming a place, and each record naming none of them."""
    owed = {**{g: "goal" for g in plan["goals"]}, **{o: "step Objective" for o in plan["objectives"]},
            **{f: "Frame Outcome" for f in plan["outcomes"]}}
    held = {r.get("Delivers"): r for r in rep["records"].get("Delivery Records", [])}
    problems = ["%s %s has no Delivery Record naming a place" % (kind, name) for name, kind in owed.items()
                if not design_evidence.names_of_text(held.get(name, {}).get("Places"))
                or held[name].get("Kind") != kind]
    return problems + ["Delivery Record %s names no goal, step Objective or Frame Outcome" % name
                       for name in held if name not in owed]


def cover_problems(rep, ctx):
    """-> [(rule, message)]: what a self-review's records or a round's settlement leave uncovered of what the canon
    has the design script check of them, by the unit of each record."""
    if ctx["kind"] not in design_evidence.REVIEWS + ("self-review",):
        return []
    units = ((design_verification.trace_problems, design_required_checks.builder_check_problems, miss_read_problems) if ctx["kind"] == "self-review"
             else (earlier_report_problems, settling_read_problems, tactical_fix_problems))
    problems = [p for unit in units for p in unit(rep, ctx)]
    if ctx["kind"] == "self-review" and ctx["applied"] and not ctx.get("logged"):
        paths = ([path for path, _, _ in design_verification.own_reads(rep)] if ctx["proving"]
                 else design_evidence.design_changes(ctx["root"], ctx["design_text"]))
        changed = {p for p in paths if not design_evidence.is_working_file(p)}
        problems.extend((ctx["rule"]("Check Evidence Records"), gap)
                        for gap in audit_requests.assigned_evidence(ctx["root"], ctx["root"] / ctx["report_rel"], rep["text"], changed))
        if not ctx["proving"]:
            problems.extend((ctx["rule"]("Delivery Records"), gap)
                            for gap in delivery_problems(rep, design_evidence.read_plan(ctx["design_text"])))
    return problems


# @canon-spec: specs/methodology/working-files/checks-report/check-ending.md § Check Ending
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def steer_cut(design_text, kind, n, read_at=None):
    """Whether a set of steers ended a round, read from the version and the log's order together -> True, False, or None
    where the log cannot tell: a set whose highest Changes holds the goals or a part of the frame, its steer entry
    standing before the round's entry, or before the entry the round is to be appended as, and its version past
    read_at, the version the round's report read. A Steering Decision recorded and named by no steer entry ends
    nothing. A round whose report holds no version read, one written before the field, is read as its entry stamps it,
    a steer entry standing right after it, past the judgments settled with it, leaving it undecided."""
    full, changes = design_evidence.log_entries(design_text), design_evidence.steer_changes(design_text)
    own = next((i for i, (k, m, _) in enumerate(full) if k == kind and m == n), None)
    if read_at is None:
        if own is None:
            return None
        after = [k for k, _, _ in full[own + 1:]]
        while after and after[0] == design_evidence.JUDGMENT:
            after.pop(0)
        if not full[own][2].get(design_evidence.VERSIONED):
            return None if after and after[0] == "steer" else False
        read_at = design_evidence.entry_version(full[own])
        if after and after[0] == "steer" and not any(
                design_evidence.material(e, changes) and design_evidence.entry_version(e) > read_at for e in full[:own]):
            return None
    before = full if own is None else full[:own]
    return any(design_evidence.material(e, changes) and design_evidence.entry_version(e) > read_at for e in before)


# @canon-spec: specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def counted_reports(root, design, entries):
    """-> the reports a line of fixes is read through, whose changes count in a later finding's order: those of the
    checks' entries among these of the design's current major version, whether or not a report still binds."""
    kinds = design_evidence.log_type()[2]
    return {design_evidence.rel_to(design_evidence.report_file(design, entries[i][0], entries[i][1]), root) for i in design_evidence.of_current_major(entries)
            if design_evidence.report_fields(kinds.get(entries[i][0], ()))}


def report_context(root, design, design_text, kind, n, entries, reviewer=False):
    """-> what a report's checks read of its design and its log: its kind and entry, the design's Name and Scope, whether
    it lies over applied work, whether its Traces give their Outcome, the Settlements of the judgments settled with a
    round, a Search's ground, the phase's record, the rounds since the last self-review, whether a self-review follows a
    round's change, the diff's changes over applied work, the rules each part's Holds cites, and the lines of the report
    a check passes over, none until entry_report_problems gives those a taken-up report's cold agent wrote."""
    applied = design_evidence.over_applied(entries)
    start = design_report_research.phase_start(entries, applied)
    approvals = [i for i, e in enumerate(entries) if i >= start and e[0] == "plan-approval"
                 and not any(x[0] == "another-round" for x in entries[i + 1:])]
    kept = [] if applied else design_evidence.kept_changes(root, design_text)
    fields = dict(design_evidence.read_design(design)[1])
    path = design_evidence.report_file(design, kind, n)
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, the lines the work changed are told from the copy
    earlier = design_evidence.before(root, design.resolve()) if applied and kind == "self-review" and not reviewer else None
    rules = {p: ", ".join(r) or design_evidence.FORM_RULE for p, _, _, r in design_evidence.report_parts()}
    # the report's own entry, where the log holds it already, or the entry it is to be appended as, after the rest
    own = next((i for i, (k, m, _) in enumerate(entries) if k == kind and m == n), len(entries))
    stage = design_questions.launch_stage(entries, f"{kind}-{n}") if kind == design_evidence.REVIEWS[0] else None
    stage = stage or design_evidence.review_stage(design_text)
    if not applied and own == len(entries):
        design_text = design_evidence.review_text(design_text, stage)
    held = []

    def assessed():
        """-> each area assessed in the research that stands for the design, read once: the areas of the verdicts carried
        forward from an earlier major version, then the Area of each verdict the binding research is read with, as
        researched_areas gives them."""
        if not held:
            admitted, _, _ = design_coverage.admitted_research(design, design_text, design_evidence.read_plan(design_text))
            held.append([p for p, _ in admitted] + design_evidence.researched_areas(design, entries, design_evidence.binding(entries, design)))
        return held[0]

    reach = design_evidence.step_places(design_text)
    if applied:
        reach.update(design_evidence.changed_files(root, design_text, design.resolve()))
    return {"assessed": assessed, "design_path": design, "stage": stage, "reach": reach,
            # whether the user ended the round: True of an independent review round whose phase holds the approval before its
            # entry, and of one a set of steers changing the goals or the frame ended while it ran or was settled; None
            # where a logged round's steer leaves it undecided, the round then held to neither rule of Causes
            "ended": kind == design_evidence.REVIEWS[0] and (any(i < own for i in approvals) or steer_cut(
                design_text, kind, n, design_evidence.report_version(design_evidence.read_report(spec_text.read(path))) if path.is_file() else None)),
            "root": root, "kind": kind, "entry": "%s-%d" % (kind, n), "design": fields.get("Name", design.stem),
            "applied": applied, "reviewer": reviewer, "entries": entries, "design_rel": design_evidence.rel_to(design, root),
            "design_text": design_text, "steps": design_evidence.step_lines(design_text), "report_rel": design_evidence.rel_to(path, root),
            "folder": design_evidence.rel_to(path.parents[1], root) + "/",
            "trace_outcome": kind == "self-review" and not applied and not approvals,
            # a pass: a self-review over the applied work standing after an earlier self-review of the same apply,
            # whatever sent the work to proving the fixes, as is_pass reads it
            "proving": kind == "self-review" and applied and design_stamped_digests.is_pass(entries[start:own]),
            "judgment_settlements": [],
            "ground": design_evidence.search_ground(root, design_evidence.rel_to(design, root), design_text, sorted(reach), kept),
            "kept": bool(kept),
            "record": design_report_research.phase_record(design, entries, applied, root, start=start) if not reviewer else [],
            "goals": {dict(r).get("Name", "").strip() for r in design_evidence.records(design_evidence.section(design_text, "Design Goals")) or []},
            "counted": counted_reports(root, design, entries[:own]) | {design_evidence.rel_to(path, root)},
            "rounds": design_report_research.rounds_since_the_last_reading(design, entries, root) if kind == "self-review" else [],
            "follows_change": kind == "self-review" and design_report_research.follows_a_rounds_change(design, entries, applied),
            "changes": design_evidence.work_changes(root, earlier)[0] if earlier else {},
            "trace_baseline": earlier,
            "taken_up": frozenset(),
            "rule": lambda part: rules.get(part, design_evidence.FORM_RULE)}


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
def written_before(rep, kind, fields, standing):
    """-> the parts of today's form a report was written before, each named by the field or the part it lacks. A report
    whose entry the log holds, its entry's fields given, is read under the form it was written with. So is one its
    current stamp says was found whole, where the field came after a stamped report could wait for its entry. This is
    the one place that decides it: a check of a part asks only whether the part is named here."""
    logged = fields is not None
    reading = [f["key"] for f in rep["blocks"].get("Reading", [])]
    lacks = lambda key, records: not any(key in r for r in records)
    unrecorded = logged and design_evidence.SETTLED_JUDGMENTS not in fields
    judged = {design_evidence.GOAL_COMPARISON, design_evidence.FRAME_COMPARISON}.intersection(rep["title"]) or {design_evidence.GOAL_JUDGMENTS, design_evidence.FRAME_JUDGMENTS}.intersection(dict(rep["parts"]))
    findings = rep["records"]["Findings"]
    old_audit = (standing and kind in design_evidence.AUDITS and lacks("Audit Finding", findings)
                 and any(f.get("Verdict") != "review observation" for f in findings))
    rows = ((design_evidence.READ_VERSION, logged and reading and design_evidence.READ_VERSION not in reading),
            ("Ending", logged and "Ending" not in design_evidence.settlement_block(rep)),
            (design_evidence.GOAL_JUDGMENTS, logged and not judged),
            (design_evidence.FRAME_JUDGMENTS, logged and design_evidence.FRAME_COMPARISON not in rep["title"] and design_evidence.FRAME_JUDGMENTS not in dict(rep["parts"])),
            (design_evidence.SETTLED_JUDGMENTS, unrecorded and kind in design_evidence.REVIEWS),
            ("Order", unrecorded and lacks("Order", rep["settlements"])),
            *((key, logged and lacks(key, rep["settlements"])) for key in ("Required By", design_evidence.DEPARTURE_REASON, design_evidence.CONFIRMED_BY, "Sift")),
            ("Audit Finding", old_audit),
            (design_evidence.AUDIT_FINDINGS, old_audit and lacks(design_evidence.AUDIT_FINDINGS, rep["records"]["Findings"])),
            (design_evidence.CONSTRUCT, standing and lacks(design_evidence.CONSTRUCT, rep["records"]["Builder Checks"])))
    return {part for part, holds in rows if holds}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def entry_report_problems(root, design, design_text, kind, n, report_text=None, judgments=None, script_output=None):
    """-> ([(rule, message)] refusing a check's entry, the report read): the report held to its form and its layout,
    each value holding places in its form, each Finding settled once, each key naming a record, each Search's matches
    covered, each place its Reads hold assessed where it holds Read Assessments, each marked Finding anchored in the
    design, and its records covering what its check had to cover. A report the builder writes alone is held so in
    every part. One a cold agent wrote was held so in that agent's parts as it was handed back and as it was taken up,
    by handed_back_problems, and is held here in the builder's parts alone: each check passes over the lines cold_lines
    gives, so nothing the design or the files have come to hold since the take-up refuses a part the cold agent wrote,
    which cold_parts_problems holds to its fingerprint as the entry is appended. A report whose entry the log holds
    already is read against the log as it stood before that entry, and under the form it was written with, as
    written_before decides it; report_text, where given, is read in place of the file."""
    full = design_evidence.log_entries(design_text)
    own = next((i for i, (k, m, _) in enumerate(full) if k == kind and m == n), None)
    entries = full[:len(full) if own is None else own]
    path = design_evidence.report_file(design, kind, n)
    raw_report = spec_text.read(path) if report_text is None else report_text
    rep = design_evidence.read_report(raw_report)
    ctx = report_context(root, design, design_text, kind, n, entries)
    if kind in design_evidence.REVIEWS:
        if judgments is None:
            judgments = design_verification.round_judgments(design, entries, full[own][2] if own is not None else None)
        ctx["judgment_settlements"] = judgments.settlements
    ctx["logged"] = own is not None
    # a report the log holds, or one its current stamp says was found whole, is read under the form it was written with
    ctx["standing"] = own is not None or (report_text is None and design_evidence.report_stamp(raw_report) is not None
                                          and not design_stamp_problems.stamp_problems(root, design_text, kind, entries, path, judgments))
    if script_output is not None:
        selected = design_verification.current_trace_requirements(rep, ctx)
        ctx["trace_selection"] = selected
        raw_report = design_actions.with_script_output(raw_report, design_verification.trace_output(ctx, selected) + script_output)
        rep = design_evidence.read_report(raw_report)
        rep["checked_text"] = raw_report
    taken_up = ctx["taken_up"] = design_evidence.cold_lines(rep, kind)
    earlier = ctx["written_before"] = written_before(rep, kind, full[own][2] if own is not None else None, ctx["standing"])
    if design_evidence.SETTLED_JUDGMENTS in earlier:
        # Earlier rounds recorded only the review and its judgments.
        review = design_evidence.REVIEWS[int(ctx["applied"])]
        settled_over = tuple(design_evidence.report_file(design, k, 1).parent for k in (review, design_evidence.JUDGMENT))
        ctx["record"] = [(p, r) for p, r in ctx["record"] if (Path(root) / p).parent in settled_over]
    problems = design_evidence.form_problems(rep, ctx, design_evidence.report_types(), design_evidence.report_parts())
    if judgments is not None:
        problems.extend((design_evidence.RECORDED_JUDGMENTS_RULE if own is not None else design_evidence.LOG_RULE, msg) for msg in judgments.problems)
    if rep["in_form"]:
        named = design_report_research.named_reports(design, entries, root)
        problems += design_evidence.layout_problems(rep, root, taken_up) + design_evidence.places_problems(rep, design_evidence.report_types(), taken_up)
        if design_evidence.report_ending(rep) != design_evidence.CUT_SHORT:
            problems += [(design_evidence.PLACES_RULE, p) for p in design_evidence.unresolved_places(root, design_text, design_evidence.report_places(rep, taken_up), design_evidence.search_commits(rep))]
        problems += design_evidence.settled_problems(rep, ctx) + design_triaged_run.audit_carried_problems(rep, ctx) + design_evidence.key_problems(rep, ctx, named) + design_report_research.search_problems(rep, ctx)
        problems += design_report_research.reads_assessed_problems(rep, ctx) + design_report_research.anchor_problems(rep, ctx) + cover_problems(rep, ctx)
        if "Order" not in earlier:
            problems += design_evidence.order_problems(rep, ctx, named)
        if "Required By" not in earlier:
            problems += design_evidence.justified_problems(rep, ctx) + design_evidence.authority_problems(rep, ctx) + design_evidence.sift_problems(rep, ctx)
        problems += design_evidence.departure_problems(rep, ctx)
        # the checks run only as an entry is appended: a cold agent's parts against their fingerprints, and the
        # coverage of the binding research where the entry is the one it sits at
        if own is None:
            if kind in design_evidence.REVIEWS + (design_evidence.JUDGMENT,):
                problems += design_cold_parts_problems.cold_parts_problems(rep, kind)
            if design_evidence.coverage_due(design, kind, entries):
                problems += design_causes.union_coverage_problems(root, design, design_text, entries, ctx)
                problems += design_goals_searched_problems.goals_searched_problems(root, design, design_text, entries)
    return [(rule, "%s: %s" % (ctx["report_rel"], msg)) for rule, msg in problems], rep

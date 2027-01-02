"""Log for design documents."""

import audit_requests
import design_evidence
from . import _archive as design_archive
from . import _cold_parts_problems as design_cold_parts_problems
from . import _dependencies as design_dependencies
from . import _entries as design_entries
from . import _frame_change_activity as design_frame_change_activity
from . import _history_fields as design_history_fields
from . import _inventory as design_inventory
from . import _issues as design_issues
from . import _launches as design_launches
from . import _review_launches as design_review_launches
from . import _questions as design_questions
from . import _review_basis as design_review_basis
from . import _settlement as design_settlement
from . import _stamp_problems as design_stamp_problems
from . import _triaged_run as design_triaged_run
from . import _verification as design_verification
from . import _with_entry as design_with_entry
import spec_text
import json
from pathlib import Path
import tempfile
from . import _publication
import subprocess
import sys


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def keep_earlier(root, folder):
    """Keep the copy at a design's first apply entry, and leave a copy already standing as it is: each file of the
    project but the working files and what the stack excludes. The file naming the Revision is written last, so a copy
    cut short is never read as one."""
    if design_evidence.is_kept(folder):
        return
    design_evidence.drop(folder)
    design_evidence.keep_others(root, folder)
    audit_requests.keep_files(root, folder, design_evidence.evidence_revision(root))


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against
# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: entry-names-a-stamped-report]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def log_entry(value):
    """--log-entry DESIGN KIND [FIELD=VALUE ...]: appends an entry to the design's log, its count among its kind and
    the UTC time it is appended. It refuses an entry out of its type; an entry the freeing of a design alone appends;
    any entry to a design outside a plans folder or with an invalid Status; any entry except observation-triaged
    pending release from a finished or gone design; an entry of work past the frame to a design naming an unfinished
    design, as held_back gives them; and a check's entry until its report holds a current stamp or a verified failure
    receipt for a completed unsuccessful pass proving fixes with a counted finding. The counts and the version its
    Reading holds are taken from the report. An entry answering an audit's Request takes the audit and its report from
    that Request, and an `audit-completed` entry of the specs is refused until the run has ended and takes its
    Unanswered count from the run. It reads the design's header and log, for a steer the names of its steering
    decisions, for an entry naming sub-scopes the canon's table of them, and for a refusal guarding the workflow what
    that refusal reads. It checks a check's report no further and runs no test. A plan decision may precede
    readiness. The same write records any resulting transition. A finished design keeps its Status.
    Appending a design's first `apply` entry in a project with no last commit, it keeps in the design's
    folder the copy of the project's files every check of the work reads its change against; -> 0, 1 where it is
    refused, 2 for a usage error."""
    import audit_run
    if len(value) < 2:
        sys.stderr.write("--log-entry takes a design document, a kind and the kind's fields as FIELD=VALUE\n")
        return 2
    design = design_evidence.design_file(value[0])
    if design is None:
        return 2
    kind, pairs = value[1], value[2:]
    if any("=" not in p for p in pairs):
        sys.stderr.write("--log-entry: each field is given as FIELD=VALUE\n")
        return 2
    fields = [tuple(s.strip() for s in p.split("=", 1)) for p in pairs]
    values, counts, kinds, declared = design_evidence.log_type()
    if declared or kind not in kinds:
        return design_evidence.report("log-entry, not logged", [(design.stem, p) for p in
                                                     [p for _, p in declared] + design_entries.entry_problems(kind, fields, values, counts, kinds)])
    if kind in design_evidence.HISTORICAL_TRIAGES:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, f"{kind} is a read-only historical triage, use {design_evidence.TRIAGE}")])
    if kind == design_evidence.OLD_REASSESSMENT:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "a `reassessment` entry, written in no entry now: the step "
                                                 "back takes a `step-back` entry, and a design reassessment a "
                                                 "`design-reassessment` entry")])
    if any(k == design_archive.CUTS_SHORT for k, _ in fields):
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "a Cuts Short, written in no entry now: a check's report "
                                                 "states how it ended, and the Running Work holds the calls on work "
                                                 "that had handed nothing back")])
    given = [k for k, _ in fields if counts.get(k)]
    if given:
        return design_evidence.report("log-entry, not logged", [(design_evidence.COUNT_RULE, "a count given, which is taken from the check's report "
                                                      "alone: " + ", ".join(given))])
    held = dict(fields)
    if design_evidence.SETTLED_JUDGMENTS in held:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "Settled Judgments is derived from the checked round")])
    if "Report Digests" in held or "Frame Changes" in held:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "evidence fields are generated by the script")])
    # a design reassessment's entry states its cause, and holds what the user decided and its diagnosis where that
    # cause is a step back, and neither for a changed foundation
    if kind == design_evidence.DESIGN_REASSESSMENT and design_evidence.CAUSE not in held:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "a design-reassessment entry holding no Cause: it states "
                                                 "what caused the design reassessment, `%s:` and each design the design "
                                                 "was freed from, or `%s:` and what brought the design to the step back"
                                                 % (design_evidence.CHANGED_FOUNDATION, design_evidence.STEP_BACK))])
    # the entries of a design freed for a changed foundation are appended by the freeing alone, with the names it
    # removes
    freeing = (kind == design_evidence.DESIGN_REASSESSMENT and (design_evidence.read_cause(held[design_evidence.CAUSE]) or ("",))[0] == design_evidence.CHANGED_FOUNDATION) \
        or (kind == "entered" and held.get("Reason") == design_evidence.FREED)
    if freeing:
        return design_evidence.report("log-entry, not logged", [(design_evidence.BLOCKS_RULE, "an entry of a design freed for a changed foundation, which "
                                                 "--free-design alone appends, as it removes each name of a finished or "
                                                 "gone design from the design's Depends On Designs")])
    raw = design.read_bytes().decode("utf-8")
    inputs = []
    refused = design_evidence.held_back(design, kind)
    if refused:
        return design_evidence.report("log-entry, not logged", [(design.stem, p) for p in refused])
    directed = design_evidence.continuation(design)
    if directed and kind in ("apply", "apply-authorized", "plan-approval"):
        return design_dependencies.direct_apply([value[0], "resume"])
    if directed and kind in ("entered", "plan-change", "frame-agreed", "drafting-finished", "another-round", "design-reassessment", "steer"):
        return design_evidence.report("log-entry", [(design.stem, "the design is frozen")])
    raw = directed["view"] if directed else raw
    text = raw.replace("\r\n", "\n")
    so_far = design_evidence.log_entries(text)
    active = any(k == design_evidence.HISTORY for k, _, _ in so_far)
    if not active and kind in ("observation-triaged", *design_review_basis.READINGS):
        # Preserve the earlier log. Publish the boundary and the first recorded activity in one write.
        text, _ = design_with_entry.with_entry(text, design_evidence.HISTORY, design_history_fields.history_fields(design.resolve(), text))
        so_far = design_evidence.log_entries(text)
        active = True
    if kind == design_evidence.HISTORY:
        if fields or active:
            return design_evidence.report("log-entry, not logged", [(design.stem, "history boundary is generated once")])
        fields = design_history_fields.history_fields(design.resolve(), text)
    elif kind in design_evidence.VALIDATIONS or kind == "dependencies-cleared":
        return design_evidence.report("log-entry, not logged", [(design.stem, "only the originating action records " + kind)])
    elif not active and (design_evidence.ACTIVITY in kinds[kind] or kind in ("frame-agreed", "drafting-finished")):
        return design_evidence.report("log-entry, not logged", [(design.stem, "start activity history first")])
    running, unrecorded = design_evidence.unrecorded_attempts(design.resolve())
    if not directed and (running or unrecorded):
        return design_evidence.report("log-entry, not logged", [(design.stem, p) for p in unrecorded or [
            design_evidence.VALIDATION_RUNNING + ": log the entry once it ends"]])
    if kind in (*design_review_basis.READINGS, "review-started") and (design_evidence.ACTIVITY in held or "Value" in held or (kind in design_review_basis.READINGS and "Subject" in held)):
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "the script supplies the reading proof")])
    if kind in (*design_review_basis.READINGS, "plan-change", "review-started") and (active or design_review_basis.step_back_due(so_far, design_review_basis.dependency_named(text), design)):
        launch = kind == "review-started"
        stage = design_evidence.review_stage(text) if launch else None
        if stage == "drafting":
            return design_evidence.report("log-entry, not logged", [(design.stem, "current drafting completion missing or unknown")])
        proof = design_history_fields.launch_proof(design, text, so_far, held.get("Subject")) if launch else None
        action = design_review_launches.readiness(so_far, launch, proof, design_review_basis.dependency_named(text), launch and design_review_basis.already_reported(design, held.get("Subject")), design)
        if action not in ("allow revision", "record the start before dispatch"):
            if launch and not design_evidence.over_applied(so_far) and action.endswith("the missing reading"):
                action += ": current self-review followed by successful validation required for a plan or proposal"
            return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, action)])
        if launch:
            fields.extend(("Value", item) for item in proof)
        if kind == "self-review" and design_evidence.review_stage(text, self_review=True) == "steps" and design_review_basis.review_digest(kind, so_far) != design_review_basis.plan_digest(text):
            return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "repeat design-refactor-refine on the current plan")])
    if kind == "frame-change":
        if len(fields) != 1 or not held.get("Subject"):
            return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "frame-change needs only Subject")])
        try:
            fields = design_frame_change_activity.frame_change_activity(text, held.pop("Subject"))
        except ValueError as exc:
            return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, str(exc))])
    if "Subject" in held:
        parts = [v for k, v in fields if k == "Value"]
        fields = [(k, v) for k, v in fields if k not in ("Subject", "Value")]
        if design_evidence.ACTIVITY not in kinds[kind] or sum(p.split("=", 1)[0].strip() == "Subject" for p in pairs) != 1:
            return design_evidence.report("log-entry, not logged", [(design.stem, "expected one activity subject")])
        position = kinds[kind].index(design_evidence.ACTIVITY)
        fields[position:position] = design_questions.activity_fields(held["Subject"], parts if len(parts) > 1 else next(iter(parts), None))
    if design_evidence.BASIS in held:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "Review Basis is generated by the script")])
    if active and kind == "review-started" and design_evidence.over_applied(so_far):
        if not str(design_evidence.activity_data(dict(fields)).get("subject")).startswith("post-apply-review-"):
            return design_evidence.report("log-entry, not logged", [(design.stem, "expected post-apply review over applied work")])
    if active and kind in ("frame-agreed", "review-started", "self-review") and not design_evidence.over_applied(so_far):
        if kind == "frame-agreed":
            stage = "proposal"
        elif kind == "self-review":
            stage = design_evidence.review_stage(text, self_review=True)
            if stage == "drafting":
                return design_evidence.report("log-entry, not logged", [(design.stem, "current drafting completion missing or unknown")])
        if kind == "self-review" and stage == "steps" and (design_evidence.section(text, "Design Plan Steps") or "").strip() == design_evidence.NOT_YET_DRAFTED:
            return design_evidence.report("log-entry, not logged", [(design.stem, "its steps are not yet drafted")])
        if kind == "review-started" and not str(design_evidence.activity_data(dict(fields)).get("subject")).startswith(design_evidence.REVIEWS[0] + "-"):
            return design_evidence.report("log-entry, not logged", [(design.stem, "expected independent review before the apply")])
        if kind != "frame-agreed" or design_evidence.activity_progress(so_far, design_evidence.steer_changes(text))[0] is not True:
            fields.append((design_evidence.BASIS, design_evidence.review_basis(text, stage)))
    # an autopilot entry only where the log allows it, by whether the autopilot stands enabled as it is appended
    refused = design_with_entry.autopilot_problems(so_far, kind, design_evidence.steer_changes(text))
    if refused:
        return design_evidence.report("log-entry, not logged", [(design_with_entry.AUTOPILOT_RULE, p) for p in refused])
    # each kept observation held to its form as each entry is appended, through the apply as before it
    kept = design_evidence.observation_problems(design, text)
    if kept:
        return design_evidence.report("log-entry, not logged", [(design_evidence.OBSERVATION_RULE, p) for p in kept])
    count = design_with_entry.next_count(text, kind)
    audit_event = kind in design_evidence.AUDIT_OUTCOMES + (design_evidence.REQUEST, design_evidence.TRIAGE, design_evidence.BYPASS, design_evidence.UNFINISHED_CALL)
    if audit_event:
        if kind != design_evidence.REQUEST and not design_evidence.is_applying(text):
            return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, f"{kind} stands outside an apply")])
        if len(held) != len(fields) or any("\n" in v or "\r" in v for _, v in fields):
            return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "duplicate or multiline audit field")])
        if kind in design_evidence.AUDIT_OUTCOMES + (design_evidence.TRIAGE, design_evidence.UNFINISHED_CALL):
            request = held.get("Request", "")
            origin = next((f for k, n, f in so_far if k == design_evidence.REQUEST and f"{k}-{n}" == request), None)
            if not origin:
                return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "unknown audit Request: " + request)])
            for key in ("Audit", "Audit Report"):
                held.setdefault(key, origin.get(key, ""))
            # the count the report names, taken from the run and never from its writer
            if kind == "audit-completed" and held["Audit"] == "specs":
                count_left = audit_run.unanswered(design_evidence.repo_root() / held["Audit Report"])
                if count_left is None:
                    return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, "the audit's run has not ended: run --join-answers until it writes its report")])
                held["Unanswered"] = str(count_left)
    try:
        dispatch = (design, text) if kind == design_evidence.REQUEST else None
        _, current = audit_requests.audit_history(so_far + [(kind, count, held)], dispatch=dispatch)
        if audit_event:
            fields = [(k, held[k]) for k in kinds[kind] if k in held] + [(k, v) for k, v in fields if k not in kinds[kind]]
        if kind == "audit-completed":
            run = current[held["Audit"]]
            path = design_evidence.audit_destination(design_evidence.repo_root(), design_evidence.AUDIT_SKILLS[run.audit], run.path)
            mismatch = audit_requests.assignment_scope_problems(path, run.scope, run.targeted) + audit_requests.matching_run(design_evidence.repo_root(), path, run)
            if run.audit == spec_text.CODE:
                mismatch += audit_requests.incomplete_code_report(path)
            if mismatch:
                raise ValueError(mismatch[0] + ". Record audit-failed for a confirmed unusable return.")
    except (ValueError, OSError, RuntimeError) as error:
        return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, str(error))])
    # a check's entry, distinct from a launch recording its settings, names its report, which stands in the design's folder before the entry does
    read_version = None
    if design_evidence.report_fields(kinds[kind]):
        root = design_evidence.repo_root()
        report_path = design_evidence.report_file(design, kind, count)
        if not report_path.is_file():
            return design_evidence.report("log-entry, not logged", [(design.stem, "a check's entry whose report does not stand in "
                                                          "the design's folder: " + design_evidence.rel_to(report_path, root))])
        # no check's entry before the agreement of its major version's goals, the major version its report's Reading
        # records, or, where the Reading records none, the design's current one
        report_bytes = report_path.read_bytes()
        inputs.append((report_path, report_bytes))
        accepted_text = report_bytes.decode("utf8").replace("\r\n", "\n")
        found = design_evidence.read_report(accepted_text)
        read_version = design_evidence.report_version(found)
        if not design_evidence.agreed_before(so_far + [(kind, count, {})], len(so_far), read_version):
            return design_evidence.report("log-entry, not logged", [(design_evidence.GOALS_AGREED_RULE, "a check's entry with no goals-agreed entry "
                                                     "before it in its major version, the one its report's Reading "
                                                     "records, or the design's current one where it records none")])
        # the report validated apart, by its stamp, which the appending reads in place of checking the report again or
        # running a test
        judgments = design_verification.round_judgments(design, so_far) if kind in design_evidence.REVIEWS else None
        receipt = None
        if kind == "self-review" and design_stamp_problems.proving_fixes(so_far) and design_evidence.report_stamp(accepted_text) is None:
            negative = report_path.with_suffix(".unsuccessful")
            if negative.is_file():
                files = design_cold_parts_problems.report_stamp_files(root, text, kind, so_far, design)
                saved = negative.read_bytes()
                if saved == design_evidence.report_hash(root, accepted_text, files).encode():
                    receipt = saved
        problems = [] if receipt else design_stamp_problems.stamp_problems(
            root, text, kind, so_far, report_path, judgments, accepted_text)
        if problems:
            return design_evidence.report("log-entry, not logged", problems)
        if judgments is not None:
            keys = (f"{design_evidence.JUDGMENT}-{path.stem}" for path in judgments.reports)
            fields.append((design_evidence.SETTLED_JUDGMENTS, "; ".join(keys) or "none"))
        # the entry holds the version its report read, one the log held
        versions_held = [design_evidence.FIRST_VERSION] + design_evidence.versions(so_far, design_evidence.steer_changes(text))
        if read_version is not None and read_version not in versions_held:
            return design_evidence.report("log-entry, not logged", [(design_evidence.ENTRY_AT_VERSION_READ, "%s's Reading holds Design Version %s, a "
                                                     "version the design's log never held"
                                                     % (design_evidence.rel_to(report_path, root), design_evidence.version_text(read_version)))])
        if active and kind in design_review_basis.READINGS:
            basis = dict(fields).get(design_evidence.BASIS, "")
            if kind == "self-review" and design_evidence.over_applied(so_far):
                value = design_evidence.report_stamp(accepted_text) or "failed:" + receipt.decode("utf8")
            elif kind == "self-review" and basis.startswith("proposal:"):
                value = basis
            else:
                value = design_review_basis.plan_digest(text)
            fields.extend(design_questions.activity_fields(f"{kind}-{count}", value))
        if "Report Digests" in kinds[kind]:
            bodies = [accepted_text]
            if judgments is not None:
                inputs.extend(judgments.reports.items())
                bodies.extend(data.decode("utf8") for data in judgments.reports.values())
            fields.append(("Report Digests", design_issues.report_digests(bodies)))
        taken = design_evidence.report_counts(found)
        supplied = dict(fields)
        if design_evidence.BASIS in supplied and ("Review Basis: " + supplied[design_evidence.BASIS]) not in (design_evidence.section(accepted_text, "Script Output") or "").splitlines():
            return design_evidence.report("log-entry, not logged", [(design.stem, "self-review belongs to different work")])
        # the kind's fields in their declared order, each count the report's; a field the kind does not give kept, so it
        # is refused as one out of its type
        fields = [(k, str(taken[k])) if counts.get(k) else (k, supplied[k]) for k in kinds[kind]
                  if counts.get(k) or k in supplied] + [(k, v) for k, v in fields if k not in kinds[kind]]
    if active and kind in ("frame-change", "steer", "frame-invalidated"):
        if not any(k == "inventory-started" for k, _, _ in so_far):
            text, _ = design_with_entry.with_entry(text, "inventory-started", design_questions.activity_fields(so_far[-1][2]["Entry"]))
            so_far = design_evidence.log_entries(text)
        if kind != "frame-change":
            changes = design_evidence.steer_changes(text)
            try:
                pending = design_inventory.inventory_queue(so_far, changes)
                links = design_inventory.frame_links(pending, (kind, count, dict(fields)), changes)
            except (KeyError, ValueError) as exc:
                return design_evidence.report("log-entry, not logged", [(design_evidence.LOG_RULE, str(exc))])
            fields.append(("Frame Changes", links))
    problems = design_entries.entry_problems(kind, fields, values, counts, kinds)
    if kind == design_evidence.DESIGN_REASSESSMENT and not problems and "Diagnosis" in dict(fields):
        decisions = design_archive.fact_values("design reassessment")
        if dict(fields).get("Decision") not in decisions:
            problems.append("a design-reassessment entry's Decision is not one of %s: %s"
                            % (", ".join(decisions), dict(fields).get("Decision")))
        problems += design_archive.diagnosis_problems(design_evidence.repo_root(), design, text, count, dict(fields))
    # the Reason of an `entered` entry is a value the entry reason takes now, so an old log's value is appended in
    # no entry
    if kind == "entered" and not problems:
        reasons = design_archive.fact_values("entry reason")
        if dict(fields).get("Reason") not in reasons:
            problems.append("an entered entry's Reason is not one of %s: %s" % (", ".join(reasons), dict(fields).get("Reason")))
    if kind == design_evidence.TRIAGE and not problems:
        run = current[held["Audit"]]
        try:
            # The stamp covers the triage. A late answer can still change the run it settles.
            source = design_evidence.triaged_report(root, found, run)
            earlier = design_settlement.written_before(found, kind, None, standing=True)
            problems.extend(design_triaged_run.run_coverage_problems(found, run.audit, run.path, spec_text.read(source), earlier))
        except (ValueError, OSError, RuntimeError) as error:
            problems.append(str(error))
    if problems:
        return design_evidence.report("log-entry, not logged", [(design.stem, p) for p in problems])
    # the version after this entry raises it, written to the header, and stamped on the entry, a check's at the
    # version its report read
    new, block = design_with_entry.with_entry(text, kind, fields, read_version)
    approval_record = None
    if kind in design_dependencies.STATUS_ENTERED and dict(design_evidence.read_design(design)[1]).get("Status") not in design_evidence.FINISHED:
        status = design_dependencies.STATUS_ENTERED[kind]
        if active and kind == "plan-approval" and design_evidence.step_places(text):
            header = design_evidence.opening_fields(design_evidence.header_text(text))
            try:
                decision_inputs = design_archive.approval_inputs(design.resolve(), text)
                approval_record = {"inputs": decision_inputs, "entry": design_evidence.log_entries(new)[-1][2]}
                if design_evidence.validation(text, header)[0] != "validated":
                    status = "in-progress"
                else:
                    proof = design_archive.validation_support(design.resolve(), text, design_evidence.design_folder(design.resolve()), current=True)
                    if not proof or "inputs" not in proof:
                        status = "in-progress"
            except (OSError, ValueError, TypeError, KeyError) as error:
                return design_evidence.report("log-entry", [(design.stem, str(error))])
        if kind == "plan-approval" and any(r == design_evidence.UNFINISHED_NAME for _, r in design_evidence.own_names(design) or []):
            status = "in-progress"
        new = design_dependencies.with_status(new, status)
    if directed and kind in ("committed", "applied-without-commit", "abandoned"):
        new = design_dependencies.with_status(new, "abandoned" if kind == "abandoned" else "complete")
    if active or kind == design_evidence.HISTORY:
        errors = design_launches.activity_problems(design.resolve(), new, appending=kind)
        if errors:
            return design_evidence.report("log-entry, not logged", [(design.stem, p) for p in errors])
    if kind == "apply" and not directed and design_evidence.step_places(text):
        if design_evidence.validation(text, design_evidence.opening_fields(design_evidence.header_text(text)))[0] != "validated":
            return design_evidence.report("log-entry", [(design.stem, "ordinary application requires current validation")])
    if active and kind == "branch-created":
        branch, base = design_evidence.activity_data(dict(fields))["value"]
        head = subprocess.run(["git", "show-ref", "--verify", "--hash", "refs/heads/" + branch],
                              cwd=design_evidence.repo_root(), capture_output=True, text=True, **spec_text.NO_WINDOW)
        if head.returncode or head.stdout.strip() != base:
            return design_evidence.report("log-entry, not logged", [(design.stem, "branch does not point to authorized base")])
    if active and kind == "handoff-chosen":
        baseline = design_evidence.design_folder(design.resolve()) / "scratch" / "destinations" / f"{kind}-{count}.json"
        design_evidence.save_attempt(baseline, design_evidence.destination_records(design.resolve(), design_evidence.activity_data(dict(fields))["value"]))
    if active and kind in ("design-spawned", "follow-up-logged", "handoff-updated"):
        execution = design_evidence.activity_data(dict(fields))
        decision = execution["subject"]
        work = next(design_evidence.activity_data(f)["subject"] for _, _, f in so_far if f["Entry"] == decision)
        baseline = design_evidence.design_folder(design.resolve()) / "scratch" / "destinations" / (decision + ".json")
        before = json.loads(spec_text.read(baseline)) if baseline.is_file() else {}
        after = design_evidence.destination_records(design.resolve(), execution["value"])
        if kind == "follow-up-logged" or kind == "handoff-updated" and "approved" in before:
            witnessed = (("follow-up-logged" in before) == (kind == "handoff-updated")
                         and after.get("follow-up-logged") is not None
                         and after["follow-up-logged"] == before.get("approved")
                         and after["follow-up-logged"] != before.get("follow-up-logged"))
        elif kind == "handoff-updated":
            witnessed = any(k == "design-spawned" and k in before and body.count(work) > before[k].count(work)
                            for k, body in after.items())
        else:
            witnessed = (kind not in before and kind in after
                         and kind + ":" + execution["value"] in design_review_basis.linked_activities(design.resolve()))
        if not witnessed:
            return design_evidence.report("log-entry, not logged", [(design.stem, "no matching destination write for " + decision)])
        receipt = design_evidence.design_folder(design.resolve()) / "scratch" / "placements" / (decision + ".json")
        design_evidence.save_attempt(receipt, [f"{kind}-{count}", work, execution["value"]])
    # at a design's first apply, where the project has no last commit, the design script keeps a copy of the project's
    # files in the design's folder, which every check of the work reads its change against and which goes as the design
    # is archived. A reapply after a send-back leaves it, and so does a refused entry.
    if kind == "apply" and design_evidence.last_commit(design_evidence.repo_root()) is None:
        root, copy = design_evidence.repo_root(), design_evidence.design_folder(design) / design_evidence.APPLYING_COPY
        copy.parent.mkdir(parents=True, exist_ok=True)
        if copy.resolve() != copy.absolute() or (copy.exists() and not copy.is_dir()):
            raise design_evidence.ResearchError("invalid baseline " + str(copy))
        with tempfile.TemporaryDirectory(dir=copy.parent) as folder:
            staged = None
            if not design_evidence.is_kept(copy):
                staged = Path(folder) / copy.name
                keep_earlier(root, staged)
            with _publication.publication_turn(design):
                if design_evidence.directed_at(design):
                    raise design_evidence.ResearchError("the plan is frozen")
                try:
                    if staged:
                        # a copy cut short is replaced whole; the folder naming its Revision goes in last
                        design_evidence.drop(copy)
                        for new_folder, place in reversed(list(zip(design_evidence.copy_folders(staged), design_evidence.copy_folders(copy)))):
                            new_folder.rename(place)
                    _publication._publish(design, raw.encode("utf-8"), _publication.original_lines(raw, new), inputs, None)
                except BaseException:
                    if staged:
                        design_evidence.drop(copy)
                    raise
    else:
        if approval_record is not None:
            path = design_evidence.validation_folder(design.resolve()) / (approval_record["entry"]["Entry"] + ".json")
            design_evidence.save_attempt(path, approval_record)
        design_with_entry.write_design(design, raw, new, inputs=inputs)
    print("== log-entry\n" + block + "\n")
    return 0

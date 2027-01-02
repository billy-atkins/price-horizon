"""Inventory for design documents."""

import design_evidence
from . import _issues as design_issues
from . import _review_basis as design_review_basis
from . import _with_entry as design_with_entry


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def reassessment_fields(held, given, logged):
    """Preserve historical forms while requiring the diagnosed reach for new choices."""
    expected = design_evidence.cause_fields(held, given)
    if "Reach" in expected and all(k in held for k in expected):
        if held.get("Decision") != "reassess" or held.get("Reach") not in ("within agreement", "agreement changes"):
            raise ValueError("missing or inconsistent diagnosis decision")
    if logged and "Reach" not in held:
        return tuple(k for k in expected if k != "Reach")
    return expected


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def diagnosis_gaps(entries, appending=None):
    # Run from activity_problems on the candidate history, including the proposed entry.
    # The existing diagnosis check verifies the named file, entry and flaw set.
    due = stop = choice_key = None
    problems = []
    dependent = {*design_review_basis.READINGS, "goals-agreed", "validation-passed", "another-round", "plan-change", "review-started", "drafting-finished",
                 "frame-agreed", "plan-approval", "apply-authorized", "apply",
                 "committed", "applied-without-commit", "step-back", "step-back-choice"}
    for kind, _, fields in entries:
        if due and kind in dependent:
            problems.append(f"{fields['Entry']}: no design-reassessment entry since {choice_key} chose one")
            continue
        if kind == "step-back":
            stop = fields["Entry"]
        elif kind == "step-back-choice":
            choice = design_evidence.activity_data(fields)
            if stop and choice.get("subject") == stop and choice.get("value") == "design reassessment":
                due, choice_key = stop, fields["Entry"]
        elif (kind == design_evidence.DESIGN_REASSESSMENT and due
              and (design_evidence.read_cause(fields.get("Cause", "")) or (None,))[0] == design_evidence.STEP_BACK and fields.get("Diagnosis")):
            due = stop = None
    if due and appending is None:
        problems.append("resume diagnosis for " + due)
    return problems


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def diagnoses_due(entries, own, complete):
    launches, pending, reading = {}, [], None
    for entry in entries[:own]:
        kind, _, fields = entry
        if kind == design_evidence.DESIGN_REASSESSMENT:
            if fields.get("Diagnosis"):
                pending.append(fields["Diagnosis"])
            reading = None
            launches.clear()
        elif not pending:
            continue
        elif kind == "self-review":
            reading = (fields.get("Entry"), fields.get(design_evidence.BASIS))
            launches.clear()
        elif kind == "review-started":
            data = design_evidence.activity_data(fields)
            subject, proof = data.get("subject", ""), data.get("value")
            basis = fields.get(design_evidence.BASIS) or ""
            if (subject.startswith(design_evidence.REVIEWS[0] + "-") and basis.startswith("steps:")
                    and isinstance(proof, list) and proof and reading == (proof[0], basis)):
                launches[subject] = (fields["Entry"], basis)
        elif kind == "review-stopped":
            stopped = design_evidence.activity_data(fields)["subject"]
            launches = {k: v for k, v in launches.items() if v[0] != stopped}
        elif kind == design_evidence.REVIEWS[0]:
            launch = launches.pop(fields.get("Entry"), None)
            if launch and launch[1].startswith("steps:") and complete(entry):
                pending.clear()
    return pending


# @canon-spec specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Flaw
def linked_causes(flaw, keys):
    links = [part.strip().strip("`") for part in flaw.get("Root Cause", "").split(";")]
    if not all(links) or len(links) != len(set(links)) or set(links) - keys:
        raise ValueError("invalid diagnosis links")
    return links


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def autopilot_call(prefix, user_answer):
    return design_with_entry.autopilot_enabled(prefix) and not user_answer


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def original_agreement_matches(original, prior):
    # Final comparison in corroborates_agreement after replay.
    return original is not None and design_evidence.review_basis(original, "proposal").partition("+")[0] == prior


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def inventory_queue(entries, changes, direction=None):
    # On first write append inventory-started before the candidate, independently of history-started.
    active = False
    previous = "none"
    pending = []
    carried = []
    for index, entry in enumerate(entries):
        kind, _, fields = entry
        if kind == "inventory-started":
            if active or design_evidence.activity_data(fields)["subject"] != previous:
                raise ValueError("invalid inventory boundary")
            active = True
        elif not active:
            if kind == "frame-change" or "Frame Changes" in fields:
                raise ValueError("missing inventory boundary")
        elif kind == "frame-change":
            pending.append(fields)
        elif kind in ("steer", "frame-invalidated"):
            frame_links(pending, entry, changes, replay=True)
            pending.clear()
        elif direction and fields["Entry"] == direction:
            carried, pending = pending, []
        elif (pending and kind == "plan-approval" and direction and index + 1 < len(entries)
              and entries[index + 1][2]["Entry"] == direction):
            continue
        elif pending and (kind in ("review-started", "frame-agreed", "plan-approval", "apply",
                                    "drafting-finished", "autopilot-enabled", "apply-authorized")
                          or (kind == "step-back-choice" and
                              (design_evidence.activity_data(fields).get("value") == "approved" or
                               design_issues.is_apply_choice(design_evidence.activity_data(fields).get("value"))))):
            raise ValueError("unresolved frame change before " + kind)
        previous = fields["Entry"]
    return carried + pending


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def frame_links(pending, entry, changes, replay=False):
    # Accumulate frame-change fields since inventory-started or the last successful close.
    # Keep that queue across restarts. Clear it only after the decision is accepted.
    if entry[0] == "steer":
        subjects = {n for n in design_evidence.set_names(entry)
                    if any(part in design_evidence.MATERIAL for part in design_evidence.changes_parts(changes[n]))}
    elif entry[0] == "frame-invalidated":
        subjects = {design_evidence.activity_data(entry[2])["subject"]}
    else:
        raise ValueError("unexpected frame decision")
    names = [fields["Entry"] for fields in pending]
    if len(names) != len(set(names)) or {design_evidence.activity_data(f)["subject"] for f in pending} != subjects:
        raise ValueError("unmatched frame change")
    value = "; ".join(names) or "none"
    if replay and entry[2].get("Frame Changes") != value:
        raise ValueError("incorrect frame references")
    return value


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def inventory_steps(fields):
    count, *steps = design_evidence.activity_data(fields)["value"]
    if str(len(steps)) != count or len(set(steps)) != len(steps):
        raise ValueError("invalid step inventory")
    return steps


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def missing_step_answers(design_path, fields, checks):
    steps = inventory_steps(fields)
    prefix = fields["Entry"] + "--"
    event = (design_path, "Design Log Entries", "Entry: " + fields["Entry"])
    answered = set()
    for check in checks:  # review["records"]["Builder Checks"]
        if check["Kind"] != "step at frame change" or not check["Check"].startswith(prefix):
            continue
        step = check["Check"][len(prefix):]
        if step not in steps or step in answered or event not in design_evidence.place_list(check["Places Checked"]):
            raise ValueError("invalid step answer", step)
        if check["Result"].strip():
            answered.add(step)
    return set(steps) - answered


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def offer_allowed(milestones, at_step_back, reviewed_current_steps):
    return milestones == (True, True) and (at_step_back or reviewed_current_steps)


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def applied_answers(design_path, sources, checks):
    index = design_issues.issue_index(design_path, sources)
    for check in checks:
        if check["Kind"] != "applied issue":
            continue
        place, pair = index.get(check["Check"], (None, None))
        if not pair or place not in design_evidence.place_list(check["Places Checked"]):
            raise ValueError("unknown applied issue")
        yield pair, check["Result"]

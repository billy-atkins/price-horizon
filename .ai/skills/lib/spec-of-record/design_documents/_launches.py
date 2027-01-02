"""Check a design activity against the launches and evidence in its history."""

import design_evidence
from . import _agreement_stands as design_agreement_stands
from . import _applied_history as design_applied_history
from . import _inventory as design_inventory
from . import _issues as design_issues
from . import _review_launches as design_review_launches
from . import _review_basis as design_review_basis
import follow_ups
import spec_text
import json
import re
import subprocess


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: saved-validations-match]
def activity_problems(design, text, *, external=True, appending=None, for_review=False):
    entries, changes = design_evidence.log_entries(text), design_evidence.steer_changes(text)
    account = design_evidence.continuation(design)
    authority = account["authority"] if account else None
    direction = next((i for i, e in enumerate(entries) if e[2].get("Entry") == authority), None) if authority else None
    blocked = design_review_basis.dependency_named(text)
    start = next((i for i, e in enumerate(entries) if e[0] == design_evidence.HISTORY), None)
    if start is None:
        if not authority and design_review_basis.step_back_due(entries, blocked, design):
            return ["step back required: await the user's choice"]
        if external and any(design_evidence.validation_folder(design).glob("*.recorded")):
            return ["missing history boundary for saved validation results"]
        if any(e[0] in design_evidence.VALIDATIONS or e[0] in ("frame-agreed", "drafting-finished", "applied-reading", "frame-change", "inventory-started") for e in entries):
            return ["missing history boundary"]
        return []
    first = design_evidence.activity_data(entries[start][2])
    values = first.get("value")
    previous = entries[start - 1][2]["Entry"] if start else "none"
    if (first.get("subject") != previous or not isinstance(values, list) or len(values) < 3
            or any(x not in ("yes", "no", "unknown") for x in values[:2])):
        return ["invalid history boundary or initial milestones"]
    expected = set(values[3:])
    seen, used, problems, attempts = {}, set(), [], {}
    problems.extend(design_inventory.diagnosis_gaps(entries[start:], appending))
    pending_frames = []
    try:
        pending_frames = design_inventory.inventory_queue(entries, changes, authority)
        design_applied_history.check_issue_history(design, text, entries, appending)
    except (KeyError, TypeError, ValueError, OSError) as exc:
        problems.append("cannot establish decision history: " + str(exc))
    errors, agreement, _ = design_evidence.review_evidence(design, entries[start:], changes)
    problems.extend(errors)
    if (agreement and not pending_frames and not design_evidence.over_applied(entries) and agreement != design_evidence.review_basis(text, "proposal")
            and not design_agreement_stands.agreement_stands(design, text, entries, changes, agreement)):
        problems.append("proposal changed since agreement, record frame invalidation")
    current = next((e[2]["Entry"] for e in reversed(entries[:start]) if e[0] == "apply"), None)
    agreements = design_evidence.activity_progress(entries[:start + 1], changes)
    permission, abandoned, finished = None, False, False
    accepted, pending, placements = False, set(), {}
    problems.extend(design_evidence.required_paths(text, entries, design_evidence.repo_root())[1])
    launches = design_review_launches.Launches(blocked, expected, design)
    step_back = answer = None
    kinds, valued = design_evidence.log_type()[2], design_evidence.valued_activities()
    for index, entry in enumerate(entries[start + 1:], start + 1):
        kind, _, fields = entry
        key, data = fields["Entry"], design_evidence.activity_data(fields)
        subject, value = data.get("subject"), data.get("value")
        if kind == design_evidence.HISTORY:
            problems.append("history already started")
        if design_evidence.ACTIVITY in kinds.get(kind, ()) and not data and not (kind in design_review_basis.READINGS and design_evidence.ACTIVITY not in fields):
            problems.append(f"{key}: invalid or missing Activity")
            continue
        if kind in {"drafting-finished", "autopilot-enabled", "plan-approval", "plan-change"} and agreements[0] is not True:
            problems.append(f"{key}: current frame agreement missing or unknown")
        # an older launch recorded its assignment alone, and Launches judges what proves each launch
        if data and valued.get(kind) and not value and kind != "review-started":
            problems.append(f"{key}: missing activity detail")
        if valued.get(kind) is False and "value" in data:
            problems.append(f"{key}: an activity detail its kind does not take")
        if kind == "required-work" and (not isinstance(value, list) or len(value) != 2
                or any(not isinstance(v, str) or v.strip().lower() in ("", "none") for v in value)):
            problems.append(f"{key}: required work needs an Objective and a reason")
        if kind == "audit-repeated":
            last = {e[2].get("Audit"): e[2]["Entry"] for e in entries[:index] if e[0] == design_evidence.REQUEST}
            if subject not in last.values():
                problems.append(f"{key}: not the last {design_evidence.REQUEST} entry of an audit: {subject}")
        proposal_launch = (kind == "review-started" and agreements[0] is not True
                           and fields.get(design_evidence.BASIS, "").startswith("proposal:")
                           and str(subject).rpartition("-")[0] == design_evidence.REVIEWS[0])
        # A migrated application may predate the drafting milestone. Do not
        # extend that exception to an independent review beside the decision.
        migrated = (account and account.get("bootstrap") and direction is not None
                    and ((kind == "plan-approval" and index == direction - 1)
                         or (kind == "apply-authorized" and index == direction)
                         or (kind == "review-started" and index > direction and str(subject).startswith("post-apply-review-"))))
        if kind in ("plan-approval", "review-started", "apply-authorized") and not proposal_launch and not migrated and agreements[1] is not True:
            problems.append(f"{key}: current drafting completion missing or unknown")
        if kind == "branch-authorized" and (not isinstance(value, str) or not re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", value)):
            problems.append(f"{key}: expected a full base commit ID")
        if kind == "handoff-chosen" and not isinstance(value, str):
            problems.append(f"{key}: expected one destination")
        if kind == "result-reviewed" and value not in ("approved", "another round", "feedback"):
            problems.append(f"{key}: invalid applied result answer")
        if kind == "step-back":
            step_back, answer = key, None
        elif kind == "step-back-choice":
            if not design_issues.is_apply_choice(value) and value not in ("design reassessment", "approved", "steer"):
                problems.append(f"{key}: invalid step-back answer")
            if subject != step_back:
                problems.append(f"{key}: choice for a different step back")
            else:
                answer = value
        elif kind == design_evidence.DESIGN_REASSESSMENT and fields.get(design_evidence.CAUSE, "").startswith(design_evidence.STEP_BACK + ":"):
            if answer != "design reassessment":
                problems.append(f"{key}: missing reassessment choice for {step_back}")
            step_back = answer = None
        if kind == "feedback-received":
            pending.add(key)
        elif kind == "feedback-resolved":
            pending.discard(subject)
        if kind in ("entered", "abandoned", "apply", "result-reviewed", "commit-authorized",
                    "applied-without-commit", "committed") and (kind != "result-reviewed" or value == "approved") and pending:
            problems.append(f"{key}: unresolved feedback {', '.join(sorted(pending))}")
        if kind == "result-reviewed":
            accepted = value == "approved"
        elif kind in ("entered", "apply", "feedback-received", "review-requested", "required-work", "direct-edit", "user-edit"):
            accepted = False
        if kind in ("commit-authorized", "committed", "applied-without-commit") and not accepted:
            problems.append(f"{key}: missing applied result approval for {current}")
        if kind in ("drafting-finished", "frame-agreed") and not design_evidence.agreed_before(entries, index):
            problems.append(f"{key}: goals not agreed")
        invalidated = kind == "frame-invalidated" or design_evidence.starts_major(entry) or design_evidence.material(entry, changes)
        if invalidated or kind in ("frame-agreed", "drafting-finished"):
            agreements = design_evidence.activity_progress(entries[:index + 1], changes)
        if invalidated:
            permission = None
        if kind == "plan-approval" and design_evidence.over_applied(entries[:index]):
            problems.append(f"{key}: a plan is approved before its apply, never during it")
        if kind in ("apply-authorized", "apply"):
            # a send-back takes the design to in-progress, and only an approved design moves into applying
            since = max([design_evidence.major_start(entries[:index])] + [i + 1 for i, e in enumerate(entries[:index]) if e[0] == "entered"])
            if not any(e[0] == "plan-approval" for e in entries[since:index]):
                problems.append(f"{key}: no plan-approval before it in the design's current major version and since its "
                                "last entered entry")
        if kind == "apply-authorized":
            permission = key
        elif kind == "apply":
            if not permission:
                problems.append(f"{key}: missing apply authorization")
            current, permission, finished = key, None, False
        elif kind == "entered":
            current, permission = None, None
        if kind in design_evidence.APPLY_ACTIVITY and subject != current:
            problems.append(f"{key}: expected current apply {current}")
        if kind in design_evidence.AUTHORIZED:
            origin = seen.get(subject)
            if not origin or origin[0] != design_evidence.AUTHORIZED[kind] or subject in used:
                problems.append(f"{key}: missing or reused {design_evidence.AUTHORIZED[kind]} for {subject}")
            else:
                origin_data = design_evidence.activity_data(origin[2])
                if kind == "branch-created" and value != [origin_data["subject"], origin_data.get("value")]:
                    problems.append(f"{key}: branch or starting revision differs from {subject}")
                if origin[0] == "handoff-chosen":
                    if origin_data.get("value") != value or not isinstance(value, str):
                        problems.append(f"{key}: destination differs from {subject}")
                    placements[subject] = [key, origin_data.get("subject"), value]
                if origin[0] in design_evidence.APPLY_ACTIVITY and origin_data.get("subject") != current:
                    problems.append(f"{key}: authorization belongs to another apply")
                if kind == "direct-edit":
                    approved = origin_data.get("value", [])
                    allowed = approved if isinstance(approved, list) else approved.split(";")
                    if {p.strip() for p in allowed} != {p.strip() for p in fields.get("Places", "").split(";")}:
                        problems.append(f"{key}: edit outside the authorized places")
                if kind == "committed":
                    offered = origin_data.get("value")
                    if not isinstance(offered, str) or not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40,64}", value):
                        problems.append(f"{key}: missing offered or committed revision")
                    elif external:
                        result = subprocess.run(["git", "show", "-s", "--format=%T", value], cwd=design_evidence.repo_root(),
                                                capture_output=True, text=True, **spec_text.NO_WINDOW)
                        if result.returncode or result.stdout.strip() != offered or "revision:" + value in expected:
                            problems.append(f"{key}: commit does not match the authorized tree")
                if kind != "commit-failed":
                    used.add(subject)
        if kind in design_evidence.VALIDATIONS:
            if subject not in ("review", "approval") or not isinstance(value, str) or value in attempts:
                problems.append(f"{key}: invalid or repeated validation attempt")
            else:
                attempts[value] = (subject, kind, fields.get(design_evidence.BASIS))
        if kind in ("design-spawned", "follow-up-logged"):
            if not isinstance(value, str):
                problems.append(f"{key}: missing destination")
            else:
                expected.add(kind + ":" + value)
        problems.extend(launches.read(entries[:index], entry))
        if kind in design_evidence.REVIEWS:
            expected.add("review-started:" + key)
        if kind == "abandoned":
            abandoned = True
            if not any(e[0] == "abandonment-chosen" for e in seen.values()):
                problems.append(f"{key}: missing abandonment decision")
        if kind in ("committed", "applied-without-commit"):
            finished = kind
        seen[key] = entry
    if appending in (None, "review-started", "frame-agreed", "plan-approval", "apply", "result-reviewed", "commit-authorized",
                     "committed", "applied-without-commit", "apply-authorized", *design_evidence.VALIDATIONS):
        problems.extend(f"{key}: missing review launch proof, user acknowledgement required" for key in sorted(launches.lapses))
        problems.extend(f"{key}: user decision required after acknowledgement" for key in launches.acknowledged)
        if not for_review and appending not in ("review-started", *design_evidence.VALIDATIONS):
            # Entering the next apply still answers for the plan. Its review comes after writing.
            review = design_evidence.REVIEWS[int(current is not None and appending != "apply")]
            if review in launches.repeat:
                problems.append(f"repeat {review} before approval")
    if not authority and appending in (None, "apply-authorized", "apply", "committed", "applied-without-commit") and design_review_basis.step_back_due(entries, blocked, design):
        problems.append("step back required: await the user's choice")
    if external:
        expected.update("review-started:" + key for key in launches.open)
        for receipt in (design_evidence.design_folder(design) / "scratch" / "placements").glob("*.json"):
            if placements.get(receipt.stem) != json.loads(spec_text.read(receipt)):
                problems.append("missing or changed handoff for " + receipt.stem)
        for path in design_evidence.validation_folder(design).glob("*.recorded"):
            if path.stem not in attempts:
                problems.append("missing validation result for " + path.stem)
            else:
                saved = json.loads(spec_text.read(path))
                outcome = saved.get("outcome", "interrupted")
                proof = saved.get("basis") if outcome == "passed" else None
                if attempts[path.stem] != (saved.get("purpose"), "validation-" + outcome, proof):
                    problems.append("conflicting validation result for " + path.stem)
        actual = design_review_basis.linked_activities(design)
        for decision, (event, _, record) in seen.items():
            if event != "handoff-chosen" or decision in placements:
                continue
            baseline = design_evidence.design_folder(design) / "scratch" / "destinations" / (decision + ".json")
            data = design_evidence.activity_data(record)
            if baseline.is_file() and isinstance(data.get("value"), str):
                before = json.loads(spec_text.read(baseline))
                after = design_evidence.destination_records(design, data["value"])
                work = data["subject"]
                if (before.get("approved") and before["approved"] == after.get("follow-up-logged")
                        or any(k == "design-spawned" and k in before and body.count(work) > before[k].count(work)
                               for k, body in after.items())):
                    problems.append("missing handoff update for " + decision)
        for decision, (entry, work, destination) in placements.items():
            if not isinstance(destination, str):
                continue
            occurrence = entry.rsplit("-", 1)[0] + ":" + destination
            receipt = design_evidence.design_folder(design) / "scratch" / "placements" / (decision + ".json")
            if entry.startswith("handoff-updated-"):
                baseline = design_evidence.design_folder(design) / "scratch" / "destinations" / (decision + ".json")
                if baseline.is_file() and "approved" in json.loads(spec_text.read(baseline)):
                    expected.add("follow-up-logged:" + destination)
                if receipt.is_file():
                    continue
                records = design_evidence.destination_records(design, destination)
                if appending == "handoff-updated" and entry == entries[-1][2]["Entry"] and "follow-up-logged" in records:
                    # log_entry verifies the approved revision before writing this new receipt.
                    continue
                if work not in records.get("design-spawned", ""):
                    problems.append(f"{entry}: missing destination work")
            elif entry.startswith(("follow-up-logged-", "design-spawned-")) and receipt.is_file():
                continue
            elif occurrence not in actual:
                problems.append(f"{entry}: missing linked destination {destination}")
        # A later rename leaves the original placement receipt intact. Match only
        # a unique remaining entry carrying both that design and its work.
        if any(link.startswith("follow-up-logged:") for link in actual - expected):
            follow = design.parents[2] / "follow-ups.md"
            items = follow_ups.read_items(follow)
            for decision, (entry, work, destination) in placements.items():
                if "follow-up-logged:" + destination not in expected:
                    continue
                receipt = design_evidence.design_folder(design) / "scratch" / "placements" / (decision + ".json")
                if not receipt.is_file():
                    continue
                matches = [i.name for i in items if follow_ups.mentions(i, design.stem) and follow_ups.mentions(i, work)]
                if len(matches) == 1:
                    expected.add("follow-up-logged:" + matches[0])
        for occurrence in sorted(actual - expected):
            problems.append("missing activity for " + occurrence)
        status = dict(design_evidence.read_design(design)[1]).get("Status")
        if status == "abandoned" and not abandoned:
            problems.append("missing abandonment")
        if status == "complete":
            # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
            # without version control a design ends without a commit, by its own entry
            owed = "committed" if design_evidence.last_commit(design_evidence.repo_root()) else "applied-without-commit"
            if finished != owed:
                problems.append("missing " + owed)
    return problems

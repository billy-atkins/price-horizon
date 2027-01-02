"""Applied history for design documents."""

import design_evidence
from . import _inventory as design_inventory
from . import _issues as design_issues


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def applied_history(root, design_path, choice_key, text, *, through=None, accepted=None):
    # In activity_problems pass its text argument unchanged and report ValueError before write_design.
    # The same decoder serves the append candidate, restart and summary. In the
    # candidate reading include the proposed entry before publishing the log.
    entries = design_evidence.log_entries(text)[:through]
    index, = [i for i, e in enumerate(entries) if e[0] in ("step-back-choice", "apply-authorized") and e[2]["Entry"] == choice_key]
    if entries[index][0] == "apply-authorized":
        if design_evidence.directed_at(root / design_path) != choice_key:
            raise ValueError("unverified application direction")
        choice = None  # Direction carries every open issue into the files without triage first.
    else:
        choice = design_evidence.activity_data(entries[index][2])["value"]
    end = next((i for i, (kind, _, f) in enumerate(entries) if i > index and kind == "step-back-choice"
                and design_issues.is_apply_choice(design_evidence.activity_data(f).get("value"))), len(entries))
    entries = entries[:end]
    if choice is not None and not design_issues.is_apply_choice(choice):
        raise ValueError("no Apply")
    sources = {}
    for position, entry in enumerate(entries):
        if position > index and entry[0] == "self-review" and design_evidence.over_applied(entries[:position]):
            continue
        sources[entry[2]["Entry"]] = design_issues.retained_sources(root, design_path, entry, entries[:position])
    events = []
    passed = False
    for position, entry in enumerate(entries[index + 1:], index + 1):
        kind, count, fields = entry
        if kind == "applied-reading":
            data = design_evidence.activity_data(fields)
            if data["value"] != choice_key:
                raise ValueError("wrong Apply")
            events.append((kind, fields["Entry"], data["subject"], []))
            passed = False
        elif kind == "self-review" and design_evidence.over_applied(entries[:position]):
            path = design_evidence.report_file(root / design_path, kind, count).relative_to(root).as_posix()
            body = (root / path).read_text(encoding="utf8")
            value = design_evidence.activity_data(fields)["value"]
            if value.startswith("failed:"):
                source, passed = design_issues.reload_failure(root, entry, path, body)
            else:
                source, passed = design_issues.accepted_source(entry, path, body, fields["Report Digests"].split("; ")[0], value)
            report = design_evidence.read_report(body)
            if report["title"]["Entry"][0] != fields["Entry"]:
                raise ValueError("wrong report")
            starts = [k.split(": ", 1)[1] for p, h, k in design_evidence.named_places(design_evidence.section(body, "Reading") or "")
                      if p == design_path and h == "Design Log Entries" and k and k.startswith("Entry: applied-reading-")]
            if len(starts) != 1:
                raise ValueError("missing or ambiguous start")
            events.append((kind, source, starts[0], report["records"].get("Builder Checks", [])))
        elif kind in ("entered", "apply"):
            passed = False
            events.append(("boundary", None, None, []))
        elif (kind == "result-reviewed" and design_evidence.activity_data(fields).get("value") == "approved"
              or kind in ("review-started", "commit-authorized", "committed", "applied-without-commit")):
            if kind in ("result-reviewed", "review-started", "commit-authorized") and design_evidence.over_applied(entries[:position + 1]) and not passed:
                raise ValueError("no successful applied reading")
            if kind != "review-started":
                events.append(("approval", fields["Entry"], None, []))
        else:
            # Expand all other accepted reports in log order, including accompanying judgments.
            for source in sources.get(fields["Entry"], []):
                events.append(("settlement", source, None, []))
    initial = [source for _, _, f in entries[:index] for source in sources.get(f["Entry"], [])]
    if choice is None:
        account = design_evidence.continuation(root / design_path)
        gaps = [(choice_key, gap) for gap in account.get("gaps", [])]
        if gaps:
            initial.append((choice_key, gaps))
    retained = {pair for _, pairs in initial for pair in pairs}
    due = replay_apply(retained, choice, events, design_path, initial)
    if accepted is not None:
        accepted.extend(initial)
        accepted.extend(record for kind, record, _, _ in events if kind in ("settlement", "self-review"))
    return due, passed, events


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def replay_apply(retained, choice, history, design_path, sources):
    # Decode the append-only log in order. Use only starts for this Apply.
    # Completion names the start in the authenticated report, never a caller's offset.
    due = set(retained) if choice is None else design_issues.issues_at_apply(retained, choice)
    known = set(retained)
    active = list(sources)
    started = None
    used = set()
    for kind, record, binding, checks in history:
        if kind == "boundary":
            started = None
            continue
        if kind == "approval":
            if due:
                raise ValueError("unresolved applied issues at " + record + ": " + str(sorted(due)))
            continue
        if kind == "applied-reading":
            if record in used:
                raise ValueError("reused start")
            used.add(record)
            started = (record, binding, design_issues.issues_due(known, due), set())
            continue
        if kind == "self-review":
            if not started or started[:2] != (binding, record[0]):
                raise ValueError("unmatched reading")
            eligible = started[2]
            left = design_issues.issues_after_pass(eligible, design_inventory.applied_answers(design_path, active, checks))
            due.difference_update(eligible - left - started[3])
            started = None
        elif kind != "settlement":
            raise ValueError("unknown event")
        active.append(record)
        # A fresh settlement can reopen a previously verified source. A pass
        # that merely cites the existing source does not invalidate its own proof.
        new = set(record[1]) if kind == "settlement" else set(record[1]) - known
        if started:
            started[3].update(new)
        due.update(new)
        known.update(new)
    return due


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
def valid_cause_links(flaw, keys):
    try:
        design_inventory.linked_causes(flaw, keys)
        return True
    except ValueError:
        return False


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def check_issue_history(design, text, entries, appending):
    choice = None
    authority = design_evidence.directed_at(design)
    for index, (kind, _, fields) in enumerate(entries):
        if kind == "apply-authorized" and fields["Entry"] == authority:
            choice = authority
        if kind == "step-back-choice":
            value = design_evidence.activity_data(fields).get("value")
            standing = design_inventory.offer_allowed(design_evidence.activity_progress(entries[:index], design_evidence.steer_changes(text)), True, False)
            if design_issues.is_apply_choice(value):
                if not standing:
                    raise ValueError("Apply requires a standing plan")
                if choice:
                    root = design_evidence.repo_root()
                    applied_history(root, design_evidence.rel_to(design, root), choice, text)
                choice = fields["Entry"]
            elif value == "approved":
                design_issues.step_back_answer(value, standing, set(), logged=not (appending == kind and index == len(entries) - 1))
        if kind == "applied-reading":
            data = design_evidence.activity_data(fields)
            number = 1 + sum(e[0] == "self-review" for e in entries[:index])
            if (not choice or not design_evidence.over_applied(entries[:index]) or data.get("value") != choice
                    or data.get("subject") != "self-review-" + str(number)):
                raise ValueError("unmatched reading")
    if choice:
        root = design_evidence.repo_root()
        accepted = []
        path = design_evidence.rel_to(design, root)
        due, _, _ = applied_history(root, path, choice, text, accepted=accepted)
        if appending is None:
            for answer, (_, pair) in design_issues.issue_index(path, accepted).items():
                if pair in due:
                    print("open applied issue: %s [%s], Check %s" % (*pair, answer))

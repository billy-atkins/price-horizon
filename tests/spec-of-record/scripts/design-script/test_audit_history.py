"""Recover audit attempts from the log at each handoff."""
import pytest

from design_script_set import CODE_RUN, SPECS_RUN, design_documents as dd

APPLY = ("apply", 1, {})
LEGACY = [APPLY, ("audit-specs", 1, {"Settled Sub-scopes": "documentation; other"}), ("verify-spec-implementation", 1, {})]
SPECS = {"Audit": "specs", "Audit Report": SPECS_RUN}
CODE = {"Audit": "code", "Audit Report": CODE_RUN}
FIRST = ("audit-requested", 1, {**SPECS, "Settled Sub-scopes": "documentation; other"})
SECOND = ("audit-requested", 2, CODE)
FIRST_KEY, SECOND_KEY = "audit-requested-1", "audit-requested-2"
SPECS_REPLY = {**SPECS, "Request": FIRST_KEY}
CODE_REPLY = {**CODE, "Request": SECOND_KEY}
CLOSED = ("steer", 1, {})
FAILED = ("audit-failed", 1, CODE_REPLY)
STOPPED = ("audit-interrupted", 1, CODE_REPLY)
RETURNED = ("audit-completed", 1, SPECS_REPLY)
SETTLED = ("audit-triaged", 1, SPECS_REPLY)
BYPASS = ("audit-bypass", 1, {"Audit": "code"})
RETRY = ("audit-requested", 3, {"Audit": "code", "Audit Report": ".ai/tmp/audit-spec-implementation/next.md"})


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run")
@pytest.mark.parametrize("specs_first", [True, False], ids=["plan-finding-first", "plan-finding-last"])
def test_each_settlement_keeps_its_report_in_either_order(fixtures, specs_first):
    # The triage, not the event, places a finding in the plan. Recover its exact report.
    log = dd.log_entries(fixtures["ferry-design-applying-its-audit-run"])
    settled = log.pop()
    specs = settled[2]
    order = [specs, CODE_REPLY] if specs_first else [CODE_REPLY, specs]
    log.extend([SECOND, ("audit-completed", 2, CODE_REPLY)])
    log.extend(("audit-triaged", n, fields) for n, fields in enumerate(order, 1))
    _, latest = dd.audit_history(log)
    assert {run.path: run.triage for run in latest.values()} == {
        specs["Audit Report"]: 1 if specs_first else 2, CODE_RUN: 2 if specs_first else 1}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_bypass_without_a_report_leaves_no_pending_triage(fixtures):
    log = dd.log_entries(fixtures["ferry-design-applying"])
    log.extend([("audit-requested", 1, CODE), ("audit-failed", 1, {**CODE, "Request": FIRST_KEY}), BYPASS])
    _, latest = dd.audit_history(log)
    assert latest == {"code": dd.Bypass("audit-bypass-1", "code")}


UNFINISHED = ("audit-completed", 1, {**SPECS_REPLY, "Unanswered": "2"})
ACCEPTED = ("audit-unfinished-call", 1, {**SPECS_REPLY, "Audit Choice": "accept"})
SPECS_BYPASS = ("audit-bypass", 1, {"Audit": "specs"})


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("finished, expected", [(True, {}), (False, {"specs": dd.Bypass("audit-bypass-1", "specs")})])
def test_audit_returned_unfinished_may_be_bypassed(finished, expected):
    _, latest = dd.audit_history([APPLY, FIRST, UNFINISHED, SPECS_BYPASS], finished=finished)
    assert latest == expected


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("tail", [[], [RETURNED], [UNFINISHED, ACCEPTED]], ids=["requested", "returned", "accepted-unfinished"])
def test_audit_requested_or_returned_bars_a_bypass(tail):
    with pytest.raises(ValueError, match="audit-bypass-1 cannot replace outstanding audit-requested-1"):
        dd.audit_history([APPLY, FIRST, *tail, SPECS_BYPASS])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("end", range(1, 8))
@pytest.mark.parametrize("code_first", [True, False], ids=["code-returned-first", "specs-returned-first"])
@pytest.mark.parametrize("code_triaged_first", [True, False], ids=["code-triaged-first", "specs-triaged-first"])
def test_each_handoff_can_be_recovered_from_the_log_alone(code_first, code_triaged_first, end):
    replies = [CODE_REPLY, SPECS_REPLY] if code_first else [SPECS_REPLY, CODE_REPLY]
    settlements = [CODE_REPLY, SPECS_REPLY] if code_triaged_first else [SPECS_REPLY, CODE_REPLY]
    events = [APPLY, FIRST, SECOND, ("audit-completed", 1, replies[0]), ("audit-completed", 2, replies[1]),
              ("audit-triaged", 1, settlements[0]), ("audit-triaged", 2, settlements[1])]
    expected = {}
    for index, (key, audit, path, scope) in enumerate([
        (FIRST_KEY, "specs", SPECS_RUN, ("documentation", "other")), (SECOND_KEY, "code", CODE_RUN, ("code",))
    ]):
        if end > index + 1:
            completed = end >= 5 or end == 4 and replies[0]["Audit"] == audit
            number = 1 if settlements[0]["Audit"] == audit else 2
            expected[key] = dd.Attempt(key, audit, path, scope, "audit-completed" if completed else None,
                                       number if end >= 5 + number else None)
    attempts, latest = dd.audit_history(events[:end])
    assert list(attempts.items()) == list(expected.items())
    assert latest == {run.audit: run for run in expected.values()}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("tail, state", [
    ([STOPPED], None), ([STOPPED, RETURNED], "audit-completed"), ([RETURNED, STOPPED], "audit-completed"),
    ([RETURNED, FAILED], "audit-completed"),
])
def test_stopping_one_run_preserves_the_other_run(tail, state):
    _, latest = dd.audit_history([APPLY, FIRST, SECOND, *tail])
    assert latest["specs"].pending and latest["specs"].outcome == state
    assert not latest["code"].pending and latest["code"].outcome == next(k for k, _, f in tail if f["Audit"] == "code")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_bypassing_and_retrying_does_not_replace_the_peer_settlement():
    failed_again = ("audit-failed", 2, {**RETRY[2], "Request": "audit-requested-3"})
    attempts, latest = dd.audit_history([APPLY, FIRST, SECOND, FAILED, RETURNED, SETTLED, BYPASS, RETRY, failed_again])
    assert list(attempts) == [FIRST_KEY, SECOND_KEY, "audit-bypass-1", "audit-requested-3"]
    assert attempts[SECOND_KEY] == dd.Attempt(SECOND_KEY, "code", CODE_RUN, ("code",), "audit-failed")
    assert attempts["audit-bypass-1"] == dd.Bypass("audit-bypass-1", "code")
    assert latest["specs"] == dd.Attempt(FIRST_KEY, "specs", SPECS_RUN, ("documentation", "other"), "audit-completed", 1)
    assert latest["code"] == dd.Attempt("audit-requested-3", "code", RETRY[2]["Audit Report"], ("code",), "audit-failed")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_legacy_settlements_keep_their_kinds_numbers_and_scopes_without_inventing_requests():
    attempts, latest = dd.audit_history(LEGACY)
    assert list(attempts) == ["audit-specs-1", "verify-spec-implementation-1"]
    assert latest["specs"] == dd.Attempt("audit-specs-1", "specs", None, ("documentation", "other"), triage=1)
    assert latest["code"] == dd.Attempt("verify-spec-implementation-1", "code", None, ("code",), triage=1)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_a_new_request_supersedes_only_the_corresponding_legacy_settlement():
    history, current = dd.audit_history([*LEGACY, FIRST, RETURNED, SETTLED])
    assert list(history) == ["audit-specs-1", "verify-spec-implementation-1", FIRST_KEY]
    assert current["code"] == dd.Attempt("verify-spec-implementation-1", "code", None, ("code",), triage=1)
    assert current["specs"].entry == FIRST_KEY


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_a_targeted_specs_request_logged_before_sub_scopes_were_settled_for_it_is_read_as_entered():
    fields = {**SPECS, dd.AUDIT_KIND: "targeted"}
    _, latest = dd.audit_history([APPLY, ("audit-requested", 1, fields)])
    assert latest["specs"].scope == ()


@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_a_logged_targeted_specs_request_owes_no_settled_sub_scopes():
    fields = {**SPECS, dd.AUDIT_KIND: "targeted"}
    kinds = {"audit-requested": ["Audit", "Audit Report", dd.AUDIT_KIND, "Settled Sub-scopes"]}
    assert dd.entry_fields("audit-requested", list(fields.items()), kinds, True) == list(fields)


def test_new_apply_carries_the_reports_of_checks_alone():
    log = [APPLY, FIRST, SECOND, FAILED, RETURNED, SETTLED, BYPASS,
           ("entered", 1, {"Reason": "sent back"}), ("apply", 2, {})]
    assert dd.carried_reports(log) == [("audit-triaged", 1)]


RESEARCHED_OVER_AN_APPLY = [APPLY, ("handed-off-judgment", 1, {}), ("entered", 1, {"Reason": "sent back"}), ("plan-approval", 1, {})]
REPLACED = [("apply", 2, {}), ("post-apply-review", 1, {})]


@pytest.mark.parametrize("later, binds", [([], True), (REPLACED[:1], True), (REPLACED, False)],
                         ids=["sent-back", "applied-again", "reviewed-after-the-later-apply"])
def test_research_over_an_apply_binds_until_a_later_apply_replaces_it(later, binds):
    log = RESEARCHED_OVER_AN_APPLY + later
    assert (1 in dd.binding(log)) is binds


@pytest.mark.parametrize("later, binds", [([], True), (REPLACED[:1], True), (REPLACED, False)],
                         ids=["sent-back", "applied-again", "reviewed-after-the-later-apply"])
def test_research_is_carried_until_the_next_review(later, binds):
    log = RESEARCHED_OVER_AN_APPLY + later
    assert dd.carried_reports(log) == [("handed-off-judgment", 1)] * binds


@pytest.mark.parametrize("later, read", [(REPLACED, [1]), (REPLACED + [("entered", 2, {"Reason": "sent back"})], [])],
                         ids=["frozen-by-the-approval", "sent-back-since"])
def test_validation_reads_the_research_the_approval_froze_until_the_design_is_sent_back(later, read):
    assert dd.read_entries(RESEARCHED_OVER_AN_APPLY + later, {}) == read


LATER_REVIEW = [APPLY, ("post-apply-review", 1, {}), ("entered", 1, {"Reason": "sent back"}), ("apply", 2, {}), ("post-apply-review", 2, {})]


def test_a_replaced_review_no_longer_binds():
    assert 1 not in dd.binding(LATER_REVIEW)


def test_a_line_of_fixes_is_read_through_a_report_that_no_longer_binds(work):
    design = work / ".ai/plans/design-specs/ferry.md"
    assert dd.rel_to(dd.report_file(design, "post-apply-review", 1), work) in dd.counted_reports(work, design, LATER_REVIEW)


@pytest.mark.reads("design-script-designs.md", "ferry-research-after-two-applies")
def test_a_stamp_takes_in_research_a_later_apply_replaced(fixtures):
    lines = fixtures["ferry-research-after-two-applies"].splitlines()
    assert ["handed-off-judgment-1" in lines[n] for n in sorted(dd.stamped_entry_lines(lines)) if lines[n].strip()] == [True]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_new_apply_clears_current_audits_but_keeps_prior_attempts():
    log = [APPLY, FIRST, SECOND, FAILED, RETURNED, SETTLED, BYPASS,
           ("entered", 1, {"Reason": "sent back"}), ("apply", 2, {})]
    attempts, latest = dd.audit_history(log)
    assert not latest and list(attempts) == [FIRST_KEY, SECOND_KEY, "audit-bypass-1"]
    assert attempts[FIRST_KEY].triage == 1
    assert attempts[SECOND_KEY].outcome == "audit-failed"


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_forced_reassessment_preserves_unanswered_and_returned_attempts_without_carrying_them_forward():
    log = [APPLY, FIRST, SECOND, RETURNED, ("design-reassessment", 1, {"Cause": "changed foundation: quay-rebuilt gone"}),
           ("entered", 1, {"Reason": "freed"})]
    attempts, latest = dd.audit_history(log)
    assert not latest and list(attempts) == [FIRST_KEY, SECOND_KEY]
    assert attempts[SECOND_KEY].outcome is None
    assert attempts[FIRST_KEY].outcome == "audit-completed" and attempts[FIRST_KEY].triage is None


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_a_retry_after_reassessment_belongs_to_the_new_apply():
    log = [APPLY, FIRST, SECOND, RETURNED, ("design-reassessment", 1, {"Cause": "changed foundation: quay-rebuilt gone"}),
           ("entered", 1, {"Reason": "freed"})]
    history, current = dd.audit_history([*log, ("apply", 2, {}), RETRY])
    assert list(history) == [FIRST_KEY, SECOND_KEY, "audit-requested-3"]
    assert current == {"code": history["audit-requested-3"]}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("tail, diagnostic", [
    ([("audit-failed", 1, {**SPECS_REPLY, "Audit": "code"})], "conflicts with the Audit"),
    ([("audit-failed", 1, {**SPECS_REPLY, "Audit Report": CODE_RUN})], "conflicts with the Audit"),
    ([RETURNED, ("audit-triaged", 1, CODE_REPLY)], "requires a completed request"),
    ([RETURNED, SETTLED, ("audit-triaged", 2, SPECS_REPLY)], "requires a completed request"),
    ([FAILED, STOPPED], "already has an outcome"),
    ([FAILED, RETRY, STOPPED], "no current Request"),
    ([RETURNED, ("audit-triaged", 2, SPECS_REPLY)], "out of sequence, expected audit-triaged-1"),
    ([CLOSED, FAILED, ("audit-failed", 2, SPECS_REPLY), RETRY], "after a set of steers closed"),
    ([("entered", 1, {"Reason": "sent back"})], "outstanding"),
    ([RETURNED, FAILED, ("entered", 1, {"Reason": "sent back"})], "outstanding"),
    ([FAILED, RETURNED, SETTLED, ("entered", 1, {"Reason": "sent back"}), ("apply", 2, {}), STOPPED], "no current Request"),
])
def test_history_rejects_conflicting_or_out_of_order_events(tail, diagnostic):
    with pytest.raises(ValueError, match=diagnostic):
        dd.audit_history([APPLY, FIRST, SECOND, *tail])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("tail", [[], [RETURNED]], ids=["unanswered", "awaiting-triage"])
def test_finishing_an_apply_cannot_discard_an_outstanding_attempt(tail):
    with pytest.raises(ValueError, match="cannot finish the apply with audit-requested-1 outstanding"):
        dd.audit_history([APPLY, FIRST, *tail], finished=True)

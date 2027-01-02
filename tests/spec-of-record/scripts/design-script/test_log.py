"""A design's log: an entry --log-entry writes into it, held to the type the canon declares, a design-reassessment entry
to its Cause, and its diagnosis to its form as the entry is appended; and the history --check-activities reads from it,
the milestones it proves, the choices it waits for and the stop a run of flaws or of send-backs makes due."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, project
import design_evidence._earlier as design_documents_earlier
import spec_text

DIAGNOSIS = ".ai/tmp/design-specs/%s/diagnosis/1.md" % NAME
STEP_BACK = [("Cause", "step back: a run of flaws"), ("Decision", "reassess"),
             ("Diagnosis", DIAGNOSIS), ("Reach", "agreement changes")]
NOT_LOGGED = "== log-entry, not logged"
RULE = "[Name: diagnosis-whole-and-in-form]"


def a_project(work, fixtures, design="ferry-design-drafted", **more):
    return project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, **more})


def log_type():
    values, counts, kinds, _ = dd.log_type()
    return values, counts, kinds


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_entry_takes_its_count_and_the_version_the_log_then_gives(fixtures):
    text, block = dd.with_entry(fixtures["ferry-design-agreed-undrafted"], "plan-change", [])
    assert block.startswith("  - **Entry:** plan-change-1 \\") and "**Design Version:** 1.0.1" in block
    assert "**Version:** 1.0.1 \\" in text and text.count("**Entry:**") == 5


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_independent_and_post_apply_reviews_have_separate_counts(fixtures):
    text = fixtures["ferry-design-agreed-undrafted"]
    assert dd.next_count(text, "independent-review") == 1
    for kind in ("independent-review", "post-apply-review", "independent-review"):
        text, _ = dd.with_entry(text, kind, [])
    assert [fields["Entry"] for _, _, fields in dd.log_entries(text)[-3:]] == [
        "independent-review-1", "post-apply-review-1", "independent-review-2"]
    assert dd.next_count(text, "post-apply-review") == 2
    assert dd.next_count(text, "independent-review") == 3


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.reports
def test_a_replayed_start_cannot_skip_the_next_round():
    fields = {"Entry": "review-started-1", **dict(dd.activity_fields("independent-review-2", None))}
    launches = dd.Launches()
    assert launches.read([], ("review-started", 1, fields)) == ["review-started-1: invalid or already active review assignment"]
    assert not launches.open


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_an_entry_alone_does_not_establish_a_complete_draft(work):
    entry = ("independent-review", 1, {"Entry": "independent-review-1"})
    assert not dd.proves_what_stands(work / DESIGN, [entry], 0, {})


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_a_local_diagnosis_is_still_a_reassessment_in_earlier_history():
    assert dd.earlier_entry((dd.DESIGN_REASSESSMENT, 1, {"Reach": "within agreement"}), {}) == "a design reassessment"


@pytest.mark.parametrize("fields, start", [({}, 0), ({"Design Version": "0.1.0"}, 0), ({"Design Version": "2.0.0"}, 1)])
def test_only_a_new_major_version_restarts_the_phase(fields, start):
    entries = [(dd.DESIGN_REASSESSMENT, 1, {"Reach": "agreement changes", **fields})]
    assert dd.phase_start(entries, False) == start


STEP_CHANGES = pytest.mark.parametrize("kinds, drafted, version", [
    (["plan-change"], "no", "1.0.1"),
    (["plan-change", "drafting-finished", "plan-change"], "yes", "1.0.2"),
], ids=["before-drafting-finished", "after-drafting-finished"])


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@STEP_CHANGES
def test_step_changes_advance_the_version(work, fixtures, monkeypatch, kinds, drafted, version):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    for kind in kinds:
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, kind]) == 0
    assert "**Version:** " + version in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@STEP_CHANGES
def test_progress_survives_a_step_only_change(work, fixtures, monkeypatch, capsys, kinds, drafted, version):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    for kind in kinds:
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, kind]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "frame agreed: yes; drafting finished: " + drafted in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-state-read-only]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_progress_reading_does_not_change_the_design(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "frame agreed: yes; drafting finished: no" in capsys.readouterr().out
    assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned")
def test_history_of_a_design_abandoned_before_drafting_has_no_problem(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"pier-closed-abandoned": DESIGN})
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "frame agreed: no; drafting finished: no\n== check-activities\n" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-state-read-only]
@pytest.mark.action("--check-activities")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", "ferry-design-approved-undrafted")
def test_approval_proves_drafting_was_due(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-approved-undrafted": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "plan-approval-1: current drafting completion missing" in capsys.readouterr().out
    assert held(root) == before


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-not-started")
def test_first_entry_gives_the_design_its_log_where_the_form_puts_it(fixtures):
    text, _ = dd.with_entry(fixtures["ferry-design-not-started"], "entered", [("Reason", "taken up")])
    assert "## Design Log Entries\n\n**Records:**\n  - **Entry:** entered-1" in text
    assert text.index("## Design Log Entries") < text.index("## Out of Scope")


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_entry_recording_a_move_writes_the_designs_status(work, fixtures, monkeypatch):
    root = committed(project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN}))
    stood = []
    for entry in (["drafting-finished"], ["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"],
                  ["entered", "Reason=sent back"]):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *entry]) == 0
        stood.append(dict(dd.read_design(root / DESIGN)[1])["Status"])
    assert stood == ["in-progress", "approved", "approved", "applying", "in-progress"]


@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_refused_apply_leaves_the_copy_the_apply_under_way_kept(work, fixtures, monkeypatch):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    monkeypatch.setattr(design_documents_earlier, "last_commit", lambda root: None)
    for entry in (["drafting-finished"], ["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"]):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *entry]) == 0
    kept = dd.design_folder(root / DESIGN) / dd.APPLYING_COPY / dd.KEPT_REVISION
    kept.write_text("as the apply began", encoding="utf-8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "apply"]) == 1
    assert kept.read_text(encoding="utf-8") == "as the apply began"


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
def test_a_reapply_keeps_the_first_copy(work, fixtures, monkeypatch):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN, "island-guide": "docs/guide.md"})
    copy = dd.design_folder(root / DESIGN) / dd.APPLYING_COPY / "docs/guide.md"
    for entry in (["drafting-finished"], ["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"]):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *entry]) == 0
    assert copy.read_text(encoding="utf-8") == fixtures["island-guide"]
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md"})
    for entry in (["entered", "Reason=sent back"], ["drafting-finished"], ["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"]):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *entry]) == 0, entry
    assert copy.read_text(encoding="utf-8") == fixtures["island-guide"]


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_plan_change_is_appended(fixtures, work, monkeypatch, capsys):
    root = a_project(work, fixtures, "ferry-design-agreed-undrafted")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    assert "- **Entry:** plan-change-1" in capsys.readouterr().out
    assert "- **Entry:** plan-change-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--log-entry", "--check-design-form")
@pytest.mark.passes("--check-design-form", "specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks")
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_design_an_entry_is_appended_to_holds_its_form(fixtures, work, monkeypatch):
    root = a_project(work, fixtures, "ferry-design-agreed-undrafted")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-goals-frame-and-steps-out-of-their-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_entry_is_appended_to_a_design_whose_other_parts_do_not_parse(fixtures, work, monkeypatch, capsys):
    root = a_project(work, fixtures, "ferry-design-applying-its-goals-frame-and-steps-out-of-their-form")
    before = (root / DESIGN).read_bytes().decode("utf-8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "user-edit", "Places=docs/guide.md"]) == 0
    block = capsys.readouterr().out.split("== log-entry\n", 1)[1].rstrip("\n")
    assert block.startswith("  - **Entry:** user-edit-1 \\") and block.endswith("**Places:** docs/guide.md")
    now = (root / DESIGN).read_bytes().decode("utf-8")
    assert "**Design Version:** 1.0.1\n\n%s\n\n## Out of Scope" % block in now and now.replace("\n\n" + block, "", 1) == before


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("kind, fields", [
    ("plan-change", []), ("plan-approval", [("Approval", "approved and apply")]), ("design-reassessment", STEP_BACK),
    ("design-reassessment", [("Cause", "changed foundation: quay-rebuilt finished; pier-closed gone")]),
])
def test_entry_in_its_type_has_no_problem(kind, fields):
    assert dd.entry_problems(kind, fields, *log_type()) == []


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("kind, fields, said", [
    ("no-such-kind", [], ["a log entry's kind is not one of"]),
    ("plan-change", [("Reason", "because")], ["a plan-change entry"]),
    ("plan-approval", [("Approval", "perhaps")], ["a plan-approval entry's Approval is not one of approved, approved and apply: perhaps"]),
    ("design-reassessment", [("Cause", "the plan went stale")] + STEP_BACK[1:], ["a design-reassessment entry's Cause is neither `changed foundation:`"]),
    ("design-reassessment", [("Cause", "step back: a hunch")] + STEP_BACK[1:], ["a design-reassessment entry's Cause is neither `changed foundation:`"]),
    ("design-reassessment", [STEP_BACK[0], STEP_BACK[2]], ["a design-reassessment entry", "Decision"]),
    ("design-reassessment", STEP_BACK[:2], ["a design-reassessment entry", "Diagnosis"]),
    ("design-reassessment", STEP_BACK[:1], ["a design-reassessment entry", "Decision", "Diagnosis"]),
])
def test_entry_out_of_its_type_is_reported(kind, fields, said):
    problems = dd.entry_problems(kind, fields, *log_type())
    assert len(problems) == 1 and all(s in problems[0] for s in said)


@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("entry, said", [
    (["entered", "Reason=sent back for a rest"], "an entered entry's Reason is not one of"),
    (["reassessment", "Decision=go on"], "a `reassessment` entry, written in no entry now"),
    (["step-back", "Cuts Short=independent-review-1"], "a Cuts Short, written in no entry now"),
    (["self-review", "Model=a model", "Effort=medium"], "a check's entry whose report does not stand in the design's folder: " + REPORTS + "/self-review/1.md"),
    (["design-reassessment"], "a design-reassessment entry holding no Cause: it states what caused the design reassessment"),
    (["design-reassessment", "Decision=reassess", "Diagnosis=" + DIAGNOSIS, "Reach=agreement changes"], "a design-reassessment entry holding no Cause"),
    (["design-reassessment", "Cause=step back: the user's word", "Decision=carry on", "Diagnosis=" + DIAGNOSIS, "Reach=agreement changes"],
     "missing or inconsistent diagnosis decision"),
    (["design-reassessment", "Cause=changed foundation: quay-rebuilt finished", "Decision=reassess", "Diagnosis=" + DIAGNOSIS, "Reach=agreement changes"], "which --free-design alone appends"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis", "island-guide")
def test_entry_the_appending_refuses_writes_nothing(fixtures, work, monkeypatch, capsys, entry, said):
    root = a_project(work, fixtures, **{"ferry-diagnosis": DIAGNOSIS})
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN] + entry) == 1
    out = capsys.readouterr().out
    assert NOT_LOGGED in out and said in out and held(root) == before


@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_entry_given_no_kind_is_refused(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_project(work, fixtures), dd.log_entry, [DESIGN]) == 2
    assert "--log-entry takes a design document, a kind and the kind's fields as FIELD=VALUE" in capsys.readouterr().err


@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_entry_to_a_design_in_no_plans_folder_is_refused(fixtures, work, monkeypatch, capsys):
    at = ".ai/plans/design-specs/archive/%s.md" % NAME
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-drafted": at})
    assert acted(monkeypatch, root, dd.log_entry, [at, "plan-change"]) == 1
    out = capsys.readouterr().out
    assert NOT_LOGGED in out and "it stands in no plans folder" in out


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("cause", ["a run of flaws", "a run of send-backs", "passes that did not converge", "the user's word"])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-diagnosis-empty")
def test_reassessment_at_the_step_back_is_appended_with_its_decision_and_diagnosis(fixtures, work, monkeypatch, capsys, cause):
    root = a_project(work, fixtures, **{"ferry-diagnosis-empty": DIAGNOSIS})
    entry = [DESIGN, "design-reassessment", "Cause=step back: " + cause, "Decision=reassess", "Diagnosis=" + DIAGNOSIS, "Reach=agreement changes"]
    assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    now = (root / DESIGN).read_text(encoding="utf-8")
    assert "- **Entry:** design-reassessment-1" in capsys.readouterr().out and "**Version:** 2.0.0" in now
    assert "**Cause:** step back: %s \\\n    **Decision:** reassess \\\n    **Diagnosis:** %s" % (cause, DIAGNOSIS) in now


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("design-script-log.md", key))
    for key in [
        "log-of-a-reassessment-at-the-step-back",
        "log-of-a-reassessment-for-a-changed-foundation",
        "log-of-a-reassessment-holding-no-cause",
        "log-of-a-reassessment-entry-of-an-old-log",
    ]
])
def test_log_holding_a_reassessment_in_the_form_its_cause_gives_has_no_problem(fixtures, key):
    assert dd.check_log(fixtures[key]) == []


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", "log-of-an-impossible-date")
def test_timestamp_requires_a_real_calendar_date(fixtures):
    assert dd.check_log(fixtures["log-of-an-impossible-date"]) == [
        "log entry entered-1's Timestamp is not a UTC time as a stamp writes one: 2026-02-29T00:00:00Z"
    ]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("key, said", [
    pytest.param(key, said, marks=pytest.mark.reads("design-script-log.md", key))
    for key, said in [
        ("log-of-a-changed-foundation-holding-a-decision", ["log entry design-reassessment-1: a design-reassessment entry", "Decision"]),
        ("log-of-a-step-back-holding-no-diagnosis", ["log entry design-reassessment-1: a design-reassessment entry", "Diagnosis"]),
        ("log-of-a-reassessment-of-a-cause-in-neither-form", ["log entry design-reassessment-1: a design-reassessment entry's Cause is neither `changed foundation:`"]),
    ]
])
def test_log_holding_a_reassessment_out_of_the_form_its_cause_gives_is_reported(fixtures, key, said):
    problems = dd.check_log(fixtures[key])
    assert len(problems) == 1 and all(s in problems[0] for s in said)


def diagnosed(work, fixtures, monkeypatch, design, placed, count=1, named=DIAGNOSIS):
    """-> the problems of the diagnosis a step back's design-reassessment entry names at the path given, appended to
    the design given as its count among its kind, in a project holding the design and each fixture placed."""
    root = project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, **placed})
    monkeypatch.chdir(root)
    return dd.diagnosis_problems(root, root / DESIGN, fixtures[design], count, dict(STEP_BACK, Diagnosis=named))


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("design, diagnosis, count", [
    pytest.param("ferry-design-drafted", "ferry-diagnosis-empty", 1, marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
        pytest.mark.reads("design-script-log.md", "ferry-diagnosis-empty")]),
    pytest.param("ferry-design-freed-of-a-complete-design", "ferry-diagnosis-of-the-second-reassessment", 2,
        marks=[pytest.mark.reads("design-script-log.md", "ferry-diagnosis-of-the-second-reassessment"),
        pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_diagnosis_whole_and_in_form_has_no_problem(fixtures, work, monkeypatch, design, diagnosis, count):
    assert diagnosed(work, fixtures, monkeypatch, design, {diagnosis: DIAGNOSIS}, count) == []


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-diagnosis-of-the-second-reassessment")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design")
def test_first_diagnosis_of_a_design_freed_before_is_appended_with_its_second_reassessment(fixtures, work, monkeypatch, capsys):
    root = a_project(work, fixtures, "ferry-design-freed-of-a-complete-design", **{"ferry-diagnosis-of-the-second-reassessment": DIAGNOSIS})
    entry = [DESIGN, "design-reassessment"] + ["%s=%s" % f for f in STEP_BACK]
    assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    assert "- **Entry:** design-reassessment-2" in capsys.readouterr().out
    assert "**Version:** 3.0.0" in (root / DESIGN).read_text(encoding="utf-8")
    kind, number, fields = dd.log_entries(spec_text.read(root / DESIGN))[-1]
    assert (kind, number, fields["Diagnosis"].strip("`")) == ("design-reassessment", 2, DIAGNOSIS)


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide", "ferry-diagnosis")
def test_diagnosis_rejects_unretained_finding(fixtures, work, monkeypatch):
    problems = diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted", {"ferry-diagnosis": DIAGNOSIS})
    assert any("not a retained finding" in p for p in problems)


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("placed, said", [
    ({}, "the design-reassessment entry's Diagnosis names no diagnosis standing in the design's folder"),
    pytest.param({"ferry-diagnosis-holding-no-scope": DIAGNOSIS}, "the diagnosis", marks=pytest.mark.reads("design-script-log.md",
        "ferry-diagnosis-holding-no-scope")),
    pytest.param({"ferry-diagnosis-its-scope-holding-no-answer": DIAGNOSIS}, "its Scope holds Question, not its Question and its Answer",
        marks=pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-scope-holding-no-answer")),
    pytest.param({"ferry-diagnosis-naming-the-fourth-reassessment": DIAGNOSIS},
        "its Design Reassessment is design-reassessment-4, not design-reassessment-1, the entry naming it",
        marks=pytest.mark.reads("design-script-log.md", "ferry-diagnosis-naming-the-fourth-reassessment")),
    pytest.param({"ferry-diagnosis-its-flaw-naming-another-root-cause": DIAGNOSIS},
        "names the Root Cause another-cause, which the diagnosis does not hold", marks=pytest.mark.reads("design-script-log.md",
        "ferry-diagnosis-its-flaw-naming-another-root-cause")),
    pytest.param({"ferry-diagnosis-its-flaw-perhaps-still-applying": DIAGNOSIS}, "Still Applies is neither true nor false: perhaps",
        marks=pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-flaw-perhaps-still-applying")),
    pytest.param({"ferry-diagnosis-its-flaw-no-longer-applying": DIAGNOSIS}, "no longer applies, and holds no Why Not",
        marks=pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-flaw-no-longer-applying")),
    pytest.param({"ferry-diagnosis-contradictory-reason": DIAGNOSIS}, "still applies, and must omit Why Not",
        marks=pytest.mark.reads("design-script-log.md", "ferry-diagnosis-contradictory-reason")),
    pytest.param({"ferry-diagnosis-its-root-cause-holding-no-account": DIAGNOSIS}, "Root Cause one-season-assumed holds no Account",
        marks=pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-root-cause-holding-no-account")),
])
@pytest.mark.reads("design-script-log.md", "ferry-design-drafted-its-review-logged")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_diagnosis_missing_or_out_of_its_form_is_reported(fixtures, work, monkeypatch, placed, said):
    sources = {"ferry-review-report": REPORTS + "/independent-review/1.md"}
    problems = diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted-its-review-logged", {**placed, **sources})
    assert any(said in p for p in problems) and all(RULE in p for p in problems)


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis", "island-guide")
def test_diagnosis_numbered_other_than_its_count_among_the_diagnoses_is_reported(fixtures, work, monkeypatch):
    second = DIAGNOSIS.replace("1.md", "2.md")
    problems = diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted", {"ferry-diagnosis": second}, named=second)
    assert len(problems) == 1 and "is %s, not %s, diagnosis 1 of the diagnoses" % (second, DIAGNOSIS) in problems[0] and RULE in problems[0]


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("diagnosis, problems", [
    pytest.param("ferry-diagnosis-logged", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-log.md", "ferry-diagnosis-logged")]),
    pytest.param("ferry-diagnosis-resolved", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-log.md", "ferry-diagnosis-resolved")]),
    pytest.param("ferry-diagnosis-its-flaw-citing-another-finding",
     ["%s: it leaves out independent-review/1.md [Finding: reviewer-1-last-crossing-in-winter], a finding of its flaw set (%s)" % (DIAGNOSIS,
         dd.DIAGNOSIS_RULE),
      "%s: not a retained finding: independent-review/1.md [Finding: reviewer-1-another-finding] (%s)" % (DIAGNOSIS, dd.DIAGNOSIS_RULE)],
     marks=[pytest.mark.reports, pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-flaw-citing-another-finding")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-design-drafted-its-review-logged")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
def test_diagnosis_holds_a_flaw_for_each_finding_its_designs_checks_kept_as_one(fixtures, work, monkeypatch, diagnosis, problems):
    placed = {diagnosis: DIAGNOSIS, "ferry-review-report": REPORTS + "/independent-review/1.md"}
    assert diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted-its-review-logged", placed) == problems


@pytest.mark.action("--show-flaw-set")
@pytest.mark.reports
def test_show_flaw_set_reports_a_missing_design(work, monkeypatch, capsys):
    assert acted(monkeypatch, work, dd.show_flaw_set, DESIGN) == 2
    assert "no design document: " + DESIGN in capsys.readouterr().err


@pytest.mark.action("--show-flaw-set")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-design-drafted-its-review-logged")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
def test_flaw_set_lists_each_finding_kept_as_a_flaw(fixtures, work, monkeypatch, capsys):
    review = REPORTS + "/independent-review/1.md"
    root = a_project(work, fixtures, "ferry-design-drafted-its-review-logged", **{"ferry-review-report": review})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_flaw_set, DESIGN) == 0
    out = capsys.readouterr().out
    assert "- `%s § Findings [Finding: reviewer-1-last-crossing-in-winter]`: " % review in out
    assert "\n1 finding in the flaw set\n" in out and held(root) == before


@pytest.mark.action("--show-flaw-set")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_flaw_set_of_a_design_no_check_found_a_flaw_in_is_empty(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_project(work, fixtures), dd.show_flaw_set, DESIGN) == 0
    assert "\n0 findings in the flaw set\n" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-flaw-no-longer-applying")
def test_entry_of_a_diagnosis_out_of_its_form_is_refused_and_writes_nothing(fixtures, work, monkeypatch, capsys):
    root = a_project(work, fixtures, **{"ferry-diagnosis-its-flaw-no-longer-applying": DIAGNOSIS})
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "design-reassessment"] + ["%s=%s" % f for f in STEP_BACK]) == 1
    out = capsys.readouterr().out
    assert NOT_LOGGED in out and "no longer applies, and holds no Why Not" in out and RULE in out and held(root) == before


# the autopilot's entries, each as --log-entry is given it
ENABLED = [DESIGN, "autopilot-enabled", 'Words="take it to the commit"']
ANSWERED = [DESIGN, "autopilot-user-answer", "Call=the step back: the design's runs"]
DISABLED = [DESIGN, "autopilot-disabled", 'Words="I will take it from here"']
AUTOPILOT_RULE = "[Name: autopilot-entries-where-the-log-allows]"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_autopilot_enabled_answered_and_disabled_on_agreed_goals_is_appended(fixtures, work, monkeypatch, capsys):
    root = a_project(work, fixtures)
    for entry in (ENABLED, ANSWERED, DISABLED):
        assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    out = capsys.readouterr().out
    assert NOT_LOGGED not in out
    text = (root / DESIGN).read_text(encoding="utf-8")
    assert '- **Entry:** autopilot-enabled-1 \\' in text and '**Words:** "take it to the commit"' in text
    assert "- **Entry:** autopilot-user-answer-1 \\" in text and "**Call:** the step back: the design's runs" in text
    assert "- **Entry:** autopilot-disabled-1 \\" in text and '**Words:** "I will take it from here"' in text
    assert text.index("autopilot-enabled-1") < text.index("autopilot-user-answer-1") < text.index("autopilot-disabled-1")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("design, before, entry, said", [
    pytest.param("ferry-design-not-started", [], ENABLED,
                 "an autopilot-enabled entry standing before the goals-agreed entry of the design's current major version",
                 marks=pytest.mark.reads("design-script-designs.md", "ferry-design-not-started")),
    pytest.param("ferry-proposal", [], ENABLED, "an autopilot-enabled entry while the log shows no agreement to the frame",
                 marks=pytest.mark.reads("design-script-log.md", "ferry-proposal")),
    pytest.param("ferry-design-drafted", [ENABLED], ENABLED, "an autopilot-enabled entry while the autopilot is enabled",
                 marks=pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")),
    pytest.param("ferry-design-drafted", [], DISABLED, "an autopilot-disabled entry while the autopilot is not enabled",
                 marks=pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")),
    pytest.param("ferry-design-drafted", [ENABLED, DISABLED], ANSWERED, "an autopilot-user-answer entry while the autopilot is not enabled",
                 marks=pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_autopilot_entry_the_log_does_not_allow_is_refused_and_writes_nothing(fixtures, work, monkeypatch, capsys, design, before,
                                                                              entry, said):
    root = a_project(work, fixtures, design)
    for earlier in before:
        assert acted(monkeypatch, root, dd.log_entry, earlier) == 0
    capsys.readouterr()
    kept = held(root)
    assert acted(monkeypatch, root, dd.log_entry, entry) == 1
    out = capsys.readouterr().out
    assert NOT_LOGGED in out and said in out and AUTOPILOT_RULE in out and held(root) == kept


def history_case(key, expected=None):
    """One complete input per case, declared where pytest selects the case."""
    return pytest.param(key, expected, marks=[pytest.mark.reads("design-script-log.md", key),
                                             pytest.mark.reports if isinstance(expected, str) else pytest.mark.passes])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-log.md", "log-early-autopilot")
@pytest.mark.parametrize("builder", ["design-specs", "implement-specs"])
def test_legacy_autopilot_proves_only_agreement(work, fixtures, builder):
    path = DESIGN.replace("design-specs", builder)
    design = project(work, fixtures, {"log-early-autopilot": path}) / path
    fields = dd.history_fields(design, design.read_text(encoding="utf-8"))
    assert dd.activity_data(dict(fields))["value"][:3] == ["yes", "unknown", "autopilot-enabled-1"]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("key, expected", [
    history_case("log-review-settled-after-a-send-back", ["unknown", "unknown", "entered-1"]),
    history_case("log-review-settled-after-a-reassessment", ["no", "no", "design-reassessment-1"]),
    history_case("log-review-settled-after-a-steer-to-the-frame", ["no", "no", "steer-1"]),
    history_case("log-review-started-after-a-send-back", ["unknown", "unknown", "entered-1"]),
    history_case("log-review-of-a-later-version-than-the-steer", ["no", "no", "steer-1"]),
])
def test_review_restores_only_what_no_entry_withdrew_after_it_began(work, fixtures, key, expected):
    design = project(work, fixtures, {key: DESIGN}) / DESIGN
    fields = dd.history_fields(design, spec_text.read(design))
    assert dd.activity_data(dict(fields))["value"][:3] == expected


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-frame-withdrawn", (False, False)),
    history_case("log-frame-renewed", (True, False)),
    history_case("log-draft-renewed", (True, True)),
])
def test_frame_renewal_requires_new_drafting(fixtures, key, expected):
    assert dd.activity_progress(dd.log_entries(fixtures[key]), {}) == expected


def check_history(fixtures, work, key, expected, path=DESIGN):
    problems = dd.activity_problems(work / path, fixtures[key], external=False)
    if expected is None:
        assert not problems
    else:
        assert any(expected in p for p in problems), problems


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("builder", ["design-specs", "implement-specs"])
@pytest.mark.parametrize("key, expected", [
    history_case("log-reassessment-unanswered", "missing reassessment choice"),
    history_case("log-reassessment-declined", "missing reassessment choice"),
    history_case("log-goals-agreed-before-the-reassessment-chosen", "no design-reassessment entry since step-back-choice-1 chose one"),
    history_case("log-reassessment-chosen"),
])
def test_reassessment_and_its_step_back_choice_require_each_other(fixtures, work, builder, key, expected):
    path = DESIGN.replace("design-specs", builder)
    check_history(fixtures, work, key, expected, path)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-feedback-without-words", "missing activity detail"),
    history_case("log-feedback-pending"),
])
def test_feedback_receipt_keeps_the_users_words(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-return-with-feedback", "unresolved feedback"),
    history_case("log-return-after-resolution"),
])
def test_return_requires_feedback_resolution(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-commit-without-review", "missing applied result approval"),
    history_case("log-commit-another-round", "missing applied result approval"),
    history_case("log-commit-approved"),
    history_case("log-completion-without-review", "missing applied result approval"),
    history_case("log-completion-another-round", "missing applied result approval"),
    history_case("log-completion-approved"),
])
def test_completion_requires_acceptance(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-apply-authorized-before-the-rebuilds-approval", "apply-authorized-1: no plan-approval before it"),
    history_case("log-apply-authorized-after-the-plans-approval"),
    history_case("log-apply-authorized-again-after-a-send-back", "apply-authorized-2: no plan-approval before it"),
    history_case("log-plan-approved-during-its-apply", "plan-approval-2: a plan is approved before its apply, never during it"),
])
def test_apply_follows_an_approval_of_its_plan(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-branch-unknown-base", "expected a full base commit ID"),
    history_case("log-branch-other-name", "branch or starting revision differs"),
    history_case("log-branch-other-base", "branch or starting revision differs"),
    history_case("log-branch-as-chosen"),
])
def test_branch_must_match_its_authorization(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-edit-reverted-without-places", "missing activity detail"),
])
def test_missing_activity_holds_the_subject_and_value_its_kind_takes(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-summary-returned-with-a-detail", "an activity detail its kind does not take"),
])
def test_extra_activity_holds_the_subject_and_value_its_kind_takes(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-audit-repeated-from-an-earlier-request", "not the last audit-requested entry of an audit: audit-requested-1"),
    history_case("log-audit-repeated-from-its-last-request"),
])
def test_audit_activity_holds_the_subject_and_value_its_kind_takes(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-review-started-by-its-assignment-alone"),
])
def test_review_activity_holds_the_subject_and_value_its_kind_takes(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", "ferry-proposal")
def test_initial_goal_agreement_does_not_authorize_joint_agreement(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-proposal": DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 1
    assert "completed independent review" in capsys.readouterr().out


# a run of rounds at its length, each round by its flaws: d for design flaws, i for implementation flaws, b for both
RUNS = ["ddd", "iiiii", "iibbb", "diddd", "iidiiiii"]
APPROVED = ("plan-approval", 1, {})
SENT_BACK = ("entered", 1, {"Reason": "sent back"})


def rounds(results, first=1):
    """-> the log's entries of rounds of these results, each started and returned, the first of the number given."""
    entries = []
    for n, result in enumerate(results, first):
        counts = {"Design Flaws": str(int(result in "db")), "Implementation Flaws": str(int(result in "ib"))}
        entries += [("review-started", n, {}), ("independent-review", n, counts)]
    return entries


def step_back(n=1):
    return ("step-back", n, {"Entry": "step-back-%d" % n})


def answered(n=1):
    return ("step-back-choice", n, dict(dd.activity_fields("step-back-%d" % n, "steer")))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("results", RUNS)
def test_run_of_flaws_at_its_length_makes_the_step_back_due(results):
    assert dd.step_back_due(rounds(results))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("results", RUNS)
def test_run_short_of_its_length_allows_a_revision(results):
    assert dd.readiness(rounds(results)[:-1], False, None) == "allow revision"


# a log whose first review of the plan returned with no start, and the user's answers to that lapse
LAPSED = [("history-started", 1, {"Entry": "history-started-1", **dict(dd.activity_fields("none", ["yes", "yes", "new design", "revision:none"]))}),
          ("independent-review", 1, {"Entry": "independent-review-1", "Design Flaws": "0", "Implementation Flaws": "0"})]
SEEN = ("review-lapse-acknowledged", 1, {"Entry": "review-lapse-acknowledged-1",
                                         **dict(dd.activity_fields("independent-review-1", "I understand"))})
KEPT = ("review-lapse-decided", 1, {"Entry": "review-lapse-decided-1",
                                    **dict(dd.activity_fields("review-lapse-acknowledged-1", ["Keep the result", "continue"]))})
RECORDED = "record the start before dispatch"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("since", [[], [SEEN]], ids=["not-acknowledged", "not-decided"])
def test_launch_waits_for_the_users_decision_on_a_lapse(since):
    assert dd.readiness(LAPSED + since, True, True) == "refuse dispatch until the user decides the lapse"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_launch_after_the_user_decided_the_lapse_is_recorded():
    assert dd.readiness(LAPSED + [SEEN, KEPT], True, True) == RECORDED


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
def test_an_earlier_repeat_needs_an_earned_independent_review():
    launches = dd.Launches()
    launches.acknowledged["review-lapse-acknowledged-1"] = "independent-review-1"
    decision = dict(dd.activity_fields("review-lapse-acknowledged-1", ["Repeat", "repeat"]))
    assert not launches.read([], ("review-lapse-decided", 1, decision))
    assert launches.repeat == {"independent-review"}
    launches.open["independent-review-2"] = ("review-started-2", True)
    assert not launches.read([], ("independent-review", 2, {"Entry": "independent-review-2"}))
    assert not launches.repeat


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("stopped", [pytest.param(False, marks=pytest.mark.reports), pytest.param(True, marks=pytest.mark.passes)])
def test_an_earlier_launch_reserves_the_round_until_stopped(stopped):
    launches = dd.Launches()
    prior = [("review-started", 1, {"Entry": "review-started-1", **dict(dd.activity_fields("independent-review-1", None))})]
    if stopped:
        prior.append(("review-stopped", 1, {"Entry": "review-stopped-1", **dict(dd.activity_fields("review-started-1", None))}))
    for i, event in enumerate(prior):
        assert launches.read(prior[:i], event) == []
    fields = {"Entry": "review-started-2", **dict(dd.activity_fields("independent-review-1", None))}
    problems = launches.read(prior, ("review-started", 2, fields))
    assert problems == ([] if stopped else ["review-started-2: invalid or already active review assignment"])
    assert launches.open["independent-review-1"][0] == ("review-started-2" if stopped else "review-started-1")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-a-field-line-unbroken")
def test_an_earlier_report_still_prevents_another_launch(work, fixtures):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN,
                                    "review-handed-back-a-field-line-unbroken": REPORTS + "/independent-review/1.md"})
    assert dd.already_reported(root / DESIGN, "independent-review-1")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("entry, expected", [
    pytest.param("independent-review-1", "refuse dispatch of an assignment already reported", marks=pytest.mark.reports),
    pytest.param("independent-review-2", RECORDED, marks=pytest.mark.passes),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
def test_launch_readiness_depends_on_whether_the_assignment_already_has_a_report(work, fixtures, entry, expected):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "ferry-review-report": REPORTS + "/independent-review/1.md"})
    reported = dd.already_reported(root / DESIGN, entry)
    assert dd.readiness([], True, True, reported=reported) == expected


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("results", RUNS)
def test_approval_ending_the_last_round_excuses_the_run(results):
    entries = rounds(results)
    assert not dd.step_back_due(entries[:-1] + [APPROVED] + entries[-1:])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("entries", [
    [APPROVED] + rounds("ddd"),
    rounds("dd") + [("review-started", 3, {}), APPROVED, rounds("d", 3)[-1], SENT_BACK] + rounds("d", 4),
], ids=["before-the-run", "ending-the-round-before"])
def test_approval_of_an_earlier_round_excuses_nothing(entries):
    assert dd.step_back_due(entries)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("since", [[], [step_back()]], ids=["not-recorded", "recorded"])
@pytest.mark.parametrize("results", RUNS)
def test_stop_stays_due_through_a_stopped_review_and_a_send_back(results, since):
    assert dd.step_back_due(rounds(results) + [("review-stopped", 1, {}), SENT_BACK] + since)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("since", [
    [step_back(), answered()],
    [step_back(), answered()] + rounds("d", 4),
    [step_back(), ("abandonment-chosen", 1, {}), ("abandoned", 1, {})],
], ids=["choice", "choice-and-a-new-round", "abandonment"])
def test_stop_the_user_answered_is_due_no_more(since):
    assert not dd.step_back_due(rounds("ddd") + since)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
def test_second_step_back_waits_for_a_choice_of_its_own():
    first = answered()
    assert dd.step_back_due(rounds("ddd") + [step_back(), first, step_back(2), first])


# each kind of review with the design whose log holds one that no start covers, a lapse
HOLDING_A_LAPSE = {"independent-review": "ferry-design-with-a-lapsed-independent-review", "post-apply-review": "ferry-design-with-a-lapsed-post-apply-review"}
READS_LAPSED = {kind: pytest.mark.reads("design-script-log.md", key) for kind, key in HOLDING_A_LAPSE.items()}
EACH_LAPSE = pytest.mark.parametrize("kind", [pytest.param(kind, marks=mark) for kind, mark in READS_LAPSED.items()])


def lapsed(work, fixtures, monkeypatch, kind, *entries):
    """-> the root of a project whose design holds a lapse of this kind of review, each entry given then logged."""
    root = committed(project(work, fixtures, {HOLDING_A_LAPSE[kind]: DESIGN}))
    for entry in entries:
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *entry]) == 0
    return root


def acknowledged(kind, n=1):
    return ["review-lapse-acknowledged", "Value=I understand", "Subject=%s-%d" % (kind, n)]


def decided(words, choice):
    return ["review-lapse-decided", "Subject=review-lapse-acknowledged-1", "Value=" + words, "Value=" + choice]


CONTINUED, REPEATED = decided("Keep the result", "continue"), decided("Run it again", "repeat")
RETURNED = ["entered", "Reason=sent back"]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@EACH_LAPSE
def test_acknowledgement_naming_a_review_that_did_not_lapse_is_refused(work, fixtures, monkeypatch, kind):
    root = lapsed(work, fixtures, monkeypatch, kind)
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *acknowledged(kind, 2)]) == 1
    assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@EACH_LAPSE
def test_lapse_the_user_acknowledged_waits_for_the_users_choice(work, fixtures, monkeypatch, capsys, kind):
    root = lapsed(work, fixtures, monkeypatch, kind, acknowledged(kind))
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "review-lapse-acknowledged-1: user decision required after acknowledgement" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@EACH_LAPSE
def test_lapse_the_user_continues_from_is_reported_no_more(work, fixtures, monkeypatch, kind):
    root = lapsed(work, fixtures, monkeypatch, kind, acknowledged(kind), CONTINUED)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@EACH_LAPSE
def test_lapse_the_user_has_repeated_owes_the_repeat(work, fixtures, monkeypatch, capsys, kind):
    root = lapsed(work, fixtures, monkeypatch, kind, acknowledged(kind), REPEATED)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "repeat " + kind + " before approval" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@EACH_LAPSE
def test_repeat_owed_does_not_hold_back_the_review_repeating_it(work, fixtures, monkeypatch, kind):
    path = lapsed(work, fixtures, monkeypatch, kind, acknowledged(kind), REPEATED) / DESIGN
    assert not dd.activity_problems(path, spec_text.read(path), external=False, for_review=True)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@READS_LAPSED["post-apply-review"]
def test_repeat_owed_over_applied_work_waits_through_a_send_back(work, fixtures, monkeypatch):
    root = lapsed(work, fixtures, monkeypatch, "post-apply-review", acknowledged("post-apply-review"), REPEATED, RETURNED)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@READS_LAPSED["post-apply-review"]
def test_repeat_owed_over_applied_work_is_due_again_at_the_next_apply(work, fixtures, monkeypatch, capsys):
    root = lapsed(work, fixtures, monkeypatch, "post-apply-review", acknowledged("post-apply-review"), REPEATED, RETURNED,
                  ["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"])
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "repeat post-apply-review before approval" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-taken-up.md", "review-taken-up-cut-short-by-a-freeing")
def test_flaws_settled_before_a_freeing_cut_the_round_short_are_counted(fixtures):
    report = dd.read_report(fixtures["review-taken-up-cut-short-by-a-freeing"])
    assert dd.report_ending(report) == dd.CUT_SHORT and dd.report_counts(report)["Implementation Flaws"] == 1


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
def test_attempt_that_never_returned_does_not_break_a_run():
    assert dd.step_back_due(rounds("dd") + [("review-started", 3, {}), ("review-stopped", 1, {})] + rounds("d", 3))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_round_whose_findings_were_dropped_breaks_a_run():
    assert not dd.step_back_due(rounds("dd-d"))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_run_of_flaws_of_a_design_naming_another_owes_no_step_back():
    assert not dd.step_back_due(rounds("ddd"), blocked=True)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
def test_a_later_dependency_cannot_erase_a_recorded_step_back():
    entries = rounds("ddd")
    entries[-1][2]["Led To"] = "stepping back"
    assert dd.step_back_due(entries, blocked=True)


def sent_back(reasons):
    return [("entered", n, {"Reason": reason}) for n, reason in enumerate(reasons, 1)]


# the send-backs that stop the work, and what a later entry of the design gives as its reason
STOPPING = pytest.mark.parametrize("reasons", [
    ["sent back to the step back"],
    ["sent back to reassess"],
    ["sent back"] * dd.run_limit("send-back"),
], ids=["to-the-step-back", "to-reassess", "at-their-limit"])
LATER = pytest.mark.parametrize("later", [
    [], ["a dependency finished"], ["sent back for a dependency"], ["sent back"],
], ids=["at-once", "after-a-dependency-finished", "after-a-dependency", "after-one-more"])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_send_backs_short_of_their_limit_owe_no_step_back():
    assert not dd.step_back_due(sent_back(["sent back"] * (dd.run_limit("send-back") - 1)))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("led_to, due", [
    pytest.param("awaiting the commit", False, marks=pytest.mark.passes),
    pytest.param("proving the fixes", True, marks=pytest.mark.reports),
])
def test_apply_reaching_awaiting_the_commit_sets_the_run_of_send_backs_back(led_to, due):
    before = sent_back(["sent back"] * (dd.run_limit("send-back") - 1))
    triaged = ("audit-triaged", 1, {"Led To": led_to})
    assert dd.step_back_due(before + [triaged] + sent_back(["sent back"])) == due


ACCEPTED = ("result-reviewed", 1, {"Activity": '{"subject":"apply-1","value":"approved"}'})


def bypassed(audit):
    return ("audit-bypass", 1, {"Audit": audit})


def requested(audit):
    return ("audit-requested", 1, {"Audit": audit})


def triaged(led_to, flaws="0"):
    return ("audit-triaged", 1, {"Audit": "specs", "Led To": led_to, "Design Flaws": flaws})


def passed(flaws="0"):
    return ("self-review", 2, {"Design Flaws": "0", "Implementation Flaws": flaws})


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("applied, due", [
    pytest.param([ACCEPTED, bypassed("specs")], False, marks=pytest.mark.passes, id="result-approved-and-audit-bypassed"),
    pytest.param([ACCEPTED, bypassed("specs"), bypassed("code")], False, marks=pytest.mark.passes, id="both-audits-bypassed"),
    pytest.param([triaged("proving the fixes"), passed()], False, marks=pytest.mark.passes, id="audits-fixes-proved"),
    pytest.param([ACCEPTED], True, marks=pytest.mark.reports, id="result-approved-alone"),
    pytest.param([bypassed("specs")], True, marks=pytest.mark.reports, id="result-not-approved"),
    pytest.param([ACCEPTED, requested("code"), ("audit-failed", 1, {"Audit": "code"}), bypassed("specs")], True,
                 marks=pytest.mark.reports, id="other-audit-failed"),
    pytest.param([triaged("proving the fixes"), passed("1")], True, marks=pytest.mark.reports, id="pass-not-converged"),
    pytest.param([triaged("proving the fixes", "1"), passed()], True, marks=pytest.mark.reports, id="audit-found-a-design-flaw"),
    pytest.param([triaged("proving the fixes"), ("steer", 1, {}), passed()], True, marks=pytest.mark.reports, id="steers-closed"),
])
def test_apply_no_entry_says_reached_awaiting_the_commit_is_read_from_its_entries(applied, due):
    before = sent_back(["sent back"] * (dd.run_limit("send-back") - 1))
    assert dd.step_back_due(before + [("apply", 1, {})] + applied + sent_back(["sent back"])) == due


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@STOPPING
@LATER
@pytest.mark.parametrize("launch, proof", [(False, None), (True, True)], ids=["revision", "launch"])
def test_send_backs_that_stop_the_work_let_no_revision_or_launch_through(reasons, later, launch, proof):
    assert dd.readiness(sent_back(reasons + later), launch, proof) == "stop for the user's decision"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@STOPPING
@LATER
def test_step_back_after_send_backs_waits_for_the_users_choice(reasons, later):
    assert dd.step_back_due(sent_back(reasons + later) + [step_back()])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@STOPPING
@LATER
def test_step_back_after_send_backs_is_answered_by_the_users_choice(reasons, later):
    assert not dd.step_back_due(sent_back(reasons + later) + [step_back(), answered()])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
def test_choice_at_a_stop_of_send_backs_leaves_a_run_of_flaws_counting():
    assert dd.step_back_due(rounds("dd") + sent_back(["sent back to the step back"]) + [step_back(), answered()] + rounds("d", 3))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
@pytest.mark.parametrize("fields, enabled", [
    (dict(STEP_BACK, Reach="within agreement"), True),
    (dict(STEP_BACK), False),
    ({"Cause": "changed foundation: quay finished"}, False),
    ({"Decision": "a different approach"}, False),
])
def test_reassessment_keeps_only_supported_agreement(fields, enabled):
    entry = (dd.DESIGN_REASSESSMENT, 1, fields)
    assert dd.autopilot_enabled([(dd.AUTOPILOT_ENABLED, 1, {}), entry]) is enabled


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("event", ["pending", "settling", "settled", "another", "missing", "other", "diagnosed",
                                  "goals-agreed", "frame-agreed", "plan-change", "review-started", "plan-approval", "apply"])
def test_restart_after_reassess(event):
    def choice(n):
        key = "step-back-" + str(n)
        return [("step-back", n, {"Entry": key}),
                ("step-back-choice", n, dict(dd.activity_fields(key, "design reassessment"), Entry="step-back-choice-" + str(n)))]

    first = (dd.DESIGN_REASSESSMENT, 1, dict(STEP_BACK))
    second = (dd.DESIGN_REASSESSMENT, 2, dict(STEP_BACK, Diagnosis="diagnosis/2.md", Cause="step back:a run of flaws"))
    history = choice(1) + [first] + choice(2)
    settlement = (dd.REVIEWS[0], 1, {"Entry": "independent-review-1"})
    cases = {"pending": [], "settling": [settlement], "settled": [settlement], "another": choice(3) + [second],
             "missing": [(dd.DESIGN_REASSESSMENT, 2, {"Cause": "step back: a run of flaws"})],
             "other": [(dd.DESIGN_REASSESSMENT, 2, {"Cause": "changed foundation: other finished"})],
             "diagnosed": [second]}
    if event in cases:
        trial = history + cases[event]
        gaps = dd.diagnosis_gaps(trial, dd.REVIEWS[0]) if event == "settling" else dd.diagnosis_gaps(trial)
        assert bool(gaps) == (event not in ("settling", "diagnosed"))
        if event == "pending":
            assert gaps == ["resume diagnosis for step-back-2"]
    else:
        early = history + [(event, 1, {"Entry": event + "-1"})]
        assert dd.diagnosis_gaps(early, event)
        assert dd.diagnosis_gaps(early + [second])


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.parametrize("links, valid", [
    ("form", True), ("form; timing", True), ("", False),
    ("form;", False), ("form; form", False), ("form; lost", False),
])
def test_joint_causes(links, valid):
    keys = {"form", "timing"}
    if valid:
        assert dd.linked_causes({"Root Cause": links}, keys) == links.split("; ")
    else:
        with pytest.raises(ValueError):
            dd.linked_causes({"Root Cause": links}, keys)


# A user answer overrides the setting when attributing a call.
@pytest.mark.parametrize("reach, answered, expected", [
    ("within agreement", False, True), ("within agreement", True, False),
    ("agreement changes", False, False),
])
def test_attribution_after_correction(reach, answered, expected):
    prefix = [(dd.AUTOPILOT_ENABLED, 1, {}), (dd.DESIGN_REASSESSMENT, 1, {"Reach": reach})]
    assert dd.autopilot_call(prefix, answered) is expected


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-log.md", "ferry-before-inventory", "ferry-after-step-removal")
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_two_frame_change_appends(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-before-inventory": DESIGN})
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-change", "Subject=fares"]) == 0
    captured_log = "## Design Log Entries" + spec_text.read(path).split("## Design Log Entries")[1]
    path.write_text(fixtures["ferry-after-step-removal"].replace("<captured-log>", captured_log), encoding="utf8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-change", "Subject=times"]) == 0
    log = spec_text.read(path)
    captured = dd.inventory_queue(dd.log_entries(log), {})
    assert [dd.activity_data(c)["value"][0] for c in captured] == ["1", "0"]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def test_step_only_steer_needs_no_inventory():
    minor = ("steer", 1, {"Steering Decision": "example", "Frame Changes": "none"})
    assert dd.frame_links([], minor, {"example": "the steps"}, replay=True) == "none"


def two_captures(fixtures):
    def capture(key, subject, number):
        return dict(dd.frame_change_activity(fixtures[key], subject), Entry="frame-change-" + number)
    return [capture("ferry-design-agreed-undrafted", "times", "1"),
            capture("ferry-design-drafted", "fares", "2")]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted", "ferry-design-drafted")
@pytest.mark.parametrize("links", [None, "none", "frame-change-2", "frame-change-2; frame-change-1",
                                   "frame-change-1; frame-change-1", "frame-change-1; frame-change-2"])
def test_frame_change_precedes_delayed_steer(fixtures, links):
    queue = two_captures(fixtures)
    changes = dict.fromkeys(("times", "fares"), "the goals")
    close = ("steer", 1, {"Steering Decision": "times; fares", "Frame Changes": links})
    correct = "frame-change-1; frame-change-2"
    if links in (None, correct):
        assert dd.frame_links(queue, close, changes, replay=links is not None) == correct
    else:
        with pytest.raises(ValueError):
            dd.frame_links(queue, close, changes, replay=True)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted", "ferry-design-drafted")
@pytest.mark.parametrize("action", ["plan-approval", "frame-agreed", "review-started", "apply", "pending", "close"])
def test_pending_inventory(fixtures, action):
    queue = two_captures(fixtures)
    start = ("inventory-started", 1, dict(dd.activity_fields("none"), Entry="inventory-started-1"))
    events = [start] + [("frame-change", n, event) for n, event in enumerate(queue, 1)]
    changes = dict.fromkeys(("times", "fares"), "the goals")
    if action == "pending":
        assert dd.inventory_queue(events, changes) == queue
    elif action == "close":
        close = ("steer", 1, {"Steering Decision": "times; fares", "Entry": "steer-1",
                              "Frame Changes": "frame-change-1; frame-change-2"})
        assert not dd.inventory_queue(events + [close], changes)
    else:
        with pytest.raises(ValueError, match="unresolved frame change"):
            dd.inventory_queue(events + [(action, 1, {"Entry": action + "-1"})], changes)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("close", [False, True])
def test_inventory_boundary(close):
    old = [("history-started", 1, {"Entry": "history-started-1"}),
           ("steer", 1, {"Entry": "steer-1", "Steering Decision": "times"}),
           ("steer", 2, {"Entry": "steer-2", "Steering Decision": "example"})]
    boundary = ("inventory-started", 1, dict(dd.activity_fields("steer-2"), Entry="inventory-started-1"))
    changes = {"times": "the goals"}
    if close:
        with pytest.raises(ValueError, match="unmatched"):
            dd.inventory_queue(old + [boundary, ("steer", 3, {"Entry": "steer-3", "Steering Decision": "times"})], changes)
    else:
        assert dd.inventory_queue(old + [boundary], changes) == []


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted", "ferry-design-drafted")
@pytest.mark.parametrize("case", ["empty", "stale", "current"])
def test_step_answer_uses_original_capture(fixtures, case):
    first, saved = two_captures(fixtures)
    step = "ferry-times-stated"
    answer = {"Kind": "step at frame change", "Result": "Removed when times left the guide.",
              "Places Checked": dd.cite((DESIGN, "Design Log Entries", "Entry: frame-change-2")),
              "Check": ("frame-change-1--" if case == "stale" else "frame-change-2--") + step}
    if case == "empty":
        assert not dd.missing_step_answers(DESIGN, first, [])
    else:
        assert dd.missing_step_answers(DESIGN, saved, [answer]) == ({step} if case == "stale" else set())


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("milestones, at_step_back, reviewed, offered", [
    ((True, False), True, True, False),
    ((True, True), False, False, False),
    ((True, True), True, False, True),
    ((True, True), False, True, True),
])
def test_apply_offer(milestones, at_step_back, reviewed, offered):
    assert dd.offer_allowed(milestones, at_step_back, reviewed) is offered


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("fields, expected", [
    ({"Reach": "within agreement"}, (True, True)),
    ({"Cause": "changed foundation: quay finished"}, (False, False)),
])
def test_local_restart_retains_the_plan(fields, expected):
    prior = [("frame-agreed", 1, {}), ("drafting-finished", 1, {})]
    assert dd.activity_progress(prior + [(dd.DESIGN_REASSESSMENT, 1, fields)], {}) == expected


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-log.md", "ferry-stop-before-draft")
@pytest.mark.action("--log-entry")
@pytest.mark.reports
def test_approval_before_drafting_is_refused(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-stop-before-draft": DESIGN})
    path = root / DESIGN
    prior = path.read_bytes()
    answer = [DESIGN, "step-back-choice", "Subject=step-back-1", "Value=approved"]
    assert acted(monkeypatch, root, dd.log_entry, answer) == 1
    assert "invalid step-back answer" in capsys.readouterr().out
    assert path.read_bytes() == prior


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-log.md", "log-apply-before-the-first-settlement")
def test_apply_at_empty_stop_reloads(fixtures):
    entries = dd.log_entries(fixtures["log-apply-before-the-first-settlement"])
    answer = dd.activity_data(entries[-1][2])
    assert dd.step_back_answer(answer["value"], dd.activity_progress(entries, {}) == (True, True),
                               set(), logged=True) == ("apply", set())

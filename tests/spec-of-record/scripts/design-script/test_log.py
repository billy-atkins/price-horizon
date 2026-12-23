"""--log-entry: an entry written into a design's log, held to the type the canon declares, a design-reassessment entry
to its Cause, and its diagnosis to its form as the entry is appended."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, project

DIAGNOSIS = ".ai/tmp/design-specs/%s/diagnosis/1.md" % NAME
STEP_BACK = [("Cause", "step back: a run of flaws"), ("Decision", "a different approach"), ("Diagnosis", DIAGNOSIS)]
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
    assert dd.activity_progress(dd.log_entries(text), {}) == (True, False)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_progress_survives_a_step_only_change(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    for kind in ("plan-change", "drafting-finished", "plan-change"):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, kind]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "frame agreed: yes; drafting finished: yes" in capsys.readouterr().out
    assert "**Version:** 1.0.2" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_approval_proves_drafting_was_due(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    path = root / DESIGN
    text, _ = dd.with_entry(path.read_text(encoding="utf-8"), "plan-approval", [("Approval", "approved")])
    path.write_text(text, encoding="utf-8")
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "plan-approval-1: current drafting completion missing" in capsys.readouterr().out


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
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_design_an_entry_is_appended_to_holds_its_form(fixtures, work, monkeypatch, capsys):
    root = a_project(work, fixtures, "ferry-design-agreed-undrafted")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "- **Entry:** plan-change-1" in capsys.readouterr().out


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


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("kind, fields", [
    ("plan-change", []), ("plan-approval", [("Approval", "approved and apply")]), ("design-reassessment", STEP_BACK),
    ("design-reassessment", [("Cause", "changed foundation: quay-rebuilt finished; pier-closed gone")]),
])
def test_entry_in_its_type_has_no_problem(kind, fields):
    assert dd.entry_problems(kind, fields, *log_type()) == []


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
    (["step-back", "Cuts Short=adversarial-review-1"], "a Cuts Short, written in no entry now"),
    (["self-review", "Model=a model", "Effort=medium"], "a check's entry whose report does not stand in the design's folder: " + REPORTS + "/self-review/1.md"),
    (["design-reassessment"], "a design-reassessment entry holding no Cause: it states what caused the design reassessment"),
    (["design-reassessment", "Decision=rescope", "Diagnosis=" + DIAGNOSIS], "a design-reassessment entry holding no Cause"),
    (["design-reassessment", "Cause=step back: the user's word", "Decision=carry on", "Diagnosis=" + DIAGNOSIS],
     "a design-reassessment entry's Decision is not one of rescope, split, a different approach: carry on"),
    (["design-reassessment", "Cause=changed foundation: quay-rebuilt finished", "Decision=rescope", "Diagnosis=" + DIAGNOSIS], "which --free-design alone appends"),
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


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("cause", ["a run of flaws", "a run of send-backs", "passes that did not converge", "the user's word"])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis", "island-guide")
def test_reassessment_at_the_step_back_is_appended_with_its_decision_and_diagnosis(fixtures, work, monkeypatch, capsys, cause):
    root = a_project(work, fixtures, **{"ferry-diagnosis": DIAGNOSIS})
    entry = [DESIGN, "design-reassessment", "Cause=step back: " + cause, "Decision=rescope", "Diagnosis=" + DIAGNOSIS]
    assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    now = (root / DESIGN).read_text(encoding="utf-8")
    assert "- **Entry:** design-reassessment-1" in capsys.readouterr().out and "**Version:** 2.0.0" in now
    assert "**Cause:** step back: %s \\\n    **Decision:** rescope \\\n    **Diagnosis:** %s" % (cause, DIAGNOSIS) in now
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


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


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.parametrize("design, diagnosis, count", [
    pytest.param("ferry-design-drafted", "ferry-diagnosis", 1, marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
        pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis")]),
    pytest.param("ferry-design-freed-of-a-complete-design", "ferry-diagnosis-of-the-second-reassessment", 2,
        marks=[pytest.mark.reads("design-script-log.md", "ferry-diagnosis-of-the-second-reassessment"),
        pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_diagnosis_whole_and_in_form_has_no_problem(fixtures, work, monkeypatch, design, diagnosis, count):
    assert diagnosed(work, fixtures, monkeypatch, design, {diagnosis: DIAGNOSIS}, count) == []


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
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


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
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
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_diagnosis_missing_or_out_of_its_form_is_reported(fixtures, work, monkeypatch, placed, said):
    problems = diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted", placed)
    assert any(said in p for p in problems) and all(RULE in p for p in problems)


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis", "island-guide")
def test_diagnosis_numbered_other_than_its_count_among_the_diagnoses_is_reported(fixtures, work, monkeypatch):
    second = DIAGNOSIS.replace("1.md", "2.md")
    problems = diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted", {"ferry-diagnosis": second}, named=second)
    assert len(problems) == 1 and "is %s, not %s, diagnosis 1 of the diagnoses" % (second, DIAGNOSIS) in problems[0] and RULE in problems[0]


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("diagnosis, problems", [
    pytest.param("ferry-diagnosis", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis")]),
    pytest.param("ferry-diagnosis-resolved", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-log.md", "ferry-diagnosis-resolved")]),
    pytest.param("ferry-diagnosis-its-flaw-citing-another-finding",
     ["%s: it leaves out adversarial-review/1.md [Finding: reviewer-1-last-crossing-in-winter], a finding of its flaw set (%s)" % (DIAGNOSIS,
         dd.DIAGNOSIS_RULE)], marks=[pytest.mark.reports, pytest.mark.reads("design-script-log.md", "ferry-diagnosis-its-flaw-citing-another-finding")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-design-drafted-its-review-logged")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
def test_diagnosis_holds_a_flaw_for_each_finding_its_designs_checks_kept_as_one(fixtures, work, monkeypatch, diagnosis, problems):
    placed = {diagnosis: DIAGNOSIS, "ferry-review-report": REPORTS + "/adversarial-review/1.md"}
    assert diagnosed(work, fixtures, monkeypatch, "ferry-design-drafted-its-review-logged", placed) == problems


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("design, before, entry, said", [
    pytest.param("ferry-design-not-started", [], ENABLED,
                 "an autopilot-enabled entry standing before the goals-agreed entry of the design's current major version",
                 marks=pytest.mark.reads("design-script-designs.md", "ferry-design-not-started")),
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-log.md", "log-early-autopilot")
@pytest.mark.parametrize("builder", ["design-specs", "implement-specs"])
def test_legacy_autopilot_proves_only_agreement(work, fixtures, builder):
    path = DESIGN.replace("design-specs", builder)
    design = project(work, fixtures, {"log-early-autopilot": path}) / path
    fields = dd.history_fields(design, design.read_text(encoding="utf-8"))
    assert dd.activity_data(dict(fields))["value"][:2] == ["yes", "unknown"]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("builder", ["design-specs", "implement-specs"])
@pytest.mark.parametrize("key, expected", [
    history_case("log-reassessment-unanswered", "missing reassessment choice"),
    history_case("log-reassessment-declined", "missing reassessment choice"),
    history_case("log-reassessment-chosen"),
])
def test_reassessment_requires_its_step_back_choice(fixtures, work, builder, key, expected):
    path = DESIGN.replace("design-specs", builder)
    check_history(fixtures, work, key, expected, path)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-feedback-without-words", "missing activity detail"),
    history_case("log-feedback-pending"),
])
def test_feedback_receipt_keeps_the_users_words(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-return-with-feedback", "unresolved feedback"),
    history_case("log-return-after-resolution"),
])
def test_return_requires_feedback_resolution(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.parametrize("key, expected", [
    history_case("log-branch-unknown-base", "expected a full base commit ID"),
    history_case("log-branch-other-name", "branch or starting revision differs"),
    history_case("log-branch-other-base", "branch or starting revision differs"),
    history_case("log-branch-as-chosen"),
])
def test_branch_must_match_its_authorization(fixtures, work, key, expected):
    check_history(fixtures, work, key, expected)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", "ferry-proposal")
def test_initial_goal_agreement_does_not_authorize_joint_agreement(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-proposal": DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 1
    assert "completed independent review" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("rounds", ["ddd", "iiiii", "iibbb", "diddd", "iidiiiii"])
def test_stop_precedes_revision(rounds):
    entries = []
    for n, result in enumerate(rounds, 1):
        entries.append(("review-started", n, {}))
        counts = {"Design Flaws": str(int(result in "db")), "Implementation Flaws": str(int(result in "ib"))}
        entries.append(("adversarial-review", n, counts))
    assert dd.readiness(entries[:-1], False, None) == "allow revision"
    assert dd.step_back_due(entries)
    assert not dd.step_back_due(entries[:-1] + [("plan-approval", 1, {})] + entries[-1:])
    assert dd.step_back_due([("plan-approval", 1, {})] + entries)
    entries.extend([("review-stopped", 1, {}), ("entered", 1, {"Reason": "sent back"})])
    assert dd.step_back_due(entries)
    entries.append(("step-back", 1, {"Entry": "step-back-1"}))
    assert dd.step_back_due(entries)
    entries.append(("step-back-choice", 1, dict(dd.activity_fields("step-back-1", "steer"))))
    assert not dd.step_back_due(entries)
    entries.append(("step-back", 2, {"Entry": "step-back-2"}))
    assert dd.step_back_due(entries + [entries[-2]])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.parametrize("kind", ["adversarial-review", "post-apply-review"])
@pytest.mark.parametrize("choice", ["continue", "repeat"])
def test_lapse_waits_for_both_user_answers(work, fixtures, monkeypatch, capsys, kind, choice):
    root = committed(project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN}))
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "autopilot-enabled", "Words=enable autopilot"]) == 0
    if kind == "post-apply-review":
        for event in ("apply-authorized", "apply"):
            assert acted(monkeypatch, root, dd.log_entry, [DESIGN, event]) == 0
    fields = [("Model", "agent managed"), ("Effort", "medium"), ("Design Flaws", "0"),
              ("Implementation Flaws", "0"), ("Nits", "0"), ("Dropped", "0"), ("Led To", "changing"),
              (dd.SETTLED_JUDGMENTS, "none")]
    path.write_text(dd.with_entry(dd.read(path), kind, fields)[0], encoding="utf8")
    ack = [DESIGN, "review-lapse-acknowledged", "Value=I understand"]
    assert acted(monkeypatch, root, dd.log_entry, ack + ["Subject=" + kind + "-2"]) == 1
    assert acted(monkeypatch, root, dd.log_entry, ack + ["Subject=" + kind + "-1"]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    decision = [DESIGN, "review-lapse-decided", "Subject=review-lapse-acknowledged-1", "Value=" + ("Keep the result" if choice == "continue" else "Run it again")]
    assert acted(monkeypatch, root, dd.log_entry, decision + ["Value=" + choice]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == int(choice == "repeat")
    if choice == "repeat":
        assert "repeat " + kind + " before approval" in capsys.readouterr().out
        assert not dd.activity_problems(path, dd.read(path), external=False, for_review=True)
        if kind == "post-apply-review":
            assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "entered", "Reason=sent back"]) == 0
            assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
            for event in (["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"]):
                assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *event]) == 0
            assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
            assert "repeat post-apply-review before approval" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-taken-up.md", "review-taken-up-cut-short-by-a-freeing")
def test_settled_rounds_survive_unreturned_attempts_and_send_backs(fixtures):
    def returned(n, verdict):
        rep = dd.read_report(fixtures["review-taken-up-cut-short-by-a-freeing"])
        assert dd.report_ending(rep) == dd.CUT_SHORT
        assert dd.report_counts(rep)["Implementation Flaws"] == 1
        rep["settlements"][0]["Verdict"] = verdict
        return ("adversarial-review", n, {k: str(v) for k, v in dd.report_counts(rep).items()})

    rounds = [returned(n, "design flaw") for n in (1, 2)]
    stopped = [("review-started", 3, {}), ("review-stopped", 1, {})]
    third = returned(3, "design flaw")
    assert dd.step_back_due(rounds + stopped + [third])
    assert not dd.step_back_due(rounds + stopped + [third], blocked=True)
    assert not dd.step_back_due(rounds + [returned(3, "dropped"), returned(4, "design flaw")])
    stop = [("step-back", 1, {"Entry": "step-back-1"}),
            ("step-back-choice", 1, dict(dd.activity_fields("step-back-1", "steer")))]
    assert not dd.step_back_due(rounds + stop + [third])
    assert not dd.step_back_due(rounds + stop[:1] + [("abandonment-chosen", 1, {}), ("abandoned", 1, {})])
    direct = [("entered", 1, {"Reason": "sent back to the step back"})]
    repeated = [("entered", n + 1, {"Reason": "sent back"}) for n in range(dd.run_limit("send-back"))]
    assert not dd.step_back_due(repeated[:-1])
    legacy = [("entered", 1, {"Reason": "sent back to reassess"})]
    for pending in (direct, legacy, repeated):
        assert dd.readiness(pending, False, None) == "stop for the user's decision"
        assert dd.readiness(pending, True, True) == "stop for the user's decision"
        assert dd.step_back_due(pending + stop[:1])
        assert not dd.step_back_due(pending + stop)
        for reason in ("a dependency finished", "sent back for a dependency", "sent back"):
            resumed = pending + [("entered", len(pending) + 1, {"Reason": reason})]
            assert dd.readiness(resumed, True, True) == "stop for the user's decision"
            assert dd.step_back_due(resumed + stop[:1])
            assert not dd.step_back_due(resumed + stop)
    assert dd.step_back_due(rounds + direct + stop + [third])
    excused = rounds + [("review-started", 3, {}), ("plan-approval", 1, {}), third]
    assert not dd.step_back_due(excused)
    assert dd.step_back_due(excused + [("entered", 1, {"Reason": "sent back"}), returned(4, "design flaw")])

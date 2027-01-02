"""The project a design is worked in: its last commit, the files it holds changed, the audits its design owes, what
a Refactor and Refine cycle changed in it, its references' links and its constructs, each action called in a project
of fixtures, under version control where the action reads its last commit."""
from pathlib import Path

import pytest

from design_script_set import (DESIGN, NAME, REPORTS, TRIAGE, acted, audit_response, committed, design_documents as dd, git, held, project,
                               reader_run)
import design_evidence
import design_evidence._earlier as design_documents_earlier
import design_documents._stamped_digests as design_documents_stamped_digests
import design_evidence._test_runtime as design_documents_test_runtime
import spec_text

GUIDE = {"island-guide": "docs/guide.md"}


STATUS_COLUMNS = pytest.mark.parametrize("status", ["A ", " A", "R ", " R", "C ", " C", "??"])


@STATUS_COLUMNS
def test_both_status_columns_distinguish_renames_from_copies(status):
    new = "lib/new name.py"
    source = "lib/old name.py\0" if status.strip() in ("R", "C") else ""
    changes = design_documents_earlier._status_paths(f"{status} {new}\0{source} M lib/standing.py\0")
    expected = [(status, new)]
    if "R" in status:
        expected.append((status.replace("R", "D"), "lib/old name.py"))
    assert changes == [*expected, (" M", "lib/standing.py")]


@STATUS_COLUMNS
def test_only_the_destination_is_created(status):
    new = "lib/new name.py"
    changes = [(status, new), (" M", "lib/standing.py")]
    if "R" in status:
        changes.insert(1, (status.replace("R", "D"), "lib/old name.py"))
    assert dd.created_paths(changes) == {new}


def test_design_callers_can_still_reach_the_audit_module():
    import audit_run
    assert dd.kept_answers() is audit_run


STACK = "specs/application/technical/stack"
STATION = ".ai/skills/station-readings/SKILL.md"


# @canon-spec: specs/methodology/rule-checks/project-authoring-skills.md § Project authoring skills § Script Checks [Name: independent-authoring-skill]
@pytest.mark.action("--show-authoring-skills")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-station-stack")
def test_authoring_skills_are_optional(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"tide-station-stack": STACK + ".md"})
    assert acted(monkeypatch, root, dd.show_authoring_skills, ".") == 0
    assert "No project authoring skills" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/project-authoring-skills.md § Project authoring skills § Script Checks [Name: independent-authoring-skill]
@pytest.mark.action("--show-authoring-skills")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-station-registry", "tide-station-instructions")
@pytest.mark.parametrize("stack, path, count", [
    pytest.param("tide-station-complete", ".md", 2, marks=pytest.mark.reads("audit-run.md", "tide-station-complete")),
    pytest.param("tide-station-authoring-skills", "/write.md", 1,
                 marks=pytest.mark.reads("audit-run.md", "tide-station-authoring-skills")),
])
def test_authoring_skills_list_each_matching_source_without_running_it(work, fixtures, monkeypatch, capsys, stack, path, count):
    root = project(work, fixtures, {stack: STACK + path, "tide-station-registry": spec_text.REGISTRY,
                                   "tide-station-instructions": STATION})
    settings = ".ai/skills/station-settings/SKILL.md"
    if count == 2:
        project(work, fixtures, {"tide-station-instructions": settings})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_authoring_skills, ".", ".ai/plans/implement-specs") == 0
    shown = capsys.readouterr().out
    assert STATION in shown and "Read the gauge" not in shown
    assert (settings in shown) == (count == 2)
    assert shown.count("Configuring Stations in Atmos" if count == 2 else "Writing a gauge reading") == count
    assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/project-authoring-skills.md § Project authoring skills § Script Checks [Name: independent-authoring-skill]
@pytest.mark.action("--show-authoring-skills")
@pytest.mark.reports
@pytest.mark.reads("audit-run.md", "tide-station-bad-choices", "tide-station-registry", "tide-station-instructions")
def test_authoring_skills_report_each_unusable_choice(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"tide-station-bad-choices": STACK + ".md", "tide-station-registry": spec_text.REGISTRY,
                                   "tide-station-instructions": ".ai/skills/implement-specs/SKILL.md"})
    project(work, fixtures, {"tide-station-instructions": STATION})
    assert acted(monkeypatch, root, dd.show_authoring_skills, ".") == 1
    shown = capsys.readouterr().out
    assert "4 problems" in shown and "registered skill" in shown and "../other" in shown
    assert "Testing Stations" in shown and "invalid Skill or Use When: | `station-readings` | |" in shown


# @canon-spec: specs/methodology/rule-checks/project-authoring-skills.md § Project authoring skills § Script Checks [Name: independent-authoring-skill]
@pytest.mark.action("--show-authoring-skills")
@pytest.mark.reports
@pytest.mark.reads("audit-run.md", "tide-station-authoring-skills")
@pytest.mark.parametrize("case, message, count", [
    pytest.param("registry", "cannot verify skill registry", 1),
    *[pytest.param(case, message, count, marks=pytest.mark.reads("audit-run.md", "tide-station-registry"))
      for case, message, count in [
          ("absent", "missing or ambiguous local skill", 1),
          ("empty", "empty local SKILL.md", 1),
          ("duplicate", "duplicate skill", 2),
      ]],
])
def test_authoring_skills_report_unresolved_identities(work, fixtures, monkeypatch, capsys, case, message, count):
    root = project(work, fixtures, {"tide-station-authoring-skills": STACK + "/write.md"})
    if case != "registry":
        project(work, fixtures, {"tide-station-registry": spec_text.REGISTRY})
    if case == "absent":
        (root / STATION).parent.parent.mkdir(parents=True, exist_ok=True)
    if case == "empty":
        (root / STATION).parent.mkdir(parents=True, exist_ok=True)
        (root / STATION).touch()
    if case == "duplicate":
        project(work, fixtures, {"tide-station-authoring-skills": STACK + "/test.md"})
    assert acted(monkeypatch, root, dd.show_authoring_skills, ".") == 1
    shown = capsys.readouterr().out
    assert shown.count(message) == count and "Writing a gauge reading" in shown


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.parametrize("now", [pytest.param("guide-ferry-retitled-beside-a-harbor",
    marks=pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")), None])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_applying_designs_citations_are_read_at_the_last_commit(fixtures, work, monkeypatch, capsys, now):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying": DESIGN}))
    if now:
        project(work, fixtures, {now: "docs/guide.md"})
    else:
        (root / "docs/guide.md").unlink()
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    assert "1 reference, 0 broken" in capsys.readouterr().out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "harbor-cited-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
def test_applying_design_citing_a_heading_its_apply_wrote_is_reported(fixtures, work, monkeypatch, capsys):
    at = ".ai/plans/design-specs/harbor-cited.md"
    root = committed(project(work, fixtures, {**GUIDE, "harbor-cited-applying": at}))
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, at) == 1
    out = capsys.readouterr().out
    assert "BROKEN" in out and "§ The Harbor" in out and "1 broken" in out


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.passes
@pytest.mark.parametrize("design, beside, marked", [
    pytest.param("ferry-design-applying-to-the-guide-and-the-tides", {}, None, marks=pytest.mark.reads("design-script-designs.md",
        "ferry-design-applying-to-the-guide-and-the-tides")),
    pytest.param("ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit", {"notes-citing-nothing": "docs/notes.md"},
     "docs/notes.md\n  changed outside the steps' bound, the user's edit", marks=[pytest.mark.reads("design-script-designs.md",
         "ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit"), pytest.mark.reads("design-script-pages.md",
         "notes-citing-nothing")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
def test_files_changed_within_the_steps_bound_or_named_by_the_log_pass(fixtures, work, monkeypatch, capsys, design, beside, marked):
    root = committed(project(work, fixtures, {**GUIDE, design: DESIGN}))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "spring-tides-page": "docs/tides/spring.md", **beside})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 0
    out = capsys.readouterr().out
    assert "== check-changes-outside-steps %s\n0 problems" % NAME in out and (marked is None or marked in out)


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_file_changed_outside_the_steps_bound_that_no_entry_names_is_reported(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying-to-the-guide-and-the-tides": DESIGN}))
    project(work, fixtures, {"notes-citing-nothing": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 1
    assert "docs/notes.md\n  changed outside the steps' bound, and no entry of the log names it" in capsys.readouterr().out


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page", "notes-citing-nothing")
def test_standing_file_under_a_directory_created_under_that_no_step_names_is_reported(fixtures, work, monkeypatch, capsys):
    # the tides folder a step's What names as created under already holds the spring page, which no step names
    root = committed(project(work, fixtures, {**GUIDE, "spring-tides-page": "docs/tides/spring.md",
                                              "ferry-design-applying-to-the-guide-and-the-tides": DESIGN}))
    project(work, fixtures, {"notes-citing-nothing": "docs/tides/spring.md"})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 1
    assert "docs/tides/spring.md\n  changed outside the steps' bound, and no entry of the log names it" in capsys.readouterr().out


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.passes
def test_places_after_an_address_holding_a_backtick_are_read():
    what = "`docs/guide.md § The Ferry`, `` docs/tides.md § Tides [Value: `high`] ``, `docs/notes.md`, `docs/new/`"
    assert dd.what_paths(what) == ["docs/guide.md", "docs/tides.md", "docs/notes.md", "docs/new/"]


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_changed_files_that_cannot_be_listed_fail_the_run(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying-to-the-guide-and-the-tides": DESIGN})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 2
    assert "neither a last commit nor a copy, so the files changed cannot be listed" in capsys.readouterr().err


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
def test_a_self_review_with_no_earlier_files_kept_checks_the_files_the_steps_name(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"guide-holding-the-hours-table": "docs/guide.md", "ferry-design-applying-to-the-guide-and-the-tides": DESIGN})
    monkeypatch.chdir(root)
    output = dd.self_review_output(root, root / DESIGN, fixtures["ferry-design-applying-to-the-guide-and-the-tides"])
    assert "$ --check-constructs docs/guide.md" in output and "$ --check-work" in output
    assert "$ --check-changes-outside-steps" not in output
    assert "--check-changes-outside-steps not run: nothing kept the files before the design's changes" in output


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page", "notes-citing-nothing")
def test_a_stamp_with_no_earlier_files_kept_covers_the_designs_changes_alone(fixtures, work):
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying-to-the-guide-and-the-tides": DESIGN,
                                    "spring-tides-page": "docs/tides/spring.md", "notes-citing-nothing": "docs/notes.md"})
    text = fixtures["ferry-design-applying-to-the-guide-and-the-tides"]
    files = dd.report_stamp_files(root, text, "self-review", dd.log_entries(text), root / DESIGN)
    assert {"docs/guide.md", "docs/tides/spring.md"} <= set(files) and "docs/notes.md" not in files


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page", "notes-citing-nothing", "notes-citing-the-ferry")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_files_added_changed_and_removed_are_told_alike_by_a_commit_and_by_the_copy(fixtures, work, monkeypatch, capsys, kept_by):
    # data/ is outside the rules' scope, whose files the copy holds beside those in it
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying-to-the-guide-and-the-tides": DESIGN,
                                    "notes-citing-nothing": "docs/notes.md", "spring-tides-page": "data/tides.txt"})
    project(work, fixtures, {"notes-citing-nothing": "data/still.txt"})
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / "docs/notes.md").unlink()
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "notes-citing-the-ferry": "docs/new.md"})
    project(work, fixtures, {"notes-citing-nothing": "data/tides.txt"})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 1
    said = capsys.readouterr().out
    named = {path for path in ("docs/notes.md", "docs/new.md", "data/tides.txt", "data/still.txt", "docs/guide.md")
             if path + "\n  changed outside the steps' bound, and no entry of the log names it" in said}
    assert named == {"docs/notes.md", "docs/new.md", "data/tides.txt"}


def steps_naming_two_files_of_a_folder(work, fixtures):
    """-> the root of a committed project whose design's steps change the guide and the notes in one folder and state
    them nowhere else, both since changed; the fares beside them no step names."""
    root = committed(project(work, fixtures, {**GUIDE, "walkers-notes": "docs/notes.md", "fares-fares": "docs/fares.md",
                                              "ferry-design-applying-to-the-guide-and-the-notes": DESIGN}))
    return project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "notes-citing-nothing": "docs/notes.md"})


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.passes
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes", "notes-citing-nothing")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-fares.md", "fares-fares")
def test_each_file_of_a_folder_the_steps_name_is_within_their_bound(fixtures, work, monkeypatch, capsys):
    root = steps_naming_two_files_of_a_folder(work, fixtures)
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 0
    assert "== check-changes-outside-steps %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes", "notes-citing-nothing")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-fares.md", "fares-fares", "fares-crossing")
def test_a_file_beside_those_the_steps_name_is_outside_their_bound(fixtures, work, monkeypatch, capsys):
    root = steps_naming_two_files_of_a_folder(work, fixtures)
    project(work, fixtures, {"fares-crossing": "docs/fares.md"})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/fares.md\n  changed outside the steps' bound, and no entry of the log names it" in out
    assert "docs/guide.md" not in out and "docs/notes.md" not in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-bypassed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_bypassed_since_the_apply_passes(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying-its-audit-bypassed": DESIGN})
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out


def full_run(work, fixtures, left=0):
    """-> a project whose design logs an earlier exhaustive audit of the specs over its documentation, requested, completed and
    triaged, the readers' run of it ended with all but the last `left` of its judgments answered."""
    root = project(work, fixtures, {"ferry-design-applying-its-audit-run": DESIGN, "ferry-coverage-triage": TRIAGE,
                                    "ferry-targeted-catalog": spec_text.READING_CHECKS, "tide-limits": LIMITS})
    dd.keep_files(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY, dd.evidence_revision(root))
    project(work, fixtures, GUIDE)
    reader_run(root, ".ai/tmp/audit-specs/ferry.md", left=left)
    return root


FULL_RUN = [pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run"),
            pytest.mark.reads("design-script-ferry.md", "island-guide"),
            pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage"),
            pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog"), pytest.mark.reads("audit-run.md", "tide-limits")]


def specs_problems(root, monkeypatch, capsys):
    """-> what the gate says of the specs audit, each problem without the design it names."""
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    output = capsys.readouterr().out
    problems = [line.strip() for line in output.splitlines() if line.startswith("  ")]
    assert problems and all("the specs audit" in line for line in problems), output
    return problems


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.parametrize("ending", [None, pytest.param(b"\r", id="cr"), pytest.param(b"\r\n", id="crlf")])
def test_a_full_run_whose_answers_are_good_accounts_for_the_change(fixtures, work, monkeypatch, capsys, ending):
    root = full_run(work, fixtures)
    if ending:  # an answer is given on a text whatever its line endings
        guide = root / "docs/guide.md"
        guide.write_bytes(guide.read_bytes().replace(b"\n", ending))
    # the commit rests on the answers, whichever audit gave them, so no targeted audit is owed beside the full one
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "heron-spec")
def test_a_full_runs_answers_account_for_a_text_no_longer_once_it_changes(fixtures, work, monkeypatch, capsys):
    root = full_run(work, fixtures)
    (root / "docs/guide.md").write_text(fixtures["heron-spec"], encoding="utf-8")
    problems = specs_problems(root, monkeypatch, capsys)
    assert all("no good answer as the files stand: " in line and "docs/guide.md" in line for line in problems)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
def test_a_judgment_a_full_run_left_unanswered_is_owed_at_the_commit(fixtures, work, monkeypatch, capsys):
    root = full_run(work, fixtures, left=1)
    (problem,) = specs_problems(root, monkeypatch, capsys)
    assert "no good answer as the files stand: " in problem


for case in (test_a_full_run_whose_answers_are_good_accounts_for_the_change,
             test_a_full_runs_answers_account_for_a_text_no_longer_once_it_changes,
             test_a_judgment_a_full_run_left_unanswered_is_owed_at_the_commit):
    for mark in FULL_RUN:
        mark(case)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
@pytest.mark.parametrize("revision, expected", [
    pytest.param("pytest", [], marks=[pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "quay-assignment-pytest", "quay-results-pytest-xml")]),
    pytest.param("next", ["execution evidence disagrees or is missing"], marks=[pytest.mark.reports, pytest.mark.reads(
        "audit-case-evidence.md", "quay-assignment-next", "quay-results-next-xml")]),
])
def test_a_pass_with_no_verification_counts_only_from_a_result_of_the_audited_revision(fixtures, work, revision, expected):
    import json
    case = "scripts.guide.test_guide::test_the_quay_is_named"
    (work / "run.xml").write_text(fixtures["test-report-of-two-tests"], encoding="utf-8")
    manifest = json.loads(fixtures["quay-assignment-" + revision])
    report = fixtures["quay-results-" + revision + "-xml"]
    gaps = dd.case_evidence_gaps(work / "audit.md", report, manifest)
    assert gaps == [reason + ": " + case for reason in expected]


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_a_report_in_a_designs_folder_is_no_audits(fixtures, work):
    root = project(work, fixtures, {"ferry-design-applying": DESIGN})
    with pytest.raises(ValueError, match="expected a report inside the audit working directory"):
        dd.audit_owner(root, root / (".ai/tmp/design-specs/%s/audit-specs/run.md" % NAME))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.parametrize("assigned, expected", [
    pytest.param({"arrival": ["ferry"], "departure": ["ferry"]}, [], marks=pytest.mark.passes),
    pytest.param({"arrival": ["ferry"], "fares": ["ferry"]},
     ["departure: missing script case: ferry", "fares: unrelated script case: ferry"], marks=pytest.mark.reports),
])
def test_each_check_receives_the_script_case_that_exercises_it(assigned, expected):
    assert dd.script_assignment_gaps({"ferry": {"arrival", "departure"}}, assigned) == expected


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "quay-passing-grade", "quay-assignment-pytest", "quay-results-pytest-json")
def test_a_collected_script_case_requires_the_pytest_result(work, fixtures):
    import json
    case = "scripts.guide.test_guide::test_the_quay_is_named"
    (work / "run.json").write_text(fixtures["quay-passing-grade"], encoding="utf-8")
    assigned = json.loads(fixtures["quay-assignment-pytest"])
    assert dd.case_evidence_gaps(work / "audit.md", fixtures["quay-results-pytest-json"], assigned, {case}) == [
        "missing JUnit result for collected script case: " + case]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
@pytest.mark.reads("audit-case-evidence.md", "quay-assignment-pytest", "quay-results-pytest-xml")
def test_declared_eval_requires_its_grade_even_when_a_runner_case_has_the_same_name(work, fixtures):
    import json
    case = "scripts.guide.test_guide::test_the_quay_is_named"
    (work / "run.xml").write_text(fixtures["test-report-of-two-tests"], encoding="utf-8")
    assigned = json.loads(fixtures["quay-assignment-pytest"])
    assert dd.case_evidence_gaps(work / "audit.md", fixtures["quay-results-pytest-xml"], assigned, eval_cases={case}) == [
        "missing graded trial for declared eval case: " + case]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.parametrize("units, gaps", [
    pytest.param(set(), [], id="none", marks=pytest.mark.passes),
    pytest.param({"guide"}, ["schedule: inventory missing guide"], id="one", marks=pytest.mark.reports),
])
@pytest.mark.reads("audit-case-evidence.md", "ferry-empty-schedule-reading")
def test_empty_reading_needs_independent_evidence_that_the_method_has_no_units(work, fixtures, units, gaps):
    report = fixtures["ferry-empty-schedule-reading"].replace("REVISION", dd.evidence_revision(work))
    found = dd.evidence_gaps(work, report, {"documentation"}, {"schedule": units}, set() if units else {"schedule"})
    assert set(gaps) <= set(found) and bool(found) == bool(gaps)


@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide", "index-of-the-harbor-fees", "harbor-nightly-fees")
@pytest.mark.reads("audit-whole-project.md", "project-moorings")
@pytest.mark.parametrize("options, expected", [
    ({}, set()),
    ({"design": True}, {"specs/index.md -> specs/moorings.md"}),
])
def test_only_a_design_owes_the_index_comparison_in_summary_readings(work, fixtures, options, expected):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "index-of-the-harbor-fees": "specs/fees/index.md",
                                    "project-moorings": "specs/moorings.md", "harbor-nightly-fees": "specs/fees/nightly.md"})
    assert search.summary_reading_units(root, {"specs/moorings.md"}, **options) == expected


@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide", "index-of-the-harbor-fees")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-route-diagram")
def test_diagram_currency_follows_a_changed_source_back_to_the_diagram(work, fixtures):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "index-of-the-harbor-fees": "specs/fees/index.md",
                                    "ferry-route-diagram": "specs/moorings.md", "island-guide": "specs/fees/nightly.md"})
    assert search.diagram_reading_units(root, {"specs/fees/nightly.md"}) == {
        "specs/moorings.md § Crossing", "specs/moorings.md § Crossing -> specs/fees/nightly.md § The Ferry"}


@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check")
def test_skill_form_reads_the_section_that_owns_a_check(work, fixtures):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "loaves-spec-of-a-script-check": "specs/moorings.md"})
    assert search.skill_form_units(root, set(), set(), True) == {"specs/moorings.md § Proving"}


@pytest.mark.reads("audit-coverage.md", "harbor-shared-steps")
@pytest.mark.parametrize("full_run, changed, read", [(True, False, True), (False, True, True), (False, False, False)])
def test_skill_form_reads_the_steps_skills_share(work, fixtures, full_run, changed, read):
    import search
    import spec_checks
    home = spec_checks.SHARED_STEPS
    root = project(work, fixtures, {"harbor-shared-steps": home})
    steps = {home + " § The Harbor's Steps § " + step for step in ("Coming In", "Tying Up")} if read else set()
    assert search.skill_form_units(root, set(), {home} if changed else set(), full_run) == steps


@pytest.mark.reads("audit-indexes.md", "index-including-the-bread-workflow")
@pytest.mark.reads("audit-canon-spec-annotations.md", "bread-workflow-check-roles")
@pytest.mark.parametrize("full_run", [False, True])
def test_skill_form_includes_each_role_at_the_workflow_home(work, fixtures, full_run):
    import search
    home = "specs/methodology/design-workflow/design-refactor-refine.md"
    root = project(work, fixtures, {"index-including-the-bread-workflow": "specs/index.md", "bread-workflow-check-roles": home})
    section = home + " § Bread Workflow § Check Roles"
    assert search.skill_form_units(root, set(), {home}, full_run) == {
        section + " [Check: shaping]", section + " [Check: proving]"}


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.parametrize("design", [
    pytest.param(design, marks=pytest.mark.reads("design-script-designs.md", design))
    for design in [
        "ferry-design-applying",
        "ferry-design-applying-again-after-its-audit-bypassed",
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_owed_since_the_last_apply_is_reported(fixtures, work, monkeypatch, capsys, design):
    assert acted(monkeypatch, project(work, fixtures, {**GUIDE, design: DESIGN}), dd.check_audits, DESIGN) == 1
    assert "neither run nor bypassed since the last apply entry: the specs audit" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-bypassed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("search-commits.md", "stack-naming-the-code-root-src")
@pytest.mark.reads("search-heron-project.md", "heron-function")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
def test_specs_bypass_leaves_the_code_audit_due(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-applying-its-audit-bypassed": DESIGN,
                   "island-guide": "docs/guide.md", "stack-naming-the-code-root-src": "specs/application/technical/stack.md"})
    committed(root)
    project(work, fixtures, {"heron-function": "src/ferry.py", "guide-giving-the-first-ferry": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    output = capsys.readouterr().out
    assert "neither run nor bypassed since the last apply entry: the code audit" in output
    assert "the specs audit" not in output


@pytest.mark.action("--show-cycle-line-changes")
@pytest.mark.passes
@pytest.mark.parametrize("then, now, counted, lines", [
    pytest.param("birds-spec", "birds-spec-repeating-the-heron", "1 repeated, 1 lost, 1 new",
     ["repeated   The heron stands in the reeds at dusk and waits.\n           in specs/birds.md",
      "lost       The egret wades the shallows at first light alone.\n", "new        A crane flies over.\n"],
          marks=[pytest.mark.reads("design-script-pages-changed.md", "birds-spec-repeating-the-heron"),
          pytest.mark.reads("design-script-pages.md", "birds-spec")]),
    pytest.param("birds-spec-carrying-links", None, "0 repeated, 0 lost, 0 new", [], marks=pytest.mark.reads("design-script-pages.md",
        "birds-spec-carrying-links")),
    pytest.param("birds-spec-carrying-links", "birds-spec-carrying-links-and-a-crane", "0 repeated, 0 lost, 1 new",
     ["new        A crane flies over.\n           in specs/birds.md"], marks=[pytest.mark.reads("design-script-pages-changed.md",
         "birds-spec-carrying-links-and-a-crane"), pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")]),
    pytest.param("birds-spec-carrying-links", "birds-spec-carrying-links-its-egret-at-dusk", "0 repeated, 1 lost, 2 new",
     ["lost       The egret wades the shallows at first light, far from the reeds of `specs/birds.md § The Heron`."],
         marks=[pytest.mark.reads("design-script-pages-changed.md", "birds-spec-carrying-links-its-egret-at-dusk"),
         pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")]),
])
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_refactor_and_refine_shows_each_line_repeated_lost_and_new(fixtures, work, monkeypatch, capsys, then, now, counted, lines, kept_by):
    root = project(work, fixtures, {then: "specs/birds.md", "ferry-design-applying": DESIGN})
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    if now:
        project(work, fixtures, {now: "specs/birds.md"})
    baseline = "HEAD" if kept_by == "commit" else dd.before(root).name
    tree = None if kept_by == "commit" else dd.before(root).tree
    monkeypatch.chdir(root)
    assert dd.show_cycle_line_changes(baseline, tree=tree) == 0
    out = capsys.readouterr().out
    assert "== show-cycle-line-changes since " + baseline in out and counted in out
    assert all(line in out for line in lines) and "](/specs/birds.md" not in out


@pytest.mark.action("--show-cycle-line-changes")
@pytest.mark.reports
@pytest.mark.parametrize("versioned, baseline, said", [
    (True, "no-such-commit", "no such commit: no-such-commit"),
    (False, "HEAD", "run it from the repository's root"),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_refactor_and_refine_refuses_what_it_cannot_read(fixtures, work, monkeypatch, capsys, versioned, baseline, said):
    root = project(work, fixtures, GUIDE)
    if versioned:
        committed(root)
    assert acted(monkeypatch, root, dd.show_cycle_line_changes, baseline) == 2
    assert said in capsys.readouterr().err


@pytest.mark.action("--show-cycle-line-changes")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages.md", "birds-spec")
@pytest.mark.reads("design-script-pages-changed.md", "birds-spec-repeating-the-heron")
def test_a_cycle_with_no_last_commit_is_read_against_its_copy(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"birds-spec": "specs/birds.md", "ferry-design-applying": DESIGN})
    dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    project(work, fixtures, {"birds-spec-repeating-the-heron": "specs/birds.md"})
    moves = root / "moves.json"
    moves.write_text('[["specs/birds.md § The Heron", "specs/birds.md § The Heron"]]', encoding="utf-8")
    assert acted(monkeypatch, root, design_evidence.cycle_reading, [DESIGN, str(moves)]) == 0
    out = capsys.readouterr().out
    assert "since the copy kept as the design first applied" in out and "1 repeated, 1 lost, 1 new" in out
    assert "Baseline source specs/birds.md § The Heron" in out


@pytest.mark.action("--show-cycle-line-changes")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("versioned, said", [(True, "expected one full Cycle baseline"), (False, "nothing kept the files before")])
def test_a_cycle_with_no_baseline_is_refused(fixtures, work, monkeypatch, capsys, versioned, said):
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying": DESIGN})
    if versioned:
        committed(root)
    assert acted(monkeypatch, root, design_evidence.cycle_reading, [DESIGN]) == 2
    assert said in capsys.readouterr().err


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_link_a_citation_lacks_is_written(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "1 files changed" in capsys.readouterr().out
    assert "[`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry)" in (root / "docs/notes.md").read_text(encoding="utf-8")


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_without_version_control_a_citation_of_a_working_file_is_given_no_link(fixtures, work, monkeypatch):
    working = ".ai/plans/briefs/guide.md"
    root = project(work, fixtures, {"island-guide": working})
    notes = fixtures["notes-citing-the-ferry"].replace("docs/guide.md", working)
    assert working in notes
    (root / "notes.md").write_text(notes, encoding="utf-8", newline="\n")
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert (root / "notes.md").read_text(encoding="utf-8") == notes


def linking_under_version_control(work, fixtures, *tracked):
    """-> the root of a project under version control whose notes refer to the ferry with no link, the files given
    tracked."""
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry": "docs/notes.md"})
    git(root, "init", "-q")
    for path in tracked:
        git(root, "add", path)
    return root


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.parametrize("tracked", [[], ["docs/notes.md"]], ids=["host-untracked", "host-tracked"])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_citation_of_an_untracked_target_is_given_no_link(fixtures, work, monkeypatch, tracked):
    root = linking_under_version_control(work, fixtures, *tracked)
    before = (root / "docs/notes.md").read_bytes()
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert (root / "docs/notes.md").read_bytes() == before


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.parametrize("tracked", [["docs/guide.md"], ["docs/notes.md", "docs/guide.md"]], ids=["host-untracked", "host-tracked"])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_citation_of_a_tracked_target_is_given_its_link(fixtures, work, monkeypatch, tracked):
    root = linking_under_version_control(work, fixtures, *tracked)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "[`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry)" in (root / "docs/notes.md").read_text(encoding="utf-8")


PILOT, SIGNALS = ".ai/skills/pilot/references/guide.md", "specs/methodology/pilotage/signals.md"


def citing_two_directories(work, fixtures):
    """-> the root of a project whose committed notes refer to two directories, the file each holds untracked."""
    root = committed(project(work, fixtures, {"notes-citing-the-pilot-skill": "docs/notes.md"}))
    project(work, fixtures, {"island-guide": PILOT})
    project(work, fixtures, {"island-guide": SIGNALS})
    return root


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-pilot-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_citation_of_a_directory_holding_no_tracked_file_is_given_no_link(fixtures, work, monkeypatch):
    root = citing_two_directories(work, fixtures)
    before = (root / "docs/notes.md").read_bytes()
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert (root / "docs/notes.md").read_bytes() == before


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-pilot-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_citation_of_a_directory_holding_a_tracked_file_is_given_its_link(fixtures, work, monkeypatch):
    root = citing_two_directories(work, fixtures)
    git(root, "add", PILOT, SIGNALS)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    linked = (root / "docs/notes.md").read_text(encoding="utf-8")
    assert "[`.ai/skills/pilot/`](/.ai/skills/pilot)" in linked and "[`specs/methodology/`](/specs/methodology)" in linked
    assert "include `specs/methodology/pilotage/`." in linked


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "notes-citing-the-ferry-by-its-link")
def test_current_links_are_left(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry-by-its-link": "docs/notes.md"})
    before = held(root)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "0 files changed" in capsys.readouterr().out and held(root) == before


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table", "guide-giving-the-first-ferry")
def test_a_self_review_checks_the_constructs_of_each_changed_file_the_steps_do_not_name(fixtures, work, monkeypatch):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying": DESIGN}))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "guide-holding-the-hours-table": "docs/hours.md"})
    monkeypatch.chdir(root)
    output = dd.self_review_output(root, root / DESIGN, spec_text.read(root / DESIGN))
    assert [line for line in output.split("\n") if line.startswith("$ --check-constructs")] == ["$ --check-constructs docs/hours.md"]


@pytest.mark.action("--check-constructs")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
def test_construct_in_its_form_passes(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-the-hours-table": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 0
    assert "== check-constructs docs/guide.md" in capsys.readouterr().out


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-a-table-of-no-hit-policy-given")
def test_construct_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-a-table-of-no-hit-policy-given": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 1
    out = capsys.readouterr().out
    assert "a Hit Policy that is none of DMN's: Whenever" in out and "1 finding" in out


@pytest.mark.action("--check-constructs")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-crossings-collected-with-a-why")
def test_a_table_of_another_hit_policy_stating_its_why_passes_on_its_own(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-crossings-collected-with-a-why": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 0


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-crossings-collected-without-a-why")
def test_a_table_of_another_hit_policy_with_no_why_is_reported_on_its_own(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-crossings-collected-without-a-why": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 1
    out = capsys.readouterr().out
    assert "a Collect table with no Why field" in out and "1 finding" in out


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_design_document_is_refused_by_the_construct_checks(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "ferry-design-drafted": DESIGN})
    assert acted(monkeypatch, root, dd.check_constructs, DESIGN) == 2
    assert "no file in scope; a design's Drafts are checked by --check-design" in capsys.readouterr().err


@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide", "index-of-the-harbor-fees", "harbor-nightly-fees")
@pytest.mark.parametrize("options, expected", [
    ({}, {"specs/fees/ -> specs/fees/nightly.md"}),
    ({"applied_review": True}, {"specs/fees/ -> specs/fees/index.md", "specs/fees/ -> specs/fees/nightly.md"}),
])
def test_placement_adds_the_index_for_applied_reviews(work, fixtures, options, expected):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "index-of-the-harbor-fees": "specs/fees/index.md",
                                    "harbor-nightly-fees": "specs/fees/nightly.md"})
    assert search.placement_reading_units(root, {"specs/fees/nightly.md"}, **options) == expected


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes("--prepare-assignment", "applied-assignment-owes-its-units")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("audit-run.md", "tide-placement-check", "tide-station-stack")
@pytest.mark.parametrize("restore", [False, True], ids=["removed", "restored"])
def test_placement_follows_file_presence_since_the_last_review(work, fixtures, monkeypatch, restore):
    import json
    path = STACK + ".md"
    root = committed(project(work, fixtures, {"ferry-design-applying": DESIGN, "tide-station-stack": path,
                                            "tide-placement-check": spec_text.READING_CHECKS}))
    report = root / REPORTS / "self-review/1.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    (root / path).unlink()
    assert acted(monkeypatch, root, dd.prepare_assignment, [report]) == 0
    if restore:
        design = root / DESIGN
        text = design.read_text(encoding="utf-8")
        prior = dd.stamped_digests(root, design, text, dd.log_entries(text), report)
        monkeypatch.setattr(design_documents_stamped_digests, "stamped_units_of", lambda _: prior)
        monkeypatch.setattr(design_documents_stamped_digests, "applied_self_reviews", lambda *_: [(0, report)])
        project(work, fixtures, {"tide-station-stack": path})
        second = report.with_name("2.md")
        assert acted(monkeypatch, root, dd.prepare_assignment, [second]) == 0
        report = second
    inventory = json.loads(report.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert inventory["judgments"]["Placement"] == ["specs/application/technical/ -> " + path]


@pytest.mark.reads("search-corpus-code.md", "ledger-python")
def test_code_assignment_preserves_each_annotation_target(work, fixtures):
    import search
    path = "src/ledger.py"
    root = project(work, fixtures, {"ledger-python": path})
    units = search.code_reading_units(root, {path}, full_run=False)
    targets = {unit.split(" -> ")[1] for unit in units["Annotations"] if " -> " in unit}
    assert targets == {"specs/target.md § Target", "specs/target.md § Target § Child"}


@pytest.mark.reads("audit-technical-specs.md", "moorings-naming-two-technical-files", "berth-ledger", "chain-survey")
def test_counterpart_assignment_includes_an_unpaired_technical_file(work, fixtures):
    import search
    product = "specs/application/product/moorings.md"
    tech = "specs/application/technical/"
    root = project(work, fixtures, {"moorings-naming-two-technical-files": product,
                                    "berth-ledger": tech + "berth-ledger.md", "chain-survey": tech + "unpaired.md"})
    pairs = search.counterpart_reading_units(root, {product, tech + "unpaired.md"})
    assert tech + "unpaired.md" in pairs
    assert product + " -> " + tech + "berth-ledger.md" in pairs


@pytest.mark.reads("audit-case-evidence.md", "crossing-classes-with-the-same-method-name")
def test_collected_methods_with_the_same_name_keep_their_own_checks(work, fixtures, request):
    import importlib.util
    from types import SimpleNamespace

    source = work / "crossings.py"
    source.write_text(fixtures["crossing-classes-with-the-same-method-name"], encoding="utf-8")
    spec = importlib.util.spec_from_file_location("crossings", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    hooks = request.config.pluginmanager.get_plugin(str(Path(__file__).resolve().parents[2] / "conftest.py"))
    session = SimpleNamespace(stash={})
    for owner, expected in [(module.TestArrival, "arrival-time"), (module.TestDeparture, "departure-time")]:
        item = SimpleNamespace(obj=owner.test_time, path=source, name="test_time", originalname="test_time", session=session)
        assert hooks.script_checks(item) == [expected]


def test_unsupported_pytest_cannot_assign_runner_identities(work, monkeypatch):
    import importlib.metadata
    monkeypatch.setattr(importlib.metadata, "version", lambda name: "8.4.0")
    cases, comparisons, issue = dd.collected_script_cases(work, work / "audit.md")
    assert not cases and not comparisons
    assert "cannot establish runner identities: found pytest 8.4.0" in issue


@pytest.mark.reads("audit-case-evidence.md", "ferry-case-reporting-one-of-two-cited-checks")
def test_assignment_credits_the_check_and_action_demonstrated_by_the_individual_parameter(fixtures, work, monkeypatch):
    import json
    rows = json.loads(fixtures["ferry-case-reporting-one-of-two-cited-checks"])
    monkeypatch.setattr(design_documents_test_runtime, "collect_test_links", lambda root, run: (rows, None))
    cases, _, issue = dd.collected_script_cases(work, work / "audit.md")
    assert issue is None
    assert cases == {"scripts.ferry.test_times::test_time[arrival]": {
        "arrival-time", "tests/spec-of-record/scripts/ferry/test_times.py --check-time"}}


@pytest.mark.reads("search-restated-sentence.md", "stocktake-rule-and-counts", "warehouse-notes")
def test_rule_comparisons_remain_due_across_separately_assigned_files(work, fixtures):
    import search
    files = {"stocktake-rule-and-counts": "stocktake.md", "warehouse-notes": "notes.md"}
    for key, path in files.items():
        (work / path).write_text(fixtures[key], encoding="utf-8")
    required = search.rule_comparison_units(work, set(files.values()))
    omitted = required - set(files.values())
    for key, path in files.items():
        phrase = "A count once entered" if key == "stocktake-rule-and-counts" else "Whatever figure has gone"
        line = next(n for n, text in enumerate(fixtures[key].splitlines(), 1) if phrase in text)
        assert any(unit.startswith(f"{path}:{line}-{line} -> rule statements across the scope") for unit in omitted)


# a project whose design applies to its guide: the Finished style reading table, the guide and a second
# documentation file, the design given by the fixture holding its audit entries
LIMITS = "specs/methodology/design-workflow/audit-assignment.md"
TARGETED = {"ferry-targeted-catalog": spec_text.READING_CHECKS, "ferry-guide-two-crossings": "docs/guide.md",
            "ferry-notes": "docs/notes.md", "tide-limits": LIMITS}
TARGETED_READS = ("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings",
                  "ferry-guide-morning-changed", "ferry-guide-both-changed", "ferry-notes", "targeted-run-triage")
LIMITS_READ = pytest.mark.reads("audit-run.md", "tide-limits")


def targeted_project(work, fixtures, design):
    """-> the root of the targeted project, its design the fixture `design` names, committed."""
    return committed(project(work, fixtures, dict(TARGETED, **{design: DESIGN})))


def targeted_run(root, fixtures, n, base, complete=True):
    """Run a targeted audit of the specs reading the change since `base` to its end, every judgment answered or all
    but one, and place the triage of the design's audit-specs-n entry naming it -> the run's own record."""
    record = reader_run(root, ".ai/tmp/audit-specs/run-%d.md" % n, base, left=0 if complete else 1)
    place_historical_triage(root, fixtures, n)
    return record


def place_historical_triage(root, fixtures, n):
    triage = root / (".ai/tmp/design-specs/%s/reports/audit-specs/%d.md" % (NAME, n))
    triage.parent.mkdir(parents=True, exist_ok=True)
    triage.write_text(fixtures["targeted-run-triage"].replace("-N", "-%d" % n), encoding="utf-8")


def changed_guide(root, fixtures, key):
    (root / "docs/guide.md").write_text(fixtures[key], encoding="utf-8", newline="\n")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-targeted-and-exhaustive-audit-runs")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes", "targeted-run-triage")
@LIMITS_READ
def test_commit_rests_on_the_answers_a_targeted_audit_gave(fixtures, work, monkeypatch, capsys):
    # the targeted run answered every judgment the change raises, so an earlier exhaustive audit beside it whose run no report holds
    # leaves nothing owed
    root = targeted_project(work, fixtures, "ferry-design-applying-its-targeted-and-exhaustive-audit-runs")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    targeted_run(root, fixtures, 1, dd.last_commit(root))
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-two-targeted-audit-runs")
@pytest.mark.reads(*TARGETED_READS)
@LIMITS_READ
def test_the_answers_of_two_targeted_runs_of_the_whole_change_account_for_it_at_the_commit(fixtures, work, monkeypatch, capsys):
    # each targeted run reads the design's whole change since the last commit, so no run's change joins another's:
    # the answers both runs were given stand for the commit's own list
    root = targeted_project(work, fixtures, "ferry-design-applying-its-two-targeted-audit-runs")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    targeted_run(root, fixtures, 1, dd.last_commit(root))
    changed_guide(root, fixtures, "ferry-guide-both-changed")
    targeted_run(root, fixtures, 2, dd.last_commit(root))
    before = held(root)
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    kept = ".ai/tmp/design-specs/%s/audit-specs/commit-list.assignment.json" % NAME  # the gate's own list of the change
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out
    assert {p: d for p, d in held(root).items() if p != kept} == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-two-targeted-audit-runs")
@pytest.mark.reads(*TARGETED_READS)
@LIMITS_READ
@pytest.mark.parametrize("complete, since, said", [
    pytest.param(False, {}, "no good answer as the files stand: ", id="runs-leaving-a-judgment-unanswered"),
    pytest.param(True, {"ferry-notes-revised": "docs/notes.md"}, "no good answer as the files stand: Finished style | docs/notes.md",
                 id="files-changed-after-the-last-run", marks=pytest.mark.reads("audit-targeted-assignment.md", "ferry-notes-revised")),
])
def test_a_judgment_of_the_change_no_answer_accounts_for_is_refused(fixtures, work, monkeypatch, capsys, complete, since, said):
    root = targeted_project(work, fixtures, "ferry-design-applying-its-two-targeted-audit-runs")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    targeted_run(root, fixtures, 1, dd.last_commit(root), complete=complete)
    changed_guide(root, fixtures, "ferry-guide-both-changed")
    targeted_run(root, fixtures, 2, dd.last_commit(root), complete=complete)
    project(work, fixtures, since)
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    assert "the specs audit, .ai/skills/audit-specs/: " + said in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-exhaustive-audit-run")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes")
@LIMITS_READ
def test_a_change_the_logs_historical_audit_left_unanswered_is_owed_by_each_judgment_it_raises(fixtures, work, monkeypatch, capsys):
    root = targeted_project(work, fixtures, "ferry-design-applying-its-exhaustive-audit-run")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    out = capsys.readouterr().out
    import json
    inventory = root / (".ai/tmp/design-specs/%s/audit-specs/commit-list.assignment.json" % NAME)
    expected = json.loads(spec_text.read(inventory))["judgments"]
    prefix = "no good answer as the files stand: "
    reported = [line.partition(prefix)[2] for line in out.splitlines() if prefix in line]
    assert expected and sorted(reported) == sorted(expected)
    assert "targeted audit neither run nor bypassed" not in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-exhaustive-audit-run")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes")
@LIMITS_READ
def test_a_historical_audit_accounts_for_the_commit_by_the_answers_it_was_given(fixtures, work, monkeypatch):
    # its answers on the text as it stands account for the change, with no targeted audit beside it
    root = targeted_project(work, fixtures, "ferry-design-applying-its-exhaustive-audit-run")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    reader_run(root, ".ai/tmp/audit-specs/full.md")
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0


def targeted_handback(work, fixtures, monkeypatch):
    root = targeted_project(work, fixtures, "ferry-design-applying")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    path = ".ai/tmp/audit-specs/ferry-guide-2026-01-01.md"
    request = [DESIGN, "audit-requested", "Audit=specs", "Audit Kind=targeted", "Audit Report=" + path,
               "Settled Sub-scopes=documentation"]
    assert acted(monkeypatch, root, dd.log_entry, request) == 0
    reader_run(root, path, dd.last_commit(root))
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == 0
    project(work, fixtures, {"audit-report-finding-nothing": TRIAGE})
    return root


@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--stamp-settled-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes")
@LIMITS_READ
def test_the_triage_of_a_targeted_run_is_stamped(fixtures, work, monkeypatch):
    root = targeted_handback(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    assert dd.report_stamp(spec_text.read(root / TRIAGE)) is not None


@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes")
@LIMITS_READ
def test_the_triage_of_a_targeted_run_is_entered(fixtures, work, monkeypatch):
    root = targeted_handback(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 0
    assert "- **Entry:** audit-triaged-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes")
@LIMITS_READ
def test_a_targeted_run_settled_by_its_triage_earns_the_specs_audit_its_credit(fixtures, work, monkeypatch):
    root = targeted_handback(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 0
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reads("design-script-pages.md", "index-row-of-the-tides-page")
@pytest.mark.parametrize("key, problem", [
    pytest.param("ferry-design-required-index-canon", "", marks=[pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-design-required-index-canon")]),
    pytest.param("ferry-design-required-index-application", "", marks=[pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-design-required-index-application")]),
    pytest.param("ferry-design-required-index-other-apply", "expected current apply", marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "ferry-design-required-index-other-apply")]),
    pytest.param("ferry-design-required-index-unknown-objective", "name an approved Objective", marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "ferry-design-required-index-unknown-objective")]),
])
def test_required_shared_index_needs_no_direct_edit_permission(work, fixtures, monkeypatch, capsys, key, problem):
    root = committed(project(work, fixtures, {key: DESIGN}))
    project(work, fixtures, {"index-row-of-the-tides-page": "specs/index.md"})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == int(bool(problem))
    assert (problem or "additional work required by an approved Objective") in capsys.readouterr().out


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-independent-outside-scope")
@pytest.mark.reads("design-script-pages.md", "index-row-of-the-tides-page")
def test_independent_authority_cannot_extend_scope(work, fixtures, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"ferry-design-independent-outside-scope": DESIGN}))
    project(work, fixtures, {"index-row-of-the-tides-page": "specs/methodology/index.md"})
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 1
    assert "direct-edit-1: invalid file or outside application-specs" in capsys.readouterr().out


@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_original_comparison_exposes_an_undeclared_sibling_on_reapplication(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying": DESIGN})
    folder = dd.design_folder(root / DESIGN)
    dd.keep_earlier(root, folder / dd.APPLYING_COPY)
    project(work, fixtures, {"walkers-notes": "docs/notes.md"})
    dd.keep_earlier(root, folder / dd.APPLYING_COPY)
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 1
    assert "docs/notes.md" in capsys.readouterr().out


@pytest.mark.action("--show-cycle-line-changes")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")
def test_move_lists_ignored_plan_callers_without_counting_their_lines(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"birds-spec-carrying-links": "specs/birds.md"}))
    (root / ".gitignore").write_text(".ai/plans/\n", encoding="utf-8")
    path = root / DESIGN
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("See the old rule `specs/birds.md § The Heron`.\n", encoding="utf-8")
    moves = [("specs/birds.md § The Heron", "specs/birds.md § The Egret")]
    monkeypatch.chdir(root)
    assert dd.show_cycle_line_changes("HEAD", moves) == 0
    out = capsys.readouterr().out
    assert "current " + DESIGN + ":1" in out
    assert "0 repeated, 0 lost, 0 new" in out

"""A fixture file as the design script reads one: no file of the listing of the operative files, so no spec a design
names in shorthand; within the bound of a canon design; and lying, for a design's audit, in the sub-scopes of the sets
of tests reading it. A project here holds a fixtures' folder of its own, with a fixture file named as the project's
guide is, guide.md, and a set of tests whose tests read it, its conftest naming the guide alone."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, design_documents as dd, held, project, spec_text

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "index-listing-one-file"),
              pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")]
FIXTURE_FILE, INDEX = "tests/spec-of-record/fixtures/guide.md", "tests/spec-of-record/fixtures/index.md"
GUIDE_SET = "tests/spec-of-record/scripts/guide"
AUDIT, RUN = REPORTS + "/audit-specs/1.md", ".ai/tmp/audit-specs/ferry-guide-2026-01-01.md"
AUDITED = [DESIGN, "audit-specs", "Model=a model", "Effort=medium", "Led To=validating", "Audit Kind=full"]
reads_the_guide_set = pytest.mark.reads("design-script-test-sets.md", "guide-set-conftest", "guide-set-tests")


def holding_a_fixture_file(work, fixtures, **placed):
    """-> the root of a project holding the guide, its registry of skills, a fixture file and the fixtures' index, with
    the further fixtures given at their paths."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", "fixture-file-of-one-line": FIXTURE_FILE, "index-listing-one-file": INDEX,
                                    "project-registry-of-one-skill": "specs/methodology/skills/registered-skills.md", **placed})


def holding_a_set_reading_it(work, fixtures, **placed):
    """-> the root of a project holding the fixture file and a set of tests whose tests read it, its conftest naming
    the guide, `docs/guide.md`, as the file a form is read from."""
    return holding_a_fixture_file(work, fixtures, **{"guide-set-conftest": GUIDE_SET + "/conftest.py",
                                                     "guide-set-tests": GUIDE_SET + "/test_guide.py"}, **placed)


@pytest.mark.parametrize("kind, listed", [
    (spec_text.OPERATIVE, ["docs/guide.md"]),
    (spec_text.FIXTURE, [FIXTURE_FILE, INDEX]),
    # a listing asked for no kind gives the operative files
    (None, ["docs/guide.md"]),
])
def test_listing_of_a_kind_gives_its_files_alone(fixtures, work, kind, listed):
    root = holding_a_fixture_file(work, fixtures)
    found = spec_text.md_files(root, kind) if kind else spec_text.md_files(root)
    assert [f.relative_to(root).as_posix() for f in found] == listed


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-citing-the-guide-in-shorthand")
def test_shorthand_names_the_one_operative_file_of_its_name(fixtures, work, monkeypatch, capsys):
    root = holding_a_fixture_file(work, fixtures, **{"ferry-design-citing-the-guide-in-shorthand": DESIGN})
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    out = capsys.readouterr().out
    assert "2 citations, 0 broken" in out and "ok        guide.md" in out and "ambiguous" not in out


@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-targeting-a-fixture-file")
def test_fixture_file_a_canon_designs_steps_name_passes(fixtures, work, monkeypatch, capsys):
    root = holding_a_fixture_file(work, fixtures, **{"canon-design-targeting-a-fixture-file": DESIGN})
    assert acted(monkeypatch, root, dd.check_scope_of_steps, DESIGN) == 0
    assert "== check-scope %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("design-script-fixture-files.md", "ferry-design-targeting-the-guide-and-a-fixture-file")
def test_fixture_file_a_documentation_designs_steps_name_is_reported(fixtures, work, monkeypatch, capsys):
    root = holding_a_fixture_file(work, fixtures, **{"ferry-design-targeting-the-guide-and-a-fixture-file": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.check_scope_of_steps, DESIGN) == 1
    assert ("a step's What names a file of canon-specs, outside the bound of a design whose Scope is documentation: "
            + FIXTURE_FILE) in capsys.readouterr().out and held(root) == before


@reads_the_guide_set
@pytest.mark.parametrize("path, sub_scopes", [
    # a fixture file lies in the sub-scopes of the sets whose tests read it, here the guide's
    (FIXTURE_FILE, ["documentation"]),
    ("docs/guide.md", ["documentation"]),
    # a file no scope names lies in no sub-scope of a run
    ("notes/harbor.txt", []),
])
def test_file_lies_in_the_sub_scopes_the_tree_gives_it_for_a_run(fixtures, work, path, sub_scopes):
    tree = spec_text.scope_tree(holding_a_set_reading_it(work, fixtures))
    assert tree.sub_scopes_of(path) == sub_scopes and tree.problems == []


def test_fixture_file_no_set_reads_lies_in_no_sub_scope(fixtures, work):
    assert spec_text.scope_tree(holding_a_fixture_file(work, fixtures)).sub_scopes_of(FIXTURE_FILE) == []


def test_fixture_file_is_named_by_the_canon_s_specs(fixtures, work):
    tree = spec_text.scope_tree(holding_a_fixture_file(work, fixtures))
    assert tree.scope_naming(FIXTURE_FILE) == "canon-specs" and tree.read_by(FIXTURE_FILE) == {"fixture-files"}


def audited(work, fixtures, monkeypatch):
    """-> the root of a project holding a set of tests reading the fixture file, a canon design applying to the
    fixture file alone and its audit's report, stamped, beside the audit run's report it reads."""
    root = holding_a_set_reading_it(work, fixtures, **{"canon-design-applying-to-a-fixture-file": DESIGN, "audit-report-finding-nothing": AUDIT,
                                                     "audit-run-noticing-nothing": RUN})
    assert acted(monkeypatch, root, dd.stamp_settled_report, AUDIT) == 0
    return root


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@reads_the_guide_set
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-applying-to-a-fixture-file")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
def test_audit_entry_dropping_the_sub_scope_a_changed_fixture_file_lies_in_is_refused(fixtures, work, monkeypatch, capsys):
    root = audited(work, fixtures, monkeypatch)
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, AUDITED + ["Settled Sub-scopes=skills"]) == 1
    out = capsys.readouterr().out
    assert ("the audit-specs entry's Settled Sub-scopes drop documentation, each one of the design's sub-scopes, which its "
            "audit requires") in out and held(root) == before


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@reads_the_guide_set
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-applying-to-a-fixture-file")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
def test_audit_entry_keeping_the_sub_scope_a_changed_fixture_file_lies_in_is_appended(fixtures, work, monkeypatch, capsys):
    root = audited(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, AUDITED + ["Settled Sub-scopes=documentation"]) == 0
    assert "**Settled Sub-scopes:** documentation" in capsys.readouterr().out


@reads_the_guide_set
@pytest.mark.action("--show-audit-choice")
@pytest.mark.passes
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-targeting-a-fixture-file")
def test_audit_choice_shows_the_sub_scopes_a_fixture_file_a_step_names_lies_in(fixtures, work, monkeypatch, capsys):
    root = holding_a_set_reading_it(work, fixtures, **{"canon-design-targeting-a-fixture-file": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    assert ("Full audit, beside it:\nChanged:\n- documentation: 1 file\nRequired: documentation\nOptions:\n"
            "- A. Required only (Default)\n") in capsys.readouterr().out and held(root) == before


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@reads_the_guide_set
@pytest.mark.action("--show-audit-choice")
@pytest.mark.reports
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-targeting-a-fixture-file")
def test_settled_choice_leaving_out_a_required_sub_scope_is_refused(fixtures, work, monkeypatch, capsys):
    root = holding_a_set_reading_it(work, fixtures, **{"canon-design-targeting-a-fixture-file": DESIGN})
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN, "skills"]) == 1
    assert "the settled sub-scopes leave out documentation, which the design's audit requires" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@reads_the_guide_set
@pytest.mark.action("--show-audit-choice")
@pytest.mark.passes
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-targeting-a-fixture-file")
def test_settled_choice_holding_each_required_sub_scope_passes(fixtures, work, monkeypatch, capsys):
    root = holding_a_set_reading_it(work, fixtures, **{"canon-design-targeting-a-fixture-file": DESIGN})
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN, "documentation", "skills"]) == 0
    assert "== show-audit-choice %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.action("--show-audit-choice")
@pytest.mark.reports
@pytest.mark.reads("design-script-fixture-files.md", "canon-design-targeting-a-fixture-file")
def test_settled_choice_naming_no_sub_scope_of_a_run_is_a_usage_error(fixtures, work, monkeypatch, capsys):
    root = holding_a_fixture_file(work, fixtures, **{"canon-design-targeting-a-fixture-file": DESIGN})
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN, "code"]) == 2
    assert "--show-audit-choice takes sub-scopes a full audit run of the specs is given" in capsys.readouterr().err

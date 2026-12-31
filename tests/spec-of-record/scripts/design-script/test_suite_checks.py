"""The checks made with a run of the tests, each held by calling its unit: what a script's tests hold, read from
what the runner gives of each test, the script's actions read from its file and its check units by their annotations,
a section its table entry enforces among them; and the tests' folder as a whole. And --show-test-coverage, which
shows what the first check finds of every script and runs no test."""
import re

import pytest

from design_script_set import (GUIDE_SET, TEST_FOLDER, TEST_FIXTURES, TEST_RUN, acted, design_documents as dd, held, make_test_set,
                               project, spec_text)
import record_types

BREAD = ".ai/skills/bake-bread/scripts/"
SHAPING = "specs/methodology/loaves.md § Shaping"
PROVED = "loaf-proved-an-hour"
# the bakery's project: a skill registered, its table of checks enforcing the section Shaping, its entry script stating
# --show-guide, a unit of its code citing the Script Check record its specs hold and that section, and the specs
BAKERY = {"registry-of-one-skill": "specs/methodology/skills/registered-skills.md", "index-of-the-bakery-specs": "specs/index.md",
          "loaves-spec-of-a-script-check": "specs/loaves.md", "bread-skill-of-a-table-of-checks": ".ai/skills/bake-bread/SKILL.md",
          "guide-script": BREAD + "bake-bread.py", "bread-script-annotated-in-form": BREAD + "proving.py"}
BAKERY_READS = [pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill"),
                pytest.mark.reads("audit-script-checks-carried-out.md", "index-of-the-bakery-specs"),
                pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check", "bread-script-annotated-in-form"),
                pytest.mark.reads("design-script-test-coverage.md", "bread-skill-of-a-table-of-checks"),
                pytest.mark.reads("design-script-test-sets.md", "guide-script")]
BREAD_SET = {"script": "bread", "folder": TEST_FOLDER + "/scripts/bread", "files": (BREAD,), "actions_in": BREAD + "bake-bread.py"}


def row(test, actions=("--show-guide",), checks=(), ways=("passes",), named=(), reads=(), folder=TEST_FOLDER + "/scripts/bread"):
    """-> what the runner gives of one test of a set: its name and file, the actions and checks it names, each way its
    markers give, holding the names given, and the fixtures it reads."""
    return {"test": "scripts/%s/test_x.py::%s" % (folder.rsplit("/", 1)[1], test), "file": folder + "/test_x.py", "actions": list(actions),
            "script_checks": list(checks), "ways": {way: list(named) for way in ways}, "reads": [list(r) for r in reads]}


def bakery(work, fixtures):
    return project(work, fixtures, BAKERY)


EACH_HELD = [row("test_bakes", checks=(PROVED, SHAPING)), row("test_burns", checks=(PROVED, SHAPING), ways=("reports",))]


def with_bakery(test):
    for mark in reversed(BAKERY_READS):
        test = mark(test)
    return test


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@with_bakery
def test_script_whose_every_action_check_and_section_a_test_holds_both_ways_passes(fixtures, work):
    root = bakery(work, fixtures)
    assert dd.coverage_problems(root, BREAD_SET, EACH_HELD, dd.script_check_records(root)) == []


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("rows, said", [
    ([row("test_bakes"), row("test_burns", ways=("reports",))],
     ["the Script Check %s of bread is held by no test where it passes" % PROVED, "the Script Check %s of bread is held by no test where it reports" % PROVED,
      "the section %s of bread is held by no test where it passes" % SHAPING, "the section %s of bread is held by no test where it reports" % SHAPING]),
    ([row("test_bakes", checks=(PROVED, SHAPING))],
     ["the action --show-guide of bread is held by no test where it reports", "the Script Check %s of bread is held by no test where it reports" % PROVED,
      "the section %s of bread is held by no test where it reports" % SHAPING]),
    ([row("test_bakes", checks=(PROVED, SHAPING), named=("--show-harbor",))] + EACH_HELD[1:],
     ["the action --show-guide of bread is held by no test where it passes", "the Script Check %s of bread is held by no test where it passes" % PROVED,
      "the section %s of bread is held by no test where it passes" % SHAPING]),
    (EACH_HELD + [row("test_moors", actions=("--show-harbor",))], ["scripts/bread/test_x.py::test_moors names the action --show-harbor, which its script does not state"]),
    (EACH_HELD + [row("test_moors", checks=("specs/harbor.md § Moorings",))],
     ["scripts/bread/test_x.py::test_moors cites the section specs/harbor.md § Moorings, which no check unit of its script cites"]),
    (EACH_HELD + [row("test_moors", checks=("boat-moored",))], ["scripts/bread/test_x.py::test_moors cites the Script Check boat-moored, which its script does not carry out"]),
])
@with_bakery
def test_name_no_test_holds_both_ways_or_a_test_names_beyond_its_script_is_reported(fixtures, work, rows, said):
    root = bakery(work, fixtures)
    assert dd.coverage_problems(root, BREAD_SET, rows, dd.script_check_records(root)) == [(dd.TEST_HELD_RULE, s) for s in said]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("rows, said", [
    pytest.param(EACH_HELD, [], marks=pytest.mark.passes),
    pytest.param(EACH_HELD[:1], ["the action --show-guide of bread is held by no test where it reports",
                                 "the Script Check %s of bread is held by no test where it reports" % PROVED,
                                 "the section %s of bread is held by no test where it reports" % SHAPING], marks=pytest.mark.reports),
])
@pytest.mark.reads("audit-canon-spec-annotations.md", "bread-script-annotated-in-form", "loaves-spec-of-a-script-check")
@pytest.mark.reads("audit-script-checks-carried-out.md", "index-of-the-bakery-specs")
@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("design-script-test-coverage.md", "bread-skill-of-a-table-of-checks", "bread-skill-enforcing-a-keyed-part")
@pytest.mark.reads("design-script-test-sets.md", "guide-script")
def test_section_of_a_keyed_part_a_table_enforces_is_held_by_tests_citing_the_section(fixtures, work, rows, said):
    root = project(work, fixtures, dict(BAKERY, **{"bread-skill-enforcing-a-keyed-part": ".ai/skills/bake-bread/SKILL.md"}))
    assert dd.coverage_problems(root, BREAD_SET, rows, dd.script_check_records(root)) == [(dd.TEST_HELD_RULE, s) for s in said]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("audit-canon-spec-annotations.md", "bread-script-annotated-in-form", "loaves-spec-of-a-script-check")
@pytest.mark.reads("audit-script-checks-carried-out.md", "index-of-the-bakery-specs")
@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("design-script-test-coverage.md", "bread-skill-of-a-table-of-checks")
@pytest.mark.reads("design-script-test-runs.md", "guide-script-stating-its-actions-under-another-name")
@pytest.mark.reads("design-script-test-sets.md", "guide-script")
def test_script_stating_no_actions_in_the_form_is_reported(fixtures, work):
    root = project(work, fixtures, dict(BAKERY, **{"guide-script-stating-its-actions-under-another-name": BREAD + "bake-bread.py"}))
    [(rule, said)] = dd.coverage_problems(root, BREAD_SET, EACH_HELD, dd.script_check_records(root))
    assert rule == dd.TEST_HELD_RULE and said.startswith("%s/scripts/bread/conftest.py names no file stating its script's actions under ACTIONS_IN, "
                                                         "or the file it names, %sbake-bread.py, holds no tuple named FLAGS" % (TEST_FOLDER, BREAD))


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("names, rows, unheld", [
    pytest.param(["--show-guide"], [row("a"), row("b", ways=("reports",))], [], marks=pytest.mark.passes),
    pytest.param(["--show-guide"], [row("a", ways=("passes", "reports"))], [], marks=pytest.mark.passes),
    pytest.param(["--show-guide", PROVED], [row("a", checks=(PROVED,), ways=("passes", "reports"), named=(PROVED,))],
                 [("--show-guide", "passes"), ("--show-guide", "reports")], marks=pytest.mark.reports),
    pytest.param(["--show-guide"], [row("a", actions=())], [("--show-guide", "passes"), ("--show-guide", "reports")], marks=pytest.mark.reports),
])
def test_name_is_held_each_way_a_test_naming_it_holds_it(names, rows, unheld):
    assert dd.held_both_ways(names, rows) == unheld


@pytest.mark.parametrize("script, actions", [
    pytest.param("guide-script", ["--show-guide"], marks=pytest.mark.reads("design-script-test-sets.md", "guide-script")),
    pytest.param("guide-script-stating-two-actions", ["--show-guide", "--check-guide"], marks=pytest.mark.reads("design-script-test-runs.md",
        "guide-script-stating-two-actions")),
    pytest.param("guide-script-stating-its-actions-under-another-name", None, marks=pytest.mark.reads("design-script-test-runs.md",
        "guide-script-stating-its-actions-under-another-name")),
    pytest.param("tests-file-of-no-python", None, marks=pytest.mark.reads("design-script-test-runs.md", "tests-file-of-no-python")),
    (None, None),
])
def test_actions_are_read_from_the_tuple_its_script_states_them_in(fixtures, work, script, actions):
    root = project(work, fixtures, {script: "tools/guide.py"} if script else {})
    assert dd.stated_actions(root, "tools/guide.py") == actions


@pytest.mark.parametrize("left_out, files, enforced", [
    pytest.param((), (BREAD,), {SHAPING}, marks=pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")),
    pytest.param((), ("tools/guide.py",), set(), marks=pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")),
    (("registry-of-one-skill",), (BREAD,), set()),
])
@pytest.mark.reads("audit-canon-spec-annotations.md", "bread-script-annotated-in-form", "loaves-spec-of-a-script-check")
@pytest.mark.reads("audit-script-checks-carried-out.md", "index-of-the-bakery-specs")
@pytest.mark.reads("design-script-test-coverage.md", "bread-skill-of-a-table-of-checks")
@pytest.mark.reads("design-script-test-sets.md", "guide-script")
def test_sections_a_table_enforces_are_read_of_each_registered_skill_whose_entry_script_is_the_scripts(fixtures, work, left_out, files, enforced):
    root = project(work, fixtures, {key: path for key, path in BAKERY.items() if key not in left_out})
    assert dd.table_enforced(root, files) == enforced


@pytest.mark.reads("audit-whole-project.md", "project-registry-of-three-skills", "project-code-checks", "project-audit-checks")
@pytest.mark.parametrize("owner, expected", [
    ("audit-specs", "specs/methodology/audit-script-checks.md § Audit Script Checks § Workflow"),
    ("audit-spec-implementation", "specs/methodology/glossary/glossary.md § Glossary"),
])
def test_methodology_tables_supply_only_the_owning_scripts_checks(fixtures, work, owner, expected):
    root = project(work, fixtures, {
        "project-registry-of-three-skills": "specs/methodology/skills/registered-skills.md",
        "project-audit-checks": "specs/methodology/audit-script-checks.md",
        "project-code-checks": "specs/methodology/code-reading-checks.md",
    })
    assert dd.table_enforced(root, [f".ai/skills/{owner}/scripts/{owner}.py"]) == {expected}


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-three-skills")
@pytest.mark.reads("design-script-test-sets.md", "guide-script")
def test_missing_audit_table_reports_even_when_the_script_action_is_covered(fixtures, work):
    entry = ".ai/skills/audit-specs/scripts/audit-specs.py"
    root = project(work, fixtures, {
        "project-registry-of-three-skills": "specs/methodology/skills/registered-skills.md",
        "guide-script": entry,
    })
    suite = {**BREAD_SET, "files": [entry], "actions_in": entry}
    tests = [row("pass", ways=("passes",)), row("report", ways=("reports",))]
    problems = dd.coverage_problems(root, suite, tests, {})
    assert (dd.TEST_HELD_RULE, "specs/methodology/audit-script-checks.md has no populated Audit Script Checks table") in problems


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("enforced, units", [
    ({SHAPING}, {PROVED: (BREAD + "proving.py", 4), SHAPING: (BREAD + "proving.py", 4)}),
    (set(), {PROVED: (BREAD + "proving.py", 4)}),
])
@with_bakery
def test_check_units_are_read_by_the_place_their_annotations_cite(fixtures, work, enforced, units):
    assert dd.check_units(bakery(work, fixtures), (BREAD,), enforced) == units


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "python-citation-example")
def test_a_string_does_not_supply_a_check_unit(fixtures, work):
    path = BREAD + "bread.py"
    root = project(work, fixtures, {"python-citation-example": path})
    real = "specs/methodology/loaves.md § Proving"
    quoted = "specs/methodology/cakes.md § Frosting"
    assert dd.check_units(root, (BREAD,), {real, quoted}) == {real: (path, 6)}


@pytest.mark.parametrize("files, carried", [((BREAD,), [PROVED]), (("tools/guide.py",), [])])
@with_bakery
def test_script_carries_out_each_script_check_whose_record_names_a_skill_whose_scripts_are_its(fixtures, work, files, carried):
    records = dd.script_check_records(bakery(work, fixtures))
    assert records == {PROVED: {"bake-bread"}} and dd.held_by_script(files, records) == carried


@pytest.mark.reads("audit-script-checks-carried-out.md", "index-of-the-bakery-specs")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-showing-a-check-in-a-nested-fence")
def test_a_check_record_shown_in_a_nested_fence_is_no_record(fixtures, work):
    root = project(work, fixtures, {"index-of-the-bakery-specs": "specs/index.md",
                                    "loaves-spec-showing-a-check-in-a-nested-fence": "specs/loaves.md"})
    assert dd.script_check_records(root) == {PROVED: {"bake-bread"}}


@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-citing-a-script-check")
def test_runner_reads_the_checks_a_test_cites_from_the_annotations_above_it(fixtures):
    cited = spec_text.test_annotations(fixtures["guide-set-tests-citing-a-script-check"])
    assert cited == {"test_the_quay_is_named": ["specs/methodology/loaves.md § Proving", "specs/methodology/loaves.md § Proving § Script Checks [Name: %s]" % PROVED]}
    assert [spec_text.check_named(c) for c in cited["test_the_quay_is_named"]] == ["specs/methodology/loaves.md § Proving", PROVED]


QUAY_READ = [row("test_the_quay_is_named", reads=(("guide.md", "quay-line"),), folder=GUIDE_SET)]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]
# @canon-spec: specs/methodology/rule-checks/citing-from-code.md § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_tests_folder_in_order_passes(fixtures, work):
    assert dd.tests_folder_problems(make_test_set(work, fixtures), QUAY_READ) == []


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
def test_a_declared_fixture_is_missing_when_the_folder_is_absent(work):
    found = dd.tests_folder_problems(work, QUAY_READ)
    assert found == [(dd.TEST_CHECKS % "each-fixture-read-by-a-test",
                      "scripts/guide/test_x.py::test_the_quay_is_named names the fixture quay-line of guide.md, which does not stand")]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]
@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("placed, left_out, rows, record, evidence", [
    pytest.param({"notes-citing-nothing": GUIDE_SET + "/AGENTS.md"}, (), QUAY_READ, "no-instructions-file-under-the-tests",
     (GUIDE_SET + "/AGENTS.md",), marks=[pytest.mark.reports("--check-tests", "no-instructions-file-under-the-tests"),
         pytest.mark.reads("design-script-test-sets.md",
         "fixture-file-of-one-line", "index-listing-one-file"), pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")]),
    pytest.param({"notes-citing-nothing": TEST_FIXTURES + "/notes/agents.md"}, (), QUAY_READ, "no-instructions-file-under-the-tests",
     (TEST_FIXTURES + "/notes/agents.md",), marks=[pytest.mark.reports("--check-tests", "no-instructions-file-under-the-tests"),
         pytest.mark.reads("design-script-test-sets.md",
         "fixture-file-of-one-line", "index-listing-one-file"), pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")]),
    pytest.param({"fixture-file-of-two-fixtures": TEST_FIXTURES + "/harbor.md"}, (), QUAY_READ, "fixtures-index-lists-its-folder",
     (TEST_FIXTURES + "/index.md", "harbor.md"),
         marks=[pytest.mark.reports("--check-tests", "fixtures-index-lists-its-folder"),
         pytest.mark.reads("design-script-test-coverage.md", "fixture-file-of-two-fixtures"),
         pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "index-listing-one-file")]),
    pytest.param({"index-listing-two-files": TEST_FIXTURES + "/index.md"}, ("index-listing-one-file",), QUAY_READ, "fixtures-index-lists-its-folder",
     (TEST_FIXTURES + "/index.md", "harbor.md"),
         marks=[pytest.mark.reports("--check-tests", "fixtures-index-lists-its-folder"),
         pytest.mark.reads("design-script-searched.md", "index-listing-two-files"),
         pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")]),
    pytest.param({}, ("index-listing-one-file",), QUAY_READ, "fixtures-index-lists-its-folder", (TEST_FIXTURES, "no index.md"),
         marks=[pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line"),
                pytest.mark.reports("--check-tests", "fixtures-index-lists-its-folder")]),
    pytest.param({"fixture-file-holding-text-beside-its-fixture": TEST_FIXTURES + "/guide.md"}, ("fixture-file-of-one-line",), QUAY_READ, "fixture-file-holds-fixtures-in-their-form",
     (TEST_FIXTURES + "/guide.md line 12:", "A line written beside the fixtures."),
         marks=[pytest.mark.reports("--check-tests", "fixture-file-holds-fixtures-in-their-form"),
         pytest.mark.reads("design-script-test-coverage.md", "fixture-file-holding-text-beside-its-fixture"),
         pytest.mark.reads("design-script-test-sets.md", "index-listing-one-file")]),
    pytest.param({"notes-citing-nothing": TEST_FIXTURES + "/notes.txt"}, (), QUAY_READ, "fixture-file-holds-fixtures-in-their-form",
     (TEST_FIXTURES + "/notes.txt",),
         marks=[pytest.mark.reports("--check-tests", "fixture-file-holds-fixtures-in-their-form"),
         pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "index-listing-one-file"), pytest.mark.reads("design-script-pages.md",
         "notes-citing-nothing")]),
    pytest.param({"fixture-file-of-two-fixtures": TEST_FIXTURES + "/guide.md"}, ("fixture-file-of-one-line",), QUAY_READ, "each-fixture-read-by-a-test",
     ("harbor-line", TEST_FIXTURES + "/guide.md"),
         marks=[pytest.mark.reports("--check-tests", "each-fixture-read-by-a-test"),
         pytest.mark.reads("design-script-test-coverage.md", "fixture-file-of-two-fixtures"),
         pytest.mark.reads("design-script-test-sets.md", "index-listing-one-file")]),
    pytest.param({}, (), [row("test_the_quay_is_named", reads=(("guide.md", "pier-line"),), folder=GUIDE_SET)], "each-fixture-read-by-a-test",
     ("scripts/guide/test_x.py::test_the_quay_is_named", "pier-line", "guide.md"),
         marks=[pytest.mark.reports("--check-tests", "each-fixture-read-by-a-test"),
         pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "index-listing-one-file")]),
])
def test_tests_folder_out_of_order_is_reported(fixtures, work, placed, left_out, rows, record, evidence):
    files = {"fixture-file-of-one-line": TEST_FIXTURES + "/guide.md",
             "index-listing-one-file": TEST_FIXTURES + "/index.md"}
    for key in left_out:
        del files[key]
    root = project(work, fixtures, {**files, **placed})
    found = dd.tests_folder_problems(root, rows)
    matching = [message for rule, message in found
                if rule == dd.TEST_CHECKS % record and all(part in message for part in evidence)]
    assert len(matching) == 1, found
    if "harbor.md" in evidence:
        on_disk = (root / TEST_FIXTURES / "harbor.md").is_file()
        missing_entry = r"does not list|unlisted|missing from (?:the )?index|not (?:in|listed)"
        missing_file = r"does not (?:stand|exist)|missing (?:file|on disk)|no such file|not found"
        assert re.search(missing_entry if on_disk else missing_file, matching[0], re.I), found


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("key, line", [
    pytest.param("fixture-file-of-one-line", 4, marks=pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")),
    pytest.param("headed-quay", 4, marks=pytest.mark.reads("design-script-fixture-sections.md", "headed-quay")),
])
def test_fixture_file_in_its_form_gives_each_fixture_its_snippet(fixtures, key, line):
    found, problems = spec_text.fixtures_of(fixtures[key])
    assert problems == [] and [(f["key"], f["language"], f["snippet"]) for f in found] == [("quay-line", "markdown", "The ferry leaves from the north quay.\n")]
    assert (found[0]["line"], found[0]["body_lines"]) == (line, (line + 4, line + 5))


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("key, location, reason", [
    pytest.param(key, location, reason, marks=pytest.mark.reads("design-script-fixture-sections.md", key))
    for key, location, reason in [
        ("headed-quay-and-prose", 12, "text that is no part of a fixture: A line written beside the fixtures."),
        ("repeated-fixture-heading", 3, "expected **Records:** after ## Test Fixtures"),
        ("nested-early-close", 11, "the fixture nested-quay needs a longer outer fence around its snippet"),
        ("nested-flush-close", 11, "the fixture nested-quay needs a longer outer fence around its snippet"),
        ("invalid-quay-opener", 8, "expected a snippet block for quay-line"),
        ("short-quay-opener", 8, "the fixture quay-line lacks a fenced block holding its snippet"),
        ("headed-padded-list", 3, "expected **Records:** after ## Test Fixtures"),
        ("heading-without-list", 1, "expected **Records:** after ## Test Fixtures"),
    ]
])
def test_headed_fixture_file_reports_the_source_line(fixtures, key, location, reason):
    assert (location, reason) in spec_text.fixtures_of(fixtures[key])[1]


@pytest.mark.action("--check-cited-headings")
@pytest.mark.parametrize("key, selector, resolves", [
    pytest.param(key, selector, resolves, marks=[pytest.mark.reads("design-script-fixture-sections.md", key),
                                                pytest.mark.passes if resolves else pytest.mark.reports])
    for key, selector, resolves in [
        ("headed-quay", "quay-line", True),
        ("headed-quay-and-prose", "quay-line", False),
        ("repeated-fixture-heading", "quay-line", False),
        ("nested-protected", "after-quay", True),
        ("nested-early-close", "after-quay", False),
        ("nested-flush-close", "after-quay", False),
    ]
])
def test_a_citation_requires_a_sound_collection_even_for_a_well_formed_record(fixtures, key, selector, resolves):
    found = []
    record_types.record_citation("Fixture: " + selector, "quay.md", "Test Fixtures",
                                    {"quay.md": fixtures[key]}, "guide.md", 1, found)
    assert [message for _, _, _, message in found] == (
        [] if resolves else [f"a record reference matches 0 records: § Test Fixtures [Fixture: {selector}]"])


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-fixture-sections.md", "nested-protected")
def test_protected_section_keeps_nested_text_and_the_next_record(fixtures):
    headed, errors = spec_text.fixtures_of(fixtures["nested-protected"])
    assert errors == []
    assert [r["key"] for r in headed] == ["nested-quay", "after-quay"]
    assert headed[0]["snippet"].endswith("After the schedule.\n")
    assert headed[1]["snippet"] == "Pier closed.\n"


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("text, problem", [
    pytest.param(text, problem, marks=pytest.mark.reads(source, text))
    for source, text, problem in [
        ("design-script-fixture-sections.md", "records-under-no-heading", (1, "expected ## Test Fixtures at the start of the file")),
        ("design-script-test-coverage.md", "fixture-file-holding-text-beside-its-fixture", (12, "text that is no part of a fixture: A line written beside the fixtures.")),
        ("design-script-test-coverage.md", "fixture-file-whose-fixture-lacks-its-holds", (5, "the fixture quay-line lacks its Holds, what the snippet holds")),
        ("design-script-test-coverage.md", "fixture-file-whose-fixture-lacks-its-snippet", (6, "the fixture quay-line lacks its Snippet")),
        ("design-script-test-coverage.md", "fixture-file-whose-block-names-no-language", (8, "the fenced block of the fixture quay-line names no language")),
        ("design-script-test-coverage.md", "fixture-file-whose-key-is-not-hyphened-words", (4, "the fixture's key, Quay Line, is not lower-case words joined by hyphens")),
        ("design-script-test-coverage.md", "fixture-file-not-opening-with-its-records", (1, "expected ## Test Fixtures at the start of the file")),
    ]
])
def test_fixture_file_out_of_its_form_is_reported_on_its_line(fixtures, text, problem):
    assert problem in spec_text.fixtures_of(fixtures[text])[1]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]
@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("tests, placed, changed, record, said", [
    pytest.param("guide-set-tests-holding-no-test-where-it-reports", {}, "docs/guide.md", "each-script-check-and-action-held-by-a-test",
     "the action --show-guide of guide is held by no test where it reports", marks=[pytest.mark.reports("--check-tests", "each-script-check-and-action-held-by-a-test"),
         pytest.mark.reads("design-script-test-runs.md",
         "guide-set-tests-holding-no-test-where-it-reports")]),
    pytest.param("guide-set-tests", {"notes-citing-nothing": GUIDE_SET + "/AGENTS.md"}, TEST_FIXTURES + "/index.md", "no-instructions-file-under-the-tests",
     GUIDE_SET + "/AGENTS.md carries the name of an agent instructions file", marks=[pytest.mark.reports("--check-tests", "no-instructions-file-under-the-tests"),
         pytest.mark.reads("design-script-test-sets.md",
         "guide-set-tests"), pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")]),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_checks_made_with_a_run_report_where_its_tests_pass(fixtures, work, tests, placed, changed, record, said):
    output, problems = dd.tests_run(make_test_set(work, fixtures, placed, tests=tests), [changed])
    assert problems == [(dd.TEST_CHECKS % record, said)] and " failed\n" not in output.replace(", 0 failed\n", "")


BAKE_BREAD_UNHELD = "bake-bread: no tests, 0 tests\n  action --show-tides: held by no test where it passes\n  action --show-tides: held by no test where it reports\n"


@pytest.mark.action("--show-test-coverage")
@pytest.mark.passes
@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file", "tides-script")
def test_coverage_is_shown_of_every_script_and_nothing_is_run_or_written(fixtures, work, monkeypatch, capsys):
    root = make_test_set(work, fixtures, {"registry-of-one-skill": "specs/methodology/skills/registered-skills.md", "tides-script": BREAD + "bake-bread.py"})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_test_coverage, None) == 0
    assert capsys.readouterr().out == "== show-test-coverage\nguide: a set of tests, 2 tests\n%s2 not held\n\n" % BAKE_BREAD_UNHELD
    assert held(root) == before and not list((root / TEST_RUN).rglob("report.xml"))


@pytest.mark.action("--show-test-coverage")
@pytest.mark.reports
@pytest.mark.parametrize("tests, placed, said", [
    pytest.param("guide-set-tests-holding-no-test-where-it-reports", {},
        "guide: a set of tests, 2 tests\n  action --show-guide: held by no test where it reports\n1 not held\n",
        marks=pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-holding-no-test-where-it-reports")),
    pytest.param("guide-set-tests", {"guide-script-stating-its-actions-under-another-name": "tools/guide.py"},
     "guide: a set of tests, 2 tests\n  its actions cannot be read: tools/guide.py states none in the form of FLAGS\n0 not held\n",
         marks=[pytest.mark.reads("design-script-test-runs.md", "guide-script-stating-its-actions-under-another-name"),
         pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")]),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_coverage_shows_what_is_unheld_and_fails_nothing_for_it(fixtures, work, monkeypatch, capsys, tests, placed, said):
    assert acted(monkeypatch, make_test_set(work, fixtures, placed, tests=tests), dd.show_test_coverage, None) == 0
    assert capsys.readouterr().out == "== show-test-coverage\n" + said + "\n"


@pytest.mark.action("--show-test-coverage")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings", "tests-file-of-no-python")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_coverage_is_refused_where_the_runner_cannot_find_the_tests(fixtures, work, monkeypatch, capsys):
    root = make_test_set(work, fixtures, {"tests-file-of-no-python": GUIDE_SET + "/test_broken.py"})
    assert acted(monkeypatch, root, dd.show_test_coverage, None) == 2
    got = capsys.readouterr()
    assert got.err.startswith("--show-test-coverage: the runner could not find the tests, exit 2") and "== show-test-coverage" not in got.out


@pytest.mark.reads("audit-citations.md", "registry-of-two-skills")
@pytest.mark.reads("audit-skill-registry.md", "registry-of-two-skills")
def test_a_shared_fixture_key_selects_the_named_files_snippet(fixtures):
    key = "registry-of-two-skills"
    assert "read-tides" in fixtures["audit-citations.md", key]
    assert "ice-cakes" in fixtures["audit-skill-registry.md", key]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("group", [
    pytest.param("bread", marks=pytest.mark.reads("rule-checks.md", "test-bread")),
    pytest.param("rolls", marks=pytest.mark.reads("rule-checks.md", "test-rolls")),
])
def test_credit_follows_the_record_address_even_with_a_shared_name(work, fixtures, group):
    from design_evidence import _suites
    addresses = ["specs/methodology/rule-checks/" + name + ".md § Proving § Script Checks [Name: " + PROVED + "]"
                 for name in ("bread", "rolls")]
    claimed = next(a for a in addresses if "/" + group + ".md" in a)
    test = work / "test_loaves.py"
    test.write_text(fixtures["test-" + group], encoding="utf-8")
    result = {"file": test.name, "test": "test_loaves.py::test_time", "script_checks": [PROVED],
              "actions": [], "ways": {"passes": [PROVED], "reports": []}}
    row = next(_suites.addressed_tests(work, [result], addresses))
    assert row["script_checks"] == [claimed]
    assert row["ways"] == {"passes": [claimed], "reports": []}


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
def test_only_the_addressed_record_gets_credit():
    from design_evidence import _suites
    claimed, other = ("specs/methodology/rule-checks/" + name + ".md § Proving § Script Checks [Name: " + PROVED + "]"
                      for name in ("bread", "rolls"))
    row = {"script_checks": [claimed], "actions": [], "ways": {"passes": [claimed], "reports": []}}
    assert _suites.held_both_ways([claimed, other], [row]) == [(other, way) for way in _suites.TEST_WAYS]

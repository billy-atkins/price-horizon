"""Exercise the auditor's public actions against a small application."""
import importlib.util
import json
from pathlib import Path

import pytest
from code_checks import STACK, check_annotations, stack_languages
import spec_text


@pytest.fixture
def auditor(work, monkeypatch):
    path = Path(__file__).resolve().parents[4] / ".ai/skills/audit-spec-implementation/scripts/audit-spec-implementation.py"
    spec = importlib.util.spec_from_file_location("implementation_auditor", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.chdir(work)
    return module


@pytest.fixture
def application(work, fixtures):
    tech = work / "specs/application/technical"
    tech.mkdir(parents=True)
    (tech / "stack.md").write_text(fixtures["stack-naming-one-code-root"], encoding="utf-8")
    (work / "code").mkdir()
    return work / "code"


# @canon-spec: specs/methodology/code.md § Citing the Specs From Code
@pytest.mark.action("--check-annotations")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-spec")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_annotation_identifies_an_existing_product_section(application, work, fixtures):
    target = work / "specs/application/product/bird.md"
    target.parent.mkdir(parents=True)
    target.write_text(fixtures["heron-spec"], encoding="utf-8")
    (application / "bird.py").write_text(fixtures["bird-citing-product-target"], encoding="utf-8")
    assert check_annotations(work) == []


# @canon-spec: specs/methodology/code.md § Citing the Specs From Code
@pytest.mark.action("--check-annotations")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
@pytest.mark.reads("ensure-spec-format.md", "python-citation-example")
def test_application_annotation_inside_a_python_string_is_an_example(application, work, fixtures):
    (application / "bird.py").write_text(fixtures["python-citation-example"], encoding="utf-8")
    assert check_annotations(work) == []


# @canon-spec: specs/methodology/code.md § Citing the Specs From Code
@pytest.mark.action("--check-annotations")
@pytest.mark.reports
@pytest.mark.parametrize("key,name,number", [
    pytest.param(key, name, number, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key, name, number in [
        ("unclosed-css-annotation", "sample.css", 1),
        ("unclosed-html-annotation", "sample.html", 1),
        ("broken-javascript-tag", "sample.js", 4),
    ]
])
def test_only_real_malformed_comments_need_annotation_repairs(work, fixtures, key, name, number):
    from code_checks import annotations, FORM
    path = work / name
    path.write_text(fixtures[key], encoding="utf-8")
    candidates = annotations(path)
    assert [n for n, _ in candidates] == [number]
    assert not FORM.match(candidates[0][1])


# @canon-spec: specs/methodology/code.md § Citing the Specs From Code
@pytest.mark.action("--check-annotations")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_a_missing_annotation_target_names_the_source_and_target(application, work, fixtures):
    (application / "bird.py").write_text(fixtures["bird-citing-product-target"], encoding="utf-8")
    assert check_annotations(work) == [
        ("code/bird.py", 1, "names no file that exists: specs/application/product/bird.md")
    ]


# @canon-spec: specs/methodology/code.md § Tests
@pytest.mark.action("--check-annotations")
@pytest.mark.parametrize("name, expected", [
    pytest.param("bird.feature", [], marks=pytest.mark.passes),
    pytest.param("bird_steps.py", [("code/bird_steps.py", 1, "names no file that exists: specs/application/product/bird.md")],
                 marks=pytest.mark.reports),
])
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_annotation_checks_distinguish_scenarios_from_their_step_code(application, work, fixtures, name, expected):
    (application / name).write_text(fixtures["bird-citing-product-target"], encoding="utf-8")
    assert check_annotations(work) == expected


# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
@pytest.mark.action("--check-annotations")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "stack-naming-each-parts-language")
def test_a_part_naming_its_language_first_passes(application, work, fixtures):
    (work / STACK).write_text(fixtures["stack-naming-each-parts-language"], encoding="utf-8")
    assert check_annotations(work) == [] and stack_languages(work) == ["csharp"]


# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
@pytest.mark.action("--check-annotations")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "stack-leaving-a-language-to-another-part")
def test_a_part_leaving_its_language_to_another_part_is_reported(application, work, fixtures):
    (work / STACK).write_text(fixtures["stack-leaving-a-language-to-another-part"], encoding="utf-8")
    assert check_annotations(work) == [
        ("stack.md", 0, "a part's Language cell opening with no language's name: Same as the backend")]


@pytest.mark.action("--check-annotations")
@pytest.mark.reports
def test_a_missing_stack_is_an_annotation_finding(auditor, capsys):
    assert auditor.main(["audit-spec-implementation.py", "--check-annotations"]) == 1
    assert "no stack file naming a code root" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
def test_an_unannotated_file_is_a_reading_candidate(auditor, application, fixtures, capsys):
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    assert auditor.main(["audit-spec-implementation.py", "--list-candidates"]) == 0
    assert "code/bird.py:0  a file citing no spec" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-spec-with-a-nest-section", "index-of-the-bird-specs")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-a-child-of-the-target")
def test_a_section_whose_child_alone_is_cited_is_a_reading_candidate(auditor, application, work, fixtures, capsys):
    product = work / "specs/application/product"
    product.mkdir(parents=True)
    (product / "index.md").write_text(fixtures["index-of-the-bird-specs"], encoding="utf-8")
    (product / "bird.md").write_text(fixtures["heron-spec-with-a-nest-section"], encoding="utf-8")
    (application / "bird.py").write_text(fixtures["bird-citing-a-child-of-the-target"], encoding="utf-8")
    assert auditor.main(["audit-spec-implementation.py", "--list-candidates"]) == 0
    uncited = [line for line in capsys.readouterr().out.split("\n") if "a section no annotation cites" in line and "product/bird.md" in line]
    assert [line.partition("cites: ")[2] for line in uncited] == ["§ Target"]


# @canon-spec: specs/methodology/code.md § Citing the Specs From Code
# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
@pytest.mark.action("--check-annotations")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "stack-naming-a-file-at-the-root")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_a_file_named_at_the_project_root_has_its_annotations_checked(application, work, fixtures):
    (work / STACK).write_text(fixtures["stack-naming-a-file-at-the-root"], encoding="utf-8")
    (work / "Dockerfile").write_text(fixtures["bird-citing-product-target"], encoding="utf-8")
    assert check_annotations(work) == [("Dockerfile", 1, "names no file that exists: specs/application/product/bird.md")]


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "stack-naming-a-file-at-the-root", "heron-function")
def test_an_unannotated_file_at_the_project_root_is_a_reading_candidate(auditor, application, work, fixtures, capsys):
    (work / STACK).write_text(fixtures["stack-naming-a-file-at-the-root"], encoding="utf-8")
    (work / "Dockerfile").write_text(fixtures["heron-function"], encoding="utf-8")
    assert auditor.main(["audit-spec-implementation.py", "--list-candidates"]) == 0
    assert "Dockerfile:0  a file citing no spec" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
def test_empty_code_root_has_no_candidate(auditor, application, capsys):
    assert auditor.main(["audit-spec-implementation.py", "--list-candidates"]) == 0
    assert "0 found" in capsys.readouterr().out.splitlines()


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_standalone_assignment_includes_the_application_source(auditor, application, fixtures, work):
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    catalog = work / "specs/methodology/code-reading-checks.md"
    catalog.parent.mkdir()
    catalog.write_text(fixtures["project-code-checks"], encoding="utf-8")
    report = Path(".ai/tmp/audit-spec-implementation/standalone.md")
    assert auditor.main(["audit-spec-implementation.py", "--prepare-assignment", report.as_posix()]) == 0
    assert "## Check Inventory" in (work / report).read_text(encoding="utf-8")
    assignment = json.loads((work / report.with_suffix(".assignment.json")).read_text(encoding="utf-8"))
    assert assignment["scope"] == ["code"]
    assert assignment["judgments"]["Scope membership"] == ["code/bird.py"]
    assert assignment["judgments"]["Terms defined"] == ["code/bird.py"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
def test_missing_code_reading_catalog_refuses_an_assignment(auditor, work, capsys):
    assert auditor.main(["audit-spec-implementation.py", "--prepare-assignment", ".ai/tmp/audit-spec-implementation/audit.md"]) == 1
    assert "no populated Code Reading Checks table" in capsys.readouterr().out
    assert not (work / ".ai/tmp/audit-spec-implementation/audit.assignment.json").exists()


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "quay-assignment-pytest")
def test_existing_code_assignment_survives_a_second_request(auditor, work, capsys, fixtures):
    path = work / ".ai/tmp/audit-spec-implementation/audit.assignment.json"
    path.parent.mkdir(parents=True)
    path.write_text(fixtures["quay-assignment-pytest"], encoding="utf-8")
    assert auditor.main(["audit-spec-implementation.py", "--prepare-assignment", ".ai/tmp/audit-spec-implementation/audit.md"]) == 1
    assert "assignment already exists" in capsys.readouterr().out
    assert path.read_text(encoding="utf-8") == fixtures["quay-assignment-pytest"]


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.parametrize("key, status, said", [
    pytest.param("heron-code-report-complete", 0, ["0 found", "Terms defined: no test case; its reading: 1 satisfied"], marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-reports.md", "heron-code-report-complete")]),
    pytest.param("heron-code-report-without-examined-source", 1, ["Examined missing code/bird.py"], marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-reports.md", "heron-code-report-without-examined-source")]),
])
def test_saved_code_report_requires_every_examined_unit(auditor, application, fixtures, work, capsys, key, status, said):
    import design_documents as dd

    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    for catalog, filename in [("project-code-checks", "specs/methodology/code-reading-checks.md"),
                              ("ferry-reading-catalog", spec_text.READING_CHECKS)]:
        path = work / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(fixtures[catalog], encoding="utf-8")
    run = Path(".ai/tmp/audit-spec-implementation/standalone.md")
    if dd.prepare_audit_assignment(work, work / run):
        pytest.fail("could not prepare the code assignment")
    body = fixtures[key].replace("REVISION", dd.evidence_revision(work))
    run.write_text(body, encoding="utf-8")
    capsys.readouterr()
    given = auditor.main(["audit-spec-implementation.py", "--check-report", run.as_posix()])
    output = capsys.readouterr().out
    assert given == status, output
    assert [words for words in said if words not in output] == []


@pytest.mark.action("--check-report")
@pytest.mark.parametrize("cases, said", [
    pytest.param({"Terms defined": ["a-heron-case"]}, [], marks=pytest.mark.passes),
    pytest.param({"Terms defined": []}, ["Terms defined: no test case; its reading: 1 without a result, 2 satisfied"],
                 marks=pytest.mark.reports)])
def test_a_check_is_said_to_hold_no_test_case_only_where_it_holds_none(cases, said):
    import design_documents as dd

    assert dd.checks_without_cases(cases, {"Terms defined": ["satisfied", None, "satisfied"]}) == said


def committed(root):
    """Put a project under version control, every file it holds committed -> the commit's hash."""
    import subprocess
    import spec_text

    def git(*args):
        done = subprocess.run(["git", "-c", "user.name=verify-tests", "-c", "user.email=verify-tests@example.invalid",
                               "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main"]
                              + list(args), cwd=root, capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
        assert done.returncode == 0, "git %s: %s" % (" ".join(args), done.stderr)
        return done.stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "-m", "a commit made for a test")
    return git("rev-parse", "HEAD")


def code_project(application, fixtures, work):
    """The application's code, one function, and the table of its code reading checks, committed -> the commit."""
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8", newline="\n")
    catalog = work / "specs/methodology/code-reading-checks.md"
    catalog.parent.mkdir()
    catalog.write_text(fixtures["project-code-checks"], encoding="utf-8", newline="\n")
    return committed(work)


def assigned(auditor, work, report, base=None):
    """-> the code assignment the script wrote beside a report, a targeted run's where a base is given."""
    assert auditor.main(["verify", "--prepare-assignment", report] + (["--base", base] if base else [])) == 0
    return json.loads((work / report).with_suffix(".assignment.json").read_text(encoding="utf-8"))


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_assignment_reads_what_the_change_wrote(auditor, application, fixtures, work):
    # a function added beside the committed one: a check reads the added unit alone, told it is the unit
    # the change rewrote
    base = code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    assignment = assigned(auditor, work, ".ai/tmp/audit-spec-implementation/run.md", base)
    assert assignment["scope"] == ["code/egret.py"] and assignment["base revision"] == base
    assert assignment["judgments"]["Scope membership"] == ["code/egret.py"]
    assert [unit.split(" -> ")[0] for unit in assignment["judgments"]["Terms defined"]] == ["code/egret.py:1-2"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("search-corpus-code.md", "ledger-typescript", "ledger-typescript-returning-a-copy")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_assignment_reads_a_changed_unit_its_callees_and_its_callers_in_any_language_parsed(auditor, application, fixtures, work):
    # one line of a committed TypeScript function changed: a check reads the function, and the method calling it in
    # its own file and in another
    for name in ("ledger.ts", "copies.ts"):
        (application / name).write_text(fixtures["ledger-typescript"], encoding="utf-8", newline="\n")
    base = code_project(application, fixtures, work)
    changed = fixtures["ledger-typescript-returning-a-copy"]
    (application / "ledger.ts").write_text(changed, encoding="utf-8", newline="\n")
    assignment = assigned(auditor, work, ".ai/tmp/audit-spec-implementation/run.md", base)
    assert assignment["scope"] == ["code/ledger.ts"]
    assert [unit.split(" -> ")[0] for unit in assignment["judgments"]["Terms defined"]] == [
        "code/copies.ts:9-13", "code/ledger.ts:18-20", "code/ledger.ts:9-13"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("search-corpus-code.md", "ledger-settings-yaml")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_assignment_reads_a_file_no_parser_reads_whole(auditor, application, fixtures, work):
    base = code_project(application, fixtures, work)
    (application / "settings.yaml").write_text(fixtures["ledger-settings-yaml"], encoding="utf-8", newline="\n")
    assignment = assigned(auditor, work, ".ai/tmp/audit-spec-implementation/run.md", base)
    assert [unit.split(" -> ")[0] for unit in assignment["judgments"]["Terms defined"]] == [
        "code/settings.yaml:1-%d" % len(fixtures["ledger-settings-yaml"].split("\n"))]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_a_full_assignment_names_no_base_revision_and_gives_each_check_every_code_file_whole(auditor, application, fixtures, work):
    code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    assignment = assigned(auditor, work, ".ai/tmp/audit-spec-implementation/audit.md")
    assert "base revision" not in assignment and assignment["scope"] == ["code"]
    assert assignment["judgments"]["Terms defined"] == ["code/bird.py", "code/egret.py"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function", "heron-class")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_a_targeted_code_run_leaves_a_full_audit_the_units_standing_as_it_read_them(auditor, application, fixtures, work):
    # a function added, a full audit of the code, then a fix to the committed function: the targeted run given that
    # audit's report reads the fixed file, and leaves the added one, which stands as the full audit read it, to it
    base = code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    full, run = ".ai/tmp/audit-spec-implementation/full.md", ".ai/tmp/audit-spec-implementation/run.md"
    assigned(auditor, work, full)
    (application / "bird.py").write_text(fixtures["heron-class"], encoding="utf-8", newline="\n")
    assert auditor.main(["verify", "--prepare-assignment", run, "--base", base, "--full-run", full]) == 0
    assignment = json.loads((work / run).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert assignment["accounted by"] == full and assignment["scope"] == ["code/bird.py", "code/egret.py"]
    assert {unit.split(":")[0] for unit in assignment["judgments"]["Terms defined"]} == {"code/bird.py"}


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report", "--prepare-assignment")
@pytest.mark.reports("--check-report", "audit-report-matches-assignment")
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function", "heron-class")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("design-script-reports.md", "heron-code-report-of-a-targeted-run")
def test_a_targeted_code_runs_report_owes_no_unit_its_assignment_left_a_full_audit(auditor, application, fixtures, work):
    import design_documents as dd

    base = code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    full, run = ".ai/tmp/audit-spec-implementation/full.md", ".ai/tmp/audit-spec-implementation/run.md"
    assigned(auditor, work, full)
    (application / "bird.py").write_text(fixtures["heron-class"], encoding="utf-8", newline="\n")
    assert auditor.main(["verify", "--prepare-assignment", run, "--base", base, "--full-run", full]) == 0
    body = fixtures["heron-code-report-of-a-targeted-run"].replace("REVISION", dd.evidence_revision(work))
    gaps = dd.assigned_evidence(work, work / run, body, ["code"], code=True, audit=True)
    owed = {gap.split("inventory missing ")[1].split(" -> ")[0] for gap in gaps if gap.startswith("Terms defined: inventory missing ")}
    assert owed == {"code/bird.py:1-2", "code/bird.py:5-6"}


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function", "heron-class")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_run_reads_only_the_change_since_its_base(auditor, application, fixtures, work):
    # a fix to the committed function after the first run: the later run, given the first's Revision, reads the
    # fixed file alone, from the copy the first run kept
    base = code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    first = assigned(auditor, work, ".ai/tmp/audit-spec-implementation/first.md", base)
    (application / "bird.py").write_text(fixtures["heron-class"], encoding="utf-8", newline="\n")
    later = assigned(auditor, work, ".ai/tmp/audit-spec-implementation/later.md", first["revision"])
    assert later["scope"] == ["code/bird.py"] and later["base revision"] == first["revision"]

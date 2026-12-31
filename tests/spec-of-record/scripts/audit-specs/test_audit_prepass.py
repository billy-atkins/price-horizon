"""Check prepass reuse, invalidation and reading costs."""
import subprocess
import pytest
from audit_set import audit_run, project, spec_text
import audit_selection._comparison as audit_run_comparison
import design_evidence
import spec_checks
from audit_set import (
    GUIDE, READS, committed, ended, tides,
)


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_join_reuses_only_the_file_checks_of_a_matching_prepass(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    calls = []
    original = spec_checks.check

    def check(*args, **kwargs):
        calls.append("files")
        return original(*args, **kwargs)

    def ignore(tree):
        calls.append("ignore")
        return []

    monkeypatch.setattr(spec_checks, "check", check)
    monkeypatch.setattr(spec_checks, "ignore_rules", ignore)
    audit_run.prepass(root, [])
    run = ended(root, fixtures)
    assert calls == ["files", "ignore", "ignore"]
    assert len(run.data["answered"]) == 3 and not run.data["unanswered"]
    audit_run.prepass(root, [])
    assert calls[-2:] == ["files", "ignore"]


@pytest.mark.reads(*READS)
@pytest.mark.parametrize("change", [
    "missing", pytest.param("damaged", marks=pytest.mark.reads("audit-run.md", "damaged-receipt")), "altered", "checker",
    pytest.param("inputs", marks=pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")),
    pytest.param("tracked", marks=pytest.mark.reads("audit-whole-project.md", "project-ignore-file")),
])
def test_a_stale_prepass_runs_the_current_checks(work, fixtures, monkeypatch, change):
    root = tides(work, fixtures)
    import json
    calls = []

    def check(tree, warned, **options):
        calls.append(options)
        warned.append(("notice", GUIDE, 3, "one warning"))
        return [("check", GUIDE, 7, "one finding")]

    monkeypatch.setattr(spec_checks, "check", check)
    monkeypatch.setattr(spec_checks, "ignore_rules", lambda tree: [])
    path = audit_run.prepass_path(root)
    if change == "tracked":
        project(work, fixtures, {"project-ignore-file": ".gitignore"})
        committed(root)
        extra = root / "docs" / "extra guide.md"
        extra.write_text(fixtures["tide-guide"], encoding="utf-8")
    if change != "missing":
        audit_run.prepass(root, [])
        warned = []
        assert audit_run.report_checks(root, warned) == [("check", GUIDE, 7, "one finding")]
        assert warned == [("notice", GUIDE, 3, "one warning")] and calls == [{"check_ignore": False}]
    if change == "damaged":
        path.write_text(fixtures["damaged-receipt"], encoding="utf-8")
    elif change == "altered":
        record = json.loads(path.read_text(encoding="utf-8"))
        record["findings"] = []
        audit_run.save(path, record)
    elif change == "inputs":
        (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8")
    elif change == "checker":
        monkeypatch.setattr(audit_run_comparison, "checker_reading", lambda: "updated")
    elif change == "tracked":
        subprocess.run(["git", "add", "--", "docs/extra guide.md"], cwd=root, check=True, **spec_text.NO_WINDOW)
    calls.clear()
    warned = []
    assert audit_run.report_checks(root, warned) == [("check", GUIDE, 7, "one finding")]
    assert warned == [("notice", GUIDE, 3, "one warning")] and calls == [{}]


@pytest.mark.reads(*READS)
def test_prepass_storage_is_optional(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    from pathlib import Path

    def denied(*args):
        raise PermissionError("busy")

    with monkeypatch.context() as patch:
        patch.setattr(design_evidence, "save_attempt", denied)
        assert audit_run.prepass(root, [])
    assert not audit_run.prepass_path(root).exists()


@pytest.mark.reads(*READS)
def test_a_required_input_must_be_read_even_with_a_saved_prepass(work, fixtures, monkeypatch):
    from pathlib import Path
    root = tides(work, fixtures)

    def denied():
        raise PermissionError("busy")

    audit_run.prepass(root, [])
    original = Path.read_bytes
    monkeypatch.setattr(Path, "read_bytes", lambda p: denied() if p == root / GUIDE else original(p))
    with pytest.raises(PermissionError, match="busy"):
        audit_run.report_checks(root, [])


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reports
@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check", "bread-script-annotated-in-form",
                   "bread-script-citing-a-loaf-shaped-check")
def test_prepass_checks_repeated_annotations_once_and_reports_each_bad_location(fixtures, monkeypatch):
    import record_types
    scripts = [".ai/skills/bake-bread/scripts/" + name for name in ("a.py", "b.py")]
    files = {"specs/methodology/skills/registered-skills.md": fixtures["registry-of-one-skill"],
             "specs/methodology/loaves.md": fixtures["loaves-spec-of-a-script-check"]}
    original, calls = record_types.record_citation, []

    def validate(*args):
        calls.append(args[0])
        return original(*args)

    monkeypatch.setattr(record_types, "record_citation", validate)
    files.update(dict.fromkeys(scripts, fixtures["bread-script-annotated-in-form"]))
    for attempt in (1, 2):
        assert spec_checks.canon_spec_findings(spec_checks.Scope(files)) == []
        assert len(calls) == attempt
    files.update(dict.fromkeys(scripts, fixtures["bread-script-citing-a-loaf-shaped-check"]))
    found = spec_checks.canon_spec_findings(spec_checks.Scope(files))
    assert [(path, line) for _, path, line, _ in found] == [(path, 1) for path in scripts]
    assert all("matches 0 records" in message for _, _, _, message in found)


@pytest.mark.reads(*READS)
def test_prepass_reads_each_construct_once_and_resets_between_passes(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    import modeling._read_declarations as declarations
    original, seen = declarations._read_declarations, set()

    def parse(body, sections, problems):
        key = body, tuple(sections.items())
        assert key not in seen
        seen.add(key)
        return original(body, sections, problems)

    monkeypatch.setattr(declarations, "_read_declarations", parse)
    first = audit_run.prepass(root, [])
    assert seen
    prior = seen.copy()
    seen.clear()
    assert audit_run.prepass(root, []) == first
    assert seen == prior


@pytest.mark.parametrize("uses_host", [False, True])
def test_prepass_depends_on_host_library_bytes_only_for_actual_reads(work, monkeypatch, uses_host):
    host = ".ai/skills/lib/reading.py"
    file = work / host
    file.parent.mkdir(parents=True)
    file.write_text("first", encoding="utf-8")
    calls = []

    def check(tree, warned, **options):
        calls.append((tree / host).read_text() if uses_host else None)
        return []

    monkeypatch.setattr(spec_checks, "check", check)
    monkeypatch.setattr(spec_checks, "ignore_rules", lambda tree: [])
    audit_run.prepass(work, [])
    file.write_text("second", encoding="utf-8")
    audit_run.report_checks(work, [])
    assert calls == (["first", "second"] if uses_host else [None])

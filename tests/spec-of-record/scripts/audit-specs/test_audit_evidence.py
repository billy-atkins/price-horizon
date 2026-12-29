"""Preserve and verify evidence across runs."""
import pytest
from audit_set import audit_run, spec_text
import audit_selection._comparison as audit_run_comparison
import audit_selection._inputs as audit_run_inputs
import audit_selection
import search
import design_evidence
from audit_set import (
    CHECKS, GUIDE, KEY, NEAP, READS, REPORT, RULE, SPRING, STYLE, answer, committed, started, tides,
)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_verifying_an_unchanged_finding_does_not_repeat_discovery(work, fixtures, monkeypatch):
    import json
    root = tides(work, fixtures)
    first, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert first.join() == []
    log = root / "timing.jsonl"
    monkeypatch.setenv("SPEC_OF_RECORD_AUDIT_TIMINGS", str(log))
    repair, shares = audit_run.start(root, ".ai/tmp/audit-specs/comparison.md", [], verify=REPORT)
    assert set(repair.data["judgments"]) == {KEY + RULE}
    assert repair.good(KEY + RULE) and not shares
    event = json.loads(log.read_text(encoding="utf-8"))
    assert event["ok"] and event["counts"]["prior_questions"] == 1
    assert event["phases"]["judgments"]["calls"] == 1
    assert event["phases"]["independent_readings"]["calls"] == 1
    assert event["counts"].get("ranking_requests", 0) == 0
    assert event["phases"]["start"]["wall_ns"] > 0


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_identical_queries_keep_every_caller_and_target_with_one_lookup_per_file(identical_queries):
    root, texts, callers, calls = identical_queries
    requested = {(file, passage) for file in (STYLE, GUIDE) for passage in callers}
    found = audit_run.cited_parts(root, texts, requested)
    assert {(unit.split(":")[0], passage) for unit, passage in found} == requested
    assert sorted(files for _, _, files in calls) == sorted([[STYLE], [GUIDE]])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_surviving_line_without_the_citation_does_not_resurrect_a_comparison(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    base = committed(root)
    readings = design_evidence.independent_readings(root, ["documentation"])
    readings[audit_run.HOME_HOLDS] = []
    monkeypatch.setattr(design_evidence, "independent_readings", lambda *args, **kwargs: dict(readings))
    claim = [audit_run.HOME_HOLDS, RULE, GUIDE + ":3"]
    prior = dict(judgment=audit_run.key_of(*claim), subjects=claim, support=[[RULE, "obsolete"]])
    result = audit_run.judgments(root, audit_run.Texts(root), ["documentation"], base, support=[prior])
    assert prior["judgment"] not in result[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_progress_identifies_a_blocked_phase_before_preparation_finishes(work, fixtures, monkeypatch, capsys):
    import json
    from functools import wraps
    from threading import Event

    root = tides(work, fixtures)
    log = root / "preparation.jsonl"
    progress = root / "preparation.jsonl.progress.jsonl"
    monkeypatch.setenv("SPEC_OF_RECORD_AUDIT_TIMINGS", str(log))
    monkeypatch.setattr(audit_run_inputs, "PROGRESS_SECONDS", 0.01)
    seen = Event()
    write = audit_run.write_timing
    readings = design_evidence.independent_readings

    def observe(path, event):
        write(path, event)
        if event.get("stack", [])[-1:] == ["independent_readings"]:
            seen.set()

    @wraps(readings)
    def wait_for_progress(*args, **kwargs):
        assert seen.wait(3), "no observation during a blocked inventory"
        assert progress.exists() and not log.exists()
        return readings(*args, **kwargs)

    monkeypatch.setattr(audit_run_inputs, "write_timing", observe)
    monkeypatch.setattr(design_evidence, "independent_readings", wait_for_progress)
    run, shares = started(root)
    assert shares and len(run.data["judgments"]) == 3
    summary = json.loads(log.read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in progress.read_text(encoding="utf-8").splitlines()]
    assert any(r["stack"][-1] == "independent_readings" and r["elapsed_ns"] >= r["phase_ns"] > 0 for r in rows)
    assert all(r["started_ns"] == summary["started_ns"] for r in rows)
    assert "independent_readings" in capsys.readouterr().err
    assert "Tide Style" not in progress.read_text(encoding="utf-8")
    assert summary["ok"] and summary["phases"]["Run.pack"]["calls"] == 1


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
def test_local_candidates_skip_unrelated_documents_without_changing_the_reading(work, fixtures, monkeypatch):
    from pathlib import Path
    import search
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    subjects = {"Ordinals and counts": {GUIDE}, "Finished style": {GUIDE}}
    expected = [(heading, [row for row in rows if row[0] == GUIDE], counted)
                for heading, rows, counted in search.candidate_groups(root) if any(c in heading for c in subjects)]
    original, reads = Path.read_bytes, []

    def opened(path):
        reads.append(path)
        return original(path)

    monkeypatch.setattr(Path, "read_bytes", opened)
    assert search.candidate_groups(root, subjects) == expected
    assert root / GUIDE in reads and root / STYLE not in reads
    assert any(rows for _, rows, _ in expected)
    reads.clear()
    search.candidate_groups(root, {"Markup": {GUIDE}})
    assert root / STYLE in reads  # a heading in another file can supply a name


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide-with-notes")
def test_each_check_keeps_its_own_judgment_when_the_unit_is_printed_once(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS, tide_guide_with_notes=GUIDE)
    run, (share,) = started(root)
    table = (root / share["share"]).read_text(encoding="utf-8")
    assert "Unit in this file | Finished style | Ordinals and counts" in table
    assert len(share["judgments"]) == 10
    pieces = (root / share["share"]).with_suffix(".pieces")
    evidence = "\n".join((pieces / str(i)).read_text(encoding="utf-8") for i in range(1, share["pieces"] + 1))
    for row in ("Spring Tides", "Neap Tides", "Notes", "Checks"):
        assert evidence.count(": ## " + row + "\n") == 1
        ids = [j for j, (key, _) in share["judgments"].items() if run.data["judgments"][key][1] == GUIDE + " § " + row]
        assert len(ids) == 2 and "`%s` | %s" % (row, " | ".join(ids)) in table
        assert ", ".join(ids) + ":" in table


@pytest.mark.reads(*READS)
@pytest.mark.parametrize("variant", ["repeat", "scope", "snapshot", "damaged"])
def test_a_retry_uses_only_finished_comparisons_on_the_same_evidence(work, fixtures, monkeypatch, variant):
    import search
    from types import SimpleNamespace
    root = tides(work, fixtures)
    engine = SimpleNamespace(snapshot_code=lambda: "first", close=lambda: None)
    calls = []

    def rank(query, **options):
        calls.append(query)
        if len(calls) == 2:
            raise OSError("worker stopped")
        return SimpleNamespace(places=[SimpleNamespace(path=STYLE, lineage="Tide Style", first=3, last=3)])

    engine.meaning = rank
    monkeypatch.setattr(search, "search_of", lambda p: engine)

    def discover(scope):
        texts = audit_run.Texts(root)
        texts.comparison_scope = scope
        return audit_run.same_saying(root, texts, {GUIDE + ":3-3", GUIDE + ":7-7"})

    with pytest.raises(OSError, match="worker stopped"):
        discover(["documentation"])
    expected = {(NEAP, RULE), (SPRING, RULE)}
    assert discover(["documentation"]) == expected and len(calls) == 3
    scope = ["documentation"]
    if variant == "scope":
        scope.append("skills")
    elif variant == "snapshot":
        engine.snapshot_code = lambda: "second"
    elif variant == "damaged":
        db = root / spec_text.SCRATCH_SPACE / "audit-specs" / "rule-comparisons.sqlite"
        db.write_bytes(b"incomplete checkpoint")
    assert discover(scope) == expected and len(calls) == (3 if variant == "repeat" else 5)


@pytest.mark.reads(*READS)
@pytest.mark.parametrize("match", [STYLE, GUIDE])
@pytest.mark.parametrize("already_listed", [False, True])
def test_a_rule_pair_follows_a_hit_on_either_end_once(work, fixtures, monkeypatch, match, already_listed):
    import search
    from types import SimpleNamespace
    root = tides(work, fixtures)
    run = audit_run.Run(root, root / REPORT)
    seed = [audit_run.RULE_LIVES, NEAP, None]
    key = audit_run.key_of(*seed)
    pair = [audit_run.RULE_LIVES, RULE, SPRING]
    name = audit_run.key_of(*pair)
    run.data = dict(scope=["documentation"], judgments={key: seed}, initial=[key], comparisons={})
    run.tests = ({}, set())
    line = [audit_run.RULE_LIVES, [dict(kind="terms", query="tide")]]
    monkeypatch.setattr(run, "good", lambda k: k == key)
    monkeypatch.setattr(run, "answers", lambda fp: [dict(further=[line])])
    calls = []

    def discover(*args, **kwargs):
        calls.append(match)
        return {name: pair}, None, None, None

    def terms(*args, **kwargs):
        return SimpleNamespace(places=[SimpleNamespace(path=match, first=3, last=3)], completeness="complete")

    monkeypatch.setattr(search, "search_of", lambda p: SimpleNamespace(terms=terms, close=lambda: None))
    monkeypatch.setattr(audit_selection, "judgments", discover)
    if already_listed:
        run.data["judgments"][name] = pair
        run.data["initial"].append(name)
        run.data["selection"] = dict(kind="deep", all=True)
    run.owe_further()
    run.owe_further()
    assert calls == ([] if already_listed else [match])
    assert set(run.data["judgments"]) == {name, key}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-candidate-satisfied")
def test_refuse_candidate_satisfied(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-candidate-satisfied"])
    run.join()
    assert any("line 1" in problem and "names no accepted finding" in problem for problem in run.data["refused"])
    assert not any(GUIDE in k for k, _ in share["kept"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-candidate-null")
def test_refuse_candidate_null(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-candidate-null"])
    run.join()
    assert any("line 1" in problem and "declines one with no reason" in problem for problem in run.data["refused"])
    assert not any(GUIDE in k for k, _ in share["kept"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-null")
def test_refuse_finding_null(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-null"])
    run.join()
    assert any("line 1" in problem and "a basis" in problem for problem in run.data["refused"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-numeric-query")
def test_refuse_numeric_query(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-numeric-query"])
    run.join()
    assert any("line 1" in problem and "a text query" in problem for problem in run.data["refused"])
    assert share["judgments"]["J2"][0] in run.data["unanswered"]


@pytest.fixture
def identical_queries(work, fixtures, monkeypatch):
    from types import SimpleNamespace
    import search
    root = tides(work, fixtures)
    calls = []

    def meaning(query, limit, narrowed=None):
        calls.append((query, limit, narrowed))
        return SimpleNamespace(places=[SimpleNamespace(path=STYLE, first=3, last=3, lineage="Tide Style")])

    engine = SimpleNamespace(meaning=meaning, close=lambda: None)
    monkeypatch.setattr(search, "search_of", lambda root: engine)
    monkeypatch.setattr(audit_run_comparison, "asked_of", lambda texts, passage: fixtures["tide-style"])
    texts = audit_run.Texts(root)
    callers = {GUIDE + ":3", GUIDE + ":7"}
    return root, texts, callers, calls


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_one_global_lookup_keeps_every_caller(identical_queries):
    root, texts, callers, calls = identical_queries
    assert audit_run.same_saying(root, texts, callers) == {(SPRING, RULE), (NEAP, RULE)}
    assert len(calls) == 1

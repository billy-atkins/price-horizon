"""Check relationships in the audit readings."""
import pytest
from audit_selection import _selection
import design_evidence
import sys
from audit_set import CHECKS, GUIDE, LIMITS, NEAP, READS, RULE, SPRING, STYLE, answer, audit_run, entry_script, project, started, tides


PAIR_READS = ("audit-run.md", "tide-pair-method", "tide-pair-families", "tide-style-method",
              "tide-limits", "tide-guide", "tide-style")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("complete, destination, target, other, connected", [
    (True, None, SPRING, RULE, False),
    (False, None, SPRING, RULE, True),
    (True, None, SPRING, "missing.md", True),
    (True, NEAP, SPRING, NEAP, True),
    *[(True, destination, RULE, passage, passage == SPRING)
      for destination in (STYLE, RULE, RULE + " [Name: hours]", STYLE + " § Another Section")
      for passage in (SPRING, NEAP)],
])
def test_citation_filter_needs_complete_evidence_in_both_directions(work, fixtures, complete, destination, target, other, connected):
    from audit_packages import Connections
    texts = audit_run.Texts(tides(work, fixtures))
    edges = [(GUIDE, 3, 3, destination)] if destination else []
    inventory = {"completeness": "complete", "edges": edges} if complete else {}
    assert Connections(texts, inventory).connected(target, other) == connected


def paired_run(work, fixtures, monkeypatch):
    """Give discovery a single possible match between the guide and its rule."""
    import audit_packages
    root = project(work, fixtures, {"tide-pair-method": CHECKS, "tide-pair-families": audit_run.READING_UNITS,
                                   "tide-style-method": audit_run.METHODS + "where-a-rule-lives.md",
                                   "tide-limits": LIMITS, "tide-guide": GUIDE, "tide-style": STYLE})

    def discovered(root, texts, scope, *args, **kwargs):
        job = (audit_run.RULE_LIVES, SPRING, RULE)
        listed = {audit_run.key_of(*job): job}
        texts.expected = set(listed)
        texts.subjects = {GUIDE, STYLE}
        return listed, design_evidence.evidence_revision(root), scope, {}

    monkeypatch.setattr(_selection, "judgments", discovered)
    monkeypatch.setattr(audit_packages, "inventory", lambda root: {"completeness": "complete", "edges": []})
    run, (share,) = started(root)
    return run, share


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*PAIR_READS)
def test_the_relationship_package_presents_only_the_matching_question(work, fixtures, monkeypatch):
    run, share = paired_run(work, fixtures, monkeypatch)
    root = run.root
    assert share["bundle"] == ["2.2", "passage-matching"]
    opening = "".join(audit_run.share_pieces(root, share["share"])[:share["package pieces"]])
    assert "candidate-equivalence" in opening and "rule-ownership" not in opening
    assignment = (root / share["share"]).read_text(encoding="utf-8")
    assert "## Checks" not in assignment and "## Candidates" not in assignment
    assert opening.startswith("Check: ") and "passage-matching" not in opening
    assert "Changed source (" not in assignment


@pytest.fixture
def reopened_ownership(work, fixtures, monkeypatch):
    run, share = paired_run(work, fixtures, monkeypatch)
    answer(run.root, share, fixtures["tide-relationship-same"])
    reopened = audit_run.Run(run.root, run.report)
    owner, = reopened.join()
    return reopened, owner


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*PAIR_READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-relationship-same")
def test_same_rule_unlocks_a_separate_owner_after_reopening_the_assignment(reopened_ownership):
    reopened, owner = reopened_ownership
    assert owner["bundle"] == ["2.1", "source-attribution"] and owner["factor"] == 1
    assert "rule-ownership" in audit_run.read_piece(reopened.root, owner["share"], 1)[1]


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*PAIR_READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-relationship-same")
def test_a_stale_relationship_leaves_ownership_open(reopened_ownership):
    reopened, owner = reopened_ownership
    question = next(iter(reopened.data["base obligations"]))
    reopened.boundaries[reopened.fp(question)] = 10**30
    assert reopened.packages.condition(owner["judgments"]["J1"][0]) == "open"


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*PAIR_READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-relationship-different")
def test_different_rules_close_ownership_without_claiming_a_reader_answer(work, fixtures, monkeypatch):
    run, share = paired_run(work, fixtures, monkeypatch)
    answer(run.root, share, fixtures["tide-relationship-different"])
    assert run.join() == []
    assert len(run.data["answered"]) == 1 and not run.data["unanswered"]
    assert list(run.data["inapplicable"].values()) == run.data["base obligations"]


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*PAIR_READS)
@pytest.mark.parametrize("key", [
    None,
    *[pytest.param(key, marks=pytest.mark.reads("audit-reader-answers.md", key))
      for key in ("tide-relationship-open", "tide-relationship-conflicting")],
])
def test_an_unresolved_relationship_leaves_both_questions_open(work, fixtures, monkeypatch, key):
    run, share = paired_run(work, fixtures, monkeypatch)
    answer(run.root, share, fixtures[key] if key else "")
    assert run.join() == []
    assert len(run.data["unanswered"]) == 2 and not run.data["answered"]


@pytest.mark.action("--show-share")
@pytest.mark.reports
@pytest.mark.reads(*READS)
def test_changed_session_stops_before_displaying_the_next_piece(work, fixtures, monkeypatch, capsys):
    from io import StringIO
    from types import SimpleNamespace
    run, (share,) = started(tides(work, fixtures))
    command = entry_script()
    guards = iter(["initial", "initial", "initial", "changed"])
    monkeypatch.setattr(command, "stream_guard", lambda *args: next(guards))
    monkeypatch.setattr(sys, "stdin", StringIO("1\n1\n"))
    result = command.show_share(SimpleNamespace(piece_stream=True), run.root, None, share["share"])
    output = capsys.readouterr().out
    assert result == 1 and output.count("Piece 1 of ") == 1 and "changed before retrieval" in output


@pytest.fixture(params=["audit_run", "audit_selection"])
def changed_reader(work, monkeypatch, request, fixtures):
    from pathlib import Path
    import runtime
    from audit_selection import _comparison

    library = work / ".ai/skills/lib/spec-of-record"
    for package in ("audit_run", "audit_selection"):
        child = library / package / "_reader.py"
        child.parent.mkdir(parents=True)
        child.write_text(fixtures["tide-reader-first"], encoding="utf-8")
    monkeypatch.setattr(audit_run, "__file__", str(library / "audit_run/__init__.py"))
    monkeypatch.setattr(_comparison, "__file__", str(library / "audit_selection/_reader.py"))
    monkeypatch.setenv("SPEC_OF_RECORD_GENERATION", str(work))
    monkeypatch.setattr(runtime, "active", lambda: work)
    monkeypatch.setattr(runtime, "executable", lambda generation: Path(sys.executable))
    (work / "share.receipt").touch()
    return library / request.param / "_reader.py"


READER_VERSIONS = pytest.mark.reads("audit-run.md", "tide-reader-first", "tide-reader-second")


@READER_VERSIONS
def test_stream_guard_tracks_each_package_even_with_matching_filenames(work, changed_reader, fixtures):
    command = entry_script()
    guard = command.stream_guard(work, "share.md")
    changed_reader.write_text(fixtures["tide-reader-second"], encoding="utf-8")
    assert command.stream_guard(work, "share.md") != guard


@READER_VERSIONS
def test_checker_identity_tracks_each_package_even_with_matching_filenames(changed_reader, fixtures):
    from audit_selection import _comparison

    # Each new command computes the checker identity once in its own process.
    fresh_reading = _comparison.checker_reading.__wrapped__
    reading = fresh_reading()
    changed_reader.write_text(fixtures["tide-reader-second"], encoding="utf-8")
    assert fresh_reading() != reading

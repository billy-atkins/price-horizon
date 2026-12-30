"""Check script evidence in the audit readings."""
import pytest
import audit_selection
from audit_selection import _selection
import design_evidence
from audit_set import CLOCK_CHANGE, CLOCK_CODE, GUIDE, HOME, PAIRS, READS, REPORT, RULE, SPRING, TESTS, audit_run, committed, keys, project, started, tides


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-clock-dispatch", "tide-clock-option")
def test_a_parser_option_includes_the_dispatch_called_beside_the_parser(work, fixtures):
    import audit_evidence
    root = project(work, fixtures, {"tide-clock-dispatch": CLOCK_CODE, "tide-clock-option": GUIDE})
    selection = audit_evidence.select_script(audit_run.Texts(root), CLOCK_CODE, [GUIDE + ":3"], None)
    assert selection.current >= {4, 5, 6, 7, 10, 11, 14, 15}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
def test_support_needs_the_named_part_even_when_the_section_exists(work, fixtures):
    texts = audit_run.Texts(project(work, fixtures, {"tide-construct-readings": GUIDE}))
    with pytest.raises(ValueError, match="support names no keyed part"):
        audit_run.support_at(texts, GUIDE + " § Terms [Word: Ferry]")


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--join-answers")
@pytest.mark.reads("audit-run.md", "tide-clock-option")
@pytest.mark.parametrize("name, taken", [
    pytest.param("Dockerfile", True, marks=pytest.mark.passes),
    pytest.param("web/Dockerfile", True, marks=pytest.mark.passes),
    pytest.param("Makefile", False, marks=pytest.mark.reports),
    pytest.param("Dockerfile:1-2", False, marks=pytest.mark.reports),
    pytest.param("web/Dockerfile:1-2", False, marks=pytest.mark.reports),
    pytest.param("web", False, marks=pytest.mark.reports),
])
def test_support_takes_a_root_file_as_one_in_a_folder_and_nothing_that_is_no_citation(work, fixtures, name, taken):
    root = project(work, fixtures, {"tide-clock-option": "Dockerfile"})
    (root / "web").mkdir()
    (root / "web/Dockerfile").write_text(fixtures["tide-clock-option"], encoding="utf-8")
    texts = audit_run.Texts(root)
    if taken:
        assert audit_run.support_at(texts, name)[0] == name
    else:
        with pytest.raises(ValueError, match="support needs a citation"):
            audit_run.support_at(texts, name)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.parametrize("key, collision", [
    pytest.param(key, collision, marks=pytest.mark.reads("audit-run.md", key))
    for key, collision in [("tide-fixture-tests", False), ("tide-colliding-links", True)]
])
def test_repeated_test_lines_keep_their_file_and_line_numbers(work, fixtures, key, collision):
    import audit_evidence
    texts = audit_run.Texts(work)
    paths = [TESTS, TESTS + ".copy"]
    body = fixtures[key].splitlines()
    for path in paths:
        texts.held[path] = body
    rows = audit_run.printed(texts, {path: [1, len(body)] if collision else [2] for path in paths})
    expected = rows.copy() if collision else [
        rows[0], (TESTS, "2: ⟦1⟧ " + body[1]), rows[2], (paths[1], "2: ⟦1⟧")]
    assert audit_evidence.fixture_lines(rows) == expected


PARSER_READS = ("audit-run.md", *PAIRS, "tide-parser-before", "tide-parser-after", "tide-clock-claim",
                "tide-clock-entry", "tide-pair-families")


@pytest.fixture
def script_comparison(work, fixtures, monkeypatch):
    skill = ".ai/skills/port/SKILL.md"
    entries = [f".ai/skills/{name}/scripts/{name}.py" for name in ("port", "ferry")]
    root = project(work, fixtures, {**PAIRS, "tide-pair-families": audit_run.READING_UNITS,
                                    "tide-parser-before": CLOCK_CODE, "tide-clock-claim": skill})
    for entry in entries:
        (root / entry).parent.mkdir(parents=True, exist_ok=True)
        (root / entry).write_text(fixtures["tide-clock-entry"], encoding="utf-8")
    base = committed(root)
    project(work, fixtures, {"tide-parser-after": CLOCK_CODE})
    claim = skill + ":3"
    earlier = audit_run.EARLIER + base + audit_run.DEPENDING
    job = (HOME, CLOCK_CODE, earlier)
    key = audit_run.key_of(*job)

    def discover(root, texts, scope, *args, **kwargs):
        texts.expected = {key}
        texts.subjects = design_evidence.scoped_evidence_sources(root, scope, set())[0]
        texts.dependents[CLOCK_CODE] = [claim]
        return {key: job}, design_evidence.evidence_revision(root), scope, {key: [[HOME, CLOCK_CODE, claim]]}

    monkeypatch.setattr(_selection, "judgments", discover)
    monkeypatch.setattr(audit_selection, "methods", lambda root, texts: {HOME: ([RULE], texts.text(RULE), [])})
    run, (share,) = started(root, base)
    return run, share, job, skill, entries


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*PARSER_READS)
def test_a_script_citation_keeps_the_claim_and_every_change_but_skips_unrelated_definitions(script_comparison):
    run, share, _, skill, entries = script_comparison
    output = "\n".join(audit_run.share_pieces(run.root, share["share"]))
    assert all(text in output for text in ("def main(", "COMMANDS =", "def display(", "def dock(", "def lamp(",
                                           "def chime(", "def bell(", "def reading(", "--help", *entries))
    assert "def sunrise(" not in output and "def unrelated(" not in output
    assert share["ranges"]["source"][skill] == [(3, 3)]
    assert share["revision maps"]["J1"]["removed"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*PARSER_READS)
def test_the_script_citation_selects_the_module(script_comparison):
    run, _, _, skill, _ = script_comparison
    claim = skill + ":3"
    assert audit_run.cited_parts(run.root, run.texts, {(CLOCK_CODE, claim)}) == [(CLOCK_CODE, claim)]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*PARSER_READS)
def test_the_script_citation_needs_no_part_pairs(script_comparison):
    run, _, _, skill, _ = script_comparison
    assert not audit_run.part_pairs(run.texts, HOME, CLOCK_CODE, skill + ":3")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*PARSER_READS)
@pytest.mark.parametrize("check, line, expected", [
    (HOME, 3, True), (HOME, 4, False), (HOME, 5, False), ("Skill form", None, False), (HOME, None, False),
])
def test_only_a_specific_interface_claim_gets_a_script_reading(script_comparison, check, line, expected):
    run, _, job, skill, _ = script_comparison
    if line is None and check == HOME:
        run.texts.dependents[CLOCK_CODE].append(skill + ":4")
    place = skill + ":" + str(line) if line else job[2]
    assert bool(run.texts.script_reading(check, CLOCK_CODE, place)) == expected


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*PARSER_READS)
@pytest.mark.reads("audit-run.md", "tide-clock-unused-entry")
def test_a_changed_entry_invalidates_the_script_answer(script_comparison, fixtures, work):
    run, _, job, skill, entries = script_comparison
    claim = skill + ":3"
    original = audit_run.fingerprint(run.texts, run.held, *job)
    project(work, fixtures, {"tide-clock-unused-entry": entries[1]})
    revised = audit_run.Texts(run.root)
    revised.dependents[CLOCK_CODE] = [claim]
    assert audit_run.fingerprint(revised, run.held, *job) != original


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *PAIRS, "tide-clock-context-before", "tide-clock-context-after", "tide-pair-families")
def test_an_oversized_script_comparison_stays_whole_or_unanswered(work, fixtures, monkeypatch):
    root = project(work, fixtures, {**PAIRS, "tide-pair-families": audit_run.READING_UNITS,
                                    "tide-clock-context-before": CLOCK_CODE})
    base = committed(root)
    project(work, fixtures, {"tide-clock-context-after": CLOCK_CODE})
    job = (audit_run.HOME_HOLDS, CLOCK_CODE, audit_run.EARLIER + base + audit_run.DEPENDING)
    key = audit_run.key_of(*job)

    def discover(root, texts, scope, *args, **kwargs):
        texts.expected = {key}
        texts.subjects = design_evidence.scoped_evidence_sources(root, scope, set())[0]
        texts.dependents[CLOCK_CODE] = [RULE]
        return {key: job}, design_evidence.evidence_revision(root), scope, {key: [[job[0], CLOCK_CODE, RULE]]}

    monkeypatch.setattr(_selection, "judgments", discover)
    monkeypatch.setattr(audit_selection, "methods", lambda root, texts: {job[0]: ([RULE], texts.text(RULE), [])})
    monkeypatch.setattr(audit_selection, "limits", lambda root: (100000, 1.5, 1))
    _, (whole,) = started(root, base, report=REPORT.replace("tides", "whole"))
    assert whole["ranges"]["source"][CLOCK_CODE] == [(1, len(fixtures["tide-clock-context-after"].split("\n")))]
    limit = whole["entry"] + whole["body"]
    monkeypatch.setattr(audit_selection, "limits", lambda root: (limit, 1.5, 1))
    run, shares = started(root, base)
    assert not shares and run.owed() == [key]
    assert run.data["size blocks"][key]["body"] == whole["body"]
    assert run.data["size blocks"][key]["over"] > 0


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-skill-form", "tide-limits", "tide-style",
                   "tide-clock-context-before", "tide-clock-context-after", "tide-clock-callers")
def test_revision_map_keeps_the_module_context_and_every_change(work, fixtures):
    import audit_evidence
    root = project(work, fixtures, {**{k: v for k, v in CLOCK_CHANGE.items() if v != CLOCK_CODE},
                                    "tide-clock-context-before": CLOCK_CODE})
    base = committed(root)
    project(work, fixtures, {"tide-clock-context-after": CLOCK_CODE})
    texts = audit_run.Texts(root)
    audit_run.judgments(root, texts, ["skills"], base)
    place = audit_run.EARLIER + base + audit_run.DEPENDING
    now = dict(enumerate(texts.lines(CLOCK_CODE), 1))
    _, old = texts.earlier_lines(base, CLOCK_CODE, "pair")
    _, prior, mapping, _ = audit_evidence.comparison(texts, audit_run.HOME_HOLDS, CLOCK_CODE, place, base, "pair")
    assert mapping["current"] == [[1, len(now)]]
    assert mapping["prior"] == [[1, len(old)]]
    rebuilt = dict(prior)
    for a, b, c, d in mapping["same"]:
        assert b - a == d - c
        rebuilt.update({c + i - a: now[i] for i in range(a, b + 1)})
    assert rebuilt == old


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-repeated-links")
def test_repeated_citations_expand_to_the_exact_original_lines(fixtures):
    import audit_evidence
    ref = "[`" + SPRING + "`](/" + GUIDE + "#spring-tides)"
    local = "[`§ Tide Guide § Spring Tides`](#spring-tides)"
    source = fixtures["tide-repeated-links"].splitlines()
    key, compact = audit_evidence.citation_key(source)
    assert len(key) == 2 and set(key.values()) == {ref, local}
    for short, full in key.items():
        compact = [line.replace(short, full) for line in compact]
    assert compact == source


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-colliding-links")
def test_an_existing_abbreviation_prevents_compaction(fixtures):
    import audit_evidence
    source = fixtures["tide-colliding-links"].splitlines()
    assert audit_evidence.citation_key(source) == ({}, source)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_oversized_work_waits_for_a_changed_allowance(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    limits = audit_run.limits(root)
    monkeypatch.setattr(audit_selection, "limits", lambda root: (1, 1.5, 1))
    run, shares = started(root)
    blocked = set(run.owed())
    assert not shares and blocked and blocked == set(run.data["size blocks"])
    for detail in run.data["size blocks"].values():
        assert detail["fixed_excess"] == detail["entry"]
        assert detail["target"] + detail["earlier"] + detail["companions"] == detail["body"]
    assert not run.pack() and run.data["pass"] == 1
    assert len(run.data["oversized"]) == len(blocked)
    monkeypatch.setattr(audit_selection, "limits", lambda root: limits)
    retry = run.pack()
    assert set(keys(retry)) == blocked and all(s["factor"] == 1 for s in retry)
    assert not run.data["size blocks"] and not run.data["unanswered"]

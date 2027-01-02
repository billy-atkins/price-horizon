"""Choose readings and share evidence between assignments."""
from itertools import combinations
import pytest
HARBOR = "specs/harbor/posting.md"
import design_evidence
from audit_set import CHECKS, LIMITS, METHOD, SUMMARY
from audit_set import audit_run, project
import audit_run._assignments as audit_run_assignments
import audit_selection._comparison as audit_run_comparison
import audit_selection
from audit_set import (
    ALL, CITED, CLOCK, CLOCK_CHANGE_READS, CLOCK_CODE, CLOCK_READS, CLOCK_USERS, COPY, FIXTURE_FILE, GUIDE,
    HIGH, HOME, KEY, LOW, NEAP, NOTES, OF_HIGH, OVER_RULE, PAIRS, PASSAGE, READS, REPORT, RULE, SKILL_FOLDER,
    SPRING, STYLE, TESTS, WITH_TESTS, answer, changed_clock, committed, ended, fixture_judgments, keys, named,
    started, tides, with_a_copy,
)

OPTIONS = ["architecture", "citation-support", "index-descriptions", "repeated-rules", "skill-scripts", "tests-and-fixtures"]
READINGS = pytest.mark.parametrize("additions", [
    *[pytest.param(c, id="+".join(c) or "standard") for n in range(len(OPTIONS) + 1) for c in combinations(OPTIONS, n)],
    pytest.param(None, id="all"),
])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@READINGS
def test_each_depth_gives_its_own_questions_without_changing_the_files(work, additions, fixtures):
    expected = {
        ("Finished style", GUIDE): None,
        (SUMMARY, HARBOR): "architecture",
        ("Index descriptions", HARBOR): "index-descriptions",
        (HOME, GUIDE): "citation-support",
        ("Where a rule lives", GUIDE): "repeated-rules",
        ("Skill form", ".ai/skills/audit-specs/SKILL.md"): None,
        ("Skill form", ".ai/skills/lib/spec-of-record/time.py"): "skill-scripts",
        (HOME, ".ai/skills/lib/spec-of-record/time.py:4"): "skill-scripts",
        ("Skill form", FIXTURE_FILE): "tests-and-fixtures",
        (HOME, TESTS + ":3"): "tests-and-fixtures",
    }
    choice = audit_run.Selection(work, "deep" if additions != () else None, additions or (), additions is None)
    root = tides(work, fixtures)
    inventory = design_evidence.independent_readings(root, ["documentation"], selection=choice)
    assert inventory["Scope membership"] == {GUIDE, STYLE}
    assert choice.options == OPTIONS
    assert {q for q in expected if choice.includes(*q)} == {
        q for q, reading in expected.items() if not reading or additions is None or reading in additions}


@pytest.mark.action("--pack-shares")
@pytest.mark.reports
@pytest.mark.parametrize("choice", [
    {"depth": "full"}, {"depth": "deep"}, {"include": ["citation-support"]},
    {"depth": "deep", "include": ["missing"]}, {"depth": "standard", "targeted": True},
    {"depth": "deep", "include": ["citation-support"], "all_options": True},
])
def test_an_invalid_reading_is_never_a_smaller_audit(work, choice):
    with pytest.raises(ValueError):
        audit_run.Selection(work, **choice)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide",
                   "tide-notes-citing", "tide-follow-ups")
def test_a_request_keeps_its_files_and_only_prepares_selected_comparisons(work, fixtures, monkeypatch):
    root = project(work, fixtures, NOTES)
    with monkeypatch.context() as patch:
        patch.setattr(audit_run_comparison, "cited_parts", lambda *args: pytest.fail("unrequested lookup"))
        routine, _ = audit_run.start(root, REPORT, ["documentation"])
    deep, _ = audit_run.start(root, ".ai/tmp/audit-specs/added.md", ["documentation"],
                              depth="deep", include=["citation-support"])
    assert deep.data["files"] == routine.data["files"] and STYLE in deep.data["files"]
    assert [HOME, CITED, PASSAGE] in deep.data["judgments"].values()
    assert not any(j[0] == HOME for j in routine.data["judgments"].values())


def overlapping_share(work, fixtures, monkeypatch):
    import json
    root = tides(work, fixtures)
    sample = json.loads(fixtures["tide-overlapping-input"])
    run, _ = started(root)
    check = "Finished style"
    units = [sample["source"] + ":%d-%d" % tuple(pair) for pair in sample["current"]]
    run.data["judgments"] = {KEY + u: [check, u, None] for u in units}
    monkeypatch.setattr(audit_selection, "PIECE", 300)
    share, = run.pack()
    return run, share, units, sample


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-overlapping-input")
def test_overlapping_judgments_fit_and_keep_each_address(work, fixtures, monkeypatch):
    run, share, units, sample = overlapping_share(work, fixtures, monkeypatch)
    assert keys([share]) == sorted(KEY + u for u in units)
    assert share["entry"] + share["body"] * (1 + share["work"]) / share["factor"] <= share["limit"]
    assert sample["distinct_current_lines"] == sum(last - first + 1 for first, last in share["ranges"]["source"][GUIDE])


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-overlapping-input")
def test_each_piece_reuses_the_packed_lines_without_redelivery(work, fixtures, monkeypatch):
    run, share, units, sample = overlapping_share(work, fixtures, monkeypatch)
    monkeypatch.setattr(audit_run_assignments, "delivery", lambda *args: pytest.fail("a second delivery"))
    pieces = [audit_run.read_piece(run.root, share["share"], n)[1] for n in range(1, share["pieces"] + 1)]
    assert len(pieces) > 1
    shown = "\n".join(pieces)
    assert shown.count("== %s, lines 1-6" % GUIDE) == 1


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-overlapping-input")
def test_overlapping_comparisons_deliver_earlier_lines_once(work, fixtures, monkeypatch):
    run, share, units, sample = overlapping_share(work, fixtures, monkeypatch)
    monkeypatch.undo()
    earlier = sample["earlier"]
    old = audit_run.Texts(run.root)
    old.held[GUIDE] = [""] * (earlier[0][0] - 1) + sample["earlier_text"]
    run.texts.before["original", GUIDE] = old
    monkeypatch.setattr(run.texts, "earlier_lines", lambda *_: (GUIDE, dict(enumerate(sample["earlier_text"], earlier[0][0]))))
    old_place = audit_run.EARLIER + "original"
    for key, _ in share["judgments"].values():
        run.data["judgments"][key][2] = old_place
    pieces, index, _, _ = audit_run.delivery(run.texts, run.data, share, run.held)
    assert "\n".join(pieces).count("\n".join(sample["earlier_text"])) == 1
    assert any("reuse earlier lines from" in line for line in index)
    assert share["ranges"]["earlier"]["original:" + GUIDE] == [tuple(pair) for pair in earlier]
    assert len(sample["earlier_text"]) == sample["distinct_earlier_lines"]


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares", "--show-share")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--show-share", "shares-cover-owed-questions")
@pytest.mark.reads(*READS)
def test_a_changed_piece_is_not_a_valid_delivery(work, fixtures):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    part = (root / share["share"]).with_suffix(".pieces") / "1"
    part.write_bytes(part.read_bytes()[:-1])
    with pytest.raises(ValueError, match="prepared reading"):
        audit_run.read_piece(root, share["share"], 1)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares", "--join-answers")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style")
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-time-repaired", "ferry-guide-two-crossings")
@pytest.mark.reads("audit-reader-answers.md", "tide-citation-support", "tide-answers-satisfied")
def test_lost_support_reopens_an_unchanged_question_and_uses_the_original_base(work, fixtures):
    root = tides(work, fixtures, ferry_time_repaired=GUIDE)
    run, (share,) = started(root)
    answer(root, share, fixtures[ALL].rstrip() + "\n" + fixtures["tide-citation-support"])
    assert not run.join() and run.good(KEY + RULE)
    (root / GUIDE).write_text(fixtures["ferry-guide-two-crossings"], encoding="utf-8")
    check, shares = audit_run.start(root, ".ai/tmp/audit-specs/repair.md", [], verify=REPORT)
    assert check.data["base revision"] == run.data["revision"]
    assert KEY + RULE in keys(shares)
    assert check.data["prior"]["path"] == REPORT


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "ferry-unlisted-obligation")
def test_a_run_declaring_no_work_cannot_replace_a_prepared_inventory(work, fixtures):
    import json
    file = work / "earlier.md"
    invalid = json.loads(fixtures["ferry-unlisted-obligation"])
    file.write_text(fixtures["ferry-unlisted-obligation"], encoding="utf-8")
    audit_run.seal_report(file, invalid)
    assert not audit_run.reconciled(file, invalid)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--join-answers")
@pytest.mark.reports
def test_emptying_a_prepared_inventory_invalidates_its_discovery_proof(work):
    file = work / "earlier.md"
    file.touch()
    key = KEY + RULE
    partial = dict(initial=[key], judgments={key: ["Finished style", RULE, None]}, answered={}, covered=[],
                   unanswered={key: {}}, **{"complete inventory": True})
    partial["discovery"] = audit_run.discovery_proof(partial)
    audit_run.seal_report(file, partial)
    assert audit_run.reconciled(file, partial)
    partial.update(initial=[], judgments={}, unanswered={})
    audit_run.seal_report(file, partial)
    assert not audit_run.reconciled(file, partial)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied", "tide-answers-satisfied-over-the-rule")
def test_answering_the_rest_after_starting_again_never_restores_older_answers(work, fixtures):
    root = tides(work, fixtures)
    ended(root, fixtures)
    again, (share,) = started(root, afresh=True, report=".ai/tmp/audit-specs/again.md")
    answer(root, share, fixtures[OVER_RULE])
    second, = again.join()
    answer(root, second)
    assert not again.join()
    resumed, shares = started(root, report=".ai/tmp/audit-specs/rest.md")
    assert resumed.good(KEY + RULE)
    assert keys(shares) == [KEY + NEAP, KEY + SPRING]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.parametrize("kind", ("terms", "pattern", "citers", "lines", "meaning", "cited sections", "code structure"))
def test_each_further_search_keeps_its_own_meaning(kind):
    class Requests:
        def __getattr__(self, name):
            return lambda *args: (name, args)

    query = "function read" if kind == "code structure" else "tide"
    expected = {"cited sections": (), "code structure": ("function", "read")}.get(kind, (query,))
    assert audit_run.search_result(Requests(), {"kind": kind, "query": query}) == (kind.replace(" ", "_"), expected)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *PAIRS, "tide-clock-citing-the-style", "tide-notes-citing")
@READINGS
def test_an_exhaustive_inventory_keeps_an_outside_caller_without_adding_its_file(work, fixtures, additions):
    root = project(work, fixtures, dict(PAIRS, **{"tide-clock-citing-the-style": CLOCK_CODE,
                                                "tide-notes-citing": "docs/notes.md"}))
    choice = audit_run.Selection(root, "deep" if additions or additions is None else None,
                                 additions or (), additions is None)
    texts = audit_run.Texts(root)
    actual = audit_run.judgments(root, texts, ["documentation"], selection=choice)[0]
    expected = set()
    if additions is None or "skill-scripts" in additions:
        expected.update(CLOCK_CODE + ":" + span for span in ("1-21", "6-8", "12-14", "18-21"))
    if additions is None or "citation-support" in additions:
        expected.add(PASSAGE)
    assert {place for check, unit, place in actual.values() if check == HOME and unit == CITED} == expected
    assert STYLE in texts.subjects and CLOCK_CODE not in texts.subjects


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
@pytest.mark.reads("audit-run.md", "harbor-high-reader")
def test_removing_one_consumer_still_checks_the_fixture_with_its_remaining_reader(work, fixtures):
    root = project(work, fixtures, CLOCK)
    base = committed(root)
    project(work, fixtures, {"harbor-high-reader": TESTS})
    still_read = {pair for pair in OF_HIGH if "test_a_high" in pair}
    assert fixture_judgments(root, base, still_read) == [(HIGH, WITH_TESTS), (LOW, "")]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied", "tide-answers-further-search-with-no-query")
def test_a_refused_dependency_keeps_an_otherwise_satisfied_judgment_open(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[ALL].rstrip() + "\n" + fixtures["tide-answers-further-search-with-no-query"])
    assert not run.join()
    assert set(run.data["unanswered"]) == set(run.data["judgments"]) and run.data["refused"]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "split-support")
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_one_reader_distinguishes_locations_and_only_changed_support_reopens(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    group = named(share, RULE)
    answer(root, share, fixtures["split-support"].replace("LEFT", group + ".1").replace("RIGHT", group + ".2"))
    assert not run.join() and not run.data["unanswered"]
    assert run.data["readers"] == [[share["share"], 4, 0]]
    assert len(run.data["shares"]) == 1
    loaded = audit_run.Run(root, root / REPORT)
    assert loaded.good(KEY + RULE) and loaded.good(KEY + COPY)
    for unit, support in [(RULE, SPRING), (COPY, NEAP)]:
        one, = loaded.answers(loaded.fp(KEY + unit))
        assert one["support"][0][0] == support and one["share"] == share["share"]
    assert not started(root, report=".ai/tmp/audit-specs/unchanged.md")[1]
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8")
    after, shares = started(root, report=".ai/tmp/audit-specs/after.md")
    assert after.good(KEY + RULE) and KEY + COPY in keys(shares)
    assert KEY + RULE not in keys(shares)


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "spring-support")
def test_support_without_a_verdict_cannot_create_another_assignment(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["spring-support"].replace("LEFT", named(share, RULE)))
    assert not run.join()
    assert run.data["ended"] and len(run.data["shares"]) == 1
    assert run.data["added"] == 0 and set(run.data["unanswered"]) == set(run.data["judgments"])


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "split-retry")
@pytest.mark.parametrize("problem", [
    pytest.param(key, marks=pytest.mark.reads("audit-reader-answers.md", key))
    for key in ("split-missing", "split-open", "split-unresolved")])
def test_only_one_unsettled_location_needs_another_pass(work, fixtures, problem):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    group = named(share, RULE)
    answer(root, share, fixtures[problem].replace("LEFT", group + ".1").replace("RIGHT", group + ".2"))
    retry, = run.join()
    assert retry["pass"] == 2 and retry["factor"] == 0.5
    assert keys([retry]) == [KEY + COPY] and run.good(KEY + RULE)
    assert run.data["readers"] == [[share["share"], 3, 1]]
    answer(root, retry, fixtures["split-retry"])
    loaded = audit_run.Run(root, root / REPORT)
    assert not loaded.join() and not loaded.data["unanswered"]
    assert loaded.data["readers"][-1] == [retry["share"], 1, 0]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "location-finding")
def test_a_local_finding_stays_at_its_location_after_an_unchanged_rerun(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    group = named(share, RULE)
    answer(root, share, fixtures["location-finding"].replace("LEFT", group + ".1").replace("RIGHT", group + ".2"))
    assert not run.join() and set(run.data["findings"]) == {KEY + COPY}
    again, shares = started(root, report=".ai/tmp/audit-specs/reuse.md")
    assert not shares and not again.join()
    assert set(again.data["findings"]) == {KEY + COPY} and again.good(KEY + RULE)


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
def test_a_file_added_after_packing_refuses_the_join_even_before_answers(work, fixtures):
    root = tides(work, fixtures)
    run, _ = started(root)
    (root / "docs/styles.md").write_text(fixtures["tide-style"], encoding="utf-8")
    with pytest.raises(ValueError, match="files changed since packing"):
        run.join()
    assert not run.report.exists()


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-style-revised", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_an_unanswered_repair_survives_another_comparison_with_the_original(work, fixtures):
    root = tides(work, fixtures)
    first, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert not first.join() and KEY + RULE in first.data["findings"]
    (root / STYLE).write_text(fixtures["tide-style-revised"], encoding="utf-8")
    second, shares = audit_run.start(root, ".ai/tmp/audit-specs/second.md", [], verify=REPORT)
    for share in shares:
        answer(root, share)
    assert not second.join() and "undecided" in next(iter(second.data["repairs"].values()))
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8")
    third, shares = audit_run.start(root, ".ai/tmp/audit-specs/third.md", [], verify=second.report)
    assert third.data["base revision"] == first.data["revision"]
    assert {KEY + RULE, KEY + NEAP} <= set(keys(shares))
    assert set(third.data["prior"]["issues"]) == set(second.data["repairs"])


@pytest.mark.action("--pack-shares")
@pytest.mark.reports
@pytest.mark.reads(*READS)
def test_missing_fresh_start_evidence_cannot_restore_earlier_answers(work, fixtures):
    root = tides(work, fixtures)
    fresh, _ = started(root, afresh=True)
    fresh.boundary_file.unlink()
    with pytest.raises(ValueError, match="fresh start record"):
        started(root, report=".ai/tmp/audit-specs/resume.md")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_equal_words_in_different_reading_contexts_keep_their_own_answers(work, fixtures):
    root = tides(work, fixtures)
    target = SKILL_FOLDER + "SKILL.md"
    project(work, fixtures, {"tide-style": target})
    run, _ = started(root)
    check = "Finished style"
    assert run.fp(KEY + RULE) != audit_run.fingerprint(run.texts, run.held, check, target + " § Tide Style", None)
    run.prints.clear()
    run._candidates = {STYLE: [(3, [check], "a new style candidate")]}
    assert run.fp(KEY + RULE) != audit_run.fingerprint(run.texts, run.held, check, RULE, None)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-reader-answers.md", key))
    for key in ("except-object", "except-string", "except-boolean", "except-number", "except-null")
])
def test_a_satisfaction_exception_list_must_be_an_array(work, fixtures, key):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[key])
    assert not run.join()
    assert run.data["refused"] == [share["answers"] + " line 1: except must be an array of judgments"]
    assert {KEY + SPRING, KEY + NEAP} <= set(run.data["unanswered"])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "harbor-lost-import")
def test_the_earlier_import_links_a_surviving_caller_to_its_changed_clock(work, fixtures):
    root, base = changed_clock(work, fixtures)
    project(work, fixtures, {"harbor-lost-import": CLOCK_USERS})
    texts = audit_run.Texts(root)
    audit_run.judgments(root, texts, ["skills"], base)
    assert texts.callers[CLOCK_USERS + "::read_tide"] == [CLOCK_CODE + "::tide"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "harbor-clock-alias", "station-clock-export", "tide-clock-after")
def test_a_reexported_module_alias_keeps_the_clock_as_a_possible_target(work, fixtures):
    root = project(work, fixtures, {"harbor-clock-alias": CLOCK_USERS, "station-clock-export": ".ai/skills/lib/spec-of-record/station.py",
                                    "tide-clock-after": CLOCK_CODE})
    changed = {"tide": {CLOCK_CODE + "::tide"}}
    references = audit_run.script_references(audit_run.Texts(root), CLOCK_USERS, changed)
    assert (5, changed["tide"]) in list(references)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-family-style-check", "tide-style-method", "tide-limits", "tide-style",
                   "tide-pair-families")
def test_checks_in_the_same_family_keep_separate_judgments_in_one_bundle(work, fixtures):
    root = project(work, fixtures, {"tide-family-style-check": CHECKS, "tide-style-method": METHOD,
                                    "tide-limits": LIMITS, "tide-style": STYLE, "tide-pair-families": audit_run.READING_UNITS})
    run, (share,) = started(root)
    assert share["bundle"] == ["1", "style"]
    assert set(share["judgments"]) == {"J1", "J2"}
    assert {tuple(run.packages.routes[key][2]) for key in keys([share])} == {("drafting-residue",), ("stated-reason",)}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "python-citation-example")
def test_reading_a_script_uses_only_annotations_outside_python_strings(work, fixtures):
    root = project(work, fixtures, {"python-citation-example": CLOCK_CODE})
    assert list(audit_selection.Texts(root).annotation_lines(CLOCK_CODE)) == [5]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "quoted-javascript")
def test_audit_and_search_agree_on_javascript_comment_lines(work, fixtures):
    path = "code/clock.js"
    root = project(work, fixtures, {"quoted-javascript": path})
    texts = audit_selection.Texts(root)
    assert texts.parse(path)[3] == {4}
    assert set(texts.annotation_lines(path)) == {4}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-pair-families", "tide-clock-citing-the-style", "tide-style", "tide-guide")
def test_a_script_behavior_reading_includes_the_requirement_cited_by_the_function(work, fixtures):
    from types import SimpleNamespace
    import audit_packages
    root = project(work, fixtures, {"tide-clock-citing-the-style": CLOCK_CODE, "tide-style": STYLE, "tide-guide": GUIDE})
    method = audit_run.SKILL_FORM
    job = [method, CLOCK_CODE + "::hour", ""]
    key = audit_run.key_of(*job)
    route = ["2.1", "script-behavior", ["script-follows-the-canon"], method, ""]
    data = {"judgments": {key: job}, "routes": {key: route}}
    record = {"share": REPORT, "judgments": {"J1": (key, "")}, "bundle": route[:2]}
    held = {method: ([SPRING], "", [])}
    texts = audit_run.Texts(root)
    plan = audit_packages.Families(SimpleNamespace(root=root, texts=texts, data=data, held=held), fixtures["tide-pair-families"])
    pieces, _, _, _ = audit_run.delivery(texts, data, record, held, plan=plan)
    evidence = "\n".join(pieces)
    assert "def hour(time):" in evidence
    assert fixtures["tide-style"].splitlines()[-1] in evidence


COAST = pytest.mark.reads("rule-checks.md", "coast-coverage", "coast-rules", "shoal-former", "reef-former", "shoal-current")


def changed_shoal(work, fixtures):
    root = tides(work, fixtures)
    (root / CHECKS).write_text(fixtures["coast-coverage"], encoding="utf-8")
    groups = root / "specs/methodology/rule-checks"
    groups.mkdir(parents=True, exist_ok=True)
    (root / "specs/AGENTS.md").write_text(fixtures["coast-rules"], encoding="utf-8")
    (groups / "reef.md").write_text(fixtures["reef-former"], encoding="utf-8")
    shoal = groups / "shoal.md"
    shoal.write_text(fixtures["shoal-former"], encoding="utf-8")
    base = committed(root)
    shoal.write_text(fixtures["shoal-current"], encoding="utf-8")
    return root, base


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("rule-checks.md", "shoal-repeated")
@pytest.mark.parametrize("line", [7, 9])
def test_editing_only_the_second_reference_selects_its_owner(fixtures, line):
    from audit_selection import _selection
    path = "specs/methodology/shoal.md"
    edits = {path: ((fixtures["shoal-repeated"], {line}),)}
    assert _selection.changed_check_owners(edits) == {path + " § Shoal"}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@COAST
def test_fresh_targeted_selection_keeps_only_the_affected_owner(work, fixtures):
    from audit_selection import _selection, _texts
    root, base = changed_shoal(work, fixtures)
    questions = _selection.judgments(root, _texts.Texts(root), ["core-canon"], base)[0]
    assert {unit for check, unit, place in questions.values() if check == "Skill form" and not place} == {
        "specs/AGENTS.md § Coast § Shoal"}


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@COAST
@pytest.mark.reads("rule-checks.md", "shoal-later")
@pytest.mark.parametrize("name,unchanged", [("Shoal", False), ("Reef", True)])
def test_changed_check_affects_only_the_evidence_of_its_owner(work, fixtures, name, unchanged):
    from audit_selection import _texts
    root, _ = changed_shoal(work, fixtures)
    unit = "specs/AGENTS.md § Coast § " + name
    held = {"Skill form": ([], "same method", [])}
    before = _texts.fingerprint(_texts.Texts(root), held, "Skill form", unit, None)
    group = root / "specs/methodology/rule-checks/shoal.md"
    group.write_text(fixtures["shoal-later"], encoding="utf-8")
    after = _texts.fingerprint(_texts.Texts(root), held, "Skill form", unit, None)
    assert (before == after) is unchanged


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@COAST
@pytest.mark.parametrize("targeted", [True, False])
def test_a_coverage_share_prints_the_reference_and_its_own_checks(work, fixtures, targeted):
    from audit_selection import _selection
    root, base = changed_shoal(work, fixtures)
    texts = audit_run.Texts(root)
    questions = _selection.judgments(root, texts, ["core-canon"], base if targeted else None)[0]
    unit = "specs/AGENTS.md § Coast § Shoal"
    key = next(k for k, (check, name, place) in questions.items()
               if check == "Skill form" and name == unit and not place)
    record = {"share": REPORT, "judgments": {"J1": (key, "")}}
    pieces, _, _, _ = audit_run.delivery(texts, {"judgments": questions}, record, {})
    evidence = "\n".join(pieces)
    assert "rule-checks/shoal.md" in evidence and "**Name:** current" in evidence
    assert "rule-checks/reef.md" not in evidence and "**Name:** former" not in evidence


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@COAST
@pytest.mark.reads("rule-checks.md", "shoal-siblings")
def test_enforced_checks_support_the_method_without_becoming_its_reading_list(work, fixtures):
    root, _ = changed_shoal(work, fixtures)
    path = "specs/methodology/rule-checks/shoal.md"
    file = root / path
    file.write_text(fixtures["shoal-siblings"], encoding="utf-8")
    texts = audit_run.Texts(root)
    names, _, enforced = audit_selection.methods(root, texts)["Skill form"]
    assert all("rule-checks/" not in name for name in names)
    assert any("unrelated" in text for text in enforced)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@COAST
@pytest.mark.reads("rule-checks.md", "shoal-siblings")
def test_a_named_check_in_the_package_does_not_deliver_its_siblings(work, fixtures):
    root, _ = changed_shoal(work, fixtures)
    path = "specs/methodology/rule-checks/shoal.md"
    file = root / path
    file.write_text(fixtures["shoal-siblings"], encoding="utf-8")
    texts = audit_run.Texts(root)
    address = path + " § Shoal § Script Checks [Name: current]"
    held = {"Principles held": ([address], "", [])}
    data = {"judgments": {"one": ("Principles held", HARBOR, "")}}
    record = {"share": REPORT, "judgments": {"J1": ("one", "")}}
    pieces, _, _, _ = audit_run.delivery(texts, data, record, held)
    evidence = "\n".join(pieces)
    assert "**Name:** current" in evidence and "**Rule.**" in evidence
    assert "unrelated" not in evidence

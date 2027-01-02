"""What the actions showing a design give: the header and the goals of one standing in a plans folder and nothing else
of it, the index rows its changes reach, and the Misses its current phase's record holds."""
import hashlib
import json

import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, project

CODE_DESIGN = ".ai/plans/implement-specs/code-design.md"
ARCHIVED = ".ai/plans/design-specs/archive/%s.md" % NAME


@pytest.mark.action("--show-design")
@pytest.mark.passes
@pytest.mark.parametrize("given", [DESIGN, NAME])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_header_and_goals_are_shown_and_nothing_else(fixtures, work, monkeypatch, capsys, given):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_design, given) == 0
    out = capsys.readouterr().out
    assert "== show-design %s [in-progress]" % NAME in out and "0 problems" in out
    assert all(w in out for w in ("Name: " + NAME, "Version: 1.0.1", "Status: in-progress", "Validated: none",
                                  "Design Goals:\n  - Name: guide-says-when-the-ferry-runs\n    Description: The guide says when the ferry runs."))
    assert not any(w in out for w in ("names the ferry without saying when it runs", "ferry-times-stated", "crossing-planned-from-the-guide", "Entry:"))
    assert held(root) == before


@pytest.mark.action("--show-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "code-design-drafted", "ferry-design-drafted")
def test_design_of_the_plans_folder_beside_is_shown_by_its_name(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "code-design-drafted": CODE_DESIGN})
    assert acted(monkeypatch, root, dd.show_design, "implement-specs/code-design") == 0
    out = capsys.readouterr().out
    assert "== show-design implement-specs/code-design [in-progress]" in out and "Name: code-design" in out


@pytest.mark.action("--show-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-not-started")
def test_goals_not_yet_stated_are_shown_as_the_section_holds_them(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-not-started": DESIGN})
    assert acted(monkeypatch, root, dd.show_design, DESIGN) == 0
    assert "Design Goals:\n  Not yet stated.\n0 problems" in capsys.readouterr().out


@pytest.mark.action("--show-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-of-an-older-form")
def test_older_form_is_shown_as_far_as_it_reads(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-of-an-older-form": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(w in out for w in ("Name: " + NAME, "Depends On: quay-rebuilt", "Design Goals:\n  The guide is to say when the ferry runs.",
                                  "Missing or not valid, so the design is old and suspect", "its header", "Scope is not ",
                                  "Design Goals has no Records field"))
    assert "names the ferry without saying when it runs" not in out and held(root) == before


@pytest.mark.action("--show-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "design-holding-no-goals")
def test_goals_section_missing_is_named(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"design-holding-no-goals": ".ai/plans/design-specs/no-goals.md"})
    assert acted(monkeypatch, root, dd.show_design, ".ai/plans/design-specs/no-goals.md") == 1
    assert "it holds no Design Goals section" in capsys.readouterr().out


@pytest.mark.action("--show-design")
@pytest.mark.reports
@pytest.mark.parametrize("at, given", [
    (ARCHIVED, ARCHIVED),
    (ARCHIVED, NAME),
    ("elsewhere/%s.md" % NAME, "elsewhere/%s.md" % NAME),
    (DESIGN, "no-such-design"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_nothing_is_shown_outside_the_plans_folders(fixtures, work, monkeypatch, capsys, at, given):
    root = project(work, fixtures, {"ferry-design-drafted": at})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_design, given) == 1
    out = capsys.readouterr().out
    assert "no design of that name stands in a plans folder, so nothing of it is shown" in out
    assert "Name:" not in out and "Design Goals" not in out and held(root) == before


INDEXED = ("docs/index.md", "docs/guide.md", "docs/quay.md", "docs/tides/index.md", "docs/tides/spring.md", "notes/walks.md")


def indexed(work, fixtures):
    """-> the root of a committed project whose folders docs and docs/tides each hold an index beside their pages."""
    root = project(work, fixtures, {"ferry-design-applying": DESIGN})
    for path in INDEXED:
        project(work, fixtures, {"island-guide": path})
    return committed(root)


@pytest.mark.action("--show-index-rows")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_no_index_row_is_shown_where_nothing_changed(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, indexed(work, fixtures), dd.show_index_rows, DESIGN) == 0
    assert "== show-index-rows %s\n0 index.md\n" % NAME in capsys.readouterr().out


@pytest.mark.action("--show-index-rows")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
def test_index_rows_shown_are_those_the_designs_changes_reach(fixtures, work, monkeypatch, capsys):
    root = indexed(work, fixtures)
    for path in ("docs/guide.md", "docs/winter.md", "docs/tides/index.md", "docs/tides/spring.md", "notes/walks.md"):
        project(work, fixtures, {"guide-giving-the-first-ferry": path})
    (root / "docs/quay.md").unlink()
    assert acted(monkeypatch, root, dd.show_index_rows, DESIGN) == 0
    assert ("docs/index.md\n  guide.md\n  quay.md, removed\n  tides/\n  winter.md\ndocs/tides/index.md\n  spring.md\n"
            "2 index.md\n") in capsys.readouterr().out


@pytest.mark.action("--show-phase")
@pytest.mark.reports
def test_show_phase_reports_a_missing_design(work, monkeypatch, capsys):
    assert acted(monkeypatch, work, dd.show_phase, DESIGN) == 2
    assert "no design document: " + DESIGN in capsys.readouterr().err


@pytest.mark.action("--show-phase")
@pytest.mark.parametrize("design, said", [
    pytest.param("ferry-design-drafted", ("0 Misses in the phase's record",), marks=[pytest.mark.passes,
                 pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")]),
    pytest.param("ferry-design-drafted-after-its-first-round",
                 (REPORTS + "/independent-review/1.md: 2 Misses", "2 Misses in the phase's record"), marks=[pytest.mark.passes,
                 pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round")]),
])
@pytest.mark.reads("design-script-settled.md", "review-holding-misses-for-the-judgments-cause")
def test_misses_of_the_phases_record_are_counted(fixtures, work, monkeypatch, capsys, design, said):
    root = project(work, fixtures, {design: DESIGN, "review-holding-misses-for-the-judgments-cause": REPORTS + "/independent-review/1.md"})
    assert acted(monkeypatch, root, dd.show_phase, DESIGN) == 0
    out = capsys.readouterr().out
    assert "the independent-review's phase" in out and all(line in out for line in said)


@pytest.mark.action("--show-phase")
@pytest.mark.parametrize("design, said", [
    pytest.param("ferry-design-drafted", ("0 Misses in the phase's record",), marks=[pytest.mark.passes,
                 pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")]),
    pytest.param("ferry-design-drafted-after-its-first-round",
                 (REPORTS + "/independent-review/1.md: 2 Misses", "2 Misses in the phase's record"), marks=[pytest.mark.reports,
                 pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round")]),
])
@pytest.mark.reads("design-script-settled.md", "review-holding-misses-for-the-judgments-cause")
def test_phase_omits_pass_streak(fixtures, work, monkeypatch, capsys, design, said):
    root = project(work, fixtures, {design: DESIGN, "review-holding-misses-for-the-judgments-cause": REPORTS + "/independent-review/1.md"})
    assert acted(monkeypatch, root, dd.show_phase, DESIGN) == 0
    out = capsys.readouterr().out
    assert "passes in a row" not in out


@pytest.mark.action("--show-open-questions")
@pytest.mark.passes
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide", "dues-with-open-questions-last")
def test_question_inventory_tracks_owner_and_name(work, fixtures, monkeypatch, capsys):
    monkeypatch.chdir(work)
    app = work / "specs/application"
    app.mkdir(parents=True)
    assert dd.show_open_questions("") == 0
    baseline = work / "before.json"
    baseline.write_text(capsys.readouterr().out, encoding="utf-8")
    (app / "index.md").write_text(fixtures["index-of-a-harbor-dues-guide"], encoding="utf-8")
    (app / "dues.md").write_text(fixtures["dues-with-open-questions-last"], encoding="utf-8")
    assert dd.show_open_questions(baseline) == 0
    first = json.loads(capsys.readouterr().out)
    owner = "specs/application/dues.md"

    def baseline_id():
        inventory = json.loads(baseline.read_bytes())
        return hashlib.sha256(json.dumps(inventory, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

    assert first["revision"] != json.loads(baseline.read_bytes())["revision"]
    assert len(bytes.fromhex(first["revision"])) == 32
    assert first == {"total": 1, "questions": {owner: ["Winter Rate"]}, "added": [[owner, "Winter Rate"]],
                     "baseline": baseline_id(), "revision": first["revision"]}


@pytest.mark.action("--show-open-questions")
@pytest.mark.passes
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide", "dues-with-open-questions-last")
def test_unchanged_inventory_has_no_additions(work, fixtures, monkeypatch, capsys):
    monkeypatch.chdir(work)
    app = work / "specs/application"
    app.mkdir(parents=True)
    assert dd.show_open_questions("") == 0
    baseline = work / "before.json"
    baseline.write_text(capsys.readouterr().out, encoding="utf-8")
    (app / "index.md").write_text(fixtures["index-of-a-harbor-dues-guide"], encoding="utf-8")
    (app / "dues.md").write_text(fixtures["dues-with-open-questions-last"], encoding="utf-8")
    assert dd.show_open_questions(baseline) == 0
    first = json.loads(capsys.readouterr().out)

    def baseline_id():
        inventory = json.loads(baseline.read_bytes())
        return hashlib.sha256(json.dumps(inventory, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

    baseline.write_text(json.dumps(first), encoding="utf-8")
    assert dd.show_open_questions(baseline) == 0
    assert json.loads(capsys.readouterr().out) == dict(first, added=[], baseline=baseline_id())


@pytest.mark.action("--show-open-questions")
@pytest.mark.reports
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide", "dues-with-an-open-question-of-no-impacts")
def test_question_inventory_does_not_hide_a_missing_baseline_or_incomplete_question(work, fixtures, monkeypatch, capsys):
    monkeypatch.chdir(work)
    assert dd.show_open_questions(work / "unknown.json") == 1
    assert "unknown.json" in capsys.readouterr().err
    app = work / "specs/application"
    app.mkdir(parents=True)
    (app / "index.md").write_text(fixtures["index-of-a-harbor-dues-guide"], encoding="utf-8")
    (app / "dues.md").write_text(fixtures["dues-with-an-open-question-of-no-impacts"], encoding="utf-8")
    assert dd.show_open_questions("") == 1
    assert "incomplete Open Question" in capsys.readouterr().err


@pytest.fixture
def question_report(work, fixtures, monkeypatch, capsys):
    """The same question name belongs to two specs. Only the second is new."""
    monkeypatch.chdir(work)
    app = work / "specs/application"
    app.mkdir(parents=True)
    (app / "index.md").write_text(fixtures["index-listing-two-files"], encoding="utf-8")
    question = fixtures["dues-with-open-questions-last"]
    (app / "guide.md").write_text(question, encoding="utf-8")
    baseline, report = work / "baseline.json", work / "report.json"
    assert dd.show_open_questions("") == 0
    baseline.write_text(capsys.readouterr().out, encoding="utf-8")
    (app / "harbor.md").write_text(question, encoding="utf-8")
    assert dd.show_open_questions(baseline) == 0
    report.write_text(capsys.readouterr().out, encoding="utf-8")
    return baseline, report


@pytest.mark.action("--check-open-question-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-searched.md", "index-listing-two-files")
@pytest.mark.reads("audit-records.md", "dues-with-open-questions-last")
def test_review_offer_groups_records_and_marks_only_new_questions(question_report, capsys):
    baseline, report = question_report
    assert dd.main(["design-specs.py", "--check-open-question-report", str(baseline), str(report)]) == 0
    offer = capsys.readouterr().out
    assert "2 outstanding, 1 new" in offer
    guide, harbor = offer.split("**specs/application/harbor.md**")
    assert "**specs/application/guide.md**" in guide and "(new)" not in guide
    assert "**Winter Rate** (new)" in harbor
    for group in (guide, harbor):
        assert "Does a boat pay less in winter?" in group
        assert "A boat pays the same each night of the year." in group
        assert "the nightly dues" in group


@pytest.mark.action("--check-open-question-report")
@pytest.mark.passes
def test_review_offer_when_no_questions_remain(work, monkeypatch, capsys):
    monkeypatch.chdir(work)
    (work / "specs/application").mkdir(parents=True)
    baseline, report = work / "baseline.json", work / "report.json"
    assert dd.show_open_questions("") == 0
    baseline.write_text(capsys.readouterr().out, encoding="utf-8")
    assert dd.show_open_questions(baseline) == 0
    report.write_text(capsys.readouterr().out, encoding="utf-8")
    assert dd.check_open_question_report((baseline, report)) == 0
    assert "0 outstanding, 0 new" in capsys.readouterr().out


@pytest.mark.action("--check-open-question-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-searched.md", "index-listing-two-files")
@pytest.mark.reads("audit-records.md", "dues-with-open-questions-last")
@pytest.mark.parametrize("fault, message", [
    ("total", "count"),
    ("missing", "expected 2"),
    ("owner", "owning spec"),
    ("duplicate", "duplicate question"),
    ("wrong addition", "added questions"),
    ("duplicate addition", "added questions"),
    ("malformed addition", "added questions"),
    ("missing additions", "added questions"),
    ("stale", "expected 1"),
    ("different baseline with the same additions", "different baseline"),
    ("changed record", "changed since comparison"),
    ("empty baseline path", "slice baseline"),
    ("unreadable baseline", "baseline.json"),
    ("unreadable report", "report.json"),
])
def test_invalid_comparison_never_produces_an_offer(question_report, work, capsys, fault, message):
    baseline, report = question_report
    data = json.loads(report.read_bytes())
    owner = "specs/application/harbor.md"
    if fault == "total":
        data["total"] += 1
    elif fault == "missing":
        del data["questions"][owner]
        data["total"] -= 1
    elif fault == "owner":
        data["questions"]["wrong.md"] = data["questions"].pop(owner)
    elif fault == "duplicate":
        data["questions"][owner] *= 2
    elif fault == "wrong addition":
        data["added"][0][0] = "specs/application/guide.md"
    elif fault == "duplicate addition":
        data["added"] *= 2
    elif fault == "malformed addition":
        data["added"][0].pop()
    elif fault == "missing additions":
        del data["added"]
    elif fault == "stale":
        (work / owner).unlink()
    elif fault == "different baseline with the same additions":
        other = json.loads(baseline.read_bytes())
        other["questions"]["former.md"] = ["Winter Rate"]
        other["total"] += 1
        baseline.write_text(json.dumps(other), encoding="utf-8")
    elif fault == "changed record":
        data["revision"] = json.loads(baseline.read_bytes())["revision"]
    elif fault == "empty baseline path":
        baseline = ""
    elif fault == "unreadable baseline":
        baseline.unlink()
    report.write_text(json.dumps(data), encoding="utf-8")
    if fault == "unreadable report":
        report.unlink()
    assert dd.check_open_question_report((baseline, report)) == 1
    result = capsys.readouterr()
    assert message in result.err and not result.out


@pytest.mark.action("--show-index-rows")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
def test_new_index_needs_unchanged_siblings_and_every_parent(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"ferry-design-applying": DESIGN,
                                              "spring-tides-page": "specs/ferry/tides/old.md"}))
    project(work, fixtures, {"spring-tides-page": "specs/ferry/tides/new.md"})
    assert acted(monkeypatch, root, dd.show_index_rows, DESIGN) == 0
    out = capsys.readouterr().out
    assert "specs/ferry/tides/index.md\n  new.md\n  old.md" in out
    assert "specs/ferry/tides/index.md: add old.md" in out
    assert "specs/ferry/index.md\n  tides/" in out and "specs/index.md\n  ferry/" in out


@pytest.mark.action("--show-index-rows")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
def test_missing_fixture_index_includes_unchanged_fixture_files(fixtures, work, monkeypatch, capsys):
    folder = "tests/spec-of-record/fixtures"
    root = committed(project(work, fixtures, {"ferry-design-applying": DESIGN,
                                              "fixture-file-of-one-line": folder + "/old.md"}))
    project(work, fixtures, {"fixture-file-of-one-line": folder + "/new.md"})
    assert acted(monkeypatch, root, dd.show_index_rows, DESIGN) == 0
    assert folder + "/index.md\n  new.md\n  old.md" in capsys.readouterr().out

"""--free-design: a design freed of each finished or gone design it names, reassessed where its goals are agreed,
moved back where it stood approved or applying, and no design written but that one; the research it carries forward
to its rebuilt goals, and --draft-admissions drafting it."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, workstack
import design_evidence
import spec_text

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete"),
              pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")]


# the section the research carried forward is held to, as a marker names it
CARRIED = "specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward"


def freed(work, fixtures, monkeypatch, key):
    """-> (the project's root, every file it held before the freeing, its exit status) of a design freed."""
    root = workstack(work, fixtures, {key: DESIGN})
    before = held(root)
    return root, before, acted(monkeypatch, root, dd.free_design, DESIGN)


def others(files):
    return {path: text for path, text in files.items() if path != DESIGN}


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.parametrize("key, said", [
    pytest.param(key, said, marks=pytest.mark.reads("design-script-workstack.md", key))
    for key, said in [
        ("ferry-design-complete-naming-a-gone-design", "complete, so it is never written: each design its Depends On Designs names is its history"),
        ("ferry-design-abandoned-naming-an-unfinished-design", "abandoned, so it is never written"),
        ("ferry-design-drafted-naming-an-unfinished-design", "its Depends On Designs names no finished or gone design, so nothing is written"),
    ]
])
def test_design_finished_or_naming_none_to_free_it_of_is_left_as_it_stands(fixtures, work, monkeypatch, capsys, key, said):
    root, before, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0 and said in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.parametrize("key, named", [
    pytest.param(key, named, marks=pytest.mark.reads("design-script-workstack.md", key))
    for key, named in [
        ("ferry-design-not-started-naming-a-complete-design", "harbor-dredged, finished"),
        ("ferry-design-entered-naming-a-gone-design", "tide-tables-printed, gone"),
    ]
])
def test_design_whose_goals_are_not_agreed_is_freed_and_takes_no_entry(fixtures, work, monkeypatch, capsys, key, named):
    root, before, status = freed(work, fixtures, monkeypatch, key)
    out, now = capsys.readouterr().out, (root / DESIGN).read_text(encoding="utf-8")
    assert status == 0 and "freed of %s; its Depends On Designs now none" % named in out
    assert "its goals are not agreed in its current major version, so no entry is appended" in out
    assert "**Depends On Designs:** none" in now and dd.log_entries(now) == dd.log_entries(fixtures[key])
    assert others(held(root)) == others(before)


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.parametrize("key, cause, moved", [
    pytest.param("ferry-design-drafted-naming-a-complete-design", "harbor-dredged finished", None,
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-drafted-naming-an-abandoned-design", "pier-closed finished", None,
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-an-abandoned-design")),
    pytest.param("ferry-design-drafted-naming-a-gone-design", "tide-tables-printed gone", None,
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-gone-design")),
    pytest.param("ferry-design-waiting-at-its-frame-naming-an-abandoned-design", "pier-closed finished", None,
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-waiting-at-its-frame-naming-an-abandoned-design")),
    pytest.param("ferry-design-approved-naming-a-complete-design", "harbor-dredged finished", "approved",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-naming-a-complete-design")),
    pytest.param("ferry-design-applying-naming-a-gone-design", "tide-tables-printed gone", "applying",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-applying-naming-a-gone-design")),
])
def test_design_whose_goals_are_agreed_is_freed_and_reassessed(fixtures, work, monkeypatch, capsys, key, cause, moved):
    root, before, status = freed(work, fixtures, monkeypatch, key)
    out, now = capsys.readouterr().out, (root / DESIGN).read_text(encoding="utf-8")
    added = dd.log_entries(now)[len(dd.log_entries(fixtures[key])):]
    assert status == 0 and "reassessed, its goals to agree again" in out and ("moved back from %s to in-progress" % moved in out) == bool(moved)
    assert "**Depends On Designs:** none" in now and "**Version:** 2.0.0 \\\n**Status:** in-progress" in now
    assert [(kind, n) for kind, n, _ in added] == [("design-reassessment", 1)] + ([("entered", 2)] if moved else [])
    assert added[0][2] == {"Entry": "design-reassessment-1", "Timestamp": added[0][2]["Timestamp"], "Design Version": "2.0.0",
                           "Cause": "changed foundation: " + cause}
    assert not moved or added[1][2]["Reason"] == "freed"


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.parametrize("key, cause, moved", [
    pytest.param("ferry-design-drafted-naming-a-complete-design", "harbor-dredged finished", None,
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-drafted-naming-an-abandoned-design", "pier-closed finished", None,
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-an-abandoned-design")),
    pytest.param("ferry-design-drafted-naming-a-gone-design", "tide-tables-printed gone", None,
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-gone-design")),
    pytest.param("ferry-design-waiting-at-its-frame-naming-an-abandoned-design", "pier-closed finished", None,
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-waiting-at-its-frame-naming-an-abandoned-design")),
    pytest.param("ferry-design-approved-naming-a-complete-design", "harbor-dredged finished", "approved",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-naming-a-complete-design")),
    pytest.param("ferry-design-applying-naming-a-gone-design", "tide-tables-printed gone", "applying",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-applying-naming-a-gone-design")),
])
def test_release_leaves_other_files_unchanged(fixtures, work, monkeypatch, capsys, key, cause, moved):
    root, before, status = freed(work, fixtures, monkeypatch, key)
    assert others(held(root)) == others(before)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--free-design", "--check-design-form")
@pytest.mark.passes
@pytest.mark.parametrize("key", [pytest.param("ferry-design-drafted-naming-a-complete-design",
    marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-approved-naming-a-complete-design", marks=pytest.mark.reads("design-script-workstack.md",
    "ferry-design-approved-naming-a-complete-design"))])
def test_design_freed_holds_its_form(fixtures, work, monkeypatch, capsys, key):
    root, _, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0 and acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


FREED_DESIGNS = pytest.mark.parametrize("key", [pytest.param("ferry-design-drafted-naming-a-complete-design",
    marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-applying-naming-a-gone-design", marks=pytest.mark.reads("design-script-workstack.md",
    "ferry-design-applying-naming-a-gone-design"))])


@pytest.mark.action("--free-design")
@pytest.mark.passes
@FREED_DESIGNS
def test_freeing_opens_the_next_major(fixtures, work, monkeypatch, key):
    root, _, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0 and "**Version:** 2.0.0 " in spec_text.read(root / DESIGN)


@pytest.mark.action("--free-design", "--check-design-names")
@pytest.mark.passes("--check-design-names")
@FREED_DESIGNS
def test_names_are_valid_after_freeing(fixtures, work, monkeypatch, key):
    root, _, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0 and acted(monkeypatch, root, dd.check_design_names, DESIGN) == 0


@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.passes("--log-entry")
@FREED_DESIGNS
def test_design_freed_takes_the_entry_of_its_framing(fixtures, work, monkeypatch, capsys, key):
    root, _, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "goals-agreed"]) == 0
    assert "- **Entry:** goals-agreed-2" in capsys.readouterr().out and "**Version:** 2.0.0 \\" in (root / DESIGN).read_text(encoding="utf-8")
    assert "- **Entry:** goals-agreed-2" in (root / DESIGN).read_text(encoding="utf-8")


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-three-designs")
def test_freeing_keeps_each_unfinished_name_and_names_each_other_in_one_cause(fixtures, work, monkeypatch, capsys):
    root, _, status = freed(work, fixtures, monkeypatch, "ferry-design-drafted-naming-three-designs")
    now = (root / DESIGN).read_text(encoding="utf-8")
    assert status == 0
    assert "freed of harbor-dredged, finished; tide-tables-printed, gone; its Depends On Designs now quay-rebuilt" in capsys.readouterr().out
    assert "**Depends On Designs:** quay-rebuilt \\" in now
    assert "**Cause:** changed foundation: harbor-dredged finished; tide-tables-printed gone\n" in now


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design", "--free-design")
@pytest.mark.reports("--check-design", "specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_no_research_of_an_earlier_major_version_binds_a_freed_design(fixtures, work, monkeypatch, capsys):
    research = REPORTS + "/handed-off-judgment/1.md"
    root = workstack(work, fixtures, {"ferry-design-approved-researched-naming-a-gone-design": DESIGN, "ferry-research-report": research})
    assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert ("1 assessed area rests on %s, a report the validation review does not read: no handed-off-judgment entry of the "
            "design's current major version names it" % research) in out
    assert "Read Assessment's Area covers" not in out and "is named by no Search" not in out


@pytest.mark.action("--free-design")
@pytest.mark.reports
@pytest.mark.parametrize("at", [".ai/plans/design-specs/archive/%s.md" % NAME, "elsewhere/%s.md" % NAME])
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")
def test_design_in_no_plans_folder_is_not_freed(fixtures, work, monkeypatch, capsys, at):
    root = workstack(work, fixtures, {"ferry-design-drafted-naming-a-complete-design": at})
    before = held(root)
    assert acted(monkeypatch, root, dd.free_design, at) == 1
    out = capsys.readouterr().out
    assert "== free-design, not freed" in out and "it stands in no plans folder" in out and held(root) == before


@pytest.mark.action("--free-design")
@pytest.mark.reports
def test_file_that_is_not_there_is_refused(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, workstack(work, fixtures), dd.free_design, ".ai/plans/design-specs/no-such-file.md") == 2
    assert "no design document" in capsys.readouterr().err


def taken_up(root, text):
    """-> a report's text as its take-up and its stamping leave it, its Hand-back holding its cold parts' fingerprints."""
    cold, settlement = text.split("## Hand-back", 1)[0].rstrip(), text.split("## Settlement", 1)[1]
    text = cold + "\n\n" + "\n".join(dd.hand_back_part(cold, dd.JUDGMENT, root)) + "\n\n## Settlement" + settlement
    return dd.with_report_stamp(text, "2026-01-01T00:00:00Z " + dd.report_hash(root, text, []))


ADMITTED, SOURCE = dd.place_of("`docs/guide.md § The Ferry`"), REPORTS + "/handed-off-judgment/1.md"


def researched(fixtures, work, monkeypatch, design_key, report_key):
    """-> (the root of a project holding a design and its first research report taken up, the report's text)."""
    root = workstack(work, fixtures, {design_key: DESIGN, report_key: SOURCE})
    monkeypatch.chdir(root)
    original = taken_up(root, fixtures[report_key])
    (root / SOURCE).write_text(original, encoding="utf-8")
    return root, original


def with_digests(root, text, original):
    """-> a text whose admission's tokens give way to the fingerprints of the report and of the area as they stand."""
    text = text.replace("REPORT-DIGEST", dd.fingerprint(original.splitlines()))
    return text.replace("AREA-DIGEST", dd.evidence_fingerprint(root, ADMITTED, []))


def ferry_admission(fixtures, work, monkeypatch, report_key, admission_key):
    root, original = researched(fixtures, work, monkeypatch, "ferry-design-approved-researched-naming-a-gone-design", report_key)
    assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "goals-agreed"]) == 0
    text = (root / DESIGN).read_text(encoding="utf-8")
    goal = dd.read_plan(text)["goals"][0]
    before, after = text.split("### Approach\n", 1)
    block = with_digests(root, fixtures[admission_key], original)
    text = block.replace("FRAME-OPENING", before).replace("FRAME-REMAINDER", after)
    plan = dd.read_plan(text)
    return root, text, plan, ADMITTED, goal, SOURCE, original


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.passes(CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_rebuilt_frame_admits_an_original_verdict(fixtures, work, monkeypatch):
    root, text, plan, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "research-taken-up", "direct-ferry-verdict-admission")
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    assert problems == [] and evidence == {(area, goal): ({"changes"}, source)}


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.passes(CARRIED)
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-new-timetable")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_finished_verdict_retains_its_original_evidence_when_the_live_area_changes(fixtures, work, monkeypatch):
    root, text, plan, area, goal, source, original = ferry_admission(
        fixtures, work, monkeypatch, "research-taken-up", "direct-ferry-verdict-admission")
    (root / "docs/guide.md").write_text(fixtures["island-guide-with-new-timetable"], encoding="utf-8")
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    assert not problems and evidence == {(area, goal): ({"changes"}, source)}
    assert (root / source).read_text(encoding="utf-8") == original


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.reports(CARRIED)
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-new-timetable")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_fingerprint_rewritten_to_the_changed_evidence_admits_no_verdict(fixtures, work, monkeypatch):
    root, text, plan, area, _, _, original = ferry_admission(
        fixtures, work, monkeypatch, "research-taken-up", "direct-ferry-verdict-admission")
    (root / "docs/guide.md").write_text(fixtures["island-guide-with-new-timetable"], encoding="utf-8")
    read, now = dd.evidence_marks(dd.read_report(original))[area], dd.evidence_fingerprint(root, area, [])
    assert read != now and read in text
    evidence, _, problems = dd.admitted_research(root / DESIGN, text.replace(read, now), plan)
    assert not evidence and problems


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.reports(CARRIED)
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
@pytest.mark.parametrize("original,admission,reason", [
    pytest.param("search-only-original-ferry-verdict", "direct-ferry-verdict-admission", "direct assignment",
        marks=pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict")),
    pytest.param("direct-original-ferry-verdict", "ferry-admission-quoting-a-modern-verdict", "Attribution",
        marks=pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict", "ferry-admission-quoting-a-modern-verdict")),
])
def test_ineligible_original_evidence(fixtures, work, monkeypatch, original, admission, reason):
    root, text, plan, *_ = ferry_admission(fixtures, work, monkeypatch, original, admission)
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    assert not evidence
    assert any(reason in problem for problem in problems), problems


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.reports(CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict", "ferry-design-admitting-in-its-source-major")
def test_verdict_of_the_major_it_was_reached_in_is_not_admitted(fixtures, work, monkeypatch):
    root, original = researched(fixtures, work, monkeypatch, "ferry-design-admitting-in-its-source-major", "direct-original-ferry-verdict")
    text = with_digests(root, (root / DESIGN).read_text(encoding="utf-8"), original)
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, dd.read_plan(text))
    assert not evidence
    assert any("earlier major" in problem for problem in problems), problems


TIMETABLE_GROUNDS = "=The same guide and route still determine when the ferry runs."


def drafted(fixtures, work, monkeypatch, pairs):
    """-> (the project's root, the exit status of --draft-admissions given pairs) over a design freed and agreed again,
    its first major's research taken up."""
    root, *_ = ferry_admission(fixtures, work, monkeypatch, "direct-original-ferry-verdict", "direct-ferry-verdict-admission")
    return root, acted(monkeypatch, root, dd.draft_admissions, [DESIGN] + pairs)


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.passes("--draft-admissions", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_drafted_admission_is_the_one_the_frame_verifies(fixtures, work, monkeypatch, capsys):
    root, status = drafted(fixtures, work, monkeypatch, ["guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs" + TIMETABLE_GROUNDS])
    assert status == 0 and "1 verdict and 1 search admitted" in capsys.readouterr().out
    assert TIMETABLE_GROUNDS[1:] in design_evidence.expanded((root / DESIGN).read_text(encoding="utf-8"))
    text = (root / DESIGN).read_text(encoding="utf-8")
    plan = dd.read_plan(text)
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    area = dd.place_of("`docs/guide.md § The Ferry`")
    assert problems == [] and evidence == {(area, plan["goals"][0]): ({"changes"}, REPORTS + "/handed-off-judgment/1.md")}


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.passes("--draft-admissions", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_qualified_retry_keeps_the_original_comparison(fixtures, work, monkeypatch, capsys):
    root, status = drafted(fixtures, work, monkeypatch, ["guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs" + TIMETABLE_GROUNDS])
    assert status == 0 and "1 verdict and 1 search admitted" in capsys.readouterr().out
    before = held(root)
    pair = "1:guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs"
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, pair]) == 0
    assert held(root) == before


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.passes("--draft-admissions", CARRIED)
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-new-timetable")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_area_whose_text_changed_is_carried_forward(fixtures, work, monkeypatch, capsys):
    root, *_ = ferry_admission(fixtures, work, monkeypatch, "direct-original-ferry-verdict", "direct-ferry-verdict-admission")
    (root / "docs/guide.md").write_text(fixtures["island-guide-with-new-timetable"], encoding="utf-8")
    status = acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs" + TIMETABLE_GROUNDS])
    out = capsys.readouterr().out
    assert status == 0 and "1 verdict and" in out and "0 left for research" in out


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.reports("--draft-admissions", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
@pytest.mark.parametrize("pairs, said", [([], "at least one OLD=NEW pair"), (["guide-says-when-the-ferry-runs=no-such-goal"], "not no-such-goal")])
def test_draft_without_a_pair_of_agreed_goals_is_refused(fixtures, work, monkeypatch, capsys, pairs, said):
    root, status = drafted(fixtures, work, monkeypatch, pairs)
    assert status == 2 and said in capsys.readouterr().err


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research", "--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.passes("--show-research", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_inspect_link_after_losing_derived_detail(fixtures, work, monkeypatch, capsys):
    import search

    def ranking(self, passage, narrowed, limit, start):
        assert (start, limit) == (1, 20)
        return search.Result("meaning", passage, narrowed, "", "ranked", ["`docs/guide.md § The Ferry`"])
    monkeypatch.setattr(search.Local, "meaning", ranking)
    root, _, _, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "search-only-original-ferry-verdict", "direct-ferry-verdict-admission")
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal + TIMETABLE_GROUNDS]) == 0
    capsys.readouterr()
    args = [DESIGN, goal, dd.cite(area)]
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    first = capsys.readouterr().out
    assert source in first and "ferry-times-by-meaning" in first
    view = next((dd.design_folder(root / DESIGN) / "scratch/research").glob("*.json"))
    view.write_text("interrupted", encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    assert capsys.readouterr().out == first


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research", "--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.reports("--show-research", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_lost_original_cannot_be_replaced_by_derived_detail(fixtures, work, monkeypatch, capsys):
    root, _, _, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "direct-original-ferry-verdict", "direct-ferry-verdict-admission")
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal + TIMETABLE_GROUNDS]) == 0
    args = [DESIGN, goal, dd.cite(area)]
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    (root / source).write_text("incomplete", encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_research, args) == 1
    assert "missing original research" in capsys.readouterr().out


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", "ferry-design-entered-naming-a-gone-design")
def test_current_history_records_freeing_before_agreement(work, fixtures, monkeypatch):
    root = workstack(work, fixtures, {"ferry-design-entered-naming-a-gone-design": DESIGN})
    design = root / DESIGN
    text = design.read_text(encoding="utf-8")
    converted, _ = dd.with_entry(text, dd.HISTORY, dd.history_fields(design, text))
    design.write_text(converted, encoding="utf-8")
    assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
    entry = dd.log_entries(design.read_text(encoding="utf-8"))[-1]
    assert entry[0] == "dependencies-cleared"
    assert dd.activity_data(entry[2])["value"] == ["tide-tables-printed"]


SECOND = REPORTS + "/handed-off-judgment/2.md"


def searched_again(fixtures, work, monkeypatch):
    """-> (the project's root, its design's text, the area, its goal, the earlier report) of a design rebuilt over a
    verdict a search alone reached, a second report taken in whose search now gives the area the earlier one's
    no longer does."""
    root, _, _, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "search-only-original-ferry-verdict", "direct-ferry-verdict-admission")
    (root / SECOND).write_text(taken_up(root, fixtures["focused-ferry-search-giving-no-place"]), encoding="utf-8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "handed-off-judgment", "Model=a model", "Effort=medium"]) == 0

    def replay(search, ctx):
        return [area] if search["Query"].startswith("Today") else [], [], None, False
    monkeypatch.setattr(design_evidence, "run_search", replay)
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal + TIMETABLE_GROUNDS]) == 0
    return root, (root / DESIGN).read_text(encoding="utf-8"), area, goal, source


def approved_with_routes(monkeypatch, root, text, routes):
    """Save the routes given as the approval's validation does, and give the design the stamp and the Status of its
    approval, after which no search is to be replayed."""
    dd.save_routes(root / DESIGN, text, routes)
    previous = dict(dd.read_design(root / DESIGN)[1])["Validated"]
    text = text.replace("**Validated:** " + previous, "**Validated:** " + dd.stamp(text), 1)
    (root / DESIGN).write_text(text.replace("**Status:** in-progress", "**Status:** approved", 1), encoding="utf-8")
    monkeypatch.setattr(design_evidence, "run_search", lambda *_: pytest.fail("replayed after approval"))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.passes("research-covers-its-matches")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "focused-ferry-search-giving-no-place",
                   "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_routes_at_the_approval_are_the_places_each_search_then_gives(fixtures, work, monkeypatch):
    root, text, area, _, source = searched_again(fixtures, work, monkeypatch)
    routes = {}
    assert not dd.union_coverage_problems(root, root / DESIGN, text, dd.log_entries(text), approval=routes)
    assert routes == {source: {"ferry-times-by-meaning": []}, SECOND: {"ferry-times-by-meaning": [dd.cite(area)]}}


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research", "--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.passes("--show-research", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "focused-ferry-search-giving-no-place",
                   "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_answer_of_an_approved_design_is_shown_by_its_saved_routes(fixtures, work, monkeypatch, capsys):
    root, text, area, goal, source = searched_again(fixtures, work, monkeypatch)
    approved_with_routes(monkeypatch, root, text, {source: {"ferry-times-by-meaning": []}, SECOND: {"ferry-times-by-meaning": [dd.cite(area)]}})
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_research, [DESIGN, goal, dd.cite(area)]) == 0
    output = capsys.readouterr().out
    assert SECOND + " ferry-times-by-meaning" in output and source + " ferry-times-by-meaning" not in output


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research", "--draft-admissions", "--free-design", "--log-entry")
@pytest.mark.reports("--show-research", CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "focused-ferry-search-giving-no-place",
                   "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_routes_changed_since_the_approval_are_reported(fixtures, work, monkeypatch, capsys):
    root, text, area, goal, source = searched_again(fixtures, work, monkeypatch)
    approved_with_routes(monkeypatch, root, text, {source: {"ferry-times-by-meaning": []}, SECOND: {"ferry-times-by-meaning": [dd.cite(area)]}})
    dd.save_routes(root / DESIGN, text, {source: {"ferry-times-by-meaning": [dd.cite(area)]}})
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_research, [DESIGN, goal, dd.cite(area)]) == 1
    assert "Missing or changed approval evidence" in capsys.readouterr().out


def split_and_merged(fixtures, work, monkeypatch, found):
    """-> (the evidence, its problems, the decision on each question, the evidence every link gives), over one earlier
    answer linked to two goals and a second answer, resting on a search, linked to the first of them, the search
    giving the area or no place."""
    old = "guide-says-when-the-ferry-runs"
    root, _, _, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "direct-original-ferry-verdicts-on-two-goals", "direct-ferry-verdict-admission")
    text = (root / DESIGN).read_text(encoding="utf-8")
    plan = dd.read_plan(text)
    plan["goals"].append("departures")
    links = [{"Original Goal": before, "Goal": after, "Earlier Major": "1", "Link": name, "Basis": "same question"}
             for before, after, name in [(old, goal, "times"), (old, "departures", "split"), ("fares", goal, "merge")]]
    monkeypatch.setattr(design_evidence, "run_search", lambda *_: ([area] if found else [], [], None, False))
    details = []
    evidence, _, issues = dd.linked_research(root / DESIGN, text, plan, links, details=details)
    whole = {(area, name): ({"changes"}, source) for name in (goal, "departures")}
    return evidence, issues, [(d["question"], d["decision"]) for d in details], whole


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.passes(CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdicts-on-two-goals")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_answers_split_and_merged_by_their_links_are_verified(fixtures, work, monkeypatch):
    evidence, issues, decided, whole = split_and_merged(fixtures, work, monkeypatch, found=True)
    assert not issues and evidence == whole and [decision for _, decision in decided] == ["verified"] * 3


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--free-design", "--log-entry")
@pytest.mark.passes(CARRIED)
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdicts-on-two-goals")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_answer_whose_search_gives_its_place_no_more_is_kept(fixtures, work, monkeypatch):
    evidence, issues, decided, whole = split_and_merged(fixtures, work, monkeypatch, found=False)
    assert not issues and evidence == whole and [decision for _, decision in decided] == ["verified"] * 3


def sealed_ferry(work, fixtures, monkeypatch):
    """Take the answer into a protected approval and leave its recomputable view out."""
    source = REPORTS + "/handed-off-judgment/1.md"
    design = "ferry-design-approved-researched-naming-a-gone-design"
    root = workstack(work, fixtures, {design: DESIGN, "ferry-original-before-take-up": source})
    monkeypatch.chdir(root)
    body = fixtures[design]
    plan = dd.read_plan(body)
    folder = dd.input_folder(root / DESIGN)
    report = fixtures["ferry-original-before-take-up"].strip() + "\n"
    rep = dd.read_report(report)
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([dd.place_of("`docs/guide.md § The Ferry`")], [], None, False))
    ctx = {"root": root, "kept": False}
    basis, blobs = dd.research_inputs(root / DESIGN, body, [(source, rep)], ctx)
    for content in blobs.values():
        dd.keep_input(folder, content)
    seal = {"basis": dd.keep_input(folder, basis), "report": dd.input_key(report), "assignments": {}}
    mark = dd.keep_input(folder, seal)
    hand_back = dd.hand_back_part(report, dd.JUDGMENT, root) + ["- Research inputs = " + mark]
    reports = [(source, dd.read_report(report + "\n" + "\n".join(hand_back) + "\n"))]
    routes = {}
    state = dd.checked_work(root / DESIGN, body, plan, reports, ctx, approval=routes)
    assert not state.gaps and routes[dd.SAVED_RESEARCH]["events"][source] == mark
    return root, body, plan, reports, dict(ctx, approved=routes)


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
def test_approval_keeps_its_reading_while_live_research_compares_the_edit(fixtures, work, monkeypatch):
    root, text, plan, reports, ctx = sealed_ferry(work, fixtures, monkeypatch)
    (root / "docs/guide.md").write_text(fixtures["island-guide-with-bench"], encoding="utf-8")
    for _ in range(2):
        frozen = dd.checked_work(root / DESIGN, text, plan, reports, ctx, frozen=True)
        assert not frozen.gaps and [a.path for a in frozen.history.effective()] == [reports[0][0]]
        live = dd.checked_work(root / DESIGN, text, plan, reports, ctx)
        answer, = frozen.history.effective()
        assert not live.gaps and [a.identity() for a in live.history.effective()] == [answer.identity()]
        assert sorted((t["Goal"], t["Area"], t["Source"]) for t in live.tasks.values()) == sorted(
            (answer.goal, dd.cite(answer.area), source) for source in ("none", answer.source()))
        assert set(live.changes) == {task["Change"] for task in live.tasks.values()}
        for change in live.changes.values():
            assert any(edit.get("path") == "docs/guide.md" for edit in change["edits"])


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.reports(CARRIED)
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "empty-protected-input")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
@pytest.mark.parametrize("proof", ["report", "basis", "evidence"])
def test_approval_requires_the_protected_inputs(fixtures, work, monkeypatch, proof):
    root, text, plan, reports, ctx = sealed_ferry(work, fixtures, monkeypatch)
    saved = ctx["approved"][dd.SAVED_RESEARCH]
    key = {"report": next(iter(saved["events"].values())), "basis": saved["basis"],
           "evidence": dd.input_key(fixtures["island-guide"])}[proof]
    path = dd.input_folder(root / DESIGN) / (key + ".json")
    assert path.is_file()
    path.write_text(fixtures["empty-protected-input"], encoding="utf-8")
    if proof != "evidence":
        with pytest.raises(ValueError, match="saved research inputs"):
            dd.checked_work(root / DESIGN, text, plan, reports, ctx, frozen=True)
    else:
        state = dd.checked_work(root / DESIGN, text, plan, reports, ctx, frozen=True)
        # the answer stands, and the builder is told that its evidence is lost
        assert not state.gaps and any("cannot be recovered" in note for note in state.notes)

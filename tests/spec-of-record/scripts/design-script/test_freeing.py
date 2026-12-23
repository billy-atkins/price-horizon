"""--free-design: a design freed of each finished or gone design it names, reassessed where its goals are agreed,
moved back where it stood approved or applying, and no design written but that one; the research it carries forward
to its rebuilt goals, and --draft-admissions drafting it."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, workstack

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete"),
              pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")]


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
    assert others(held(root)) == others(before)


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.parametrize("key", [pytest.param("ferry-design-drafted-naming-a-complete-design",
    marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-approved-naming-a-complete-design", marks=pytest.mark.reads("design-script-workstack.md",
    "ferry-design-approved-naming-a-complete-design"))])
def test_design_freed_holds_its_form(fixtures, work, monkeypatch, capsys, key):
    root, _, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0 and acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.action("--free-design")
@pytest.mark.passes
@pytest.mark.parametrize("key", [pytest.param("ferry-design-drafted-naming-a-complete-design",
    marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-applying-naming-a-gone-design", marks=pytest.mark.reads("design-script-workstack.md",
    "ferry-design-applying-naming-a-gone-design"))])
def test_design_freed_takes_the_entry_of_its_framing(fixtures, work, monkeypatch, capsys, key):
    root, _, status = freed(work, fixtures, monkeypatch, key)
    assert status == 0 and acted(monkeypatch, root, dd.check_design_names, DESIGN) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "goals-agreed"]) == 0
    assert "- **Entry:** goals-agreed-2" in capsys.readouterr().out and "**Version:** 2.0.0 \\" in (root / DESIGN).read_text(encoding="utf-8")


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


@pytest.mark.action("--check-design")
@pytest.mark.reports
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


def ferry_admission(fixtures, work, monkeypatch, report_key, admission_key, rebuild=True):
    source = REPORTS + "/handed-off-judgment/1.md"
    design_key = "ferry-design-approved-researched-naming-a-gone-design" if rebuild else "ferry-design-agreed-researched"
    root = workstack(work, fixtures, {design_key: DESIGN,
                                      report_key: source, "island-guide": "docs/guide.md"})
    monkeypatch.chdir(root)
    path = root / source
    original = path.read_text(encoding="utf-8")
    cold, settlement = original.split("## Hand-back", 1)[0].rstrip(), original.split("## Settlement", 1)[1]
    original = cold + "\n\n" + "\n".join(dd.hand_back_part(cold, dd.JUDGMENT, root)) + "\n\n## Settlement" + settlement
    digest = dd.report_hash(root, original, [])
    original = dd.with_report_stamp(original, "2026-01-01T00:00:00Z " + digest)
    path.write_text(original, encoding="utf-8")
    if rebuild:
        assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "goals-agreed"]) == 0
    text = (root / DESIGN).read_text(encoding="utf-8")
    goal = dd.read_plan(text)["goals"][0]
    area = dd.place_of("`docs/guide.md § The Ferry`")
    block = fixtures[admission_key].strip()
    block = block.replace("REPORT-DIGEST", dd.fingerprint(original.splitlines()))
    block = block.replace("AREA-DIGEST", dd.evidence_fingerprint(root, area, []))
    text = text.replace("### Approach\n", block + "\n\n### Approach\n")
    plan = dd.read_plan(text)
    return root, text, plan, area, goal, source, original


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-new-timetable")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_rebuilt_frame_admits_one_original_verdict_and_detects_changed_evidence(fixtures, work, monkeypatch):
    root, text, plan, area, goal, source, original = ferry_admission(
        fixtures, work, monkeypatch, "research-taken-up", "direct-ferry-verdict-admission")
    path = root / source
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    assert problems == []
    assert evidence == {(area, goal): ({"changes"}, source)}
    guide = root / "docs/guide.md"
    guide.write_text(fixtures["island-guide-with-new-timetable"], encoding="utf-8")
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    assert not evidence and any("evidence has changed" in issue for issue in problems)
    revised = text.replace(dd.evidence_marks(dd.read_report(original))[area], dd.evidence_fingerprint(root, area, []))
    assert not dd.admitted_research(root / DESIGN, revised, plan)[0]
    assert path.read_text(encoding="utf-8") == original

# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.reports
@pytest.mark.parametrize("original,admission,rebuild,reason", [
    pytest.param("search-only-original-ferry-verdict", "direct-ferry-verdict-admission", True, "direct assignment",
        marks=[pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict"),
        pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")]),
    pytest.param("direct-original-ferry-verdict", "ferry-admission-quoting-a-modern-verdict", True, "Attribution",
        marks=[pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict", "ferry-admission-quoting-a-modern-verdict"),
        pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")]),
    pytest.param("direct-original-ferry-verdict", "ferry-admission-in-source-major", False, "earlier major",
        marks=pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict", "ferry-admission-in-source-major",
        "ferry-design-agreed-researched")),
])
def test_ineligible_original_evidence(fixtures, work, monkeypatch, original, admission, rebuild, reason):
    root, text, plan, *_ = ferry_admission(fixtures, work, monkeypatch, original, admission, rebuild)
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    assert not evidence
    assert any(reason in problem for problem in problems), problems


def drafted(fixtures, work, monkeypatch, pairs):
    """-> (the project's root, the exit status of --draft-admissions given pairs) over a design freed and agreed again,
    its first major's research taken up."""
    root, *_ = ferry_admission(fixtures, work, monkeypatch, "research-taken-up", "direct-ferry-verdict-admission")
    return root, acted(monkeypatch, root, dd.draft_admissions, [DESIGN] + pairs)


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_drafted_admission_is_the_one_the_frame_verifies(fixtures, work, monkeypatch, capsys):
    root, status = drafted(fixtures, work, monkeypatch, ["guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs"])
    assert status == 0 and "1 verdict and 0 searches admitted" in capsys.readouterr().out
    text = (root / DESIGN).read_text(encoding="utf-8")
    plan = dd.read_plan(text)
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    area = dd.place_of("`docs/guide.md § The Ferry`")
    assert problems == [] and evidence == {(area, plan["goals"][0]): ({"changes"}, REPORTS + "/handed-off-judgment/1.md")}


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-new-timetable")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_area_whose_text_changed_is_left_for_research(fixtures, work, monkeypatch, capsys):
    root, *_ = ferry_admission(fixtures, work, monkeypatch, "research-taken-up", "direct-ferry-verdict-admission")
    (root / "docs/guide.md").write_text(fixtures["island-guide-with-new-timetable"], encoding="utf-8")
    status = acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs"])
    out = capsys.readouterr().out
    assert status == 1 and "0 verdicts" in out and "its text changed" in out and "1 left for research" in out


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "research-taken-up")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
@pytest.mark.parametrize("pairs, said", [([], "at least one OLD=NEW pair"), (["guide-says-when-the-ferry-runs=no-such-goal"], "not no-such-goal")])
def test_draft_without_a_pair_of_agreed_goals_is_refused(fixtures, work, monkeypatch, capsys, pairs, said):
    root, status = drafted(fixtures, work, monkeypatch, pairs)
    assert status == 2 and said in capsys.readouterr().err


def rerun_logged(fixtures, root, monkeypatch, goal, places):
    """Log a research report of the rebuilt major running the original ferry search again on the ground as it stands,
    for goal, its places those given, and assessing the lighthouse alone."""
    import search
    design = (root / DESIGN).read_text(encoding="utf-8")
    version = dd.version_text(dd.design_version(dd.log_entries(design), dd.steer_changes(design)))
    cold = fixtures["search-only-original-ferry-verdict"].split("## Hand-back", 1)[0].rstrip()
    for was, now in [
            ("**Entry:** handed-off-judgment-1", "**Entry:** handed-off-judgment-2"),
            ("**Design Version:** 1.0.0", "**Design Version:** " + version),
            ("**Search:** ferry-times-by-meaning", "**Search:** ferry-times-again"),
            ("      - guide-says-when-the-ferry-runs\n\n    **Kind:**", "      - %s\n\n    **Kind:**" % goal),
            ("0123456789abcdef", search.snapshot(root, target=dd.CURRENT_FILES, commit=None, paths=[], verify_contents=True)),
            ("    **Places:**\n      - `docs/guide.md § The Ferry`", "    **Places:**\n" + "\n".join("      - " + p for p in places)),
            ("**Reads:**\n  - `docs/guide.md § The Ferry`", "**Reads:**\n  - `docs/guide.md § The Lighthouse`"),
            ("- **Area:** `docs/guide.md § The Ferry`", "- **Area:** `docs/guide.md § The Lighthouse`"),
            ("- **Goal:** guide-says-when-the-ferry-runs", "- **Goal:** " + goal),
            ("- changes\n\n        **Reason:** The section names the ferry and is where its times are to stand.",
             "- none\n\n        **Reason:** The section names the lighthouse alone.")]:
        assert cold.count(was) == 1, was
        cold = cold.replace(was, now)
    text = cold + "\n\n" + "\n".join(dd.hand_back_part(cold, dd.JUDGMENT, root)) + "\n\n## Settlement\n\n**Ending:** its own settling \\\n**Earlier Reports:**\n  - none\n"
    text = dd.with_report_stamp(text, "2026-01-02T00:00:00Z " + dd.report_hash(root, text, []))
    (root / REPORTS / "handed-off-judgment/2.md").write_text(text, encoding="utf-8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "handed-off-judgment", "Model=a model", "Effort=medium"]) == 0


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_search_on_changed_ground_is_admitted_through_its_rerun(fixtures, work, monkeypatch, capsys):
    root, _, plan, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "search-only-original-ferry-verdict", "direct-ferry-verdict-admission")
    pair = ["guide-says-when-the-ferry-runs=" + goal]
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN] + pair) == 1
    assert "changed, to be run again" in capsys.readouterr().out
    rerun_logged(fixtures, root, monkeypatch, goal, ["`docs/guide.md § The Ferry`"])
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN] + pair) == 0
    assert "1 verdict and 1 search admitted" in capsys.readouterr().out
    text = (root / DESIGN).read_text(encoding="utf-8")
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, dd.read_plan(text))
    assert problems == [] and evidence == {(area, goal): ({"changes"}, source)}


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_rerun_asked_before_changes_were_kept_stands_for_its_search(fixtures, work, monkeypatch, capsys):
    root, _, plan, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "search-only-original-ferry-verdict", "direct-ferry-verdict-admission")
    rerun_logged(fixtures, root, monkeypatch, goal, ["`docs/guide.md § The Ferry`"])
    committed(root)
    # a page an apply wrote, kept as its design was sent back
    (root / "docs/kept.md").write_text(fixtures["island-guide"], encoding="utf-8")
    assert dd.uncommitted_changes(root)
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal]) == 0
    assert "1 verdict and 1 search admitted" in capsys.readouterr().out
    text = (root / DESIGN).read_text(encoding="utf-8")
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, dd.read_plan(text))
    assert problems == [] and evidence == {(area, goal): ({"changes"}, source)}


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_rerun_no_longer_reaching_the_area_leaves_it_for_research(fixtures, work, monkeypatch, capsys):
    root, _, plan, area, goal, *_ = ferry_admission(
        fixtures, work, monkeypatch, "search-only-original-ferry-verdict", "direct-ferry-verdict-admission")
    rerun_logged(fixtures, root, monkeypatch, goal, ["`docs/guide.md § The Lighthouse`"])
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal]) == 1
    assert "no longer reaches it" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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

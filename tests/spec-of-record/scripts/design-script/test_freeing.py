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


def ferry_admission(fixtures, work, monkeypatch, report_key, admission_key, rebuild=True, replacement=None):
    source = REPORTS + "/handed-off-judgment/1.md"
    design_key = "ferry-design-approved-researched-naming-a-gone-design" if rebuild else "ferry-design-agreed-researched"
    root = workstack(work, fixtures, {design_key: DESIGN,
                                      report_key: source, "island-guide": "docs/guide.md"})
    monkeypatch.chdir(root)
    path = root / source
    original = replacement or path.read_text(encoding="utf-8")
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
    root, *_ = ferry_admission(fixtures, work, monkeypatch, "direct-original-ferry-verdict", "direct-ferry-verdict-admission")
    return root, acted(monkeypatch, root, dd.draft_admissions, [DESIGN] + pairs)


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_drafted_admission_is_the_one_the_frame_verifies(fixtures, work, monkeypatch, capsys):
    root, status = drafted(fixtures, work, monkeypatch, ["guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs"])
    assert status == 0 and "1 verdict and 1 search admitted" in capsys.readouterr().out
    text = (root / DESIGN).read_text(encoding="utf-8")
    plan = dd.read_plan(text)
    evidence, _, problems = dd.admitted_research(root / DESIGN, text, plan)
    area = dd.place_of("`docs/guide.md § The Ferry`")
    assert problems == [] and evidence == {(area, plan["goals"][0]): ({"changes"}, REPORTS + "/handed-off-judgment/1.md")}


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-new-timetable")
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_area_whose_text_changed_is_left_for_research(fixtures, work, monkeypatch, capsys):
    root, *_ = ferry_admission(fixtures, work, monkeypatch, "direct-original-ferry-verdict", "direct-ferry-verdict-admission")
    (root / "docs/guide.md").write_text(fixtures["island-guide-with-new-timetable"], encoding="utf-8")
    status = acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=guide-says-when-the-ferry-runs"])
    out = capsys.readouterr().out
    assert status == 1 and "0 verdicts" in out and "changed evidence" in out and "1 left for research" in out


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
@pytest.mark.parametrize("pairs, said", [([], "at least one OLD=NEW pair"), (["guide-says-when-the-ferry-runs=no-such-goal"], "not no-such-goal")])
def test_draft_without_a_pair_of_agreed_goals_is_refused(fixtures, work, monkeypatch, capsys, pairs, said):
    root, status = drafted(fixtures, work, monkeypatch, pairs)
    assert status == 2 and said in capsys.readouterr().err


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.passes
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
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal]) == 0
    capsys.readouterr()
    args = [DESIGN, goal, dd.cite(area)]
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    first = capsys.readouterr().out
    assert source in first and "ferry-times-by-meaning" in first
    view = next((dd.design_folder(root / DESIGN) / "scratch/research").glob("*.json"))
    view.write_text("interrupted", encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    assert capsys.readouterr().out == first


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_lost_original_cannot_be_replaced_by_derived_detail(fixtures, work, monkeypatch, capsys):
    root, _, _, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, "direct-original-ferry-verdict", "direct-ferry-verdict-admission")
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal]) == 0
    args = [DESIGN, goal, dd.cite(area)]
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    (root / source).write_text("incomplete", encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_research, args) == 1
    assert "missing original research" in capsys.readouterr().out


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


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "search-only-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_new_share_supplies_only_route_at_approval(fixtures, work, monkeypatch, capsys):
    root, _, _, area, goal, source, original = ferry_admission(
        fixtures, work, monkeypatch, "search-only-original-ferry-verdict", "direct-ferry-verdict-admission")
    design = root / DESIGN
    current = REPORTS + "/handed-off-judgment/2.md"
    version = dd.version_text(dd.design_version(dd.log_entries(design.read_text(encoding="utf-8")), {}))
    cold = original.split("## Read Assessments")[0].rstrip().replace(
        "handed-off-judgment-1", "handed-off-judgment-2").replace("1.0.0", version)
    cold = cold.replace("initial sweep", "focused research").replace("The ferry makes", "Today the ferry makes")
    cold = cold.replace("1 to 1", "none").replace("    **Places:**\n      - " + dd.cite(area), "    **Places:** none")
    report = cold + "\n\n" + "\n".join(dd.hand_back_part(cold, dd.JUDGMENT, root))
    report += "\n\n## Settlement\n\n**Ending:** its own settling \\\n**Earlier Reports:**\n  - none\n"
    report = dd.with_report_stamp(report, "2026-01-02T00:00:00Z " + dd.report_hash(root, report, []))
    (root / current).write_text(report, encoding="utf-8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "handed-off-judgment", "Model=a model", "Effort=medium"]) == 0

    def replay(search, ctx):
        places = [area] if search["Query"].startswith("Today") else []
        return places, [], None, False
    monkeypatch.setattr(dd, "run_search", replay)
    assert acted(monkeypatch, root, dd.draft_admissions, [DESIGN, "guide-says-when-the-ferry-runs=" + goal]) == 0
    text = design.read_text(encoding="utf-8")
    routes = {}
    assert not dd.union_coverage_problems(root, design, text, dd.log_entries(text), approval=routes)
    assert routes == {source: {"ferry-times-by-meaning": []}, current: {"ferry-times-by-meaning": [dd.cite(area)]}}
    dd.save_routes(design, text, routes)
    stamp = dd.stamp(text)
    previous = dict(dd.read_design(design)[1])["Validated"]
    frozen = text.replace("**Validated:** " + previous, "**Validated:** " + stamp, 1)
    frozen = frozen.replace("**Status:** in-progress", "**Status:** approved", 1)
    design.write_text(frozen, encoding="utf-8")
    monkeypatch.setattr(dd, "run_search", lambda *_: pytest.fail("replayed after approval"))
    args = [DESIGN, goal, dd.cite(area)]
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_research, args) == 0
    output = capsys.readouterr().out
    assert current + " ferry-times-by-meaning" in output
    assert source + " ferry-times-by-meaning" not in output
    dd.save_routes(design, text, {source: routes[current]})
    assert acted(monkeypatch, root, dd.show_research, args) == 1


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "direct-ferry-verdict-admission", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-researched-naming-a-gone-design")
def test_split_and_merged_answers_withdraw_one_contribution(fixtures, work, monkeypatch):
    key = "direct-original-ferry-verdict"
    old = "guide-says-when-the-ferry-runs"
    cold, rest = fixtures[key].split("## Hand-back", 1)
    cold = cold.replace("      - " + old, "      - " + old + "\n      - fares")
    extra = cold[cold.index("      - **Goal:**"):].replace(old, "fares").replace("changes", "none")
    extra = extra.replace("Search Evidence:** none", "Search Evidence:** ferry-times-by-meaning count")
    replacement = cold + extra + "## Hand-back" + rest
    root, _, _, area, goal, source, _ = ferry_admission(
        fixtures, work, monkeypatch, key, "direct-ferry-verdict-admission", replacement=replacement)
    design = root / DESIGN
    text = design.read_text(encoding="utf-8")
    plan = dd.read_plan(text)
    plan["goals"].append("departures")
    links = [{"Original Goal": before, "Goal": after, "Earlier Major": "1", "Link": name, "Basis": "same question"}
             for before, after, name in [(old, goal, "times"), (old, "departures", "split"), ("fares", goal, "merge")]]
    hits = [area]
    monkeypatch.setattr(dd, "run_search", lambda *_: (hits, [], None, False))
    details = []
    expected = {(area, name): ({"changes"}, source) for name in [goal, "departures"]}
    evidence, _, issues = dd.linked_research(design, text, plan, links, details=details)
    assert not issues and evidence == expected
    assert [d["decision"] for d in details] == ["verified"] * 3
    hits.clear()
    details.clear()
    evidence, _, issues = dd.linked_research(design, text, plan, links, details=details)
    assert evidence == expected
    assert len(issues) == 1 and "fares" in issues[0]
    assert [d["question"] for d in details if d["decision"] != "verified"] == ["fares"]

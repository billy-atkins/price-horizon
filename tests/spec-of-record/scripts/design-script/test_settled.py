"""A round's report once the builder has settled it: --check-settled-report and --stamp-settled-report, which hold
the builder's parts to their form and the cold agent's to their fingerprints, and --log-entry, which takes the entry's
counts from the stamped report, each called over a project of fixtures."""
import pytest

from design_script_set import (DESIGN, NAME, REPORTS, SPECS_RUN, TRIAGE, acted, audit_response, committed, design_documents as dd,
                               git, held, plans_linked, project, returned_audit, stamped_as_earlier)
import spec_text

REVIEW, SECOND, RESEARCH = REPORTS + "/independent-review/1.md", REPORTS + "/independent-review/2.md", REPORTS + "/handed-off-judgment/1.md"
ENTRY = [DESIGN, "independent-review", "Model=a model", "Effort=medium", "Led To=validating"]
FINDING, KEPT, FERRY = "reviewer-1-last-crossing-in-winter", "Settlement times-by-season-kept", "`docs/guide.md § The Ferry`"
# each way a settled report a check reports is met: checked, or refused its stamp, writing nothing
MET = [
    pytest.param(dd.check_settled_report, "== check-settled-report " + REVIEW, marks=pytest.mark.action("--check-settled-report")),
    pytest.param(dd.stamp_settled_report, "== stamp-settled-report, not stamped " + REVIEW, marks=pytest.mark.action("--stamp-settled-report")),
]
BUILDERS_PARTS = ("## Hand-back", "## Script Output", "## Causes", "## Settlement")


def settled(work, fixtures, report, at=REVIEW, design="ferry-design-drafted", **more):
    """-> the root of a project holding the guide, the design given and a report at its place."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, report: at, **more})


def refused(work, fixtures, monkeypatch, capsys, action, heading, report):
    """-> what an action printed of a settled report it reports, having held that it exits 1 and writes nothing."""
    root = settled(work, fixtures, report)
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and held(root) == before
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled")
def test_round_settled_in_its_form_passes(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-and-settled")
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "departures-reasoned", "counts-taken-from-the-report")
@pytest.mark.parametrize("report, counts", [
    pytest.param(report, counts, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, counts in [
        ("review-taken-up-and-settled", "**Design Flaws:** 0 \\\n    **Implementation Flaws:** 1 \\\n    **Nits:** 0 \\\n    **Dropped:** 0"),
        ("review-taken-up-its-finding-dropped", "**Design Flaws:** 0 \\\n    **Implementation Flaws:** 0 \\\n    **Nits:** 0 \\\n    **Dropped:** 1"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_entry_of_a_round_takes_its_counts_from_its_report(fixtures, work, monkeypatch, capsys, report, counts):
    root = settled(work, fixtures, report)
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    out = capsys.readouterr().out
    assert "- **Entry:** independent-review-1" in out and "**Design Version:** 1.0.1 \\\n    **Model:** a model \\\n    **Effort:** medium \\\n    " + counts in out


@pytest.mark.passes
@pytest.mark.action("--check-settled-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_check_settled_report_report_and_design_pass_once_the_rounds_entry_stands(fixtures, work, monkeypatch, capsys):
    check, target, heading = dd.check_settled_report, REVIEW, "== check-settled-report " + REVIEW
    root = settled(work, fixtures, "review-taken-up-and-stamped", design="ferry-design-drafted-after-its-first-round")
    assert acted(monkeypatch, root, check, target) == 0
    assert heading + "\n0 problems" in capsys.readouterr().out


@pytest.mark.passes
@pytest.mark.action("--check-design-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_check_design_form_report_and_design_pass_once_the_rounds_entry_stands(fixtures, work, monkeypatch, capsys):
    check, target, heading = dd.check_design_form, DESIGN, "== check-design-form " + NAME
    root = settled(work, fixtures, "review-taken-up-and-stamped", design="ferry-design-drafted-after-its-first-round")
    assert acted(monkeypatch, root, check, target) == 0
    assert heading + "\n0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "counts-taken-from-the-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled")
def test_count_given_an_entry_is_refused(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-and-settled")
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, ENTRY + ["Nits=3"]) == 1
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and "a count given, which is taken from the check's report alone: Nits" in out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("report, said, kept", [
    pytest.param(report, said, kept, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said, kept in [
        ("review-taken-up-its-rationale-changed", "the Findings part no longer holds what its cold agent handed back", "A visitor in winter is left on the quay."),
        ("review-taken-up-its-reviewers-search-changed", "the Searches part no longer holds what its cold agent handed back", "every place giving the hours the ferry keeps \\"),
        ("review-taken-up-its-searches-removed", "the Searches part its cold agent handed back is removed", "## Findings"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_cold_part_changed_since_the_take_up_sends_the_report_back(fixtures, work, monkeypatch, capsys, report, said, kept):
    root = settled(work, fixtures, report)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    out, now = capsys.readouterr().out, (root / REVIEW).read_text(encoding="utf-8")
    assert said in out and "[Name: cold-parts-kept]" in out and "goes back to its cold agent" in out
    # the report goes back cleared of the parts the builder wrote, the cold agent's left as they stand
    assert not any(h in now for h in BUILDERS_PARTS) and kept in now


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-making-no-search-its-builder-adding-one-and-its-rationale-changed")
def test_report_sent_back_is_cleared_of_a_searches_part_the_builder_added(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-making-no-search-its-builder-adding-one-and-its-rationale-changed")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    out, now = capsys.readouterr().out, (root / REVIEW).read_text(encoding="utf-8")
    assert "the Findings part no longer holds what its cold agent handed back" in out and "goes back to its cold agent" in out
    assert "## Searches" not in now and "each-season-named" not in now and not any(h in now for h in BUILDERS_PARTS)
    assert now.startswith("# Check's Report") and "## Findings" in now and "A visitor in winter is left on the quay." in now


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
def test_cold_agents_report_never_taken_up_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "ferry-review-report")
    assert "it holds no Hand-back part: a report a cold agent wrote is taken up by --take-up-report" in out and "[Name: cold-parts-kept]" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "research-taken-up-its-searches-added-after")
def test_searches_part_added_to_research_handing_none_back_is_reported(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "research-taken-up-its-searches-added-after", RESEARCH)
    assert acted(monkeypatch, root, dd.check_settled_report, RESEARCH) == 1
    out = capsys.readouterr().out
    assert "a part its cold agent writes, added after the builder took the report up: Searches" in out and "[Name: cold-parts-kept]" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-settling-its-finding-twice")
def test_finding_settled_twice_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-settling-its-finding-twice")
    assert "Finding %s is settled by 2 Settlements, not exactly one" % FINDING in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param("review-taken-up-settling-another-finding", KEPT + " settles reviewer-1-another-finding, which no Finding of the report is",
        marks=pytest.mark.reads("design-script-taken-up.md", "review-taken-up-settling-another-finding")),
    pytest.param("review-taken-up-its-settlement-naming-a-cause-not-held", KEPT + " names a Cause the report does not hold: times-by-tide",
        marks=pytest.mark.reads("design-script-settled.md", "review-taken-up-its-settlement-naming-a-cause-not-held")),
    pytest.param("review-taken-up-its-settlement-carried-by-a-step-not-held",
        KEPT + " is carried by a step the design does not hold: no-such-step", marks=pytest.mark.reads("design-script-settled.md",
        "review-taken-up-its-settlement-carried-by-a-step-not-held")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_key_naming_no_record_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-justified-by-a-goal-not-held", [KEPT + "'s Justifying Goals name guide-says-what-the-ferry-costs, which is no design goal's Name"]),
        ("review-taken-up-required-by-the-rules-justified-by-goals", [KEPT + " holds a Justifying Goals, which its form gives it only where its Required By names the goals",
                                                                 KEPT + " holds no Justifying Rules, which its form requires where its Required By names the rules"]),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_settlement_unjustified_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-on-the-users-authority-with-no-decision", [KEPT + " holds no User Decision, which its form requires where its Fix Authority is the user's"]),
        ("review-taken-up-keeping-a-design-flaw-on-the-builders-authority", [KEPT + " holds Fix Authority the builder's, where Whose Fix It Is gives the user the call: its Verdict is design flaw"]),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_settlement_against_its_authority_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-its-settlement-stating-order-secondary", KEPT + " states Order secondary, where its lineage gives primary: it lands on no earlier change"),
        ("review-taken-up-its-changed-place-stating-order-tertiary", "states Order tertiary, where its lineage gives primary: it names the findings whose fix it is"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_order_other_than_its_lineage_gives_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert said in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-departing-from-its-verdict-unreasoned")
def test_departure_unreasoned_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-departing-from-its-verdict-unreasoned")
    assert KEPT + " departs from Finding %s in Verdict and holds no Departure Reason" % FINDING in out


def researched(work, fixtures, report):
    """-> the root of a project holding the guide, the walker's notes, a registry of one skill, the design whose log
    names its first research, that research's report and a review's report given."""
    return settled(work, fixtures, report, design="ferry-design-drafted-researched", **{
        "notes-citing-nothing": "docs/notes.md", "project-registry-of-one-skill": "specs/methodology/skills/registered-skills.md",
        "research-taken-up-searching-both-ways": RESEARCH})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-settled.md", "review-taken-up-settling-a-design-flaw-as-the-research-confirmed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_design_flaw_settled_as_the_research_confirmed_passes(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = researched(work, fixtures, "review-taken-up-settling-a-design-flaw-as-the-research-confirmed")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-settled.md", "review-taken-up-settling-a-design-flaw-unconfirmed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_design_flaw_settled_otherwise_with_no_research_confirming_it_is_reported(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = researched(work, fixtures, "review-taken-up-settling-a-design-flaw-unconfirmed")
    before = held(root, "docs")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    out = capsys.readouterr().out
    assert (KEPT + " settles Finding %s, which its writer marked a design flaw, as implementation flaw, and names in no "
            "Confirmed By the research report confirming that verdict" % FINDING) in out
    assert held(root, "docs") == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("verdict, owed", [
    pytest.param("nit", True, marks=pytest.mark.reports),
    pytest.param("set aside", False, marks=pytest.mark.passes),
])
def test_a_design_flaw_the_user_settles_as_a_lesser_verdict_still_owes_its_research(work, verdict, owed):
    rep = {"records": {"Findings": [{"Finding": FINDING, "Verdict": "design flaw"}]},
           "settlements": [{"_line": 0, "Settlement": "kept", "Verdict": verdict, "Fix Authority": "user", "Settled Findings": FINDING,
                            "Departure Reason": "The user has the call."}]}
    ctx = {"rule": lambda part: part, "design_path": work / DESIGN, "root": work, "entries": []}
    problems = [message for _, message in dd.departure_problems(rep, ctx)]
    assert ["names in no Confirmed By" in p for p in problems] == [True] * owed


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-its-settling-reads-leaving-out-the-evidence")
def test_settling_reads_leaving_out_the_evidence_are_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-its-settling-reads-leaving-out-the-evidence")
    assert "its Settling Reads leave out %s, a place the Evidence of a marked Finding names" % FERRY in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-naming-a-folder-its-file-unjudged")
def test_file_beneath_a_named_folder_that_nobody_judged_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-naming-a-folder-its-file-unjudged")
    assert "its Settling Reads leave out `docs/guide.md`, a file beneath `docs`, a folder the Evidence of a marked Finding names" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-naming-a-folder-its-file-read")
def test_named_folder_is_covered_by_its_readable_files(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-naming-a-folder-its-file-read")
    (root / "docs/chart.bin").write_bytes(b"\xff\xfe\x00\x81\x8d")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-holding-no-causes", "it holds no Causes part, which its form requires of it"),
        ("review-taken-up-its-settlement-stating-no-ending", "its Settlement holds no Ending, which its form requires where the report owes the statement of how its check ended"),
        ("review-taken-up-its-cause-holding-no-misses", "Cause times-by-season holds no Misses, which its form requires where it settles a design flaw or an implementation flaw"),
        ("review-taken-up-its-revision-rewriting-no-decision", "Cause times-by-season's Proposed Change holds no Decision Rewritten, which its form requires where its Kind is design fix or step fix"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_builders_part_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-its-tactical-fix-naming-a-search-by-meaning", ["Cause times-by-season's tactical fix names Search each-season-named, a search by meaning, which gives a part of a ranking and never every place its defect stands in",
      "Cause times-by-season's tactical fix leaves out %s, a place its Search found" % FERRY], "tactical-fixes-cover-their-searches"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_coverage_check_settled_report_tactical_fix_naming_no_search_giving_every_place_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.check_settled_report, "== check-settled-report " + REVIEW
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-its-tactical-fix-citing-a-search-not-held", ["Cause times-by-season's Proposed Change names a Search the report does not hold: no-such-search"], "report-keys-name-records"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_record_check_settled_report_tactical_fix_naming_no_search_giving_every_place_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.check_settled_report, "== check-settled-report " + REVIEW
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-its-tactical-fix-naming-a-search-by-meaning", ["Cause times-by-season's tactical fix names Search each-season-named, a search by meaning, which gives a part of a ranking and never every place its defect stands in",
      "Cause times-by-season's tactical fix leaves out %s, a place its Search found" % FERRY], "tactical-fixes-cover-their-searches"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_coverage_stamp_settled_report_tactical_fix_naming_no_search_giving_every_place_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped " + REVIEW
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-its-tactical-fix-citing-a-search-not-held", ["Cause times-by-season's Proposed Change names a Search the report does not hold: no-such-search"], "report-keys-name-records"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_record_stamp_settled_report_tactical_fix_naming_no_search_giving_every_place_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped " + REVIEW
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


def second_round(work, fixtures, report):
    """-> the root of a project holding the design once its first round's entry stands, the first round's report as
    it was stamped, and the second round's report given."""
    return settled(work, fixtures, "review-taken-up-and-stamped", design="ferry-design-drafted-after-its-first-round", **{report: SECOND})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped",
    "second-review-taken-up-landing-on-the-first")
def test_second_round_naming_the_first_and_landing_deeper_passes(fixtures, work, monkeypatch, capsys):
    root = second_round(work, fixtures, "second-review-taken-up-landing-on-the-first")
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 0
    assert "== check-settled-report %s\n0 problems" % SECOND in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped",
    "second-review-taken-up-landing-on-the-first")
def test_second_round_with_a_finding_on_the_first_is_stamped(fixtures, work, monkeypatch):
    root = second_round(work, fixtures, "second-review-taken-up-landing-on-the-first")
    assert acted(monkeypatch, root, dd.stamp_settled_report, SECOND) == 0
    assert dd.report_stamp(spec_text.read(root / SECOND)) is not None


@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--log-entry")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped",
    "second-review-taken-up-landing-on-the-first")
def test_second_rounds_entry_is_appended_once_stamped(fixtures, work, monkeypatch, capsys):
    root = second_round(work, fixtures, "second-review-taken-up-landing-on-the-first")
    if acted(monkeypatch, root, dd.stamp_settled_report, SECOND):
        pytest.fail("could not prepare the stamped second round")
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert "- **Entry:** independent-review-2" in capsys.readouterr().out
    assert "- **Entry:** independent-review-2" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", rule), pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("second-review-taken-up-listing-no-earlier-report", "its Earlier Reports leave out `%s`, a report of the phase's record" % REVIEW, "earlier-reports-listed"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_earlier_second_round_leaving_the_first_out_or_stating_its_order_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    root = second_round(work, fixtures, report)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 1
    out = capsys.readouterr().out
    assert "== check-settled-report " + SECOND in out and said in out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", rule), pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("second-review-taken-up-stating-primary", "states Order primary, where its lineage gives secondary: it lands on `%s § Causes [Cause: times-by-season]`, whose order is primary" % REVIEW, "orders-follow-their-lineage"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_order_second_round_leaving_the_first_out_or_stating_its_order_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    root = second_round(work, fixtures, report)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 1
    out = capsys.readouterr().out
    assert "== check-settled-report " + SECOND in out and said in out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param("second-review-taken-up-landing-on-the-first", None, marks=[pytest.mark.passes, pytest.mark.reads(
        "design-script-settled.md", "second-review-taken-up-landing-on-the-first")]),
    pytest.param("second-review-taken-up-listing-no-earlier-report", "it names `%s § Causes [Cause: times-by-season]`, in a report no entry" % REVIEW,
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-settled.md", "second-review-taken-up-listing-no-earlier-report")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_key_of_a_report_no_entry_of_the_major_version_names_is_read_where_earlier_reports_names_it(fixtures, work, report, said):
    root = second_round(work, fixtures, report)
    text = spec_text.read(root / DESIGN)
    ctx = dd.report_context(root, root / DESIGN, text, "independent-review", 2, dd.log_entries(text))
    problems = [p for _, p in dd.key_problems(dd.read_report(spec_text.read(root / SECOND)), ctx, {})]
    assert problems == [] if said is None else problems and all(said in p for p in problems)


# a round of each kind, its report, the design it is of, the judgment its Cause owns and the file that report's fixture
# stands in
INDEPENDENT = ("independent-review", "ferry-design-drafted", "review-taken-up-and-settled")
POST_APPLY = ("post-apply-review", "ferry-design-applying-to-the-guide-and-the-notes", "post-apply-review-taken-up-searching-the-operative-files-alone")
READS_INDEPENDENT = (pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
                     pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled"))
READS_POST_APPLY = (pytest.mark.reads("design-script-searched.md", *POST_APPLY[1:]),)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("kind, design, report", [
    pytest.param("independent-review", "independent-review-round-before-independent-judgment", INDEPENDENT[2], id="independent-review",
                 marks=pytest.mark.reads("design-script-settled.md", "independent-review-round-before-independent-judgment", INDEPENDENT[2])),
    pytest.param("post-apply-review", "post-apply-round-before-independent-judgment", POST_APPLY[2], id="post-apply-review",
                 marks=[pytest.mark.reads("design-script-settled.md", "post-apply-round-before-independent-judgment"),
                        pytest.mark.reads("design-script-searched.md", POST_APPLY[2])]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
def test_recheck_of_a_round_recording_no_judgments_reads_none(fixtures, work, monkeypatch, capsys, kind, design, report):
    path = REPORTS + "/" + kind + "/1.md"
    root = settled(work, fixtures, report, at=path, design=design, **{"walkers-notes": "docs/notes.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, path) == 0
    assert "0 problems" in capsys.readouterr().out


ROUND_JUDGMENTS = pytest.mark.parametrize("kind, design, report, owned, recorded", [
    pytest.param(*INDEPENDENT, {}, "none", id="independent-review-owning-none", marks=READS_INDEPENDENT),
    pytest.param(*POST_APPLY, {}, "none", id="post-apply-review-owning-none", marks=READS_POST_APPLY),
    pytest.param(*INDEPENDENT, {"winter-judgment-independent-cause": RESEARCH}, "handed-off-judgment-1", id="independent-review-owning-one",
                 marks=[*READS_INDEPENDENT, pytest.mark.reads("design-script-settled.md", "winter-judgment-independent-cause")]),
    pytest.param(*POST_APPLY, {"winter-judgment-post-apply-cause": RESEARCH}, "handed-off-judgment-1", id="post-apply-review-owning-one",
                 marks=[*READS_POST_APPLY, pytest.mark.reads("design-script-settled.md", "winter-judgment-post-apply-cause")]),
])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--log-entry", "recorded-judgments-name-eligible-reports")
@ROUND_JUDGMENTS
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_a_round_records_its_own_judgments_and_flaw_count(fixtures, work, monkeypatch, kind, design, report, owned, recorded):
    path = REPORTS + "/" + kind + "/1.md"
    root = settled(work, fixtures, report, at=path, design=design, **{"walkers-notes": "docs/notes.md", **owned})
    assert acted(monkeypatch, root, dd.stamp_settled_report, path) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, kind, *ENTRY[2:]]) == 0
    entry = dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][2]
    assert entry["Settled Judgments"] == recorded and entry["Implementation Flaws"] == "1"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--check-settled-report", "recorded-judgments-name-eligible-reports")
@ROUND_JUDGMENTS
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-later-no-cause")
def test_recheck_uses_only_the_judgments_recorded_by_its_round(fixtures, work, monkeypatch, capsys, kind, design, report, owned, recorded):
    path = REPORTS + "/" + kind + "/1.md"
    root = settled(work, fixtures, report, at=path, design=design, **{"walkers-notes": "docs/notes.md", **owned})
    assert acted(monkeypatch, root, dd.stamp_settled_report, path) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, kind, *ENTRY[2:]]) == 0
    project(work, fixtures, {"winter-judgment-later-no-cause": REPORTS + "/handed-off-judgment/2.md"})
    assert acted(monkeypatch, root, dd.check_settled_report, path) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("said", [
    pytest.param(said, id=rule, marks=pytest.mark.reports("--check-settled-report", rule))
    for said, rule in [
        ("Settlement winter-hours, settled with the round, names no Cause", "report-in-its-form"),
        ("names winter-crossing in its Settles, a finding its change does not settle", "orders-follow-their-lineage"),
    ]
])
@pytest.mark.parametrize("bad", [
    pytest.param(bad, marks=pytest.mark.reads("design-script-settled.md", bad))
    for bad in [
        "winter-judgment-no-cause",
        "winter-judgment-another-rounds-cause",
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-settling-the-winter-judgment")
def test_judgment_citing_no_cause_of_its_round_is_reported(fixtures, work, monkeypatch, capsys, bad, said):
    root = settled(work, fixtures, "review-settling-the-winter-judgment", **{bad: RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert said in capsys.readouterr().out


def entered_judgment_error(fixtures, work, monkeypatch, capsys, bad):
    root = settled(work, fixtures, "review-settling-the-winter-judgment", **{"winter-judgment-independent-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    project(work, fixtures, {bad: RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    return capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report", "report-in-its-form")
@pytest.mark.parametrize("bad", [
    pytest.param(bad, marks=pytest.mark.reads("design-script-settled.md", bad))
    for bad in [
        "winter-judgment-no-cause",
        "winter-judgment-another-rounds-cause",
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-settling-the-winter-judgment", "winter-judgment-independent-cause")
def test_logged_judgment_reports_a_missing_cause(fixtures, work, monkeypatch, capsys, bad):
    out = entered_judgment_error(fixtures, work, monkeypatch, capsys, bad)
    assert "Settlement winter-hours, settled with the round, names no Cause" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report", "orders-follow-their-lineage")
@pytest.mark.parametrize("bad", [
    pytest.param(bad, marks=pytest.mark.reads("design-script-settled.md", bad))
    for bad in [
        "winter-judgment-no-cause",
        "winter-judgment-another-rounds-cause",
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-settling-the-winter-judgment", "winter-judgment-independent-cause")
def test_logged_judgment_reports_an_unsettled_finding(fixtures, work, monkeypatch, capsys, bad):
    out = entered_judgment_error(fixtures, work, monkeypatch, capsys, bad)
    assert "names winter-crossing in its Settles, a finding its change does not settle" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-its-finding-dropped", "winter-judgment-no-cause")
def test_judgment_alone_makes_its_round_owe_causes(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-its-finding-dropped", **{"winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "it holds no Causes part" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: entry-names-a-stamped-report]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--log-entry", "entry-names-a-stamped-report")
@pytest.mark.parametrize("stamped, now", [
    pytest.param(None, "winter-judgment-independent-cause", id="appears"),
    pytest.param("winter-judgment-independent-cause", None, id="disappears"),
    pytest.param("winter-judgment-independent-cause", "winter-judgment-no-cause", id="contents",
                 marks=pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled", "winter-judgment-independent-cause")
def test_round_entry_refuses_a_judgment_changed_since_the_stamp(fixtures, work, monkeypatch, capsys, stamped, now):
    root = settled(work, fixtures, "review-taken-up-and-settled", **({stamped: RESEARCH} if stamped else {}))
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    (root / RESEARCH).unlink(missing_ok=True)
    if now:
        project(work, fixtures, {now: RESEARCH})
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 1
    assert "stamp no longer current" in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--log-entry")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled", "winter-judgment-independent-cause")
def test_round_entry_refuses_judgments_its_caller_gives(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-and-settled", **{"winter-judgment-independent-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, ENTRY + ["Settled Judgments=none"]) == 1
    assert "derived from the checked round" in capsys.readouterr().out and held(root) == before


FIRST_JUDGMENT, NEXT_JUDGMENT = "handed-off-judgment-1", "handed-off-judgment-2"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("value, earlier, problem", [
    pytest.param(FIRST_JUDGMENT + "; " + FIRST_JUDGMENT, [], "repeated judgment reference", id="duplicate"),
    pytest.param("handed-off-judgment-3", [], "cannot read judgment reference", id="missing"),
    pytest.param("../1", [], "invalid or repeated judgment reference", id="malformed"),
    pytest.param(FIRST_JUDGMENT, [(dd.JUDGMENT, 1, {})], "already settled", id="logged-on-its-own"),
    pytest.param(FIRST_JUDGMENT, [(dd.REVIEWS[0], 1, {"Settled Judgments": FIRST_JUDGMENT})], "already settled", id="claimed-by-round"),
    pytest.param(NEXT_JUDGMENT + "; " + FIRST_JUDGMENT, [], "out of numeric order", id="reversed"),
])
@pytest.mark.reads("design-script-settled.md", "winter-judgment-independent-cause", "winter-judgment-later-no-cause")
def test_recorded_judgment_reference_diagnostics(fixtures, work, value, earlier, problem):
    root = project(work, fixtures, {"winter-judgment-independent-cause": RESEARCH,
                                    "winter-judgment-later-no-cause": REPORTS + "/handed-off-judgment/2.md"})
    selected = dd.round_judgments(root / DESIGN, earlier, {"Settled Judgments": value})
    assert len(selected.problems) == 1 and problem in selected.problems[0]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("recorded", [
    pytest.param(False, id="pending", marks=pytest.mark.passes),
    pytest.param(True, id="recorded", marks=pytest.mark.reports),
])
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_research_settles_on_its_own(fixtures, work, recorded):
    root = project(work, fixtures, {"ferry-research-report": RESEARCH})
    selected = dd.round_judgments(root / DESIGN, [], {"Settled Judgments": FIRST_JUDGMENT} if recorded else None)
    assert selected.reports == {}
    assert selected.problems == (["judgment reference " + FIRST_JUDGMENT + " names research settled on its own"] if recorded else [])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("logged", [pytest.param(True, marks=[pytest.mark.passes, pytest.mark.reads("design-script-settled.md",
    "ferry-design-drafted-after-its-first-round")]), pytest.param(False, marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md",
    "ferry-design-drafted")])])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-holding-misses-for-the-judgments-cause")
def test_misses_that_only_an_unrecorded_judgment_explains(fixtures, work, monkeypatch, capsys, logged):
    root = settled(work, fixtures, "review-holding-misses-for-the-judgments-cause",
                   design="ferry-design-drafted-after-its-first-round" if logged else "ferry-design-drafted")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == (0 if logged else 1)
    assert ("0 problems" if logged else "Cause night-crossing holds a Misses") in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report", "orders-follow-their-lineage")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-changing-the-guide-for-the-judgment-alone", "winter-judgment-independent-cause",
    "winter-judgment-no-cause")
def test_entered_round_checks_a_primary_place_justified_only_by_its_judgment(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-changing-the-guide-for-the-judgment-alone", **{"winter-judgment-independent-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    project(work, fixtures, {"winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "names winter-crossing in its Settles, a finding its change does not settle" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report", "recorded-judgments-name-eligible-reports")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled", "winter-judgment-independent-cause")
def test_recorded_judgment_must_still_identify_the_report(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-and-settled", **{"winter-judgment-independent-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    project(work, fixtures, {"island-guide": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "handed-off-judgment-1 does not identify this design and judgment" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes("--check-settled-report", "report-in-its-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_cut_short_round_owning_a_judgment_without_a_cause_is_checked(fixtures, work, monkeypatch):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes("--stamp-settled-report", "report-in-its-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_cut_short_round_owning_a_judgment_without_a_cause_is_stamped(fixtures, work, monkeypatch):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert dd.report_stamp(spec_text.read(root / REVIEW)) is not None


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--log-entry", "report-in-its-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_cut_short_round_owning_a_judgment_without_a_cause_is_entered(fixtures, work, monkeypatch):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    if acted(monkeypatch, root, dd.stamp_settled_report, REVIEW):
        pytest.fail("could not prepare the stamped round")
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][2]["Settled Judgments"] == "handed-off-judgment-1"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--check-settled-report", "report-in-its-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_cut_short_round_owning_a_judgment_without_a_cause_is_rechecked(fixtures, work, monkeypatch):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    if acted(monkeypatch, root, dd.stamp_settled_report, REVIEW):
        pytest.fail("could not prepare the stamped round")
    if acted(monkeypatch, root, dd.log_entry, ENTRY):
        pytest.fail("could not prepare the logged round")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes("--check-settled-report", "places-in-their-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design",
                   "review-taken-up-cut-short-reading-a-section-the-guide-lacks")
def test_cut_short_round_citing_a_missing_section_is_checked(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-cut-short-reading-a-section-the-guide-lacks", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "The Winter Timetable" not in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes("--stamp-settled-report", "places-in-their-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design",
                   "review-taken-up-cut-short-reading-a-section-the-guide-lacks")
def test_cut_short_round_citing_a_missing_section_is_stamped(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-cut-short-reading-a-section-the-guide-lacks", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert dd.report_stamp(spec_text.read(root / REVIEW)) is not None
    assert "The Winter Timetable" not in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--log-entry", "places-in-their-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design",
                   "review-taken-up-cut-short-reading-a-section-the-guide-lacks")
def test_cut_short_round_citing_a_missing_section_is_entered(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-cut-short-reading-a-section-the-guide-lacks", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    if acted(monkeypatch, root, dd.stamp_settled_report, REVIEW):
        pytest.fail("could not prepare the stamped round")
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][0] == "independent-review"
    assert "The Winter Timetable" not in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports("--check-settled-report", "report-in-its-form")
@pytest.mark.parametrize("logged", [
    pytest.param(False, id="first-settlement"),
    pytest.param(True, id="logged", marks=pytest.mark.action("--stamp-settled-report", "--log-entry")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-independent-cause", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_round_with_no_causes_refuses_a_judgments_citation(fixtures, work, monkeypatch, capsys, logged):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    if logged:
        assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
        assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    project(work, fixtures, {"winter-judgment-independent-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "Settlement winter-hours, settled with the round, names a Cause although the round holds no Causes" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("judgment_present", [pytest.param(True, marks=pytest.mark.reads("design-script-settled.md",
    "winter-judgment-independent-cause")), False])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-settling-the-winter-judgment")
def test_earlier_round_lacks_evidence_to_disprove_an_external_finding(fixtures, work, monkeypatch, judgment_present):
    root = settled(work, fixtures, "review-settling-the-winter-judgment", design="ferry-design-drafted-after-its-first-round")
    if judgment_present:
        project(work, fixtures, {"winter-judgment-independent-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round",
    "review-taken-up-its-settlement-naming-a-cause-not-held")
def test_earlier_round_can_disprove_its_own_finding_for_a_cause(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-its-settlement-naming-a-cause-not-held", design="ferry-design-drafted-after-its-first-round")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "names " + FINDING + " in its Settles, a finding its change does not settle" in capsys.readouterr().out


SIFTED, KEEPING = "review-taken-up-keeping-a-review-observation", "ferry-design-drafted-keeping-the-cafe-hours"
FORMER = "ferry-design-drafted-keeping-observations-under-former-names"
# each way a design's kept observations are met: checked with its form, or as an entry of its log is appended
FORMED = [
    pytest.param(dd.check_design_form, DESIGN, ["== check-design-form " + NAME], id="check-design-form",
                 marks=pytest.mark.action("--check-design-form")),
    pytest.param(dd.log_entry, [DESIGN, "plan-change"], ["== log-entry, not logged", "[Name: kept-observations-in-their-form]"], id="log-entry",
                 marks=pytest.mark.action("--log-entry")),
]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("design, report", [
    pytest.param(KEEPING, SIFTED, id="kept", marks=pytest.mark.reads("design-script-settled.md", KEEPING, SIFTED)),
    pytest.param("ferry-design-drafted", "review-taken-up-passing-the-observation-over", id="passed-over",
        marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
               pytest.mark.reads("design-script-settled.md", "review-taken-up-passing-the-observation-over")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_review_observation_sifted_in_its_form_passes(fixtures, work, monkeypatch, capsys, design, report):
    root = settled(work, fixtures, report, design=design)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-sifting-no-observation", ["Settlement cafe-hours-sifted holds no Sift, which its form requires where its Verdict is a review observation"], "observations-sifted"),
        ("review-taken-up-keeping-the-observation-as-no-record", ["Settlement cafe-hours-sifted's Kept As names cafe-hours-unnoted, which is no record of the design's Kept Observations",
            "Settlement cafe-hours-sifted keeps Finding reviewer-1-quay-cafe-hours, but its Kept As names no record of the design's Kept Observations whose Source names that Finding"], "observations-sifted"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", KEEPING)
def test_sift_check_settled_report_review_observation_sifted_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.check_settled_report, "== check-settled-report " + REVIEW
    root = settled(work, fixtures, report, design=KEEPING)
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in said) and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-sifting-the-observation-on-an-authority", ["Settlement cafe-hours-sifted holds a Fix Authority, which its form gives it only "
            "where its Verdict is other than dropped or a review observation, or is a review observation requiring repair or departing from a writer's mark"], "fixes-on-their-authority"),
        ("review-taken-up-departing-to-an-observation-on-the-builders-authority", [KEPT + " holds Fix Authority the builder's, where Whose Fix It Is gives the user the call: its Verdict is review observation"], "fixes-on-their-authority"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", KEEPING)
def test_authority_check_settled_report_review_observation_sifted_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.check_settled_report, "== check-settled-report " + REVIEW
    root = settled(work, fixtures, report, design=KEEPING)
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in said) and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-sifting-no-observation", ["Settlement cafe-hours-sifted holds no Sift, which its form requires where its Verdict is a review observation"], "observations-sifted"),
        ("review-taken-up-keeping-the-observation-as-no-record", ["Settlement cafe-hours-sifted's Kept As names cafe-hours-unnoted, which is no record of the design's Kept Observations",
            "Settlement cafe-hours-sifted keeps Finding reviewer-1-quay-cafe-hours, but its Kept As names no record of the design's Kept Observations whose Source names that Finding"], "observations-sifted"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", KEEPING)
def test_sift_stamp_settled_report_review_observation_sifted_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped " + REVIEW
    root = settled(work, fixtures, report, design=KEEPING)
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in said) and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", "--stamp-settled-report", rule),
                                      pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("review-taken-up-sifting-the-observation-on-an-authority", ["Settlement cafe-hours-sifted holds a Fix Authority, which its form gives it only "
            "where its Verdict is other than dropped or a review observation, or is a review observation requiring repair or departing from a writer's mark"], "fixes-on-their-authority"),
        ("review-taken-up-departing-to-an-observation-on-the-builders-authority", [KEPT + " holds Fix Authority the builder's, where Whose Fix It Is gives the user the call: its Verdict is review observation"], "fixes-on-their-authority"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", KEEPING)
def test_authority_stamp_settled_report_review_observation_sifted_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped " + REVIEW
    root = settled(work, fixtures, report, design=KEEPING)
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in said) and held(root) == before


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_observations_kept_in_their_form_pass(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, SIFTED, design=KEEPING)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_observations_kept_in_their_form_stand_last_once_an_entry_is_appended(fixtures, work, monkeypatch):
    root = settled(work, fixtures, SIFTED, design=KEEPING)
    suffix = spec_text.read(root / DESIGN).split("## Out of Scope")[1]
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    plan, tail = spec_text.read(root / DESIGN).split("## Out of Scope")
    assert "- **Entry:** plan-change-2" in plan.split("## Design Log Entries")[1]
    assert "## Kept Observations" in tail and tail == suffix


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--log-entry", "--check-design-form")
@pytest.mark.passes("--check-design-form", "kept-observations-in-their-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_design_form_accepts_observations_after_the_new_entry(fixtures, work, monkeypatch):
    root = settled(work, fixtures, SIFTED, design=KEEPING)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_observations_of_a_design_read_through_a_linked_plans_folder_find_their_projects_reports(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, SIFTED, design=KEEPING)
    plans_linked(root)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form ferry-times-in-the-guide\n0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, value, headings", FORMED)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, "ferry-design-drafted-keeping-observations-out-of-form")
def test_observations_out_of_their_form_are_reported(fixtures, work, monkeypatch, capsys, action, value, headings):
    root = settled(work, fixtures, SIFTED, design="ferry-design-drafted-keeping-observations-out-of-form")
    before = held(root)
    assert acted(monkeypatch, root, action, value) == 1
    out = capsys.readouterr().out
    assert all(h in out for h in headings) and held(root) == before
    assert all(s in out for s in [
        "a kept observation leaves out Recommendation Reason, a field its type requires",
        "kept observation fares-unlisted holds no Route, which its form requires where its Triage is folded in or handed on",
        "kept observation fares-unlisted holds no User Words, which its form requires where its Triage is other than open",
        "kept observation quay-renamed has a Recommended Triage that is not one of open, ignored, folded in, handed on: fixed at once",
        "kept observation gull-warning's Source names neither a Finding of a report standing in the design's folder"])


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, FORMER)
def test_observations_under_their_former_names_pass(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, SIFTED, design=FORMER)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, FORMER)
def test_design_keeping_observations_under_their_former_names_takes_an_entry(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, SIFTED, design=FORMER)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    assert "- **Entry:** plan-change-2" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, value, headings", FORMED)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, "ferry-design-drafted-keeping-observations-under-former-names-out-of-form")
def test_observations_under_their_former_names_out_of_form_are_reported(fixtures, work, monkeypatch, capsys, action, value, headings):
    root = settled(work, fixtures, SIFTED, design="ferry-design-drafted-keeping-observations-under-former-names-out-of-form")
    before = held(root)
    assert acted(monkeypatch, root, action, value) == 1
    out = capsys.readouterr().out
    assert all(h in out for h in headings) and held(root) == before
    assert "kept observation fares-unlisted holds no User Words, which its form requires where its Triage is other than open" in out


@pytest.mark.parametrize("design", [
    pytest.param(KEEPING, id="now", marks=pytest.mark.reads("design-script-settled.md", KEEPING)),
    pytest.param(FORMER, id="former", marks=pytest.mark.reads("design-script-settled.md", FORMER)),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_observations_are_left_out_of_the_designs_stamp(fixtures, design):
    assert dd.content_hash(fixtures[design]) == dd.content_hash(fixtures["ferry-design-drafted"])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
@pytest.mark.action("--check-settled-report", "--log-entry")
@pytest.mark.passes("--check-settled-report", "audit-observations-carried")
@pytest.mark.parametrize("triage, run", [
    pytest.param("audit-triage-holding-the-runs-observation", "audit-run-noticing-the-cafe-hours",
        marks=pytest.mark.reads("design-script-settled.md", "audit-triage-holding-the-runs-observation", "audit-run-noticing-the-cafe-hours")),
    pytest.param("audit-report-finding-nothing", "audit-run-noticing-nothing",
        marks=[pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing"),
               pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")]),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_audit_triage_holding_each_of_its_runs_observations_passes(fixtures, work, monkeypatch, capsys, triage, run):
    root = returned_audit(work, fixtures, monkeypatch, triage, run)
    assert acted(monkeypatch, root, dd.check_settled_report, TRIAGE) == 0
    assert "== check-settled-report %s\n0 problems" % TRIAGE in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
@pytest.mark.action("--check-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report", "audit-observations-carried")
@pytest.mark.parametrize("triage, run, said", [
    pytest.param("audit-report-finding-nothing", "audit-run-noticing-the-cafe-hours",
        "the triage leaves out review observation cafe-hours-stale of %s, which it holds as a Finding of its own under its key" % SPECS_RUN,
        marks=[pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing"),
               pytest.mark.reads("design-script-settled.md", "audit-run-noticing-the-cafe-hours")]),
    pytest.param("audit-report-finding-nothing", "audit-run-writing-its-observations-as-notes",
        "%s holds no Review Observations part, which every audit run's report holds, `none` where it noticed none" % SPECS_RUN,
        marks=[pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing"),
               pytest.mark.reads("design-script-settled.md", "audit-run-writing-its-observations-as-notes")]),
    pytest.param("audit-report-finding-nothing", "audit-run-writing-its-observations-as-prose",
        "%s's Review Observations part holds neither `none` nor records in a Finding's form" % SPECS_RUN,
        marks=[pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing"),
               pytest.mark.reads("design-script-settled.md", "audit-run-writing-its-observations-as-prose")]),
    pytest.param("audit-triage-naming-no-run", "audit-run-noticing-nothing",
        "the triage names in its Reads no report of the audit run it triages, one under .ai/tmp/audit-specs/",
        marks=pytest.mark.reads("design-script-settled.md", "audit-triage-naming-no-run", "audit-run-noticing-nothing")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_audit_triage_leaving_out_its_runs_observations_is_reported(fixtures, work, monkeypatch, capsys, triage, run, said):
    root = returned_audit(work, fixtures, monkeypatch, triage, run)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, TRIAGE) == 1
    assert said in capsys.readouterr().out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--stamp-settled-report", "audit-findings-carried")
@pytest.mark.parametrize("changed", [
    pytest.param(False, marks=pytest.mark.passes("--log-entry", "audit-findings-carried")),
    pytest.param(True, marks=[pytest.mark.reports("--log-entry"),
                              pytest.mark.reads("design-script-settled.md", "audit-run-finding-a-term-and-a-blank-line")]),
])
@pytest.mark.parametrize("triage, run", [
    pytest.param("audit-triage-holding-the-runs-observation", "audit-run-noticing-the-cafe-hours",
        marks=pytest.mark.reads("design-script-settled.md", "audit-triage-holding-the-runs-observation", "audit-run-noticing-the-cafe-hours")),
    pytest.param("audit-report-finding-nothing", "audit-run-noticing-nothing",
        marks=[pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing"),
               pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")]),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_first_finding_after_stamp_requires_triage(fixtures, work, monkeypatch, capsys, triage, run, changed):
    root = returned_audit(work, fixtures, monkeypatch, triage, run)
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    if changed:
        project(work, fixtures, {"audit-run-finding-a-term-and-a-blank-line": SPECS_RUN})
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == int(changed)
    assert ("missing Audit Finding" in capsys.readouterr().out) == changed


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--stamp-settled-report", "audit-findings-carried")
@pytest.mark.reports("--log-entry", "audit-findings-carried")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-finding-a-term-and-a-blank-line", "audit-triage-naming-each-finding-of-its-run", "audit-run-noticing-nothing")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_changed_run_prevents_logging_the_stamped_triage(fixtures, work, monkeypatch, capsys):
    root = returned_audit(work, fixtures, monkeypatch, "audit-triage-naming-each-finding-of-its-run", "audit-run-finding-a-term-and-a-blank-line")
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    project(work, fixtures, {"audit-run-noticing-nothing": SPECS_RUN})
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 1
    assert f"Audit Finding absent from {SPECS_RUN}: reader-1@" in capsys.readouterr().out
    assert "**Entry:** audit-triaged-1" not in spec_text.read(root / DESIGN)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.parametrize("changed", [
    pytest.param(False, marks=pytest.mark.passes("--log-entry", "audit-observations-carried")),
    pytest.param(True, marks=[pytest.mark.reports("--log-entry", "audit-observations-carried"),
                              pytest.mark.reads("design-script-settled.md", "audit-run-noticing-the-cafe-hours")]),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_a_new_observation_after_stamping_prevents_logging(fixtures, work, monkeypatch, capsys, changed):
    root = returned_audit(work, fixtures, monkeypatch, "audit-report-finding-nothing", "audit-run-noticing-nothing")
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    if changed:
        project(work, fixtures, {"audit-run-noticing-the-cafe-hours": SPECS_RUN})
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == int(changed)
    assert ("leaves out review observation cafe-hours-stale" in capsys.readouterr().out) == changed


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
@pytest.mark.action("--check-settled-report", "--log-entry")
@pytest.mark.passes("--check-settled-report", "audit-findings-carried")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-finding-a-term-and-a-blank-line", "audit-triage-naming-each-finding-of-its-run")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_audit_triage_naming_each_finding_of_its_run_passes(fixtures, work, monkeypatch, capsys):
    root = returned_audit(work, fixtures, monkeypatch, "audit-triage-naming-each-finding-of-its-run", "audit-run-finding-a-term-and-a-blank-line")
    assert acted(monkeypatch, root, dd.check_settled_report, TRIAGE) == 0
    assert "== check-settled-report %s\n0 problems" % TRIAGE in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
@pytest.mark.action("--check-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report", "audit-findings-carried")
@pytest.mark.parametrize("triage, said", [
    pytest.param(triage, said, marks=pytest.mark.reads("design-script-settled.md", triage)) for triage, said in [
        ("audit-triage-naming-a-finding-its-run-lacks", [
            "missing Audit Finding of %s: script-1@" % SPECS_RUN,
            "missing Audit Finding of %s: script-2@" % SPECS_RUN,
            "Finding extra names an Audit Finding absent from %s: reader-2@" % SPECS_RUN]),
        ("audit-triage-naming-no-finding-of-its-run", [
            "missing Audit Finding of %s: reader-1@" % SPECS_RUN,
            "Finding guide-unkempt-before-the-change holds no Audit Finding, which its form requires where the report is an audit's triage",
            "holds a Description", "holds an Evidence"]),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-finding-a-term-and-a-blank-line")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_audit_triage_leaving_out_a_finding_of_its_run_is_reported(fixtures, work, monkeypatch, capsys, triage, said):
    root = returned_audit(work, fixtures, monkeypatch, triage, "audit-run-finding-a-term-and-a-blank-line")
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, TRIAGE) == 1
    out = capsys.readouterr().out
    assert all(s in out for s in said) and held(root) == before
    assert "script-3@" not in out  # neither the indented diagnostic nor the warning is a source


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
@pytest.mark.parametrize("run, triage, unnamed", [
    pytest.param(run, triage, unnamed, marks=[
        pytest.mark.reports if unnamed else pytest.mark.passes,
        pytest.mark.reads("design-script-reports.md", run), pytest.mark.reads("design-script-settled.md", triage)])
    for run, triage, unnamed in [
        ("heron-code-report-its-finding-of-no-judgment", "audit-triage-naming-no-finding-of-its-run", False),
        ("heron-code-report-its-finding-of-scope-membership", "audit-triage-naming-no-finding-of-its-run", True),
        ("heron-code-report-its-finding-of-scope-membership", "audit-triage-naming-the-scope-finding", False),
    ]
])
def test_code_audits_only_require_sources_for_finding_records(fixtures, run, triage, unnamed):
    problems = dd.audit_finding_problems(dd.read_report(fixtures[triage]), "code", "run.md", fixtures[run])
    assert [p.split("@")[0] for p in problems] == ["missing Audit Finding of run.md: code-1"][:unnamed]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-finding-a-term-and-a-blank-line", "audit-triage-naming-no-finding-of-its-run")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
@pytest.mark.action("--check-settled-report", "--log-entry")
@pytest.mark.parametrize("edited", [pytest.param(False, marks=pytest.mark.passes("--check-settled-report", "audit-findings-carried")),
                                    pytest.param(True, marks=[
                                        pytest.mark.reports("--check-settled-report", "audit-findings-carried"),
                                        pytest.mark.reads("design-script-settled.md", "audit-triage-naming-no-finding-of-its-run-its-finding-renamed")])])
def test_triage_stamped_before_its_findings_named_the_runs_is_read_as_it_was_written(fixtures, work, monkeypatch, capsys, edited):
    root = returned_audit(work, fixtures, monkeypatch, "audit-triage-naming-no-finding-of-its-run", "audit-run-finding-a-term-and-a-blank-line")
    stamped_as_earlier(root, "audit-triaged")
    if edited:
        stamp = dd.report_stamp((root / TRIAGE).read_text(encoding="utf-8"))
        project(work, fixtures, {"audit-triage-naming-no-finding-of-its-run-its-finding-renamed": TRIAGE})
        dd.write_report_stamp(root / TRIAGE, stamp)
    assert acted(monkeypatch, root, dd.check_settled_report, TRIAGE) == int(edited)
    assert ("Audit Finding" in capsys.readouterr().out) == edited


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-finding-a-term-and-a-blank-line", "audit-triage-naming-no-finding-of-its-run")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("edited", [pytest.param(False, marks=pytest.mark.passes("--log-entry")),
                                    pytest.param(True, marks=[
                                        pytest.mark.reports("--log-entry"),
                                        pytest.mark.reads("design-script-settled.md", "audit-triage-naming-no-finding-of-its-run-its-finding-renamed")])])
def test_a_legacy_triage_can_be_logged_only_while_unchanged(fixtures, work, monkeypatch, edited):
    root = returned_audit(work, fixtures, monkeypatch, "audit-triage-naming-no-finding-of-its-run", "audit-run-finding-a-term-and-a-blank-line")
    stamped_as_earlier(root, "audit-triaged")
    if edited:
        stamp = dd.report_stamp((root / TRIAGE).read_text(encoding="utf-8"))
        project(work, fixtures, {"audit-triage-naming-no-finding-of-its-run-its-finding-renamed": TRIAGE})
        dd.write_report_stamp(root / TRIAGE, stamp)
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == int(edited)
    if edited:
        assert (root / DESIGN).read_bytes() == before
    else:
        assert "**Entry:** audit-triaged-1" in spec_text.read(root / DESIGN)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled-reading-a-section-the-guide-lacks")
def test_settlement_citing_a_section_no_version_holds_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-and-settled-reading-a-section-the-guide-lacks")
    assert ("`docs/guide.md § The Winter Timetable` names a section that stands in no version its check could read: "
            "The Winter Timetable") in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reads("design-script-ferry.md", "island-guide", "ferry-diagnosis", "island-guide-with-backticked-crossing")
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("place, said", [
    pytest.param(("docs/guide.md", "The Ferry", None), None, id="section", marks=pytest.mark.passes),
    pytest.param(("docs/diagnosis.md", "Root Causes", "Root Cause: one-season-assumed"), None, id="part", marks=pytest.mark.passes),
    # a key's value is matched exactly, its backticks with it
    pytest.param(("docs/crossings.md", "The Ferry", "Name: `winter`"), None, id="part-key-in-backticks", marks=pytest.mark.passes),
    pytest.param(("docs/crossings.md", "The Ferry", "Name: winter"),
                 "names a part that stands in no version its check could read: Name: winter", id="part-key-without-its-backticks",
                 marks=pytest.mark.reports),
    pytest.param(("docs/timetable.md", None, None), "names a file that stands in no version its check could read: docs/timetable.md",
                 id="file-missing", marks=pytest.mark.reports),
    pytest.param(("docs/guide.md", "The Winter Timetable", None),
                 "names a section that stands in no version its check could read: The Winter Timetable", id="section-missing", marks=pytest.mark.reports),
    # a part is a keyed instance's record or row, so words of the section's prose name none
    pytest.param(("docs/guide.md", "The Ferry", "Quay: north quay"),
                 "names a part that stands in no version its check could read: Quay: north quay", id="part-named-in-prose", marks=pytest.mark.reports),
    # a part's key is matched whole, so a key that is a fragment of another names no part
    pytest.param(("docs/diagnosis.md", "Root Causes", "Root Cause: one-season"),
                 "names a part that stands in no version its check could read: Root Cause: one-season", id="part-key-a-fragment", marks=pytest.mark.reports),
    # a part is looked up within the section the place names, not in another holding the same key
    pytest.param(("docs/diagnosis.md", "Flaws", "Root Cause: one-season-assumed"),
                 "names a part that stands in no version its check could read: Root Cause: one-season-assumed", id="part-in-another-section",
                 marks=pytest.mark.reports),
])
def test_place_resolves_where_its_file_its_section_and_its_part_stand(fixtures, work, place, said):
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-diagnosis": "docs/diagnosis.md",
                                    "island-guide-with-backticked-crossing": "docs/crossings.md"})
    assert dd.unresolved_places(root, "", [(place, None)], {}) == ([] if said is None else ["%s %s" % (dd.cite(place), said)])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_place_the_last_commit_holds_resolves_once_removed(fixtures, work):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md"}))
    (root / "docs/guide.md").unlink()
    assert dd.unresolved_places(root, "", [(("docs/guide.md", "The Lighthouse", None), None)], {}) == []


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("names_its_commit, said", [
    pytest.param(True, [], id="at-its-search", marks=pytest.mark.passes),
    pytest.param(False, ["`docs/guide.md § The Ferry` names a file that stands in no version its check could read: docs/guide.md"],
                 id="at-no-search", marks=pytest.mark.reports),
])
def test_search_s_place_resolves_at_the_commit_it_names(fixtures, work, names_its_commit, said):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md"}))
    commits = {"reviewer-1-ferry": git(root, "rev-parse", "HEAD")} if names_its_commit else {}
    (root / "docs/guide.md").unlink()
    git(root, "commit", "-q", "-a", "-m", "the guide removed")
    assert dd.unresolved_places(root, "", [(("docs/guide.md", "The Ferry", None), "reviewer-1-ferry")], commits) == said


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_place_citing_a_step_s_draft_resolves_in_the_design(fixtures, work):
    root = work / "project"
    root.mkdir(parents=True, exist_ok=True)
    place = (DESIGN, "Design Plan Steps", "Name: ferry-times-stated")
    assert dd.unresolved_places(root, fixtures["ferry-design-applying"], [(place, None)], {}) == []


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_place_in_another_design_that_stands_nowhere_is_reported(fixtures, work):
    root = work / "project"
    root.mkdir(parents=True, exist_ok=True)
    place = (".ai/plans/design-specs/no-such-design.md", "Design Plan Steps", None)
    assert len(dd.unresolved_places(root, fixtures["ferry-design-applying"], [(place, None)], {})) == 1


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
def test_differential_checks_cover_only_the_owned_shared_script(work):
    host, owned = ".ai/skills/lib/host.py", ".ai/skills/lib/spec-of-record/host.py"
    ctx = {"entry": "self-review-2", "entries": [("self-review", 1, {})], "applied": True,
           "root": work, "record": [], "rounds": [], "changes": {host, owned}}
    assert dict(dd.required_checks(ctx))[dd.DIFFERENTIAL] == [(owned, None, None)]


POST_APPLY_ROUND = REPORTS + "/post-apply-review/1.md"
# a post-apply round and a further independent review round, each after the first self-review
SINCE_THE_FIRST = [("self-review", 1, {}), ("post-apply-review", 1, {}), ("independent-review", 2, {})]


def two_rounds(work, fixtures):
    """-> the root of a project holding the reports of both rounds."""
    return project(work, fixtures, {"post-apply-review-revising-a-step": POST_APPLY_ROUND, "second-independent-review-making-a-tactical-fix": SECOND})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-settled.md", "post-apply-review-revising-a-step", "second-independent-review-making-a-tactical-fix")
def test_worked_cases_follow_each_changed_cause_and_settled_flaw(fixtures, work):
    root = two_rounds(work, fixtures)
    ctx = {"entry": "self-review-2", "entries": SINCE_THE_FIRST, "record": [], "applied": False,
           "rounds": dd.rounds_since_the_last_reading(root / DESIGN, SINCE_THE_FIRST, root)}
    assert dict(dd.required_checks(ctx))[dd.WORKED_CASE] == [
        (POST_APPLY_ROUND, "Causes", "Cause: winter"), (POST_APPLY_ROUND, "Findings", "Finding: last-crossing"),
        (SECOND, "Causes", "Cause: spelling")]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-settled.md", "post-apply-review-revising-a-step", "second-independent-review-making-a-tactical-fix")
def test_rounds_a_self_review_already_followed_ask_no_more_worked_cases(fixtures, work):
    root = two_rounds(work, fixtures)
    assert dd.rounds_since_the_last_reading(root / DESIGN, SINCE_THE_FIRST + [("self-review", 2, {})], root) == []


@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("since, follows", [
    ([], True), ([("self-review", 2, {})], False), ([("independent-review", 3, {})], False),
    ([("entered", 1, {"Reason": "sent back"})], False),
], ids=["at-once", "after-another-self-review", "after-a-round-changing-nothing", "in-a-later-phase"])
@pytest.mark.reads("design-script-settled.md", "post-apply-review-revising-a-step", "second-independent-review-making-a-tactical-fix")
def test_a_self_review_follows_only_the_last_rounds_change_of_its_phase(fixtures, work, since, follows):
    root = two_rounds(work, fixtures)
    assert dd.follows_a_rounds_change(root / DESIGN, SINCE_THE_FIRST + since, False) is follows


@pytest.mark.action("--show-phase")
@pytest.mark.passes
def test_a_phases_record_holds_every_report_of_the_phase_that_binds(work):
    log = [("self-review", 1, {}), ("entered", 1, {"Reason": "sent back"}), ("self-review", 2, {}), ("handed-off-judgment", 1, {}),
           ("plan-change", 1, {}), ("independent-review", 1, {})]
    record = dd.phase_record(work / DESIGN, log, False, work)
    assert [path for path, _ in record] == [REPORTS + "/self-review/2.md", REPORTS + "/handed-off-judgment/1.md",
                                            REPORTS + "/independent-review/1.md"]



# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("required, location, reserved", [
    ("the rules", "the work", False),
    ("nothing", "the work", True),
    ("the rules", "handed on", True),
], ids=["necessary", "independent", "handed-on"])
def test_necessary_applied_repair_keeps_observation_and_lineage(required, location, reserved):
    import design_evidence

    observation = {"Finding": "gap", "Verdict": "review observation"}
    report = {"records": {"Causes": [], "Findings": [observation]}}
    repair = {"Settled Findings": "gap", "Verdict": "review observation", "Sift": "required repair",
              "Required By": required, "Lies In": location, "Order": "tertiary", "Places": [{"Place": "docs/guide.md"}]}
    reason = design_evidence.users_call(repair, report, "", "audit-triaged", applied=True)
    assert bool(reason) == reserved
    assert observation == {"Finding": "gap", "Verdict": "review observation"}
    assert repair["Order"] == "tertiary" and repair["Sift"] == "required repair"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("reason, omitted", [
    pytest.param("Unrelated `docs/fares.md` because the fare is unchanged", False, marks=pytest.mark.passes),
    pytest.param("Unrelated `docs/fares.md` because ", True, marks=pytest.mark.reports),
    pytest.param("Unrelated `docs/boats.md` because the boat is unchanged", True, marks=pytest.mark.reports),
])
def test_tactical_fix_accounts_for_an_unrelated_match_by_its_exact_place(work, reason, omitted):
    search = {"Search": "fare", "Query": "fare", "Kind": "terms", "Target": "current-operative-files", "Places": "`docs/fares.md`"}
    fix = {"Kind": "tactical fix", "Search": "fare", "Reason": reason, "Places": [{"Place": "`docs/guide.md`"}]}
    report = {"records": {"Searches": [search], "Causes": [{"Cause": "time", "Proposed Change": [fix]}]}}
    problems = dd.tactical_fix_problems(report, {"rule": str, "applied": True, "reach": set(), "root": work})
    assert bool(problems) == omitted

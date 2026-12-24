"""A round's report once the builder has settled it: --check-settled-report and --stamp-settled-report, which hold
the builder's parts to their form and the cold agent's to their fingerprints, and --log-entry, which takes the entry's
counts from the stamped report, each called over a project of fixtures."""
import pytest

from design_script_set import (DESIGN, NAME, REPORTS, SPECS_RUN, TRIAGE, acted, committed, design_documents as dd,
                               git, held, plans_linked, project, returned_audit)

REVIEW, SECOND, RESEARCH = REPORTS + "/adversarial-review/1.md", REPORTS + "/adversarial-review/2.md", REPORTS + "/handed-off-judgment/1.md"
ENTRY = [DESIGN, "adversarial-review", "Model=a model", "Effort=medium", "Led To=validating"]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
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
    assert "- **Entry:** adversarial-review-1" in out and "**Design Version:** 1.0.1 \\\n    **Model:** a model \\\n    **Effort:** medium \\\n    " + counts in out


@pytest.mark.passes
@pytest.mark.parametrize("check, target, heading", [
    pytest.param(dd.check_settled_report, REVIEW, "== check-settled-report " + REVIEW, marks=pytest.mark.action("--check-settled-report")),
    pytest.param(dd.check_design_form, DESIGN, "== check-design-form " + NAME, marks=pytest.mark.action("--check-design-form")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_form_once_the_rounds_entry_stands(fixtures, work, monkeypatch, capsys, check, target, heading):
    root = settled(work, fixtures, "review-taken-up-and-stamped", design="ferry-design-drafted-after-its-first-round")
    assert acted(monkeypatch, root, check, target) == 0
    assert heading + "\n0 problems" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-review-report")
def test_cold_agents_report_never_taken_up_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "ferry-review-report")
    assert "it holds no Hand-back part: a report a cold agent wrote is taken up by --take-up-report" in out and "[Name: cold-parts-kept]" in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-settling-its-finding-twice")
def test_finding_settled_twice_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-settling-its-finding-twice")
    assert "Finding %s is settled by 2 Settlements, not exactly one" % FINDING in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-justified-by-a-goal-not-held", [KEPT + "'s Justifying Goals name guide-says-what-the-ferry-costs, which is no design goal's Name"]),
        ("review-taken-up-required-by-the-rules-justified-by-goals", [KEPT + " holds a Justifying Goals, which its form gives it only where its Required By names the goals",
                                                                 KEPT + " holds no Justifying Rules, which its form requires where its Required By names the rules"]),
        ("review-taken-up-on-the-users-authority-with-no-decision", [KEPT + " holds no User Decision, which its form requires where its Fix Authority is the user's"]),
        ("review-taken-up-keeping-a-design-flaw-on-the-builders-authority", [KEPT + " holds Fix Authority the builder's, where Whose Fix It Is gives the user the call: its Verdict is design flaw"]),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_settlement_unjustified_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-settled.md", "review-taken-up-settling-a-design-flaw-as-the-research-confirmed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_design_flaw_settled_as_the_research_confirmed_passes(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "review-taken-up-settling-a-design-flaw-as-the-research-confirmed")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-settled.md", "review-taken-up-settling-a-design-flaw-unconfirmed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_design_flaw_settled_otherwise_with_no_research_confirming_it_is_reported(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "review-taken-up-settling-a-design-flaw-unconfirmed")
    before = held(root, "docs")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    out = capsys.readouterr().out
    assert (KEPT + " settles Finding %s, which its writer marked a design flaw, as implementation flaw on the builder's "
            "authority, and names in no Confirmed By the research report confirming that verdict" % FINDING) in out
    assert held(root, "docs") == before


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-its-settling-reads-leaving-out-the-evidence")
def test_settling_reads_leaving_out_the_evidence_are_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-its-settling-reads-leaving-out-the-evidence")
    assert "its Settling Reads leave out %s, a place the Evidence of a marked Finding names" % FERRY in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-its-tactical-fix-naming-a-search-by-meaning", ["Cause times-by-season's tactical fix names Search each-season-named, a search by meaning, which gives a part of a ranking and never every place its defect stands in",
      "Cause times-by-season's tactical fix leaves out %s, a place its Search found" % FERRY]),
        ("review-taken-up-its-tactical-fix-citing-a-search-not-held", ["Cause times-by-season's Proposed Change cites a Search the report does not hold: no-such-search"]),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_tactical_fix_naming_no_search_giving_every_place_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert all(s in out for s in said)


def second_round(work, fixtures, report):
    """-> the root of a project holding the design once its first round's entry stands, the first round's report as
    it was stamped, and the second round's report given."""
    return settled(work, fixtures, "review-taken-up-and-stamped", design="ferry-design-drafted-after-its-first-round", **{report: SECOND})


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
@pytest.mark.action("--check-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped",
    "second-review-taken-up-landing-on-the-first")
def test_second_round_naming_the_first_and_landing_deeper_passes(fixtures, work, monkeypatch, capsys):
    root = second_round(work, fixtures, "second-review-taken-up-landing-on-the-first")
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 0
    assert "== check-settled-report %s\n0 problems" % SECOND in capsys.readouterr().out
    assert acted(monkeypatch, root, dd.stamp_settled_report, SECOND) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert "- **Entry:** adversarial-review-2" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", rule), pytest.mark.reads("design-script-settled.md", report)])
    for report, said, rule in [
        ("second-review-taken-up-listing-no-earlier-report", "its Earlier Reports leave out `%s`, a report of the phase's record" % REVIEW, "earlier-reports-listed"),
        ("second-review-taken-up-stating-primary", "states Order primary, where its lineage gives secondary: it lands on `%s § Causes [Cause: times-by-season]`, whose order is primary" % REVIEW, "orders-follow-their-lineage"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_second_round_leaving_the_first_out_or_stating_its_order_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    root = second_round(work, fixtures, report)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 1
    out = capsys.readouterr().out
    assert "== check-settled-report " + SECOND in out and said in out and held(root) == before


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("membership, kind, design, report, owned, older", [
    pytest.param("older", "adversarial-review", "ferry-design-drafted", "review-taken-up-and-settled", "winter-judgment-adversarial-cause",
     "adversarial-round-before-independent-judgment",
                 marks=pytest.mark.reads("design-script-settled.md", "adversarial-round-before-independent-judgment",
                     "review-taken-up-and-settled", "winter-judgment-no-cause")),
    pytest.param("older", "post-apply-review", "ferry-design-applying-to-the-guide-and-the-notes", "post-apply-review-taken-up-searching-the-operative-files-alone",
     "winter-judgment-post-apply-cause", "post-apply-round-before-independent-judgment",
                 marks=[pytest.mark.reads("design-script-searched.md", "post-apply-review-taken-up-searching-the-operative-files-alone"),
                     pytest.mark.reads("design-script-settled.md", "post-apply-round-before-independent-judgment", "winter-judgment-no-cause")]),
    pytest.param("none", "adversarial-review", "ferry-design-drafted", "review-taken-up-and-settled", "winter-judgment-adversarial-cause",
     "adversarial-round-before-independent-judgment",
                 marks=[pytest.mark.action("--stamp-settled-report", "--log-entry"),
                        pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"), pytest.mark.reads("design-script-settled.md",
                     "review-taken-up-and-settled", "winter-judgment-later-no-cause")]),
    pytest.param("none", "post-apply-review", "ferry-design-applying-to-the-guide-and-the-notes", "post-apply-review-taken-up-searching-the-operative-files-alone",
     "winter-judgment-post-apply-cause", "post-apply-round-before-independent-judgment",
                 marks=[pytest.mark.action("--stamp-settled-report", "--log-entry"),
                        pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes",
                     "post-apply-review-taken-up-searching-the-operative-files-alone"), pytest.mark.reads("design-script-settled.md",
                     "winter-judgment-later-no-cause")]),
    pytest.param("owned", "adversarial-review", "ferry-design-drafted", "review-taken-up-and-settled", "winter-judgment-adversarial-cause",
     "adversarial-round-before-independent-judgment",
                 marks=[pytest.mark.action("--stamp-settled-report", "--log-entry"),
                        pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"), pytest.mark.reads("design-script-settled.md",
                     "review-taken-up-and-settled", "winter-judgment-adversarial-cause", "winter-judgment-later-no-cause")]),
    pytest.param("owned", "post-apply-review", "ferry-design-applying-to-the-guide-and-the-notes", "post-apply-review-taken-up-searching-the-operative-files-alone",
     "winter-judgment-post-apply-cause", "post-apply-round-before-independent-judgment",
                 marks=[pytest.mark.action("--stamp-settled-report", "--log-entry"),
                        pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes",
                     "post-apply-review-taken-up-searching-the-operative-files-alone"), pytest.mark.reads("design-script-settled.md",
                     "winter-judgment-later-no-cause", "winter-judgment-post-apply-cause")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_recheck_uses_only_the_judgments_recorded_by_its_round(fixtures, work, monkeypatch, capsys, kind, design, report, owned, older, membership):
    path = REPORTS + "/" + kind + "/1.md"
    root = settled(work, fixtures, report, at=path, design=older if membership == "older" else design,
                   **{"walkers-notes": "docs/notes.md"})
    if membership == "older":
        project(work, fixtures, {"winter-judgment-no-cause": RESEARCH})
    else:
        if membership == "owned":
            project(work, fixtures, {owned: RESEARCH})
        assert acted(monkeypatch, root, dd.stamp_settled_report, path) == 0
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, kind, *ENTRY[2:]]) == 0
        entry = dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][2]
        assert entry["Settled Judgments"] == ("handed-off-judgment-1" if membership == "owned" else "none")
        assert entry["Implementation Flaws"] == "1"
        project(work, fixtures, {"winter-judgment-later-no-cause": REPORTS + "/handed-off-judgment/2.md"})
    assert acted(monkeypatch, root, dd.check_settled_report, path) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report")
@pytest.mark.parametrize("bad", [
    pytest.param(bad, marks=pytest.mark.reads("design-script-settled.md", bad))
    for bad in [
        "winter-judgment-no-cause",
        "winter-judgment-another-rounds-cause",
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-settling-the-winter-judgment", "winter-judgment-adversarial-cause")
def test_owned_judgment_must_cite_this_cause_and_justifies_its_primary_place(fixtures, work, monkeypatch, capsys, bad):
    root = settled(work, fixtures, "review-settling-the-winter-judgment", **{bad: RESEARCH})
    for logged in (False, True):
        if logged:
            project(work, fixtures, {"winter-judgment-adversarial-cause": RESEARCH})
            assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
            assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
            project(work, fixtures, {bad: RESEARCH})
        assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
        out = capsys.readouterr().out
        assert "Settlement winter-hours, settled with the round, cites no Cause" in out
        assert "names winter-crossing in its Settles, a finding its change does not settle" in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-its-finding-dropped", "winter-judgment-no-cause")
def test_judgment_alone_makes_its_round_owe_causes(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-its-finding-dropped", **{"winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "it holds no Causes part" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-names-a-stamped-report]
@pytest.mark.action("--log-entry")
@pytest.mark.reports("--log-entry")
@pytest.mark.parametrize("change", [
    pytest.param("appears", marks=pytest.mark.reports("entry-names-a-stamped-report")),
    pytest.param("disappears", marks=pytest.mark.reports("entry-names-a-stamped-report")), pytest.param("contents", marks=[pytest.mark.reports("entry-names-a-stamped-report"),
                        pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")]), "caller"])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled", "winter-judgment-adversarial-cause")
def test_round_entry_refuses_stale_or_supplied_membership(fixtures, work, monkeypatch, capsys, change):
    root = settled(work, fixtures, "review-taken-up-and-settled")
    if change != "appears":
        project(work, fixtures, {"winter-judgment-adversarial-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    fields = ENTRY
    if change == "appears":
        project(work, fixtures, {"winter-judgment-adversarial-cause": RESEARCH})
    elif change == "disappears":
        (root / RESEARCH).unlink()
    elif change == "contents":
        project(work, fixtures, {"winter-judgment-no-cause": RESEARCH})
    else:
        fields = ENTRY + ["Settled Judgments=none"]
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, fields) == 1
    assert ("derived from the checked round" if change == "caller" else "stamp no longer current") in capsys.readouterr().out
    assert held(root) == before


FIRST_JUDGMENT, NEXT_JUDGMENT = "handed-off-judgment-1", "handed-off-judgment-2"


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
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
@pytest.mark.reads("design-script-settled.md", "winter-judgment-adversarial-cause", "winter-judgment-later-no-cause")
def test_recorded_judgment_reference_diagnostics(fixtures, work, value, earlier, problem):
    root = project(work, fixtures, {"winter-judgment-adversarial-cause": RESEARCH,
                                    "winter-judgment-later-no-cause": REPORTS + "/handed-off-judgment/2.md"})
    selected = dd.round_judgments(root / DESIGN, earlier, {"Settled Judgments": value})
    assert len(selected.problems) == 1 and problem in selected.problems[0]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-settled-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-changing-the-guide-for-the-judgment-alone", "winter-judgment-adversarial-cause",
    "winter-judgment-no-cause")
def test_entered_round_checks_a_primary_place_justified_only_by_its_judgment(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-changing-the-guide-for-the-judgment-alone", **{"winter-judgment-adversarial-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    project(work, fixtures, {"winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "names winter-crossing in its Settles, a finding its change does not settle" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled", "winter-judgment-adversarial-cause")
def test_recorded_judgment_must_still_identify_the_report(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-and-settled", **{"winter-judgment-adversarial-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    project(work, fixtures, {"island-guide": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "handed-off-judgment-1 does not identify this design and judgment" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_cut_short_round_owns_a_judgment_without_requiring_a_cause(fixtures, work, monkeypatch):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][2]["Settled Judgments"] == "handed-off-judgment-1"
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-settled-report", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design",
                   "review-taken-up-cut-short-reading-a-section-the-guide-lacks")
def test_cut_short_round_citing_a_section_no_version_holds_is_settled_and_entered(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-cut-short-reading-a-section-the-guide-lacks", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert "The Winter Timetable" not in capsys.readouterr().out
    assert dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][0] == "adversarial-review"


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("logged", [False, True], ids=["first-settlement", "logged"])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-settled.md", "winter-judgment-adversarial-cause", "winter-judgment-no-cause")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_round_with_no_causes_refuses_a_judgments_citation(fixtures, work, monkeypatch, capsys, logged):
    root = settled(work, fixtures, "review-taken-up-cut-short-by-a-freeing", design="ferry-design-freed-of-a-complete-design",
                   **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md", "winter-judgment-no-cause": RESEARCH})
    if logged:
        assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
        assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    project(work, fixtures, {"winter-judgment-adversarial-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "Settlement winter-hours, settled with the round, cites a Cause although the round holds no Causes" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("judgment_present", [pytest.param(True, marks=pytest.mark.reads("design-script-settled.md",
    "winter-judgment-adversarial-cause")), False])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-settling-the-winter-judgment")
def test_earlier_round_lacks_evidence_to_disprove_an_external_finding(fixtures, work, monkeypatch, judgment_present):
    root = settled(work, fixtures, "review-settling-the-winter-judgment", design="ferry-design-drafted-after-its-first-round")
    if judgment_present:
        project(work, fixtures, {"winter-judgment-adversarial-cause": RESEARCH})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round",
    "review-taken-up-its-settlement-naming-a-cause-not-held")
def test_earlier_round_can_disprove_its_own_finding_for_a_cause(fixtures, work, monkeypatch, capsys):
    root = settled(work, fixtures, "review-taken-up-its-settlement-naming-a-cause-not-held", design="ferry-design-drafted-after-its-first-round")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert "names " + FINDING + " in its Settles, a finding its change does not settle" in capsys.readouterr().out


SIFTED, KEEPING = "review-taken-up-keeping-a-review-observation", "observations-keeping-the-cafe-hours"


def kept_in_the_design(work, fixtures, observations=None, settlement=None):
    """-> the root of a project holding the guide, the design drafted with the Observations section given after its
    other parts, and a review's report holding a review observation, its Settlement part the one given."""
    root = settled(work, fixtures, SIFTED)
    if observations:
        design = root / DESIGN
        text = design.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + fixtures[observations].rstrip("\n") + "\n"
        design.write_text(text, encoding="utf-8", newline="\n")
    if settlement:
        text = (root / REVIEW).read_text(encoding="utf-8")
        text = text[:text.index("## Settlement\n")] + fixtures[settlement].rstrip("\n") + "\n"
        (root / REVIEW).write_text(text, encoding="utf-8", newline="\n")
    return root


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("observations, settlement", [
    pytest.param(KEEPING, None, id="kept", marks=pytest.mark.reads("design-script-settled.md", KEEPING)),
    pytest.param(None, "settlement-passing-the-observation-over", id="passed-over",
        marks=pytest.mark.reads("design-script-settled.md", "settlement-passing-the-observation-over")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED)
def test_review_observation_sifted_in_its_form_passes(fixtures, work, monkeypatch, capsys, observations, settlement):
    root = kept_in_the_design(work, fixtures, observations, settlement)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out and held(root) == before


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("settlement, said", [
    pytest.param(settlement, said, marks=pytest.mark.reads("design-script-settled.md", settlement))
    for settlement, said in [
        ("settlement-sifting-no-observation", ["Settlement cafe-hours-sifted holds no Sift, which its form requires where its Verdict is a review observation"]),
        ("settlement-sifting-the-observation-on-an-authority", ["Settlement cafe-hours-sifted holds a Fix Authority, which its form gives it only "
            "where its Verdict is other than dropped or a review observation, or is a review observation departing from a writer's mark"]),
        ("settlement-keeping-the-observation-as-no-record", ["Settlement cafe-hours-sifted's Kept As names cafe-hours-unnoted, which is no record of the design's Observations",
            "Settlement cafe-hours-sifted keeps Finding reviewer-1-quay-cafe-hours, but its Kept As names no record of the design's Observations whose Source names that Finding"]),
        ("settlement-departing-to-an-observation-on-the-builders-authority", [KEPT + " holds Fix Authority the builder's, where Whose Fix It Is gives the user the call: its Verdict is review observation"]),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_review_observation_sifted_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, action, heading, settlement, said):
    root = kept_in_the_design(work, fixtures, KEEPING, settlement)
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in said) and held(root) == before


# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--check-design-form", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_observations_kept_in_their_form_pass_and_stand_last(fixtures, work, monkeypatch, capsys):
    root = kept_in_the_design(work, fixtures, KEEPING)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form ferry-times-in-the-guide\n0 problems" in capsys.readouterr().out
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 0
    text = (root / DESIGN).read_text(encoding="utf-8")
    assert "- **Entry:** plan-change-2" in text and text.index("## Out of Scope") < text.index("## Observations")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, KEEPING)
def test_observations_of_a_design_read_through_a_linked_plans_folder_find_their_projects_reports(fixtures, work, monkeypatch, capsys):
    root = kept_in_the_design(work, fixtures, KEEPING)
    plans_linked(root)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form ferry-times-in-the-guide\n0 problems" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
@pytest.mark.action("--check-design-form", "--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", SIFTED, "observations-out-of-their-form")
def test_observations_out_of_their_form_are_reported_and_refuse_an_entry(fixtures, work, monkeypatch, capsys):
    root = kept_in_the_design(work, fixtures, "observations-out-of-their-form")
    before = held(root)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(s in out for s in [
        "a kept observation leaves out Recommendation Reason, a field its type requires",
        "kept observation fares-unlisted holds no Route, which its form requires where its Triage is folded in or handed on",
        "kept observation fares-unlisted holds no User's Words, which its form requires where its Triage is other than open",
        "kept observation quay-renamed has a Recommended Triage that is not one of open, ignored, folded in, handed on: fixed at once",
        "kept observation gull-warning's Source names neither a Finding of a report standing in the design's folder"])
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-change"]) == 1
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and "[Name: kept-observations-in-their-form]" in out and held(root) == before


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-settled.md", KEEPING)
def test_observations_are_left_out_of_the_designs_stamp(fixtures):
    text = fixtures["ferry-design-drafted"].rstrip("\n") + "\n"
    assert dd.content_hash(text + "\n" + fixtures[KEEPING].rstrip("\n") + "\n") == dd.content_hash(text)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled-reading-a-section-the-guide-lacks")
def test_settlement_citing_a_section_no_version_holds_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-taken-up-and-settled-reading-a-section-the-guide-lacks")
    assert ("`docs/guide.md § The Winter Timetable` names a section that stands in no version its check could read: "
            "The Winter Timetable") in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reads("design-script-ferry.md", "island-guide", "ferry-diagnosis", "island-guide-with-backticked-crossing")
@pytest.mark.parametrize("place, said", [
    (("docs/guide.md", "The Ferry", None), None),
    (("docs/diagnosis.md", "Root Causes", "Root Cause: one-season-assumed"), None),
    # a citation holds none of the backticks a part's key is written in, so the key resolves without them
    (("docs/crossings.md", "The Ferry", "Name: winter"), None),
    (("docs/timetable.md", None, None), "names a file that stands in no version its check could read: docs/timetable.md"),
    (("docs/guide.md", "The Winter Timetable", None), "names a section that stands in no version its check could read: The Winter Timetable"),
    # a part is a keyed instance's record or row, so words of the section's prose name none
    (("docs/guide.md", "The Ferry", "Quay: north quay"), "names a part that stands in no version its check could read: Quay: north quay"),
    # a part's key is matched whole, so a key that is a fragment of another names no part
    (("docs/diagnosis.md", "Root Causes", "Root Cause: one-season"), "names a part that stands in no version its check could read: Root Cause: one-season"),
    # a part is looked up within the section the place names, not in another holding the same key
    (("docs/diagnosis.md", "Flaws", "Root Cause: one-season-assumed"),
     "names a part that stands in no version its check could read: Root Cause: one-season-assumed"),
], ids=["section", "part", "part-key-in-backticks", "file-missing", "section-missing", "part-named-in-prose", "part-key-a-fragment",
        "part-in-another-section"])
def test_place_resolves_where_its_file_its_section_and_its_part_stand(fixtures, work, place, said):
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-diagnosis": "docs/diagnosis.md",
                                    "island-guide-with-backticked-crossing": "docs/crossings.md"})
    assert dd.unresolved_places(root, "", [(place, None)], {}) == ([] if said is None else ["%s %s" % (dd.cite(place), said)])


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_place_the_last_commit_holds_resolves_once_removed(fixtures, work):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md"}))
    (root / "docs/guide.md").unlink()
    assert dd.unresolved_places(root, "", [(("docs/guide.md", "The Lighthouse", None), None)], {}) == []


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("commits, found", [({"reviewer-1-ferry": "searched"}, 0), ({}, 1)], ids=["at-its-search", "at-no-search"])
def test_search_s_place_resolves_at_the_commit_it_names(fixtures, work, commits, found):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md"}))
    searched = git(root, "rev-parse", "HEAD")
    (root / "docs/guide.md").unlink()
    git(root, "commit", "-q", "-a", "-m", "the guide removed")
    given = {k: searched for k in commits}
    assert len(dd.unresolved_places(root, "", [(("docs/guide.md", "The Ferry", None), "reviewer-1-ferry")], given)) == found


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_place_citing_a_step_s_draft_resolves_in_the_design(fixtures, work):
    root = work / "project"
    root.mkdir(parents=True, exist_ok=True)
    place = (DESIGN, "Design Plan Steps", None)
    assert dd.unresolved_places(root, fixtures["ferry-design-applying"], [(place, None)], {}) == []


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
def test_worked_cases_follow_each_changed_cause_and_settled_flaw(work, monkeypatch):
    entries = [("self-review", 1, {}), ("post-apply-review", 1, {}), ("adversarial-review", 2, {})]
    design = work / DESIGN
    reports = [
        {"records": {"Causes": [{"Cause": "winter", "Proposed Change": "step fix"}],
                     "Findings": [{"Finding": "last-crossing", "Verdict": "implementation flaw"}]}, "settlements": []},
        {"records": {"Causes": [{"Cause": "spelling", "Proposed Change": [{"Kind": "tactical fix",
                      "Fix": "The seasonal rule is correct. Restore the winter time copied as 16:50 to 16:05. Summer stays at 18:00."}]}, {"Cause": "unchanged"}],
                     "Findings": []}, "settlements": []}]
    monkeypatch.setattr(dd, "load_report", lambda path, kind, n: reports[n - 1])
    rounds = dd.round_change_followed(design, entries, False, work)
    ctx = {"entry": "self-review-2", "entries": entries, "round": rounds, "record": [], "applied": False}
    worked = dict(dd.required_checks(ctx))[dd.WORKED_CASE]
    assert worked == [(REPORTS + "/post-apply-review/1.md", "Causes", "Cause: winter"),
                      (REPORTS + "/post-apply-review/1.md", "Findings", "Finding: last-crossing"),
                      (REPORTS + "/adversarial-review/2.md", "Causes", "Cause: spelling")]
    assert not dd.round_change_followed(design, entries + [("self-review", 2, {})], False, work)

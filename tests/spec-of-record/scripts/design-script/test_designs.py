"""One design document checked and shown: its form, the headings it cites, the places its steps' What names against
its Kind, the validation review and its stamp, and the parts of a design naming a part, each action called in a
project of fixtures; a design's Drafts read as the files will stand, a construct against its definition as the Drafts
leave it and a citation against the headings the Drafts create."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, design_documents as dd, held, project

GOAL, OUTCOME = "guide-says-when-the-ferry-runs", "crossing-planned-from-the-guide"
RESEARCH = REPORTS + "/handed-off-judgment/1.md"
REGISTRY = "specs/methodology/skills/registered-skills.md"


def design_case(key, *values):
    return pytest.param(key, *values, marks=pytest.mark.reads("design-script-designs.md", key))


def a_design(work, fixtures, key, at=DESIGN, **more):
    """-> the root of a project holding the guide and the design of the fixture given, at its place in the plans
    folder or at the place given, with the further fixtures given at their paths."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", key: at, **more})


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    design_case("ferry-design-not-started"),
    design_case("ferry-design-agreed-undrafted"),
    design_case("ferry-design-drafted"),
    design_case("ferry-design-approved"),
    design_case("ferry-design-applying-edited-since-its-stamp"),
])
def test_form_passes_a_design_in_its_form(fixtures, work, monkeypatch, capsys, key):
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.reads("design-script-designs.md", "ferry-design-holding-a-field-out-of-its-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_field_out_of_the_form(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-holding-a-field-out-of-its-form"), dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "its header" in out and "Reviewed By" in out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-holding-a-target")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_target_field(fixtures, work, monkeypatch, capsys):
    # its steps' What states where it changes and creates, so a Target field is a part the form does not hold
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-holding-a-target"), dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    # reported once, as the header's one rule reports any field the form does not take
    assert "its header gives Target, a field its form does not take" in out and "1 problem" in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
def test_cited_heading_that_stands_passes(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafted"), dd.check_cited_headings, DESIGN) == 0
    assert "1 citation, 0 broken" in capsys.readouterr().out


@pytest.mark.reads("design-script-designs.md", "ferry-design-citing-a-heading-standing-nowhere")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
def test_cited_heading_that_does_not_stand_is_reported(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-citing-a-heading-standing-nowhere"), dd.check_cited_headings, DESIGN) == 1
    out = capsys.readouterr().out
    assert "BROKEN" in out and "§ The Harbor" in out and "no such heading" in out and "1 broken" in out


@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
def test_proposal_citing_nothing_is_refused(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"notes-citing-nothing": "notes.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, "notes.md") == 2
    assert "no cross-file citations found" in capsys.readouterr().err


@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-kind")
@pytest.mark.passes
@pytest.mark.parametrize("key, at, plans", [
    design_case("ferry-design-drafted", DESIGN, None),
    design_case("code-design-drafted", ".ai/plans/implement-specs/code-design.md", ".ai/plans/implement-specs"),
])
def test_steps_places_of_the_designs_kind_pass(fixtures, work, monkeypatch, capsys, key, at, plans):
    root = a_design(work, fixtures, key, at, **{"project-registry-of-one-skill": REGISTRY})
    assert acted(monkeypatch, root, dd.check_kind_of_steps, at, plans) == 0
    assert "0 problems" in capsys.readouterr().out


@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-kind")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    design_case("ferry-design-targeting-a-canon-file", "a step's What names a canon-specs file in a documentation design: specs/methodology/code.md"),
    design_case("ferry-design-targeting-a-working-file", "a step's What names a working file, which no design changes: .ai/follow-ups.md"),
])
def test_steps_place_of_another_kind_is_reported(fixtures, work, monkeypatch, capsys, key, message):
    root = a_design(work, fixtures, key, **{"project-registry-of-one-skill": REGISTRY})
    assert acted(monkeypatch, root, dd.check_kind_of_steps, DESIGN) == 1
    assert message in capsys.readouterr().out


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved-researched")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_approved_design_with_its_research_passes(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-approved-researched", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    assert "== check-design %s\n0 problems" % NAME in capsys.readouterr().out


CREATING_UNDER = "ferry-design-approved-researched-creating-under-the-tides"


def creating_under(work, fixtures):
    """-> the root of a project holding the approved design whose step names the guide, a standing file its research
    assessed, and the tides folder as created under, which holds no text to assess, with a spring page created there."""
    return a_design(work, fixtures, CREATING_UNDER, **{"ferry-research-report": RESEARCH, "spring-tides-page": "docs/tides/spring.md"})


@pytest.mark.reads("design-script-designs.md", CREATING_UNDER)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_directory_created_under_reaches_no_assessed_area(fixtures, work, monkeypatch, capsys):
    # the Lineage check asks no area of the tides folder, while the guide rests on the research's
    assert acted(monkeypatch, creating_under(work, fixtures), dd.check_design, DESIGN) == 0
    assert "== check-design %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.reads("design-script-designs.md", CREATING_UNDER)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
def test_search_ground_takes_in_the_files_created_under_a_directory_a_step_names(fixtures, work):
    root = creating_under(work, fixtures)
    text = (root / DESIGN).read_text(encoding="utf-8")
    ground = dd.search_ground(root, DESIGN, text, sorted(dd.step_places(text)), [])()
    assert {"docs/guide.md", "docs/tides/spring.md", DESIGN} <= set(ground)


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("key, messages", [
    design_case("ferry-design-not-started", ["its design goals are not yet stated", "its design frame's Scope is not yet stated", "its steps are not yet drafted"]),
    design_case("ferry-design-approved-researched", ["has no Read Assessment of its Area in the reports the validation review reads"]),
])
def test_design_short_of_its_validation_is_reported(fixtures, work, monkeypatch, capsys, key, messages):
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.check_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(m in out for m in messages)


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-dependents")
@pytest.mark.passes
@pytest.mark.parametrize("name, parts, said", [
    (GOAL, ["case visitor-planning-a-crossing", "principle times-stated-where-the-ferry-is-named", "frame outcome " + OUTCOME,
            "section-gives-the-first-and-last-crossing"], "4 parts name or cite " + GOAL),
    (OUTCOME, ["section-gives-the-first-and-last-crossing"], "1 part names or cites " + OUTCOME),
])
def test_dependents_of_a_part_are_listed(fixtures, work, monkeypatch, capsys, name, parts, said):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafted"), dd.show_dependents, (DESIGN, name)) == 0
    out = capsys.readouterr().out
    assert all(p in out for p in parts) and said in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-dependents")
@pytest.mark.reports
def test_dependents_of_no_part_are_refused(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafted"), dd.show_dependents, (DESIGN, "no-such-part")) == 2
    assert "holds no goal, case, principle, Frame Outcome, step or step Objective named no-such-part" in capsys.readouterr().err


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-validation")
@pytest.mark.passes
def test_validated_design_is_shown_validated(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-approved"), dd.show_validation, DESIGN) == 0
    assert NAME + ": validated; stamped sha256:" in capsys.readouterr().out


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-validation")
@pytest.mark.reports
@pytest.mark.parametrize("key, said", [
    design_case("ferry-design-drafted", ": never stamped; stamped none"),
    design_case("ferry-design-applying-edited-since-its-stamp", ": stale; stamped sha256:"),
])
def test_stale_or_unstamped_design_is_shown_so(fixtures, work, monkeypatch, capsys, key, said):
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.show_validation, DESIGN) == 0
    assert NAME + said in capsys.readouterr().out


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-edited-since-its-stamp")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.action("--stamp-validation")
@pytest.mark.passes
def test_design_passing_validation_is_stamped(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-applying-edited-since-its-stamp", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_validation, DESIGN) == 0
    assert "== stamp-validation\n**Validated:** " in capsys.readouterr().out
    name, fields, _, text = dd.read_design(root / DESIGN)
    assert dd.validation(text, fields)[0] == "validated"


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-validation")
@pytest.mark.passes
def test_current_stamp_is_left_as_it_stands(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-approved")
    before = held(root)
    assert acted(monkeypatch, root, dd.stamp_validation, DESIGN) == 0
    assert "already validated, the stamp current" in capsys.readouterr().out and held(root) == before


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-validation")
@pytest.mark.reports
@pytest.mark.parametrize("key, at, said", [
    design_case("ferry-design-agreed-undrafted", DESIGN, "its steps are not yet drafted"),
    design_case("ferry-design-approved", ".ai/plans/design-specs/archive/%s.md" % NAME, "it stands in no plans folder"),
])
def test_design_failing_validation_is_not_stamped(fixtures, work, monkeypatch, capsys, key, at, said):
    root = a_design(work, fixtures, key, at)
    before = held(root)
    assert acted(monkeypatch, root, dd.stamp_validation, at) == 1
    out = capsys.readouterr().out
    assert "== stamp-validation, not stamped" in out and said in out and held(root) == before


@pytest.mark.reads("design-script-designs.md", "ferry-design-with-renamed-timetable")
@pytest.mark.reads("design-script-taken-up.md", "review-taken-up-settling-another-finding")
def test_settlement_uses_its_own_log_position(fixtures):
    text = fixtures["ferry-design-with-renamed-timetable"]
    text, _ = dd.with_entry(text, "adversarial-review", [], read_version=(1, 0, 0))
    text, _ = dd.with_entry(text, "plan-change", [])
    rep = dd.read_report(fixtures["review-taken-up-settling-another-finding"])
    st = rep["settlements"][0]
    st["Required By"], st["Justifying Goals"] = "the goals", GOAL
    ctx = {"rule": lambda name: name, "design_text": text, "entries": dd.log_entries(text),
           "entry": "adversarial-review-1", "report_rel": "review.md", "kind": "adversarial-review"}
    def goal_errors():
        return [msg for _, msg in dd.justified_problems(rep, ctx) if "Justifying Goals name" in msg]
    assert not goal_errors()
    st["Justifying Goals"] = "new-timetable"
    assert goal_errors()


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-step-with-goal-source")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_step_has_goal_evidence_for_its_section(fixtures, work, monkeypatch):
    root = a_design(work, fixtures, "ferry-step-with-goal-source", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "guide-step-with-ferry-source")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.action("--check-design")
@pytest.mark.reports
def test_section_evidence_cannot_authorize_a_whole_file(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "guide-step-with-ferry-source", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 1
    assert "no surviving change verdict for its goals at `docs/guide.md`" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-a-table-citing-in-a-cell")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_drafts_table_whose_cell_opens_with_a_citations_link(fixtures, work, monkeypatch, capsys):
    # a ferry design whose Draft copies a Decision Table, a cell of it opening with a citation's link
    root = a_design(work, fixtures, "ferry-design-drafting-a-table-citing-in-a-cell")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-crossings-collected-with-a-why")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_drafts_table_of_another_hit_policy_stating_its_why(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-crossings-collected-with-a-why")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-crossings-collected-without-a-why")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_drafts_table_of_another_hit_policy_with_no_why(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-crossings-collected-without-a-why")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "a Collect table with no Why field" in out and "1 problem" in out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-a-constraints-keeper")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_drafts_construct_using_a_field_and_a_column_another_draft_adds(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-a-constraints-keeper")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-a-constraints-keeper-using-a-warden")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_drafts_construct_using_a_field_and_a_column_no_draft_adds(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-a-constraints-keeper-using-a-warden")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "a Warden field a Constraint does not set" in out
    assert "a Constraint's table gives Warden, a column its form does not take; leaves out Keeper, a column its form requires" in out
    assert "2 problems" in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
def test_cited_heading_another_draft_creates_passes(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafting-the-tides"), dd.check_cited_headings, DESIGN) == 0
    out = capsys.readouterr().out
    assert "a heading the design's Drafts create" in out and "a heading in a file the design's Drafts create" in out
    assert "3 citations, 0 broken" in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-tides-citing-low-water")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
def test_cited_heading_no_draft_creates_is_reported(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-the-tides-citing-low-water")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 1
    out = capsys.readouterr().out
    assert "BROKEN" in out and "§ Low Water" in out and "4 citations, 1 broken" in out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "design-drafting-fixture-inputs")
def test_fixture_input_in_a_design_draft_uses_its_own_headings(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "design-drafting-fixture-inputs")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    out = capsys.readouterr().out
    assert "The Ferry" in out and "1 citation, 0 broken" in out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("key, headings", [
    design_case("design-drafting-fixture-outer-citations", ["Invented Harbor", "Invented Harbor", "Low Water"]),
    design_case("design-drafting-fixture-description", ["Invented Harbor"]),
    design_case("design-drafting-fixture-malformed", ["Invented Harbor"]),
    design_case("design-drafting-fixture-unclosed", ["Invented Harbor"]),
    design_case("design-drafting-fixture-before-an-ordinary-reference", ["Invented Harbor"]),
    design_case("design-drafting-fixture-without-a-language", ["Invented Harbor"]),
])
def test_design_citations_outside_recognized_inputs_are_checked(fixtures, work, monkeypatch, capsys, key, headings):
    root = a_design(work, fixtures, key)
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 1
    reported = [line.split("§ ")[-1] for line in capsys.readouterr().out.splitlines() if line.startswith("BROKEN")]
    assert sorted(reported) == sorted(headings)


FARES = {"fares-crossing": "docs/crossing.md", "fares-fares": "docs/fares.md"}


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-fares")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_drafts_read_among_the_files_they_change(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-the-fares", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-fare-stamp-run-in-words")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_drafts_runs_when_leaving_out_a_runner_in_another_file(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-the-fare-stamp-run-in-words", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "design plan step fare-stamp-restated's Draft" in out
    assert "a Runs When leaving out a construct that runs it: docs/crossing.md § Ferry Crossing" in out
    assert "1 problem" in out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-fare-stamp-into-the-log")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_problem_a_draft_leaves_in_another_file(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-the-fare-stamp-into-the-log", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "the design's Drafts leave docs/crossing.md" in out
    assert "an Effect cell citing no Algorithm or Decision Table: `docs/fares.md § Fare Stamp`" in out
    assert "1 problem" in out


# @canon-spec specs/methodology/working-files/main.md § A Design Document § The Record's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-dropping-the-child-fares-name")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_part_citation_a_draft_leaves_finding_no_part(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-dropping-the-child-fares-name", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "the design's Drafts leave docs/crossing.md" in out
    assert "a part citation matches no part" in out and "[Name: Child Fare]" in out
    assert "1 problem" in out

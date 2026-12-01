"""The project a design is worked in: its last commit, the files it holds changed, the audits its design owes, what
a Refactor and Refine cycle changed in it, its citations' links and its constructs, each action called in a project
of fixtures, under version control where the action reads its last commit."""
import pytest

from design_script_set import DESIGN, NAME, acted, committed, design_documents as dd, git, held, project

GUIDE = {"island-guide": "docs/guide.md"}


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.parametrize("now", [pytest.param("guide-ferry-retitled-beside-a-harbor",
    marks=pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")), None])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_applying_designs_citations_are_read_at_the_last_commit(fixtures, work, monkeypatch, capsys, now):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying": DESIGN}))
    if now:
        project(work, fixtures, {now: "docs/guide.md"})
    else:
        (root / "docs/guide.md").unlink()
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    assert "1 citation, 0 broken" in capsys.readouterr().out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "harbor-cited-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
def test_applying_design_citing_a_heading_its_apply_wrote_is_reported(fixtures, work, monkeypatch, capsys):
    at = ".ai/plans/design-specs/harbor-cited.md"
    root = committed(project(work, fixtures, {**GUIDE, "harbor-cited-applying": at}))
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, at) == 1
    out = capsys.readouterr().out
    assert "BROKEN" in out and "§ The Harbor" in out and "1 broken" in out


@pytest.mark.action("--check-changed-files")
@pytest.mark.passes
@pytest.mark.parametrize("design, beside, marked", [
    pytest.param("ferry-design-applying-to-the-guide-and-the-tides", {}, None, marks=pytest.mark.reads("design-script-designs.md",
        "ferry-design-applying-to-the-guide-and-the-tides")),
    pytest.param("ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit", {"notes-citing-nothing": "docs/notes.md"},
     "docs/notes.md\n  changed outside the steps' bound, the user's edit", marks=[pytest.mark.reads("design-script-designs.md",
         "ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit"), pytest.mark.reads("design-script-pages.md",
         "notes-citing-nothing")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
def test_files_changed_within_the_steps_bound_or_named_by_the_log_pass(fixtures, work, monkeypatch, capsys, design, beside, marked):
    root = committed(project(work, fixtures, {**GUIDE, design: DESIGN}))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "spring-tides-page": "docs/tides/spring.md", **beside})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 0
    out = capsys.readouterr().out
    assert "== check-changed-files %s\n0 problems" % NAME in out and (marked is None or marked in out)


@pytest.mark.action("--check-changed-files")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_file_changed_outside_the_steps_bound_that_no_entry_names_is_reported(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying-to-the-guide-and-the-tides": DESIGN}))
    project(work, fixtures, {"notes-citing-nothing": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 1
    assert "docs/notes.md\n  changed outside the steps' bound, and no entry of the log names it" in capsys.readouterr().out


@pytest.mark.action("--check-changed-files")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page", "notes-citing-nothing")
def test_standing_file_under_a_directory_created_under_that_no_step_names_is_reported(fixtures, work, monkeypatch, capsys):
    # the tides folder a step's What names as created under already holds the spring page, which no step names
    root = committed(project(work, fixtures, {**GUIDE, "spring-tides-page": "docs/tides/spring.md",
                                              "ferry-design-applying-to-the-guide-and-the-tides": DESIGN}))
    project(work, fixtures, {"notes-citing-nothing": "docs/tides/spring.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 1
    assert "docs/tides/spring.md\n  changed outside the steps' bound, and no entry of the log names it" in capsys.readouterr().out


@pytest.mark.action("--check-changed-files")
@pytest.mark.passes
@pytest.mark.reports
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes", "notes-citing-nothing")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-fares.md", "fares-fares", "fares-crossing")
def test_steps_changing_standing_files_in_one_folder_read_each_within_and_another_outside(fixtures, work, monkeypatch, capsys):
    # the shape a design stating its files twice left: its steps change the guide and the notes in one folder and
    # state them nowhere else, and the fares beside them in that folder no step names
    root = committed(project(work, fixtures, {**GUIDE, "walkers-notes": "docs/notes.md", "fares-fares": "docs/fares.md",
                                              "ferry-design-applying-to-the-guide-and-the-notes": DESIGN}))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "notes-citing-nothing": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 0
    assert "== check-changed-files %s\n0 problems" % NAME in capsys.readouterr().out
    project(work, fixtures, {"fares-crossing": "docs/fares.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/fares.md\n  changed outside the steps' bound, and no entry of the log names it" in out
    assert "docs/guide.md" not in out and "docs/notes.md" not in out


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.parametrize("design", [
    pytest.param(design, marks=pytest.mark.reads("design-script-designs.md", design))
    for design in [
        "ferry-design-applying-its-audit-bypassed",
        "ferry-design-applying-its-audit-run",
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_run_or_bypassed_since_the_apply_passes(fixtures, work, monkeypatch, capsys, design):
    assert acted(monkeypatch, project(work, fixtures, {**GUIDE, design: DESIGN}), dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.parametrize("design", [
    pytest.param(design, marks=pytest.mark.reads("design-script-designs.md", design))
    for design in [
        "ferry-design-applying",
        "ferry-design-applying-again-after-its-audit-bypassed",
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_owed_since_the_last_apply_is_reported(fixtures, work, monkeypatch, capsys, design):
    assert acted(monkeypatch, project(work, fixtures, {**GUIDE, design: DESIGN}), dd.check_audits, DESIGN) == 1
    assert "neither run nor bypassed since the last apply entry: the specs audit" in capsys.readouterr().out


@pytest.mark.action("--show-refactor-and-refine-of-existing-specs")
@pytest.mark.passes
@pytest.mark.parametrize("then, now, counted, lines", [
    pytest.param("birds-spec", "birds-spec-repeating-the-heron", "1 repeated, 1 lost, 1 new",
     ["repeated   The heron stands in the reeds at dusk and waits.\n           in specs/birds.md",
      "lost       The egret wades the shallows at first light alone.\n", "new        A crane flies over.\n"],
          marks=[pytest.mark.reads("design-script-pages-changed.md", "birds-spec-repeating-the-heron"),
          pytest.mark.reads("design-script-pages.md", "birds-spec")]),
    pytest.param("birds-spec-carrying-links", None, "0 repeated, 0 lost, 0 new", [], marks=pytest.mark.reads("design-script-pages.md",
        "birds-spec-carrying-links")),
    pytest.param("birds-spec-carrying-links", "birds-spec-carrying-links-and-a-crane", "0 repeated, 0 lost, 1 new",
     ["new        A crane flies over.\n           in specs/birds.md"], marks=[pytest.mark.reads("design-script-pages-changed.md",
         "birds-spec-carrying-links-and-a-crane"), pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")]),
    pytest.param("birds-spec-carrying-links", "birds-spec-carrying-links-its-egret-at-dusk", "0 repeated, 1 lost, 2 new",
     ["lost       The egret wades the shallows at first light, far from the reeds of `specs/birds.md § The Heron`."],
         marks=[pytest.mark.reads("design-script-pages-changed.md", "birds-spec-carrying-links-its-egret-at-dusk"),
         pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")]),
])
def test_refactor_and_refine_shows_each_line_repeated_lost_and_new(fixtures, work, monkeypatch, capsys, then, now, counted, lines):
    root = committed(project(work, fixtures, {then: "specs/birds.md"}))
    if now:
        project(work, fixtures, {now: "specs/birds.md"})
    assert acted(monkeypatch, root, dd.show_refactor_and_refine_of_existing_specs, "HEAD") == 0
    out = capsys.readouterr().out
    assert "== show-refactor-and-refine-of-existing-specs since HEAD" in out and counted in out
    assert all(line in out for line in lines) and "](/specs/birds.md" not in out


@pytest.mark.action("--show-refactor-and-refine-of-existing-specs")
@pytest.mark.reports
@pytest.mark.parametrize("versioned, baseline, said", [
    (True, "no-such-commit", "no such commit: no-such-commit"),
    (False, "HEAD", "run it from the repository's root"),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_refactor_and_refine_refuses_what_it_cannot_read(fixtures, work, monkeypatch, capsys, versioned, baseline, said):
    root = project(work, fixtures, GUIDE)
    if versioned:
        committed(root)
    assert acted(monkeypatch, root, dd.show_refactor_and_refine_of_existing_specs, baseline) == 2
    assert said in capsys.readouterr().err


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_link_a_citation_lacks_is_written(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "1 files changed" in capsys.readouterr().out
    assert "[`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry)" in (root / "docs/notes.md").read_text(encoding="utf-8")


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § A Citation's Link
@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.parametrize("track_host", [False, True])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_link_requires_a_tracked_target(fixtures, work, monkeypatch, track_host):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry": "docs/notes.md"})
    git(root, "init", "-q")
    if track_host:
        git(root, "add", "docs/notes.md")
    notes = root / "docs/notes.md"
    original = notes.read_bytes()
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert notes.read_bytes() == original

    git(root, "add", "docs/guide.md")
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "[`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry)" in notes.read_text(encoding="utf-8")


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § A Citation's Link
@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-pilot-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_directory_link_requires_a_tracked_descendant(fixtures, work, monkeypatch):
    root = committed(project(work, fixtures, {"notes-citing-the-pilot-skill": "docs/notes.md"}))
    guide = ".ai/skills/pilot/references/guide.md"
    project(work, fixtures, {"island-guide": guide})
    document = "specs/methodology/pilotage/main.md"
    project(work, fixtures, {"island-guide": document})
    notes = root / "docs/notes.md"
    original = notes.read_bytes()
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert notes.read_bytes() == original

    git(root, "add", guide, document)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    linked = notes.read_text(encoding="utf-8")
    assert "[`.ai/skills/pilot/`](/.ai/skills/pilot)" in linked
    assert "[`specs/methodology/`](/specs/methodology)" in linked
    assert "include `specs/methodology/pilotage/`." in linked


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "notes-citing-the-ferry-by-its-link")
def test_current_links_are_left(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry-by-its-link": "docs/notes.md"})
    before = held(root)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "0 files changed" in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--check-constructs")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
def test_construct_in_its_form_passes(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-the-hours-table": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 0
    assert "== check-constructs docs/guide.md" in capsys.readouterr().out


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-a-table-of-no-hit-policy-given")
def test_construct_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-a-table-of-no-hit-policy-given": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 1
    out = capsys.readouterr().out
    assert "a Hit Policy that is none of DMN's: Whenever" in out and "1 finding" in out


@pytest.mark.action("--check-constructs")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-crossings-collected-with-a-why")
def test_a_table_of_another_hit_policy_stating_its_why_passes_on_its_own(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-crossings-collected-with-a-why": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 0


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-crossings-collected-without-a-why")
def test_a_table_of_another_hit_policy_with_no_why_is_reported_on_its_own(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-crossings-collected-without-a-why": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 1
    out = capsys.readouterr().out
    assert "a Collect table with no Why field" in out and "1 finding" in out


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_design_document_is_refused_by_the_construct_checks(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "ferry-design-drafted": DESIGN})
    assert acted(monkeypatch, root, dd.check_constructs, DESIGN) == 2
    assert "no file in scope; a design's Drafts are checked by --check-design" in capsys.readouterr().err

"""One design document checked and shown: its form, the headings it refers to, the places its steps' What names against
the bound of its Scope, the sub-scopes of its audit's choice the files it changes give it, shown and checked as settled,
the validation review and its stamp, and the parts of a design naming a part, each action called in a
project of fixtures; each step's Drafts read in their places in the files as the steps before it leave them, a
construct against its definition as the Drafts leave it and a reference against the headings its own step's and the
earlier steps' Drafts leave."""
import pytest
import json
import hashlib

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, project
import design_documents._decisions as decisions
import design_documents._check_form as design_check_form
import design_documents._stand_step as design_documents_stand_step
import design_evidence._workspace as design_documents_workspace
from pathlib import Path
import constructs
import record_types
import spec_text

GOAL, OUTCOME = "guide-says-when-the-ferry-runs", "crossing-planned-from-the-guide"
RESEARCH = REPORTS + "/handed-off-judgment/1.md"
REGISTRY = "specs/methodology/skills/registered-skills.md"


REGISTER = "specs/ferry.md"


def register_findings(home, body):
    files = {constructs.HOME: home, REGISTER: body}
    findings = constructs.run_checks(files, definitions=dd.projected_definitions(home), draft=True)[0]
    return [f for f in findings if f[1] == REGISTER]


def design_case(key, *values):
    return pytest.param(key, *values, marks=pytest.mark.reads("design-script-designs.md", key))


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "draft-decision-roles")
@pytest.mark.reads("design-script-designs.md", "draft-inherited-obligations")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_draft_decision_inherits_unique_identifier(fixtures):
    assert not register_findings(fixtures["draft-decision-roles"], fixtures["draft-inherited-obligations"])
    assert record_types.TYPES["Ferries"]["unique"] == ["Identifier"]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "draft-decision-roles")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("key,message", [
    design_case("draft-invalid-presence", "invalid Required marker"),
    design_case("draft-displaced-requirement", "invalid Required marker"),
    design_case("draft-duplicate-ferry", "share their identifying values"),
    design_case("draft-missing-identifier", "requires: Identifier"),
    design_case("draft-bare-domain", "Values cell"),
    design_case("draft-invalid-defaults", "Open needs a bare true or false default"),
    design_case("draft-invalid-defaults", "Published needs a bare true or false default"),
])
def test_draft_decision_reports_register_error(fixtures, key, message):
    errors = register_findings(fixtures["draft-decision-roles"], fixtures[key])
    assert any(message in f[-1] for f in errors)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "draft-boolean-defaults")
def test_boolean_defaults_allow_opposite_overrides_and_prose_conditions(fixtures):
    assert not register_findings("", fixtures["draft-boolean-defaults"])


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "draft-prior-roles")
@pytest.mark.reads("design-script-designs.md", "draft-inherited-obligations")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.parametrize("key,refused", [design_case("draft-earlier-register", False), design_case("draft-invalid-presence", True)])
def test_draft_decision_restores_installed_rules(fixtures, key, refused):
    current = fixtures["draft-inherited-obligations"]
    assert not register_findings("", current)
    assert bool(register_findings(fixtures["draft-prior-roles"], fixtures[key])) == refused
    assert not register_findings("", current)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    design_case("draft-unknown-role"), design_case("draft-duplicate-role"),
    design_case("draft-extra-cell"), design_case("draft-missing-required-list"),
])
def test_draft_decision_rejects_bad_role_table(fixtures, key):
    assert constructs.draft_conventions(fixtures[key])[1]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "draft-prior-roles")
@pytest.mark.action("--check-design-form")
@pytest.mark.parametrize("change", [design_case("draft-whole-roles"), design_case("draft-presence-row")])
@pytest.mark.parametrize("later", [False, True])
@pytest.mark.parametrize("register_key", [
    pytest.param("draft-inherited-obligations", marks=[pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "draft-inherited-obligations")]),
    pytest.param("draft-old-presence", marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "draft-old-presence")]),
])
def test_a_drafted_register_is_read_by_the_roles_the_steps_to_its_own_leave(fixtures, monkeypatch, work, change, later, register_key):
    import spec_text
    path = constructs.HOME
    start = {path: fixtures["draft-prior-roles"]}
    monkeypatch.setattr(spec_text, "spec_texts", lambda source: start)
    edit = dict(path=path, lineage="Fields", place=path + " § Fields", text=fixtures[change], info="markdown", line=0)
    if change == "draft-presence-row":
        edit.update(operation="replace", selector="Role: Field.Required", place=path + " § Fields [Role: Field.Required]")
    register = dict(path=REGISTER, lineage=None, place=REGISTER, text=fixtures[register_key], info="markdown", line=20)
    steps = [("declare", [edit]), ("use", [register])] if later else [("declare", [edit, register])]
    stood, files = [], start
    for name, drafts in steps:
        after, placed = dd.stand_step(files, drafts)
        stood.append(({"name": name}, files, after, [(d, placed[id(d)]) for d in drafts], {}))
        files = after
    monkeypatch.setattr(design_documents_stand_step, "stood_steps", lambda *args: stood)
    errors = dd.draft_problems(DESIGN, "", work)
    if register_key == "draft-inherited-obligations":
        assert not errors
    else:
        expected = "use" if later else "declare"
        assert any(f"step {expected}" in e and "invalid Required marker" in e for e in errors), errors


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.parametrize("key,conflict", [
    pytest.param("draft-unbound-protocol", True, marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "draft-unbound-protocol")]),
    pytest.param("draft-unquoted-protocol", True, marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "draft-unquoted-protocol")]),
    pytest.param("draft-bound-protocol", False, marks=[pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "draft-bound-protocol")]),
])
def test_a_drafted_protocol_differing_from_its_role_binding_is_reported(fixtures, key, conflict):
    home = fixtures[key]
    found = []
    with constructs.drafted_copy(dd.projected_definitions(home), constructs.draft_conventions(home)[0]):
        constructs.check_decisions(constructs.HOME, home, found)
    assert any("definition conflicts with State Machine.Protocol" in f[-1] for f in found) == conflict


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "draft-decision-roles")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("key,count", [
    design_case("draft-local-headings", 1),
    design_case("draft-unknown-quay", 2),
    design_case("draft-external-route", 2),
    design_case("draft-outside-route", 2),
    design_case("draft-renamed-ledger", 1),
    design_case("draft-empty-ledger", 1),
])
def test_a_drafted_citation_resolving_to_no_heading_is_reported_at_its_line(fixtures, work, key, count):
    body = fixtures[key]
    files = {constructs.HOME: fixtures["draft-decision-roles"], REGISTER: body}
    errors = dd.heading_findings(files, work)
    assert len(errors) == count
    assert errors[-1][2] == body[:body.rindex("See")].count("\n") + 1


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "draft-bound-protocol")
@pytest.mark.parametrize("key", [design_case("protocol-revised-section"), design_case("protocol-revised-row")])
def test_changed_binding_checks_the_unchanged_definition(fixtures, work, monkeypatch, key):
    import spec_text
    home = constructs.HOME
    before = {home: fixtures["draft-bound-protocol"]}
    spec_text.canon_texts()
    monkeypatch.setattr(spec_text, "spec_texts", lambda source: before)
    edit = dict(path=home, lineage="Fields", place=home + " § Fields", text=fixtures[key], info="markdown", line=0)
    if key == "protocol-revised-row":
        edit.update(operation="replace", selector="Role: State Machine.Protocol",
                    place=home + " § Fields [Role: State Machine.Protocol]")
    after, placed = dd.stand_step(before, [edit])
    step = ({"name": "protocol"}, before, after, [(edit, placed[id(edit)])], {})
    monkeypatch.setattr(design_documents_stand_step, "stood_steps", lambda *args: [step])
    errors = dd.draft_problems(DESIGN, "", work)
    assert any("definition conflicts with State Machine.Protocol" in e for e in errors), errors


def a_design(work, fixtures, key, at=DESIGN, **more):
    """-> the root of a project holding the guide and the design of the fixture given, at its place in the plans
    folder or at the place given, with the further fixtures given at their paths."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", key: at, **more})


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reads("design-script-fixture-sections.md", "draft-quoting-a-goal")
@pytest.mark.parametrize("frame, held, missing", [
    pytest.param(None, {GOAL}, [], marks=pytest.mark.passes, id="quoted-goal"),
    pytest.param(None, set(), [GOAL], marks=pytest.mark.reports, id="live-step-goal"),
    pytest.param("frame-citing-a-missing-goal", {GOAL}, ["summer-crossing"],
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-fixture-sections.md", "frame-citing-a-missing-goal")],
                 id="live-frame-goal"),
])
def test_only_goals_in_the_enclosing_prose_must_belong_to_the_design(fixtures, frame, held, missing):
    problems = design_check_form.prose_goal_problems(fixtures[frame] if frame else "", fixtures["draft-quoting-a-goal"], held)
    assert problems == ["a reference to a goal the design does not hold: " + goal for goal in missing]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-holding-a-field-out-of-its-form")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_field_out_of_the_form(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-holding-a-field-out-of-its-form"), dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "its header" in out and "Reviewed By" in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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


@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
def test_initial_design_reads_a_changed_file_as_it_stands(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-drafted": DESIGN}))
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 1
    assert "BROKEN    docs/guide.md  § The Ferry" in capsys.readouterr().out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
@pytest.mark.reads("design-script-workstack.md", "quay-rebuilt-sent-back")
def test_design_beside_one_sent_back_reads_the_last_commit_while_its_changes_are_kept(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-drafted": DESIGN,
                                              "quay-rebuilt-sent-back": ".ai/plans/implement-specs/quay-rebuilt.md"}))
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    assert "1 reference, 0 broken" in capsys.readouterr().out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
@pytest.mark.reads("design-script-workstack.md", "quay-rebuilt-sent-back")
def test_without_a_commit_a_design_beside_one_sent_back_reads_that_designs_copy(fixtures, work, monkeypatch, capsys):
    quay = ".ai/plans/implement-specs/quay-rebuilt.md"
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-drafted": DESIGN, "quay-rebuilt-sent-back": quay})
    dd.keep_earlier(root, dd.design_folder(root / quay) / dd.APPLYING_COPY)
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert dd.searches_earlier(root, dd.kept_changes(root, fixtures["ferry-design-drafted"]))
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    assert "1 reference, 0 broken" in capsys.readouterr().out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_a_heading_of_an_edited_file_outside_the_scope_resolves(fixtures, work, monkeypatch, capsys, kept_by):
    root = project(work, fixtures, {"island-guide": "data/guide.md"})
    (root / DESIGN).parent.mkdir(parents=True)
    (root / DESIGN).write_text(fixtures["ferry-design-applying"].replace("docs/guide.md", "data/guide.md"), encoding="utf-8", newline="\n")
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / "data/guide.md").write_text(fixtures["island-guide"] + "\nA later line.\n", encoding="utf-8", newline="\n")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    assert ", 0 broken" in capsys.readouterr().out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
def test_cited_heading_that_stands_passes(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafted"), dd.check_cited_headings, DESIGN) == 0
    assert "1 reference, 0 broken" in capsys.readouterr().out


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
    assert "no cross-file references found" in capsys.readouterr().err


@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key, at, plans", [
    design_case("ferry-design-drafted", DESIGN, None),
    design_case("code-design-drafted", ".ai/plans/implement-specs/code-design.md", ".ai/plans/implement-specs"),
    # a root overview lies within the bound of a design of either specs scope
    design_case("application-design-targeting-the-architecture", DESIGN, None),
])
def test_steps_places_within_the_bound_of_the_designs_scope_pass(fixtures, work, monkeypatch, capsys, key, at, plans):
    root = a_design(work, fixtures, key, at, **{"project-registry-of-one-skill": REGISTRY})
    assert acted(monkeypatch, root, dd.check_scope_of_steps, at, plans) == 0
    assert "0 problems" in capsys.readouterr().out


@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    design_case("ferry-design-targeting-a-canon-file", "a step's What names a file of core-canon, outside the bound of a design whose Scope is documentation: specs/methodology/code.md"),
    design_case("ferry-design-targeting-a-working-file", "a step's What names a working file, which no design changes: .ai/follow-ups.md"),
])
def test_steps_place_outside_the_bound_of_the_designs_scope_is_reported(fixtures, work, monkeypatch, capsys, key, message):
    root = a_design(work, fixtures, key, **{"project-registry-of-one-skill": REGISTRY})
    assert acted(monkeypatch, root, dd.check_scope_of_steps, DESIGN) == 1
    assert message in capsys.readouterr().out


def audit_choice_shown(work, fixtures, monkeypatch, capsys, key):
    """-> what --show-audit-choice printed of the design of the fixture given, having held that it exits 0 and writes
    nothing."""
    root = a_design(work, fixtures, key)
    before = held(root)
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    assert held(root) == before
    return capsys.readouterr().out


def test_a_run_is_given_the_leaves_but_code_and_the_working_files():
    assert spec_text.run_sub_scopes() == ["core-canon", "skills", "application-specs", "documentation", "other"]


# the targeted audit is shown first, recommended, reading the change since the last commit, and a current reading alongside
# it, then the sub-scopes either audit of the specs is given, the options in the canon's form
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-audit-choice")
@pytest.mark.passes
def test_audit_choice_recommends_the_targeted_audit(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN}))
    before = held(root)
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    out = capsys.readouterr().out
    assert ("== show-audit-choice %s\nTargeted specs audit (Recommended): the change since %s, the last commit\n"
            "Standard reads the current specifications. Deep adds: architecture, citation-support, index-descriptions, repeated-rules, skill-scripts, tests-and-fixtures\n"
            "Choose either alone or alongside Targeted. Current files cannot establish comparisons with replaced text.\n"
            "Sub-scopes for every specifications audit:\nChanged:" % (NAME, dd.last_commit(root))) in out
    assert "- A. Required only (Default)" in out and held(root) == before


@pytest.mark.reads("design-script-designs.md", "application-design-targeting-the-architecture")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-audit-choice")
@pytest.mark.passes
def test_audit_choice_places_an_overview_an_application_design_names_in_the_application_specs(fixtures, work, monkeypatch, capsys):
    out = audit_choice_shown(work, fixtures, monkeypatch, capsys, "application-design-targeting-the-architecture")
    assert ("Standard reads the current specifications. Deep adds: architecture, citation-support, index-descriptions, repeated-rules, skill-scripts, tests-and-fixtures\n"
            "Choose either alone or alongside Targeted. Current files cannot establish comparisons with replaced text.\n"
            "Sub-scopes for every specifications audit:\nChanged:\n- none\nRequired: application-specs\nOptions:\n"
            "- A. Required only (Default)\n") in out and "core-canon" not in out


@pytest.mark.reads("design-script-designs.md", "canon-design-targeting-the-index")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-audit-choice")
@pytest.mark.passes
def test_audit_choice_places_an_overview_a_canon_design_names_in_the_core_canon(fixtures, work, monkeypatch, capsys):
    out = audit_choice_shown(work, fixtures, monkeypatch, capsys, "canon-design-targeting-the-index")
    assert ("Standard reads the current specifications. Deep adds: architecture, citation-support, index-descriptions, repeated-rules, skill-scripts, tests-and-fixtures\n"
            "Choose either alone or alongside Targeted. Current files cannot establish comparisons with replaced text.\n"
            "Sub-scopes for every specifications audit:\nChanged:\n- none\nRequired: core-canon\nOptions:\n"
            "- A. Required only (Default)\n") in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.action("--show-audit-choice")
@pytest.mark.passes
def test_audit_choice_counts_only_the_files_the_design_changed(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN}))
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    assert "Changed:\n- none\nRequired: documentation" in capsys.readouterr().out
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    assert "Changed:\n- documentation: 1 file\nRequired: documentation" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@pytest.mark.reads("design-script-designs.md", "canon-design-targeting-the-index")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-audit-choice")
@pytest.mark.reports
def test_settled_choice_leaving_out_the_core_canon_an_overview_a_canon_design_names_lies_in_is_refused(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "canon-design-targeting-the-index")
    before = held(root)
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN, "skills"]) == 1
    assert ("the settled sub-scopes leave out core-canon, which the design's audit requires" in capsys.readouterr().out
            and held(root) == before)


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--log-entry")
@pytest.mark.passes
def test_user_edit_records_the_overview(fixtures, work, monkeypatch):
    root = a_design(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "user-edit", "Places=specs/index.md"]) == 0
    assert "- **Entry:** user-edit-1" in (root / DESIGN).read_text(encoding="utf-8")
    assert "specs/index.md" in dd.log_entries(spec_text.read(root / DESIGN))[-1][2]["Places"]


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--log-entry", "--show-audit-choice")
@pytest.mark.passes("--show-audit-choice")
def test_audit_choice_adds_the_core_canon_once_the_users_edit_changes_an_overview(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    assert "core-canon" not in capsys.readouterr().out
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "user-edit", "Places=specs/index.md"]) == 0
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_audit_choice, [DESIGN]) == 0
    assert ("Standard reads the current specifications. Deep adds: architecture, citation-support, index-descriptions, repeated-rules, skill-scripts, tests-and-fixtures\n"
            "Choose either alone or alongside Targeted. Current files cannot establish comparisons with replaced text.\n"
            "Sub-scopes for every specifications audit:\nChanged:\n- core-canon: 1 file\n- documentation: 1 file\nRequired: core-canon, documentation\n"
            "Options:\n- A. Required only (Default)\n") in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-changing-a-root-file")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("held, states, seen", [
    pytest.param("Dockerfile", ["committed"], True, id="standing"),
    pytest.param("Dockerfile", [], True, id="never-committed"),
    pytest.param("Dockerfile", ["committed", "removed"], True, id="removed"),
    pytest.param("Dockerfile", ["committed", "removed", "committed"], True, id="removal-committed"),
    pytest.param(None, [], False, id="no-such-file"),
    pytest.param("Dockerfile/guide.md", ["committed"], False, id="a-folder-of-that-name"),
])
@pytest.mark.parametrize("above", [False, True], ids=["root-of-its-repository", "folder-of-a-larger-repository"])
def test_root_file_without_an_extension_is_a_place_a_step_reaches(fixtures, work, monkeypatch, capsys, held, states, seen, above):
    import design_documents
    root = a_design(work, fixtures, "code-design-changing-a-root-file", CODE_DESIGN)
    repository = committed(work if above else root)
    if held:
        (root / held).parent.mkdir(exist_ok=True)
        (root / held).write_text(fixtures["island-guide"], encoding="utf-8")
    for state in states:
        committed(repository) if state == "committed" else (root / held).unlink()
    acted(monkeypatch, root, design_documents.check_design, CODE_DESIGN, ".ai/plans/implement-specs")
    out = capsys.readouterr().out
    assert "== check-design code-design" in out
    assert ("assessed area `Dockerfile` holds changes, and no step's What reaches it" not in out) is seen


@pytest.mark.reads("design-script-designs.md", "ferry-design-naming-words-too-long-for-a-file")
def test_words_longer_than_a_file_name_can_be_are_no_place(fixtures):
    import design_evidence
    assert design_evidence.step_places(fixtures["ferry-design-naming-words-too-long-for-a-file"]) == set()


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_draft_of_a_root_file_is_within_its_steps_what_wherever_the_check_runs(fixtures, work, monkeypatch):
    import design_evidence
    root = project(work / "project", fixtures, {"island-guide": "Dockerfile"})
    (work / "elsewhere").mkdir()
    monkeypatch.chdir(work / "elsewhere")
    draft = {"path": "Dockerfile", "lineage": None, "place": "`Dockerfile`", "place_line": 0}
    assert design_evidence.draft_place_problems("ferry-times-stated", "`Dockerfile`", [draft], root, root) == {}


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_search_ground_holds_a_file_the_kept_changes_removed(fixtures, work, kept_by):
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "notes-citing-nothing": "docs/notes.md", "ferry-design-applying": DESIGN})
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / "docs/notes.md").unlink()
    text = fixtures["ferry-design-applying"]
    ground = dd.search_ground(root, DESIGN, text, sorted(dd.step_places(text)), dd.uncommitted_changes(root))()
    assert ground["docs/notes.md"] == fixtures["notes-citing-nothing"]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("key, messages", [
    design_case("ferry-design-not-started", ["its design goals are not yet stated", "its design frame's Scope is not yet stated", "its steps are not yet drafted"]),
])
def test_incomplete_design_short_of_its_validation_is_reported(fixtures, work, monkeypatch, capsys, key, messages):
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.check_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(m in out for m in messages)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("key, messages", [
    design_case("ferry-design-approved-researched", ["has no Read Assessment of its Area in the reports the validation review reads"]),
])
def test_research_design_short_of_its_validation_is_reported(fixtures, work, monkeypatch, capsys, key, messages):
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.check_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(m in out for m in messages)


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-part-references")
@pytest.mark.passes
@pytest.mark.parametrize("name, parts, said", [
    (GOAL, ["case visitor-planning-a-crossing", "principle times-stated-where-the-ferry-is-named", "frame outcome " + OUTCOME,
            "section-gives-the-first-and-last-crossing"], "4 parts name or refer to " + GOAL),
    (OUTCOME, ["section-gives-the-first-and-last-crossing"], "1 part names or refers to " + OUTCOME),
])
def test_dependents_of_a_part_are_listed(fixtures, work, monkeypatch, capsys, name, parts, said):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafted"), dd.show_part_references, (DESIGN, name)) == 0
    out = capsys.readouterr().out
    assert all(p in out for p in parts) and said in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-part-references")
@pytest.mark.reports
def test_dependents_of_no_part_are_refused(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-drafted"), dd.show_part_references, (DESIGN, "no-such-part")) == 2
    assert "holds no goal, case, principle, Frame Outcome, step or step Objective named no-such-part" in capsys.readouterr().err


@pytest.mark.action("--write-revision")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_binding_updates_the_objective_reference(work, fixtures, monkeypatch):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = root / DESIGN
    original = path.read_bytes()
    request = root / "binding.json"
    events = [{"Record": "timetable", "Kind": "goal", "From": "1.0.0", "Name": GOAL},
              {"Record": "timetable", "Kind": "goal", "From": "1.0.1", "Name": "new-timetable"}]
    values = {"revision": hashlib.sha256(original).hexdigest(), "parts": {"Name Bindings": events}}
    request.write_text(json.dumps(values), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    renamed = path.read_bytes()
    plan = dd.read_plan(renamed.decode("utf-8"))
    assert "new-timetable" in plan["goals"] and GOAL not in plan["goals"]
    assert not plan["binding_problems"]
    assert not dd.reference_problems(renamed.decode("utf-8"), plan)
    assert plan["objectives"]["section-gives-the-first-and-last-crossing"][1] == ["new-timetable"]


@pytest.mark.action("--write-revision")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_binding_rejects_a_stale_revision(work, fixtures, monkeypatch):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = root / DESIGN
    original = path.read_bytes()
    request = root / "binding.json"
    events = [{"Record": "timetable", "Kind": "goal", "From": "1.0.0", "Name": GOAL},
              {"Record": "timetable", "Kind": "goal", "From": "1.0.1", "Name": "new-timetable"}]
    values = {"revision": hashlib.sha256(original).hexdigest(), "parts": {"Name Bindings": events}}
    request.write_text(json.dumps(values), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    renamed = path.read_bytes()
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 1
    assert path.read_bytes() == renamed


RENAMED, RENAMED_THROUGHOUT = "ferry-design-with-a-rename-in-its-bindings", "ferry-design-with-renamed-timetable"
BESIDE = "-beside-another-designs-goal"
OBJECTIVE_RENAMED, OBJECTIVE_THROUGHOUT = "ferry-objective-renamed-in-its-bindings", "ferry-objective-renamed-throughout"


@pytest.mark.action("--rename-part")
@pytest.mark.passes
@pytest.mark.parametrize("before, old, new, after", [
    pytest.param(RENAMED, GOAL, "new-timetable", RENAMED_THROUGHOUT,
                 marks=pytest.mark.reads("design-script-designs.md", RENAMED, RENAMED_THROUGHOUT)),
    pytest.param(OBJECTIVE_RENAMED, "opening-hours", "opening-times", OBJECTIVE_THROUGHOUT,
                 marks=pytest.mark.reads("design-script-designs.md", OBJECTIVE_RENAMED, OBJECTIVE_THROUGHOUT)),
    pytest.param(RENAMED + BESIDE, GOAL, "new-timetable", RENAMED_THROUGHOUT + BESIDE,
                 marks=pytest.mark.reads("design-script-designs.md", RENAMED + BESIDE, RENAMED_THROUGHOUT + BESIDE)),
], ids=["goal", "objective", "beside-another-designs-goal"])
def test_a_rename_its_bindings_hold_is_written_into_each_reference(fixtures, work, monkeypatch, before, old, new, after):
    root = project(work, fixtures, {before: DESIGN})
    assert acted(monkeypatch, root, dd.rename_part, (DESIGN, old, new)) == 0
    assert (root / DESIGN).read_text(encoding="utf-8") == fixtures[after]


@pytest.mark.reads("design-script-designs.md", RENAMED)
@pytest.mark.action("--rename-part")
@pytest.mark.reports
def test_a_rename_no_binding_holds_is_refused_and_writes_nothing(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {RENAMED: DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.rename_part, (DESIGN, GOAL, "winter-timetable")) == 1
    assert "its Name Bindings hold no rename" in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--rename-part")
@pytest.mark.reports
@pytest.mark.parametrize("key, path, said", [
    design_case(RENAMED, DESIGN.replace("/design-specs/", "/design-specs/archive/"), "it stands in no plans folder"),
    design_case(RENAMED + "-its-status-no-state", DESIGN, "its Status is `draftish`, which is no state of a design"),
    design_case(RENAMED + "-the-name-another-goal-holds", DESIGN, "another part of its plan already holds the Name new-timetable"),
], ids=["archived", "no-state", "name-taken"])
def test_a_design_no_rename_may_write_is_left_as_it_stands(fixtures, work, monkeypatch, capsys, key, path, said):
    root = project(work, fixtures, {key: path})
    before = held(root)
    assert acted(monkeypatch, root, dd.rename_part, (path, GOAL, "new-timetable")) == 1
    assert said in capsys.readouterr().out and held(root) == before


@pytest.mark.reads("design-script-designs.md", RENAMED)
@pytest.mark.action("--rename-part")
@pytest.mark.reports
def test_a_rename_cut_short_leaves_the_design_as_it_stood(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {RENAMED: DESIGN})
    before = (root / DESIGN).read_bytes()

    def cut_short(pending, target):
        raise PermissionError("denied")

    with monkeypatch.context() as failing:
        failing.setattr(Path, "replace", cut_short)
        assert acted(failing, root, dd.rename_part, (DESIGN, GOAL, "new-timetable")) == 1
    assert "denied" in capsys.readouterr().out
    assert (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("key, said", [
    pytest.param("ferry-scope-item-handed-to-a-design", [], marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-scope-item-handed-to-a-design")]),
    pytest.param("ferry-scope-item-handed-to-a-follow-up", [], marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-scope-item-handed-to-a-follow-up")]),
    pytest.param("ferry-scope-item-citing-its-own-steer-by-path", [], marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-scope-item-citing-its-own-steer-by-path")]),
    pytest.param("ferry-scope-item-citing-a-report", ["names the working file %s/independent-review/1.md, to which no work goes" % REPORTS],
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "ferry-scope-item-citing-a-report")]),
    pytest.param("ferry-scope-item-naming-two-designs", ["where its work goes to one"], marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "ferry-scope-item-naming-two-designs")]),
])
def test_out_of_scope_item_names_no_working_file_but_the_one_its_work_goes_to(fixtures, key, said):
    problems = dd.item_citation_problems(fixtures[key])
    assert len(problems) == len(said) and all(words in problem for words, problem in zip(said, problems))


@pytest.mark.parametrize("path, is_one", [(DESIGN, True), (".ai/plans/briefs/ferry.md", False), ("docs/plans/ferry.md", False)])
def test_a_brief_is_no_design_document(path, is_one):
    assert dd.a_design(path) is is_one


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--show-validation")
@pytest.mark.passes
def test_validated_design_is_shown_validated(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, a_design(work, fixtures, "ferry-design-approved"), dd.show_validation, DESIGN) == 0
    assert NAME + ": validated; stamped sha256:" in capsys.readouterr().out


def saved_results(test):
    """Mark a test as reading what with_saved_results places."""
    for file, key in [("design-script-designs.md", "ferry-design-approved-its-stamp-to-be-filled"),
                      ("design-script-ferry.md", "island-guide"),
                      ("design-script-test-runs.md", "saved-search-results-of-no-route")]:
        test = pytest.mark.reads(file, key)(test)
    return test


def with_saved_results(work, fixtures, monkeypatch, labeled, newline):
    """-> (the root of a project holding an approved design and the search results saved at its approval, their lines
    ended as given, the results' file): the design stamped over both, the results labeled as stamps once had them where
    `labeled` is true."""
    root = a_design(work, fixtures, "ferry-design-approved-its-stamp-to-be-filled")
    monkeypatch.chdir(root)
    monkeypatch.setattr(design_documents_workspace, "repo_root", lambda: root)
    text = (root / DESIGN).read_text(encoding="utf-8")
    saved = next(dd.receipt_paths(text))
    saved.parent.mkdir(parents=True, exist_ok=True)
    saved.write_bytes(fixtures["saved-search-results-of-no-route"].replace("\n", newline).encode("utf-8"))
    (root / DESIGN).write_text(text.replace("STAMP", dd.content_hash(text, labelled_results=labeled)), encoding="utf-8")
    return root, saved


def state_shown(monkeypatch, capsys, root):
    """-> what --show-validation prints of the design."""
    assert acted(monkeypatch, root, dd.show_validation, DESIGN) == 0
    return capsys.readouterr().out


@saved_results
@pytest.mark.action("--show-validation")
@pytest.mark.passes
def test_stamp_takes_in_the_saved_results_whatever_their_line_endings(fixtures, work, monkeypatch, capsys):
    root, saved = with_saved_results(work, fixtures, monkeypatch, False, "\r\n")
    assert NAME + ": validated; " in state_shown(monkeypatch, capsys, root)
    saved.write_bytes(saved.read_bytes().replace(b"\r\n", b"\n"))
    assert NAME + ": validated; " in state_shown(monkeypatch, capsys, root)


@saved_results
@pytest.mark.action("--show-validation")
@pytest.mark.passes
def test_stamp_made_the_earlier_way_still_stands(fixtures, work, monkeypatch, capsys):
    root, _ = with_saved_results(work, fixtures, monkeypatch, True, "\n")
    text = (root / DESIGN).read_text(encoding="utf-8")
    assert dd.content_hash(text) != dd.content_hash(text, labelled_results=True)
    assert NAME + ": validated; " in state_shown(monkeypatch, capsys, root)


@saved_results
@pytest.mark.action("--show-validation")
@pytest.mark.reports
@pytest.mark.parametrize("labeled", [False, True])
def test_stamp_is_stale_once_the_saved_results_change(fixtures, work, monkeypatch, capsys, labeled):
    root, saved = with_saved_results(work, fixtures, monkeypatch, labeled, "\n")
    saved.write_bytes(b"{}")
    assert NAME + ": stale; " in state_shown(monkeypatch, capsys, root)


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
@pytest.mark.action("--stamp-design")
@pytest.mark.passes
def test_design_passing_validation_is_stamped(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-applying-edited-since-its-stamp", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    assert "== stamp-design\n**Validated:** " in capsys.readouterr().out
    name, fields, _, text = dd.read_design(root / DESIGN)
    assert dd.validation(text, fields)[0] == "validated"


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-design")
@pytest.mark.passes
def test_current_stamp_is_left_as_it_stands(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-approved")
    before = held(root)
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    assert "already validated, the stamp current" in capsys.readouterr().out and held(root) == before


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved-researched")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-design", "--log-entry")
@pytest.mark.passes("--stamp-design")
def test_revalidation_records_attempt_without_redating_current_stamp(fixtures, work, monkeypatch):
    root = a_design(work, fixtures, "ferry-design-approved-researched", **{"ferry-research-report": RESEARCH})
    original = dict(dd.read_design(root / DESIGN)[1])["Validated"]
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    _, fields, _, text = dd.read_design(root / DESIGN)
    assert dict(fields)["Validated"] == original
    assert dd.log_entries(text)[-1][0] == "validation-passed"


def refused_stamp(monkeypatch, capsys, root, at=DESIGN):
    """-> what --stamp-design printed of a design, having held that it reports and stamps nothing."""
    assert acted(monkeypatch, root, dd.stamp_design, at) == 1
    out = capsys.readouterr().out
    assert "== stamp-design, not stamped" in out
    return out


@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-design")
@pytest.mark.reports
def test_design_failing_validation_is_not_stamped(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-agreed-undrafted")
    assert "its steps are not yet drafted" in refused_stamp(monkeypatch, capsys, root)
    assert "**Validated:** none" in (root / DESIGN).read_text(encoding="utf-8")


@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-design")
@pytest.mark.reports
def test_each_failed_validation_is_logged_with_its_count(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-agreed-undrafted")
    for _ in range(2):
        refused_stamp(monkeypatch, capsys, root)
    entries = [(kind, n) for kind, n, _ in dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))]
    assert entries[-2:] == [("validation-failed", 1), ("validation-failed", 2)]


@pytest.mark.reads("design-script-designs.md", "ferry-design-approved")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--stamp-design")
@pytest.mark.reports
def test_design_in_no_plans_folder_is_not_stamped_and_not_written(fixtures, work, monkeypatch, capsys):
    at = ".ai/plans/design-specs/archive/%s.md" % NAME
    root = a_design(work, fixtures, "ferry-design-approved", at)
    before = held(root)
    assert "it stands in no plans folder" in refused_stamp(monkeypatch, capsys, root, at) and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.reads("design-script-designs.md", "ferry-design-with-renamed-timetable")
@pytest.mark.parametrize("key, refused", [
    pytest.param("review-taken-up-settling-another-finding", False,
                 marks=[pytest.mark.passes, pytest.mark.reads("design-script-taken-up.md", "review-taken-up-settling-another-finding")]),
    pytest.param("review-taken-up-justified-by-a-goal-named-later", True,
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-taken-up.md", "review-taken-up-justified-by-a-goal-named-later")]),
])
def test_settlement_names_its_goals_as_the_design_did_at_its_own_log_position(fixtures, key, refused):
    text, _ = dd.with_entry(fixtures["ferry-design-with-renamed-timetable"], "independent-review", [], read_version=(1, 0, 0))
    text, _ = dd.with_entry(text, "plan-change", [])
    ctx = {"rule": lambda name: name, "design_text": text, "entries": dd.log_entries(text),
           "entry": "independent-review-1", "report_rel": "review.md", "kind": "independent-review"}
    problems = [message for _, message in dd.justified_problems(dd.read_report(fixtures[key]), ctx)]
    assert any("Justifying Goals name" in message for message in problems) == refused


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-step-with-goal-source")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_step_has_goal_evidence_for_its_section(fixtures, work, monkeypatch):
    root = a_design(work, fixtures, "ferry-step-with-goal-source", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "guide-step-with-ferry-source")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.action("--check-design")
@pytest.mark.reports
def test_section_evidence_cannot_authorize_a_whole_file(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "guide-step-with-ferry-source", **{"ferry-research-report": RESEARCH})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 1
    assert "no surviving change verdict for its goals at `docs/guide.md`" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-a-table-citing-in-a-cell")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_drafts_table_whose_cell_opens_with_a_citations_link(fixtures, work, monkeypatch, capsys):
    # a ferry design whose Draft copies a Decision Table, a cell of it opening with a reference's link
    root = a_design(work, fixtures, "ferry-design-drafting-a-table-citing-in-a-cell")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-crossings-collected-with-a-why")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_drafts_table_of_another_hit_policy_stating_its_why(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-crossings-collected-with-a-why")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-crossings-collected-without-a-why")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_drafts_table_of_another_hit_policy_with_no_why(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-crossings-collected-without-a-why")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "a Collect table with no Why field" in out and "1 problem" in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-a-constraints-keeper")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_drafts_construct_using_a_field_and_a_column_another_draft_adds(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-a-constraints-keeper")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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
    assert "5 references, 0 broken" in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-tides-citing-low-water")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
def test_cited_heading_no_draft_creates_is_reported(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-the-tides-citing-low-water")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 1
    out = capsys.readouterr().out
    assert "BROKEN" in out and "§ Low Water" in out and "6 references, 1 broken" in out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("key", [
    design_case("design-drafting-fixture-inputs"),
    pytest.param("drafting-headed-guide", marks=pytest.mark.reads("design-script-fixture-sections.md", "drafting-headed-guide")),
])
def test_fixture_input_in_a_design_draft_uses_its_own_headings(fixtures, work, monkeypatch, capsys, key):
    root = a_design(work, fixtures, key)
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    out = capsys.readouterr().out
    assert "The Ferry" in out and "1 reference, 0 broken" in out
    assert "Invented Harbor" not in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reads("design-script-designs.md", "design-drafting-a-fixture-catalog-quote")
@pytest.mark.parametrize("guide, broken", [
    pytest.param("island-guide", False, marks=[pytest.mark.passes, pytest.mark.reads("design-script-ferry.md", "island-guide")]),
    pytest.param("guide-ferry-retitled-beside-a-harbor", True, marks=[pytest.mark.reports, pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")]),
])
def test_form_checks_the_rule_a_fixture_catalog_cites_beside_its_quotation(fixtures, work, guide, broken):
    key = "design-drafting-a-fixture-catalog-quote"
    root = project(work, fixtures, {key: DESIGN, guide: "docs/guide.md"})
    problems = dd.draft_problems(DESIGN, fixtures[key], root)
    assert ["docs/guide.md § The Ferry" in problem for problem in problems] == [True] * int(broken)


@pytest.mark.action("--check-cited-headings")
@pytest.mark.reads("design-script-designs.md", "design-drafting-a-fixture-catalog-quote")
@pytest.mark.parametrize("guide, broken", [
    pytest.param("island-guide", False, marks=[pytest.mark.passes, pytest.mark.reads("design-script-ferry.md", "island-guide")]),
    pytest.param("guide-ferry-retitled-beside-a-harbor", True, marks=[pytest.mark.reports, pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")]),
])
def test_heading_a_fixture_catalog_quotes_is_not_read_as_a_citation(fixtures, work, monkeypatch, capsys, guide, broken):
    root = project(work, fixtures, {"design-drafting-a-fixture-catalog-quote": DESIGN, guide: "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == int(broken)
    output = capsys.readouterr().out
    assert "Invented Harbor" not in output and "The Ferry" in output


def drafts_applied(work, fixtures, key):
    """-> the root of a committed project holding the guide and the design of this key, each of its Drafts then written
    at its path."""
    root = committed(project(work, fixtures, {key: DESIGN, "island-guide": "docs/guide.md"}))
    for step in dd.read_steps(fixtures[key]):
        for draft in step["drafts"]:
            path = root / draft["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(draft["text"], encoding="utf8")
    return root


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "applying-design-creating-a-quoted-fixture")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_applied_fixture_creation_is_checked_in_the_pre_apply_tree(fixtures, work):
    key = "applying-design-creating-a-quoted-fixture"
    assert dd.draft_problems(DESIGN, fixtures[key], drafts_applied(work, fixtures, key)) == []


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "applying-design-creating-a-quoted-fixture")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_heading_cited_by_a_draft_already_applied_passes(fixtures, work, monkeypatch):
    root = drafts_applied(work, fixtures, "applying-design-creating-a-quoted-fixture")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "in-progress-design-creating-a-fixture-file")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_sent_back_design_stands_its_drafts_in_the_last_commit_while_its_changes_are_kept(fixtures, work):
    key = "in-progress-design-creating-a-fixture-file"
    root = drafts_applied(work, fixtures, key)
    assert dd.kept_changes(root, fixtures[key])
    assert dd.draft_problems(DESIGN, fixtures[key], root) == []


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "design-drafting-a-catalog-with-a-malformed-sibling")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_incomplete_fixture_record_is_reported_at_its_own_line_alone(fixtures, work):
    key = "design-drafting-a-catalog-with-a-malformed-sibling"
    root = project(work, fixtures, {key: DESIGN, "island-guide": "docs/guide.md"})
    problems = dd.draft_problems(DESIGN, fixtures[key], root)
    assert "unfinished-notice" in problems[0] and all("harbor-input.md, line 13" in line for line in problems)


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "design-drafting-a-catalog-with-a-malformed-sibling")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_valid_fixture_and_its_catalog_quotation_keep_their_scope_beside_an_incomplete_record(fixtures, work, monkeypatch):
    root = a_design(work, fixtures, "design-drafting-a-catalog-with-a-malformed-sibling")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0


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


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "design-retargeting-a-proving-check")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check", "bread-script-annotated-in-form")
@pytest.mark.parametrize("action", [
    pytest.param(dd.check_design_form, marks=pytest.mark.action("--check-design-form")),
    pytest.param(dd.check_cited_headings, marks=pytest.mark.action("--check-cited-headings")),
])
@pytest.mark.reports
@pytest.mark.parametrize("diagnostic, expected", [
    ("bread.py, line 2: annotation cites a removed item", True),
    ("a record reference matches 0 records: § Proving § Script Checks [Name: loaf-proved-an-hour]", True),
    ("matches 0 records: § Proving § Script Checks [Name: dough-proved]", False),
])
def test_a_citation_of_the_key_a_draft_removes_is_reported_and_of_the_one_it_adds_is_not(
        fixtures, work, monkeypatch, capsys, action, diagnostic, expected):
    root = project(work, fixtures, {
        "design-retargeting-a-proving-check": DESIGN,
        "loaves-spec-of-a-script-check": "specs/methodology/loaves.md",
        "bread-script-annotated-in-form": ".ai/skills/lib/spec-of-record/bread.py",
    })
    assert acted(monkeypatch, root, action, DESIGN) == 1
    assert (diagnostic in capsys.readouterr().out) == expected


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "route-guide", "ferry-design-retargeting-a-route")
@pytest.mark.parametrize("action", [
    pytest.param(dd.check_design_form, marks=pytest.mark.action("--check-design-form")),
    pytest.param(dd.check_cited_headings, marks=pytest.mark.action("--check-cited-headings")),
])
@pytest.mark.passes
def test_repaired_composite_key_citation_resolves(fixtures, work, monkeypatch, capsys, action):
    root = project(work, fixtures, {"route-guide": "docs/guide.md", "ferry-design-retargeting-a-route": DESIGN})
    assert acted(monkeypatch, root, action, DESIGN) == 0, capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "route-guide", "ferry-design-removing-a-malformed-route-key")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_route_removal_rejects_an_unnamed_selector_component(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"route-guide": "docs/guide.md", "ferry-design-removing-a-malformed-route-key": DESIGN})
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    assert "its Place must supply every key value" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_keyed_drafts_project_as_one_step(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-editing-facts", **FARES,
                    **{"fare-clock-reference": "docs/clock.md"})
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    output = capsys.readouterr().out
    assert "docs/clock.md" in output and "sold at" in output


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_a_keyed_draft_answers_for_an_earlier_problem_on_its_own_lines_alone(fixtures, work):
    root = a_design(work, fixtures, "ferry-design-editing-facts", **FARES)
    fares, design = root / "docs/fares.md", root / DESIGN
    # the fare the step replaces and the age band it leaves each hold a Type of no known kind before the step
    fares.write_text(fares.read_text(encoding="utf-8").replace("**Type:** number", "**Type:** coins")
                     .replace("**Type:** string", "**Type:** bands"), encoding="utf-8", newline="\n")
    design.write_text(design.read_text(encoding="utf-8").replace("**Type:** number", "**Type:** coins"),
                      encoding="utf-8", newline="\n")
    text = design.read_text(encoding="utf-8")
    problems = dd.draft_problems(DESIGN, text, root)
    at = next(n for n, line in enumerate(text.split("\n"), 1) if "- **Name:** fare \\" in line)
    assert len(problems) == 1 and "Draft, line %d:" % at in problems[0] and "coins" in problems[0]


def facts_edited(work, fixtures):
    """-> (the files the first step's Drafts change, those files as they leave them, the Drafts) of the design editing
    the fares' facts by key."""
    root = a_design(work, fixtures, "ferry-design-editing-facts", **FARES, **{"fare-clock-reference": "docs/clock.md"})
    _, before, after, drafts, _ = dd.stood_steps((root / DESIGN).read_text(encoding="utf-8"), root)[0]
    return before, after, [draft for draft, _ in drafts]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_keyed_edits_keep_the_unchanged_record_text(fixtures, work):
    fares = facts_edited(work, fixtures)[1]["docs/fares.md"]
    assert "**Name:** harbor" in fares and "the price of a crossing" in fares
    assert "**Name:** age band" in fares and "**Name:** sold at" not in fares


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_keyed_projection_is_independent_of_draft_order(fixtures, work):
    before, after, drafts = facts_edited(work, fixtures)
    assert dd.stand_step(before, drafts[::-1])[0] == after


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_keyed_drafts_each_changing_their_item_are_necessary(fixtures, work):
    before, after, drafts = facts_edited(work, fixtures)
    assert [dd.unnecessary_draft(draft, before, after) for draft in drafts] == [None] * len(drafts)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_keyed_draft_leaving_its_item_unchanged_is_reported(fixtures, work):
    _, after, drafts = facts_edited(work, fixtures)
    replacing = next(draft for draft in drafts if draft["operation"] == "replace")
    assert "unchanged item" in dd.unnecessary_draft(replacing, after, after)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("wider", [{"selector": None}, {"selector": None, "lineage": None}], ids=["section", "file"])
def test_wider_draft_repeating_an_unchanged_item_is_reported(fixtures, work, wider):
    before, after, drafts = facts_edited(work, fixtures)
    replacing = next(draft for draft in drafts if draft["operation"] == "replace")
    assert "age band" in dd.unnecessary_draft({**replacing, **wider}, before, after)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-editing-facts", "fare-clock-reference")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_draft_of_a_file_it_creates_is_necessary(fixtures, work):
    _, after, drafts = facts_edited(work, fixtures)
    assert dd.unnecessary_draft({**drafts[0], "selector": None, "lineage": None}, {}, after) is None


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reads("design-script-fixture-sections.md", "headed-quay")
@pytest.mark.parametrize("key, said", [
    pytest.param("headed-quay", "quay-line", marks=pytest.mark.reports),
    pytest.param("nested-protected", "only keyed", marks=[pytest.mark.reports, pytest.mark.reads("design-script-fixture-sections.md", "nested-protected")]),
    pytest.param("headed-quay-and-prose", None, marks=[pytest.mark.passes, pytest.mark.reads("design-script-fixture-sections.md", "headed-quay-and-prose")]),
])
def test_section_draft_changing_items_alone_is_to_be_keyed(fixtures, key, said):
    path = "tests/spec-of-record/fixtures/quay.md"
    draft = {"path": path, "lineage": "Test Fixtures", "place": path}
    reason = dd.unnecessary_draft(draft, {path: fixtures["headed-quay"]}, {path: fixtures[key]})
    assert reason is None if said is None else said in reason


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-adding-existing-fact")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_keyed_add_requires_an_absent_item(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-adding-existing-fact", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    assert "add operation matches 1 existing items" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-fares")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_drafts_read_among_the_files_they_change(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafting-the-fares", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-fare-stamp-into-the-log")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_draft_breaking_a_construct_of_another_file(fixtures, work, monkeypatch, capsys):
    # the Draft leaves an Effect cell of docs/crossing.md citing no Algorithm
    root = a_design(work, fixtures, "ferry-design-drafting-the-fare-stamp-into-the-log", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "design plan step fare-stamp-logged: docs/crossing.md, line " in out and "1 problem" in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-dropping-the-child-fares-name")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_draft_leaving_another_files_part_citation_matching_no_part(fixtures, work, monkeypatch, capsys):
    # the Draft drops the Name docs/crossing.md cites the child's fare by
    root = a_design(work, fixtures, "ferry-design-dropping-the-child-fares-name", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "design plan step fares-by-age: docs/crossing.md, line " in out and "1 problem" in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_a_whole_file_draft_answers_for_the_citations_of_a_section_it_drops(fixtures, work, monkeypatch):
    import spec_text
    before = {"docs/fares.md": fixtures["fares-fares"], "docs/crossing.md": fixtures["fares-crossing"]}
    monkeypatch.setattr(spec_text, "spec_texts", lambda source: before)
    whole = fixtures["fares-fares"]
    edit = dict(path="docs/fares.md", lineage=None, place="docs/fares.md", info="markdown", line=0,
                text=whole[:whole.index("## Fares")] + whole[whole.index("## Facts"):])
    after, placed = dd.stand_step(before, [edit])
    monkeypatch.setattr(design_documents_stand_step, "stood_steps", lambda *args: [({"name": "fares-dropped"}, before, after, [(edit, placed[id(edit)])], {})])
    errors = dd.draft_problems(DESIGN, "", work)
    assert any("step fares-dropped: docs/crossing.md, line " in e and "a heading docs/fares.md does not hold" in e for e in errors), errors


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    design_case("ferry-design-drafting-two-sections-sharing-a-title"),
    design_case("ferry-design-retitling-the-ferry"),
    design_case("ferry-design-retitling-the-ferry-and-drafting-its-subsection"),
    design_case("ferry-design-drafting-the-ferrys-subsection-and-retitling-it"),
    design_case("ferry-design-creating-a-section"),
    design_case("ferry-design-creating-a-file-and-a-section-beneath-a-section-it-creates"),
    design_case("ferry-design-drafting-a-section-of-a-file-an-earlier-step-creates"),
    design_case("ferry-design-redrafting-the-lighthouse"),
])
def test_form_passes_drafts_standing_in_their_places(fixtures, work, monkeypatch, capsys, key):
    # each Draft found in the files as the earlier steps' Drafts leave them, whatever the order of its step's Drafts,
    # its Snippet taking its place whole
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.check_design_form, DESIGN) == 0
    assert "== check-design-form %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("key, problem", [
    design_case("ferry-design-drafting-a-section-whose-parent-stands-nowhere",
                "design plan step moorings-described's Draft, line 73: it stands nowhere: its Place's parent neither stands in "
                "the files nor is drafted by its step"),
    design_case("ferry-design-drafting-a-snippet-holding-a-subsection",
                "design plan step ferry-restated's Draft, line 73: it stands nowhere: its Snippet holds more than the own text "
                "of the section its Place names"),
    design_case("ferry-design-drafting-outside-its-what",
                "design plan step lighthouse-restated's Draft, line 70: its Place docs/guide.md § The Lighthouse lies within "
                "no place its step's What names"),
    design_case("ferry-design-drafting-a-standing-file-under-its-what",
                "design plan step ferry-restated's Draft, line 70: its Place docs/guide.md § The Ferry lies within no "
                "place its step's What names"),
    design_case("ferry-design-citing-a-heading-a-later-step-creates",
                "design plan step ferry-restated's Draft, line 76: working-files/design-plan-step.md § Design Plan Step § Design Plan Step "
                "Draft: a reference naming a heading docs/guide.md does not hold as its step leaves it: docs/guide.md § The "
                "Lighthouse § Keeper's Hours"),
])
def test_form_reports_a_draft_standing_nowhere_or_citing_what_its_step_leaves_out(fixtures, work, monkeypatch, capsys, key, problem):
    assert acted(monkeypatch, a_design(work, fixtures, key), dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert problem in out and "1 problem" in out


@pytest.mark.reads("design-script-designs.md", "ferry-design-citing-a-heading-a-later-step-creates")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
def test_cited_heading_only_a_later_step_creates_is_reported(fixtures, work, monkeypatch, capsys):
    # the first step's Snippet reads the files as its own step and the steps before it leave them, so a heading the
    # second step creates resolves nowhere there, while the second step's own Place resolves to the place it creates
    root = a_design(work, fixtures, "ferry-design-citing-a-heading-a-later-step-creates")
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 1
    out = capsys.readouterr().out
    assert "BROKEN    docs/guide.md  § The Lighthouse § Keeper's Hours" in out
    assert "the place its step's Draft creates" in out and "5 references, 1 broken" in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-the-facts-leaving-out-a-fact-the-fares-name")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_problem_on_a_snippets_lines_a_draft_holding_part_of_a_section_leaves(fixtures, work, monkeypatch, capsys):
    # the second step removes majority, so the table its Draft of Fares holds names a fact no
    # section declares, on that Snippet's own lines
    root = a_design(work, fixtures, "ferry-design-drafting-the-facts-leaving-out-a-fact-the-fares-name", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "design plan step facts-trimmed's Draft, line 148" in out and "design plan step facts-trimmed's Draft, line 149" in out
    assert "a name no fact declares: majority" in out and "2 problems" in out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "ferry-design-citing-a-fare-the-fares-do-not-name")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-fares.md", "fares-crossing", "fares-fares")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_drafts_part_citation_matching_no_part(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-citing-a-fare-the-fares-do-not-name", **FARES)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    out = capsys.readouterr().out
    assert "design plan step infants-fared's Draft, line 76" in out
    assert "a part reference matches no part" in out and "[Name: Infant Fare]" in out
    # the Draft takes the place of the one citation naming a fare by its Name column
    assert "design plan step infants-fared: docs/fares.md, line " in out and "a Name column no reference" in out
    assert "2 problems" in out


CODE_DESIGN = ".ai/plans/implement-specs/code-design.md"


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-drafting-its-means")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
def test_form_passes_a_draft_of_code_holding_only_its_means(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "code-design-drafting-its-means", at=CODE_DESIGN)
    assert acted(monkeypatch, root, dd.check_design_form, CODE_DESIGN) == 0
    assert "== check-design-form code-design\n0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-drafting-an-annotation-citing-no-section")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
def test_form_reports_a_draft_of_codes_annotation_citing_no_section(fixtures, work, monkeypatch, capsys):
    root = a_design(work, fixtures, "code-design-drafting-an-annotation-citing-no-section", at=CODE_DESIGN)
    assert acted(monkeypatch, root, dd.check_design_form, CODE_DESIGN) == 1
    out = capsys.readouterr().out
    assert "design plan step ferry-times-stated's Draft, line 74: names no section that exists: docs/guide.md § The Harbour" in out
    assert "1 problem" in out

# the section the checks of a design document carry out, as a marker names it
DOCUMENT_CHECKS = "specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks"


def code_design_stamped(work, fixtures, monkeypatch, capsys):
    """-> the root of a project whose code design, its Draft annotating the guide's ferry section, holds a current stamp."""
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "code-design-with-researched-ferry-draft": CODE_DESIGN,
                   "code-ferry-research-report": ".ai/tmp/implement-specs/code-design/reports/handed-off-judgment/1.md"})
    assert acted(monkeypatch, root, dd.stamp_design, CODE_DESIGN) == 0, capsys.readouterr().out
    return root


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-with-researched-ferry-draft")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "code-ferry-research-report")
@pytest.mark.action("--stamp-design")
@pytest.mark.action("--check-design-form")
@pytest.mark.passes("--check-design-form", DOCUMENT_CHECKS)
def test_check_design_form_code_draft_whose_annotation_still_resolves_passes(fixtures, work, monkeypatch, capsys):
    root = code_design_stamped(work, fixtures, monkeypatch, capsys)
    assert acted(monkeypatch, root, dd.check_design_form, CODE_DESIGN) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-with-researched-ferry-draft")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "code-ferry-research-report")
@pytest.mark.action("--stamp-design")
@pytest.mark.action("--check-design")
@pytest.mark.passes("--check-design", DOCUMENT_CHECKS)
def test_check_design_code_draft_whose_annotation_still_resolves_passes(fixtures, work, monkeypatch, capsys):
    root = code_design_stamped(work, fixtures, monkeypatch, capsys)
    assert acted(monkeypatch, root, dd.check_design, CODE_DESIGN) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-with-researched-ferry-draft")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "code-ferry-research-report")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
@pytest.mark.action("--stamp-design")
@pytest.mark.action("--check-design-form")
@pytest.mark.reports("--check-design-form", DOCUMENT_CHECKS)
def test_check_design_form_code_draft_whose_annotation_no_longer_resolves_is_reported(fixtures, work, monkeypatch, capsys):
    root = code_design_stamped(work, fixtures, monkeypatch, capsys)
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_design_form, CODE_DESIGN) == 1
    assert any("design plan step ferry-times-stated's Draft," in line and "names no section that exists: docs/guide.md § The Ferry" in line
               for line in capsys.readouterr().out.splitlines())


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.reads("design-script-designs.md", "code-design-with-researched-ferry-draft")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "code-ferry-research-report")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
@pytest.mark.action("--stamp-design")
@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design", DOCUMENT_CHECKS)
def test_check_design_code_draft_whose_annotation_no_longer_resolves_is_reported(fixtures, work, monkeypatch, capsys):
    root = code_design_stamped(work, fixtures, monkeypatch, capsys)
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_design, CODE_DESIGN) == 1
    assert any("design plan step ferry-times-stated's Draft," in line and "names no section that exists: docs/guide.md § The Ferry" in line
               for line in capsys.readouterr().out.splitlines())


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reads("design-script-designs.md", "route-guide")
@pytest.mark.parametrize("key, broken", [
    pytest.param(key, broken, marks=[pytest.mark.reads("design-script-designs.md", key),
                                     pytest.mark.reports if broken else pytest.mark.passes])
    for key, broken in [("route-table-broken-reference", True), ("route-table-repaired-reference", False)]
])
def test_structural_draft_checks_surviving_references(fixtures, work, monkeypatch, capsys, key, broken):
    root = project(work, fixtures, {"route-guide": "docs/guide.md", key: DESIGN})
    status = acted(monkeypatch, root, dd.check_design_form, DESIGN)
    out = capsys.readouterr().out
    assert status == int(broken), out
    if broken:
        assert "West  Pier" in out and "1 problem" in out, out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reads("design-script-designs.md", "two-piers", "crossing-uses-old-pier")
@pytest.mark.parametrize("key, expected", [
    pytest.param(key, expected, marks=[pytest.mark.reads("design-script-designs.md", key),
                                      pytest.mark.reports if expected else pytest.mark.passes])
    for key, expected in [
        ("pier-wrong-title", "expected ## Test Fixtures"),
        ("pier-repeated-title", "expected **Records:**"),
        ("pier-missing-target", "absent"),
        ("pier-removed", "old-pier"),
        ("pier-retargeted", None),
    ]
])
def test_fixture_drafts_validate_the_whole_result(fixtures, work, key, expected):
    root = project(work, fixtures, {"two-piers": "tests/spec-of-record/fixtures/piers.md",
                                    "crossing-uses-old-pier": "tests/spec-of-record/fixtures/crossings.md"})
    problems = dd.draft_problems(DESIGN, fixtures[key], root)
    if expected:
        assert any(expected in problem and "lies within no place" not in problem for problem in problems), problems
        if key == "pier-removed":
            assert len(problems) == 1 and "crossings.md" in problems[0], problems
    else:
        assert not problems


QUOTING = "ferry-design-quoting-parts-of-a-design"
LINKS, CARRIED = "Question Links", "Research Carried Forward"


@pytest.mark.reads("design-script-designs.md", QUOTING)
def test_status_is_read_from_the_header_alone(fixtures):
    assert not dd.is_applying(fixtures[QUOTING])


@pytest.mark.reads("design-script-designs.md", QUOTING)
def test_scope_is_read_from_the_header_alone(fixtures):
    assert dd.design_scope_of(fixtures[QUOTING]) == "documentation"


@pytest.mark.reads("design-script-designs.md", QUOTING)
def test_question_links_are_written_after_the_frames_own_assessed_areas(fixtures):
    parts = dd.frame_parts(dd.with_admissions(fixtures[QUOTING], "### %s\n\nan earlier question" % LINKS))
    before = list(dd.frame_parts(fixtures[QUOTING]))
    at = before.index("Assessed Areas") + 1
    assert list(parts) == before[:at] + [LINKS] + before[at:] and parts[LINKS] == "an earlier question"


@pytest.mark.parametrize("held", [LINKS, CARRIED])
@pytest.mark.reads("design-script-designs.md", QUOTING)
def test_question_links_take_the_place_of_those_the_frame_holds_under_either_title(fixtures, held):
    once = dd.with_admissions(fixtures[QUOTING], "### %s\n\nan earlier question" % held)
    assert dd.carried_forward(dd.frame_parts(once)) == "an earlier question"
    parts = dd.frame_parts(dd.with_admissions(once, "### %s\n\na later question" % LINKS))
    assert list(parts) == [LINKS if p == held else p for p in dd.frame_parts(once)] and parts[LINKS] == "a later question"


@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_text_holding_no_frame_takes_no_question_links(fixtures):
    assert dd.with_admissions(fixtures["island-guide"], "### %s\n\nan earlier question" % LINKS) is None


@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("key", [
    pytest.param("ferry-design-drafting-index", marks=pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-index")),
    pytest.param("ferry-design-drafting-architecture", marks=pytest.mark.reads("design-script-designs.md", "ferry-design-drafting-architecture")),
])
def test_draft_of_an_overview_section_waits_for_application(work, fixtures, monkeypatch, capsys, key):
    root = a_design(work, fixtures, key)
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 1
    assert "prepare its summary during application" in capsys.readouterr().out


@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-naming-the-harbour")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_a_named_routine_parent_needs_no_draft(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-naming-the-harbour")
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0, capsys.readouterr().out


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--show-revision", "--write-revision")
@pytest.mark.passes("--show-revision", "--write-revision")
@pytest.mark.reports("--write-revision")
def test_revision_uses_the_initial_bytes(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = root / DESIGN
    plan = root / "request.json"
    plan.write_text("{}", encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_revision, [DESIGN, plan]) == 0
    prior = json.loads(capsys.readouterr().out)
    assert prior["revision"] == hashlib.sha256(path.read_bytes()).hexdigest()
    supplied = dd.section(fixtures["ferry-design-drafted"], "Purpose").strip()
    plan.write_text(json.dumps({"revision": prior["revision"], "parts": {"Purpose": supplied}}), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, plan]) == 0
    path.write_bytes(path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n") if b"\r\n" not in path.read_bytes()
                     else path.read_bytes().replace(b"\r\n", b"\n"))
    changed = path.read_bytes()
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, plan]) == 1
    assert path.read_bytes() == changed


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--write-revision")
@pytest.mark.reports
def test_new_report_refuses_a_changed_assigning_design(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    target = REPORTS + "/independent-review/1.md"
    request = root / "review.json"
    parts = {"Title": {"Stopped At": "the structure"}, "Reading": {"Reviewer Readings": "none"}}
    assert acted(monkeypatch, root, dd.show_report_inputs, target) == 0
    data = {"file": target, "revision": json.loads(capsys.readouterr().out)["revision"], "parts": parts}
    request.write_text(json.dumps(data), encoding="utf-8")
    original = (root / DESIGN).read_bytes()
    (root / DESIGN).write_bytes(original.replace(b"1.0.1", b"1.0.2"))
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 1
    assert not (root / target).exists()


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--write-revision")
@pytest.mark.passes
def test_new_report_preserves_the_reviewers_reading(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    target = REPORTS + "/independent-review/1.md"
    request = root / "review.json"
    parts = {"Title": {"Stopped At": "the structure"}, "Reading": {"Reviewer Readings": "none"}}
    assert acted(monkeypatch, root, dd.show_report_inputs, target) == 0
    data = {"file": target, "revision": json.loads(capsys.readouterr().out)["revision"], "parts": parts}
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    raw = (root / target).read_bytes()
    text = raw.decode("utf-8")
    assert "**Entry:** independent-review-1" in text and "**Stopped At:** the structure" in text
    assert text.index("## Reading") < text.index("**Design Version:** 1.0.1")
    assert "**Reviewer Readings:** none" in text


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--write-revision")
@pytest.mark.reports
def test_settlement_cannot_replace_a_protected_report_part(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    target = REPORTS + "/independent-review/1.md"
    request = root / "review.json"
    parts = {"Title": {"Stopped At": "the structure"}, "Reading": {"Reviewer Readings": "none"}}
    assert acted(monkeypatch, root, dd.show_report_inputs, target) == 0
    data = {"file": target, "revision": json.loads(capsys.readouterr().out)["revision"], "parts": parts}
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    raw = (root / target).read_bytes()
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_report_inputs, target) == 0
    data.update(revision=json.loads(capsys.readouterr().out)["revision"], parts={"Settlement": {"Settlements": "none"}})
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 1
    assert (root / target).read_bytes() == raw


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--show-report-inputs")
@pytest.mark.passes
def test_report_inputs_identify_the_assigning_design(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = REPORTS + "/independent-review/99.md"
    assert acted(monkeypatch, root, dd.show_report_inputs, path) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["Design"] == NAME and result["Entry"] == "independent-review-99"
    assert "Earlier Reports" not in result


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--show-report-inputs")
@pytest.mark.reports
def test_report_inputs_refuse_a_plan_path(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    assert acted(monkeypatch, root, dd.show_report_inputs, DESIGN) == 2


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--show-revision")
@pytest.mark.reports
def test_revision_requires_an_existing_request(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    assert acted(monkeypatch, root, dd.show_revision, [DESIGN, root / "absent.json"]) == 1


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--save-question-baseline")
@pytest.mark.reports
def test_save_question_baseline_rejects_traversal(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.save_question_baseline, [DESIGN, "../other"]) == 1


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--save-question-baseline")
@pytest.mark.passes
@pytest.mark.parametrize("name", ["harbor", "guide"])
def test_save_question_baseline_accepts_a_slice_name(work, fixtures, monkeypatch, name):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.save_question_baseline, [DESIGN, name]) == 0


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--save-question-comparison")
@pytest.mark.reports
def test_save_question_comparison_rejects_traversal(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.save_question_comparison, [DESIGN, "../other"]) == 1


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--save-question-comparison")
@pytest.mark.passes
@pytest.mark.parametrize("name", ["harbor", "guide"])
def test_save_question_comparison_accepts_a_slice_name(work, fixtures, monkeypatch, name):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.save_question_baseline, [DESIGN, name]) == 0
    assert acted(monkeypatch, root, dd.save_question_comparison, [DESIGN, name]) == 0


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--check-question-slice")
@pytest.mark.reports
def test_check_question_slice_rejects_traversal(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.check_question_slice, [DESIGN, "../other"]) == 1


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--check-question-slice")
@pytest.mark.passes
@pytest.mark.parametrize("name", ["harbor", "guide"])
def test_check_question_slice_accepts_a_slice_name(work, fixtures, monkeypatch, name):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.save_question_baseline, [DESIGN, name]) == 0
    assert acted(monkeypatch, root, dd.save_question_comparison, [DESIGN, name]) == 0
    assert acted(monkeypatch, root, dd.check_question_slice, [DESIGN, name]) == 0


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--save-question-baseline", "--save-question-comparison", "--check-question-slice")
@pytest.mark.reports("--check-question-slice")
def test_saved_slice_refuses_a_report_from_another_slice(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    (root / "specs/application").mkdir(parents=True, exist_ok=True)
    assert acted(monkeypatch, root, dd.save_question_baseline, [DESIGN, "harbor"]) == 0
    assert acted(monkeypatch, root, dd.save_question_baseline, [DESIGN, "guide"]) == 0
    assert acted(monkeypatch, root, dd.save_question_comparison, [DESIGN, "harbor"]) == 0
    assert acted(monkeypatch, root, dd.save_question_comparison, [DESIGN, "guide"]) == 0
    folder = (root / REPORTS).parent / "scratch/questions"
    (folder / "guide/comparison.json").write_bytes((folder / "harbor/comparison.json").read_bytes())
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_question_slice, [DESIGN, "guide"]) == 1
    assert not capsys.readouterr().out


@pytest.mark.action("--show-decision-evidence")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_candidate_lookup_with_no_shared_place(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    place = "docs/guide.md § The Ferry"
    assert acted(monkeypatch, root, dd.show_decision_evidence, [DESIGN, place]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result == {"place": "`" + place + "`", "candidates": [], "unavailable": []}


def test_candidate_settlements_keep_report_order():
    rows = [{"Settlement": key, "Places": [{"Place": "`docs/guide.md § The Ferry`"}]} for key in ("first", "second")]
    reports = [("review", {"records": {"Causes": []}, "settlements": rows}, {})]
    hits = decisions.candidates(reports, ("docs/guide.md", "The Ferry", None))
    assert [hit[2] for hit in hits] == ["first", "second"]


@pytest.mark.action("--show-decision-evidence")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_decision_summary_lists_step_objectives(work, fixtures, monkeypatch, capsys, kept_by):
    root = a_design(work, fixtures, "ferry-design-drafted")
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / "docs/guide.md").write_text(fixtures["island-guide"] + "\nA later line.\n", encoding="utf-8", newline="\n")
    assert acted(monkeypatch, root, dd.show_decision_evidence, [DESIGN]) == 0
    summary = json.loads(capsys.readouterr().out)
    assert summary["changes"] == [[" M", "docs/guide.md"]]
    assert summary["objectives"]["ferry-times-stated"] == [{
        "name": "section-gives-the-first-and-last-crossing",
        "state": "The section naming the ferry gives the time of the first crossing and of the last.",
    }]


@pytest.mark.action("--show-decision-evidence")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_decision_summary_tells_that_nothing_kept_the_earlier_files(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    assert acted(monkeypatch, root, dd.show_decision_evidence, [DESIGN]) == 1
    summary = json.loads(capsys.readouterr().out)
    assert summary["changes"] is None and any("nothing kept the files" in why for why in summary["unavailable"])


@pytest.mark.action("--show-decision-evidence")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_candidate_lookup_requires_a_design(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    place = "docs/guide.md § The Ferry"
    assert acted(monkeypatch, root, dd.show_decision_evidence, ["absent", place]) == 1


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--write-revision")
@pytest.mark.passes
def test_revision_selects_an_objective_under_its_step(work, fixtures, monkeypatch):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = root / DESIGN
    before = path.read_bytes()
    request = root / "objective.json"
    name = "section-gives-the-first-and-last-crossing"
    goal = "guide-says-when-the-ferry-runs"
    record = {"Name": name, "Goals": [goal], "Upholds Frame Outcomes": ["crossing-planned-from-the-guide"],
              "State": "The guide gives both crossing times."}
    change = {"select": [["Records", "Name", "ferry-times-stated"], ["Objectives", "Name", name]], "value": record}
    data = {"revision": hashlib.sha256(before).hexdigest(), "parts": {"Design Plan Steps": change}}
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    old = b"The section naming the ferry gives the time of the first crossing and of the last."
    assert path.read_bytes() == before.replace(old, record["State"].encode())


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--write-revision")
@pytest.mark.reports
def test_revision_rejects_an_unknown_parent_step(work, fixtures, monkeypatch):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = root / DESIGN
    before = path.read_bytes()
    request = root / "objective.json"
    name = "section-gives-the-first-and-last-crossing"
    goal = "guide-says-when-the-ferry-runs"
    record = {"Name": name, "Goals": [goal], "Upholds Frame Outcomes": ["crossing-planned-from-the-guide"],
              "State": "The guide gives both crossing times."}
    change = {"select": [["Records", "Name", "ferry-times-stated"], ["Objectives", "Name", name]], "value": record}
    data = {"revision": hashlib.sha256(before).hexdigest(), "parts": {"Design Plan Steps": change}}
    change["select"][0][2] = "unknown-step"
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 1
    assert path.read_bytes() == before


@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.action("--write-revision")
@pytest.mark.reports
def test_revision_keeps_a_goal_still_named_by_an_objective(work, fixtures, monkeypatch, capsys):
    root = a_design(work, fixtures, "ferry-design-drafted")
    path = root / DESIGN
    before = path.read_bytes()
    request = root / "goals.json"
    data = {"revision": hashlib.sha256(before).hexdigest(), "parts": {"Design Goals": "**Records:** none"}}
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 1
    assert "no goal the design holds" in capsys.readouterr().out
    assert path.read_bytes() == before

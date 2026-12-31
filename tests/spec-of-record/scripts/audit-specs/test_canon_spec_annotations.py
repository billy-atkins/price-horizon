"""The audit's check of the canon-spec annotations in a registered skill's scripts: each a comment of its own in its
form, citing the methodology or the specifications' entry point, a file and a heading that stand, a part it cites
being one check's record, and each run of them on consecutive lines in plain character order."""
import pytest

from audit_set import messages, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check"),
              pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")]
SCRIPT = ".ai/skills/bake-bread/scripts/bake-bread.py"
BAKERY = {"registry-of-one-skill": "specs/methodology/skills/registered-skills.md",
          "loaves-spec-of-a-script-check": "specs/methodology/loaves.md"}


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-canon-spec-annotations.md", "bread-script-annotated-in-form")
def test_annotations_in_form_citing_what_stands_pass(fixtures):
    found = spec_checks.canon_spec_findings(scope(fixtures, BAKERY | {"bread-script-annotated-in-form": SCRIPT}))
    assert found == []


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "python-citation-example")
def test_only_real_python_comments_supply_canon_coverage(fixtures):
    project = scope(fixtures, BAKERY | {"python-citation-example": SCRIPT})
    assert spec_checks.canon_spec_findings(project) == []
    assert [(path, line) for _, path, line, _ in spec_checks.canon_spec_annotations(project.root)] == [(SCRIPT, 5)]


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    pytest.param(key, message, marks=pytest.mark.reads("audit-canon-spec-annotations.md", key))
    for key, message in [
        ("bread-script-annotation-after-code", "a canon-spec annotation not in its form: LOAVES = 12  # " + "@" + "canon-spec: specs/methodology/loaves.md § Proving"),
        ("bread-script-citing-an-application-spec", "a canon-spec annotation citing neither specs/AGENTS.md nor a methodology spec: specs/bakery/loaves.md § Proving"),
        ("bread-script-citing-an-index", "a canon-spec annotation citing an index.md, never a citation target: specs/methodology/index.md § Loaves"),
        ("bread-script-citing-cakes", "a canon-spec annotation naming no file: specs/methodology/cakes.md"),
        ("bread-script-citing-baking", "a canon-spec annotation naming no heading: specs/methodology/loaves.md § Baking"),
        ("bread-script-citing-a-part-of-shaping", "a canon-spec annotation citing a part of a section that is no check's record: "
     "specs/methodology/loaves.md § Shaping [Name: by-hand]"),
        ("bread-script-citing-a-loaf-shaped-check", "a record reference matches 0 records: § Proving § Script Checks [Name: loaf-shaped]"),
        ("bread-script-annotations-shaping-first", "canon-spec annotations not sorted in plain character order"),
    ]
])
def test_an_annotation_out_of_its_form_or_citing_what_does_not_stand_is_reported(fixtures, key, message):
    found = spec_checks.canon_spec_findings(scope(fixtures, BAKERY | {key: SCRIPT}))
    assert messages(found) == [message]
    assert [(path, line) for _, path, line, _ in found] == [(SCRIPT, 1)]

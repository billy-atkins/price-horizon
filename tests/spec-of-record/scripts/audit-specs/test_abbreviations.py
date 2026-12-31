"""The audit's check of the abbreviations inside the house: each recorded once, in the glossary's own column or in the
application specs, as a bare abbreviation, and used nowhere else, its term spelled out instead."""
import pytest

from audit_set import scope, spec_checks

pytestmark = [pytest.mark.reads("audit-abbreviations.md", "index-of-a-bakery-application", "index-of-specs-holding-an-application"),
              pytest.mark.reads("audit-glossary.md", "bakery-glossary")]
OVENS = "specs/application/ovens.md"
BAKERY = {"bakery-glossary": "specs/methodology/glossary/glossary.md", "proving-leaflet-spelled-out": "docs/proving.md",
          "index-of-specs-holding-an-application": "specs/index.md", "index-of-a-bakery-application": "specs/application/index.md",
          "ovens-recording-dko": OVENS}


# @canon-spec: specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-abbreviations.md", "ovens-recording-dko", "proving-leaflet-spelled-out")
def test_abbreviations_recorded_once_and_spelled_out_elsewhere_pass(fixtures):
    assert spec_checks.abbreviation_findings(scope(fixtures, BAKERY)) == []


# @canon-spec: specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("added, found", [
    pytest.param({"proving-leaflet-abbreviated": "docs/proving.md"},
     [("docs/proving.md", 3, "an abbreviation inside the house, for people only; spell out its term: PD")],
         marks=pytest.mark.reads("audit-abbreviations.md", "ovens-recording-dko", "proving-leaflet-abbreviated")),
    pytest.param({"proving-leaflet-abbreviated": ".ai/skills/bake-bread/SKILL.md",
      "registry-of-a-bread-skill": "specs/methodology/skills/registered-skills.md"},
     [(".ai/skills/bake-bread/SKILL.md", 3, "an abbreviation inside the house, for people only; spell out its term: PD")],
         marks=[pytest.mark.reads("audit-abbreviations.md", "ovens-recording-dko", "proving-leaflet-abbreviated",
         "proving-leaflet-spelled-out"), pytest.mark.reads("audit-skill-form.md", "registry-of-a-bread-skill")]),
    pytest.param({"ovens-recording-pd": OVENS}, [(OVENS, 3, "an abbreviation inside the house recorded a second time: PD")],
        marks=pytest.mark.reads("audit-abbreviations.md", "ovens-recording-pd", "proving-leaflet-spelled-out")),
    pytest.param({"ovens-recording-a-spaced-abbreviation": OVENS}, [(OVENS, 3, "not a bare abbreviation: D O")],
        marks=pytest.mark.reads("audit-abbreviations.md", "ovens-recording-a-spaced-abbreviation", "proving-leaflet-spelled-out")),
])
def test_an_abbreviation_used_or_recorded_out_of_its_place_is_reported(fixtures, added, found):
    placed = {k: p for k, p in BAKERY.items() if p not in added.values()}
    assert [f[1:] for f in spec_checks.abbreviation_findings(scope(fixtures, dict(placed, **added)))] == found


# @canon-spec: specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-abbreviations.md", "ovens-recording-a-spaced-abbreviation", "proving-leaflet-spelled-out")
def test_an_abbreviation_not_bare_is_reported_where_no_other_is_recorded(fixtures):
    placed = {k: p for k, p in BAKERY.items() if p != OVENS} | {"ovens-recording-a-spaced-abbreviation": OVENS}
    placed["bakery-glossary"] = "docs/words.md"  # no glossary, and so no abbreviation the project records
    assert [f[1:] for f in spec_checks.abbreviation_findings(scope(fixtures, placed))] == [(OVENS, 3, "not a bare abbreviation: D O")]

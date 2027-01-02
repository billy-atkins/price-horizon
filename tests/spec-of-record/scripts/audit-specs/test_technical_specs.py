"""The audit's check of a file's list of the technical files behind it: a list standing in a product spec alone,
naming technical files that stand in the project, in plain character order."""
import pytest
import search

from audit_set import messages, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-layered-indexes.md", "index-of-a-layered-harbor-guide", "index-of-the-harbor-application",
    "index-of-the-harbor-product", "index-of-the-harbor-technical"),
              pytest.mark.reads("audit-technical-specs.md", "berth-ledger")]
MOORINGS = "specs/application/product/moorings.md"
SURVEY = "specs/application/technical/chain-survey.md"
# the harbor's project by path: each path's fixture
HARBOUR = {"specs/index.md": "index-of-a-layered-harbor-guide", "specs/application/index.md": "index-of-the-harbor-application",
           "specs/application/product/index.md": "index-of-the-harbor-product",
           "specs/application/technical/index.md": "index-of-the-harbor-technical",
           "specs/application/technical/berth-ledger.md": "berth-ledger", SURVEY: "chain-survey",
           MOORINGS: "moorings-naming-two-technical-files"}


def harbor(fixtures, path=None, key=None):
    """-> the scope of the harbor's project, the fixture `key` standing at `path` where one is given."""
    files = {**HARBOUR, **({path: key} if path else {})}
    return scope(fixtures, {k: p for p, k in files.items()})


def surveyed(fixtures, moorings):
    """-> the scope of the harbor's project, its chain survey referring to the moorings, the fixture given standing as them."""
    files = {**HARBOUR, MOORINGS: moorings, SURVEY: "chain-survey-citing-the-moorings"}
    return scope(fixtures, {k: p for p, k in files.items()})


# @canon-spec: specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-technical-specs.md", "chain-survey", "moorings-naming-two-technical-files")
def test_a_product_spec_naming_its_technical_files_in_order_passes(fixtures):
    held = harbor(fixtures)
    assert spec_checks.technical_specs_findings(MOORINGS, held.text_of[MOORINGS], held) == []


@pytest.mark.action("--list-candidates")
@pytest.mark.parametrize("moorings, listed", [
    pytest.param("moorings-naming-two-technical-files", [], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-technical-specs.md", "moorings-naming-two-technical-files")]),
    pytest.param("moorings-naming-the-berth-ledger-alone", [(SURVEY, 3, MOORINGS)], marks=[pytest.mark.reports,
        pytest.mark.reads("audit-technical-specs.md", "moorings-naming-the-berth-ledger-alone")]),
])
@pytest.mark.reads("audit-technical-specs.md", "chain-survey-citing-the-moorings")
def test_a_product_file_not_naming_a_technical_file_citing_it_is_a_candidate(fixtures, moorings, listed):
    held = surveyed(fixtures, moorings)
    assert [(path, line, cited) for path, line, pattern, cited in search.counterpart_candidates(held.text_of)
            if pattern == "a product file not naming this file"] == listed


# @canon-spec: specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-technical-specs.md", "chain-survey-citing-the-moorings", "moorings-naming-the-berth-ledger-alone")
def test_a_technical_file_citing_a_product_file_not_naming_it_passes(fixtures):
    held = surveyed(fixtures, "moorings-naming-the-berth-ledger-alone")
    assert spec_checks.technical_specs_findings(SURVEY, held.text_of[SURVEY], held) == []


@pytest.mark.action("--list-candidates")
@pytest.mark.parametrize("survey, listed", [
    pytest.param("chain-survey-citing-the-moorings", ["specs/application/technical/berth-ledger.md"], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-technical-specs.md", "chain-survey-citing-the-moorings")]),
    pytest.param("chain-survey", ["specs/application/technical/berth-ledger.md", SURVEY], marks=[pytest.mark.reports,
        pytest.mark.reads("audit-technical-specs.md", "chain-survey")]),
])
@pytest.mark.reads("audit-technical-specs.md", "moorings-naming-two-technical-files")
def test_an_entry_naming_a_technical_file_that_cites_nothing_back_is_a_candidate(fixtures, survey, listed):
    held = harbor(fixtures, SURVEY, survey)
    assert [(path, named) for path, _, pattern, named in search.counterpart_candidates(held.text_of)
            if pattern == "a technical file citing nothing back"] == [(MOORINGS, n) for n in listed]


# @canon-spec: specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("path, key, message", [
    pytest.param(SURVEY, "chain-survey-naming-the-berth-ledger", "technical-specs appears outside a product spec",
        marks=pytest.mark.reads("audit-technical-specs.md", "chain-survey-naming-the-berth-ledger", "moorings-naming-two-technical-files")),
    pytest.param(MOORINGS, "moorings-naming-itself", "technical-specs names a non-technical file: specs/application/product/moorings.md",
        marks=pytest.mark.reads("audit-technical-specs.md", "chain-survey", "moorings-naming-itself")),
    pytest.param(MOORINGS, "moorings-naming-two-technical-files-backwards", "technical-specs is not sorted in plain character order",
        marks=pytest.mark.reads("audit-technical-specs.md", "chain-survey", "moorings-naming-two-technical-files-backwards")),
    pytest.param(MOORINGS, "moorings-naming-a-fuel-dock-file",
        "technical-specs names a missing file: specs/application/technical/fuel-dock.md", marks=pytest.mark.reads("audit-technical-specs.md",
        "chain-survey", "moorings-naming-a-fuel-dock-file")),
    pytest.param(MOORINGS, "moorings-naming-a-yaml-file",
        "technical-specs names a missing file: specs/application/technical/fuel-dock.yaml", marks=pytest.mark.reads("audit-technical-specs.md",
        "chain-survey", "moorings-naming-a-yaml-file")),
    pytest.param(MOORINGS, "moorings-naming-one-file-closed-by-dots",
        "technical-specs names a missing file: specs/application/technical/fuel-dock.md", marks=pytest.mark.reads("audit-technical-specs.md",
        "chain-survey", "moorings-naming-one-file-closed-by-dots")),
])
def test_a_list_of_technical_files_out_of_its_form_is_reported(fixtures, path, key, message):
    held = harbor(fixtures, path, key)
    assert messages(spec_checks.technical_specs_findings(path, held.text_of[path], held)) == [message]

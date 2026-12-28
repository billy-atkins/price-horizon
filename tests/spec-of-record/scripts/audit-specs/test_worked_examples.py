"""Checks of worked-example directories, independent case openings and point-of-use references."""
import pytest

from audit_set import scope, spec_checks

LOAVES = "specs/methodology/loaves.md"
STARTER = "specs/methodology/examples/bread/sourdough/starter.md"
BREAD = {"methodology-index-of-loaves": "specs/methodology/index.md", "sourdough-starter-example": STARTER}
FEEDING, FORGETTING = "Starter § Example of feeding a starter: ", "Starter § Example of forgetting the flour: "


def openings(fixtures, key, path):
    """-> [(line, message)] of the findings on a case's opening, the fixture standing at the path."""
    found = spec_checks.example_citation_findings(scope(fixtures, {key: path}))
    return [(line, message) for rule, at, line, message in found if rule == spec_checks.EXAMPLE_OPENING and at == path]


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-worked-examples.md", "loaves-naming-the-sourdough-examples", "methodology-index-of-loaves", "sourdough-starter-example")
def test_examples_named_and_standing_pass(fixtures):
    placed = BREAD | {"loaves-naming-the-sourdough-examples": LOAVES}
    assert spec_checks.example_pointer_findings(scope(fixtures, placed)) == []


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("added, reported", [
    pytest.param({"loaves-naming-sourdough-and-rye-examples": LOAVES},
     [(LOAVES, 7, "a worked example's directory or file that does not exist: specs/methodology/examples/bread/rye")],
         marks=pytest.mark.reads("audit-worked-examples.md", "loaves-naming-sourdough-and-rye-examples")),
    pytest.param({"loaves-naming-a-levain-example": LOAVES},
     [(LOAVES, 7, "a worked example's directory or file that does not exist: "
                  "specs/methodology/examples/bread/sourdough/levain.md")], marks=pytest.mark.reads("audit-worked-examples.md",
                      "loaves-naming-a-levain-example")),
    pytest.param({"loaves-naming-the-sourdough-examples": LOAVES, "rye-proving-example": "specs/methodology/examples/bread/rye/proving.md"},
     [("specs/methodology/examples/bread/rye", 0,
       "a topic of the worked examples no section of the canon names: specs/methodology/examples/bread/rye")],
           marks=pytest.mark.reads("audit-worked-examples.md", "loaves-naming-the-sourdough-examples", "rye-proving-example")),
], ids=["folder-named-not-standing", "file-named-not-standing", "topic-unnamed"])
@pytest.mark.reads("audit-worked-examples.md", "methodology-index-of-loaves", "sourdough-starter-example")
def test_an_example_named_and_not_standing_or_standing_and_not_named_is_reported(fixtures, added, reported):
    found = spec_checks.example_pointer_findings(scope(fixtures, BREAD | added))
    assert [(path, line, message) for _, path, line, message in found] == reported


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Referring to a Worked Example § Script Checks [Name: example-citation-reaches-case]
# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-worked-examples.md", key))
    for key in [
        "starter-fed",
        "starter-two-feedings",
    ]
])
@pytest.mark.parametrize("path", ["specs/AGENTS.md", STARTER])
def test_introduced_case_stays_citable(fixtures, key, path):
    placed = {key: path}
    found = spec_checks.example_citation_findings(scope(fixtures, placed))
    assert found == []


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, reported", [
    pytest.param(key, reported, marks=pytest.mark.reads("audit-worked-examples.md", key))
    for key, reported in [
        ("starter-unintroduced-first-case", [(5, FEEDING + "expected one Example Introductions section first")]),
        ("starter-unintroduced-correction", [(20, FEEDING + "expected one Example Introductions section first")]),
        ("starter-late-introduction", [(5, FEEDING + "expected one Example Introductions section first")]),
        ("starter-missing-consequence", [(7, FORGETTING + "missing Consequence")]),
        ("starter-misclassified-warning", [(7, FORGETTING + "Warning Sign belongs to an issue example"),
                                           (7, FORGETTING + "Consequence belongs to an issue example")]),
        ("starter-unknown-purpose", [(7, FEEDING + "unknown Purpose Feeding")]),
        ("starter-missing-expectation", [(7, FEEDING + "missing Expected Behavior")]),
        ("starter-repeated-title", [(5, FEEDING + "ambiguous example section"), (18, FEEDING + "ambiguous example section")]),
    ]
])
def test_faulty_case_opening_is_reported(fixtures, key, reported):
    assert openings(fixtures, key, "specs/AGENTS.md") == reported


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Referring to a Worked Example § Script Checks [Name: example-citation-reaches-case]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, cited", [
    pytest.param(key, cited, marks=pytest.mark.reads("audit-worked-examples.md", key))
    for key, cited in [
        ("starter-citing-topic", "§ Starter"),
        ("starter-citing-file", "specs/methodology/loaves.md"),
        ("starter-citing-specimen", "§ Starter § Example of feeding a starter § Specimen"),
    ]
])
def test_a_citation_reaching_no_dedicated_case_section_is_reported(fixtures, key, cited):
    found = spec_checks.example_citation_findings(scope(fixtures, {key: "specs/AGENTS.md"}))
    assert [finding[1:] for finding in found] == [
        ("specs/AGENTS.md", 5, "example reference does not reach a dedicated case section: " + cited)]


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, reported", [
    pytest.param(key, reported, marks=pytest.mark.reads("audit-worked-examples.md", key))
    for key, reported in [
        ("starter-introduced-with-no-name", (7, FEEDING + "missing Name")),
        ("starter-introduced-with-no-purpose", (7, FEEDING + "missing Purpose")),
        ("starter-issue-with-no-warning-sign", (7, FORGETTING + "missing Warning Sign")),
        ("starter-with-fence-first", (5, FEEDING + "expected one Example Introductions section first")),
        ("starter-with-no-heading", (1, "worked-example file has no dedicated example section")),
        ("starter-with-file-heading", (3, "Example of feeding a starter: expected a containing topic")),
        ("starter-with-two-records", (7, FEEDING + "expected exactly one introduction record")),
    ]
])
def test_standalone_opening_is_checked_without_a_caller(fixtures, key, reported):
    assert openings(fixtures, key, STARTER) == [reported]


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-worked-examples.md", "starter-nested-instead-of-specimen")
def test_nested_case_cannot_supply_another_cases_specimen(fixtures):
    assert [message for _, message in openings(fixtures, "starter-nested-instead-of-specimen", STARTER)] == [
        FEEDING + "expected a separate specimen after the introduction",
        "Starter § Example of feeding a starter § Example of forgetting the flour: examples must be sibling cases",
    ]

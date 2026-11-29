"""Checks of worked-example directories, independent case openings and point-of-use citations."""
import pytest

from audit_set import scope, spec_checks

LOAVES = "specs/methodology/loaves.md"
BREAD = {"methodology-index-of-loaves": "specs/methodology/index.md",
         "sourdough-starter-example": "specs/methodology/examples/bread/sourdough/starter.md"}


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
@pytest.mark.reads("audit-worked-examples.md", "methodology-index-of-loaves",
                  "loaves-naming-the-sourdough-examples", "loaves-naming-sourdough-and-rye-examples",
                  "loaves-naming-a-levain-example", "sourdough-starter-example", "rye-proving-example")
@pytest.mark.action("--check-scope")
@pytest.mark.passes
def test_examples_named_and_standing_pass(fixtures):
    placed = BREAD | {"loaves-naming-the-sourdough-examples": LOAVES}
    assert spec_checks.example_pointer_findings(scope(fixtures, placed)) == []


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
@pytest.mark.reads("audit-worked-examples.md", "methodology-index-of-loaves",
                  "loaves-naming-the-sourdough-examples", "loaves-naming-sourdough-and-rye-examples",
                  "loaves-naming-a-levain-example", "sourdough-starter-example", "rye-proving-example")
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("added, reported", [
    ({"loaves-naming-sourdough-and-rye-examples": LOAVES},
     [(LOAVES, 7, "a worked example's directory or file that does not exist: specs/methodology/examples/bread/rye")]),
    ({"loaves-naming-a-levain-example": LOAVES},
     [(LOAVES, 7, "a worked example's directory or file that does not exist: "
                  "specs/methodology/examples/bread/sourdough/levain.md")]),
    ({"loaves-naming-the-sourdough-examples": LOAVES, "rye-proving-example": "specs/methodology/examples/bread/rye/proving.md"},
     [("specs/methodology/examples/bread/rye", 0,
       "a topic of the worked examples no section of the canon names: specs/methodology/examples/bread/rye")]),
], ids=["folder-named-not-standing", "file-named-not-standing", "topic-unnamed"])
def test_an_example_named_and_not_standing_or_standing_and_not_named_is_reported(fixtures, added, reported):
    found = spec_checks.example_pointer_findings(scope(fixtures, BREAD | added))
    assert [(path, line, message) for _, path, line, message in found] == reported


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Citing a Worked Example § Script Checks [Name: example-citation-reaches-case]
# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-worked-examples.md",
                  "starter-fed",
                  "starter-two-feedings")
@pytest.mark.parametrize("key", [
    "starter-fed",
    "starter-two-feedings",
])
@pytest.mark.parametrize("path", ["specs/AGENTS.md", "specs/methodology/examples/bread/sourdough/starter.md"])
def test_introduced_case_stays_citable(fixtures, key, path):
    placed = {key: path}
    found = spec_checks.example_citation_findings(scope(fixtures, placed))
    assert found == []


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-worked-examples.md",
                  "starter-unintroduced-first-case",
                  "starter-unintroduced-correction",
                  "starter-late-introduction",
                  "starter-missing-consequence",
                  "starter-misclassified-warning",
                  "starter-unknown-purpose",
                  "starter-missing-expectation",
                  "starter-repeated-title")
@pytest.mark.parametrize("key, reason", [
    ("starter-unintroduced-first-case", "expected one Example Introductions section first"),
    ("starter-unintroduced-correction", "expected one Example Introductions section first"),
    ("starter-late-introduction", "expected one Example Introductions section first"),
    ("starter-missing-consequence", "missing Consequence"),
    ("starter-misclassified-warning", "Warning Sign belongs to an issue example"),
    ("starter-unknown-purpose", "unknown Purpose"),
    ("starter-missing-expectation", "missing Expected Behavior"),
    ("starter-repeated-title", "ambiguous example section"),
])
def test_faulty_case_opening_is_reported(fixtures, key, reason):
    placed = {key: "specs/AGENTS.md"}
    found = spec_checks.example_citation_findings(scope(fixtures, placed))
    openings = [message for rule, _, _, message in found if rule == spec_checks.EXAMPLE_OPENING]
    assert any(reason in message for message in openings)
    if key in {"starter-unintroduced-first-case", "starter-unintroduced-correction"}:
        assert all(message.startswith("Starter § Example of feeding a starter:") for message in openings)


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Citing a Worked Example § Script Checks [Name: example-citation-reaches-case]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-worked-examples.md",
                  "starter-citing-topic",
                  "starter-citing-file",
                  "starter-citing-specimen")
@pytest.mark.parametrize("key, reason", [
    ("starter-citing-topic", "example citation does not reach"),
    ("starter-citing-file", "example citation does not reach"),
    ("starter-citing-specimen", "example citation does not reach"),
])
def test_citation_misses_case(fixtures, key, reason):
    placed = {key: "specs/AGENTS.md"}
    found = spec_checks.example_citation_findings(scope(fixtures, placed))
    assert any(path == "specs/AGENTS.md" and reason in message for _, path, _, message in found)


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-worked-examples.md",
                  "starter-with-name",
                  "starter-with-purpose",
                  "starter-with-warning",
                  "starter-with-fence-first",
                  "starter-with-no-heading",
                  "starter-with-file-heading",
                  "starter-with-two-records")
@pytest.mark.parametrize("key, reason", [
    ("starter-with-name", "missing Name"),
    ("starter-with-purpose", "missing Purpose"),
    ("starter-with-warning", "missing Warning Sign"),
    ("starter-with-fence-first", "expected one Example Introductions section first"),
    ("starter-with-no-heading", "no dedicated example section"),
    ("starter-with-file-heading", "expected a containing topic"),
    ("starter-with-two-records", "expected exactly one introduction record"),
])
def test_standalone_opening_is_checked_without_a_caller(fixtures, key, reason):
    path = "specs/methodology/examples/bread/sourdough/starter.md"
    found = spec_checks.example_citation_findings(scope(fixtures, {key: path}))
    assert any(place == path and reason in message for _, place, _, message in found)


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-worked-examples.md", "starter-nested-instead-of-specimen")
def test_nested_case_cannot_supply_another_cases_specimen(fixtures):
    path = "specs/methodology/examples/bread/sourdough/starter.md"
    found = spec_checks.example_citation_findings(scope(fixtures, {"starter-nested-instead-of-specimen": path}))
    openings = [message for rule, _, _, message in found if rule == spec_checks.EXAMPLE_OPENING]
    assert openings == [
        "Starter § Example of feeding a starter: expected a separate specimen after the introduction",
        "Starter § Example of feeding a starter § Example of forgetting the flour: examples must be sibling cases",
    ]

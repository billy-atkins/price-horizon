"""The audit's check of literal text: a code span opens and closes with one backtick, but a keyed citation with backticks in its values,
which takes one more than the longest run in those values, and a fenced or indented code block is left aside."""
import re

import pytest

from audit_set import entry_script, project, spec_checks


# @canon-spec specs/methodology/spec-style/markdown.md § Literal Text
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-literal-text.md", "literal-text-in-single-backticks")
def test_literal_text_in_single_backticks_passes(fixtures):
    assert spec_checks.literal_text_findings("specs/bakery.md", fixtures["literal-text-in-single-backticks"]) == []


# @canon-spec specs/methodology/spec-style/markdown.md § Literal Text
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-literal-text.md", key))
    for key in ("literal-text-in-double-backticks", "literal-text-citation-in-double-backticks",
                "literal-citation-heading", "literal-citation-key-name", "literal-citation-heading-and-value",
                "literal-citation-excess-width")
])
def test_a_run_of_backticks_is_reported(fixtures, key):
    assert [(line, message) for _, line, message in spec_checks.literal_text_findings("specs/bakery.md", fixtures[key])] == [
        (5, "a run of backticks, where literal text opens and closes with one")]


# @canon-spec specs/methodology/spec-style/markdown.md § Literal Text
@pytest.mark.action("--check-scope")
@pytest.mark.reads("audit-whole-project.md", "project-specs-index")
@pytest.mark.parametrize("key, lines", [
    pytest.param(key, lines, marks=[way, pytest.mark.reads("audit-literal-text.md", key)])
    for key, lines, way in [
        ("literal-citation-wrapped-key-value", [], pytest.mark.passes),
        ("literal-citation-wrapped-excess-width", [3, 4], pytest.mark.reports),
        ("literal-citation-narrow-key-value", [3], pytest.mark.reports),
        ("literal-citation-narrow-heading", [3], pytest.mark.reports),
    ]
])
def test_citation_delimiters_through_scope(fixtures, work, key, lines, capsys):
    root = project(work, fixtures, {"project-specs-index": "specs/index.md", key: "specs/moorings.md"})
    entry_script().main(["audit-specs", "--check-scope", "--root", str(root)])
    output = capsys.readouterr().out
    found = re.findall(r"  specs/moorings.md:(\d+)\n    a run of backticks", output)
    assert list(map(int, found)) == lines

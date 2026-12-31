"""The audit's check of the scope's tree: it draws each file and folder at the top of the methodology, each folder
alone, every path it draws stands in the project, and it draws nothing the methodology's index leaves out."""
import pytest

from audit_set import messages, scope, spec_checks

SCOPE_FILE = "specs/methodology/scope/what-spec-of-record-governs.md"
pytestmark = [pytest.mark.reads("audit-scope-tree.md", "index-of-a-bakery-methodology")]
BAKERY = {"index-of-a-bakery-methodology": "specs/methodology/index.md", "bakery-loaves": "specs/methodology/loaves.md"}


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-scope-tree.md", "bakery-loaves", "bakery-scope-drawn-whole")
def test_a_tree_drawing_the_methodology_as_it_stands_passes(fixtures):
    placed = dict(BAKERY, **{"bakery-scope-drawn-whole": SCOPE_FILE})
    assert spec_checks.scope_tree_findings(scope(fixtures, placed)) == []


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("tree, left_out, message", [
    pytest.param("bakery-scope-drawn-whole", "bakery-loaves", "the tree names specs/methodology/loaves.md, which does not exist",
        marks=pytest.mark.reads("audit-scope-tree.md", "bakery-scope-drawn-whole")),
    pytest.param("bakery-scope-drawn-without-loaves", None, "the tree does not name specs/methodology/loaves.md",
        marks=pytest.mark.reads("audit-scope-tree.md", "bakery-loaves", "bakery-scope-drawn-without-loaves")),
    pytest.param("bakery-scope-drawn-into-its-folder", None,
     "the tree draws specs/methodology/scope/what-spec-of-record-governs.md, inside a methodology folder its own index.md lists",
         marks=pytest.mark.reads("audit-scope-tree.md", "bakery-loaves", "bakery-scope-drawn-into-its-folder")),
    pytest.param("bakery-scope-with-no-tree", None, "the scope's tree is missing", marks=pytest.mark.reads("audit-scope-tree.md",
        "bakery-loaves", "bakery-scope-with-no-tree")),
])
def test_a_tree_out_of_step_with_the_methodology_is_reported(fixtures, tree, left_out, message):
    placed = {k: p for k, p in dict(BAKERY, **{tree: SCOPE_FILE}).items() if k != left_out}
    assert messages(spec_checks.scope_tree_findings(scope(fixtures, placed))) == [message]

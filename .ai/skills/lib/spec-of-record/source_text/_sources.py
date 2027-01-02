"""Sources for spec text."""

from pathlib import Path
from . import _trees as spec_trees
import reading


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
# the folder of the skills' tests, the one folder of their fixture files, and the section holding a file's fixtures
TESTS = "tests/spec-of-record"
FIXTURES, FIXTURES_SECTION = TESTS + "/fixtures", "Test Fixtures"
OPERATIVE, FIXTURE = "operative", "fixture"  # the two kinds of durable file


def durable_kind(path):
    """-> the kind of durable file a path from the root is: a fixture file where it stands under the tests'
    fixtures folder, whatever it holds, and an operative file anywhere else."""
    return FIXTURE if path == FIXTURES or path.startswith(FIXTURES + "/") else OPERATIVE


def own_files():
    """-> the files whose canon each form is read from: those the skills' shared code stands in, the folder holding
    its lib folder, whatever folder the script is run in and whatever root it is given; for the shared code as a
    commit held it, read from that commit, the commit's own tree. A script standing in a copy of the project's
    files reads the copy's canon."""
    commit, sep, _ = __file__.partition(":.ai/skills/lib/")
    if sep:
        if commit not in own_files.trees:
            own_files.trees[commit] = spec_trees.CommitTree(Path.cwd(), commit)
        return own_files.trees[commit]
    return Path(__file__).resolve().parents[5]
own_files.trees = {}

# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
# the project's root instructions, and the title of the one section Spec of Record adds to them
ROOT_INSTRUCTIONS, ADDED_SECTION = "AGENTS.md", "Spec of Record"


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
def lines_reached(path, text):
    """-> the 1-based lines of a file the methodology's rules reach: of the project's root instructions, the section Spec
    of Record adds, with the sections beneath it, and none where the file holds no such section; of any other file,
    every line."""
    if path != ROOT_INSTRUCTIONS:
        return range(1, text.count("\n") + 2)
    added = next((heading for lineage, heading in reading.sections(text).items() if lineage[-1:] == (ADDED_SECTION,)), None)
    return range(added.line, added.subtree_ends) if added else range(0)

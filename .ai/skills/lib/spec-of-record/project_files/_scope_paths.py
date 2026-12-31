"""Scope paths for spec text."""

import project_scope
import source_text
from . import _scope_tree as spec_scope_tree


def canon_files(root):
    """-> each file of the canon by its path from the root, in the paths' order: each file of `canon-specs`, the
    tests' fixture files among them, and the overviews of `specs` above it, as the tree of scopes places them."""
    tree = scope_tree(root)
    return sorted(p for p in tree.walk(tree.paths(source_text.SPECS))
                  if source_text.CANON_SPECS in tree.scopes_of(p) or tree.scope_naming(p) == source_text.SPECS)


def scope_paths(root, kind=source_text.OPERATIVE):
    """The places in scope holding durable files of a kind, as the tree of scopes names them. The operative files: the
    paths every scope names but `code`, whose files the stack's code roots give, and `working-files`, no path lying
    under another, the tests' folder among them, whose fixtures folder a caller walking it leaves out by
    `durable_kind`. The fixture files: the fixtures folder alone."""
    if kind == source_text.FIXTURE:
        return [source_text.FIXTURES]
    tree = scope_tree(root)
    return tree.top_paths([s for s in tree.names if s not in (source_text.CODE, source_text.WORKING_FILES)])


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def scope_tree(root):
    """Reads the Scopes records and the table placing a file that serves several sub-scopes from the canon beside
    the script, and from the project at root its registered skills, its code roots and each test set's
    conftest and its tests' reads markers. Returns a ScopeTree. Every script placing a file in a scope or a
    sub-scope asks this tree, and none holds a scope's path."""
    return spec_scope_tree.ScopeTree(root, project_scope.canon_scope_home())

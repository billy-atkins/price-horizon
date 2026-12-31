"""List the files for a search or a check over a given revision."""

import project_files
import project_scope
import source_text
import languages


def under(base, root):
    """Searchable paths below a directory of a checkout or commit, leaving out interpreter caches."""
    for _, path in project_scope.files_under(base, root, ("**/__pycache__",)):
        if not path.endswith((".pyc", ".pyo")):
            yield path


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
def listed(tree, root, kind=source_text.OPERATIVE, *, explore=False):
    """-> [path from the root] of every durable file of a kind a tree holds, the files as they stand or a commit's:
    read from the paths the tree of scopes gives that kind, and, for the operative files, from the stack's code roots
    less the paths it excludes. Where the specs name no code root and `explore` is given, the project's source files are
    listed in their place. `source_text.durable_kind` classifies each path so the two listings stay disjoint."""
    out = set()
    for place in project_files.scope_paths(tree, kind):
        base = tree / place
        if base.is_file():
            out.add(place)
        elif base.is_dir():
            out.update(under(base, root))
    stack = project_scope.code_roots(tree) if kind == source_text.OPERATIVE else None
    if stack:
        out.update(rel for _, rel in project_scope.stack_files(tree, *stack) if "__pycache__" not in rel.split("/"))
    elif explore and kind == source_text.OPERATIVE:
        out.update(languages.project_paths(tree))
    return sorted(rel for rel in out if source_text.durable_kind(rel) == kind)


# Candidate searches for the reading methods, over the supplied revision.

def candidate_tree(root, paths=None):
    """Read one operative search target for the candidate queries, retaining the caller's revision."""
    tree = project_files.FileTree({path: (root / path).read_bytes() for path in listed(root, root)
                                   if paths is None or path in paths or path.endswith("/index.md")})
    if isinstance(root, source_text.CommitTree) and root.repo is not None:
        tree.repo, tree.commit = root.repo, root.commit
    return tree

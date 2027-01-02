"""Scope tree for spec text."""

import reading
import modeling
import project_scope
import source_text
import re
import library_inputs


class ScopeTree:
    """The tree of scopes as its home names it, for the project at a root: each scope with its parent, the paths it
    names, and the sub-scopes a file lies in, a served file's by the table placing it. A path is a path from the root,
    a directory's written with or without its closing slash."""

    def __init__(self, root, home):
        self.root = root
        scopes, self.serving, problems = home
        self.problems = list(problems)
        self.names = [s for s, _, _ in scopes]
        self.parent = {s: p for s, p, _ in scopes}
        self.named, self.excluded = {}, {}
        for scope, _, items in scopes:
            paths, homes = project_scope.named_by(items)
            if scope == source_text.SKILLS and isinstance(root, source_text.CommitTree) and root.repo is not None:
                prefix = project_scope.library_at(root)
                paths = [p for p in paths if p not in (library_inputs.SHARED_CODE, library_inputs.LEGACY_CODE)]
                if prefix:
                    paths.append(prefix)
            excluded = []
            for h in homes:
                found = self._home_paths(h)
                if found is None:
                    self.problems.append("the scope %s names %s, a home the script does not read" % (scope, h))
                    continue
                paths += found[0]
                excluded += found[1]
            self.named[scope], self.excluded[scope] = paths, excluded
        self._sets = None

    def _home_paths(self, home):
        """-> ([path], [excluded path]) a home a Named By item names stands for, or None for a home not read here."""
        path = reading.titles(home)[0].strip()
        if path == project_scope.REGISTRY:
            return [".ai/skills/%s/" % n for n in project_scope.registry(self.root)[0]], []
        if path.endswith("technical-stack.md"):
            roots, excluded = project_scope.code_roots(self.root) or ([], [])
            return [r.rstrip("/") + "/" for r in roots], [x.rstrip("/") for x in excluded]
        if path == project_scope.WORKING_FILES_HOME and reading.leaf(home) == project_scope.WORKING_FILES_SECTION:
            return list(project_scope.WORKING_FILE_PATHS), []
        return None

    def children(self, scope):
        return [s for s in self.names if self.parent.get(s) == scope]

    def is_leaf(self, scope):
        return scope in self.parent and not self.children(scope)

    def leaves(self):
        """-> the tree's leaves, the sub-scopes, in the records' order."""
        return [s for s in self.names if self.is_leaf(s)]

    def above(self, scope):
        """-> scope, then each scope above it up to the root."""
        out = []
        while scope is not None and scope not in out:
            out.append(scope)
            scope = self.parent.get(scope)
        return out

    def beneath(self, scope):
        """-> scope and each scope beneath it."""
        return [s for s in self.names if scope in self.above(s)]

    @staticmethod
    def _names_path(named, path):
        path = path.rstrip("/")
        return path == named.rstrip("/") or (named.endswith("/") and path.startswith(named))

    def excluded_from_code(self, path):
        """A stack pattern applies beneath the declared roots alone, including in a whole-project walk."""
        return (any(self._names_path(p, path) for p in self.named.get(source_text.CODE, ()))
                and project_scope.excluded_path(path, self.excluded.get(source_text.CODE, ())))

    def scope_naming(self, path):
        """-> the scope whose Named By names path, the one naming it most closely where a directory one scope names holds
        a path another names; None for a file no scope names."""
        best = None
        for scope in self.names:
            if project_scope.excluded_path(path, self.excluded.get(scope, ())):
                continue
            for named in self.named.get(scope, ()):
                if self._names_path(named, path) and (best is None or len(named.rstrip("/")) > best[0]):
                    best = (len(named.rstrip("/")), scope)
        return best[1] if best else None

    def scopes_of(self, path):
        """The scopes path lies in, nearest first: the scope naming it, then each scope above that one up to
        the root; none where no scope names it, a file outside the scope."""
        scope = self.scope_naming(path)
        return self.above(scope) if scope else []

    def is_working_file(self, path):
        return self.scope_naming(path.removeprefix("./")) == source_text.WORKING_FILES

    def paths(self, scope):
        """-> each path a scope and the scopes beneath it name."""
        return [p for s in self.beneath(scope) for p in self.named.get(s, ())]

    def top_paths(self, scopes):
        """-> the paths the scopes given name, none lying under a directory another names, without a closing slash."""
        paths = sorted({p.rstrip("/") for s in scopes for p in self.named.get(s, ())})
        return [p for p in paths if not any(o != p and p.startswith(o + "/") for o in paths)]

    def walk(self, paths):
        """List the declared paths without entering an excluded directory or a cache."""
        out = set()
        for p in {p.rstrip("/") for p in paths}:
            if self.excluded_from_code(p):
                continue
            base = self.root / p
            if base.is_file():
                out.add(p)
            elif base.is_dir():
                out.update(rel for _, rel in project_scope.files_under(base, self.root, ("**/__pycache__",), self.excluded_from_code))
        return sorted(out)

    def test_sets(self):
        """-> [{folder, files, reads}] for each set of tests standing under the tests' scripts folder at the root: the
        files its conftest names, and the fixture files its tests' reads markers name, read from their text and never
        run."""
        if self._sets is None:
            import ast
            self._sets, folder = [], self.root / project_scope.TEST_SETS
            for held in sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []:
                declares = held / project_scope.TEST_DECLARES
                if not declares.is_file():
                    continue
                files, reads = [], set()
                try:
                    for node in ast.parse(declares.read_text(encoding="utf-8")).body:
                        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) in project_scope.SET_FILE_NAMES:
                            value = ast.literal_eval(node.value)
                            files += [p for p in value if isinstance(p, str)] if isinstance(value, (tuple, list)) else []
                except (SyntaxError, ValueError):
                    pass
                for test in held.rglob("test_*.py"):
                    try:
                        reads |= {source_text.FIXTURES + "/" + f for f in reads_markers(test.read_text(encoding="utf-8"))}
                    except (SyntaxError, ValueError, UnicodeDecodeError):
                        continue
                self._sets.append({"folder": held.relative_to(self.root).as_posix(), "files": files, "reads": reads})
        return self._sets

    def set_sub_scopes(self, one):
        """-> the sub-scopes holding a file a test set's conftest names, each placed by the leaf naming it, or for a run
        where a scope above the leaves names it; a file of the tests it names adding none."""
        out = []
        for p in one["files"]:
            scope = self.scope_naming(p)
            found = [scope] if scope and self.is_leaf(scope) else [] if scope is None or source_text.CANON_SPECS in self.above(scope) \
                else self.sub_scopes_of(p)
            out += [s for s in found if s not in out]
        return out

    def tests_sub_scopes(self):
        """-> the sub-scopes any set of tests lies in, those the tests' files and their fixture files lie in for a run."""
        return self._ordered([s for one in self.test_sets() for s in self.set_sub_scopes(one)])

    def _ordered(self, found):
        return [s for s in self.leaves() if s in found]

    def serving_kind(self, path):
        """-> the kind of file a file a scope above the leaves names is, for the table placing it."""
        if source_text.CANON_SPECS not in self.scopes_of(path):
            return project_scope.OVERVIEW
        path = path.rstrip("/")
        if any(path.startswith(one["folder"] + "/") for one in self.test_sets()):
            return project_scope.TEST_SET_FILE
        if source_text.durable_kind(path) == source_text.FIXTURE and any(path in one["reads"] for one in self.test_sets()):
            return project_scope.FIXTURE_FILE
        return project_scope.TESTS_FILE

    def served(self, path, design_scope=None):
        """-> the sub-scopes the table places a file a scope above the leaves names in, for a design's change where
        design_scope is given and for a run where it is None."""
        if self.serving is None:
            return []
        values, rows, conditions, outcome = self.serving
        kind = self.serving_kind(path)
        given = {project_scope.THE_FILE: kind, project_scope.READ_FOR: project_scope.A_RUN if design_scope is None else project_scope.DESIGNS_CHANGE, project_scope.DESIGN_SCOPE: design_scope}
        try:
            cell = modeling.evaluate(values, rows, conditions, [outcome], {c: given.get(c) for c in conditions},
                                      absent=frozenset(c for c in conditions if given.get(c) is None))[outcome]
        except (modeling.Undecided, modeling.Overlapping, KeyError):
            self.problems.append("the table placing a served file decides no one outcome for %s, %s" % (kind, given[project_scope.READ_FOR]))
            return []
        spans = re.findall(r"`([^`]+)`", cell)
        if spans and all(s in self.parent for s in spans) and not re.sub(r"`[^`]+`|,|\band\b|\s", "", cell):
            return self._ordered(spans)
        sets = self.test_sets()
        if "conftest.py" in spans:
            found = [s for one in sets if path.startswith(one["folder"] + "/") for s in self.set_sub_scopes(one)]
        elif "read it" in cell:
            found = [s for one in sets if path in one["reads"] for s in self.set_sub_scopes(one)]
        elif "any set" in cell:
            found = [s for one in sets for s in self.set_sub_scopes(one)]
        else:
            self.problems.append("the table placing a served file gives an outcome the script does not read: " + cell)
            return []
        return self._ordered(found)

    def sub_scopes_of(self, path, design_scope=None):
        """The sub-scopes path lies in: the leaf it lies in where a leaf names it, `other` for a design's
        change of a file no scope names, and otherwise the sub-scopes the serving table gives it, for a design's
        change where design_scope is given and for a run where it is None; a test set's file and a fixture file by
        the test sets' conftest names and their tests' reads markers."""
        scope = self.scope_naming(path)
        if scope is None:
            return [] if design_scope is None else [source_text.OTHER]
        if self.is_leaf(scope):
            return [scope]
        return self.served(path, design_scope)

    def read_by(self, path):
        """-> the scopes whose readers read path: a fixture file's readers name the fixture files alone; any other file's
        name a scope it lies in, or a scope a sub-scope the serving table places it in for a run lies in."""
        if source_text.durable_kind(path.rstrip("/")) == source_text.FIXTURE:
            return {source_text.FIXTURE_FILES}
        out = set(self.scopes_of(path))
        scope = self.scope_naming(path)
        if scope and not self.is_leaf(scope):
            for s in self.served(path):
                out.update(self.above(s))
        return out


def reads_markers(text):
    """-> the fixture files a file of tests' reads markers name, each the marker's first argument, a string written
    out or a name the file binds to one at its top level, read from its text and never run."""
    import ast
    tree = ast.parse(text)
    bound = {t.id: n.value.value for n in tree.body if isinstance(n, ast.Assign) for t in n.targets
             if isinstance(t, ast.Name) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)}
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == project_scope.READS_MARKER and node.args:
            first = node.args[0]
            value = first.value if isinstance(first, ast.Constant) else bound.get(first.id) if isinstance(first, ast.Name) else None
            if isinstance(value, str):
                out.add(value)
    return out


# @canon-spec: specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def indexed(root, folder="specs"):
    """The files the index tables name, walked from `folder`'s index down -> [path]: each index, then each file
    its rows name in their order, a row naming a subdirectory, its name ending `/`, walked in turn. A row naming what is
    not there is the index check's to report, which alone walks the filesystem."""
    idx = root / folder / "index.md"
    if not idx.is_file():
        return []
    out = [idx]
    for name in re.findall(r'^\|\s*`([^`]+)`', source_text.read(idx), re.M):
        if name.endswith("/"):
            out += indexed(root, f"{folder}/{name.rstrip('/')}")
        elif (root / folder / name).is_file():
            out.append(root / folder / name)
    return out

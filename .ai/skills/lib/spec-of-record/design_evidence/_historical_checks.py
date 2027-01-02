"""Historical checks for design documents."""

import library_inputs
import constructs
from . import _earlier as design_earlier
from . import _workspace as design_workspace
from . import _workstack as design_workstack
from pathlib import Path
import spec_text
import json
import subprocess
import sys


def check_constructs(value):
    """--check-constructs: the construct checks of one spec, read as the audit reads them, with the places it lists for
    a reader. A design's Drafts are checked by --check-design; -> 0, 1 where a finding is reported, 2 for a path that
    is no file in scope, a design among them."""
    root, target = design_workspace.repo_root(), Path(value).resolve()
    try:
        rel = target.relative_to(root).as_posix()
    except ValueError:
        rel = None
    if not target.is_file() or rel is None:
        sys.stderr.write("no file in the repository: %s\n" % value)
        return 2
    text_of = spec_text.spec_texts(root)
    if rel not in text_of:
        sys.stderr.write("no file in scope; a design's Drafts are checked by --check-design: %s\n" % value)
        return 2
    print("== check-constructs " + rel)
    found, _, cands = constructs.run_checks(text_of)
    findings = [(rule, line, msg) for rule, path, line, msg in found if path == rel]
    candidates = [(line, name, context) for path, line, name, context in cands if path == rel]
    for rule, line, msg in sorted(findings, key=lambda f: f[1]):
        print("%s:%d  %s\n  %s" % (rel, line, rule, msg))
    for line, name, context in candidates:
        print("candidate %s:%d  [%s]\n  %s" % (rel, line, name, context))
    print("%d finding%s, %d candidate%s\n" % (len(findings), "" if len(findings) == 1 else "s", len(candidates),
                                              "" if len(candidates) == 1 else "s"))
    return 1 if findings else 0

# the shared modules --check-work runs, the specs' and the code's script checks and candidate lists
WORK_MODULES = ("spec_checks", "code_checks")

# Runs the shared checks over one tree in a process of their own, so no state a module keeps reaches the other tree's
# run, and prints them as JSON. The tree is the working tree, a commit read through git in memory or the copy kept as a
# design first applied, read into memory from its folders. The checks are the tree's own, or those beside this file where
# it holds none of WORK_MODULES. It writes no file.
WORK_RUN = r'''
import importlib.abc, importlib.util, json, subprocess, sys
sys.dont_write_bytecode = True
repo, commit, lib, kept_revision, *folders = sys.argv[1:]
if lib.startswith("commit:"):
    prefix = lib[len("commit:"):]
    listed = subprocess.run(["git", "ls-tree", "-r", "-z", commit, "--", prefix], cwd=repo,
                            capture_output=True, check=True).stdout
    sources = {}
    for row in listed.split(b"\0"):
        if not row:
            continue
        info, path = row.split(b"\t", 1)
        if not path.endswith(b".py"):
            continue
        path = path.decode("utf-8")
        relative = path[len(prefix):-3]
        package = relative.endswith("/__init__")
        name = relative.removesuffix("/__init__").replace("/", ".")
        sources[name] = info.split()[2].decode(), path, package

    class Commit(importlib.abc.MetaPathFinder, importlib.abc.Loader):
        def find_spec(self, name, path, target=None):
            if name in sources:
                return importlib.util.spec_from_loader(name, self, is_package=sources[name][2])

        def create_module(self, spec):
            return None

        def exec_module(self, module):
            blob, path, _ = sources[module.__name__]
            source = subprocess.run(["git", "cat-file", "blob", blob], cwd=repo,
                                    capture_output=True, check=True).stdout
            module.__file__ = commit + ":" + path
            exec(compile(source, module.__file__, "exec"), module.__dict__)
    sys.meta_path.insert(0, Commit())
else:
    sys.path.insert(0, lib)
from pathlib import Path, PurePosixPath
import code_checks, spec_checks, spec_text
if folders:
    tree = spec_text.FileTree({f.relative_to(folder).as_posix(): f.read_bytes()
                               for folder in map(Path, folders) for f in folder.rglob("*")
                               if f.is_file() and f.name != kept_revision})
else:
    tree = Path(repo) if commit == "-" else spec_text.CommitTree(repo, commit)
groups = [(h, [list(c) for c in rows]) for h, rows, _ in spec_checks.candidate_groups(tree)]
json.dump({"findings": [list(f) for f in spec_checks.check(tree)],
           "code": [[code_checks.rule_of(f)] + list(f) for f in code_checks.check_annotations(tree)],
           "candidates": groups,
           "code_candidates": [list(c) for c in code_checks.list_candidates(tree)]}, sys.stdout)
'''


def checks_over(root, commit, folder=None):
    """-> the shared checks' findings, candidates and code candidates over the working tree, commit and folder None, or
    over a commit or the folder of a kept copy, each tree by the checks as they stood in it: the working tree by the
    modules the files the script is run in hold, and a commit or a copy by its own, or, where any holds none of the
    modules, by the ones beside this file."""
    shared = library_inputs.SHARED_CODE
    lib = Path(root) / shared
    if not all((lib / m / "__init__.py").is_file() or (lib / (m + ".py")).is_file() for m in WORK_MODULES):
        lib = Path(__file__).resolve().parents[1]
    if commit:
        prior = spec_text.CommitTree(root, commit)
        prefix = spec_text.library_at(prior)
        if prefix and all((prior / prefix / m / "__init__.py").is_file() or (prior / prefix / (m + ".py")).is_file()
                          for m in (*WORK_MODULES, "spec_text")):
            lib = "commit:" + prefix
    elif folder and all((folder / shared / m / "__init__.py").is_file() or (folder / shared / (m + ".py")).is_file()
                        for m in (*WORK_MODULES, "spec_text")):
        lib = folder / shared
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, the same checks run over the copy, by the scripts it holds
    folders = map(str, design_earlier.copy_folders(folder)) if folder else ()
    run = subprocess.run([sys.executable, "-c", WORK_RUN, str(root), commit or "-", str(lib), design_earlier.KEPT_REVISION, *folders],
                         capture_output=True, cwd=root, **spec_text.background_worker())
    if run.returncode:
        raise RuntimeError("the checks over %s failed:\n%s" % (folder or commit or "the working tree",
                                                                run.stderr.decode("utf-8", "replace")))
    return json.loads(run.stdout.decode("utf-8"))


def work_changes(root, earlier):
    """-> ({path: the lines the change added or changed, a deletion marking the line it stands before},
    {path: the lines the diff added alone}) for each file changed against the earlier files, a new one among them,
    the working files aside."""
    paths = {path for _, path in earlier.changes()}
    out, added = {}, {}
    for path in sorted(paths):
        if design_workstack.is_working_file(path) or not (root / path).is_file():
            continue
        out[path], added[path] = earlier.lines(path)
    return out, added

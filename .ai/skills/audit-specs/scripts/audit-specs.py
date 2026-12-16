#!/usr/bin/env python3
"""Checks the project against the rules that govern it, mechanically.

Every check enforces one stated rule and names it, so a failure points at the rule
rather than only at a line. Nothing here needs judgment, since a script never
decides one. `--check-scope` runs the checks, and
`--list-candidates` lists places for a reading audit to look, printed apart from any
finding and never affecting the exit status.

Standard library and the code the skills share in .ai/skills/lib/ only: every check and candidate list it runs, one
copy of each; the checks of a block of fields and of a blank line it runs over a file it is given; the reading of a
spec's text; and the tree of scopes, which places each file in the sub-scopes a run is given. See the skill's own file.
"""

import argparse
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
# the shared code, found from the script's own place, so the script runs the same from any working directory and
# under an interpreter that leaves the script's directory off the import path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
import design_documents  # noqa: E402
import layout  # noqa: E402
import spec_checks  # noqa: E402
from record_types import block_findings  # noqa: E402
from spec_text import md_files, read, run_sub_scopes, scope_tree  # noqa: E402


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def in_sub_scopes(root, given):
    """-> a test of a path: whether it lies in one of the sub-scopes a run is given, as the tree of scopes places it for
    a run, the tree read once."""
    tree = scope_tree(root)
    return lambda path: any(s in tree.sub_scopes_of(path) for s in given)


def check_layout(args, root, keep, files):
    """The layout check and the reader's checks of a block, over the given Markdown files alone -> the exit status."""
    table, problems = layout.rules()
    # the table's own problems, gathered in a list of the action's own, so no finding enters the rules read once
    found = list(problems)
    for value in files:
        path = Path(value)
        if not path.is_file():
            raise SystemExit(f"audit-specs.py: error: --check-layout names no file: {value}")
        body = read(path)
        rel = path.resolve().relative_to(root).as_posix() if path.resolve().is_relative_to(root) else value
        found += [(rule, rel, line, msg) for rule, line, msg in layout.findings(body, table) + block_findings(body)]
    for rule, path, line, msg in sorted(found):
        print(f"{path}:{line}  {rule}\n  {msg}")
    n = len(found)
    print(f"\n{n} finding{'' if n == 1 else 's'} over {len(files)} file{'' if len(files) == 1 else 's'}")
    return 1 if n else 0


def check_scope(args, root, keep, _):
    """Every check of the scope, each finding under its rule, then the warnings apart -> the exit status."""
    warned = []
    found = [f for f in spec_checks.check(root, warned) if keep(f[1])]
    warned = [w for w in warned if keep(w[1])]
    files = [f for f in md_files(root) if keep(f.relative_to(root).as_posix())]
    by_rule = {}
    for rule, path, line, msg in found:
        by_rule.setdefault(rule, []).append((path, line, msg))
    for rule in sorted(by_rule):
        print(f"\n{rule}")
        for path, line, msg in sorted(by_rule[rule]):
            where = f"{path}:{line}" if line else path
            print(f"  {where}\n    {msg}")
    n = len(found)
    print(f"\n{n} finding{'' if n == 1 else 's'} across {len(files)} files")
    if warned:
        # a warning is what the specs record as the system's gap: listed on every run, and never a finding
        print(f"\nWarnings, {len(warned)} rule{'' if len(warned) == 1 else 's'} the specs record as kept by nothing; listed, not findings")
        for rule, path, line, msg in sorted(warned):
            print(f"  {path}:{line}\n    {msg}")
    return 1 if n else 0


def list_candidates(args, root, keep, _):
    """The places for the reading audits to look, apart from any finding -> 0, since a candidate is never one."""
    for heading, listed, counted in spec_checks.candidate_groups(root):
        listed = [c for c in listed if keep(c[0])]
        if not counted or args.detail:
            print(f"\n{heading}")
            for path, line, name, context in listed:
                print(f"  {path}:{line}  [{name}]\n    {context}")
            continue
        print(f"\n{heading}; counts for each file, --detail listing each")
        counts = {}
        for path, _, name, _ in listed:
            group = name.split(":")[0]
            counts.setdefault(path, {}).setdefault(group, 0)
            counts[path][group] += 1
        for path in sorted(counts):
            print(f"  {path}: {sum(counts[path].values())}  " + "; ".join(f"{k} {v}" for k, v in sorted(counts[path].items())))
    return 0


def prepare_assignment(args, root, keep, report):
    """Create the assignment beside its report: a targeted run's, reading the change since the revision --base gives,
    or, without it, a full audit's for the selected sub-scopes."""
    return design_documents.prepare_audit_assignment(root, args.sub_scope or run_sub_scopes(), report,
                                                     base=args.base)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def check_report(args, root, keep, report):
    """Report gaps in the writer's saved evidence before handoff."""
    problems = design_documents.audit_report_gaps(root, Path(report).resolve(), args.sub_scope or run_sub_scopes())
    for problem in problems:
        print(problem)
    return int(bool(problems))


FLAGS = (
    ("--prepare-assignment", "REPORT", prepare_assignment,
     "write the independent assignment beside REPORT: given --base, a targeted run's, reading the change since it; otherwise a full audit's for the selected sub-scopes"),
    ("--check-report", "REPORT", check_report,
     "compare the saved audit report with its independent assignment: a targeted run's, its base held in it, or a full audit's for the selected sub-scopes"),
    ("--check-scope", None, check_scope,
     "check the files Spec of Record governs against every rule the files alone decide, each finding named for "
     "the rule it breaks; exits 1 on any finding"),
    ("--list-candidates", None, list_candidates,
     "list places for the reading audits to look, printed apart from any finding, and never itself a finding"),
    ("--check-layout", "FILE", check_layout,
     "run the layout check and the reader's checks of a block over the given Markdown files alone, as the "
     "Working-file form audit runs them over the follow-ups; exits 1 on any finding"),
)


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    parser = argparse.ArgumentParser(prog="audit-specs.py", description=__doc__.split("\n\n")[0], allow_abbrev=False)
    for flag, metavar, _, help_text in FLAGS:
        if metavar == "REPORT":
            parser.add_argument(flag, metavar=metavar, help=help_text)
        elif metavar:
            parser.add_argument(flag, nargs="+", metavar=metavar, help=help_text)
        else:
            parser.add_argument(flag, action="store_true", help=help_text)
    parser.add_argument("--detail", action="store_true",
                        help="with --list-candidates, list every word and construction Clear Prose has a reader test, "
                             "rather than their count for each file")
    parser.add_argument("--sub-scope", nargs="+", choices=run_sub_scopes(),
                        help="select the sub-scopes for a full audit's assignment, findings, warnings or candidates, a targeted run's "
                             "assignment taking none; "
                             "default: every sub-scope. The mechanical checks examine the full scope.")
    parser.add_argument("--base", metavar="REVISION",
                        help="with --prepare-assignment, a targeted run's assignment, reading the change since REVISION: "
                             "the Revision the design's last targeted run read, or the last commit for its first run")
    parser.add_argument("--root", metavar="DIR", default=".",
                        help="the project root the scope is read from; the current directory unless given")
    args = parser.parse_args(argv[1:])
    chosen = [(run, getattr(args, flag[2:].replace("-", "_"))) for flag, _, run, _ in FLAGS]
    chosen = [(run, value) for run, value in chosen if value]
    if not chosen:
        parser.print_usage(sys.stderr)
        return 2
    root = Path(args.root).resolve()
    if not (root / "specs").is_dir():
        parser.error(f"--root {args.root} holds no specs/ directory")
    # a test of a path, true of every path where no sub-scope is given
    if args.sub_scope:
        keep = in_sub_scopes(root, args.sub_scope)
    else:
        keep = lambda path: True  # noqa: E731
    return max(run(args, root, keep, value) for run, value in chosen)


if __name__ == "__main__":
    sys.exit(main(sys.argv))

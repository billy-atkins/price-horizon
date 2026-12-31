#!/usr/bin/env python3
"""Does what the files alone decide of an audit of the specs.

`--check-scope` runs the checks, each enforcing one stated rule and naming it, so a failure points at the rule.
`--list-candidates` lists places for a reading audit to look, printed apart from any finding and never affecting the
exit status. `--pack-shares` lists a run's judgments and packs those owed an answer into shares for the
readers. `--join-answers` takes in what the readers wrote, keeps the answers that pass its check, and packs the next
pass or writes the report. `--show-share` prints what a share gives its reader to read, a piece at a time.
`--write-checks-view` writes the skill's view of its checks from the tables that are its
sources. No action answers what a reader answers, since a script decides nothing that needs reasoning.

Standard library and the code the skills share in .ai/skills/lib/spec-of-record/ only: every check and candidate list it runs, one
copy of each; the run of an audit by readers; the reading of a spec's text; and the tree of scopes, which places each
file in the sub-scopes a run is given. See the skill's own file.
"""

import argparse
import hashlib
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
# the shared code, found from the script's own place, so the script runs the same from any working directory and
# under an interpreter that leaves the script's directory off the import path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib" / "spec-of-record"))
import library_inputs  # noqa: E402
import audit_run  # noqa: E402
import record_types  # noqa: E402
from design_evidence import AUTHORING_HOME  # noqa: E402
import spec_checks  # noqa: E402
from spec_text import canon_texts, skill_dirs, md_files, run_sub_scopes, scope_tree  # noqa: E402


# @canon-spec: specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def in_sub_scopes(root, given):
    """-> a test of a path: whether it lies in one of the sub-scopes a run is given, as the tree of scopes places it for
    a run, the tree read once."""
    tree = scope_tree(root)
    return lambda path: any(s in tree.sub_scopes_of(path) for s in given)


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def script_line_threshold():
    """Read the advisory threshold from the canon beside the script."""
    tables = record_types.basic_tables(canon_texts().get(AUTHORING_HOME, ""))
    values = []
    for table in tables.get("Authoring a Skill", ()):
        if table["key"] != ["Report"] or "Physical Lines" not in table["header"]:
            continue
        for _, cells in table["rows"]:
            row = dict(zip(table["header"], cells))
            if row.get("Report") == "Long scripts":
                values.append(row.get("Physical Lines", ""))
    if len(values) != 1 or not values[0].isdecimal() or int(values[0]) < 1:
        raise ValueError(f"{AUTHORING_HOME} requires one Long scripts row with a positive integer in Physical Lines")
    return int(values[0])


def oversized_scripts(root, keep, threshold):
    """Count physical lines of the selected skills and shared code for information only."""
    for name in sorted(set(skill_dirs(root))):
        folder = root / ".ai/skills" / name
        if name != library_inputs.DIRECTORY:
            folder /= "scripts"
        for script in sorted(folder.rglob("*.py")):
            path = script.relative_to(root).as_posix()
            if script.is_file() and keep(path):
                with script.open("rb") as source:
                    lines = sum(1 for _ in source)
                if lines > threshold:
                    yield path, lines


def check_scope(args, root, keep, _):
    """Every check of the scope, each finding under its rule, then the warnings apart -> the exit status."""
    try:
        threshold = script_line_threshold()
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    warned = []
    every = audit_run.prepass(root, warned) + audit_run.view_findings(root)
    found = [f for f in every if keep(f[1])]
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
    if len(every) > n:
        # a check whose rules are missing is reported at their home, which another sub-scope may hold
        print(f"{len(every) - n} more outside the sub-scopes chosen; run without --sub-scope to list them")
    if warned:
        # a warning is what the specs record as the system's gap: listed on every run, and never a finding
        print(f"\nWarnings, {len(warned)} rule{'' if len(warned) == 1 else 's'} the specs record as kept by nothing; listed, not findings")
        for rule, path, line, msg in sorted(warned):
            print(f"  {path}:{line}\n    {msg}")

    sizes = sorted(oversized_scripts(root, keep, threshold))
    if sizes:
        print(f"\nScripts over {threshold:,} lines (for information only)")
        for path, lines in sizes:
            print(f"  {path}  {lines} lines")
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


def pack_shares(args, root, keep, report):
    """List the run's judgments over the selected sub-scopes and pack those owed an answer into the first pass's
    shares for the selected readings or for the change since the requested base."""
    try:
        run, shares = audit_run.start(root, report, args.sub_scope, args.base, args.afresh,
                                     depth=args.depth, include=args.include, all_options=args.all, verify=args.verify)
    except (ValueError, OSError) as error:
        raise SystemExit("audit-specs.py: error: %s" % error)
    return told(run, shares)


def join_answers(args, root, keep, report):
    """Take in the answers of the pass's shares, then pack the next pass's shares or write the report."""
    try:
        run = audit_run.Run(root, root / report)
        if run.data.get("incomplete"):
            raise ValueError("preparation incomplete: " + run.data["incomplete"])
        if "judgments" not in run.data:
            raise ValueError("--join-answers names no run --pack-shares started: " + report)
        return told(run, run.join())
    except (ValueError, OSError) as error:
        raise SystemExit("audit-specs.py: error: %s" % error)


def told(run, shares):
    """Print assignments or the final report path, missing answers and checks without script cases."""
    total, left = len(run.data["judgments"]), len(run.owed())
    for share in shares:
        print("%s -> %s  (%d judgments)" % (
            share["share"], share["answers"], sum(len(audit_run.asked_as(share, j)) for j in share["judgments"])))
    if shares:
        print("\n%d shares to read, %d judgments owed of %d" % (len(shares), left, total))
        return 0
    if not run.data.get("ended"):
        run.join()
    print("%s: %d judgments unanswered of %d" % (run.report.as_posix(), len(run.data["unanswered"]), total))
    for line in run.without_cases():
        print(line)
    return int(bool(run.data["unanswered"]))


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Reader's Brief
def stream_guard(root, share):
    """Pin a single share to the checked runtime, code and delivery for this reader."""
    import runtime
    selected = os.environ.get("SPEC_OF_RECORD_GENERATION")
    if not selected or Path(selected) != runtime.active() or Path(sys.executable) != runtime.executable(Path(selected)):
        raise ValueError("use the active checked runtime for --piece-stream")
    library = Path(audit_run.__file__).resolve().parents[1]
    files = [Path(__file__), *sorted(library.rglob("*.py")), (root / share).with_suffix(".receipt")]
    return selected, [(path.as_posix(), hashlib.sha256(path.read_bytes()).digest()) for path in files]


def show_share(args, root, keep, share):
    """Print the requested piece and its position after verifying the saved delivery.
    Return 1 if the piece cannot be read or verified."""
    try:
        stream = getattr(args, "piece_stream", False)
        expected = stream_guard(root, share) if stream else None
        for raw in sys.stdin if stream else (args.piece,):
            number = int(raw)
            if stream and stream_guard(root, share) != expected:
                raise ValueError("the reader session changed before retrieval")
            count, text = audit_run.read_piece(root, share, number)
            if stream and stream_guard(root, share) != expected:
                raise ValueError("the reader session changed during retrieval")
            print("Piece %d of %d of %s\n%s" % (number, count, share, text), flush=True)
    except (ValueError, OSError) as error:
        print(error)
        return 1
    return 0


def write_view(args, root, keep, _):
    if audit_run.write_view(root):
        return 0
    print("%s holds no section on the audits to write the view into" % audit_run.SKILL)
    return 1


FLAGS = (
    ("--pack-shares", "REPORT", pack_shares,
     "list the run's judgments over the selected sub-scopes beside REPORT and pack those owed an answer into shares: "
     "given --base, a targeted run's, reading the change since it; otherwise the current readings"),
    ("--join-answers", "REPORT", join_answers,
     "take in the answers the readers of REPORT's shares wrote, then pack the next pass's shares, or write REPORT once "
     "no judgment is owed an answer or a pass adds none, printing each check with no test case; exits 1 where the report "
     "leaves a judgment unanswered"),
    ("--show-share", "SHARE", show_share,
     "print what the share gives its reader to read, the piece --piece names of it: each method and rule, and each "
     "unit and place whole, over all the pieces; exits 1 where no run packed SHARE or it holds no such piece"),
    ("--write-checks-view", None, write_view,
     "write the skill's view of its checks, in its section on the audits, from the tables that are its sources; exits 1 "
     "where the skill holds no such section"),
    ("--check-scope", None, check_scope,
     "check the files Spec of Record governs against every rule the files alone decide, each finding named for "
     "the rule it breaks; exits 1 on any finding"),
    ("--list-candidates", None, list_candidates,
     "list places for the reading audits to look, printed apart from any finding, and never itself a finding"),
)


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    parser = argparse.ArgumentParser(prog="audit-specs.py", description=__doc__.split("\n\n")[0], allow_abbrev=False)
    for flag, metavar, _, help_text in FLAGS:
        if metavar:
            parser.add_argument(flag, metavar=metavar, help=help_text)
        else:
            parser.add_argument(flag, action="store_true", help=help_text)
    parser.add_argument("--detail", action="store_true",
                        help="with --list-candidates, list every word and construction Clear Prose has a reader test, "
                             "rather than their count for each file")
    parser.add_argument("--sub-scope", nargs="+", choices=run_sub_scopes(),
                        help="select the sub-scopes the audit reads, or whose findings, warnings or "
                             "candidates are reported; default: every sub-scope. The mechanical checks examine the full scope.")
    parser.add_argument("--afresh", action="store_true",
                        help="with --pack-shares, a run started again: it takes no kept answer as good")
    parser.add_argument("--base", metavar="REVISION",
                        help="with --pack-shares, a targeted run, reading the change since REVISION, the revision the "
                             "design's change runs from")
    # @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given
    parser.add_argument("--depth", choices=("standard", "deep"), help="current readings, standard by default")
    parser.add_argument("--include", nargs="+", action="extend", default=[],
                        help="Deep additions: architecture, citation-support, index-descriptions, repeated-rules, skill-scripts, tests-and-fixtures")
    parser.add_argument("--all", action="store_true", help="all Deep additions")
    parser.add_argument("--verify", metavar="EARLIER_REPORT", help="compare repairs with a preserved audit")
    display = parser.add_mutually_exclusive_group()
    display.add_argument("--piece", metavar="N", type=int, default=1,
                         help="with --show-share, the piece to print, the first unless given")
    display.add_argument("--piece-stream", action="store_true",
                         help="read piece numbers from standard input for one checked share")
    parser.add_argument("--root", metavar="DIR", default=".",
                        help="the project root the scope is read from; the current directory unless given")
    args = parser.parse_args(argv[1:])
    chosen = [(run, getattr(args, flag[2:].replace("-", "_"))) for flag, _, run, _ in FLAGS]
    chosen = [(run, value) for run, value in chosen if value]
    if args.piece_stream and (not args.show_share or len(chosen) != 1):
        parser.error("--piece-stream requires --show-share alone")
    if not args.pack_shares and any((args.base is not None, args.afresh, args.verify is not None,
                                    args.depth, args.include, args.all)):
        parser.error("audit selection requires --pack-shares")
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

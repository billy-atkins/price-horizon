#!/usr/bin/env python3
"""audit-spec-implementation's entry script. It checks the app-spec annotations in the application's code, lists places
for the reading to look, writes the audit's independent assignment, and checks the audit's saved report against that
assignment and the current revision.

The application's code is the code roots, less what is excluded, that the technical specs' stack document names. The
script holds only the command line: the check of the annotations and the candidate list are code_checks', and the
assignment and the check of the report design_documents'. Exit 0 when nothing is found, 1 when something is, 2 for a
usage error.
"""

import argparse
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from design_documents import (  # noqa: E402
    audit_destination, audit_report_gaps, code_checks_without_cases, prepare_audit_assignment)
from code_checks import check_annotations, list_candidates  # noqa: E402


def report(heading, found):
    print("== " + heading)
    for rel, n, what in found:
        print("%s:%s  %s" % (rel, n, what))
    print("%d found\n" % len(found))
    return 1 if found else 0


FLAGS = (
    ('--check-annotations', None,
     'report each annotation in the code roots that does not follow the rule: malformed, naming nothing that exists, citing no product or technical spec, or out of order; and each code root the stack names that does not exist'),
    ('--list-candidates', None,
     'list the spec sections no annotation cites and the files citing none, places for the reading to look; never findings'),
    ('--check-report', 'REPORT',
     'compare the saved code report with its independent assignment and the current revision before hand-back, and list each check with no test case; it runs alone'),
    ('--prepare-assignment', 'REPORT',
     'write the independent code audit assignment beside the requested REPORT under .ai/tmp/audit-spec-implementation/'),
)


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # help and findings may hold a character the console's code page lacks
    parser = argparse.ArgumentParser(prog=Path(argv[0]).name, description=__doc__.rsplit("\n\n", 1)[0] + "\n", formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    for flag, metavar, description in FLAGS:
        if metavar:
            parser.add_argument(flag, metavar=metavar, help=description)
        else:
            parser.add_argument(flag, action="store_true", help=description)
    parser.add_argument("--base", metavar="REVISION",
                        help="with --prepare-assignment, a targeted code run's assignment, reading the change since "
                             "REVISION, each code reading check read as How an Audit's Checks Read has it read; "
                             "without it, the full run's")
    parser.add_argument("--full-run", metavar="REPORT",
                        help="with --prepare-assignment and --base, the report of a settled full code audit of the same "
                             "apply: the targeted run is left the readings of the change against what it replaced and "
                             "the units changed since that audit read them")
    args = parser.parse_args(argv[1:])
    root = Path.cwd()
    if args.check_report is not None:
        if args.check_annotations or args.list_candidates or args.prepare_assignment is not None:
            parser.error("--check-report runs alone on a saved report")
        without = []
        try:
            path = audit_destination(root, "audit-spec-implementation", args.check_report)
            gaps = audit_report_gaps(root, path, ["code"])
            without = code_checks_without_cases(path)
        except (OSError, ValueError) as error:
            gaps = [str(error)]
        status = report("check-report", [(args.check_report, 0, gap) for gap in gaps])
        for line in without:
            print(line)
        return status
    if not (args.check_annotations or args.list_candidates or args.prepare_assignment):
        parser.print_usage(sys.stderr)
        return 2
    status = (prepare_audit_assignment(root, args.prepare_assignment, base=args.base, full_run=args.full_run)
              if args.prepare_assignment else 0)
    if args.check_annotations:
        status = max(status, report("check-annotations", check_annotations(root)))
    if args.list_candidates:
        report("list-candidates", list_candidates(root))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""audit-spec-implementation's entry script: checks the app-spec annotations in the application's code
against the canon's rule for citing the specs from code and the form it cites, and lists places
for the reading to look.

The application's code is the code roots, less what is excluded, that the technical specs' stack.md
names. Standard library only, and the code the skills share. Exit 0 when nothing is found, 1 when something is, 2 for
a usage error.

The code the skills share that it imports: the check of the code and its candidate list, one copy of each, read
through the shared reading of a spec's text.
"""

import argparse
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from design_documents import audit_destination, audit_report_gaps, prepare_audit_assignment  # noqa: E402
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
     'compare the saved code report with its independent assignment and the current revision before hand-back'),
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
        try:
            path = audit_destination(root, "audit-spec-implementation", args.check_report)
            gaps = audit_report_gaps(root, path, ["code"])
        except (OSError, ValueError) as error:
            gaps = [str(error)]
        return report("check-report", [(args.check_report, 0, gap) for gap in gaps])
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

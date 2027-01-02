"""Stamps for design documents."""

import design_evidence
from ._test_runs import attempt_problems
from . import _actions as design_actions
from . import _cold_parts_problems as design_cold_parts_problems
from . import _review_basis as design_review_basis
from . import _settlement as design_settlement
from . import _show_replacements as design_show_replacements
from . import _stamp_problems as design_stamp_problems
from . import _stamped_digests as design_stamped_digests
from . import _tests_run as design_tests_run
from . import _verification as design_verification
from pathlib import Path
import spec_text
import datetime
import json
import re
import sys


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
def stamp_settled_report(value):
    """--stamp-settled-report REPORT: makes every check of the settled report, the research binding the design read
    together where its entry is one at which it is read, and stamps the report where none reports anything. The stamp is
    written into the Settlement's Validated field, taking in the text of each file the design's changes hold where the
    tests were run. Where a check reports something, a stamp the report held is cleared.

    For a self-review it writes the output of the checks into the report's Script Output. Over applied work the tests
    run too, but only where every check independent of them passed and no design or implementation flaw remains.

    In a pass proving fixes, a failed test run is kept as a `.failure` record, whose issues the report's findings must
    identify before the pass is accounted for. A pass that ends with a flaw is kept as an `.unsuccessful` receipt, and
    no report is stamped over it until its entry is appended.

    A historical triage is refused; -> 0, or 1 with what was reported, 2 for a usage error."""
    root = design_evidence.repo_root()
    found = design_actions.report_of(value) if Path(value).is_file() else None
    kinds = design_evidence.log_type()[2]
    if found is None or not design_evidence.report_fields(kinds.get(found[1], ())):
        sys.stderr.write("--stamp-settled-report takes a check's report at its path in a design's folder, "
                         ".ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    path = Path(value)
    original = path.read_bytes()
    design_bytes = design.read_bytes()
    inputs = [(design, design_bytes)]
    if kind in design_evidence.HISTORICAL_TRIAGES:
        sys.stderr.write(f"--stamp-settled-report cannot change a read-only historical triage: {value}\n")
        return 2
    text = design_evidence.read_design(design)[3]
    entries = design_evidence.log_entries(text)
    if any(k == kind and m == n for k, m, _ in entries):
        sys.stderr.write("--stamp-settled-report takes a report whose entry the log does not hold yet: %s\n" % value)
        return 2

    def refused(rule, message, where=""):
        """Report a problem found before the checks of the report, clearing a stamp it held -> 1."""
        design_stamp_problems.write_report_stamp(path, None, source=original, inputs=inputs)
        return design_evidence.report("stamp-settled-report, not stamped" + where, [(rule, message)])

    digest = design_review_basis.review_digest(kind, entries)
    if kind == "self-review" and design_evidence.review_stage(text, self_review=True) == "steps" and digest != design_review_basis.plan_digest(text):
        return refused(design_evidence.LOG_RULE, "repeat design-refactor-refine on the current plan")
    try:
        files = design_cold_parts_problems.report_stamp_files(root, text, kind, entries, design)
    except design_evidence.TestDecisionError as error:
        return refused(design_stamped_digests.TEST_RUN_RULE, str(error))
    receipt = path.with_suffix(".unsuccessful")
    if kind == "self-review" and design_stamp_problems.proving_fixes(entries) and receipt.exists():
        matches = receipt.read_bytes() == design_evidence.report_hash(root, spec_text.read(path), files).encode()
        message = ("completed unsuccessful pass, append its entry before continuing" if matches
                   else "completed unsuccessful pass changed, restore its original report and inputs")
        return refused(design_evidence.STAMPED_REPORT_RULE, message, " " + design_evidence.rel_to(path, root))
    judgments = design_verification.round_judgments(design, entries) if kind in design_evidence.REVIEWS else None
    if judgments:
        inputs.extend(judgments.reports.items())
    unpassed, unread, output, failure_data = [], [], None, None
    failure = path.with_suffix(".failure")
    if kind == "self-review":
        output = design_show_replacements.self_review_output(root, design, text)
        if design_evidence.over_applied(entries):
            try:
                units = design_stamped_digests.stamped_digests(root, design, text, entries, path)
                output += "%s\n%s\n" % (design_stamped_digests.STAMPED_UNITS, json.dumps(units, sort_keys=True))
            except (ValueError, OSError) as error:
                # told after what the report's own checks find, so it hides none of it
                unread = [(design_evidence.STAMPED_REPORT_RULE, str(error))]
        independent_failed = re.search(r"^exit (?!0$)\d+$", output, re.M)
        if design_stamp_problems.proving_fixes(entries) and failure.is_file():
            try:
                failure_data = json.loads(failure.read_bytes())
                if (failure_data["attempt"] != n or failure_data["inputs"] != design_evidence.report_hash(root, "", files)
                        or not isinstance(failure_data["issues"], list) or not failure_data["issues"]
                        or not all(isinstance(issue, str) for issue in failure_data["issues"])
                        or not isinstance(failure_data["test_output"], str)):
                    raise ValueError("stale failure record")
                output += "$ --check-tests\n" + failure_data["test_output"]
            except (OSError, ValueError, KeyError, TypeError):
                return refused(design_evidence.STAMPED_REPORT_RULE, "restore the original failure record and inputs before retrying")
    problems, rep = design_settlement.entry_report_problems(root, design, text, kind, n,
                                          judgments=judgments, script_output=output)
    problems += unread
    input_hash = None
    failed_pass = False
    if kind == "self-review" and independent_failed and not design_evidence.over_applied(entries):
        problems.append((design_evidence.STAMPED_REPORT_RULE, "proposal checks failed"))
    if kind == "self-review" and design_evidence.over_applied(entries) and not problems:
        findings = set(design_evidence.last_words(rep).values())
        if independent_failed:
            problems.append((design_evidence.STAMPED_REPORT_RULE, "test-independent checks failed, no tests started"))
        elif findings & {"design flaw", "implementation flaw"}:
            failed_pass = True
            problems.append((design_evidence.STAMPED_REPORT_RULE, "semantic findings remain, no tests started"))
        elif failure_data is not None:
            problems.append((design_evidence.STAMPED_REPORT_RULE, "the unsuccessful attempt must be accounted for before retrying"))
        else:
            input_hash = design_evidence.report_hash(root, "", files)
            reviewed_report = spec_text.read(path)
            test_output, unpassed = design_tests_run.tests_run(root, set(files), design=design)
            output += "$ --check-tests\n" + test_output
            problems, rep = design_settlement.entry_report_problems(root, design, text, kind, n, script_output=output)
            if not unpassed and not problems:
                problems.extend(attempt_problems(design, rep))
            if (files != design_cold_parts_problems.report_stamp_files(root, text, kind, entries, design)
                    or reviewed_report != spec_text.read(path) or input_hash != design_evidence.report_hash(root, "", files)
                    or design_evidence.read_design(design)[3] != text):
                problems.append((design_evidence.STAMPED_REPORT_RULE, "reviewed inputs changed while testing"))
                if reviewed_report != spec_text.read(path):
                    return design_evidence.report("stamp-settled-report, not stamped", problems)
            if unpassed and design_stamp_problems.proving_fixes(entries):
                problems.append((design_evidence.STAMPED_REPORT_RULE, "record the failed case as a finding before logging the unsuccessful pass"))
                design_evidence.atomic_result(failure, json.dumps({
                    "test_output": test_output,
                    "attempt": n, "issues": [why for _, why in unpassed], "inputs": input_hash
                }).encode())
    checked = rep["checked_text"] if output is not None else original.decode("utf-8").replace("\r\n", "\n")
    problems = [(rule, "%s: %s" % (design_evidence.rel_to(path, root), msg)) for rule, msg in unpassed] + problems
    if problems:
        design_stamp_problems.write_report_stamp(path, None, source=original, checked=checked, inputs=inputs)
        if failed_pass and design_stamp_problems.proving_fixes(entries):
            print("unsuccessful pass %d over these fixes" % (design_stamp_problems.unsuccessful_passes(entries) + 1))
            if failure_data is not None:
                evidence = list(design_stamp_problems.finding_texts(rep["records"]["Findings"]))
                if not all(any(issue in field for field in evidence) for issue in failure_data["issues"]):
                    problems.append((design_evidence.STAMPED_REPORT_RULE, "the findings must identify each recorded test failure"))
                    return design_evidence.report("stamp-settled-report, not stamped " + design_evidence.rel_to(path, root), problems)
            design_evidence.atomic_result(receipt, design_evidence.report_hash(root, spec_text.read(path), files).encode())
        return design_evidence.report("stamp-settled-report, not stamped " + design_evidence.rel_to(path, root),
                      design_evidence.returned_report(root, design, kind, n, path) or problems)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    prepared = design_evidence.with_report_stamp(checked, now + " sha256:" + "0" * 16)
    stamp = now + " " + design_evidence.report_hash(root, prepared, files, judgments, path, digest)

    def still_tested():
        """Recheck both the tested files and the completed stamp under the publication lock."""
        return (files == design_cold_parts_problems.report_stamp_files(root, text, kind, entries, design)
                and input_hash == design_evidence.report_hash(root, "", files)
                and stamp == now + " " + design_evidence.report_hash(root, prepared, files, judgments, path, digest))

    try:
        design_stamp_problems.write_report_stamp(path, stamp, source=original, checked=prepared, inputs=inputs,
                                                condition=still_tested if input_hash is not None else None)
    except (design_evidence.ResearchError, design_evidence.TestDecisionError, OSError) as error:
        return design_evidence.report("stamp-settled-report, not stamped", [(design_evidence.STAMPED_REPORT_RULE, str(error))])
    print("== stamp-settled-report %s\n**Validated:** %s\n" % (design_evidence.rel_to(path, root), design_evidence.report_stamp(path.read_text(encoding="utf-8"))))
    return 0

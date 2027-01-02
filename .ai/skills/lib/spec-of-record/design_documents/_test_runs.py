"""Test runs for design documents."""

import audit_requests
import design_evidence
from . import _audit_assignments as design_audit_assignments
from . import _stamped_digests as design_stamped_digests
from pathlib import Path
import spec_text
import collections
import os


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § The Cases to Run
def _tests_run(root, changed, at_end, design=None, full=False, audit=None):
    """Reconcile current case obligations under one project turn, publishing only completed reports."""
    import concurrent.futures
    import time
    import xml.etree.ElementTree as ET
    root = Path(root)
    # a run leaves the machine to the person using it: this process goes below the priority of a person's own work, and
    # each runner process takes that priority from it
    spec_text.yield_the_machine()
    started = time.monotonic()
    sets, changed = design_evidence.script_test_suites(root), sorted(changed)
    run = design_evidence.design_folder(design) / "tests" if design else design_evidence.test_run_folder(root)
    lines = []
    problems = [(design_evidence.TESTS_RULE, "%s cannot be run: %s" % (one["folder"], one["why"])) for one in sets if one["why"]]
    under_tests = [p for p in changed if p == spec_text.TESTS or p.startswith(spec_text.TESTS + "/")]
    rows = None
    if sets or under_tests:
        at_end.callback(spec_text.take_run_turn(run, project=root).free)
        rows, why = design_evidence.collect_test_links(root, run)
        if why:
            problems.append((design_evidence.TESTS_RULE, why))
    reads = {one["folder"]: {"%s/%s" % (spec_text.FIXTURES, f) for r in rows or [] if r["file"].startswith(one["folder"] + "/") for f, _ in r["reads"]} for one in sets}
    inputs = audit_requests.case_inputs(root, sets, rows or [])
    before = audit_requests.read_results(run)
    state = dict(before)
    parsed = {}
    selected, due = {}, {}
    identities = collections.Counter(design_evidence.runner_identity(r["test"]) for r in rows or [])
    changed_paths = set(changed)
    all_dependencies = set().union(*(paths for _, paths in inputs.values()))
    unknown = {p for p in changed_paths - all_dependencies if p.startswith("specs/") and p.endswith(".md")}
    inventory, fresh, whole, affected = ("the cases in the inventory", "every current case for fresh execution",
                                         "every current case", "the affected cases")
    try:
        selection = design_evidence.test_decision("The Cases to Run", "Selection", {
            "Audit cases?": audit is not None,
            "Full run requested?": full or os.environ.get("SPEC_OF_RECORD_FULL_TESTS") == "1",
            "Affected set known?": not unknown,
        }, (inventory, fresh, whole, affected))
    except design_evidence.TestDecisionError as error:
        return "", [(design_stamped_digests.TEST_RUN_RULE, str(error))]
    wanted = audit["wanted"] if selection == inventory else None
    full = selection == fresh
    called = []
    for one in sets:
        if one["files"] is None:
            continue
        members = [r for r in rows or [] if r["file"] in one["tests"]]
        names = one["files"] + (one["folder"] + "/",) + design_evidence.TEST_SHARED + tuple(sorted(reads[one["folder"]]))
        relevant = set().union(*(inputs[r["test"]][1] for r in members))
        held = [p for p in changed if design_evidence.suite_covers_path(names, p) or p in relevant]
        removed = any(not (root / p).is_file() for p in held)
        if selection == whole:
            held = sorted(set(held) | unknown)
            lines.append("unresolved canon reach, widening " + one["folder"])
        for row in members:
            node = row["test"]
            identity = design_evidence.runner_identity(node)
            fingerprint, paths = inputs[node]
            old = before.get(node, {})
            owed = identity in wanted if wanted is not None else (
                selection in (fresh, whole) or removed or changed_paths & paths or (design and old)
                or (row.get("repository") and changed_paths and old.get("inputs") != fingerprint))
            if not owed:
                continue
            selected.setdefault(row["file"], []).append(row)
            if identities[identity] != 1:
                problems.append((design_evidence.TEST_REPORT_RULE, "ambiguous test identity: " + identity))
                state[node] = {"status": "pending", "inputs": fingerprint, "reason": "ambiguous test identity"}
                continue
            try:
                decision = design_evidence.test_decision("Test Result Reuse", "Action", {
                    "Fresh run requested?": full,
                    "Pass verified?": audit_requests.pass_applies(run, old, fingerprint, identity, parsed),
                    "Later attempt in doubt?": old.get("status") in ("pending", "failed")
                }, ("reuse", "execute"))
            except design_evidence.TestDecisionError as error:
                return "", [(design_stamped_digests.TEST_RUN_RULE, str(error))]
            if decision == "reuse":
                continue
            due.setdefault(row["file"], []).append(row)
            reason = ("full request" if full else "no previous result" if not old
                      else "previous " + str(old.get("status")) if old.get("status") != "passed"
                      else "changed inputs" if old.get("inputs") != fingerprint else "unverifiable evidence")
            state[node] = {"status": "pending", "inputs": fingerprint, "reason": reason}
        if held or full or any(name in selected for name in one["tests"]):
            called.append((one, held))
    try:
        folder_checks = design_evidence.test_decision("When Script Tests Run", "Run folder checks", {
            "Tests changed?": bool(under_tests), "Tested script covered?": bool(called)}, ("true", "false"))
    except design_evidence.TestDecisionError as error:
        return "", [(design_stamped_digests.TEST_RUN_RULE, str(error))]
    if full and not selected:
        problems.append((design_evidence.TESTS_RULE, "the requested full run collected no cases"))
    if wanted is not None and wanted - set(identities):
        problems.append((design_evidence.TESTS_RULE, "missing assigned cases: " + ", ".join(sorted(wanted - set(identities)))))
    problems.extend(design_evidence.lost_coverage(root, changed, sets, design))
    if rows is not None:
        for node in set(state) - set(inputs):
            del state[node]
    if due or state != before:
        design_evidence.write_results(run, state)
    revision = audit["manifest"]["revision"] if audit else (
        design_evidence.evidence_revision(root) if due else None)
    processes, threads = design_evidence.run_size(*spec_text.machine())

    def run_file(numbered):
        n, rel = numbered
        folder = run / ("run-%d" % n)
        nodes = [r.get("selection", rel + "::" + r["test"].split("::", 1)[1]) for r in due[rel]]
        args = [rel] if len(nodes) == found_in[rel] else nodes
        return design_evidence.run_pytest(root, folder, args + ["-q", "-o", "junit_suite_name=" + revision,
                                               "--junitxml", str(folder / spec_text.TEST_REPORT)], threads), folder / spec_text.TEST_REPORT

    found_in = collections.Counter(row["file"] for row in rows or ())
    none_found = {rel for one, _ in called for rel in one["tests"] if not found_in[rel]} if rows is not None else set()
    test_files = sorted(due)
    with concurrent.futures.ThreadPoolExecutor(max_workers=processes) as at_once:
        ran_tests = list(at_once.map(run_file, enumerate(test_files)))
    gave, joined = dict(zip(test_files, ran_tests)), ET.Element("testsuites", {"name": "the tests"})
    current = audit_requests.case_inputs(root, sets, rows or []) if due else inputs
    stale = {r["test"] for group in selected.values() for r in group
             if inputs.get(r["test"]) != current.get(r["test"])}
    for node in sorted(stale):
        state[node] = {"status": "pending", "inputs": inputs[node][0], "reason": "inputs changed"}
        problems.append((design_evidence.TEST_REPORT_RULE, "inputs changed while running " + node))
    for one, held in called:
        lines += ["the tests of %s, run for %s" % (one["script"], ", ".join(held))]
        if not one["tests"]:
            problems.append((design_evidence.TESTS_RULE, "%s holds no file of tests" % one["folder"]))
        for rel in one["tests"]:
            if rel in none_found:
                problems.append((design_evidence.TESTS_RULE, "%s holds no test the runner finds" % rel))
                continue
            if rel not in gave:
                continue
            ran, report_at = gave[rel]
            cases, suite = design_evidence.read_test_report(report_at)
            lines.append("$ python -B -m pytest %s" % rel)
            if len(due[rel]) != found_in[rel]:
                lines.extend("  selected " + r["test"] for r in due[rel])
            if cases is None:
                said = (ran.stdout + ran.stderr).decode("utf-8", "replace").replace("\r\n", "\n").strip().split("\n")
                lines += ["  " + l for l in said[-8:] if l.strip()] + ["exit %d" % ran.returncode]
                problems.append((design_evidence.TEST_REPORT_RULE, "%s could not be run: %s, exit %d" % (rel, suite, ran.returncode)))
                continue
            failed = [c for c in cases if c["outcome"] == "failed"]
            lines.append("  %d test%s, %d failed" % (len(cases), "" if len(cases) == 1 else "s", len(failed)))
            for c in failed:
                lines += ["  FAILED %s" % c["test"]] + ["    " + l for l in c["said"].split("\n")[:12]]
                problems.append((design_evidence.TESTS_RULE, "%s holds a test that fails: %s" % (rel, c["test"])))
            for case in cases:
                for number, attempt in enumerate(case.get("attempts", []), 1):
                    lines.append("  investigate %s attempt %d (%s), final %s" % (
                        case["test"], number, attempt["kind"], case["outcome"]))
                if case["outcome"] == "skipped":
                    lines.append("  SKIPPED " + case["test"])
                    problems.append((design_evidence.TESTS_RULE, "%s holds a selected test that was skipped: %s" % (rel, case["test"])))
            if not cases:
                problems.append((design_evidence.TESTS_RULE, "%s holds no test the runner finds" % rel))
            elif ran.returncode and not failed:
                problems.append((design_evidence.TESTS_RULE, "%s could not be run whole, exit %d" % (rel, ran.returncode)))
            expected = {design_evidence.runner_identity(r["test"]): r["test"] for r in due[rel]}
            actual = {c["test"]: c["outcome"] for c in cases}
            attempts = collections.defaultdict(list)
            for case in cases:
                attempts[case["test"]].extend(case.get("attempts", []))
            original = report_at.read_bytes()
            key = design_evidence.result_digest(original)
            design_evidence.atomic_result(run / "evidence" / (key + ".xml"), original)
            valid = (len(cases) == len(actual) and set(expected) == set(actual)
                     and all(s.get("name") == revision for s in suite.iter("testsuite"))
                     and (ran.returncode == 0 or ran.returncode == 1 and failed))
            if not valid:
                problems.append((design_evidence.TEST_REPORT_RULE, rel + ": ambiguous, incomplete or unexpected pytest results"))
            for identity, node in expected.items():
                if attempts[identity]:
                    # Keep even an inconclusive execution separate from reusable pass credit.
                    state[node]["failures"] = {"attempts": attempts[identity], "xml": key,
                                               "revision": revision, "exit": ran.returncode,
                                               "inputs": inputs[node][0], "paths": sorted(inputs[node][1])}
                if valid and node not in stale:
                    state[node].update(xml=key, revision=revision, status=actual[identity])
            for element in ([suite] if suite.tag == "testsuite" else list(suite)):
                # Only the diagnostic aggregation is grouped by source file.
                element.set("name", rel)
                joined.append(element)
        if rows is not None:
            problems += design_evidence.coverage_problems(root, one, rows, design_evidence.script_check_records(root))
        lines.append("")
    if folder_checks == "true":
        problems += design_evidence.tests_folder_problems(root, rows)
        lines.append("the checks of %s as a whole were made" % spec_text.TESTS)
    if sets or under_tests:
        if due:
            design_evidence.write_results(run, state)
        spec_text.clear_run(run, keep=(spec_text.TEST_RUN_TURN, spec_text.TEST_REPORT, "evidence"))
        if test_files:
            for total in ("tests", "failures", "errors"):
                joined.set(total, str(sum(int(s.attrib.get(total) or 0) for s in joined)))
            if len(joined) and all(state[r["test"]]["status"] != "pending" for group in due.values() for r in group):
                design_evidence.atomic_result(run / spec_text.TEST_REPORT, ET.tostring(joined, encoding="utf-8", xml_declaration=True))
                lines.append("the run's report: %s/%s" % (design_evidence.rel_to(run, root), spec_text.TEST_REPORT))
        if selected:
            executed = sum(map(len, due.values()))
            reused = sum(r["test"] not in stale and identities[design_evidence.runner_identity(r["test"])] == 1
                         for group in selected.values() for r in group if r not in due.get(r["file"], ()))
            lines.append("%s: %d executed, %d reused in %.2fs" % (
                "full" if full else "targeted", executed, reused, time.monotonic() - started))
            for group in selected.values():
                for row in group:
                    node = row["test"]
                    record = state[node]
                    if identities[design_evidence.runner_identity(node)] != 1:
                        lines.append("  outstanding %s (ambiguous test identity)" % node)
                    elif node not in stale and row not in due.get(row["file"], ()):
                        lines.append("  reused %s from %s" % (node, record["xml"]))
                    else:
                        status = record["status"]
                        lines.append("  %s %s (%s)" % ("passed" if status == "passed" else "outstanding " + status,
                                                       node, record["reason"]))
                        if before.get(node, {}).get("status") == "failed" and status == "passed":
                            lines.append("  previous failure now passes: " + node)
    if audit:
        design_audit_assignments.publish_audit_results(run, audit, selected, state)
    tree = spec_text.scope_tree(root)
    named = [one["files"] for one in sets if one["files"] is not None]
    # a script of the canon a leaf names, the tests' own code, which a scope above the leaves names, aside
    untested = [p for p in changed if p.endswith(design_evidence.SCRIPTS) and not design_evidence.is_working_file(p) and spec_text.CANON_SPECS in tree.scopes_of(p)
                and tree.is_leaf(tree.scope_naming(p))
                and not any(design_evidence.suite_covers_path(files, p) for files in named)]
    lines += ["no set of tests names %s" % p for p in untested]
    if not lines:
        lines = ["no changed file is a file of a script holding tests"]
    return "\n".join(lines).rstrip("\n") + "\n", problems


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
def failed_attempts(run):
    """Yield a stable key, case and evidence for each distinct execution in the immutable result history.
    A reused result repeats unchanged. A new execution follows a pending record, even with identical XML.
    """
    import json
    previous, prior = None, {}
    for snapshot in reversed(design_evidence.result_history(run)):
        raw = snapshot.read_bytes()
        if design_evidence.result_digest(raw) != snapshot.stem.split("-")[-1]:
            raise ValueError("invalid test history digest: " + snapshot.name)
        generation = json.loads(raw, object_pairs_hook=design_evidence.unique_evidence_fields)
        if generation["previous"] != previous:
            raise ValueError("missing test history before " + snapshot.name)
        current = generation["cases"]
        seen = {}
        for case, record in current.items():
            failure = record.get("failures")
            if not failure:
                continue
            seen[case] = failure
            if prior.get(case) == failure:
                continue
            identity = design_evidence.result_digest(case.encode())[:16]
            for number, item in enumerate(failure["attempts"], 1):
                key = f"attempt-{int(snapshot.name[:12])}-{identity}-{number}"
                yield key, case, item, failure
        previous, prior = snapshot.name, seen


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
def attempt_problems(design, report):
    """Require separate comparison and resolution evidence even where a retry passed without a fix."""
    import re
    checks = {c.get("Check"): c for c in report["records"]["Builder Checks"] if c.get("Kind") == "failed attempt"}
    errors = []
    try:
        for key, case, item, failure in failed_attempts(design_evidence.design_folder(design) / "tests"):
            check = checks.get(key, {})
            result = check.get("Result", "")
            if not re.fullmatch(r"Comparison\s+\S.+?\s+Resolution\s+\S.+", result, re.S):
                errors.append((design_evidence.TESTS_RULE, f"{key}: record Comparison and Resolution for {case} "
                               f"({item['kind']}, evidence {failure['xml']}.xml)"))
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as exc:
        errors.append((design_evidence.TESTS_RULE, "unreadable failed attempt history: " + str(exc)))
    return errors

"""Assignments for design documents."""

import reading
from . import _field_of as design_field_of
from . import _part_span as design_part_span
from . import _report_fields as design_report_fields
from . import _search_evidence as design_search_evidence
from . import _suites as design_suites
from . import _test_runtime as design_test_runtime
from . import _text_units as design_text_units
from pathlib import Path
import spec_text
import posixpath
import re


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over
# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def owed_obligations(obligations, owed, placed=frozenset(), wholes=frozenset(), spans=None):
    """-> the obligations an applied self-review or a pass owes of an audit's: each whole-file obligation becoming the
    owed units its file holds; a section, a keyed part or a state kept where it is an owed unit or holds one, or is a
    part of a section owed whole, a logic construct, those `wholes` holds; a comparison or a pair kept where either side
    does, a side naming a line related where an owed unit holds that line; a pair of a summary with a file it covers
    kept where that file is related or an owed unit of the summary names it, by a row naming it or a reference to
    it; Placement kept only for a file the work added, moved or removed, those `placed` holds; and
    Scope membership as it is. `spans` gives each owed unit's lines and text; without it a line or a summary is related
    wherever its file holds an owed unit."""
    by_file = {}
    for unit in owed:
        by_file.setdefault(design_text_units.unit_file(unit), set()).add(unit)

    def related(side):
        side = side.strip().strip("`")
        line = re.fullmatch(r"(.+?):(\d+)(?:-(\d+))?", side)
        if line:
            if spans is None:
                return line.group(1) in by_file
            wanted = set(range(int(line.group(2)), int(line.group(3) or line.group(2)) + 1))
            return any(wanted & spans.get(u, (set(), ""))[0] for u in by_file.get(line.group(1), ()))
        path = design_text_units.unit_file(side)
        if side == path:
            return path in by_file
        return any(u == side or reading.beneath(u, side) or u.startswith(side + " [")
                   or (u in wholes and side.startswith(u + " [")) for u in by_file.get(path, ()))

    def names(summary, source):
        if spans is None:
            return summary in by_file
        rel = posixpath.relpath(source, posixpath.dirname(summary))
        named = (source, "`" + rel + "`", "`" + rel.removesuffix("index.md") + "`")
        return any(any(n in spans.get(u, (set(), ""))[1] for n in named) for u in by_file.get(summary, ()))
    out = {}
    for method, items in obligations.items():
        if method == "Scope membership":
            out[method] = set(items)
            continue
        if method == "Placement":
            out[method] = {item for item in items if item.split(" -> ")[-1] in placed}
            continue
        kept = set()
        for item in items:
            if item in by_file:
                kept |= by_file[item]
            elif method == "Directory summary currency" and " -> " in item:
                summary, source = item.split(" -> ", 1)
                if related(source) or names(summary, source):
                    kept.add(item)
            elif " -> " in item:
                if any(related(side) for side in item.split(" -> ")):
                    kept.add(item)
            elif related(item):
                kept.add(item)
        out[method] = kept
    return out


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def owed_script_comparisons(comparisons, owed):
    """-> the fixture-to-test comparisons, each `FIXTURE-FILE [Fixture: KEY] -> TEST-ID`, an applied self-review or a
    pass owes: those whose fixture is an owed unit, its keyed part, or whose test is, the test's code unit
    `TEST-FILE::NAME` read from its id, its parameters dropped."""
    owed = set(owed)
    kept = set()
    for item in comparisons:
        fixture, _, test = item.partition(" -> ")
        path, _, key = fixture.partition(" [")
        module, _, name = test.partition("::")
        unit = "%s/%s.py::%s" % (spec_text.TESTS, module.replace(".", "/"), name.split("[")[0])
        if unit in owed or any(design_text_units.unit_file(u) == path and u.endswith(" [" + key) for u in owed):
            kept.add(item)
    return kept


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def impact_matches(queries, files, ctx):
    """Replay unrestricted searches once per run. Match identifiers use the search's place addresses."""
    targets, due = set(), set()
    for request in queries:
        if (not isinstance(request, dict) or set(request) != {"kind", "query", "target"}
                or not all(isinstance(v, str) and v.strip() for v in request.values())
                or request["target"] not in (design_search_evidence.CURRENT_FILES, design_search_evidence.CURRENT_FIXTURES)
                or request["kind"] not in ("terms", "citers", "code structure", "pattern")):
            raise ValueError("expected an unranked search of current files")
        targets.add(request["target"])
        places, missing, problem, _ = design_search_evidence.run_search({k.title(): v for k, v in request.items()}, ctx)
        if problem or missing:
            raise ValueError(problem or "search names an unavailable source")
        due.update(design_report_fields.cite(p).strip("`") for p in places if p[0] in files)
    if any((design_search_evidence.CURRENT_FIXTURES if spec_text.durable_kind(p) == spec_text.FIXTURE else design_search_evidence.CURRENT_FILES) not in targets for p in files):
        raise ValueError("searches leave a file population uncovered")
    return due


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation
def checks_without_cases(cases, results):
    """-> a line for each check holding no test case, with what its prescribed reading gave. `cases` maps a check to its
    cases' identities, and `results` a check to the result of each of its judgments, None where one has none."""
    return ["%s: no test case; its reading: %s" % (check, ", ".join(
                "%d %s" % (results[check].count(kind), kind or "without a result")
                for kind in sorted(set(results[check]), key=str)))
            for check in sorted(results) if not cases.get(check)]


def code_checks_without_cases(report_path):
    """-> checks_without_cases of a code audit's saved report and its assignment, none where either cannot be read, which
    audit_report_gaps reports."""
    import json
    try:
        cases = json.loads(report_path.with_suffix(".assignment.json").read_text(encoding="utf-8"))["cases"]
        returned = {row.get("Judgment"): row.get("Result") for row in map(dict, design_field_of.records(
            design_part_span.section(spec_text.read(report_path), "Check Evidence Records")) or [])}
        return checks_without_cases(cases, {check: [returned.get(check)] for check in cases})
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Case Result
def collected_script_cases(root, report_path, reading_scope=None):
    """Collect the script case associations and the fixture-to-reader comparisons on this revision."""
    import external_references
    import tempfile
    try:
        external_references.check_version("pytest")
    except (ImportError, RuntimeError, ValueError) as error:
        return {}, set(), "cannot establish runner identities: " + str(error)
    with tempfile.TemporaryDirectory(dir=report_path.parent) as folder:
        rows, issue = design_test_runtime.collect_test_links(root, Path(folder))
    if issue:
        return {}, set(), issue
    cases, comparisons = {}, set()
    owners = {path: suite["actions_in"] or suite["folder"] for suite in design_suites.script_test_suites(root)
              for path in suite["tests"]}
    for row in rows:
        identity = design_test_runtime.runner_identity(row["test"])
        ways = row["ways"]
        declared = set(row["script_checks"]) | set(row["actions"])
        credited = declared if not ways or any(not names for names in ways.values()) else {
            name for names in ways.values() for name in names if name in declared}
        checks = credited.intersection(row["script_checks"])
        checks.update(f"{owners.get(row['file'], row['file'])} {flag}" for flag in row["actions"] if flag in credited)
        # A test without an action or rule still has to execute under the final audit's coverage rule.
        cases[identity] = checks or {"specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage"}
        for file, key in row["reads"]:
            fixture = f"{spec_text.FIXTURES}/{file}"
            if reading_scope is None or fixture in reading_scope or row["file"] in reading_scope:
                comparisons.add(f"{fixture} [Fixture: {key}] -> {identity}")
    return cases, comparisons, None


# @canon-spec: specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def covers_the_tests(root, scope):
    """Whether a run's sub-scopes cover the tests: one of them a sub-scope the tree places a set of tests in."""
    return bool(set(scope).intersection(spec_text.scope_tree(root).tests_sub_scopes()))


def scoped_script_cases(root, report_path, scope):
    """Discover every script case in a skills audit, or the fixture comparisons touched by a builder's file selection."""
    scope = set(scope)
    tests = root / spec_text.TESTS
    full = covers_the_tests(root, scope)
    if not full and not any(path.startswith(spec_text.TESTS + "/") for path in scope):
        return {}, set(), None
    if not (tests / "pytest.ini").is_file():
        if any((tests / "scripts").rglob("test_*.py")):
            return {}, set(), f"cannot collect script tests without {spec_text.TESTS}/pytest.ini"
        return {}, set(), None
    return collected_script_cases(root, report_path, None if full else scope)

# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against
# the folder beside a code run's report holding the files its Revision is taken over, and the file in such a
# folder naming that Revision, by which a later run tells which files still stand as that run read them
KEPT, KEPT_REVISION = ".files", ".revision"

"""Suites for design documents."""

import constructs
from . import _earlier as design_earlier
from . import _application_research_chosen as design_application_research_chosen
from . import _report_fields as design_report_fields
from . import _workstack as design_workstack
from pathlib import Path
import spec_text
import re
import project_scope
import reading
import record_checks

SWEEP_BOUND_HOME = "specs/methodology/design-workflow/design-refactor-refine.md"

# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# the outcome of the bound's table leaving the application's files out, and the column holding it
BOUND_LEAVING_THE_APPLICATION = "every operative file but those of the application's specs, code and tests"
# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
BOUND_OUTCOME = "The sweep's bound"


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
def sweep_bound(design_text):
    """-> the sweep's bound the canon's table gives a design, read in place and run for its Scope and the user's choice
    to research the application: every operative file, or BOUND_LEAVING_THE_APPLICATION."""
    body = spec_text.section_at_level(spec_text.canon_texts()[SWEEP_BOUND_HOME], "The Sweep's Bound", 4) or ""
    for _, kind, fields, tables, _ in constructs.declarations(body, {}):
        if kind == "Decision Table" and tables:
            values = {key: value for _, key, value in fields}
            conditions = [key.strip() for key in values["Conditions"].split(",")]
            rows = [dict(zip(tables[0]["header"], cells)) for _, cells in tables[0]["rows"]]
            facts = {conditions[0]: design_workstack.design_scope_of(design_text) or spec_text.OTHER,
                     conditions[1]: design_application_research_chosen.application_research_chosen(design_text)[0]}
            return constructs.evaluate(values, rows, conditions, [BOUND_OUTCOME], facts)[BOUND_OUTCOME].strip()
    raise ValueError(f"{SWEEP_BOUND_HOME} § The Sweep's Bound: missing Decision Table")


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def sweep_includes(root, design_text):
    """Return the same file predicate for goal searches and incoming reference coverage."""
    if sweep_bound(design_text) != BOUND_LEAVING_THE_APPLICATION:
        return lambda path: True
    tree = spec_text.scope_tree(root)
    return lambda path: tree.scope_naming(path) not in design_application_research_chosen.APPLICATION_SCOPES


def covering_files(root):
    """-> the operative files a design's research is asked to have searched: those the last commit holds, those the
    copy holds where a project with no last commit keeps one, or those standing where neither is held. No search is run
    and no index opened."""
    import search
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, the copy says which files stood before the apply
    return search.operative_files(root, committed=design_earlier.before(root) is not None)
AUTHORING_HOME = "specs/methodology/skills/authoring-a-skill.md"

# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
# where the skills' tests stand, as the canon's home has them: a set of tests a folder named for its script,
# whose declaring file, TEST_DECLARES, says which files are its script's by the names of SUITE_FILE_FIELDS, each a tuple of paths, and which
# file states its actions, under the name FLAGS; and the files every set is run
# with, the runner's settings and what each test is handed
TEST_SCRIPTS_DIR = spec_text.TESTS + "/scripts"
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
TEST_DECLARES, TEST_FILE_PATTERN = "conftest.py", "test_*.py"
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
SUITE_FILE_FIELDS, TEST_ACTIONS, TEST_ACTIONS_NAME = ("SCRIPT_FILES", "FORM_FILES"), "ACTIONS_IN", "FLAGS"
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
TEST_SHARED = (spec_text.TESTS + "/pytest.ini", spec_text.TESTS + "/conftest.py")
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
TEST_WAYS = ("passes", "reports")
TEST_CHECKS = "specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: %s]"
TESTS_RULE = TEST_CHECKS % "tests-pass-at-the-self-review"
TEST_HELD_RULE = TEST_CHECKS % "each-script-check-and-action-held-by-a-test"
TEST_NO_INSTRUCTIONS_RULE = TEST_CHECKS % "no-instructions-file-under-the-tests"
TEST_INDEX_RULE = TEST_CHECKS % "fixtures-index-lists-its-folder"
TEST_FIXTURE_FORM_RULE = TEST_CHECKS % "fixture-file-holds-fixtures-in-their-form"
TEST_FIXTURE_READ_RULE = TEST_CHECKS % "each-fixture-read-by-a-test"
TEST_REPORT_RULE = "specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]"
TEST_CANON_NAMED_RULE = ("specs/methodology/rule-checks/citing-from-code.md § Citing From Code"
                         " § Script Checks [Name: canon-named-only-in-an-annotation]")

# @canon-spec: specs/methodology/external-references.md § External References
INSTRUCTIONS_NAME = "AGENTS.md"


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
def script_test_suites(root):
    """-> [a set of tests] for each folder standing under TEST_SCRIPTS_DIR that holds a TEST_DECLARES file, read from the files'
    text and never run: {script, the folder's name; folder, its path from the root; files, the files it says are its
    script's, or None; actions_in, the file it says states the script's actions, or None; tests, its files of tests;
    why, why it cannot be read, or None}."""
    import ast
    out, folder = [], Path(root) / TEST_SCRIPTS_DIR
    for held in sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []:
        declares = held / TEST_DECLARES
        if not declares.is_file():
            continue
        rel, named = design_report_fields.rel_to(held, root), {}
        one = {"script": held.name, "folder": rel, "files": None, "actions_in": None, "why": None,
               "tests": sorted(design_report_fields.rel_to(p, root) for p in held.rglob(TEST_FILE_PATTERN))}
        out.append(one)
        try:
            for node in ast.parse(declares.read_text(encoding="utf-8")).body:
                if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) in SUITE_FILE_FIELDS + (TEST_ACTIONS,):
                    named[node.targets[0].id] = ast.literal_eval(node.value)
        except (SyntaxError, ValueError) as exc:
            one["why"] = "its %s cannot be read: %s" % (TEST_DECLARES, exc)
            continue
        wrong = [k for k in SUITE_FILE_FIELDS if not isinstance(named.get(k), (tuple, list)) or not all(isinstance(p, str) for p in named[k])]
        if wrong:
            one["why"] = "its %s names no %s as a tuple of paths at its top level" % (TEST_DECLARES, " and no ".join(wrong))
            continue
        one["files"] = tuple(p for k in SUITE_FILE_FIELDS for p in named[k])
        one["actions_in"] = named.get(TEST_ACTIONS) if isinstance(named.get(TEST_ACTIONS), str) else None
    return out


def suite_covers_path(files, path):
    """Whether a path is among the files a set of tests names: one it names, or one beneath a folder it names, a
    path ending in a slash."""
    return any(path == f or (f.endswith("/") and path.startswith(f)) for f in files)


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
def stated_actions(root, path):
    """-> the flag of each action a script states in the home's form, read from the file's text and never run: the
    first of each row of the tuple named FLAGS at its top level; None where the file holds no such tuple."""
    import ast
    try:
        body = ast.parse((Path(root) / path).read_text(encoding="utf-8")).body
    except (OSError, SyntaxError, ValueError):
        return None
    for node in body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) == TEST_ACTIONS_NAME \
                and isinstance(node.value, (ast.Tuple, ast.List)):
            flags = [row.elts[0].value for row in node.value.elts if isinstance(row, (ast.Tuple, ast.List)) and row.elts
                     and isinstance(row.elts[0], ast.Constant) and isinstance(row.elts[0].value, str)]
            return flags if len(flags) == len(node.value.elts) else None
    return None
SCRIPT_CHECK_NAMED = re.compile(r"\s*- \*\*Name:\*\* (\S+)")
CARRIED_BY_SKILL = re.compile(r"`\.ai/skills/([^`/]+)/`")


def script_check_records(root):
    """-> {a Script Check record's address (Name for older sources): the registered skills its Carried Out By names} for each Script Check record
    standing in the specs as they stand, a record in a fenced block aside."""
    out = {}
    for path in spec_text.md_files(root):
        rel = design_report_fields.rel_to(path, root)
        if not rel.startswith("specs/"):
            continue
        stands, heading = reading.lines(spec_text.read(path).replace("\r\n", "\n")), ""
        named = [None if ln.fenced else SCRIPT_CHECK_NAMED.match(ln.text) for ln in stands]
        for i, line in enumerate(stands):
            if line.kind == reading.HEADING:
                heading = line.text
            if not named[i] or not heading.rstrip().endswith("Script Checks"):
                continue
            end = next((j for j in range(i + 1, len(stands)) if named[j] or stands[j].kind == reading.HEADING), len(stands))
            held = "\n".join(ln.text for ln in stands[i:end] if not ln.fenced)
            name = named[i].group(1)
            if rel.startswith(record_checks.CHECK_DIRECTORY):
                name = reading.address(rel, reading.MARK.join(line.lineage), "Name: " + name)
            out[name] = set(CARRIED_BY_SKILL.findall(held.partition("**Carried Out By:**")[2]))
    return out


def held_by_script(files, records):
    """-> the Name of each Script Check record a script carries out: one whose Carried Out By names a skill whose
    scripts are among the script's files."""
    return sorted(name for name, skills in records.items() if any(suite_covers_path(files, f".ai/skills/{s}/scripts/{s}.py") for s in skills))


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def held_both_ways(names, rows):
    """-> [(a name, the way no test holds it)] for each action or Script Check among names that no test among rows,
    what the runner gave of each test, holds where it passes, or none where it reports. A test holds a name it names,
    among its actions or the Script Checks it cites, each way its markers say: a way's marker with no name given holds
    every name the test names that way, and one given names holds those alone."""
    out = []
    for name in names:
        naming = [r for r in rows if name in r["actions"] or name in r["script_checks"]]
        for way in TEST_WAYS:
            if not any(way in r["ways"] and (not r["ways"][way] or name in r["ways"][way]) for r in naming):
                out.append((name, way))
    return out

# @canon-spec: specs/methodology/audit-script-checks.md § Audit Script Checks
# @canon-spec: specs/methodology/code-reading-checks.md § Code Reading Checks
ENFORCING_COLUMNS = ("Section", "Enforces")


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def table_enforced(root, files, missing=None):
    """-> the sections the tables of checks enforce of each registered skill whose entry script is among a script's
    files: each citation in a Section or an Enforces column of a table holding a Check column in the skill's
    assigned methodology table or its own file. A citation of a keyed part gives the section holding it, since a unit
    and its tests cite the section."""
    out = set()
    for skill in spec_text.skill_dirs(Path(root)):
        if not suite_covers_path(files, ".ai/skills/%s/scripts/%s.py" % (skill, skill)):
            continue
        if skill in spec_text.OWNED_CHECK_TABLES:
            path, title = spec_text.OWNED_CHECK_TABLES[skill]
            source = Path(root) / path
            body = spec_text.section_at_level(spec_text.read(source), title) if source.is_file() else None
        else:
            source = Path(root) / ".ai/skills" / skill / "SKILL.md"
            body = spec_text.read(source) if source.is_file() else None
        lines = (body or "").splitlines()
        has_rows = False
        for i, line in enumerate(lines):
            cells = constructs.cells(line) if line.startswith("|") and not (i and lines[i - 1].startswith("|")) else []
            columns = [k for k, c in enumerate(cells) if c in ENFORCING_COLUMNS] if "Check" in cells else []
            for row in lines[i + 2:] if columns else []:
                if not row.startswith("|"):
                    break
                values = constructs.cells(row)
                has_rows = True
                for k in columns:
                    for citation in re.findall(r"`([^`]+)`", values[k] if k < len(values) else ""):
                        path, target, _ = spec_text.parse_citation(citation, source.relative_to(root).as_posix())
                        if target:
                            out.add(f"{path} § {target}")
        if skill in spec_text.OWNED_CHECK_TABLES and not has_rows and missing is not None:
            missing.append(f"{source.relative_to(root).as_posix()} has no populated {title} table")
    return out


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def check_units(root, files, enforced):
    """-> {the place a unit carrying out a check cites by its canon-spec annotation: the unit's file and line} for
    each such unit among a script's files: an annotation citing a Script Check record by its Name, or a section among
    enforced, the sections the script's skill's table enforces. An annotation citing any other place marks a copy of
    the canon's values and no check, and is left out."""
    out = {}
    paths = sorted({p for f in files for p in ([f] if not f.endswith("/") else
                    [design_report_fields.rel_to(q, root) for q in sorted((Path(root) / f).rglob("*.py")) if "__pycache__" not in q.parts])
                    if p.endswith(".py") and (Path(root) / p).is_file()})
    for path in paths:
        text = (Path(root) / path).read_text(encoding="utf-8")
        lines = text.split("\n")
        for number, line in project_scope.annotation_lines(text, path):
            n = number - 1
            m = spec_text.ANNOTATION.match(line) if line.startswith("#") else None
            if not m:
                continue
            cited = m.group(1)
            place = cited if cited in enforced else None
            if " § Script Checks [Name: " in cited:
                place = cited if cited.startswith(record_checks.CHECK_DIRECTORY) else spec_text.check_named(cited)
            unit = next((k for k in range(n + 1, len(lines)) if not lines[k].startswith("#")), n)
            if place and place not in out:
                out[place] = (path, unit + 1)
    return out


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def addressed_tests(root, rows, checks):
    """Join the runner's short marker names to the exact records each test cites."""
    annotations = {}
    names = {spec_text.check_named(key) for key in checks if key.startswith(record_checks.CHECK_DIRECTORY)}
    for row in rows:
        if names.isdisjoint(row["script_checks"]):
            yield row
            continue
        file = Path(root) / row["file"]
        if file not in annotations:
            annotations[file] = spec_text.test_annotations(spec_text.read(file)) if file.is_file() else {}
        unit = row["test"].partition("::")[2].partition("[")[0].replace("::", ".")
        citations = annotations[file].get(unit, ())
        references = {}
        for citation in citations:
            name = spec_text.check_named(citation)
            if citation.startswith(record_checks.CHECK_DIRECTORY) and name in row["script_checks"]:
                references.setdefault(name, []).append(citation)

        def addressed(keys):
            return [address for key in keys for address in references.get(key, [key])]

        yield dict(row, script_checks=addressed(row["script_checks"]),
                   ways={way: addressed(keys) for way, keys in row["ways"].items()})


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def coverage_problems(root, one, rows, records):
    """-> [(rule, message)] of one set of tests: its script stating no actions in the home's form, each action it
    states, each Script Check it carries out and each section its skill's table enforces that a unit of its files
    cites, that no test of the set holds both ways; and each test naming an action, a Script Check or a section its
    script does not hold."""
    where = "%s/%s" % (one["folder"], TEST_DECLARES)
    actions = stated_actions(root, one["actions_in"]) if one["actions_in"] else None
    if actions is None:
        return [(TEST_HELD_RULE, "%s names no file stating its script's actions under %s, or the file it names, %s, holds no tuple "
                 "named %s at its top level with a row to each action opening with its flag, so its actions cannot be read"
                 % (where, TEST_ACTIONS, one["actions_in"] or "none", TEST_ACTIONS_NAME))]
    checks = held_by_script(one["files"], records)
    missing = []
    enforced = table_enforced(root, one["files"], missing)
    sections = sorted(p for p in check_units(root, one["files"], enforced) if p not in records)
    mine = [r for r in rows if r["file"].startswith(one["folder"] + "/")]

    def what(name):
        return "action" if name in actions else "section" if name in sections else "Script Check"
    out = [(TEST_HELD_RULE, "the %s %s of %s is held by no test where it %s" % (what(name), name, one["script"], way))
           for name, way in held_both_ways(actions + checks + sections, mine)]
    out.extend((TEST_HELD_RULE, message) for message in missing)
    for r in mine:
        out += [(TEST_HELD_RULE, "%s names the action %s, which its script does not state" % (r["test"], a)) for a in r["actions"] if a not in actions]
        out += [(TEST_HELD_RULE, "%s cites the section %s, which no check unit of its script cites" % (r["test"], c) if reading.nested(c) else
                 "%s cites the Script Check %s, which its script does not carry out" % (r["test"], c))
                for c in r["script_checks"] if c not in checks + sections]
    return out


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]
# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]
# @canon-spec: specs/methodology/rule-checks/citing-from-code.md § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]
def tests_folder_problems(root, rows):
    """-> [(rule, message)] of the tests' folder as a whole, read from the files alone: a file kept there under
    the name of an agent instructions file; a line of the tests' code naming the canon in a comment or a docstring
    outside a spec annotation; a file of the fixtures' folder its index does not list, and one it lists
    that does not stand there; a file of the fixtures' folder that is neither the index nor a Markdown file holding
    fixtures in their form and no other text; and, rows being what the runner gave of each test, a fixture no test
    reads and a test naming a fixture that does not stand. rows None, the runner having given nothing, leaves the
    last two unread."""
    from spec_text import FIXTURES_INDEX
    folder, out = Path(root) / spec_text.TESTS, []
    standing = sorted(p for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    out += [(TEST_NO_INSTRUCTIONS_RULE, "%s carries the name of an agent instructions file" % design_report_fields.rel_to(p, root))
            for p in standing if p.name.lower() == INSTRUCTIONS_NAME.lower()]
    fixtures, index = Path(root) / spec_text.FIXTURES, Path(root) / spec_text.FIXTURES / FIXTURES_INDEX
    import code_checks
    canon = spec_text.canon_files(Path(root))
    for p in standing:
        if p.suffix == ".py" and fixtures not in p.parents:
            rel = design_report_fields.rel_to(p, root)
            out += [(TEST_CANON_NAMED_RULE, "%s line %d names the canon outside a spec annotation: %s" % (rel, n, line.strip()))
                    for n, line in code_checks.canon_named_outside_an_annotation(rel, spec_text.read(p), canon)]
    files = sorted(p.relative_to(fixtures).as_posix() for p in standing if fixtures in p.parents and p != index)
    listed = set()
    if index.is_file():
        listed, problems = spec_text.index_entries(spec_text.read(index))
        out += [(TEST_INDEX_RULE, f"{spec_text.FIXTURES}/{FIXTURES_INDEX} {problem}") for problem in problems]
    elif files:
        out.append((TEST_INDEX_RULE, "%s holds no %s" % (spec_text.FIXTURES, FIXTURES_INDEX)))
    out += [(TEST_INDEX_RULE, "%s/%s does not list %s, which stands in its folder" % (spec_text.FIXTURES, FIXTURES_INDEX, f)) for f in files if f not in listed]
    out += [(TEST_INDEX_RULE, "%s/%s lists %s, which does not stand in its folder" % (spec_text.FIXTURES, FIXTURES_INDEX, f)) for f in sorted(listed) if f not in files]
    held = {}
    for f in files:
        rel = "%s/%s" % (spec_text.FIXTURES, f)
        if not f.endswith(".md"):
            out.append((TEST_FIXTURE_FORM_RULE, "%s is neither the folder's index nor a Markdown file of fixtures" % rel))
            continue
        found, problems = spec_text.fixtures_of((fixtures / f).read_text(encoding="utf-8"))
        out += [(TEST_FIXTURE_FORM_RULE, "%s line %d: %s" % (rel, line, problem)) for line, problem in problems]
        if not found and not problems:
            out.append((TEST_FIXTURE_FORM_RULE, "%s holds no fixture" % rel))
        held[f] = [x["key"] for x in found]
    if rows is not None:
        read_ = {(f, key): r["test"] for r in rows for f, key in r["reads"]}
        out += [(TEST_FIXTURE_READ_RULE, "the fixture %s of %s/%s is read by no test" % (key, spec_text.FIXTURES, f))
                for f in sorted(held) for key in held[f] if (f, key) not in read_]
        out += [(TEST_FIXTURE_READ_RULE, "%s names the fixture %s of %s, which does not stand" % (test, key, f))
                for (f, key), test in sorted(read_.items()) if key not in held.get(f, [])]
    return out

# @canon-spec: specs/methodology/external-references.md § External References
# the registered schema of a run's report, junit-10.xsd: each element it declares, with the attributes it requires, the
# attributes it allows beside them, and the elements it may hold
JUNIT_RERUN = (("type",), ("message",), ("stackTrace", "system-out", "system-err"))
# @canon-spec: specs/methodology/external-references.md § External References
JUNIT_OUTCOME = ((), ("type", "message"), ())
# @canon-spec: specs/methodology/external-references.md § External References
JUNIT = {
    "testsuites": ((), ("name", "time", "tests", "failures", "errors"), ("testsuite",)),
    "testsuite": (("name", "tests", "failures", "errors"),
                  ("group", "time", "skipped", "timestamp", "hostname", "id", "package", "file", "log", "url", "version"),
                  ("testsuite", "properties", "testcase", "system-out", "system-err")),
    "testcase": (("name",), ("time", "classname", "group"),
                 ("skipped", "error", "failure", "rerunFailure", "rerunError", "flakyFailure", "flakyError", "system-out", "system-err")),
    "failure": JUNIT_OUTCOME, "error": JUNIT_OUTCOME, "skipped": JUNIT_OUTCOME,
    "properties": ((), (), ("property",)), "property": (("name", "value"), (), ()),
    "system-out": ((), (), ()), "system-err": ((), (), ()), "stackTrace": ((), (), ()),
    "rerunFailure": JUNIT_RERUN, "rerunError": JUNIT_RERUN, "flakyFailure": JUNIT_RERUN, "flakyError": JUNIT_RERUN,
}
# @canon-spec: specs/methodology/external-references.md § External References
JUNIT_ROOTS = ("testsuites", "testsuite")
# @canon-spec: specs/methodology/external-references.md § External References
JUNIT_TIME = re.compile(r"(([0-9]{0,3},)*[0-9]{3}|[0-9]{0,3})*(\.[0-9]{0,3})?")  # the schema's SUREFIRE_TIME
# @canon-spec: specs/methodology/external-references.md § External References
JUNIT_FAILED = ("failure", "error")


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
def junit_problems(element, top=True):
    """-> [what puts a report out of the registered schema], for an element of it and each element beneath."""
    if element.tag not in JUNIT or (top and element.tag not in JUNIT_ROOTS):
        return ["an element the schema does not declare%s: %s" % (" as a report's root" if top else "", element.tag)]
    required, allowed, holds = JUNIT[element.tag]
    out = ["%s lacks the attribute %s" % (element.tag, a) for a in required if a not in element.attrib]
    out += ["%s holds the attribute %s, which the schema does not declare of it" % (element.tag, a) for a in element.attrib if a not in required + allowed]
    if element.tag in JUNIT_ROOTS and "time" in element.attrib and not JUNIT_TIME.fullmatch(element.attrib["time"]):
        out.append("%s holds a time out of the schema's form: %s" % (element.tag, element.attrib["time"]))
    for child in element:
        out += ["%s holds %s, which the schema does not declare within it" % (element.tag, child.tag)] if child.tag not in holds else junit_problems(child, False)
    return out


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
def read_test_report(path):
    """-> ([{test, the test's name with its class before it; outcome, passed, failed or skipped; said, what a failing
    test reported; time, its seconds; attempts, any failure and retry diagnostics in report order}], the report's root element) for a run's report, or
    (None, why it cannot be read): the file not standing, no XML, or out of the registered schema."""
    import xml.etree.ElementTree as ET
    path = Path(path)
    if not path.is_file():
        return None, "the run left no report at %s" % path.name
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        return None, "the run's report is no XML: %s" % exc
    problems = junit_problems(root)
    if problems:
        return None, "the run's report is out of the registered schema: %s" % "; ".join(problems[:3])
    for suite in (element for element in root.iter() if element.tag in JUNIT_ROOTS):
        cases = list(suite.iter("testcase"))
        for field, tag in (("tests", None), ("failures", "failure"), ("errors", "error"), ("skipped", "skipped")):
            if field in suite.attrib:
                count = len(cases) if tag is None else sum(c.find(tag) is not None for c in cases)
                if suite.get(field) != str(count):
                    return None, "the run's report has inconsistent %s in suite %s" % (field, suite.get("name"))
    out = []
    for case in root.iter("testcase"):
        failed = False
        attempts = []
        for child in case:
            failed |= child.tag in JUNIT_FAILED
            if child.tag in JUNIT_FAILED + ("rerunFailure", "rerunError", "flakyFailure", "flakyError"):
                attempts.append({"kind": child.tag, "attributes": dict(child.attrib),
                                 "diagnostic": "".join(child.itertext()).strip()})
        said = "\n".join(a["diagnostic"] or a["attributes"].get("message", "") for a in attempts)
        out.append({"test": "%s::%s" % (case.attrib.get("classname", ""), case.attrib["name"]), "said": said, "time": case.attrib.get("time", ""),
                    "outcome": "failed" if failed else "skipped" if case.find("skipped") is not None else "passed"})
        if attempts:
            out[-1]["attempts"] = attempts
    return out, root

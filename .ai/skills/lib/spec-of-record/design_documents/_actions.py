"""Actions for design documents."""

import design_evidence
from pathlib import Path
import record_types
import spec_text
import os
import re
import shutil
import sys
import tempfile


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run
def show_test_coverage(value):
    """--show-test-coverage: for every script of the skills, a registered skill's entry script and each script holding a
    set of tests, what no test holds where it passes, or none where it reports: each action the script states, each
    Script Check it carries out, and each section its skill's table enforces that a unit of its files cites. A script
    holding no tests is shown too. It says of a script stating no actions in the home's form that its actions cannot be
    read. It runs no test; -> 0 whatever it shows, and 2 where the runner cannot find the tests."""
    root = design_evidence.repo_root()
    sets, records = design_evidence.script_test_suites(root), design_evidence.script_check_records(root)
    rows = []
    if sets:
        # it runs no test, so it takes no turn: it collects within a folder of its own the system makes outside the
        # project and removes that folder alone, so no run's clean-up reaches it, it clears nothing of a run's and it
        # leaves the project's files as they stood
        own = Path(tempfile.mkdtemp(prefix="spec-of-record-coverage-"))
        try:
            rows, why = design_evidence.collect_test_links(root, own)
        finally:
            shutil.rmtree(own, ignore_errors=True)
        if why:
            sys.stderr.write("--show-test-coverage: %s\n" % why)
            return 2
    print("== show-test-coverage")
    scripts = [(one["script"], one["files"] or (), one["actions_in"], [r for r in rows if r["file"].startswith(one["folder"] + "/")], True) for one in sets]
    held = [files for _, files, _, _, _ in scripts]
    for skill in spec_text.skill_dirs(root):
        entry = ".ai/skills/%s/scripts/%s.py" % (skill, skill)
        if (root / entry).is_file() and not any(design_evidence.suite_covers_path(files, entry) for files in held):
            scripts.append((skill, (".ai/skills/%s/scripts/" % skill,), entry, [], False))
    unheld = 0
    for script, files, actions_in, mine, suite in scripts:
        actions = design_evidence.stated_actions(root, actions_in) if actions_in else None
        checks = design_evidence.held_by_script(files, records)
        missing = []
        enforced = design_evidence.table_enforced(root, files, missing)
        sections = sorted(p for p in design_evidence.check_units(root, files, enforced) if p not in records)
        print("%s: %s, %d test%s" % (script, "a set of tests" if suite else "no tests", len(mine), "" if len(mine) == 1 else "s"))
        for message in missing:
            print(f"  {message}")
        if actions is None:
            print("  its actions cannot be read: %s states none in the form of %s" % (actions_in or "no file", design_evidence.TEST_ACTIONS_NAME))
        for name, way in design_evidence.held_both_ways((actions or []) + checks + sections, mine):
            unheld += 1
            what = "action" if name in (actions or []) else "section" if name in sections else "Script Check"
            print("  %s %s: held by no test where it %s" % (what, name, way))
    print("%d not held\n" % unheld)
    return 0


def show_test_times(value):
    """--show-test-times: each test of the last run of the tests with its result and its time, the slowest
    first, read from the run's report. The run is the design's where SPEC_OF_RECORD_TEST_DESIGN names one, else the
    project's; -> 0, and 2 where no report in the registered schema stands or the design is not found."""
    owner = os.environ.get("SPEC_OF_RECORD_TEST_DESIGN")
    run, shown = design_evidence.test_run_folder(design_evidence.repo_root()), spec_text.TEST_RUN
    if owner:
        design = design_evidence.design_file(owner)
        if design is None:
            return 2
        run = design_evidence.design_folder(design) / "tests"
        shown = design_evidence.rel_to(run, design_evidence.repo_root())
    cases, why = design_evidence.read_test_report(run / spec_text.TEST_REPORT)
    if cases is None:
        sys.stderr.write("--show-test-times reads %s/%s: %s\n" % (shown, spec_text.TEST_REPORT, why))
        return 2

    def seconds(case):
        try:
            return float(case["time"].replace(",", ""))
        except ValueError:
            return 0.0
    print("== show-test-times, %d test%s" % (len(cases), "" if len(cases) == 1 else "s"))
    for case in sorted(cases, key=seconds, reverse=True):
        print("%8.2f s  %-7s %s" % (seconds(case), case["outcome"], case["test"]))
    print()
    return 0


def with_script_output(raw, output):
    """-> a self-review's report text with its Script Output part replaced by output, or added where the form orders
    it."""
    lines = raw.replace("\r\n", "\n").rstrip("\n").split("\n")
    fence = "`" * max([3] + [len(m[1]) + 1 for m in re.finditer(r"^\s*(`{3,})", output, re.M)])
    part = ["## Script Output", "", fence + "text"] + output.rstrip("\n").split("\n") + [fence]
    secs = spec_text.sections("\n".join(lines))
    order = [p for p, _, _, _ in design_evidence.report_parts()]
    if "Script Output" in secs:
        h, end = secs["Script Output"]
        before, after = lines[:h], lines[end:]
    else:
        later = order[order.index("Script Output") + 1:] if "Script Output" in order else []
        at = min((secs[p][0] for p in later if p in secs), default=None)
        before, after = lines[:at], lines[at:] if at is not None else []
    return "\n\n".join(block for block in ("\n".join(before).strip("\n"), "\n".join(part),
                                          "\n".join(after).strip("\n")) if block) + "\n"


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Plans
def report_of(value):
    """-> (design, kind, count) of a report at its path in a design's folder,
    `.ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md`, its design `.ai/plans/<skill-name>/<design>.md`; or None."""
    path = Path(value).resolve()
    if len(path.parents) < 6 or not path.stem.isdigit() or path.parents[1].name != "reports" or path.parents[4].name != "tmp":
        return None
    design = path.parents[5] / "plans" / path.parents[3].name / (path.parents[2].name + ".md")
    return (design, path.parent.name, int(path.stem)) if design.is_file() else None


def folder_files(root, folder):
    """-> the files beneath a folder, each by its path from root: those version control tracks or does not ignore or,
    where root is under no version control, each file standing there."""
    listed = spec_text.tracked(root, others=True)
    if listed is None:
        base = Path(root) / folder
        listed = {p.relative_to(root).as_posix() for p in base.rglob("*") if p.is_file()} if base.is_dir() else set()
    return sorted(p for p in listed if p.startswith(folder.rstrip("/") + "/"))


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments
def left_unread(root, rep, design_rel, kept=()):
    """-> [line]: what a report of research was pointed at and did not read, told as it is handed back and as it is
    taken up, and no problem of the report. Each file beneath a folder its Assignments hold that has no verdict for a
    goal the folder was assigned, a verdict on any Area in the file counting; such a file whose text cannot be read,
    which is owed none; and each other assigned place that neither stands in its Reads nor lies in an Area. The folder
    itself is never read and takes no line."""
    fields = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}
    direct = fields.get("Assignments", "")
    reads = design_evidence.place_list(fields.get(design_evidence.OWN_READING, ""))
    areas, judged = [], {}
    for a in rep["records"]["Read Assessments"]:
        p = design_evidence.place_of(a.get("Area", ""))
        if p:
            areas.append(p)
            judged.setdefault(p[0], set()).update(v.get("Goal", "") for v in design_evidence.assessment_verdicts(a))
    out = []
    for item in direct if isinstance(direct, list) else []:
        rec = design_evidence.as_record(item)
        place, goals = design_evidence.place_of(rec.get("Place", "")), design_evidence.names_of_text(rec.get("Goals", ""))
        if not place or place[0] == design_rel:
            continue
        if place[1] is not None or place[2] is not None or not (Path(root) / place[0]).is_dir():
            if place not in reads and not design_evidence.covered(areas, place):
                held = design_evidence.evidence_fingerprint(root, (place[0], place[1], None), kept)
                out.append("%s, a place its Assignments hold, was not read%s"
                           % (design_evidence.cite(place), "" if held else ": no text can be read there"))
            continue
        for path in folder_files(root, place[0]):
            missing = [g for g in goals if g not in judged.get(path, ())]
            if not missing or path == design_rel:
                continue
            file = design_evidence.cite((path, None, None))
            if design_evidence.text_at(root, path, kept) is None:
                out.append("%s, a file of the folder %s its Assignments hold, cannot be read as text, and is owed no verdict"
                           % (file, design_evidence.cite(place)))
            else:
                out.append("%s, a file of the folder %s its Assignments hold, has no verdict for %s"
                           % (file, design_evidence.cite(place), ", ".join(missing)))
    return out

"""Archive for design documents."""

import design_evidence
import constructs
from . import _applied_history as design_applied_history
from . import _dependencies as design_dependencies
from . import _launches as design_launches
from . import _report_research as design_report_research
from . import _stamp_problems as design_stamp_problems
from pathlib import PurePosixPath
import spec_text
import contextlib
import os
import re
import shutil
import sys


# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Whether a Design Is Archived
def archive_design(value):
    """--archive-design DESIGN: archives a finished design, deleting its folder of working files,
    `.ai/tmp/<skill-name>/<design>/`, whole, then moving its design document to the `archive/` beneath its plans
    folder, which keeps its record; a deletion cut short leaves the document where it stood, for the action run again
    to finish. Where it refuses, it moves and deletes nothing. It writes no other design;
    -> 0, 1 where it refuses or the folder cannot be deleted, 2 where the design is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    design = design_evidence.as_given(design)
    if not design_evidence.is_plans_folder(design.parent):
        return design_evidence.report("archive-design, not archived", [(design.stem, design_evidence.NO_PLANS_FOLDER)])
    status = dict(design_evidence.read_design(design)[1]).get("Status", "")
    if status not in design_evidence.FINISHED:
        return design_evidence.report("archive-design, not archived", [(design.stem, "its Status is %s, and only a finished design, "
                      "complete or abandoned, is archived (%s)" % (status or "none", design_evidence.BLOCKS_RULE))])
    running, unrecorded = design_evidence.unrecorded_attempts(design.resolve())
    gaps = design_launches.activity_problems(design.resolve(), spec_text.read(design)) + ([design_evidence.VALIDATION_RUNNING] if running else unrecorded)
    if gaps:
        return design_evidence.report("archive-design, not archived", [(design.stem, p) for p in gaps])
    archived = design.parent / "archive" / design.name
    if archived.exists():
        return design_evidence.report("archive-design, not archived", [(design.stem, "an archived design already holds its name, at %s, "
                      "so neither is moved over the other" % archived.relative_to(design.parents[3]).as_posix())])
    folder = design_evidence.design_folder(design)
    shown = lambda p: p.relative_to(design.parents[3]).as_posix()
    print("== archive-design %s [%s]" % (design.stem, status))
    # the folder goes first: a deletion cut short leaves the design in its plans folder, so the action run again
    # finishes it, and no document is archived while any of its folder stands
    with contextlib.ExitStack() as locks:
        locks.callback(spec_text.take_run_turn(folder / "tests", project=design.parents[3], clean=False).free)
        if folder.exists():
            try:
                shutil.rmtree(folder, **{"onexc" if sys.version_info >= (3, 12) else "onerror": design_dependencies._clear_read_only})
            except OSError as e:
                print("its folder %s could not be deleted whole: %s\nits design document stays in its plans folder, "
                      "so run --archive-design again once nothing holds the folder open\n" % (shown(folder), e))
                return 1
            print("its folder %s deleted" % shown(folder))
        else:
            print("it had no folder under .ai/tmp/, so none was deleted")
        archived.parent.mkdir(exist_ok=True)
        os.replace(design, archived)
        print("its design document moved to %s\n" % shown(archived))
    return 0


# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles
def show_index_rows(value):
    """--show-index-rows DESIGN: each index file with a row the design's changes reach, and each file and subdirectory of
    its directory the design added, changed or removed, a subdirectory by its own index file; writes no file; -> 0, and
    2 where the design is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    root, rows = design_evidence.repo_root(), {}
    for path in sorted(design_evidence.design_changes(root, design_evidence.read_design(design)[3])):
        entry = PurePosixPath(path).parent if PurePosixPath(path).name == "index.md" else PurePosixPath(path)
        index = entry.parent / "index.md"
        if not design_evidence.is_working_file(path) and entry.name and (root / index).is_file():
            rows.setdefault(index.as_posix(), []).append((entry.name + ("/" if entry != PurePosixPath(path) else ""), (root / path).exists()))
    print("== show-index-rows " + design.stem)
    for index, entries in sorted(rows.items()):
        print(index)
        for name, stands in sorted(entries):
            print("  %s%s" % (name, "" if stands else ", removed"))
    print("%d index.md\n" % len(rows))
    return 0


# @canon-spec: specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record
def show_phase(value):
    """--show-phase DESIGN: the reports of the record of the design's current phase, with the Misses each holds and
    their number, and, over applied work, how many passes in a row over the current fixes each found a flaw; writes no
    file; -> 0, and 2 where the design is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    design = design.resolve()
    entries = design_evidence.log_entries(design_evidence.read_design(design)[3])
    applied, total = design_evidence.over_applied(entries), 0
    print("== show-phase %s\nthe %s's phase" % (design.stem, design_evidence.REVIEWS[int(applied)]))
    for path, rep in design_report_research.phase_record(design, entries, applied, design_evidence.repo_root()):
        held = sum(isinstance(m, dict) for cause in rep["records"]["Causes"] for m in cause.get("Misses") or [])
        total += held
        print("  %s: %d Misses" % (path, held))
    print("%d Misses in the phase's record" % total)
    if applied:
        print("%d passes in a row over the current fixes, each finding a flaw" % design_stamp_problems.unsuccessful_passes(entries))
    print()
    return 0


def show_validation(value):
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    name, fields, _, text = design_evidence.read_design(design)
    state, stamped, current = design_evidence.validation(text, fields)
    print("== show-validation\n%s: %s; stamped %s, content now %s\n" % (name, {"none": "never stamped"}.get(state, state), stamped or "none", current))
    return 0


def approval_stamp(text, fields):
    """Keep the original approval time when a successful recheck covers the same content."""
    return dict(fields)["Validated"] if design_evidence.validation(text, fields)[0] == "validated" else design_evidence.stamp(text)

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
CUTS_SHORT = "Cuts Short"
DIAGNOSIS_RULE = "specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]"

# @canon-spec: specs/methodology/working-files/diagnosis.md § A Diagnosis
# a diagnosis's Title fields, as its parts table gives them
DIAGNOSIS_FIELDS = ("Design", "Design Reassessment", "Flaw Set", "Earlier Diagnoses")
DIAGNOSIS_HOME = "specs/methodology/working-files/diagnosis.md"


# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def fact_values(name):
    """-> the quoted Values of a Fact the design's work states declare, a form, read from the canon of the files the
    script's own code stands in and from no file of the project it is run over."""
    body = spec_text.read(spec_text.own_files() / "specs/methodology/design-workflow/order-of-a-designs-work.md")
    m = re.search(r"- \*\*Name:\*\* %s \\\n(?:\s+\*\*[A-Za-z ]+:\*\*[^\n]*\n)*?\s+\*\*Values:\*\* ([^\n]*)" % re.escape(name), body)
    return tuple(re.findall(r'"([^"]+)"', m.group(1))) if m else ()


def diagnosis_file(design, entry_fields):
    """-> the diagnosis a `design-reassessment` entry's Diagnosis names, a path in the design's folder, given from the
    repository's root or from the folder."""
    value = entry_fields.get("Diagnosis", "").strip().strip("`")
    root, folder = design_evidence.repo_root(), design_evidence.design_folder(design)
    for path in (root / value, folder / value):
        if value and path.is_file():
            return path
    return None


def read_diagnosis(text):
    """-> (its title's fields {key: value}, its Flaws [{field: value}], its Root Causes [{field: value}], its Scope's
    fields {key: value}, the level-two headings it holds) of a diagnosis."""
    text = text.replace("\r\n", "\n")
    head = design_evidence.header_text(text)
    recs = lambda name: [{k: str(v).strip() for k, v in r} for r in design_evidence.records(design_evidence.section(text, name)) or []]
    # prose may stand between a part's fields, so every block of them is read
    fields = lambda part: {key: value for block in design_evidence.field_blocks(part) for key, value in block}
    return (fields(head) if head.startswith("# Diagnosis") else None, recs("Flaws"), recs("Root Causes"),
            fields(design_evidence.section(text, "Scope") or ""), [title for title, _ in design_evidence.level_two(text)])


def flaw_set(design, entries):
    """-> {(kind, n, Finding)} for each finding a Settlement of the design's checks keeps as a design flaw or an
    implementation flaw, read from the reports of every major version, a report cut short among them."""
    kinds = design_evidence.log_type()[2]
    return {(k, n, f) for k, n, _ in entries if design_evidence.report_fields(kinds.get(k, ()))
            for f, verdict in design_evidence.last_words(design_evidence.load_report(design, k, n)).items() if verdict in design_evidence.FLAWS}


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment
def show_flaw_set(value):
    """--show-flaw-set DESIGN: the design's flaw set, each finding as the reference a diagnosis's Flaw is keyed by, with
    the verdict it was settled at, in the order the log holds the reports; writes no file; -> 0, and 2 where the design
    is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    design = design.resolve()
    entries = design_evidence.log_entries(spec_text.read(design))
    order = {(k, n): i for i, (k, n, _) in enumerate(entries)}
    flaws = sorted(flaw_set(design, entries), key=lambda flaw: (order[flaw[:2]], flaw[2]))
    print("== show-flaw-set " + design.stem)
    for kind, n, finding in flaws:
        place = (design_evidence.rel_to(design_evidence.report_file(design, kind, n), design_evidence.repo_root()), "Findings", "Finding: " + finding)
        print("- %s: %s" % (design_evidence.cite(place), design_evidence.last_words(design_evidence.load_report(design, kind, n))[finding]))
    print("%d finding%s in the flaw set\n" % (len(flaws), "" if len(flaws) == 1 else "s"))
    return 0
FLAW_KEY = re.compile(r"([a-z-]+)/(\d+)\.md\s*(?:§[^\[]*)?\[Finding:\s*([^\]]+?)\s*\]")


# @canon-spec: specs/methodology/rule-checks/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
def diagnosis_problems(root, design, text, count, entry_fields):
    """-> problems with the diagnosis a `design-reassessment` entry whose Cause is a step back names, the entry being
    appended to the design's text as its count among its kind: one standing in the design's folder at
    `diagnosis/{n}.md`, n counting the diagnoses the design's `design-reassessment` entries name, whatever the count of
    the entry naming it; its title's fields and its parts as its form gives them, its Design Reassessment the entry
    naming it; a Flaw for each finding of its flaw set, each holding its Still Applies, its Root Cause, that Root Cause
    one the diagnosis holds, and its Why Not where it no longer applies; each Root Cause holding its fields; and its
    Scope its Question and Answer."""
    path = diagnosis_file(design, entry_fields)
    entries = design_evidence.log_entries(text)
    nth = 1 + sum(1 for k, _, f in entries if k == design_evidence.DESIGN_REASSESSMENT and "Diagnosis" in f)
    want = design_evidence.design_folder(design) / "diagnosis" / ("%d.md" % nth)
    if path is None:
        return ["the design-reassessment entry's Diagnosis names no diagnosis standing in the design's folder: %s (%s)"
                % (entry_fields.get("Diagnosis", "none"), DIAGNOSIS_RULE)]
    if path.resolve() != want.resolve():
        return ["the design-reassessment entry's Diagnosis is %s, not %s, diagnosis %d of the diagnoses the design's "
                "design-reassessment entries name (%s)" % (design_evidence.rel_to(path, root), design_evidence.rel_to(want, root), nth, DIAGNOSIS_RULE)]
    body = spec_text.read(path)
    out = []
    for label in ("Flaw", "Root Cause"):
        plural = label + "s"
        declaration_name = "A Diagnosis § " + label
        rows, errors = design_evidence.declared_type((DIAGNOSIS_HOME, declaration_name), plural, label)
        out.extend(reason for _, reason in errors)
        order = [row[0] for row in rows]
        required = [row[0] for row in rows if row[2] == "true"]
        for record in design_evidence.records(design_evidence.section(body, plural)) or []:
            names = [key for key, _ in record]
            if constructs.block_faults(names, order, required):
                out.append(constructs.block_refusal(label, names, order, required))
            for field in required:
                if not any(k == field and str(v).strip() for k, v in record):
                    out.append("%s %s holds no %s" % (label, dict(record).get(label, "?"), field))
    title, flaws, causes, scope, parts = read_diagnosis(body)
    if title is None:
        return ["%s does not open with its title, # Diagnosis (%s)" % (design_evidence.rel_to(path, root), DIAGNOSIS_RULE)]
    if list(title) != list(DIAGNOSIS_FIELDS):
        out.append(constructs.block_refusal("its title", list(title), list(DIAGNOSIS_FIELDS), DIAGNOSIS_FIELDS, owner="its form"))
    elif title["Design Reassessment"].strip("`") != "%s-%d" % (design_evidence.DESIGN_REASSESSMENT, count):
        out.append("its Design Reassessment is %s, not %s-%d, the entry naming it" % (title["Design Reassessment"], design_evidence.DESIGN_REASSESSMENT, count))
    if title.get("Design", "").strip("`") != design.stem:
        out.append("its Design must identify " + design.stem)
    if parts != ["Flaws", "Root Causes", "Scope"]:
        out.append(constructs.block_refusal("the diagnosis", parts, ["Flaws", "Root Causes", "Scope"], noun="part", owner="its form"))
    if list(scope) != ["Question", "Answer"] or not all(scope.values()):
        out.append("its Scope holds %s, not its Question and its Answer" % (", ".join(scope) or "no field"))
    keys = {c.get("Root Cause", "") for c in causes}
    if len(keys) != len(causes):
        out.append("duplicate Root Cause key")
    expected = flaw_set(design, entries)
    held = set()
    for f in flaws:
        key = f.get("Flaw", "")
        m = FLAW_KEY.search(key)
        if m:
            identity = m.group(1), int(m.group(2)), m.group(3).strip()
            place = design_evidence.place_of(key)
            source = design_evidence.rel_to(design_evidence.report_file(design, identity[0], identity[1]), root)
            if not place or place != (source, "Findings", "Finding: " + identity[2]):
                out.append("Flaw refers to a different report: " + key)
            elif identity in held:
                out.append("duplicate Flaw key: " + key)
            else:
                held.add(identity)
        else:
            out.append("invalid Flaw key: " + key)
        applies = f.get("Still Applies", "")
        if applies not in ("true", "false"):
            out.append("Flaw %s's Still Applies is neither true nor false: %s" % (key, applies or "none"))
        elif applies == "false" and not f.get("Why Not"):
            out.append("Flaw %s no longer applies, and holds no Why Not" % key)
        elif applies == "true" and "Why Not" in f:
            out.append("Flaw %s still applies, and must omit Why Not" % key)
        if not f.get("Root Cause"):
            out.append("Flaw %s holds no Root Cause" % key)
        elif not design_applied_history.valid_cause_links(f, keys):
            out.append("Flaw %s names the Root Cause %s, which the diagnosis does not hold" % (key, f.get("Root Cause")))
    out += ["it leaves out %s/%d.md [Finding: %s], a finding of its flaw set" % k
            for k in sorted(expected - held)]
    out += ["not a retained finding: %s/%d.md [Finding: %s]" % k for k in sorted(held - expected)]
    kinds = design_evidence.log_type()[2]
    reports = {design_evidence.rel_to(design_evidence.report_file(design, k, n), root) for k, n, _ in entries if design_evidence.report_fields(kinds.get(k, ()))}
    required = {design_evidence.rel_to(design_evidence.report_file(design, k, n), root) for k, n, _ in expected}
    earlier = {f["Diagnosis"].strip("`") for k, _, f in entries if k == design_evidence.DESIGN_REASSESSMENT and "Diagnosis" in f}
    for field, allowed, needed in (("Flaw Set", reports, required), ("Earlier Diagnoses", earlier, earlier)):
        value = title.get(field, "")
        paths = [] if value == "none" else re.findall(r"`([^`]+)`", value)
        if (value != "none" and (not paths or re.sub(r"`[^`]+`", "", value).strip())
                or len(paths) != len(set(paths)) or not needed <= set(paths) <= allowed):
            out.append(field + " must identify the relevant earlier records of this design")
    return ["%s: %s (%s)" % (design_evidence.rel_to(path, root), p, DIAGNOSIS_RULE) for p in out]

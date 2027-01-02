"""Archive for design documents."""

import design_evidence
import constructs
from . import _applied_history as design_applied_history
from . import _dependencies as design_dependencies
from . import _launches as design_launches
from . import _report_research as design_report_research
from . import _stamp_problems as design_stamp_problems
from pathlib import Path, PurePosixPath
import spec_text
import contextlib
import hashlib
import json
import re
import reading
import shutil
import sys


# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Whether a Design Is Archived
def archive_design(value):
    """Archive a finished design. A retry with the original path verifies the completed move before cleanup."""
    design = design_evidence.as_given(Path(value))
    archived = design.parent / "archive" / design.name
    moved = not design.exists() and archived.is_file() and (design_evidence.history_path(design).parent / "archive.json").is_file()
    source = archived if moved else design
    if design_evidence.design_file(source) is None:
        return 2
    in_plans = design_evidence.is_plans_folder(design.parent)
    status = dict(design_evidence.read_design(source)[1]).get("Status", "") if in_plans else ""
    finished = status in design_evidence.FINISHED
    retry = in_plans and (design_evidence.history_path(design).parent / "archive.json").is_file()
    gaps = []
    if finished and not retry:
        gaps = design_launches.activity_problems(design.resolve(), design_evidence.effective_text(design))
        if not design_evidence.continuation(source):
            running, unrecorded = design_evidence.unrecorded_attempts(source.resolve())
            gaps += [design_evidence.VALIDATION_RUNNING] if running else unrecorded
    try:
        if moved and in_plans:
            checked_copy(source, design_evidence.design_folder(design))
        values, rows, conditions = design_evidence.draft_decision_table(
            "Whether a Design Is Archived", "specs/methodology/working-files/design-document/what-blocks-what.md", 3)
        facts = {"Verified move?": moved and in_plans, "In a plans folder?": in_plans, "Finished?": finished,
                 "Activity unresolved?": bool(gaps), "Its name archived?": archived.exists()}
        column = "`--archive-design`"
        decision = constructs.evaluate(values, rows, conditions, [column],
                                       {k: str(v).lower() for k, v in facts.items()})[column]
    except (OSError, ValueError, KeyError, TypeError) as error:
        return design_evidence.report("archive-design, not archived", [(design.stem, str(error))])
    if decision == "refuses it, as standing in no plans folder":
        return design_evidence.report("archive-design, not archived", [(design.stem, design_evidence.NO_PLANS_FOLDER)])
    if decision == "refuses it, as not yet finished":
        return design_evidence.report("archive-design, not archived", [(design.stem, "its Status is %s, and only a finished design, "
                      "complete or abandoned, is archived (%s)" % (status or "none", design_evidence.BLOCKS_RULE))])
    if decision.startswith("refuses it until"):
        return design_evidence.report("archive-design, not archived", [(design.stem, p) for p in gaps])
    if decision == "refuses it, as an archived design already holds its name":
        return design_evidence.report("archive-design, not archived", [(design.stem, "an archived design already holds its name, at %s, "
                      "so neither is moved over the other" % archived.relative_to(design.parents[3]).as_posix())])
    if decision != ("resumes cleanup of the same archive" if moved else "archives it"):
        return design_evidence.report("archive-design, not archived", [(design.stem, "unknown archive decision")])
    folder = design_evidence.design_folder(design)
    shown = lambda p: p.relative_to(design.parents[3]).as_posix()
    print("== archive-design %s [%s]" % (design.stem, status))
    try:
        if not retry:
            validation_support(design, design_evidence.effective_text(design), folder)
        if not moved:
            checked_copy(source, folder)
    except (OSError, ValueError, KeyError, TypeError) as error:
        return design_evidence.report("archive-design, not archived", [(design.stem, str(error))])
    with contextlib.ExitStack() as locks:
        locks.callback(spec_text.take_run_turn(folder / "tests", project=design.parents[3], clean=False).free)
        if not moved:
            archived.parent.mkdir(exist_ok=True)
            if archived.exists():
                return design_evidence.report("archive-design", [(design.stem, "archive destination already exists")])
            design.rename(archived)
            print("its design document moved to %s" % shown(archived))
        if folder.exists():
            try:
                shutil.rmtree(folder, **{"onexc" if sys.version_info >= (3, 12) else "onerror": design_dependencies._clear_read_only})
            except OSError as e:
                print("its folder %s could not be deleted whole: %s\nits design document is already archived, "
                      "so run --archive-design again once nothing holds the folder open\n" % (shown(folder), e))
                return 1
            print("its folder %s deleted" % shown(folder))
        else:
            print("it had no folder under .ai/tmp/, so none was deleted")
    return 0


# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles
def show_index_rows(value):
    """List affected entries through the specs root and in other indexed directories.
    Include every surviving child for a missing required index. Write no files.
    Return 2 for a missing design and 0 on success."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    root, rows = design_evidence.repo_root(), {}
    for path in sorted(design_evidence.design_changes(root, design_evidence.read_design(design)[3])):
        if design_evidence.is_working_file(path):
            continue
        item = PurePosixPath(path)
        if not item.parts or item.is_absolute() or ".." in item.parts:
            continue
        fixture = item.parent.as_posix() == spec_text.FIXTURES
        required = item.parts[0] == "specs" or fixture
        # A missing index needs the entire surviving directory, even for a one-file change.
        for folder in ([item.parent] if fixture else item.parents):
            if not folder.parts or not (root / folder).is_dir():
                continue
            index = folder / "index.md"
            if not required and not (root / index).is_file():
                continue
            if not required and folder == item.parent and item.name == "index.md":
                continue
            entries = rows.setdefault(index.as_posix(), set())
            if not (root / index).is_file():
                entries.update((child.name + ("/" if child.is_dir() else ""), True)
                               for child in (root / folder).iterdir()
                               if child.name != "index.md" and not design_evidence.is_working_file(
                                   (folder / child.name).as_posix()))
            child = folder / item.parts[len(folder.parts)]
            if child.name != "index.md":
                label = child.name + ("/" if child != item or (root / child).is_dir() else "")
                entries.add((label, (root / child).exists()))
    actions = []
    for index, entries in sorted(rows.items()):
        held, errors = spec_text.index_entries(spec_text.read(root / index)) if (root / index).is_file() else (set(), [])
        if errors:
            actions.append((index, "check table", ", ".join(errors)))
        for name, stands in sorted(entries):
            if not errors and (name in held) != stands:
                actions.append((index, "add" if stands else "remove", name))
    print("== show-index-rows " + design.stem)
    for index, entries in sorted(rows.items()):
        print(index)
        for name, stands in sorted(entries):
            print("  %s%s" % (name, "" if stands else ", removed"))
    print("%d index.md\n" % len(rows))
    for index, action, name in actions:
        print(f"{index}: {action} {name}")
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


EVIDENCE_FOLDERS = ("reports", "research", "diagnosis", "scratch/validation", "scratch/placements")


def evidence_files(folder):
    """Fingerprint the primary receipts, not regenerated displays or test output."""
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for name in EVIDENCE_FOLDERS
            for p in sorted((folder / name).rglob("*")) if p.is_file() and p.name != "turn"}


def archive_proof(record):
    """Bind the inspection result to the verified files before temporary cleanup."""
    data = {k: v for k, v in record.items() if k != "proof"}
    return design_evidence.fingerprint([json.dumps(data, sort_keys=True)])


def checked_copy(design, folder):
    """An archive retry uses the verified copy even after partial cleanup."""
    base = design_evidence.history_path(design).parent
    kept, manifest = base / "evidence", base / "archive.json"
    text = design_evidence.effective_text(design)
    effective = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if manifest.exists():
        record = json.loads(manifest.read_text(encoding="utf-8"))
        if record.get("proof") != archive_proof(record):
            raise ValueError("changed archived validation account")
        if record.get("effective") != effective:
            raise ValueError("application history changed during archive")
        if record.get("original") != hashlib.sha256(design.read_bytes()).hexdigest() or record.get("files") != evidence_files(kept):
            raise ValueError("missing or changed archived evidence")
        if folder and any(record["files"].get(k) != v for k, v in evidence_files(folder).items()):
            raise ValueError("working evidence changed during archive")
        return record
    if folder is None:
        raise ValueError("missing archive receipt")
    expected = evidence_files(folder)
    for name in EVIDENCE_FOLDERS:
        if (folder / name).is_dir():
            shutil.copytree(folder / name, kept / name, dirs_exist_ok=True)
    if expected != evidence_files(kept):
        raise ValueError("incomplete evidence copy")
    state = design_evidence.validation(text, design_evidence.opening_fields(design_evidence.header_text(text)))
    record = dict(original=hashlib.sha256(design.read_bytes()).hexdigest(), effective=effective, files=expected, validation=list(state))
    record["proof"] = archive_proof(record)
    design_evidence.save_attempt(manifest, record)
    return record


def approval_inputs(design, text):
    """Bind the plan and eligible judgments to the files on which the decision rests."""
    root = design_evidence.repo_root()
    folder = design_evidence.design_folder(design)
    entries = design_evidence.log_entries(text)
    reads = design_evidence.read_entries(entries, design_evidence.steer_changes(text), design)
    sources = [design_evidence.report_file(design, *entries[i][:2]) for i in reads]
    from . import _comparisons
    _, earlier = _comparisons.linked_reports(design, text)
    sources += [root / rel for version in earlier.values() for rel in version]
    sources += sorted(p for p in (folder / "research" / "inputs").rglob("*") if p.is_file())
    return {"plan": design_evidence.review_basis(text, "steps"),
            "project": design_evidence.evidence_revision(root),
            "reports": {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                        if p.is_file() else None for p in sources}}


def approved_decision(design, text):
    entries = design_evidence.log_entries(text)
    # Decisions before the activity boundary have no decision-time receipt.
    changes = design_evidence.steer_changes(text)
    recent = next((e for e in reversed(entries) if design_evidence.material(e, changes) or e[0] in (design_evidence.HISTORY, "plan-approval", "entered", "plan-change",
                   "another-round", "frame-invalidated", "design-reassessment", "drafting-finished")), None)
    if not recent or recent[0] != "plan-approval":
        return None
    path = design_evidence.validation_folder(design) / (recent[2]["Entry"] + ".json")
    saved = json.loads(path.read_text(encoding="utf-8"))
    if saved["entry"] != recent[2] or saved["inputs"] != approval_inputs(design, text):
        raise ValueError("approval inputs changed since the decision")
    return saved["inputs"]


def validation_support(design, text, folder, *, current=False):
    """Verify the saved approval result against its bound support files."""
    entries = design_evidence.log_entries(text)
    for kind, _, fields in reversed(entries):
        if kind != "validation-passed":
            continue
        data = design_evidence.activity_data(fields)
        if data.get("subject") != "approval":
            continue
        key = data["value"]
        receipt = folder / "scratch" / "validation" / (key + ".recorded")
        if not receipt.is_file():
            receipt = receipt.with_suffix(".pending")
        if not receipt.is_file():
            raise ValueError("missing validation receipt " + key)
        result = json.loads(receipt.read_text(encoding="utf-8"))
        stamp = dict(design_evidence.opening_fields(design_evidence.header_text(text))).get("Validated")
        if result.get("outcome") != "passed" or result.get("purpose") != "approval" or result.get("stamp") != stamp:
            raise ValueError("damaged validation receipt " + key)
        if not isinstance(result.get("inputs"), dict) or not {"plan", "project", "reports"} <= result["inputs"].keys() or "routes" not in result:
            raise ValueError("missing validation inputs " + key)
        verify_inputs(folder, result)
        if current and result["inputs"] != approval_inputs(design, text):
            raise ValueError("validation inputs changed before approval")
        return result
    if any(k == design_evidence.HISTORY for k, _, _ in entries):
        header = design_evidence.opening_fields(design_evidence.header_text(text))
        if design_evidence.validation(text, header)[0] == "validated" and any(k == "plan-approval" for k, _, _ in entries[ next(i for i,e in enumerate(entries) if e[0] == design_evidence.HISTORY):]):
            raise ValueError("missing recorded approval validation")
    return None


def verify_inputs(folder, result):
    """Check files against the receipt before publishing or inspecting a stamp."""
    for p, digest in {**result["inputs"]["reports"], **result["routes"]}.items():
        target = folder / p
        if (not target.resolve().is_relative_to(folder.resolve()) or digest is None or not target.is_file()
                or hashlib.sha256(target.read_bytes()).hexdigest() != digest):
            raise ValueError("missing or changed validation evidence " + p)


def validation_attempts(design, text):
    """Separate completed, late and interrupted outcomes, even across a split publication."""
    folder = (design_evidence.history_path(design).parent / "evidence" / "scratch" / "validation"
              if design.parent.name == "archive" else design_evidence.validation_folder(design))
    logged = {design_evidence.activity_data(f).get("value"): k for k, _, f in design_evidence.log_entries(text)
              if k in design_evidence.VALIDATIONS}
    state = design_evidence.continuation(design)
    if not state:
        return
    pending = {p.stem for pattern in ("*.interrupted", "*.pending") for p in folder.glob(pattern)}
    for key in sorted(set(state["interrupted"]) | pending):
        if key in logged:
            continue
        path = next((p for p in folder.glob(key + ".*") if p.suffix in (".pending", ".interrupted", ".recorded")), None)
        if not path:
            print("missing validation receipt:", key)
            continue
        saved = json.loads(path.read_text(encoding="utf-8"))
        outcome = saved.get("outcome", "interrupted")
        print("late success without validation credit:" if outcome == "passed" else outcome + " validation:", key)


def show_validation(value):
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    name, fields, _, text = design_evidence.read_design(design)
    try:
        if design.parent.name == "archive":
            state, stamped, current = checked_copy(design, None)["validation"]
            folder = design_evidence.history_path(design).parent / "evidence"
        else:
            state, stamped, current = design_evidence.validation(text, fields)
            folder = design_evidence.design_folder(design)
        validation_support(design, text, folder)
        validation_attempts(design, text)
    except (OSError, ValueError, KeyError, TypeError) as error:
        return design_evidence.report("show-validation", [(design.stem, "unverified evidence: " + str(error))])
    direction = design_evidence.continuation(design)
    if direction:
        print("direction:", direction["authority"], "status:", dict(fields)["Status"])
    outcomes = [kind for kind, _, _ in design_evidence.log_entries(text) if kind in design_evidence.VALIDATIONS]
    print("last validation:", outcomes[-1] if outcomes else "no recorded attempt")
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
        if value and path.is_file() and path.resolve().is_relative_to(folder.resolve()):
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
    return (fields(head) if head.splitlines()[:1] == ["# Diagnosis"] else None, recs("Flaws"), recs("Root Causes"),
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
    entries = design_evidence.log_entries(design_evidence.read_design(design)[3])
    order = {(k, n): i for i, (k, n, _) in enumerate(entries)}
    flaws = sorted(flaw_set(design, entries), key=lambda flaw: (order[flaw[:2]], flaw[2]))
    print("== show-flaw-set " + design.stem)
    for kind, n, finding in flaws:
        place = (design_evidence.rel_to(design_evidence.report_file(design, kind, n), design_evidence.repo_root()), "Findings", "Finding: " + finding)
        print("- %s: %s" % (design_evidence.cite(place), design_evidence.last_words(design_evidence.load_report(design, kind, n))[finding]))
    print("%d finding%s in the flaw set\n" % (len(flaws), "" if len(flaws) == 1 else "s"))
    return 0
REPORT_FILE = re.compile(r"([a-z-]+)/(\d+)\.md$")


def flaw_key(value):
    """-> (the report's kind, its number, the finding's key) for a Flaw naming one finding of a report by its address,
    or None."""
    for c in reading.citations(value):
        at = REPORT_FILE.search(c.file)
        if at and len(c.part) == 1 and c.part[0][0] == ("Finding",):
            return at[1], int(at[2]), c.part[0][1]
    return None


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
        identity = flaw_key(key)
        if identity:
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

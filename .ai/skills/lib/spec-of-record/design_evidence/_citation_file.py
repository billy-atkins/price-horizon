"""Citation file for design documents."""

import reading
from . import _content_hash as design_content_hash
from . import _handback as design_handback
import search as search_api
from . import _over_applied as design_over_applied
from . import _plan_sections as design_plan_sections
from . import _report_fields as design_report_fields
from . import _research_view as design_research_view
from . import _text_at as design_text_at
from . import _vocabulary as design_vocabulary
from . import _what_paths as design_what_paths
from . import _with_version as design_with_version
from . import _workspace as design_workspace
from . import _workstack as design_workstack
from pathlib import Path
import record_types
import spec_text
import json
import re
import sys


def citation_file(path, root, target, head, kept):
    """-> (file, note): the file a reference names, found in the files as they stand; while a send-back's or a
    design reassessment's kept changes stand, head the tree before the design's changes and kept the paths they change,
    found in that tree, a file they moved or removed among them, and a working file, which the tree never holds, alone
    found as it stands."""
    if head is None:
        return design_workstack.resolve(path, root, target)
    found, note = design_workstack.resolve(path, head, target)
    if found is not None or note != "no such file":
        return found, note
    here, _ = design_workstack.resolve(path, root, target)
    if here is not None and here.relative_to(root).as_posix() not in kept:
        return here, ""
    return None, "no such file before the design's changes"


def citation_miss(target, found):
    """-> why a section is missing from a file's lineages: a wrong ancestor is a different fix from a wrong title, so
    say which."""
    leaf = reading.leaf(target)
    near = [f for f in found if reading.leaf(f) == leaf]
    return f"right title, wrong lineage: {near[0]}" if near else "no such heading"


def report(heading, problems):
    """Print a check's problems under its heading; -> its exit status."""
    print("== " + heading)
    for title, problem in problems:
        print("%s\n  %s" % (title, problem))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0


def design_file(value):
    design = Path(value)
    if not design.is_file():
        sys.stderr.write("no design document: %s\n" % value)
        return None
    return design


def standing_places(text):
    """-> each standing place a step's What names, each directory it names as created under, a path ending in a
    slash, left out."""
    dirs = {d.rstrip("/") or "." for d in design_what_paths.what_paths(text) if d.endswith("/")}
    return [p for p in design_what_paths.named_places(text) if not (p[1] is None and p[2] is None and (p[0].strip("/") or ".") in dirs)]


def reaches(a, b):
    """Whether place a reaches place b, as a What reaches an Area: a is b, lies within it or holds it, a directory
    holding each file under it and a part a keyed instance holds lying within its section."""
    return (design_report_fields.covers(a, b) or design_report_fields.covers(b, a)
            or a[0].endswith("/") and b[0].startswith(a[0])
            or b[0].endswith("/") and a[0].startswith(b[0]))


def research_reports(design, text):
    """-> [(path, report)] of the handed-off judgments the design's log names, in its order, but those read_entries
    leaves out."""
    entries = design_over_applied.log_entries(text)
    return [(design_report_fields.rel_to(design_report_fields.report_file(design, entries[i][0], entries[i][1]), design_workspace.repo_root()),
             design_over_applied.load_report(design, entries[i][0], entries[i][1])) for i in design_content_hash.read_entries(entries, design_vocabulary.steer_changes(text), design)]


def evidence_fingerprint(root, area, kept):
    """Hash the named section and its children, or the file when a verdict covers it all."""
    filename, lineage, selector = area
    if Path(filename).is_absolute() or ".." in Path(filename).parts:
        return None
    source = design_text_at.text_at(root, filename, kept)
    if source is None:
        return None
    lines = source.splitlines()
    if lineage:
        headings = spec_text.sections(source)
        if lineage not in headings:
            return None
        lines = [lines[i] for i in sorted(search_api.whole_section(headings, lineage)) if i < len(lines)]
    return design_handback.fingerprint(lines)


def directly_assigned(rep, area, goal):
    reading = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}
    if "Assignments" not in reading:
        # The previous form reserved Reads for the places the builder assigned.
        return any(design_report_fields.covers(p, area) for p in design_report_fields.place_list(reading.get(design_report_fields.OWN_READING, "")))
    assignments = reading["Assignments"]
    for item in assignments if isinstance(assignments, list) else []:
        row = design_report_fields.as_record(item)
        place = design_report_fields.place_of(row.get("Place", ""))
        if place and design_report_fields.covers(place, area) and goal in design_research_view.names_of_text(row.get("Goals")):
            return True
    return False


def search_reaches_area(search, area):
    return any(design_report_fields.covers(area, hit) for hit in design_report_fields.place_list(search.get("Places", "")))
INPUT_MARK = re.compile(r"^- Research inputs = ([0-9a-f]{64})$")
SAVED_RESEARCH = "research inputs"


def input_key(value):
    return design_handback.fingerprint([json.dumps(value, sort_keys=True, ensure_ascii=False)])


def input_mark(rep):
    for line in design_handback.part_texts(rep.get("text", "")).get(design_report_fields.HAND_BACK, []):
        if match := INPUT_MARK.fullmatch(line.strip()):
            return match[1]


def input_folder(design):
    return design_with_version.design_folder(design) / "research" / "inputs"


def recovered(folder, key):
    """Neither the inspection cache nor an unverified blob establishes an earlier input."""
    if not isinstance(key, str) or not re.fullmatch("[0-9a-f]{64}", key):
        return None
    try:
        value = json.loads((folder / (key + ".json")).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return value if input_key(value) == key else None


def keep_input(folder, value):
    key = input_key(value)
    if recovered(folder, key) is None:
        design_plan_sections.save_attempt(folder / (key + ".json"), value)
    return key

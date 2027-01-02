"""Plan parts for design documents."""

import reading
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _review_evidence as design_review_evidence
from . import _step_form as design_step_form
from . import _values_of as design_values_of
from . import _vocabulary as design_vocabulary
from . import _with_version as design_with_version
from pathlib import Path
import record_types
import spec_text
import json
import os
import re
import tempfile


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def publish_history(design, data):
    path = design_forms.history_path(design)
    current = design_forms.continuation(design)
    if current is not None:
        # Repair a split publication before advancing to the next revision.
        prior = dict(current, proof=design_forms.history_digest(current))
        if not path.is_file() or json.loads(path.read_text(encoding="utf-8")) != prior:
            save_attempt(path, prior)
        data["previous"] = prior["proof"]
    receipt = dict(data, proof=design_forms.history_digest(data))
    save_attempt(path.with_suffix(".recorded"), receipt)
    save_attempt(path, receipt)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def captured_research(text):
    """An early decision with no completed approval capture still owes the ordinary research checks."""
    fields = dict(design_forms.opening_fields(design_forms.header_text(text)))
    if fields.get("Status") in ("applying", "complete", "directed"):
        return True
    entries = design_over_applied.log_entries(text)
    if fields.get("Status") != "approved":
        return False
    if not any(e[0] == design_review_evidence.HISTORY for e in entries):
        return True  # Pre-activity approvals use their historical research format.
    if fields.get("Validated", "none") != "none":
        return True
    for kind, _, fields in reversed(entries):
        if kind in ("entered", "plan-change", "another-round", "design-reassessment", "drafting-finished"):
            break
        if kind == "validation-passed" and '"approval"' in fields.get("Activity", ""):
            return True
    return False


def validation_folder(design):
    return design_with_version.design_folder(design) / "scratch" / "validation"


def save_attempt(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        try:
            f.write(json.dumps(data).encode())
            f.flush()
            os.fsync(f.fileno())
            f.close()
            os.replace(f.name, path)
        finally:
            f.close()
            Path(f.name).unlink(missing_ok=True)


def validation_turn(design):
    import search
    lock = search.FileLock(validation_folder(design) / "turn")
    lock.take()
    return lock

# what an action other than a validation says of a validation that ended before its entry was written, naming the
# action that started it, and of one another process is running
UNRECORDED_ATTEMPT = "an earlier validation has no entry of its outcome: run %s, which records it before validating again"
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records
STARTED_BY = {"review": "--check-design", "approval": "--stamp-design"}  # each purpose of a validation, its action
VALIDATION_RUNNING = "a validation of this design is running"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def unrecorded_attempts(design):
    """-> (whether another process is validating the design now, [what to say of each action that started a validation
    which ended before its entry was written]). A validation holds the turn while it runs, so an attempt standing while
    the turn is free is one whose writer has gone. Writes no file."""
    import search
    folder, turn = validation_folder(design), None
    if not any(folder.glob("*.pending")):
        return False, []
    if (folder / "turn").is_file():
        turn = search.FileLock(folder / "turn")
        if not turn.take(wait=False):
            return True, []
    try:
        purposes = {json.loads(spec_text.read(path)).get("purpose") for path in folder.glob("*.pending")}
    finally:
        if turn:
            turn.free()
    return False, [UNRECORDED_ATTEMPT % action for action in sorted({STARTED_BY.get(p, STARTED_BY["review"]) for p in purposes})]


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts
def plan_parts(text):
    """-> the design's parts in the order the canon gives a change to them, as [(label, kind, Name, [0-based
    lines])]: its goals; its frame, each case of its
    frame's Scope then the rest of that Scope, its Assessed Areas, each principle of its Approach, then its Frame Outcomes; then
    its steps in their Depends On Steps order, each followed by its Objectives."""
    lines, found, out = text.split("\n"), spec_text.sections(text), []

    def records_in(lineage, key, field="Records"):
        if lineage not in found:
            return []
        h, end = found[lineage]
        return [(str(record_types.value_of(design_values_of.values_of(it)[key])).strip(), [h + 1 + n for n in it["lines"]])
                for it in design_field_of.records_read("\n".join(lines[h + 1:end]), field) or [] if key in design_values_of.values_of(it)]

    def framed(part, field, label):
        # a frame part's records under field, each by its Name, then the rest of the part
        noun = label.split(" ", 1)[1]
        recs = records_in(frame + part, "Name", field)
        own = {n for _, ls in recs for n in ls}
        h, end = found.get(frame + part, (0, 0))
        rest = [n for n in range(h + 1, end) if n not in own and lines[n].strip()]
        return [(noun + " " + n, noun, n, ls) for n, ls in recs] + [("the rest of the " + part, part.lower(), None, rest)]

    out += [("goal " + n, "goal", n, ls) for n, ls in records_in("Design Goals", "Name")]
    frame = "The Design Frame § "
    out += framed(*design_vocabulary.FRAME_RECORDS[0][:3])
    out += [("assessed area " + a, "area", a, ls) for a, ls in records_in(frame + "Assessed Areas", "Area")]
    out += framed(*design_vocabulary.FRAME_RECORDS[1][:3])
    out += [("frame outcome " + n, "outcome", n, ls) for n, ls in records_in(frame + "Frame Outcomes", "Name")]
    steps = [s for s in design_step_form.read_steps(text) or [] if s["name"]]
    placed, ordered = set(), []
    while len(ordered) < len(steps):
        # each step after the steps it depends on, else in the order the design holds them; a loop is reported apart
        left = [s for s in steps if s["name"] not in placed]
        needs = lambda s: set(design_step_form.names_of(s["fields"]["Depends On Steps"]) or []) - {"none"} if "Depends On Steps" in s["fields"] else set()
        ready = [s for s in left if needs(s) <= placed] or left
        ordered.append(ready[0])
        placed.add(ready[0]["name"])
    for s in ordered:
        out.append(("step " + s["name"], "step", s["name"], s["lines"]))
        out += [("step objective %s, of step %s" % (ob["name"], s["name"]), "objective", ob["name"], sorted(ob["lines"]))
                for ob in s["objectives"] if ob["name"]]
    return [p for p in out if p[3]]


def rename_reference(line, field, kind, own, old, new, design):
    """-> a line of the plan with OLD written as NEW where it names the goal or the step Objective: an item or the value
    of the field naming goals it stands under, the record's own Name where `own`, or a reference to the record. A
    reference giving a path is of this record only where the path is that of the design itself."""
    home = {"goal": "Design Goals", "objective": "Design Plan Steps"}[kind]

    def cited(m):
        # a reference is an address in a code span, read as every reader reads one
        c = reading.parse_citation(m[2])
        if not c or c.lineage[:1] != (home,) or len(c.part) != 1 or c.part[0][0][-1] != "Name" or c.part[0][1] != old:
            return m[0]
        path = c.file.lstrip("/")
        if path.endswith(".md") and not ("/" + design.resolve().as_posix()).endswith("/" + path):
            return m[0]
        opened = m[2].rindex("[")
        key = m[2][opened + 1:m[2].rindex("]")].rpartition(":")[0].strip()
        return m[1] + m[2][:opened] + "[" + key + ": " + new + "]" + m[1]
    line = reading.SPAN.sub(cited, line)
    if own:
        return re.sub(r"^(\s*- \*\*Name:\*\* `?)%s(?=`?(?: \\)?$)" % re.escape(old), lambda m: m[1] + new, line)
    if kind == "goal" and field in ("Goals", "Goal"):
        return re.sub(r"^(\s*(?:- )?(?:\*\*Goals?:\*\* )?`?)%s(?=`?(?: \\)?$)" % re.escape(old), lambda m: m[1] + new, line)
    return line

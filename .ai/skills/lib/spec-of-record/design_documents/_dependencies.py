"""Dependencies for design documents."""

import design_evidence
from . import _entries as design_entries
from . import _questions as design_questions
from . import _with_entry as design_with_entry
from pathlib import Path
import record_types
import reading
import spec_text
import datetime
import hashlib
import json
from . import _publication
import os
import re
import stat
import sys


def show_part_references(value):
    """--show-part-references DESIGN NAME: each part of the design naming or referring to the goal, case, principle, Frame
    Outcome, step or step Objective NAME names, in the order a change runs down; writes no file and decides nothing;
    -> 0, or 2 where the design or NAME is not found."""
    path, name = value
    design = design_evidence.design_file(path)
    if design is None:
        return 2
    text = spec_text.read(design).replace("\r\n", "\n")
    record = design_evidence.record_of(text)
    origin = {}
    if record:
        expanded, source, body = record
        first = next(h.line for h in reading.headings(text) if tuple(h.lineage) == ("The Design Frame", "Assessed Areas"))
        after = next(h.line for h in reading.headings(text) if tuple(h.lineage) == ("The Design Frame", "Approach"))
        end = first + body.count("\n")
        origin = {n: (source.as_posix(), n - first + 1) if n < end else (design.as_posix(), n - end + after)
                  for n in range(first, expanded.count("\n") + 2)}
        text = expanded
    lines, parts = text.split("\n"), design_evidence.plan_parts(text)
    name = name.strip().strip("`")
    target = next((p for p in parts if p[2] == name and p[1] != "area"), None)
    if target is None:
        sys.stderr.write("%s holds no goal, case, principle, Frame Outcome, step or step Objective named %s\n"
                         % (design.name, name))
        return 2
    naming = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(name))
    print("== show-part-references %s %s (%s)" % (design.stem, name, target[0]))
    count = 0
    for label, _, _, own in parts:
        if (label, own) == (target[0], target[3]):
            continue
        at = [n + 1 for n in own if naming.search(lines[n])]
        if at:
            count += 1
            locations = {}
            for number in at:
                file, physical = origin.get(number, (design.as_posix(), number))
                locations.setdefault(file, []).append(physical)
            for file, numbers in locations.items():
                prefix = file + " " if record else ""
                print("%s%s: line%s %s" % (prefix, label, "" if len(numbers) == 1 else "s", ", ".join(map(str, numbers))))
    print("%d part%s name%s or refer%s to %s\n" % (count, "" if count == 1 else "s", "s" if count == 1 else "",
                                               "s" if count == 1 else "", name))
    return 0


def plans_folder(value, heading):
    """-> the plans directory, or an exit status: 2 for a directory given that is not there or is no plans folder,
    since no design standing outside the plans folders is read as a design of the workstack, and 0 when the default
    is not there yet, since no design has been written."""
    folder = Path(value)
    if not design_evidence.is_plans_folder(folder):
        sys.stderr.write("no plans folder, a skill's plans directory under .ai/plans/: %s\n" % folder)
        return 2
    # the skill's own folder not there yet still reads the plans folders beside it
    if folder.is_dir() or (value == design_evidence.PLANS and folder.parent.is_dir()):
        return folder
    if value != design_evidence.PLANS:
        sys.stderr.write("no plans directory: %s\n" % folder)
        return 2
    print("== %s\n0 design documents: %s is not there yet\n" % (heading, folder))
    return 0


def question_keys(inventory):
    """The identity of a question is local to its owning spec."""
    if not isinstance(inventory, dict) or not isinstance(inventory.get("questions"), dict):
        raise ValueError("expected an inventory from --show-open-questions")
    keys = set()
    for owner, names in inventory["questions"].items():
        if not isinstance(owner, str) or not owner.strip() or not isinstance(names, list):
            raise ValueError(f"invalid question list for {owner}")
        if not all(isinstance(n, str) and n.strip() for n in names):
            raise ValueError(f"invalid question list for {owner}")
        keys.update((owner, name) for name in names)
        if len(names) != len(set(names)):
            raise ValueError(f"duplicate question in {owner}")
    if type(inventory.get("total")) is not int or inventory["total"] != len(keys):
        raise ValueError("question count does not match the inventory")
    return keys


def _read_inventory(path):
    return json.loads(Path(path).read_bytes(), object_pairs_hook=design_evidence.unique_evidence_fields)


def _open_questions(baseline):
    """Read the inventory and the records for the review offer in the same pass."""
    source = _read_inventory(baseline) if baseline else None
    before = question_keys(source) if baseline else None
    root = Path.cwd()
    owners, details = {}, {}
    for path in sorted(set(spec_text.indexed(root, spec_text.scope_folder(spec_text.APPLICATION_SPECS).rstrip("/")))):
        body = spec_text.read(path)
        if "Open Questions" not in spec_text.sections(body):
            continue
        records, problems = record_types.parse_records(body, "Open Questions")
        if problems:
            raise ValueError(f"{path}:{problems[0][1] + 1}: {problems[0][2]}")
        owner = path.relative_to(root).as_posix()
        names = []
        for record in records:
            fields = {key: value for key, value, _ in record}
            if not all(fields.get(key) for key in ("Name", "Open Question", "Provisional Answer", "Impacts")):
                raise ValueError(f"{path}: incomplete Open Question")
            names.append(fields["Name"])
            details[owner, fields["Name"]] = fields
        owners[owner] = sorted(names)
    inventory = {"total": sum(map(len, owners.values())), "questions": owners}
    current = question_keys(inventory)
    contents = [[owner, name, fields] for (owner, name), fields in sorted(details.items())]
    inventory["revision"] = _identity(contents)
    if before is not None:
        inventory["baseline"] = _identity(source)
        if "slice" in source:
            inventory["slice"] = source["slice"]
        inventory["added"] = sorted(current - before)
    return inventory, details


def _identity(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def _slice_paths(value):
    name, key = value
    design = design_evidence.design_file(name)
    if (not design or design.resolve().parent != Path(design_evidence.PLANS).resolve()
            or not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", key)):
        raise ValueError("expected this skill's active design and a slice name")
    folder = design_evidence.design_folder(design).resolve() / "scratch" / "questions" / key
    if folder.resolve() != folder:
        raise ValueError("indirect slice folder")
    return design, folder / "baseline.json", folder / "comparison.json"


def _save_slice(value, comparison):
    try:
        design, baseline, report = _slice_paths(value)
        inputs = [(design, design.read_bytes())]
        owner = [design.parent.name, design.stem, value[1]]
        if comparison:
            inputs.append((baseline, baseline.read_bytes()))
            inventory, _ = _open_questions(baseline)
            if inventory.get("slice") != owner:
                raise ValueError("the saved baseline belongs to another slice")
        else:
            if baseline.exists():
                saved = _read_inventory(baseline)
                question_keys(saved)
                if saved.get("slice") != owner or "revision" not in saved:
                    raise ValueError("cannot reuse this baseline")
                print("Kept", baseline, _identity(saved))
                return 0
            inventory, _ = _open_questions("")
            inventory["slice"] = owner
        path = report if comparison else baseline
        data = (json.dumps(inventory, indent=2) + "\n").encode()
        prior = path.read_bytes() if comparison and path.exists() else None
        _publication.publish(design, path, prior, data, inputs)
        print("Saved", path, "baseline", inventory["baseline"] if "baseline" in inventory else _identity(inventory))
        return 0
    except (OSError, ValueError) as error:
        print("Cannot save slice:", error, file=sys.stderr)
        return 1


def save_question_baseline(value):
    return _save_slice(value, False)


def save_question_comparison(value):
    return _save_slice(value, True)


def check_question_slice(value):
    try:
        design, baseline, report = _slice_paths(value)
        if _read_inventory(baseline).get("slice") != [design.parent.name, design.stem, value[1]]:
            raise ValueError("wrong slice")
        return check_open_question_report((baseline, report))
    except (OSError, ValueError) as error:
        print("Cannot verify slice:", error, file=sys.stderr)
        return 1


def show_open_questions(baseline):
    """List the indexed application records. An unreadable baseline is never an empty baseline."""
    try:
        inventory, _ = _open_questions(baseline)
        print(json.dumps(inventory, indent=2))
        return 0
    except (OSError, ValueError) as error:
        print(f"Cannot list open questions: {error}", file=sys.stderr)
        return 1


def check_open_question_report(value):
    """Check the saved comparison before presenting any part of the review offer."""
    baseline, report = value
    try:
        if not baseline:
            raise ValueError("expected a slice baseline")
        inventory, details = _open_questions(baseline)
        proposed = _read_inventory(report)
        keys = question_keys(proposed)
        if proposed["total"] != inventory["total"]:
            raise ValueError(f"expected {inventory['total']} open questions, found {proposed['total']}")
        if keys != details.keys() or proposed["questions"].keys() != inventory["questions"].keys():
            raise ValueError("questions grouped by owning spec do not match the current inventory")
        added = proposed.get("added")
        if (not isinstance(added, list)
                or not all(isinstance(pair, list) and len(pair) == 2 and all(isinstance(s, str) for s in pair)
                           for pair in added)
                or sorted(map(tuple, added)) != inventory["added"]):
            raise ValueError("added questions do not match the changes since the baseline")
        if proposed.get("baseline") != inventory["baseline"] or proposed.get("slice") != inventory.get("slice"):
            raise ValueError("comparison belongs to a different baseline or slice")
        if proposed.get("revision") != inventory["revision"]:
            raise ValueError("open questions changed since comparison")
    except (OSError, ValueError) as error:
        print(f"Cannot check open question report: {error}", file=sys.stderr)
        return 1

    new = set(inventory["added"])
    print("Baseline", inventory["baseline"])
    print(f"**Open questions** — {inventory['total']} outstanding, {len(new)} new")
    for owner, names in inventory["questions"].items():
        if not names:
            continue
        print(f"\n**{owner}**")
        for name in names:
            record = details[owner, name]
            label = " (new)" if (owner, name) in new else ""
            print(f"- **{name}**{label} — {record['Open Question']}")
            print(f"  - Provisional answer — {record['Provisional Answer']}")
            print(f"  - Impacts — {record['Impacts']}")
    return 0


def show_workstack(value):
    folder = plans_folder(value, "show-workstack")
    if not isinstance(folder, Path):
        return folder
    print("== show-workstack\n" + "\n".join(design_evidence.check_stack(folder)[0]) + "\n")
    return 0


def check_workstack(value):
    folder = plans_folder(value, "check-workstack")
    return folder if not isinstance(folder, Path) else design_evidence.report("check-workstack", design_evidence.check_stack(folder)[1])


# @canon-spec: specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check § What Another Design Decides
def show_design(value):
    """Show header and goals, plus the original digest, direction, authority, history path and outstanding
    blocks for frozen work. DESIGN is the design's file, or
    its name as a Depends On Designs of the skill's own plans folder names it. The design is found among those
    read_designs gives, so one standing in no plans folder, in an `archive/` beneath one among them, is not shown.
    Its header is held to its form by header_problems and its goals by sections_owed and goals_problems, the checks
    check_form makes of them: where they report, each field the design holds is still shown as far as it reads, and
    each field missing or not valid is named after them. Writes no file; -> 0 where the header and the goals hold the
    form, 1 where a field is missing or not valid or the design stands in no plans folder."""
    given = Path(value)
    by_file = given.is_file()
    folder = given.resolve().parent if by_file else Path(design_evidence.PLANS).resolve()
    name = given.stem if by_file else "; ".join(design_evidence.named(design_evidence.rename(str(value), folder.name, folder.name)))
    held = {n: (fields, sections, text) for n, fields, sections, text in design_evidence.read_designs(folder)}
    if name not in held:
        print("== show-design %s\nno design of that name stands in a plans folder, so nothing of it is shown (%s)\n"
              % (name or value, design_evidence.BLOCKS_RULE))
        return 1
    fields, sections, text = held[name]
    values = dict(fields)
    # the design's file, which gives its header's Name and Kind what they are held to: a name holding a slash is of
    # another skill's plans folder, beside this one
    design = given if by_file else Path("%s.md" % ((folder.parent if "/" in name else folder) / name))
    goals = design_evidence.section(text, "Design Goals")
    problems = design_entries.header_problems(design, fields, text)
    problems += ["it holds no Design Goals section"] if goals is None and "Design Goals" in design_entries.sections_owed(sections, values) else []
    problems += design_entries.goals_problems(goals, values)
    print("== show-design %s [%s]" % (name, values.get("Status") or "no Status"))
    state = design_evidence.continuation(design)
    if state:
        print("Frozen original:", state["original"], "authority:", state["authority"])
        print("User direction:", state["instruction"])
        print("History:", design_evidence.history_path(design))
        for block in state.get("blocks", []):
            print(block)
    for key, held_value in fields:
        print("%s: %s" % (key, held_value))
    print("Design Goals:")
    shown = [rec for rec in design_evidence.records(goals) or [] if rec] if goals is not None else []
    for rec in shown:
        print("\n".join("  %s%s: %s" % ("- " if i == 0 else "  ", k, " ".join(v.split())) for i, (k, v) in enumerate(rec)))
    if not shown:
        # goals not held as records are shown as the section holds them, `Not yet stated.` among them
        stated = " ".join(goals.split()) if goals is not None and design_evidence.records(goals) is None else ""
        print("  " + (stated or "none held"))
    if problems:
        print("Missing or not valid, so the design is old and suspect, and stays as it is until its own builder takes it up:")
        print("\n".join("  " + p for p in problems))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0


# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design
def check_design_names(value):
    """--check-design-names DESIGN: reads each name in the design's Depends On Designs from the plans folders as they
    stand, writing no file, so a misspelled name is seen before --free-design writes anything. It reports each named
    design that is finished or gone, and which of the two; the design's own Status where it is no state of a design;
    and a design standing in no plans folder, which no action works. It lists each unfinished design named, which
    blocks this one, saying so where that design's Status is no state. A finished design's names are its history, and
    none is reported; -> 0, 1 where it reports, 2 where the design is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    names = design_evidence.own_names(design)
    if names is None:
        return design_evidence.report("check-design-names " + design.stem, [(design.stem, design_evidence.NO_PLANS_FOLDER)])
    status = dict(design_evidence.read_design(design)[1]).get("Status", "")
    print("== check-design-names %s [%s]" % (design.stem, status or "no Status"))
    if status in design_evidence.FINISHED:
        print("%s, so each design its Depends On Designs names is its history, and nothing follows from it\n0 problems\n" % status)
        return 0
    statuses = {n: dict(f).get("Status", "") for n, f, _, _ in design_evidence.read_designs(design.resolve().parent)}
    for d, reading in names:
        if reading == design_evidence.UNFINISHED_NAME:
            advice = "wait for release without reopening the plan" if status == "directed" else "it is worked no further than its agreed goals and frame"
            print(("blocked by %s, unfinished%s: " + advice)
                  % (d, ", its Status %s, no state, until its own builder writes a state"
                     % (("`%s`" % statuses.get(d)) if statuses.get(d) else "missing") if design_evidence.status_unread(statuses.get(d, "")) else ""))
    own = design_evidence.status_unread(status)
    problems = ([(design.stem, own)] if own else []) + [(design.stem, "its Depends On Designs names %s, %s: %s; its foundation has changed, and --free-design frees "
                              "it before any other act on it (%s)"
                 % (d, reading, "a design of that name stands in a plans folder complete or abandoned" if reading == design_evidence.FINISHED_NAME
                    else "no design of that name stands in a plans folder", design_evidence.BLOCKS_RULE))
                for d, reading in names if reading != design_evidence.UNFINISHED_NAME]
    for title, problem in problems:
        print("%s\n  %s" % (title, problem))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0

# @canon-spec: specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
# the state each of these entries records the design moving into
STATUS_ENTERED = {"entered": "in-progress", "plan-approval": "approved", "apply": "applying"}


# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def direct_apply(value, *, waiting=(), kept=()):
    """Record the user's explicit direction before testing readiness. Repeating it resumes the same decision."""
    design = design_evidence.design_file(value[0])
    if design is None:
        return 2
    design = design.resolve()
    if not design_evidence.is_plans_folder(design.parent) or not value[1].strip():
        return design_evidence.report("direct-apply", [(design.stem, "expected an instruction and a design in a plans folder")])
    lock = design_evidence.publication_turn(design)
    try:
        state = design_evidence.continuation(design)
        if state is None:
            if waiting or kept:
                raise ValueError("only directed work can be suspended")
            raw = design.read_bytes()
            text = raw.decode("utf-8").replace("\r\n", "\n")
            header = dict(design_evidence.opening_fields(design_evidence.header_text(text)))
            entries = design_evidence.log_entries(text)
            steps = design_evidence.section(text, "Design Plan Steps") or ""
            agreed, drafted = design_evidence.activity_progress(entries, design_evidence.steer_changes(text))
            if (header.get("Status") not in ("in-progress", "approved") or
                    not re.search(r"^  - \*\*Name:\*\*", steps, re.M) or
                    (header.get("Status") != "approved" and (agreed is not True or drafted is not True))):
                raise ValueError("explicit application requires a standing plan with an agreed frame and steps")
            latest = next((e for e in reversed(entries) if e[0] in
                           ("plan-approval", "another-round", "entered", "plan-change", "steer",
                            "frame-invalidated", "design-reassessment", "drafting-finished")), None)
            if not latest or latest[0] != "plan-approval":
                text, _ = design_with_entry.with_entry(text, "plan-approval", [("Approval", "approved and apply")])
            authority = "apply-authorized-%d" % design_with_entry.next_count(text, "apply-authorized")
            text, _ = design_with_entry.with_entry(text, "apply-authorized", [])
            state = dict(identity=[design.parent.name, design.stem], original=hashlib.sha256(raw).hexdigest(),
                         revision=header.get("Version"), actor="user", instruction=value[1], authority=authority,
                         timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                         view=with_status(text, "directed"), dependencies=[], released={}, resolve_dependencies=True,
                         interrupted=[p.stem for p in design_evidence.validation_folder(design).glob("*.pending")])
            design_evidence.publish_history(design, state)
        if state.get("resolve_dependencies"):
            # This runs only after the durable freeze, including on recovery.
            from . import _inventory
            log = design_evidence.log_entries(state["view"])
            pending = _inventory.inventory_queue(log, design_evidence.steer_changes(state["view"]), state["authority"])
            gaps = [item["Entry"] + ": " + str(design_evidence.activity_data(item)["subject"]) for item in pending]
            for kind, _, fields in reversed(log):
                if kind == "validation-passed":
                    break
                if kind == "validation-failed":
                    gaps.append(fields["Entry"] + ": " + str(design_evidence.activity_data(fields)["subject"]))
            state["gaps"] = list(dict.fromkeys(gaps))
            text = state["view"]
            header = dict(design_evidence.opening_fields(design_evidence.header_text(text)))
            names = design_evidence.named(header.get("Depends On Designs", "none"))
            scope = design_evidence.frame_parts(text).get("Scope", "")
            for item in design_evidence.records_read(scope, "Reliances") or []:
                fields = design_evidence.values_of(item)
                legacy = (design_evidence.named(str(record_types.value_of(fields["Design"])))
                          if "Design" in fields else [])
                if not legacy and not waiting:
                    state["blocks"] = ["cannot identify a dependency in an earlier Reliance, supply wait=NAME"]
                    design_evidence.publish_history(design, state)
                    print(state["authority"], "directed", state["blocks"][0])
                    return 0
                names.extend(legacy)
            state.update(dependencies=list(dict.fromkeys(names)), resolve_dependencies=False)
        if waiting or kept:
            suspend_direction(design, state, waiting, kept)
            design_evidence.publish_history(design, state)
        return resume_direction(design, state)
    except (OSError, ValueError) as exc:
        return design_evidence.report("direct-apply", [(design.stem, str(exc))])
    finally:
        lock.free()


def kept_digest(path):
    """Bind retained writing to the same bytes or the same deletion."""
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "deleted"


# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def suspend_direction(design, state, waiting, kept):
    """Retain the same authorization while another design needs the project."""
    status = dict(design_evidence.read_design(design)[1]).get("Status")
    if status not in ("directed", "applying") or not waiting:
        raise ValueError("expected a live direction and wait=NAME")
    stack = {n: dict(f) for n, f, _, _ in design_evidence.read_designs(design.parent)}
    for name in waiting:
        key = design_evidence.rename(name, design.parent.name, design.parent.name)
        if key == design.stem or design_evidence.read_name(stack, key) != design_evidence.UNFINISHED_NAME:
            raise ValueError("expected another unfinished design: " + name)
        if key in state["released"]:
            state.setdefault("past_releases", []).append([key, state["released"].pop(key)])
        if name not in state["dependencies"]:
            state["dependencies"].append(name)
    root = design.parents[3]
    changes = set(design_evidence.uncommitted_changes(root))
    if status == "applying":
        edits = design_evidence.logged_places(state["view"], "user-edit") | design_evidence.logged_places(state["view"], "direct-edit")
        for path in changes & edits:
            if (root / path).resolve().is_relative_to(root):
                state.setdefault("retained", {})[path] = kept_digest(root / path)
    for path in kept:
        if status != "applying" or path not in changes or not (root / path).resolve().is_relative_to(root):
            raise ValueError("expected a changed project file from this application: " + path)
        state.setdefault("retained", {})[path] = kept_digest(root / path)
    state["view"] = with_status(state["view"], "directed")


def resume_direction(design, state):
    """Read the live project inside the publication turn. Release each name at most once."""
    text = state["view"]
    status = dict(design_evidence.opening_fields(design_evidence.header_text(text))).get("Status")
    if status != "directed":
        print("direction already recorded:", state["authority"], status)
        return 0
    own = design.parent.name
    stack = {n: dict(fields) for n, fields, _, _ in design_evidence.read_designs(design.parent)}
    blocks = ["another application: " + n for n, fields in stack.items()
              if n != design.stem and fields.get("Status") == "applying"]
    pending = []
    for name in state["dependencies"]:
        key = design_evidence.rename(name, own, own)
        if key in state["released"]:
            continue
        reason = design_evidence.read_name(stack, key)
        if reason == design_evidence.UNFINISHED_NAME:
            pending.append(name)
            blocks.append("unfinished dependency: " + name)
        else:
            state["released"][key] = reason
    text = design_evidence.dependency_view(text, pending)
    root = design.parents[3]
    edits = design_evidence.logged_places(text, "user-edit") | design_evidence.logged_places(text, "direct-edit")
    retained = state.setdefault("retained", {})
    changed = set(design_evidence.uncommitted_changes(root))
    for path in sorted(changed | retained.keys()):
        if path in retained:
            if not (root / path).resolve().is_relative_to(root) or kept_digest(root / path) != retained[path]:
                blocks.append("changed during suspension: " + path)
        elif path in edits and (root / path).resolve().is_relative_to(root):
            retained[path] = kept_digest(root / path)
        else:
            blocks.append("protect uncommitted work: " + path)
    if not blocks:
        if design_evidence.last_commit(root) is None:
            import audit_requests
            copy = design_evidence.design_folder(design) / design_evidence.APPLYING_COPY
            if not design_evidence.is_kept(copy):
                design_evidence.drop(copy)
                design_evidence.keep_others(root, copy)
                audit_requests.keep_files(root, copy, design_evidence.evidence_revision(root))
        entries = design_evidence.log_entries(text)
        if next((k for k, _, _ in reversed(entries) if k in ("apply", "apply-authorized")), None) != "apply":
            text, _ = design_with_entry.with_entry(text, "apply", [])
        text = with_status(text, "applying")
        state["retained"] = {}
    state.update(view=text, blocks=blocks)
    design_evidence.publish_history(design, state)
    print(state["authority"], "directed" if blocks else "applying")
    for block in blocks:
        print(block)
    return 0


# @canon-spec: specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
def with_status(text, status):
    """-> this design's text, its header's Status written as this state."""
    return re.sub(r"^(\*\*Status:\*\*[ \t]*)[\w-]+", lambda m: m.group(1) + status, text, count=1, flags=re.M)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def free_design(value):
    """Release ordinary dependencies or resume directed work. For a live direction, wait=NAME suspends
    writing and kept=PATH identifies the builder's protected changes.
    Return 0 on success, 1 for a path outside the plans folders or an invalid status,
    and 2 if the design is missing."""
    if isinstance(value, list):
        value, *options = value
        if options:
            if not all(arg.startswith(("wait=", "kept=")) and arg[5:] for arg in options):
                return design_evidence.report("free-design", [(value, "expected wait=NAME or kept=PATH")])
            return direct_apply([value, "resume"], waiting=[x[5:] for x in options if x.startswith("wait=")],
                                kept=[x[5:] for x in options if x.startswith("kept=")])
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    if design_evidence.directed_at(design):
        return direct_apply([value, "resume"])
    raw = design.read_bytes().decode("utf-8")
    names = design_evidence.own_names(design)
    if names is None:
        return design_evidence.report("free-design, not freed", [(design.stem, design_evidence.NO_PLANS_FOLDER)])
    text = raw.replace("\r\n", "\n")
    status = dict(design_evidence.opening_fields(design_evidence.header_text(text))).get("Status", "")
    if refusal := design_evidence.status_unread(status):
        return design_evidence.report("free-design, not freed", [(design.stem, refusal)])
    changed = [(d, reading) for d, reading in names if reading != design_evidence.UNFINISHED_NAME]
    print("== free-design %s [%s]" % (design.stem, status or "no Status"))
    if status in design_evidence.FINISHED:
        print("%s, so it is never written: each design its Depends On Designs names is its history\n" % status)
        return 0
    if not changed:
        print("its Depends On Designs names no finished or gone design, so nothing is written\n")
        return 0
    kept = [d for d, reading in names if reading == design_evidence.UNFINISHED_NAME]
    m = re.search(r"^\*\*%s:\*\*[ \t]*(.*?)([ \t]*\\)?[ \t]*$" % design_evidence.DEPENDS_ON, text, re.M)
    remaining = "; ".join(kept) or "none"
    text = text[:m.start()] + "**%s:** %s%s" % (design_evidence.DEPENDS_ON, remaining, m.group(2) or "") + text[m.end():]
    print("freed of %s; its Depends On Designs now %s" % ("; ".join("%s, %s" % c for c in changed), remaining))
    entries = design_evidence.log_entries(text)
    if not design_evidence.agreed_before(entries, len(entries)):
        if any(k == design_evidence.HISTORY for k, _, _ in entries):
            text, block = design_with_entry.with_entry(text, "dependencies-cleared", design_questions.activity_fields(design.stem, [d for d, _ in changed]))
            print(block)
        else:
            print("its goals are not agreed in its current major version, so no entry is appended: its work goes on from its Purpose\n")
        design_with_entry.write_design(design, raw, text, condition=lambda: design_evidence.own_names(design) == names)
        return 0
    cause = "%s: %s" % (design_evidence.CHANGED_FOUNDATION, "; ".join("%s %s" % c for c in changed))
    text, block = design_with_entry.with_entry(text, design_evidence.DESIGN_REASSESSMENT, [(design_evidence.CAUSE, cause)])
    blocks = [block]
    if status in ("approved", "applying"):
        text = with_status(text, STATUS_ENTERED["entered"])
        text, block = design_with_entry.with_entry(text, "entered", [("Reason", design_evidence.FREED)])
        blocks.append(block)
        print("moved back from %s to in-progress" % status)
    design_with_entry.write_design(design, raw, text, condition=lambda: design_evidence.own_names(design) == names)
    print("reassessed, its goals to agree again:\n" + "\n".join(blocks) + "\n")
    return 0


def _clear_read_only(remove, path, _):
    """Let rmtree delete a file a reader marked read-only, as Windows refuses to delete one."""
    os.chmod(path, stat.S_IWRITE)
    remove(path)

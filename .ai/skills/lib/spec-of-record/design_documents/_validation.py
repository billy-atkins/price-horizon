"""Validation for design documents."""

from . import _comparisons as design_comparisons
import reading

import design_evidence
from . import _archive as design_archive
from . import _assessments as design_assessments
from . import _entries as design_entries
from . import _launches as design_launches
from . import _questions as design_questions
from . import _with_entry as design_with_entry
import spec_text
import hashlib
import json
import os
import re


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reconcile_attempt(design, path):
    """Under the validation turn, finish one reservation exactly once."""
    item = json.loads(spec_text.read(path))
    outcome = item.get("outcome", "interrupted")
    directed = design_evidence.directed_at(design)
    raw = design.read_bytes().decode("utf-8")
    text = design_evidence.effective_text(design) if directed else raw.replace("\r\n", "\n")
    entries = design_evidence.log_entries(text)
    kind = "validation-" + outcome
    matches = [(k, design_evidence.activity_data(f).get("subject")) for k, _, f in entries
               if k in design_evidence.VALIDATIONS and design_evidence.activity_data(f).get("value") == path.stem]
    if matches and matches != [(kind, item["purpose"])]:
        raise ValueError("conflicting outcome for " + path.stem)
    if directed:
        path.replace(path.with_suffix(".recorded" if matches else ".interrupted"))
        return bool(matches)
    if not any(k == design_evidence.HISTORY for k, _, _ in entries) or design_entries.check_log(design_evidence.section(text, design_evidence.LOG) or ""):
        raise ValueError("repair the log before recovering validation " + path.stem)
    if item.get("stamp"):
        if outcome != "passed" or item.get("inputs") != design_archive.approval_inputs(design, text) or "routes" not in item:
            raise ValueError("missing or changed inputs for " + path.stem)
        design_archive.verify_inputs(design_evidence.design_folder(design), item)
    if not matches:
        fields = design_questions.activity_fields(item["purpose"], path.stem)
        if outcome == "passed" and "basis" in item:
            fields.append((design_evidence.BASIS, item["basis"]))
        text, _ = design_with_entry.with_entry(text, kind, fields)
    if item.get("purpose") == "approval" and outcome == "passed" and item.get("stamp") and design_evidence.hash_as_stamped(text, item["stamp"].split()[-1]) == item["stamp"].split()[-1]:
        text = re.sub(r"^\*\*Validated:\*\*.*$", lambda m: "**Validated:** " + item["stamp"]
                      + (" \\" if m.group(0).rstrip().endswith("\\") else ""), text, count=1, flags=re.M)
        if (design_archive.approved_decision(design, text) is not None
                and dict(design_evidence.read_design(design)[1]).get("Status") == "in-progress"
                and not design_evidence.own_names(design)):
            from . import _dependencies
            text = _dependencies.with_status(text, "approved")
    if raw.replace("\r\n", "\n") != text:
        design_with_entry.write_design(design, raw, text)
    path.replace(path.with_suffix(".recorded"))
    return True


def recover_attempts(design):
    for path in sorted(design_evidence.validation_folder(design).glob("*.pending")):
        reconcile_attempt(design, path)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-state-read-only]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: saved-validations-match]
def check_activities(value):
    """--check-activities DESIGN: the design's recorded history against its log's rules, each milestone of its work as
    the log gives it, and an earlier validation whose outcome no entry records; writes no file; -> 1 where it reports,
    0 where it reports nothing, 2 where the design is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    design = design.resolve()
    if not design_evidence.is_plans_folder(design.parent):
        return design_evidence.report("check-activities", [(design.stem, design_evidence.NO_PLANS_FOLDER)])
    try:
        _, fields, _, text = design_evidence.read_design(design)
        running, errors = design_evidence.unrecorded_attempts(design)
        if running:
            print(design_evidence.VALIDATION_RUNNING)
        state = design_evidence.continuation(design)
        if state:
            print("Frozen at", state["timestamp"], "by", state["actor"], state["authority"])
            design_archive.validation_attempts(design, text)
            errors = []
        errors += design_entries.check_log(design_evidence.section(text, design_evidence.LOG) or "") + design_launches.activity_problems(design, text)
        status = {True: "yes", False: "no", None: "unknown"}
        agreed, drafted = design_evidence.activity_progress(design_evidence.log_entries(text), design_evidence.steer_changes(text))
        print(f"frame agreed: {status[agreed]}; drafting finished: {status[drafted]}")
        if dict(fields).get("Status") not in ("complete", "abandoned"):
            changed, untold = design_comparisons.files_changed_since(design, text)
            for became, path in changed:
                print("%s since the research: %s" % (became, reading.code_span(path)))
            if untold:
                print("cannot tell which files changed after %s: no saved state of the files can be read there" % ", ".join(untold))
    except (OSError, ValueError) as error:
        errors = [str(error)]
    return design_evidence.report("check-activities", [(design.stem, p) for p in errors])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def run_validation(design, purpose):
    """Record the outcome of each validation that ended before its entry was written, then validate the design for its
    purpose, `review` or `approval`, and record this one's outcome. -> 1 where it reports, 0 where it reports nothing."""
    # a design every writing refuses, as it refuses the triage of an observation, keeps an unrecorded outcome too
    if design_evidence.directed_at(design):
        return design_evidence.report("validation", [(design.stem, "plan validation ended at explicit application")])
    refused = design_evidence.held_back(design, "observation-triaged")
    if refused:
        return design_evidence.report("validation", [(design.stem, p) for p in refused])
    folder = design_evidence.validation_folder(design)
    turn = design_evidence.validation_turn(design)
    try:
        recover_attempts(design)
        refused = design_evidence.held_back(design, "validation")
        if refused:
            return design_evidence.report("validation", [(design.stem, p) for p in refused])
        lock = design_evidence.publication_turn(design)
        try:
            if design_evidence.directed_at(design):
                return design_evidence.report("validation", [(design.stem, "interrupted by explicit application")])
            receipt = folder / (os.urandom(16).hex() + ".pending")
            original = design.read_bytes()
            name, fields, _, text = design_evidence.read_design(design)
            if original.decode("utf-8").replace("\r\n", "\n") != text:
                raise ValueError("design changed before validation")
            result = {"purpose": purpose, "original": hashlib.sha256(original).hexdigest()}
            design_evidence.save_attempt(receipt, result)
        finally:
            lock.free()
        if purpose == "approval":
            try:
                result["inputs"] = design_archive.approved_decision(design, text) or design_archive.approval_inputs(design, text)
                design_evidence.save_attempt(receipt, result)
            except (OSError, ValueError, TypeError, KeyError) as error:
                result.update(outcome="failed", failure=str(error))
                design_evidence.save_attempt(receipt, result)
                reconcile_attempt(design, receipt)
                return design_evidence.report("validation", [(name, str(error))])
        routes = {} if purpose == "approval" else None
        shown = []
        problems = design_questions.design_problems(design, approval=routes, for_review=purpose == "review", shown=shown)
        tell_the_builder(shown)
        if design.read_bytes() != original:
            raise ValueError("design changed during validation")
        stage = design_evidence.review_stage(text)
        if stage in ("proposal", "steps"):
            try:
                result["basis"] = design_evidence.review_basis(text, stage)
            except ValueError as error:
                # a frame with no case yet is one more problem to tell, beside the others found
                problems.append((name, "its design frame cannot be read whole: " + str(error)))
        if purpose == "approval":
            entries = design_evidence.log_entries(text)
            changes = design_evidence.steer_changes(text)
            latest = next((e[0] for e in reversed(entries) if design_evidence.material(e, changes) or e[0] in
                           ("plan-approval", "another-round", "entered", "plan-change",
                            "frame-invalidated", design_evidence.DESIGN_REASSESSMENT, "drafting-finished")), None)
            if stage and (stage != "steps" or (design_evidence.review_evidence(design, entries, design_evidence.steer_changes(text))[2] != result.get("basis")
                                               and latest != "plan-approval")):
                problems.append((name, "approval needs completed independent review of the current steps"))
            problems = [(k, v) for k, v in problems if not re.search(r"validation review (has )?stamped", v)]
            if "Validated" not in dict(fields):
                problems.append((name, "no Validated field to stamp"))
            if not problems:
                if design_evidence.directed_at(design):
                    result.update(outcome="passed")
                    design_evidence.save_attempt(receipt, result)
                    receipt.replace(receipt.with_suffix(".interrupted"))
                    return design_evidence.report("validation", [(name, "interrupted by explicit application")])
                if design_archive.approval_inputs(design, text) != result["inputs"]:
                    problems.append((name, "validation inputs changed during the check"))
                else:
                    design_assessments.save_routes(design, text, routes)
                    work = design_evidence.design_folder(design)
                    for path in design_evidence.receipt_paths(text):
                        if (path.is_relative_to(work) and not path.is_file()
                                and design_evidence.validation(text, fields)[0] != "validated"):
                            # An empty eligible set still has an identifiable receipt.
                            design_evidence.save_attempt(path, {})
                    result["stamp"] = design_archive.approval_stamp(text, fields)
                    result["routes"] = {p.relative_to(work).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                                        for p in design_evidence.receipt_paths(text) if p.is_relative_to(work) and p.is_file()}
        if design.read_bytes() != original:
            raise ValueError("design changed while storing the validation result")
        result["outcome"] = "failed" if problems else "passed"
        if problems:
            result["failure"] = [str(v) for _, v in problems]
        design_evidence.save_attempt(receipt, result)
        if not reconcile_attempt(design, receipt):
            return design_evidence.report("validation", problems or [(name, "interrupted by explicit application")])
        heading = ("stamp-design, not stamped" if problems else "stamp-design") if purpose == "approval" else "check-design"
        return design_evidence.report(heading, problems)
    except (ValueError, OSError) as error:
        return design_evidence.report("validation", [(design.stem, str(error))])
    finally:
        turn.free()


def check_design(value):
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    if design_evidence.directed_at(design):
        return design_evidence.report('check-design', [(design.stem, 'the plan is frozen')])
    if any(k == design_evidence.HISTORY for k, _, _ in design_evidence.log_entries(spec_text.read(design))):
        return run_validation(design.resolve(), "review")
    shown = []
    problems = design_questions.design_problems(design, shown=shown)
    tell_the_builder(shown)
    return design_evidence.report("check-design " + design.stem, problems)


# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding
def rename_part(value):
    """--rename-part DESIGN OLD NEW: once the design's Name Bindings hold the rename of a goal or a step Objective from
    OLD to NEW, writes NEW in the record's own Name and in each reference to it in the design's plan: its goals, its
    frame, its steps and its Out of Scope. It leaves the Purpose, the steers, the bindings, the log and each step's
    Drafts as they stand, and prints the lines it wrote and the lines of the plan still naming OLD, for the builder to
    read. The new text replaces the design's file whole, or the file stays as it was. -> 0, 1 where the bindings hold no
    such rename, another part of the kind already holds NEW, the design stands in no plans folder or its Status is no
    state, 2 for a usage error."""
    path, old, new = (v.strip().strip("`") for v in value)
    design = design_evidence.design_file(path)
    if design is None:
        return 2
    raw = design.read_bytes().decode("utf-8")
    refused = design_evidence.NO_PLANS_FOLDER if design_evidence.own_names(design) is None else design_evidence.status_unread(dict(design_evidence.read_design(design)[1]).get("Status", ""))
    if refused:
        return design_evidence.report("rename-part, not renamed", [(design.stem, refused)])
    original = raw.replace("\r\n", "\n")
    text = design_evidence.expanded(original)
    plan = design_evidence.read_plan(text)
    history, major = plan["name_history"], plan["major"]
    kinds = []
    for (at, kind, _), events in history.items():
        if at != major or [name for _, name in events[-2:]] != [old, new]:
            continue
        if any(name is None or since >= later for (since, name), (later, _) in zip(events, events[1:])):
            return design_evidence.report("rename-part, not renamed", [(design.stem, "conflicting or retired Name Bindings for " + old)])
        kinds.append(kind)
    if len(kinds) > 1:
        return design_evidence.report("rename-part, not renamed", [(design.stem, "ambiguous name binding")])
    if not kinds:
        return design_evidence.report("rename-part, not renamed", [(design.stem, "its Name Bindings hold no rename of a unique goal or step "
                                                    "Objective of its current major version from %s to %s" % (old, new))])
    kind = kinds[0]

    def part_names(parsed):
        # A step being drafted can name its Objective before it lists goals and outcomes.
        if kind == "goal":
            return parsed["goals"]
        return [ob["name"] for step in parsed["steps"] for ob in step["objectives"]]

    if {old, new} <= set(part_names(plan)):
        return design_evidence.report("rename-part, not renamed", [(design.stem, "another part of its plan already holds the Name " + new)])
    updated, wrote, left = renamed_text(design, text, kind, old, new)
    # A pending binding can take effect at the next plan-change. Check the edited plan's
    # current references here. Validation checks the dates against the log once recorded.
    result = design_evidence.read_plan(updated)
    owners = part_names(result)
    holders = [record for (at, bound_kind, record), events in history.items()
               if at == major and bound_kind == kind and events[-1][1] == new]
    unresolved = design_evidence.reference_problems(updated, dict(result, binding_problems=[]))
    if len(holders) != 1 or owners.count(new) != 1 or old in owners or unresolved:
        return design_evidence.report("rename-part, not renamed", [(design.stem, "incomplete rename")])
    if wrote:
        writer = design_with_entry.write_research if original != text else design_with_entry.write_design
        try:
            writer(design, raw, updated)
        except (OSError, design_evidence.ResearchError) as error:
            return design_evidence.report("rename-part, not renamed", [(design.stem, str(error))])
    print("== rename-part %s %s -> %s" % (design.stem, old, new))
    print("%d line%s written%s" % (len(wrote), "" if len(wrote) == 1 else "s", ": " + ", ".join(map(str, wrote)) if wrote else ""))
    if left:
        print("lines of the plan still naming %s: %s" % (old, ", ".join(map(str, left))))
    print()
    return 0

def renamed_text(design, text, kind, old, new):
    """Keep the same owner and historical boundaries for a new binding and a resumed rename."""
    lines, wrote, left = text.split("\n"), [], []
    headings = {n: title for title, n in design_evidence.level_two(text)}
    title = field = None
    naming = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(old))
    objectives = -1
    for n, source_line in enumerate(reading.lines(text)):
        title = headings.get(n, title)
        if source_line.fenced:
            continue
        if title not in ("Design Goals", "The Design Frame", "Design Plan Steps", "Out of Scope"):
            continue
        line = source_line.text
        key = re.match(r"(\s*(?:- )?)\*\*([^*]+):\*\*", line)
        if key:
            field, deep = key[2], len(key[1])
            objectives = deep if field == "Objectives" else -1 if deep <= objectives else objectives
        own = field == "Name" and (title == "Design Goals" if kind == "goal" else title == "Design Plan Steps" and objectives >= 0)
        lines[n] = design_evidence.rename_reference(line, field, kind, own, old, new, design)
        if lines[n] != line:
            wrote.append(n + 1)
        if naming.search(lines[n]):
            left.append(n + 1)
    return "\n".join(lines), wrote, left


def tell_the_builder(shown):
    """Print what is new since the research, which the builder judges and no check waits on."""
    for line in dict.fromkeys(shown):
        print("for the builder to judge: " + line)

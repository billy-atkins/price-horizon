"""Traces for design documents."""

import design_evidence
from . import _publication
from . import _actions as design_actions
from . import _launches as design_launches
from . import _stamp_problems as design_stamp_problems
from . import _stamped_digests as design_stamped_digests
from pathlib import Path
import spec_text
import json


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
def changed_since_stamp(root, design, design_text, entries):
    """-> the units no reading has read as they stand, or None where no self-review after the last apply keeps its
    units' digests: each unit of the design's changes, and of the files the last stamp took in, whose digest differs
    from the one the last self-review's Script Output keeps, the digest it had as that reading read it, a unit added or
    removed since among them, so a fix the reading's own settling made and an edit made while it ran or since are named
    alike. Where the user accepted the last pass's fixes as good enough after it and nothing changed since its stamp,
    none is named. The same with or without version control."""
    reviews = design_stamped_digests.applied_self_reviews(design, entries)
    if not reviews or not reviews[-1][1].is_file():
        return None
    index, path = reviews[-1]
    stamped = design_stamped_digests.stamped_units_of(path.read_text(encoding="utf-8"))
    if stamped is None:
        return None
    accepted = any(kind == "passes-choice" and fields.get("Choice") == "good enough" for kind, _, fields in entries[index + 1:])
    if accepted and not design_stamp_problems.stamp_problems(root, design_text, "self-review", entries[:index], path):
        return set()
    files = {p for p in design_evidence.design_changes(root, design_text, design.resolve()) if not design_evidence.is_working_file(p)} | {design_evidence.unit_file(u) for u in stamped}
    current = {}
    for file in files:
        current.update({u: d for u, (d, _) in design_evidence.units_of(root, file).items()})
    changed = {u for u, d in current.items() if stamped.get(u) != d}
    return changed | {u for u in stamped.keys() - current.keys() if stamped[u] is not None}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over
# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply
# @canon-spec specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def prepare_assignment(value):
    """--prepare-assignment DESIGN-OR-REPORT: writes an applied self-review's or a pass's independent assignment beside its
    report, its Revision the digest of each of its units, its Scope the files holding them and its Judgments the units
    independent_readings gives, with the fixture comparisons owed_script_comparisons keeps of them under Skill form:
    touched_units for the first self-review over the applied work, and for each pass after it the units
    changed_since_stamp names, those no reading has read as they stand. It writes the same into the report as its
    starting Check Inventory, where the report does not stand yet. Leaves an assignment already written, and a report
    already standing, as they are; -> 0, 1 where the report is no self-review over applied work."""
    report_path = Path(value[0] if isinstance(value, (list, tuple)) else value)
    root = design_evidence.repo_root()
    if design_evidence.is_plans_folder(report_path.parent):
        plan = design_evidence.design_file(str(report_path))
        if plan is None:
            return 2
        logged = design_evidence.log_entries(spec_text.read(plan))
        number = 1 + max((n for kind, n, _ in logged if kind == "self-review"), default=0)
        report_path = design_evidence.report_file(plan.resolve(), "self-review", number)
    found = design_actions.report_of(str(report_path))
    if found is None or found[1] != "self-review":
        return design_evidence.report("prepare-assignment " + str(report_path), [(str(report_path), "takes a self-review's report at its path in a design's folder")])
    design, _, _ = found
    text = spec_text.read(design).replace("\r\n", "\n")
    entries = design_evidence.log_entries(text)
    if not design_evidence.over_applied(entries):
        return design_evidence.report("prepare-assignment " + design_evidence.rel_to(report_path, root), [(design.stem, "the design's apply has not begun: a self-review before it reads the plan")])
    assignment = report_path.with_suffix(".assignment.json")
    if assignment.is_file():
        if not report_path.exists():
            try:
                saved = json.loads(assignment.read_bytes(), object_pairs_hook=design_evidence.unique_evidence_fields)
                if set(saved) != {"revision", "scope", "judgments"}:
                    raise ValueError("incomplete assignment")
                design_evidence.start_inventory(report_path, saved)
            except (KeyError, OSError, ValueError) as error:
                return design_evidence.report("prepare-assignment", [(str(assignment), str(error))])
        print("== prepare-assignment %s\nkept as written: %s" % (design_evidence.rel_to(report_path, root), design_evidence.rel_to(assignment, root)))
        return 0
    reviews = design_stamped_digests.applied_self_reviews(design, entries)
    changed = changed_since_stamp(root, design, text, entries) if reviews else None
    previous = design_stamped_digests.stamped_units_of(reviews[-1][1].read_text(encoding="utf-8")) if changed is not None else None
    owed = changed if changed is not None else {u for units in design_stamped_digests.touched_units(root, text, design.resolve()).values() for u in units}
    revision, scope = {}, sorted({design_evidence.unit_file(u) for u in owed})
    for path in scope:
        here = {u: d for u, (d, _) in design_evidence.units_of(root, path).items()}
        revision.update({u: here.get(u) for u in owed if design_evidence.unit_file(u) == path})
    judgments = design_evidence.independent_readings(root, scope, set(owed), previous=previous)
    if "Skill form" in judgments:
        _, comparisons, issue = design_evidence.scoped_script_cases(root, report_path.resolve(), scope)
        if issue:
            return design_evidence.report("prepare-assignment " + design_evidence.rel_to(report_path, root), [(design.stem, issue)])
        judgments["Skill form"] |= design_evidence.owed_script_comparisons(comparisons, owed)
    judgments = {key: sorted(units) for key, units in judgments.items()}
    manifest = {"revision": revision, "scope": scope, "judgments": judgments}
    _publication.publish(design, assignment, None, (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode())
    started = design_evidence.start_inventory(report_path, manifest)
    print("== prepare-assignment %s\nwrote %s: %d units in %d files" % (design_evidence.rel_to(report_path, root), design_evidence.rel_to(assignment, root), len(owed), len(scope)))
    print("wrote them into the report as its Check Inventory" if started else "left the report as it stands")
    return 0


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
def check_self_review(value):
    """--check-self-review DESIGN: run before a post-apply review starts, as awaiting the commit is entered and as the
    user's approval of the commit is acted on; refuses where the design's log, after its last apply entry, holds no
    self-review entry, or where the work as it stands holds a unit no reading has read, a fix no pass read or the
    user's edit, naming each unit changed_since_stamp gives, so the work goes to the passes first; writes no file;
    -> 0, 1 where it refuses, 2 where the design is not found."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    text = design.read_bytes().decode("utf-8").replace("\r\n", "\n")
    entries = design_evidence.log_entries(text)
    problems = applied_reading_problems(design, text, entries)
    problems.extend(design_launches.activity_problems(design, text, for_review=True))
    # one action makes the check before the post-apply review and before the commit; the refusal names both rules
    rules = "%s; %s" % (design_stamped_digests.ORDER_RULE, design_stamped_digests.COMMIT_RULE)
    return design_evidence.report("check-self-review " + design.stem, [(design.stem, "%s (%s)" % (p, rules)) for p in problems])


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
def applied_reading_problems(design, text, entries):
    root = design_evidence.repo_root()
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    reviews = design_stamped_digests.applied_self_reviews(design, entries)
    problems = []
    if not applies:
        problems.append("its log holds no apply entry, so there is no applied work for a post-apply review to read")
    elif not reviews:
        problems.append("its log holds no self-review entry after its last apply entry: make the self-review of the "
                        "applied work before the post-apply review starts")
    else:
        i, path = reviews[-1]
        changed = changed_since_stamp(root, design, text, entries) or set()
        if changed or not path.is_file() or design_stamp_problems.stamp_problems(root, text, "self-review", entries[:i], path):
            problems.append("the applied work holds changes no reading has read since its last self-review, "
                            "self-review-%d: prove them by passes at proving the fixes before going on" % entries[i][1])
            problems.extend("changed since it was read: " + u for u in sorted(changed))
    return problems

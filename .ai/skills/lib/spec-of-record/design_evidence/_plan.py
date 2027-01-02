"""Plan for design documents."""

from dataclasses import dataclass
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _part_span as design_part_span
from . import _research_record
from . import _step_form as design_step_form
from . import _values_of as design_values_of
from . import _vocabulary as design_vocabulary
from pathlib import Path
from pathlib import PurePosixPath
import record_types
import spec_text
import collections
import os
import re


def read_plan(text):
    """-> the design's keyed parts by their Names, read from its records: {"goals": [Name], "cases": {Name: [goal]},
    "principles": {Name: [goal]}, "outcomes": {Name: [goal]},
    "steps": [step as read_steps gives it], "objectives": {Name: (step, its Goals, its Upholds Frame Outcomes)}, "areas":
    [(Area, [Impact], Assessment)], "whole": whether each step and each Objective holds its type's fields, "major": the
    design's major version, "name_history": the names each goal and Objective held, "binding_problems": problems with
    its Name Bindings}."""
    rows = design_field_of.records_read(design_part_span.section(text, "Design Goals")) or []
    values = map(design_values_of.values_of, rows)
    goals = [str(record_types.value_of(row["Name"])).strip() for row in values if "Name" in row]
    frame = _research_record.frame_parts(text)
    areas = []
    # the frame's named parts, each read by its Name with the goals it rests on: its cases, its principles and its
    # Frame Outcomes
    framed = {}
    for part, field in [(p, f) for p, f, _, _ in design_vocabulary.FRAME_RECORDS] + [(design_vocabulary.OUTCOMES, "Records")]:
        framed[part] = {}
        for it in design_field_of.records_read(frame.get(part), field) or []:
            v = design_values_of.values_of(it)
            if "Name" in v:
                framed[part][str(record_types.value_of(v["Name"])).strip()] = design_step_form.names_of(v["Goals"]) or [] if "Goals" in v else []
    outcomes = framed[design_vocabulary.OUTCOMES]
    for it in design_field_of.records_read(frame.get(design_vocabulary.AREAS)) or []:
        v = design_values_of.values_of(it)
        if "Area" in v:
            areas.append((str(record_types.value_of(v["Area"])).strip(),
                          design_step_form.names_of(v["Impact"]) or [] if "Impact" in v else [],
                          str(record_types.value_of(v["Assessment"])).strip() if "Assessment" in v else ""))
    steps, objectives = design_step_form.read_steps(text) or [], {}
    (fields, required, _), ob_fields = design_forms.plan_type("Design Plan Steps"), design_forms.plan_type("Step Objectives")[0]
    whole = bool(steps)
    for step in steps:
        whole = whole and design_step_form.typed(step["item"], fields, required) and bool(step["objectives"])
        for ob in step["objectives"]:
            v = ob["fields"]
            whole = whole and list(v) == list(ob_fields)
            if ob["name"] and "Goals" in v and "Upholds Frame Outcomes" in v:
                objectives[ob["name"]] = (step["name"], design_step_form.names_of(v["Goals"]) or [], design_step_form.names_of(v["Upholds Frame Outcomes"]) or [])
    plan = {"goals": goals, "cases": framed["Scope"], "principles": framed["Approach"], "outcomes": outcomes,
            "steps": steps, "objectives": objectives, "areas": areas, "whole": whole}
    plan["name_history"], plan["binding_problems"] = design_step_form.name_history(text, plan)
    return plan


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def reference_problems(text, plan):
    """-> problems with the references within a design, the References check a design's record is held to: its Name
    Bindings; no Name taken by two kinds of part; the Goals of each case, principle, Frame Outcome and step Objective,
    each Objective's Upholds Frame Outcomes and each step's Depends On Steps, naming parts the design holds; each goal
    served by a step Objective and each Frame Outcome upheld by one, once each step and each Objective holds its type's
    fields; and no step depending on itself through the steps it depends on, nor standing before one of them."""
    problems = list(plan["binding_problems"])
    goals, outcomes = plan["goals"], plan["outcomes"]
    steps = [s["name"] for s in plan["steps"] if s["name"]]
    kinds = collections.defaultdict(list)
    for kind, names in (("a goal", goals), ("a case", plan["cases"]), ("a principle", plan["principles"]),
                        ("a frame outcome", outcomes), ("a step", steps), ("a step objective", plan["objectives"])):
        for n in dict.fromkeys(names):
            kinds[n].append(kind)
    problems += ["the Name %s is taken by %s, where one part of the design takes a Name" % (n, " and ".join(k))
                 for n, k in kinds.items() if len(k) > 1]
    for noun, held in (("case", plan["cases"]), ("principle", plan["principles"]), ("frame outcome", outcomes)):
        for name, named_goals in held.items():
            problems += ["%s %s's Goals names %s, no goal the design holds" % (noun, name, g) for g in named_goals if g not in goals]
    depends = {}
    for s in plan["steps"]:
        field = s["fields"].get("Depends On Steps")
        depends[s["name"]] = (design_step_form.names_of(field) or []) if field is not None else []
        problems += ["design plan step %s's Depends On Steps names %s, no step the design holds" % (s["name"], d)
                     for d in depends[s["name"]] if d not in steps]
    for name, (_, named_goals, upholds) in plan["objectives"].items():
        problems += ["step objective %s's Goals names %s, no goal the design holds" % (name, g) for g in named_goals if g not in goals]
        problems += ["step objective %s's Upholds Frame Outcomes names %s, no Frame Outcome the design holds" % (name, o)
                     for o in upholds if o not in outcomes]
    if plan["whole"]:
        served = {g for _, gs, _ in plan["objectives"].values() for g in gs}
        upheld = {o for _, _, os in plan["objectives"].values() for o in os}
        problems += ["goal %s is served by no step Objective naming it" % g for g in goals if g not in served]
        problems += ["frame outcome %s is upheld by no step Objective naming it" % o for o in outcomes if o not in upheld]
    reported = set()

    def cycle(n, path):
        if n in path:
            return path[path.index(n):] + [n]
        for d in depends.get(n, []):
            hit = cycle(d, path + [n])
            if hit:
                return hit
        return None
    for n in steps:
        hit = cycle(n, [])
        if hit and frozenset(hit) not in reported:
            reported.add(frozenset(hit))
            problems.append("Depends On Steps runs in a cycle: " + " -> ".join(hit))
    order = {n: i for i, n in enumerate(steps)}
    problems += ["design plan step %s stands before %s, a step it depends on" % (n, d)
                 for n in steps for d in depends.get(n, []) if d != n and order.get(d, -1) > order[n]]
    return problems

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the fields holding sub-scopes, each a list of Sub-scopes
SUB_SCOPE_FIELDS = ("Settled Sub-scopes",)

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the field naming the kind of the audit an audit's entry settles
AUDIT_KIND = "Audit Kind"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
def sub_scope_problems(an, kind, field, value):
    """-> problems with a field holding sub-scopes: each of its semicolon-separated items a sub-scope an audit of the
    specs is given, taken one at a time."""
    given = spec_text.run_sub_scopes()
    return ["%s %s entry's %s names %s, not one of %s" % (an, kind, field, item or "nothing", ", ".join(given))
            for item in (s.strip() for s in value.split(";")) if item not in given]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@dataclass
class Attempt:
    entry: str
    audit: str
    path: str | None
    scope: tuple[str, ...]
    outcome: str | None = None
    triage: int | None = None
    targeted: bool = False
    unanswered: int | None = None
    choice: str | None = None
    selection: list | None = None
    first: str | None = None
    position: int = 0
    fresh: bool = False
    predecessor: str | None = None
    fresh_reference: str | None = None

    @property
    def remaining(self):
        return self.selection[self.position + 1:] if self.selection else []

    @property
    def pending(self):
        return self.triage is None and self.outcome in (None, "audit-completed") and self.choice in (None, "accept")

    @property
    def bars_bypass(self):
        """An attempt requested or returned bars a bypass of its audit. One returned unfinished, whose choice the
        user has yet to make, bars none."""
        return self.pending and not (self.unanswered and self.choice is None)

    @property
    def kind(self):
        return design_forms.TRIAGE if self.path else self.entry.rsplit("-", 1)[0]

    # @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
    # @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
    def answer(self, kind, number, audit, path, choice=None, unanswered=None):
        entry = f"{kind}-{number}"
        if (audit, path) != (self.audit, self.path):
            raise ValueError(f"{entry} conflicts with the Audit or Audit Report of {self.entry}")
        if kind == design_forms.TRIAGE:
            if self.outcome != "audit-completed" or self.triage is not None:
                raise ValueError(f"{entry} requires a completed request awaiting triage: {self.entry}")
            if self.unanswered and self.choice != "accept":
                raise ValueError(f"{entry} triages {self.entry}, handed back with {self.unanswered} judgments unanswered, "
                                 f"with no {design_forms.UNFINISHED_CALL} entry holding the Audit Choice accept")
            self.triage = number
        elif kind == design_forms.UNFINISHED_CALL:
            if self.outcome != "audit-completed" or not self.unanswered or self.choice or self.triage is not None:
                raise ValueError(f"{entry} requires a request handed back with judgments unanswered and no choice yet: {self.entry}")
            self.choice = choice
        elif self.outcome:
            raise ValueError(f"{self.entry} already has an outcome: {self.outcome}")
        else:
            self.outcome, self.unanswered = kind, unanswered


@dataclass(frozen=True)
class Bypass:
    entry: str
    audit: str


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def report_destinations(skill, path):
    """The report and its companion, in the folder of the audit's own skill, checked without consulting the filesystem
    during replay."""
    folder = ".ai/tmp/%s/" % skill
    if not path.startswith(folder) or any(
            part in ("", ".", "..") or part.endswith(".") or re.search(r'[\\:*?"<>|\x00-\x20\x60]', part)
            for part in path.split("/")):
        raise ValueError("Audit Report must name a repository-relative file under %s: %s" % (folder, path))
    report_path = PurePosixPath(path)
    return report_path, report_path.with_suffix(".assignment.json")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def audit_destination(root, skill, path, fresh=False):
    """Verify the live destination at dispatch, hand-back or use. An alias cannot redirect either file."""
    root = Path(root).resolve()
    report_path, assignment = report_destinations(skill, path)
    for relative in (report_path, assignment):
        target = root / relative
        if target.resolve() != target:
            raise ValueError("audit destination aliases another path: " + str(relative))
        if fresh and os.path.lexists(target):
            raise ValueError("audit report or assignment already exists: " + str(relative))
        if fresh and any(os.path.lexists(p) and not p.is_dir() for p in target.parents):
            raise ValueError("audit destination is not writable under a file: " + str(relative))
    if not fresh and not (root / report_path).is_file():
        raise ValueError("missing audit run " + path)
    return root / report_path

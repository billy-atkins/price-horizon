"""Track open, lapsed and repeated reviews from the design log."""

import design_evidence
import constructs
from . import _coverage as design_coverage
from . import _fold_verdicts as design_fold_verdicts
from . import _inventory as design_inventory
from . import _lineage as design_lineage
from . import _report_research as design_report_research
from . import _review_basis as design_review_basis
import record_types


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
class Launches:
    """A design's review launches, read entry by entry from its history boundary: each launch still open, by its
    assignment, as (its entry, whether its start was earned); each review that lapsed; each lapse the user acknowledged
    and has not decided, by the acknowledgement's entry; and each kind of review a repeat is owed of. `outstanding`
    holds the occurrences already there at the boundary, whose reviews have not lapsed."""

    def __init__(self, blocked=False, outstanding=(), design=None):
        self.design = design
        self.blocked, self.outstanding = blocked, set(outstanding)
        self.open, self.lapses, self.acknowledged, self.repeat = {}, set(), {}, set()

    def read(self, prior, entry):
        """-> the problems an entry shows with a launch, given the entries before it."""
        kind, _, fields = entry
        key, data = fields.get("Entry"), design_evidence.activity_data(fields)
        subject, value = data.get("subject"), data.get("value")
        problems = []
        if (kind == "apply-authorized" and self.design and key
                and key == design_evidence.directed_at(self.design)):
            # Only the user's recorded interruption closes plan decisions. Keep the
            # original events and all post-apply obligations for the independent review.
            self.lapses = {s for s in self.lapses if not s.startswith("independent-review-")}
            self.acknowledged = {k: s for k, s in self.acknowledged.items()
                                 if not s.startswith("independent-review-")}
            self.repeat.discard("independent-review")
        if kind == "review-started" and isinstance(subject, str):
            review, _, number = subject.rpartition("-")
            expected = 1 + sum(k == review for k, _, _ in prior)
            if (review not in design_evidence.REVIEWS or number != str(expected)
                    or subject in self.open or any(f.get("Entry") == subject for _, _, f in prior)):
                problems.append(f"{key}: invalid or already active review assignment")
                return problems
            if value is None:
                phase = design_report_research.phase_start(prior, design_evidence.over_applied(prior))
                previous = next((f for k, _, f in reversed(prior[phase:]) if k in (*design_review_basis.READINGS, "plan-change")), {})
                matches = (design_evidence.ACTIVITY not in previous and previous.get("Entry", "").startswith("self-review-")
                           and previous.get("Design Version") == fields.get("Design Version"))
            else:
                _, proof = design_review_basis.reading_before(prior, "self-review")
                matches = proof and value == proof
            earned = matches and not design_review_basis.step_back_due(prior, self.blocked, self.design)
            self.open[subject] = (key, bool(earned))
        elif kind == "review-stopped" and data:
            assignment = next((a for a, launch in self.open.items() if launch[0] == subject), None)
            if assignment is None:
                problems.append(f"{key}: no live launch for {subject}")
            else:
                del self.open[assignment]
        elif kind in design_evidence.REVIEWS:
            launch = self.open.pop(key, None)
            if (not launch or not launch[1]) and "review-started:" + key not in self.outstanding:
                self.lapses.add(key)
            elif launch and launch[1]:
                self.repeat.discard(kind)
        elif kind == "review-lapse-acknowledged" and data:
            if subject not in self.lapses or not isinstance(value, str):
                problems.append(f"{key}: expected a witnessed review lapse and the user's acknowledgement")
            else:
                self.lapses.remove(subject)
                self.acknowledged[key] = subject
        elif kind == "review-lapse-decided" and data:
            if (subject not in self.acknowledged or not isinstance(value, list) or len(value) != 2
                    or value[1] not in ("repeat", "continue")):
                problems.append(f"{key}: expected a pending acknowledgement, the user's words and repeat or continue")
            else:
                review = self.acknowledged.pop(subject)
                if value[1] == "repeat":
                    self.repeat.add(review.rsplit("-", 1)[0])
        return problems


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def lapse_undecided(entries, blocked=False, design=None):
    """Whether a review of the design has lapsed and the user has not yet acknowledged the lapse, or not yet chosen how
    to proceed. A log with no history boundary shows no lapse."""
    start = next((i for i, e in enumerate(entries) if e[0] == design_evidence.HISTORY), None)
    if start is None:
        return False
    values = design_evidence.activity_data(entries[start][2]).get("value")
    launches = Launches(blocked, values[3:] if isinstance(values, list) else (), design)
    for i in range(start + 1, len(entries)):
        launches.read(entries[:i], entries[i])
    return bool(launches.lapses or launches.acknowledged)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def readiness(entries, launch, proof, blocked=False, reported=False, design=None):
    """-> the Action the canon's table gives an attempted revision, or an attempted launch: proof is the current
    self-review qualifying the launch, and reported is whether its assignment's report already exists."""
    table = design_evidence.draft_decision_table("Readiness for Review", design_evidence.LOG_HOME[0], level=3)
    facts = {"Stop due or unanswered?": design_review_basis.step_back_due(entries, blocked, design), "Launch?": launch,
             "Lapse undecided?": lapse_undecided(entries, blocked, design), "Already reported?": reported,
             "Current self-review?": bool(proof)}
    return constructs.evaluate(*table, ["Action"], facts)["Action"]


# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def proposal_with_prior_sources(text, evidence):
    """Restore only the assessment lists. Leave each area, its combined impact and all decisions byte-for-byte intact."""
    text = design_evidence.expanded(text)
    body = design_evidence.frame_parts(text).get(design_evidence.AREAS)
    records = design_evidence.records_read(body)
    if not records or text.count(body) != 1:
        return None
    lines = body.split("\n")
    for record in reversed(records):
        fields = design_evidence.values_of(record)
        items = fields.get("Assessments", {}).get("items")
        if not items or "Area" not in fields:
            return None
        place = design_evidence.place_of(str(record_types.value_of(fields["Area"])))
        sources = []
        for goal, (impact, path) in design_evidence.own_at(evidence, place).items():
            if not impact - {"none"}:
                continue
            if not isinstance(path, str):
                return None  # No unique original ordering for a joint attribution.
            sources.append(f"      - **Goal:** {goal} \\\n        **Report:** `{path}`")
        if not sources:
            return None
        lines[items[0]["line"]:items[-1]["lines"][-1] + 1] = ["\n\n".join(sources)]
    return text.replace(body, "\n".join(lines), 1)


# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def corroborates_agreement(design, text, entries, changes, agreement):
    """Replay the research available at agreement. Full review and launch checks still use the current reading."""
    end = next((i for i in reversed(range(len(entries))) if entries[i][0] == "frame-agreed"
                and entries[i][2].get(design_evidence.BASIS) == agreement), None)
    if end is None or not any(k == design_evidence.JUDGMENT for k, _, _ in entries[end + 1:]):
        return False
    plan = design_evidence.read_plan(text)
    if design_lineage.lineage_problems(design, text, plan):
        return False
    evidence, _, problems = design_coverage.admitted_research(design, text, plan)
    if problems:
        return False
    prior = entries[:end]
    reports = []
    for i in design_evidence.read_entries(prior, changes, design):
        kind, number, _ = prior[i]
        path = design_evidence.rel_to(design_evidence.report_file(design, kind, number), design_evidence.repo_root())
        reports.append((path, design_evidence.load_report(design, kind, number)))
    design_fold_verdicts.fold_verdicts(plan, reports, evidence)
    original = proposal_with_prior_sources(text, evidence)
    return design_inventory.original_agreement_matches(original, agreement)

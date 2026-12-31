"""History fields for design documents."""

import design_evidence
import constructs
from . import _questions as design_questions
from . import _review_basis as design_review_basis
from . import _stamp_problems as design_stamp_problems
from . import _traces as design_traces
from . import _with_entry as design_with_entry
import spec_text


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Earlier Log Establishes
def history_fields(design, text):
    """-> the fields of the `history-started` entry a design's log takes: whether its goals and frame are agreed and
    whether its steps are drafted, each worked out entry by entry by the canon's table of what an earlier log
    establishes, or `no` at a design's creation; the last entry setting either, one leaving both as they stood passed
    over; the current revision; and the identity
    of each linked design, follow-up and report already present."""
    entries, changes = design_evidence.log_entries(text), design_evidence.steer_changes(text)
    agreed, drafted = ("unknown", "unknown") if entries else ("no", "no")
    proof = "earlier history" if entries else "new design"
    if entries:
        table = design_evidence.draft_decision_table("What an Earlier Log Establishes", design_evidence.LOG_HOME[0], level=3)
    for i, entry in enumerate(entries):
        records = design_review_basis.earlier_entry(entry, changes)
        if records == "any other":
            continue
        facts = {"The entry": records,
                 "Proves what stands?": records == "an adversarial review" and design_review_basis.proves_what_stands(design, entries, i, changes)}
        row = constructs.evaluate(*table, ["Goals and Frame Agreed", "Steps Drafted"], facts)
        said = (row["Goals and Frame Agreed"], row["Steps Drafted"])
        if all(value == "as it stood" for value in said):
            continue
        agreed, drafted = (stood if value == "as it stood" else value.strip("`") for stood, value in zip((agreed, drafted), said))
        proof = f"{entry[0]}-{entry[1]}"
    previous = entries[-1][2]["Entry"] if entries else "none"
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # a project with no last commit has none to name, and its log says so
    baseline = design_evidence.last_commit(design_evidence.repo_root()) or "none"
    return design_questions.activity_fields(previous, [agreed, drafted, proof, "revision:" + baseline, *sorted(design_review_basis.linked_activities(design))])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def launch_proof(design, text, entries, subject):
    applied = design_evidence.over_applied(entries)
    kind = design_evidence.REVIEWS[int(applied)]
    n = design_with_entry.next_count(text, kind)
    if subject != f"{kind}-{n}":
        return None
    i, proof = design_review_basis.reading_before(entries, "self-review")
    if not proof:
        return None
    path = design_evidence.report_file(design, "self-review", entries[i][1])
    if applied:
        if design_traces.applied_reading_problems(design, text, entries) or design_evidence.report_stamp(spec_text.read(path)) != proof[1]:
            return None
    else:
        stage = design_evidence.review_stage(text)
        if stage not in ("proposal", "steps") or entries[i][2].get(design_evidence.BASIS) != design_evidence.review_basis(text, stage):
            return None
        if stage == "proposal":
            if proof[1] != design_evidence.review_basis(text, stage):
                return None
        elif proof[1] != design_review_basis.plan_digest(text) or proof[1] != design_review_basis.review_digest("self-review", entries[:i]):
            return None
        if not path.is_file() or design_stamp_problems.stamp_problems(design_evidence.repo_root(), text, "self-review", entries[:i], path):
            return None
    return proof

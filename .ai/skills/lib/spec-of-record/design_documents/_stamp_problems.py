"""Stamp problems for design documents."""

import design_evidence
from . import _publication
from . import _actions as design_actions
from . import _cold_parts_problems as design_cold_parts_problems
from . import _report_research as design_report_research
from . import _review_basis as design_review_basis
from . import _stamped_digests as design_stamped_digests


def write_report_stamp(path, value, *, source=None, checked=None, inputs=(), condition=None):
    """Publish the checked output and the final stamp together, against the exact reading."""
    source = path.read_bytes() if source is None else source
    raw = source.decode("utf-8")
    new = design_evidence.with_report_stamp(raw.replace("\r\n", "\n") if checked is None else checked, value)
    found = design_actions.report_of(str(path))
    if not found:
        raise design_evidence.ResearchError("report outside a design folder")
    _publication.publish(found[0], path, source, _publication.original_lines(raw, new), inputs, condition)


# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def unsuccessful_passes(entries):
    """Recover the current run of nonconverging passes from the persisted design log."""
    count = 0
    seen = set()
    for kind, n, fields in entries:
        if kind in ("post-apply-review", *design_evidence.AUDITS, "passes-choice", "apply"):
            count, seen = 0, set()
        elif kind == "self-review" and n not in seen:
            seen.add(n)
            count = count + 1 if any(int(fields.get(k, 0)) for k in ("Implementation Flaws", "Design Flaws")) else 0
    return count


def proving_fixes(entries):
    """Whether a self-review appended after these entries is a pass proving fixes: one over applied work with an earlier
    self-review of the same apply before it, as is_pass reads it."""
    return design_evidence.over_applied(entries) and design_stamped_digests.is_pass(entries[design_report_research.phase_start(entries, True):])


def finding_texts(value):
    """Read actual field strings, keeping escape sequences in pytest parameter names literal."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        yield from finding_texts(list(value.values()))
    elif isinstance(value, (list, tuple)):
        for part in value:
            yield from finding_texts(part)


# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: entry-names-a-stamped-report]
def stamp_problems(root, design_text, kind, entries, path, judgments=None, held=None):
    """Report selection errors or a missing or stale stamp. Hash the same judgment bytes the selector read."""
    if held is None:
        held = path.read_text(encoding="utf-8")
    stamped = design_evidence.report_stamp(held)
    if judgments is not None and judgments.problems:
        return [(design_evidence.LOG_RULE, message) for message in judgments.problems]
    if stamped is not None:
        owner = design_actions.report_of(path)
        try:
            files = design_cold_parts_problems.report_stamp_files(root, design_text, kind, entries, owner[0] if owner else None)
        except design_evidence.TestDecisionError as error:
            return [(design_stamped_digests.TEST_RUN_RULE, str(error))]
        if stamped.split(" ")[1] == design_evidence.report_hash(root, held, files, judgments, path, design_review_basis.review_digest(kind, entries)):
            return []
    why = "holds no stamp" if stamped is None else "holds a stamp no longer current with it and the files it takes in"
    return [(design_evidence.STAMPED_REPORT_RULE, "%s %s: validate it by --stamp-settled-report before its entry is appended"
             % (design_evidence.rel_to(path, root), why))]

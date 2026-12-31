"""With entry for design documents."""

import design_evidence
from . import _publication
import datetime
import re


def write_design(design, raw, new, *, inputs=(), condition=None):
    """Publish the selected revision only while all of its sources still stand."""
    _publication.publish(design, design, raw.encode("utf-8"), _publication.original_lines(raw, new), inputs, condition)


def write_research(design, raw, whole, inputs=()):
    """Publish immutable evidence first. Until the design changes the prior reading still stands."""
    compact, path, body = design_evidence.split_record(whole)
    if design_evidence.own_names(design) is None or path.parent.parent.resolve() != design_evidence.design_folder(design).resolve():
        raise design_evidence.ResearchError("the research must belong to the design being worked")
    data = body.encode("utf-8")
    old = path.read_bytes() if path.exists() else None
    if old is not None and old != data:
        raise design_evidence.ResearchError("different evidence already stands at " + str(path))
    _publication.publish(design, path, old, data, [(design, raw.encode("utf-8")), *inputs])
    write_design(design, raw, compact, inputs=[(path, data), *inputs])
    return path


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def review_kind(kind):
    """Classify a round without changing its recorded assignment, report path or proof."""
    current, _, earlier = design_evidence.REVIEWS
    return current if kind == earlier else kind


def review_names(kind):
    """The recorded names sharing a sequence with kind."""
    current, _, earlier = design_evidence.REVIEWS
    return (current, earlier) if review_kind(kind) == current else (kind,)


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def open_review(entries, assignment):
    """Whether the original assignment is still open, including a start before the name changed."""
    stopped = set()
    for kind, _, fields in reversed(entries):
        if fields.get("Entry") == assignment:
            return False
        if kind == "review-stopped":
            stopped.add(design_evidence.activity_data(fields).get("subject"))
        if kind == "review-started" and design_evidence.activity_data(fields).get("subject") == assignment:
            return fields.get("Entry") not in stopped
    return False


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def next_count(text, kind):
    """-> the count an entry of kind appended to a design's text takes, among its kind from 1."""
    names = "|".join(map(re.escape, review_names(kind)))
    return 1 + len(re.findall(r"^\s*- \*\*Entry:\*\* (?:%s)-\d+(?: \\)?\s*$" % names, design_evidence.section(text, design_evidence.LOG) or "", re.M))


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def with_entry(text, kind, fields, read_version=None):
    """-> (a design's text with an entry of kind holding fields, [(field, value)], appended to its log, the entry as
    it is written): the entry takes its count among its kind and the UTC time it is appended; the header's Version is
    set to the version the log gives with the entry appended; the entry holds the version its work read, a
    check's the version its report read, read_version, and any other's the version as it is appended, each left out
    at 0.1.0, its default; and the log's section is created where the design holds none, where the form puts it."""
    count, body = next_count(text, kind), design_evidence.section(text, design_evidence.LOG)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    version = design_evidence.version_text(design_evidence.design_version(design_evidence.log_entries(text) + [(kind, count, dict(fields))], design_evidence.steer_changes(text)))
    text = design_evidence.with_version(text, version)
    at = design_evidence.version_text(read_version) if read_version is not None else version
    stamp = [] if at == design_evidence.version_text(design_evidence.FIRST_VERSION) else ["  **%s:** %s" % (design_evidence.VERSIONED, at)]
    # the entry a record, an item two spaces beyond its key, each line a line opening a field's key follows ending with
    # a space and a backslash
    own = ["- **Entry:** %s-%d" % (kind, count), "  **Timestamp:** " + now] + stamp + ["  **%s:** %s" % f for f in fields]
    block = "\n".join("  " + l + (" \\" if n < len(own) - 1 else "") for n, l in enumerate(own))
    if body is not None and not re.search(r"^\*\*Records:\*\*\s*$", body, re.M):
        # a section copied from the form holds its placeholder alone, which the first entry replaces
        m = design_evidence.part_span(text, design_evidence.LOG)
        text = text[:m[0]] + text[m[1] + len(body):].lstrip("\n")
        body = None
    if body is None:
        # the section stands where the form puts it, before the sections that follow it
        after = design_evidence.SECTIONS[design_evidence.SECTIONS.index(design_evidence.LOG) + 1:]
        m = next((m for m in (design_evidence.part_span(text, s) for s in after) if m), None)
        start = m[0] if m else len(text.rstrip("\n")) + 1
        return text[:start] + "## %s\n\n**Records:**\n%s\n\n" % (design_evidence.LOG, block) + text[start:], block
    m = design_evidence.part_span(text, design_evidence.LOG)
    end = m[1] + len(body)
    return text[:m[1]] + body.rstrip("\n") + "\n\n" + block + "\n" + ("\n" if end < len(text) else "") + text[end:], block

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entries enabling the autopilot, disabling it and stopping it at a call
AUTOPILOT_ENABLED, AUTOPILOT_DISABLED, AUTOPILOT_USER_ANSWER = "autopilot-enabled", "autopilot-disabled", "autopilot-user-answer"
AUTOPILOT_RULE = ("specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks "
                  "[Name: autopilot-entries-where-the-log-allows]")


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
def autopilot_enabled(entries):
    for entry in reversed(entries):
        if entry[0] == AUTOPILOT_DISABLED or design_evidence.starts_major(entry):
            return False
        if entry[0] == AUTOPILOT_ENABLED:
            return True
    return False


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
def autopilot_problems(entries, kind, changes=None):
    """Return refusal reasons for appending kind to this history, using the recorded steering changes."""
    enabled = autopilot_enabled(entries)
    if kind == AUTOPILOT_ENABLED and not design_evidence.agreed_before(entries + [(kind, 0, {})], len(entries)):
        return ["an %s entry standing before the %s entry of the design's current major version: the autopilot is "
                "enabled only once its goals and its frame are agreed" % (kind, design_evidence.GOALS_AGREED)]
    if (kind == AUTOPILOT_ENABLED and any(e[0] == design_evidence.HISTORY for e in entries)
            and design_evidence.activity_progress(entries, changes or {})[0] is not True):
        return ["an %s entry while the log shows no agreement to the frame of the design's current major version: the "
                "autopilot is enabled only once its goals and its frame are agreed" % kind]
    if kind == AUTOPILOT_ENABLED and enabled:
        return [f"an {kind} entry while the autopilot is enabled in this major version"]
    if kind in (AUTOPILOT_DISABLED, AUTOPILOT_USER_ANSWER) and not enabled:
        return [f"an {kind} entry while the autopilot is not enabled in this major version"]
    return []

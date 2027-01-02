"""Check form for design documents."""

import reading
import design_evidence
import constructs
from . import _check_frame_records as design_check_frame_records
from . import _entries as design_entries
from . import _migrations as design_migrations
from . import _scope_holding_sub_scopes_alone as design_scope_holding_sub_scopes_alone
import record_types
import spec_text
import layout
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
# @canon-spec: specs/methodology/spec-style/markdown.md § Blank Lines
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec: specs/methodology/working-files/design-goal.md § Design Goal
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def check_form(design):
    """-> [(file name, problem)]: one design document against its form, its header by header_problems, its
    sections by sections_owed and its goals by goals_problems, the three the showing of a design reads too."""
    name, fields, sections, text = design_evidence.read_design(design)
    try:
        record = design_evidence.record_of(text)
        if record and record[1].parent.parent.resolve() != design_evidence.design_folder(design).resolve():
            return [(name, "research belongs to a different design")]
        if record:
            text = record[0]
    except design_evidence.ResearchError as error:
        return [(name, str(error))]
    values = dict(fields)
    problems = ["it does not open with the heading Design Document"] if not text.startswith("# Design Document\n") else []
    problems += design_entries.header_problems(design, fields, text)
    # each entry's Design Version the version of the design its work read: a check's a version the log held before it,
    # any other's the version as it was appended; none written at 0.1.0, its default
    entries = design_evidence.log_entries(text)
    steers = design_evidence.steer_changes(text)
    given = design_evidence.versions(entries, steers)
    checks = {k for k, fs in design_evidence.log_type()[2].items() if design_evidence.report_fields(fs)}
    for i, ((kind, n, f), version) in enumerate(zip(entries, given)):
        stamped = design_evidence.parse_version(f["Design Version"]) if "Design Version" in f else design_evidence.FIRST_VERSION
        if stamped is None:
            problems.append("log entry %s-%d's Design Version is not major.minor.revision: %s" % (kind, n, f["Design Version"]))
        elif "Design Version" in f and stamped == design_evidence.FIRST_VERSION:
            problems.append("log entry %s-%d's Design Version is written at its default, %s" % (kind, n, design_evidence.version_text(design_evidence.FIRST_VERSION)))
        elif kind in checks and stamped not in [design_evidence.FIRST_VERSION] + given[:i]:
            problems.append("log entry %s-%d's Design Version is %s, a version its log never held before it, "
                            "where a check's entry stands at the version its report read (%s)"
                            % (kind, n, design_evidence.version_text(stamped), design_evidence.ENTRY_AT_VERSION_READ))
        elif kind not in checks and stamped != version:
            problems.append("log entry %s-%d's Design Version is %s, where its log gives %s"
                            % (kind, n, design_evidence.version_text(stamped), design_evidence.version_text(version)))
    # read over the whole log
    problems += design_evidence.gate_problems(entries, checks)
    log = design_evidence.section(text, design_evidence.LOG)
    if log is not None:
        problems += design_entries.check_log(log, finished=values.get("Status") in design_evidence.FINISHED)
    retired = design_evidence.section(text, design_evidence.RETIRED)
    if retired is not None:
        problems += design_entries.check_retired(retired)
    want = design_entries.sections_owed(sections, values)
    if sections != want:
        problems.append(constructs.block_refusal("the design", sections, [s for s in design_evidence.SECTIONS if s != design_evidence.IMPACT or values.get(design_evidence.DESIGN_SCOPE) == spec_text.CANON_SPECS],
                                                 want, noun="section", owner="its form"))
    frame = design_evidence.frame_parts(text)
    heads = [title for title, _ in design_evidence.level_three(design_evidence.section(text, "The Design Frame") or "")]
    expected_heads = list(design_evidence.FRAME)
    expected_heads[2:2] = [title for title in design_evidence.CARRIED_FORWARD if title in heads][:1]
    if "The Design Frame" in sections and heads != expected_heads:
        problems.append(constructs.block_refusal("its design frame", heads, expected_heads, expected_heads, noun="heading", owner="its form"))
    if values.get("Status") in ("approved", "applying", "complete"):
        problems += [values["Status"] + ", but its design frame's " + part + " is not yet stated" for part in design_evidence.FRAME if design_scope_holding_sub_scopes_alone.not_stated(frame.get(part))]
    for plural in (design_evidence.AREAS, design_evidence.OUTCOMES):
        problems += design_check_frame_records.check_frame_records(plural, frame.get(plural))
    for part, field, label, plural in design_evidence.FRAME_RECORDS:
        problems += design_check_frame_records.check_frame_records(plural, frame.get(part), field, label)
    problems += design_entries.reliance_problems(frame.get("Scope"), values.get(design_evidence.DEPENDS_ON, ""), design.resolve().parent.name)
    # a steer entry names a Steering Decision the design holds
    body = design_evidence.section(text, "Steering Decisions")
    logged = [n for e in entries if e[0] == "steer" for n in design_evidence.set_names(e)]
    problems += design_evidence.check_steers(body, logged) if body is not None else []
    # a canon design's choice to research the application named by its Impact, and no other steer named there
    problems += design_evidence.application_research_chosen(text)[1]
    problems += ["a steer entry names a Steering Decision the design does not hold: " + s
                 for s in sorted(set(logged) - set(steers))]
    problems += design_evidence.observation_problems(design, text)
    goals = design_evidence.section(text, "Design Goals")
    problems += design_entries.goals_problems(goals, values)
    # a goal named in the frame's or the steps' prose is one the design holds
    held = {dict(rec).get("Name", "").strip() for rec in design_evidence.records(goals) or []}
    text = design_evidence.review_text(text)
    steps = design_evidence.section(text, "Design Plan Steps")
    problems += prose_goal_problems(design_evidence.section(text, "The Design Frame") or "", steps or "", held)
    problems += design_evidence.check_steps(steps, text) if steps is not None else []
    if steps is not None and steps.strip() == design_evidence.NOT_YET_DRAFTED and values.get("Status") in ("approved", "applying", "complete"):
        problems.append(values["Status"] + ", but its steps are not yet drafted")
    problems += design_evidence.reference_problems(text, design_evidence.read_plan(text))
    # the design's layout, each block of fields and each list a field holds by the reader's checks, and each blank
    # line by the layout check
    table, table_problems = layout.rules()
    problems += [msg for _, _, _, msg in table_problems]
    problems += ["line %d: %s" % (line, msg) for _, line, msg in layout.findings(text, table) + record_types.block_findings(text)]
    # each step's Drafts: each Place against its step's What, and each Draft read where it stands
    # the project the design stands in, whose specs a Draft is checked among
    base = design_evidence.as_given(design).parents[3]
    problems += design_migrations.draft_problems(design, text, base if (base / ".ai/plans").is_dir() else design_evidence.repo_root())
    return [(name, p) for p in problems]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def prose_goal_problems(frame, steps, held):
    """Check the enclosing design's prose. A Draft's references belong to the text it proposes."""
    prose = spec_text.strip_fences(frame + "\n" + steps)
    cites = reading.cited_names(prose, "Design Goals")
    return ["a reference to a goal the design does not hold: " + cited for cited in sorted({c.strip() for c in cites} - held - {"…"})]

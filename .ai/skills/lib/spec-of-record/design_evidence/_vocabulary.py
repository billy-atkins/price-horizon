"""Vocabulary for design documents."""

import reading
from datetime import datetime as _datetime
import constructs
from . import _field_of as design_field_of
from . import _part_span as design_part_span
import spec_text
import re


# @canon-spec: specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
# the table of the scopes a design may declare, read from the canon beside the script, and the scopes any design's
# steps may name beside its own Scope's bound
DECLARED_HOME = ("specs/methodology/working-files/design-document/scope-a-design-declares.md", "The Scope a Design Declares")
ANY_DESIGN_NAMES = (spec_text.DOCUMENTATION, spec_text.OTHER)

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
PLANS =".ai/plans/design-specs"  # set by the entry script calling main

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
CODE_PLANS = "implement-specs"  # the plans folder of the designs changing code, whose Scope is code

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
FIELDS = ("Name", "Version", "Status", "Source", "Scope", "Spawned By", "Depends On Designs", "Validated")
# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
DESIGN_SCOPE = "Scope"  # the header's field declaring the design's Scope

# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# a design holding no version is read as 0.1.0, the version's default, left out
UNVERSIONED = tuple(f for f in FIELDS if f != "Version")

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the one field naming the designs a design depends on
DEPENDS_ON = "Depends On Designs"

# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
# a UTC timestamp and a content hash; a design document's Validated stamp leaves out the Validated and Status fields.
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z sha256:[0-9a-f]{16}$")

# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
def valid_timestamp(value):
    if not TIMESTAMP.fullmatch(value):
        return False
    try:
        _datetime.fromisoformat(value)
    except ValueError:
        return False
    return True


# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
def valid_stamp(value):
    return bool(STAMP.fullmatch(value)) and valid_timestamp(value.split()[0])

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
UNSTAMPED = ("Validated", "Status")

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
LOG = "Design Log Entries"

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec: specs/methodology/working-files/kept-observation.md § Kept Observation
OBSERVATIONS = "Kept Observations"

# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
# the names a design written before that form holds, each read as the name the form gives now
FORMER_OBSERVATIONS, FORMER_USER_WORDS = "Observations", "User's Words"

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
# an observation kept after the stamp leaves it current, and so does a log entry naming no report the validation reads
UNSTAMPED_SECTIONS = (LOG, OBSERVATIONS, FORMER_OBSERVATIONS)

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
IMPACT = "Impact on the Application Specs"  # a canon design's, and no other design's

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
RETIRED = "Retired Phrases"

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
SECTIONS = ("Purpose", "Design Goals", "Name Bindings", "The Design Frame", "Steering Decisions", "Design Plan Steps", RETIRED, IMPACT, LOG, "Out of Scope", OBSERVATIONS)

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the log is required once its first entry is appended, so a design with none holds no section; the Kept Observations once
# the builder keeps its first observation
OPTIONAL = ("Name Bindings", "Steering Decisions", RETIRED, LOG, OBSERVATIONS)

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the goals, required as the frame is, but in a design complete or abandoned
UNTIL_FINISHED = ("Design Goals",)

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the design frame's level-three headings, in order, two of them record sections
FRAME = ("Scope", "Assessed Areas", "Approach", "Frame Outcomes")
# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
AREAS, OUTCOMES = "Assessed Areas", "Frame Outcomes"

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the part a frame carrying earlier research holds after its Assessed Areas: its title, and the one an older design holds
CARRIED_FORWARD = ("Question Links", "Research Carried Forward")

# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Approach Principle
# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Scope Case
# the frame's Scope's cases and the Approach's principles, each by its frame part, its field, its label and its own type's
# Plural Name
FRAME_RECORDS = (("Scope", "Cases", "a case", "Scope Cases"), ("Approach", "Principles", "a principle", "Approach Principles"))

# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Frame Part
# the types extending the Frame Part, each part named and resting on goals
FRAME_PART_TYPES = ("Frame Outcomes", "Scope Cases", "Approach Principles")

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the text a frame part not yet stated holds, which no design approved or further holds
NOT_YET_STATED = "Not yet stated."

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the text a step section holds until drafting states the steps, which no design approved or further holds
NOT_YET_DRAFTED = "Not yet drafted."

# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
# where the Steering Decision type is declared: its fields and its Type's values are read from that declaration,
# this tooling holding no copy of them
STEER_HOME = ("specs/methodology/working-files/steering-decision.md", "Steering Decision")

# @canon-spec: specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
# where the table of which reports bind a design stands, run in place
OVER_APPLIED_HOME = "specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md"

# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact
# where the table of which searches ask for exact stands, run in place
SEARCH_HOME = "specs/methodology/working-files/checks-report/search.md"

# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding
# where the Name Binding type is declared, its fields and its kinds read from that declaration
BINDING_HOME = ("specs/methodology/working-files/design-document/parts-of-a-design-document.md",
                "Parts of a Design Document § Names Within a Design § Name Binding")

# @canon-spec: specs/methodology/working-files/design-goal.md § Design Goal
GOAL_HOME = ("specs/methodology/working-files/design-goal.md", "Design Goal")

# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step
STEP_HOME = ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step")

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
LOG_HOME = ("specs/methodology/working-files/design-log-entry.md", "Design Log Entry")

# @canon-spec: specs/methodology/working-files/retired-phrase.md § Retired Phrase
RETIRED_HOME = ("specs/methodology/working-files/retired-phrase.md", "Retired Phrase")

# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
AREA_HOME = ("specs/methodology/working-files/design-document/assessed-area.md", "Assessed Area")

# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Frame Outcome
OUTCOME_HOME = ("specs/methodology/working-files/design-document/frame-part.md", "Frame Outcome")

# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Scope Case
CASE_HOME = ("specs/methodology/working-files/design-document/frame-part.md", "Scope Case")

# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Approach Principle
PRINCIPLE_HOME = ("specs/methodology/working-files/design-document/frame-part.md", "Approach Principle")

# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective
OBJECTIVE_HOME = ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step § Step Objective")

# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
DRAFT_HOME = ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step § Design Plan Step Draft")

# @canon-spec: specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment
ASSESSMENT_HOME = ("specs/methodology/working-files/checks-report/read-assessment.md", "Read Assessment")

# @canon-spec: specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Read Assessment Impacts
IMPACTS_HOME = ("specs/methodology/working-files/checks-report/read-assessment.md", "Read Assessment § Read Assessment Impacts")


def declaration(home):
    """-> (the text of the section declaring a type, or None, and the file's path): a level-two section whole, or a
    section beneath one, named by its lineage, its own text, to its next heading. It is read from the canon of the
    files the script's own code stands in, whatever project the script is run in or root it is given, so a form is read from
    the canon as it stands, and what the script checks is read from that project or root."""
    path, title = home
    base = spec_text.own_files()
    if not (base / path).exists():
        return None, path
    text = spec_text.read((base / path)).replace("\r\n", "\n")
    if not reading.nested(title):
        return design_part_span.section(text, title) or "", path
    found = spec_text.sections(text).get(title)
    return ("\n".join(text.split("\n")[found[0] + 1:found[1]]) if found else ""), path


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def declared_type(home, plural, key="Name"):
    """A record type as its declaration gives it -> (its table of record fields, a row to a field, its base's first
    where it extends one, problems with the declaration: no Record Form, a Plural Name other than the one a design's
    record section takes, a Reference Key other than the one given, its own or its base's, or no table of record
    fields, its own or its base's)."""
    title = home[1]
    body, path = declaration(home)
    if body is None:
        return [], [(path, "no file declares the %s type" % title)]
    lines = [re.sub(r"\s*\\$", "", l).strip() for l in body.split("\n")]
    problems = [] if "**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form`" in lines \
        else ["no Record Form declares the %s type" % title]
    if plural and "**Plural Name:** " + plural not in lines:
        problems.append("the %s type declares no Plural Name %s, the title a design's record section takes" % (title, plural))
    # a type extending another takes its base's fields first, and its base's Reference Key
    extends = next((c for l in lines if l.startswith("**Extends:** ") for c in reading.citations(l) if not c.file), None)
    base, base_problems = declared_type((home[0], extends.path), None, key=key) if extends else ([], [])
    if not extends and "**Reference Key:** " + key not in lines:
        problems.append("the %s type declares no Reference Key %s" % (title, key))
    head = next((i for i, l in enumerate(lines) if l.startswith("| Field | Unique | Required | Default Value | Values |")), None)
    rows = []
    for l in lines[head + 2:] if head is not None else []:
        if not l.startswith("|"):
            break
        rows.append(constructs.cells(l))
    if not rows and not base:
        problems.append("the %s type gives no table of its record fields" % title)
    return base + rows, base_problems + [(path, p) for p in problems]


def steer_type():
    """The Steering Decision type as its declaration gives it -> (its fields in order, the fields it requires always,
    {field: its quoted values} for each field giving them, problems with the declaration)."""
    rows, problems = declared_type(STEER_HOME, "Steering Decisions")
    values = {row[0]: tuple(re.findall(r'"([^"]+)"', row[4])) for row in rows if len(row) > 4 and '"' in row[4]}
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), values, problems

# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts
# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
# the field listing the parts of the design a steer changes
CHANGES = "Changes"

# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type
# the old names of a steer's types, each read as the type it was renamed
OLD_STEER_TYPES = {"selection": "agreement", "perspective": "directive"}

# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
# the values of Changes naming the goals or a part of the frame, a steer changing one of them material
MATERIAL = ("the goals", "the Scope", "the Assessed Areas", "the Approach", "the Frame Outcomes")

# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
# the value of Changes for a steer approving an item of the design's Out of Scope as it is written
OUT_OF_SCOPE_ITEM = "Out of Scope item"

# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
# the value of Changes for a steer recording the user's choice to research the application in a canon design, held
# beside the Assessed Areas and ranked with that part, so material() reads its set as changing the frame
APPLICATION_RESEARCH = "application research"

# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
# the part of the frame beside which that value is held
ASSESSED_AREAS = "the Assessed Areas"


def steer_changes(text):
    """-> {Name: Changes} of each Steering Decision a design holds, an empty Changes where it holds none."""
    return {dict(r).get("Name", "").strip(): dict(r).get(CHANGES, "").strip()
            for r in design_field_of.records(design_part_span.section(text, "Steering Decisions")) or []}


def changes_parts(value):
    """-> the parts a Steering Decision's Changes names: its list's items, a single value a list of one."""
    return [p.strip() for p in str(value or "").split("\n") if p.strip()]


def set_names(entry):
    """-> the Names of the Steering Decisions a `steer` entry names, the set it marks, separated by semicolons."""
    return [n.strip().strip("`") for n in entry[2].get("Steering Decision", "").split(";") if n.strip()]


def material(entry, changes):
    """Whether a log entry, (kind, count, {field: value}), is a `steer` entry marking a set whose highest part, by
    changes as steer_changes gives them, is the goals or a part of the frame: one of its Steering Decisions' Changes
    names one."""
    return entry[0] == "steer" and any(p in MATERIAL for n in set_names(entry) for p in changes_parts(changes.get(n)))

# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
VERSION = re.compile(r"^" + r"\.".join([r"(0|[1-9][0-9]*)"] * 3) + r"$")

# The header omits the initial version. Agreement to the goals ends initial development.
# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
FIRST_VERSION = (0, 1, 0)

# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
AGREED_VERSION = (1, 0, 0)

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entry the user's agreement to the goals appends
GOALS_AGREED = "goals-agreed"


def parse_version(value):
    """-> a version written major.minor.revision as a tuple of its counters, or None where it is not one."""
    m = VERSION.match((value or "").strip())
    return tuple(int(x) for x in m.groups()) if m else None


def version_text(version):
    return "%d.%d.%d" % version

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entry recording a design reassessment, and the old entry an earlier log holds in its place
DESIGN_REASSESSMENT, OLD_REASSESSMENT = "design-reassessment", "reassessment"

# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the Cause a `design-reassessment` entry holds: the word opening each of its two forms, what a changed foundation says
# of each design the design was freed from, what brings a design to the step back, and the fields the entry holds
# only where its Cause is a step back
CAUSE = "Cause"
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
CHANGED_FOUNDATION, STEP_BACK = "changed foundation", "step back"
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
FINISHED_NAME, GONE_NAME = "finished", "gone"
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
STEP_BACK_CAUSES = ("a run of flaws", "a run of send-backs", "passes that did not converge", "the user's word")
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
STEP_BACK_FIELDS = ("Decision", "Diagnosis", "Reach")


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def read_cause(value):
    """-> a `design-reassessment` entry's Cause as (the word opening its form, what it holds): for a changed
    foundation, [(design, `finished` or `gone`)], each design the design was freed from; for a step back, what brought
    the design to it; or None where the value holds neither form."""
    form, _, held = value.partition(":")
    held = held.strip()
    if form == STEP_BACK:
        return (STEP_BACK, held) if held in STEP_BACK_CAUSES else None
    if form == CHANGED_FOUNDATION:
        freed = [re.fullmatch(r"(`[^`\s]+`|[^`\s]+) (%s|%s)" % (FINISHED_NAME, GONE_NAME), item.strip()) for item in held.split(";")]
        return (CHANGED_FOUNDATION, [(m.group(1).strip("`"), m.group(2)) for m in freed]) if all(freed) else None
    return None


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def cause_fields(fields, given):
    """Return the applicable reassessment fields in the order supplied by the log schema."""
    if CAUSE not in fields:
        return tuple(k for k in given if k != CAUSE and (k not in ("Diagnosis", "Reach") or k in fields))
    cause = read_cause(fields[CAUSE])
    if cause is not None and cause[0] == CHANGED_FOUNDATION:
        return tuple(k for k in given if k not in STEP_BACK_FIELDS)
    return tuple(given)

# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
# the entry reason's values for a send-back, a blocked design's, the step back's and an old log's among them, and its
# value for a design freed while it is approved or applying, which the freeing alone writes
SENT_BACK = ("sent back", "sent back for a dependency", "sent back to the step back", "sent back to reassess")
# @canon-spec: specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
FREED = "freed"


# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def starts_major(entry):
    kind, _, fields = entry
    if kind == DESIGN_REASSESSMENT:
        return fields.get("Cause", "").startswith("changed foundation:") or fields.get("Reach") != "within agreement"
    return kind == OLD_REASSESSMENT and fields.get("Decision", "").strip() != "go on"


# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def raised(version, entry, changes):
    """-> the version after a log entry raises it, the counter its part of the design gives raised and each counter
    after it cleared: in initial development, the major 0, a goals-agreed entry raises the version to 1.0.0 and a
    design reassessment nothing, a design with no report having nothing to make afresh; after it, one starting a
    major version raises the major and a goals-agreed entry nothing; a steer marking a set material by changes raises the
    minor, once for the set, a plan-change the revision, and any other entry nothing."""
    major, minor, revision = version
    if starts_major(entry):
        return (major + 1, 0, 0) if major else version
    if entry[0] == GOALS_AGREED:
        return version if major else AGREED_VERSION
    if material(entry, changes):
        return major, minor + 1, 0
    if entry[0] == "plan-change":
        return major, minor, revision + 1
    return version


def versions(entries, changes):
    """-> the design's version after each of its log entries, worked out by the entries raising it in the order they
    stand, from 0.1.0."""
    out, version = [], FIRST_VERSION
    for e in entries:
        version = raised(version, e, changes)
        out.append(version)
    return out


def design_version(entries, changes):
    """-> the design's version its log gives, 0.1.0 for a log holding no entry."""
    return (versions(entries, changes) or [FIRST_VERSION])[-1]


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
def entry_version(entry):
    """-> the version an entry holds, its Design Version, or 0.1.0, the default, where it holds none: the version of the
    design its work read, a check's taken from its report, and any other's the version as it was appended."""
    return parse_version(entry[2].get(design_field_of.VERSIONED, "")) or FIRST_VERSION


# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def major_starts(entries):
    """-> the indexes of the entries raising the major as a design reassessment: each entry starts_major gives with a
    `goals-agreed` entry before it, a design reassessment in initial development raising nothing."""
    out, agreed = [], False
    for i, e in enumerate(entries):
        agreed = agreed or e[0] == GOALS_AGREED
        if starts_major(e) and agreed:
            out.append(i)
    return out


# @canon-spec: specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def major_start(entries):
    """-> where the design's current major version starts among its log entries: after its last design reassessment
    raising the major, or at the log's start."""
    return max([i + 1 for i in major_starts(entries)], default=0)

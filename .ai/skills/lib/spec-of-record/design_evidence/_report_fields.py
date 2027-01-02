"""Report fields for design documents."""

from . import _vocabulary as design_vocabulary
from pathlib import Path
import record_types
import spec_text
import os
import re
import reading


# ---------------------------------------------------------------- a check's report

REPORT_FORM = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md"

# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
# where a report's form is declared: its parts are read from that declaration and its record types through the one
# reader of the record types the specs declare
REPORT_HOME = (REPORT_FORM, "Parts of a Check's Report")
FORM_RULE = " § ".join(REPORT_HOME)
COUNT_RULE = "specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts"
FIELDS_RULE = "specs/methodology/modeling-constructs.md § Fields"
BLANK_LINES_RULE = "specs/methodology/spec-style/markdown.md § Blank Lines"

# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
REPORT_TITLE = "# Check's Report"

# the title's fields, and the one an independent review's report whose round stopped at the structure holds, with its
# one value
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
TITLE_FIELDS = ("Design", "Entry")
# @canon-spec specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals
STOPPED_AT, THE_STRUCTURE = "Stopped At", "the structure"

# @canon-spec specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment
GOAL_COMPARISON, GOAL_JUDGMENTS = "Goal Comparison", "Goal Judgments"
# @canon-spec specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment
COMPARED_GOALS, REVIEWER_ACCOUNT = "compared with reviewed goals", "reviewer's account only"
# @canon-spec specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment
# @canon-spec specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment
FRAME_COMPARISON, FRAME_JUDGMENTS = "Frame Comparison", "Frame Judgments"
# @canon-spec specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment
COMPARED_FRAME = "compared with reviewed frame"

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# Review kinds in phase order.
REVIEWS = ("independent-review", "post-apply-review")
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
JUDGMENT = "handed-off-judgment"

# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Reading's Fields
# of the Reading's fields, the version of the design the check read, first, written by whoever writes the Reading, then a
# review's field or every other report's, a research report's further fields aside; and the Settlement's fields, in
# their order
READ_VERSION = "Design Version"
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Reading's Fields
REVIEW_READING, OWN_READING = "Reviewer Readings", "Reads"
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Settlement's Fields
SETTLEMENT_FIELDS = ("Validated", "Ending", "Earlier Reports", "Settling Reads", "Settlements")

# @canon-spec specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp
# the Settlement's field holding the report's stamp, which the stamp leaves out
REPORT_STAMPED = ("Validated",)
STAMPED_REPORT_RULE = "specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: entry-names-a-stamped-report]"
RECORDED_JUDGMENTS_RULE = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]"

# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement
# the endings a report's Settlement states, the first held alone and each other followed by a comma and what ended it
OWN_SETTLING, DECIDED, CUT_SHORT = "its own settling", "decided", "cut short"

# the one part of a review's report both hands write: its reviewer's Searches, and the builder's after them
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
SEARCHES_PART = "Searches"
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
BUILDER_PARTS = ("Hand-back", "Script Output", "Causes", "Settlement")
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
HAND_BACK = "Hand-back"

# a Hand-back line: a part's name and the fingerprint of its text, and, for a review's Searches, the lines it covers
FINGERPRINT = re.compile(r"^- (?P<part>[A-Z][A-Za-z -]*?): (?P<sha>[0-9a-f]{64})(?:, (?P<n>\d+) lines)?$")

# @canon-spec specs/methodology/working-files/checks-report/finding.md § Finding
# a Finding's fields naming the parts of the design it bears on, by their Names, and the one citing the rules it breaks
ANCHORS = {"Affected Goals": "goals", "Affected Frame Outcomes": "outcomes", "Affected Step Objectives": "objectives"}
# @canon-spec specs/methodology/working-files/checks-report/finding.md § Finding
BROKEN_RULES = "Broken Rules"

# @canon-spec specs/methodology/working-files/checks-report/finding.md § Verdicts
MARKS = ("design flaw", "implementation flaw", "nit")
FLAWS = MARKS[:2]

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § Orders
ORDERS = ("primary", "secondary", "tertiary")

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § Requirements
# what requires a Settlement's findings, by the Justifying fields each member names
REQUIRED_BY = {"the goals": ("Justifying Goals",), "the rules": ("Justifying Rules",),
               "the goals and the rules": ("Justifying Goals", "Justifying Rules"), "nothing": ()}

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § Fix Authorities
AUTHORITIES = ("the builder's", "the user's")

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement
# a finding's lineage, a Finding's as its writer traces it and a Settlement's as the builder settles it, the field
# holding the builder's reason for a departure from a finding's writer, and the one naming the research report
# confirming a verdict other than the design flaw a finding's writer marked
LANDS_ON, DEPARTURE_REASON, CONFIRMED_BY = "Lands On", "Departure Reason", "Confirmed By"

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions
# the user's approval of a fix, at whatever order it stands: under a goal the design holds where a goal requires it,
# and as a fix no goal requires otherwise; neither changes the order of a finding landing on the fix
UNDER_ITS_GOAL, FIX_APPROVED = "approved under its goal", "fix approved"

# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
# the fields a Settlement holds with its two indicators, none of which a report settled before them holds
INDICATORS = ("Required By", "Fix Authority", "User Decision")

# @canon-spec specs/methodology/working-files/checks-report/finding.md § Kinds of Fix
# the kinds of fix that change the design plan, each revising whole the decision it changes
FIXES_OF_THE_PLAN = ("design fix", "step fix")

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions
# the decisions under which a Settlement's findings take no fix whose places it must record: no fix is made, or, under
# the approval carrying them after the apply, a tactical fix made in place where one is made at all
UNFIXED = ("left as it stands", "sent back", "carried by the approval", "carried by a steer", "cut at the secondary",
           "hand on", "taken by the step back", "taken by a changed foundation")

# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement
# the fields a Settlement holds with its assessment and its order, none of which a report settled before them holds
ASSESSED = ("Justifying Goals", "Justifying Rules", "Assessment", "Order", "Places") + INDICATORS

# @canon-spec specs/methodology/working-files/checks-report/finding.md § Verdicts
# each count of a check's entry, by the last word in its report it counts
COUNTED = {"Design Flaws": "design flaw", "Implementation Flaws": "implementation flaw", "Nits": "nit", "Dropped": "dropped"}
# @canon-spec specs/methodology/working-files/checks-report/finding.md § Finding
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement
# @canon-spec specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading
NONE_HELD = {("Reading", "Reads"), ("Settlement", "Earlier Reports"), ("Settlement", "Settling Reads"),
             ("Reviewer Readings", "Collecting Reads"),
             ("Reviewer Readings", "Earlier Reports"), ("Reviewer Readings", "Weighing Reads"), ("Searches", "Places"),
             ("Findings", BROKEN_RULES)}

# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# the checks every self-review requires, and those it requires for each item its phase gives
EVERY_SELF_REVIEW = ("steers against the user's messages", "linked work")
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
USER_EDIT, WORKED_CASE, MISS_QUESTION, DIFFERENTIAL = "user edit", "worked case", "miss's question", "differential test"
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
CARRIED = "carried finding"
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
DIAGNOSIS_ANSWERED = "diagnosis answered"

# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# the check the first self-review of a major version requires, for each place the design's Purpose names
PURPOSE_RE_EVALUATION = "purpose re-evaluation"

# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# the check no self-review now requires, read for the mechanisms it identifies in a report that holds one
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
CONSTRUCT_CHOICE = "construct choice"

# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# the field naming the construct such a check gives the sections it names
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
CONSTRUCT = "Construct"

# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
# the constructs a self-review traces by their paths, the ones a construct's own block decides
TRACED_CONSTRUCTS = ("Decision Table", "State Machine")
SCRIPTS = (".py", ".ps1", ".sh")


def report_file(design, kind, n):
    """-> a check's report in its design's folder, `.ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md`."""
    return design.parents[2] / "tmp" / design.parent.name / design.stem / "reports" / kind / ("%d.md" % n)


def as_given(path):
    """-> a path made absolute as it was given, no link along it resolved, so a design read through a link into
    another checkout's plans folder stays in the project it was given in, its folder of working files that project's."""
    return Path(os.path.abspath(path))


def rel_to(path, root):
    """-> path relative to root, read first as each was given and only then as each resolves; else path as it is."""
    for there, base in ((as_given(path), as_given(root)), (Path(path).resolve(), Path(root).resolve())):
        try:
            return there.relative_to(base).as_posix()
        except ValueError:
            pass
    return Path(path).as_posix()


def report_types():
    """-> the record types the canon beside the script's own code declares, by their Plural Names, read through the one reader once, and
    read again where a check of another project's texts left its own setup in place."""
    canon = spec_text.canon_texts()
    if record_types.SET_UP_FROM[0] is not canon:
        for state in (record_types.TYPES, record_types.DECLARATION_TEXTS):
            state.clear()
        record_types.declared_types(canon)
    return record_types.TYPES


def as_record(rec):
    """-> a record as the one reader gives it, [(key, value, line)], as {key: value, "_line": its 0-based line}, a
    field holding records giving them as such records in turn."""
    out = {"_line": rec[0][2] if rec else 0}
    for key, value, _ in rec:
        if key is not None:
            out[key] = [as_record(r) for r in value] if isinstance(value, list) else str(value).strip()
    return out


# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement
def report_version(rep):
    """-> the version of the design a report's check read, its Reading's Design Version, or None where it holds none,
    a report written before the field."""
    value = next((str(record_types.value_of(f)) for f in rep["blocks"].get("Reading", []) if f["key"] == READ_VERSION), "")
    return design_vocabulary.parse_version(value.strip().strip("`"))

# a Spec of Record address right after the bold lead-in of a list item, in its code span
LEAD_IN_PLACE = re.compile(r"^\s*- \*\*[^\n]+?\*\*\s*((?P<ticks>`+)(?!`)[^\n]+?(?<!`)(?P=ticks)(?!`))", re.M)


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form
def place_of(text):
    """-> (path, lineage or None, selector or None) for one Spec of Record address with its path, written as the canon writes a
    reference, alone in its text; else None."""
    text = (text or "").strip()
    m = reading.SPAN.match(text)
    if not m or m.end() != len(text) or m.group(2).strip().startswith("§"):
        return None
    path, target, selector = spec_text.parse_citation(m.group(2), None)
    if not path or " " in path:
        return None
    return path, target or None, re.sub(r"(^|;)([^:;]*?)\s*:\s*", r"\1\2: ", selector.strip()) if selector else None


def place_list(value):
    """-> the places a value holding places lists, `none` listing none."""
    return [p for p in (place_of(l) for l in str(value or "").split("\n")
                        if l.strip() and l.strip(" -`") != "none") if p]


def cited_places(text):
    """-> each place a text names with its path, wherever in the text it stands."""
    return [p for p in (place_of(m.group(0)) for m in reading.SPAN.finditer(text or "")) if p]


def place_key(place):
    return place[0], place[1] or "", place[2] or ""


def cite(place):
    path, lineage, selector = place
    return reading.code_span("%s%s%s" % (path, " § " + lineage if lineage else "", " [%s]" % selector if selector else ""))


# @canon-spec specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def covers(a, b):
    """Whether place a covers place b: a file each place in it, a section each section beneath it and each keyed part
    in any of them, and a keyed part itself alone."""
    if a[0] != b[0]:
        return False
    if a[1] is None:
        return a[2] is None
    if a[2] is not None:
        return a == b
    return b[1] is not None and (b[1] == a[1] or b[1].startswith(a[1] + " § "))


def covered(listed, place):
    return any(covers(a, place) for a in listed)


def beneath(folder, place):
    """Whether a place lies in a file beneath a folder. A place is read with its closing slash dropped, so the folder is
    told by the path alone: only a file beneath it has a path opening with the folder's and a slash."""
    return folder[1] is None and folder[2] is None and place[0].startswith(folder[0].rstrip("/") + "/")

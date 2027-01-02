"""Forms for design documents."""

from . import _field_of as design_field_of
from . import _over_applied as design_over_applied
from . import _part_span as design_part_span
from . import _report_fields as design_report_fields
from . import _review_evidence as design_review_evidence
from . import _vocabulary as design_vocabulary
from pathlib import Path
import record_types
import spec_text
import hashlib
import os
import re
import stat
import sys


def current_major(entries):
    """-> the major of the version the log gives, which no steer or plan-change raises: 0 in initial development, 1
    from the first goals-agreed entry, raised once by each design reassessment raising the major."""
    return (1 if any(e[0] == design_vocabulary.GOALS_AGREED for e in entries) else 0) + len(design_vocabulary.major_starts(entries))


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def of_current_major(entries):
    """-> the indexes of the log entries of the design's current major version, by the major of the version each holds, so
    research handed off before a design reassessment and handed back after it is of the major version it read."""
    major = current_major(entries)
    return [i for i, e in enumerate(entries) if design_vocabulary.entry_version(e)[0] == major]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def cut_short(entries):
    """-> the (kind, count) of each check a `reassessment` entry's or a `steer` entry's Cuts Short names, separated by
    semicolons: a check a reassessment on the user's word, or the user's call at a set's close, cut short, whose report
    binds nothing."""
    out = set()
    for k, _, f in entries:
        if k not in ("reassessment", "steer"):
            continue
        for named_ in f.get("Cuts Short", "").split(";"):
            m = re.fullmatch(r"([a-z-]+?)-(\d+)", named_.strip().strip("`"))
            if m:
                out.add((m.group(1), int(m.group(2))))
    return out


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def apply_under(entries, i):
    """-> the index of the apply entry the entry at index i lies over, the last apply entry before it with no entered
    entry between the two, or None."""
    last = next((n for n in range(i - 1, -1, -1) if entries[n][0] in ("apply", "entered")), None)
    return last if last is not None and entries[last][0] == "apply" else None


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
def later_apply_replaced(entries, i):
    """-> whether a later apply replaced what the report of the entry at index i read: whether a `post-apply-review`
    entry stands after an `apply` entry later than the one the report lies over."""
    under = apply_under(entries, i)
    later = next((n for n in range(under + 1, len(entries)) if entries[n][0] == "apply"), None) if under is not None else None
    return later is not None and any(e[0] == design_report_fields.REVIEWS[1] for e in entries[later + 1:])

# the script checks of the log the design script carries out, by the rules naming them
GOALS_AGREED_RULE = "specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]"
ENTRY_AT_VERSION_READ = "specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]"


# @canon-spec specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
def agreed_before(entries, i, read=None):
    """Whether a `goals-agreed` entry of a major version stands before the entry at index i. Given read, the version a
    check's work read, the major version is that version's, wherever the entry stands in the log: the entries from the
    design reassessment starting it, or from the log's start, to the one starting the next, so a check's entry appended
    after a design reassessment, at the earlier version its report read, is held to that version's agreement, and one
    whose own major version holds none is refused. With no read, the major version is the one the entry stands in:
    after the last design reassessment raising the major before it, or from the log's start."""
    starts = design_vocabulary.major_starts(entries[:i])
    if read is None:
        return any(e[0] == design_vocabulary.GOALS_AGREED for e in entries[max([s + 1 for s in starts], default=0):i])
    major = read[0]
    if not 1 <= major <= len(starts) + 1:
        return False
    start = starts[major - 2] + 1 if major > 1 else 0
    return any(e[0] == design_vocabulary.GOALS_AGREED for e in entries[start:starts[major - 1] if major <= len(starts) else i])


# @canon-spec specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
def gate_problems(entries, checks):
    """-> problems with the log's order over the whole log: each check's entry, one of the kinds in checks, with no
    `goals-agreed` entry before it in its major version, the one of the Design Version it holds, or, where it
    holds none, the one it stands in, so no report is of major version 0 and the goals come before the research they
    direct."""
    return ["log entry %s-%d is a check's entry with no goals-agreed entry before it in its major version (%s)"
            % (k, n, GOALS_AGREED_RULE) for i, (k, n, f) in enumerate(entries)
            if k in checks and not agreed_before(entries, i, design_vocabulary.entry_version(entries[i]) if design_field_of.VERSIONED in f else None)]


def goal_type():
    """The Design Goal type as its declaration gives it -> (its fields in order, problems with the declaration)."""
    rows, problems = design_vocabulary.declared_type(design_vocabulary.GOAL_HOME, "Design Goals")
    return tuple(row[0] for row in rows), problems

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
REQUEST, TRIAGE, BYPASS = "audit-requested", "audit-triaged", "audit-bypass"
AUDIT_OUTCOMES = ("audit-completed", "audit-failed", "audit-interrupted")
UNFINISHED_CALL = "audit-unfinished-call"  # the user's choice on an audit handed back with judgments unanswered
HISTORICAL_TRIAGES = {"audit-specs": "specs", "verify-spec-implementation": "code"}
AUDITS = (TRIAGE, *HISTORICAL_TRIAGES)
AUDIT_SKILLS = {"specs": "audit-specs", "code": "audit-spec-implementation"}


def report_fields(fields):
    """A launch records the settings before any report exists."""
    return "Model" in fields and "Design Flaws" in fields


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def log_type():
    """The Design Log Entry type, read from its declaration -> ({field: its quoted values, or () for any text}, {field:
    whether it holds a count}, {kind: its fields beside Entry and Timestamp}, problems with the declaration). A count's
    Holds opens "the count". The kinds are those of the kinds table, in its order, then those of HISTORICAL_TRIAGES,
    which earlier logs hold and the table does not give, their fields worked out from the current triage kind's."""
    rows, problems = design_vocabulary.declared_type(design_vocabulary.LOG_HOME, design_vocabulary.LOG, key="Entry")
    values = {row[0]: tuple(re.findall(r'"([^"]+)"', row[4])) for row in rows if len(row) > 5}
    counts = {row[0]: row[5].startswith("the count") for row in rows if len(row) > 5}
    kinds, table = {}, record_types.table_holding(design_vocabulary.declaration(design_vocabulary.LOG_HOME)[0] or "", "Kind")
    at = table[0].index("Fields") if table and "Fields" in table[0] else None
    for cells in table[1] if at is not None else []:
        if len(cells) == len(table[0]):
            given = [] if cells[at] == "none" else [f.strip() for f in cells[at].split(",")]
            kind = cells[0].strip("`")
            problems.extend((design_vocabulary.LOG_HOME[0], f"{kind} names an undeclared log field: {key}") for key in given if key not in values)
            kinds[kind] = tuple(given)
    # an earlier triage kind holds the check's fields of today's, and the audit's fields it was logged with
    if TRIAGE in kinds:
        check = tuple(key for key in kinds[TRIAGE] if key not in ("Audit", "Audit Report", "Request"))
        for kind, audit in HISTORICAL_TRIAGES.items():
            kinds[kind] = check + ("Audit Kind",) + (("Settled Sub-scopes",) if audit == "specs" else ())
    if not kinds:
        problems.append((design_vocabulary.LOG_HOME[0], "the Design Log Entry type gives no table of its kinds"))
    return values, counts, kinds, problems
SETTLED_JUDGMENTS = "Settled Judgments"


def optional_entry_fields(root=None):
    """-> the Design Log Entry type's optional fields, each held only where it is
    given, Design Version and Cuts Short among them."""
    rows, _ = design_vocabulary.declared_type(design_vocabulary.LOG_HOME, design_vocabulary.LOG, key="Entry")
    return tuple(row[0] for row in rows if len(row) > 2 and row[2] == "false")


def retired_type():
    """The Retired Phrase type as its declaration gives it -> (its fields in order, the fields it requires,
    problems with the declaration)."""
    rows, problems = design_vocabulary.declared_type(design_vocabulary.RETIRED_HOME, design_vocabulary.RETIRED, key="Phrase")
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), problems

# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment
# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Approach Principle
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Frame Outcome
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Scope Case
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective
PLAN_TYPES = {design_vocabulary.AREAS: (design_vocabulary.AREA_HOME, "Area"), design_vocabulary.OUTCOMES: (design_vocabulary.OUTCOME_HOME, "Name"), "Scope Cases": (design_vocabulary.CASE_HOME, "Name"),
              "Approach Principles": (design_vocabulary.PRINCIPLE_HOME, "Name"), "Design Plan Steps": (design_vocabulary.STEP_HOME, "Name"),
              "Step Objectives": (design_vocabulary.OBJECTIVE_HOME, "Name"), "Design Plan Step Drafts": (design_vocabulary.DRAFT_HOME, "Place"),
              "Read Assessments": (design_vocabulary.ASSESSMENT_HOME, "Area")}


def plan_type(plural):
    """One of PLAN_TYPES as its declaration gives it -> (its fields in order, the fields it requires, problems with the
    declaration)."""
    home, key = PLAN_TYPES[plural]
    rows, problems = design_vocabulary.declared_type(home, plural, key=key)
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), problems


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def impact_members():
    """-> the members of a Read Assessment's Impacts as the canon declares them, the rows of its table keyed by Impact,
    in order, and problems with the declaration."""
    body, path = design_vocabulary.declaration(design_vocabulary.IMPACTS_HOME)
    table = record_types.table_holding(body or "", "Impact")
    members = [row[0].strip("`") for row in table[1]] if table else []
    return tuple(members), [] if members else [(path, "no table gives the members of Read Assessment Impacts")]

# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
STATES = ("not-started", "in-progress", "approved", "directed", "applying", "complete", "abandoned")

# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# the states a design finishes in
FINISHED = ("complete", "abandoned")
STATUS_RULE = ("specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks "
               "[Name: status-a-state-of-a-design]")


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
def status_unread(status):
    """-> why a design's own Status is taken for no state, or None where it is one of STATES: a Status missing, or
    written as none of the states a design moves through, is read as no state, never as an unfinished design, so no
    action writes the design until the user names its state and the builder writes it."""
    if status in STATES:
        return None
    return ("its Status is %s, which is no state of a design (%s): bring it to the user, write the state the user names, "
            "and until then no action writes the design (%s)"
            % (("`%s`" % status) if status else "missing", ", ".join(STATES), STATUS_RULE))
KEY = r"\*\*([A-Z][A-Za-z ]*):\*\*"


def header_text(text):
    """-> a design's or a diagnosis's text before its first level-two heading, where its title and its fields stand."""
    first = next((n for _, n in design_part_span.level_two(text)), None)
    return text if first is None else "\n".join(text.split("\n")[:first])


def field_blocks(body):
    """Yield the [(key, value)] of each block of fields a text holds at its margin, as the one reader gives each, a
    value's lines joined by a space."""
    lines, i = body.split("\n"), 0
    while i < len(lines):
        if record_types.opens_key(lines[i]) and not record_types.indent(lines[i]):
            block, after = record_types.read_block(lines, i, 0, len(lines))
            yield [(f["key"], " ".join(str(record_types.value_of(f)).split())) for f in block]
            i = max(after, i + 1)
        else:
            i += 1


def opening_fields(body):
    """-> [(key, value)] of the first block of fields a text holds."""
    return next(field_blocks(body), [])



# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def history_path(design):
    folder = design.parent
    if folder.name == "archive":
        folder = folder.parent
    return folder.parent / "history" / folder.name / design.stem / "direction.json"


def publication_turn(design):
    """Serialize short publications across both skills without taking the validation turn."""
    import search
    import tempfile
    project = os.path.normcase(str(history_path(design.resolve()).parents[3]))
    key = hashlib.sha256(os.fsencode(project)).hexdigest()
    lock = search.FileLock(Path(tempfile.gettempdir()) / ("spec-of-record-" + key + ".lock"))
    lock.take()
    return lock


def continuation(design):
    """A decision belongs to one exact original, including its original line endings."""
    import json
    path = history_path(design)
    # The independent copy is published first. If a crash split the two
    # publications, it must point to exactly the previous primary receipt.
    backup = path.with_suffix(".recorded")
    if not path.is_file() and not backup.is_file():
        if path.parent.is_dir() and not (path.parent / "evidence").is_dir():
            raise ValueError("missing application history for " + design.name)
        return None
    data = json.loads((path if path.is_file() else backup).read_text(encoding="utf-8"))
    if path.is_file() and backup.is_file():
        saved = json.loads(backup.read_text(encoding="utf-8"))
        if saved != data:
            if (saved.get("previous") != data.get("proof") or not data.get("proof")
                    or data.get("proof") != history_digest({k: v for k, v in data.items() if k != "proof"})):
                raise ValueError("conflicting application history for " + design.name)
            data = saved
    proof = data.pop("proof", None)
    if proof != history_digest(data) or data.get("identity") != [path.parent.parent.name, design.stem]:
        raise ValueError("damaged or misplaced application history for " + design.name)
    if data["original"] != hashlib.sha256(design.read_bytes()).hexdigest():
        raise ValueError("the frozen revision changed, application authority does not transfer")
    return data


def history_digest(data):
    import json
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def dependency_view(text, pending):
    """Render the effective set in the continuation, including for a legacy header."""
    field = "**Depends On Designs:** " + ("; ".join(pending) or "none")
    pattern = r"^\*\*Depends On Designs:\*\* .*?$"
    if re.search(pattern, text, re.M):
        return re.sub(pattern, lambda m: field + (" \\" if m[0].endswith("\\") else ""), text, count=1, flags=re.M)
    return re.sub(r"^\*\*Status:\*\*", lambda m: field + " \\\n" + m[0], text, count=1, flags=re.M)


def effective_text(design):
    state = continuation(design)
    if not state:
        return spec_text.read(design).replace("\r\n", "\n")
    if state.get("resolve_dependencies"):
        return state["view"]
    pending = [name for name in state["dependencies"]
               if rename(name, state["identity"][0], state["identity"][0]) not in state["released"]]
    return dependency_view(state["view"], pending)


def directed_at(design):
    state = continuation(design)
    return state["authority"] if state else None


def read_design(f):
    """-> (file name, [(key, value)], [level-two heading], text) for one design document: its header's fields, each
    under the key it is written with, and its headings, a former name given as the name the form gives now."""
    text = effective_text(f)
    return f.stem, opening_fields(header_text(text)), [design_vocabulary.OBSERVATIONS if title == design_vocabulary.FORMER_OBSERVATIONS else title for title, _ in design_part_span.level_two(text)], text


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def is_design(f):
    return spec_text.read(f).lstrip("\ufeff").startswith("# Design Document")


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def is_plans_folder(folder):
    """Whether a directory is a plans folder, a skill's plans directory, `.ai/plans/<skill-name>/`, there yet or not."""
    folder = Path(folder).resolve()
    return folder.name.casefold() not in ("briefs", "history") and folder.parent.name == "plans" and folder.parent.parent.name == ".ai"


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs
def locate_brief(name):
    """Return the sole matching regular file and its identity at lookup, without reading a brief."""
    name = name.removeprefix("./")
    if not name or Path(name).name != name or name in (".", "..") or ":" in name or "\\" in name:
        raise ValueError("expected a brief filename")
    home = Path(".ai/plans/briefs")
    matches = []
    for folder in (home, home / "archive"):
        path = folder / name
        if path.resolve() != Path.cwd() / path:
            raise ValueError("brief path redirected: %s" % path)
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("no regular brief: %s" % path)
        matches.append((path, info))
    if len(matches) != 1:
        raise ValueError("%s brief: %s" % ("ambiguous" if matches else "missing", name))
    path, info = matches[0]
    identity = (str(path), info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)
    return path, hashlib.sha256(repr(identity).encode()).hexdigest()


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs
def find_brief(name):
    try:
        path, identity = locate_brief(name)
    except (OSError, ValueError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 1
    print(path.as_posix())
    if path.parent.name == "briefs":
        print("Selection:", identity)
    return 0


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Briefs a Design Refers To
def archive_brief(value):
    """Move only the active file selected at lookup, without replacing an existing destination."""
    name, selection = value
    try:
        path, identity = locate_brief(name)
        if path.parent.name != "briefs" or identity != selection:
            raise ValueError("brief already archived or changed: %s" % name)
        target = path.parent / "archive" / name
        target.parent.mkdir(exist_ok=True)
        if os.name == "nt":
            path.rename(target)  # Windows refuses an existing destination.
        else:
            os.link(path, target)
            path.unlink()
    except (OSError, ValueError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 1
    print(target.as_posix())
    return 0


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def read_designs(folder):
    """-> every design of the workstack, each standing in a plans folder, its file directly in it: those in folder,
    named by file name, and those in each other skill's plans folder beside it, named by that folder's name, a slash
    and the file name, their Spawned By and Depends On Designs named the same way, as a design document's form has
    them; none where folder is no plans folder, so a design standing anywhere else, in an archive beneath
    a plans folder among them, is read as no design of the workstack, whatever folder an action is run from."""
    folder = Path(folder).resolve()
    if not is_plans_folder(folder):
        return []
    out = [read_design(f) for f in sorted(folder.glob("*.md")) if is_design(f)] if folder.is_dir() else []
    for other in sorted(p for p in folder.parent.iterdir() if p.is_dir() and p != folder):
        if not is_plans_folder(other):
            continue
        for f in sorted(other.glob("*.md")):
            if not is_design(f):
                continue
            name, fields, sections, text = read_design(f)
            fields = [(k, rename(v, other.name, folder.name)) if k in ("Spawned By", design_vocabulary.DEPENDS_ON) else (k, v) for k, v in fields]
            out.append((other.name + "/" + name, fields, sections, text))
    return out


def rename(value, own, base):
    """A list of design names as a design in folder own writes it, named as one in folder base reads them."""
    out = []
    for d in named(value):
        full = d if "/" in d else own + "/" + d
        out.append(full.split("/", 1)[1] if full.startswith(base + "/") else full)
    return "; ".join(out) or "none"


def named(value):
    """-> the design documents a Spawned By or Depends On Designs value names; none for none."""
    if value.strip().lower() in ("", "none"):
        return []
    return [n.strip().strip("`") for n in value.split(";") if n.strip()]
BLOCKS_RULE = "specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What"

# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# what a name of a design standing unfinished in a plans folder is read as, beside FINISHED_NAME and GONE_NAME; the
# kinds of entry that begin or continue work past a design's frame; and what is said of a design standing in no plans
# folder
UNFINISHED_NAME = "unfinished"
PAST_THE_FRAME = ("drafting-finished", "review-started", "validation", "apply-authorized", "plan-change", "design-refactor-refine", "self-review", "another-round", "plan-approval", "step-back", "apply")

# those of them entering a check, which checks the proposal's goals and frame until the user agrees to them
CHECKING_ENTRIES = ("review-started", "validation", "self-review", "another-round")
NO_PLANS_FOLDER = "it stands in no plans folder, so it is read as no design of the workstack and written by no action (%s)" % BLOCKS_RULE


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def read_name(designs, name):
    """-> what a name in a Depends On Designs means, read from the designs of the plans folders as they stand,
    {name: {field: value}} as read_designs names them: GONE_NAME where no design of that name stands in a plans
    folder, FINISHED_NAME where one stands there complete or abandoned, and UNFINISHED_NAME where one stands there in
    any other Status."""
    if name not in designs:
        return design_vocabulary.GONE_NAME
    return design_vocabulary.FINISHED_NAME if designs[name].get("Status", "") in FINISHED else UNFINISHED_NAME


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def own_names(design):
    """-> [(name, what it means)] for each design the Depends On Designs of the design at this path names, each read
    by read_name from the plans folders as they stand, in the order the field holds them; or None where the design
    stands in no plans folder."""
    folder = Path(design).resolve().parent
    if not is_plans_folder(folder):
        return None
    designs = {name: dict(fields) for name, fields, _, _ in read_designs(folder)}
    held = rename(dict(read_design(Path(design))[1]).get(design_vocabulary.DEPENDS_ON, ""), folder.name, folder.name)
    return [(d, read_name(designs, d)) for d in named(held)]


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def held_back(design, kind):
    """Return any refusal for this entry against the effective design and its dependencies."""
    names = own_names(design)
    if names is None:
        return [NO_PLANS_FOLDER]
    _, fields, _, text = read_design(Path(design))
    status = dict(fields).get("Status", "")
    # a design whose own Status is no state takes no entry until the state the user names is written
    if fault := status_unread(status):
        return [fault]
    if status in FINISHED or kind == "observation-triaged":
        return []
    changed = ["%s, %s" % (d, r) for d, r in names if r != UNFINISHED_NAME]
    if changed:
        return ["its Depends On Designs names %s: its foundation has changed, and only observation triage is allowed until "
                "--free-design frees it (%s)" % ("; ".join(changed), BLOCKS_RULE)]
    blocking = [d for d, r in names if r == UNFINISHED_NAME]
    checks_the_proposal = kind in CHECKING_ENTRIES and design_review_evidence.review_stage(text) == "proposal"
    if blocking and kind == "plan-approval":
        if design_review_evidence.activity_progress(design_over_applied.log_entries(text),
                                                    design_vocabulary.steer_changes(text)) == (True, True):
            return []
    if blocking and kind in PAST_THE_FRAME and not checks_the_proposal:
        return ["%s %s entry begins or continues work past the frame, and its Depends On Designs names %s, unfinished: a "
                "blocked design is worked no further than its agreed goals and frame (%s)"
                % ("an" if kind[0] in "aeiou" else "a", kind, "; ".join(blocking), BLOCKS_RULE)]
    return []

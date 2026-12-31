"""Entries for design documents."""

import datetime
import audit_requests
import design_evidence
from . import _with_entry as design_with_entry
import constructs
from . import _inventory as design_inventory
from . import _review_basis as design_review_basis
from . import _verification as design_verification
import record_types
import spec_text
import re


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def entry_fields(kind, fields, kinds, logged):
    """Return fields owed in schema order, taking the recorded form into account on replay."""
    held, keys = dict(fields), [k for k, _ in fields]
    if kind == design_evidence.DESIGN_REASSESSMENT:
        return design_inventory.reassessment_fields(held, kinds[kind], logged)
    if kind == design_evidence.REQUEST:
        omitted = {design_evidence.AUDIT_KIND} if logged and design_evidence.AUDIT_KIND not in held else set()
        selection = {"Requested Readings", "Selected Runs", "Audit Inputs"}
        if held.get("Audit") == "code":
            omitted.update(selection | {"Settled Sub-scopes"})
        elif logged and "Selected Runs" not in held:
            omitted.update(selection)
            if held.get(design_evidence.AUDIT_KIND) == "targeted" and "Settled Sub-scopes" not in held:
                omitted.add("Settled Sub-scopes")
        return [field for field in kinds[kind] if field not in omitted]
    run = kind in design_evidence.AUDIT_KINDS.values()
    earlier_run = run and logged and design_evidence.AUDIT_KIND not in keys
    leaves = (
        (logged and "Report Digests" not in keys, ["Report Digests"]),
        (logged and "Frame Changes" not in keys, ["Frame Changes"]),
        (run and not earlier_run and held.get(design_evidence.AUDIT_KIND) != "full", design_evidence.SUB_SCOPE_FIELDS),
        # only an audit of the specs counts its unanswered judgments
        (kind == "audit-completed" and held.get("Audit") != "specs", ["Unanswered"]),
        # entered under the form that held no count of unanswered judgments
        (kind == "audit-completed" and logged and "Unanswered" not in keys, ["Unanswered"]),
        # entered under the form that did not record the round's judgments
        (kind in design_evidence.REVIEWS and logged and design_evidence.SETTLED_JUDGMENTS not in keys, [design_evidence.SETTLED_JUDGMENTS]),
        # entered under the form that knew no targeted audit, its run a full one
        (earlier_run, [design_evidence.AUDIT_KIND]),
        # entered before its kind held an Activity
        (kind in (*design_review_basis.READINGS, "direct-edit") and logged and design_evidence.ACTIVITY not in keys, [design_evidence.ACTIVITY]),
    )
    left = {field for holds, names in leaves if holds for field in names}
    return [key for key in kinds[kind] if key not in left]


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def entry_problems(kind, fields, values, counts, kinds, logged=False):
    """-> problems with one log entry's kind and its fields beside Entry and Timestamp, [(field, value)]: a kind the
    table does not give, fields other than those entry_fields has it owe, in their order, and a value outside its
    field's Values, a Cause in neither of its forms, a count not a whole number, or an empty value."""
    if kind not in kinds:
        return ["a log entry's kind is not one of %s: %s" % (", ".join(kinds), kind)]
    keys, an = [k for k, _ in fields], "an" if kind[0] in "aeiou" else "a"
    try:
        given = entry_fields(kind, fields, kinds, logged)
    except ValueError as error:
        return [str(error)]
    # a field the type requires of no entry, Cuts Short among them, is held only where it is given
    optional = design_evidence.optional_entry_fields()
    if keys != [k for k in given if k in keys or k not in optional]:
        return [constructs.block_refusal("%s %s entry" % (an, kind), keys, given, [k for k in given if k not in optional],
                                         owner="its kind")]
    problems = design_verification.judgment_key_problems(design_verification.recorded_judgments(dict(fields))) if design_evidence.SETTLED_JUDGMENTS in keys else []
    for k, v in fields:
        if not v:
            problems.append("%s %s entry's %s is empty" % (an, kind, k))
        elif k == design_evidence.CAUSE and design_evidence.read_cause(v) is None:
            problems.append("%s %s entry's %s is neither `%s:` and each design the design was freed from, followed by %s "
                            "or %s, separated by semicolons, nor `%s:` and one of %s: %s"
                            % (an, kind, k, design_evidence.CHANGED_FOUNDATION, design_evidence.FINISHED_NAME, design_evidence.GONE_NAME, design_evidence.STEP_BACK, ", ".join(design_evidence.STEP_BACK_CAUSES), v))
        elif k in design_evidence.SUB_SCOPE_FIELDS:
            problems += design_evidence.sub_scope_problems(an, kind, k, v)
        elif values.get(k) and v not in values[k]:
            problems.append("%s %s entry's %s is not one of %s: %s" % (an, kind, k, ", ".join(values[k]), v))
        elif counts.get(k) and not re.fullmatch(r"\d+", v):
            problems.append("%s %s entry's %s is not a whole number: %s" % (an, kind, k, v))
    return problems


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def check_log(body, finished=False):
    """-> problems with a Design Log Entries section: a Records field, and each entry its kind's fields, its Entry
    its kind and its count among its kind from 1 in the order the entries stand, and its Timestamp a UTC time no
    earlier than the one before it."""
    entries = design_evidence.records(body)
    if entries is None:
        return ["%s has no Records field" % design_evidence.LOG]
    if not entries:
        return ["%s holds no entry" % design_evidence.LOG]
    values, counts, kinds, declared = design_evidence.log_type()
    if not kinds:
        return [p for _, p in declared]
    problems, seen, last, history = [], {}, "", []
    for fields in entries:
        if [k for k, _ in fields[:2]] != ["Entry", "Timestamp"]:
            problems.append("a log entry does not open with Entry and Timestamp: " + ", ".join(k for k, _ in fields))
            continue
        entry, stamp_ = fields[0][1].strip(), fields[1][1].strip()
        m = re.fullmatch(r"([a-z-]+?)-(\d+)", entry)
        if not m:
            problems.append("a log entry's Entry is not its kind and its count: " + entry)
            continue
        kind = m.group(1)
        counter = design_with_entry.review_kind(kind)
        seen[counter] = seen.get(counter, 0) + 1
        if int(m.group(2)) != seen[counter]:
            problems.append("log entry %s is not counted in order, it is %s-%d" % (entry, kind, seen[counter]))
        try:
            datetime.datetime.strptime(stamp_, "%Y-%m-%dT%H:%M:%SZ")
            valid_time = design_evidence.TIMESTAMP.fullmatch(stamp_)
        except ValueError:
            valid_time = False
        if not valid_time:
            problems.append("log entry %s's Timestamp is not a UTC time as a stamp writes one: %s" % (entry, stamp_))
        elif stamp_ < last:
            problems.append("log entry %s's Timestamp is earlier than the one before it: %s" % (entry, stamp_))
        else:
            last = stamp_
        # an entry's Design Version stands right after its Timestamp, held to the log's version by check_form
        rest = [(k, v.strip()) for k, v in fields[2:]]
        rest = rest[1:] if rest and rest[0][0] == design_evidence.VERSIONED else rest
        problems += ["log entry %s: %s" % (entry, p) for p in entry_problems(kind, rest, values, counts, kinds, logged=True)]
        history.append((kind, seen[counter], dict(rest)))
    try:
        audit_requests.audit_history(history, finished=finished)
    except ValueError as error:
        problems.append(str(error))
    return problems


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def check_retired(body):
    """-> problems with a Retired Phrases section: a Records field, and each record its type's fields in order, those
    it requires present, no two sharing a Phrase."""
    phrases = design_evidence.records(body)
    if phrases is None:
        return ["%s has no Records field" % design_evidence.RETIRED]
    if not phrases:
        return ["%s holds no record" % design_evidence.RETIRED]
    fields, required, declared = design_evidence.retired_type()
    if not fields:
        return [p for _, p in declared]
    problems, seen = [], set()
    for record in phrases:
        keys = [k for k, _ in record]
        if [k for k in fields if k in keys] != keys or not set(required) <= set(keys):
            problems.append(constructs.block_refusal("a retired phrase", keys, fields, required))
            continue
        phrase = record[0][1].strip()
        if phrase.lower() in seen:
            problems.append("two retired phrases share the Phrase " + phrase)
        seen.add(phrase.lower())
    return problems


def steer_table_problems():
    """-> problems with the Steering Decision, Design Goal, Name Binding, Assessed Area, Frame Outcome, Design Plan
    Step, Step Objective, Read Assessment, Design Log Entry and Retired Phrase types' declarations, and with Read
    Assessment Impacts', which this tooling reads their records' fields and values from."""
    return design_evidence.steer_type()[3] + design_evidence.goal_type()[1] + design_evidence.binding_type()[3] + design_evidence.log_type()[3] + design_evidence.retired_type()[2] \
        + [p for plural in design_evidence.PLAN_TYPES for p in design_evidence.plan_type(plural)[2]] + design_evidence.impact_members()[1]


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def reliance_problems(scope, depends_on, own):
    """-> the problem of a design whose Scope holds a Reliances field, which its form does not take, a design naming
    the designs it depends on in its Depends On Designs alone: it names each design a Reliance names that depends_on,
    the design's Depends On Designs, does not, each name read as a design in the folder own writes it; [] where the
    Scope holds no such field."""
    items = design_evidence.records_read(scope, "Reliances")
    if items is None:
        return []
    relied = [str(record_types.value_of(design_evidence.values_of(it)["Design"])).strip().strip("`") for it in items if "Design" in design_evidence.values_of(it)]
    held = design_evidence.named(design_evidence.rename(depends_on, own, own))
    missing = [d for d in dict.fromkeys(design_evidence.named(design_evidence.rename("; ".join(relied), own, own))) if d not in held]
    return ["its frame's Scope holds a Reliances field, which its form does not take: a design names the designs it depends on in "
            "its Depends On Designs alone" + ("; its Reliances name %s, which its Depends On Designs does not"
                                              % "; ".join(missing) if missing else "")]


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
# @canon-spec specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def header_problems(design, fields, text):
    """-> problems with the header of the design at this path, its fields [(key, value)] as read_design gives them and
    text its text, each naming the field it is a problem of: a field its form does not take, one it requires left
    out, or its fields out of their order; a Version that is no version, is written at its default or is not the one
    the design's log gives; a Name that is empty, no slug or not its file's name; a Status that is no state; a Scope
    that is no scope a design may declare, or code where its plans folder does not set it or not code where it does;
    and a Validated that is neither none nor a stamp, or not the stamp its Status asks."""
    problems, keys, values = [], [k for k, _ in fields], dict(fields)
    # each field the form does not take is reported by this one rule, whatever the design's Status
    if keys not in (list(design_evidence.FIELDS), list(design_evidence.UNVERSIONED)):
        problems.append(constructs.block_refusal("its header", keys, design_evidence.FIELDS, design_evidence.UNVERSIONED, owner="its form"))
    # the header's Version the one the log gives, never written at 0.1.0, its default
    given = design_evidence.design_version(design_evidence.log_entries(text), design_evidence.steer_changes(text))
    if "Version" in values and design_evidence.parse_version(values["Version"]) is None:
        problems.append("Version is not major.minor.revision: " + values["Version"])
    elif "Version" in values and design_evidence.parse_version(values["Version"]) == design_evidence.FIRST_VERSION:
        problems.append("Version is written at its default, %s" % design_evidence.version_text(design_evidence.FIRST_VERSION))
    elif "Version" in values and design_evidence.parse_version(values["Version"]) != given:
        problems.append("Version is %s, where its log gives %s" % (values["Version"], design_evidence.version_text(given)))
    # the Name is the design's slug, and its file is {Name}.md
    if not values.get("Name"):
        problems.append("Name is empty")
    elif design_evidence.kebab(values["Name"]) != values["Name"]:
        problems.append("Name is not a slug: " + values["Name"])
    elif values["Name"] != design.stem:
        problems.append("Name is not its file name without .md: " + values["Name"])
    if values.get("Status", "") not in design_evidence.STATES:
        problems.append("Status is not a state: " + values.get("Status", ""))
    declared = design_evidence.declared_scopes()
    if values.get(design_evidence.DESIGN_SCOPE, "") not in declared:
        problems.append("Scope is not %s: %s" % (design_evidence.scope_list(declared), values.get(design_evidence.DESIGN_SCOPE, "")))
    # the folder sets whether the Scope is code
    if values.get(design_evidence.DESIGN_SCOPE) and (values[design_evidence.DESIGN_SCOPE] == spec_text.CODE) != (design.resolve().parent.name == design_evidence.CODE_PLANS):
        problems.append("Scope is code for a design under .ai/plans/%s/ and for no other: %s" % (design_evidence.CODE_PLANS, values[design_evidence.DESIGN_SCOPE]))
    # no design is validated by hand
    validated = values.get("Validated", "")
    if validated.lower() != "none" and not design_evidence.STAMP.match(validated):
        problems.append("Validated is neither none nor a stamp: %s" % validated)
    elif values.get("Status") == "approved" and not design_evidence.STAMP.match(validated):
        problems.append("approved, but no validation review has stamped it")
    elif values.get("Status") == "approved" and design_evidence.validation(text, fields)[0] != "validated":
        problems.append("approved, but edited since its validation review stamped it")
    elif values.get("Status") in ("applying", "complete") and not design_evidence.STAMP.match(validated):
        problems.append(values["Status"] + ", but no validation review stamped it")
    return problems


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def sections_owed(sections, values):
    """-> the sections the form gives a design holding these level-two headings and these header values, in the
    form's order: each it holds, and each it requires that it does not, the goals required but in a design complete or
    abandoned, and the Impact on the Application Specs a canon design's alone."""
    return [s for s in design_evidence.SECTIONS
            if (s in sections or (s not in design_evidence.OPTIONAL and (s not in design_evidence.UNTIL_FINISHED or values.get("Status") not in design_evidence.FINISHED)))
            and (s != design_evidence.IMPACT or values.get(design_evidence.DESIGN_SCOPE) == spec_text.CANON_SPECS)]


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/design-goal.md § Design Goal
def goals_problems(goals, values):
    """-> problems with a design's Design Goals section, goals its body, or None where the design holds none, and
    values its header's: the problems check_goals gives of its records, and goals not yet stated in a design approved
    or further."""
    if goals is None:
        return []
    problems = design_evidence.check_goals(goals)
    if goals.strip() == design_evidence.NOT_YET_STATED and values.get("Status") in ("approved", "applying", "complete"):
        problems.append(values["Status"] + ", but its design goals are not yet stated")
    return problems


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def definitions_in(files):
    """projected_definitions over each file of `files` holding a table of fields, the constructs' and the diagrams'."""
    return {**design_evidence.projected_definitions(files.get(constructs.HOME, "")),
            **design_evidence.projected_definitions(files.get(constructs.DIAGRAMS_HOME, ""))}

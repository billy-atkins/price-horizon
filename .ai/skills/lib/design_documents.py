#!/usr/bin/env python3
"""The design document tooling the skills writing design documents share: the validation review, which holds a design
document to its form, its references within, the lineage from research to its steps and each step's Drafts, each Place
against its step's What, each Draft of text by the construct checks of the constructs module and the references it makes,
and each Draft of code by its spec annotations, before the apply, drawing only on the document, the reports of the
handed-off judgments its log names that read_entries gives, the canon's declarations of its form and, for a Draft, the
specs as they stand, and stamps a design that passes; and the builder's tools, which append a design's log entries,
check a design's own names and free it of each finished or gone design it names, check the headings a proposal refers to,
the places its steps' What names against its Scope and the constructs a file in scope states, through the same checks,
for its self-review at the apply, show and check the wording a design retires, list the files changed outside the steps'
bound, check the work against the specs' and the code's script checks in spec_checks and code_checks, check the
workstack, show a design's header and goals, show a design's audit choice and refuse a settled one leaving out a
required sub-scope, show a validation, list the parts of a design naming one of its parts, write references' links, run
the tests of each script a set of changed files holds a file of, and show what a Refactor and Refine cycle changed. A
check's entry is appended only once its report, in the design's folder, holds the form the canon gives a check's report
and its records cover what the canon has the design script check of them, its counts taken from it; a reviewer's part of
a review's report, and a handed-off judgment's report, is checked by the same units before it is taken in.

A design document must hold the form the canon sets for it, and the workstack its lineage draws must hold
together. Its actions are flags, as a skill's script takes them.

Standard library only, git aside, which the actions reading a design's changes against the last commit read through, and run by
no agent directly: each skill writing design documents calls main from its own entry script with its own plans
folder, as a skill's shared code is called.
"""

import argparse
import bisect
import collections
import contextlib
import datetime
import functools
import hashlib
import io
import json
import os
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from dataclasses import dataclass, replace
from pathlib import Path, PurePosixPath

import citation_links
import constructs
import layout
import reading
import follow_ups
import record_types
import spec_text
from spec_text import OWNED_CHECK_TABLES, section_at_level, REGISTRY, canon_texts, lineages, parse_citation, md_files, read, registry, scope_paths, sections, skill_dirs, spec_texts
from spec_text import NO_WINDOW, background_worker, CommitTree, fixtures_of, indexed, strip_fences, tracked
from spec_text import FIXTURE, FIXTURES, TESTS as TEST_FOLDER, OPERATIVE, durable_kind
from spec_text import APPLICATION_SPECS, CANON_SPECS, CODE, DOCUMENTATION, FIXTURE_FILES, OTHER, run_sub_scopes, scope_tree
from spec_text import SCRATCH_SPACE, audit_read
from spec_text import resolve as resolve_citation


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
# the table of the scopes a design may declare, read from the canon beside the script, and the scopes any design's
# steps may name beside its own Scope's bound
DECLARED_HOME = ("specs/methodology/working-files/design-document/scope-a-design-declares.md", "The Scope a Design Declares")
ANY_DESIGN_NAMES = (DOCUMENTATION, OTHER)
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
PLANS =".ai/plans/design-specs"  # set by the entry script calling main
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
CODE_PLANS = "implement-specs"  # the plans folder of the designs changing code, whose Scope is code
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
FIELDS = ("Name", "Version", "Status", "Source", "Scope", "Spawned By", "Depends On Designs", "Validated")
DESIGN_SCOPE = "Scope"  # the header's field declaring the design's Scope
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# a design holding no version is read as 0.1.0, the version's default, left out
UNVERSIONED = tuple(f for f in FIELDS if f != "Version")
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the one field naming the designs a design depends on
DEPENDS_ON = "Depends On Designs"
# @canon-spec specs/methodology/working-files/stamp.md § A Stamp
# a UTC timestamp and a content hash; a design document's Validated stamp leaves out the Validated and Status fields.
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z sha256:[0-9a-f]{16}$")
# @canon-spec specs/methodology/working-files/stamp.md § A Stamp
TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/stamp.md § A Stamp
UNSTAMPED = ("Validated", "Status")
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
LOG = "Design Log Entries"
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation
OBSERVATIONS = "Kept Observations"
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
# the names a design written before that form holds, each read as the name the form gives now
FORMER_OBSERVATIONS, FORMER_USER_WORDS = "Observations", "User's Words"
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/stamp.md § A Stamp
# an observation kept after the stamp leaves it current, and so does a log entry naming no report the validation reads
UNSTAMPED_SECTIONS = (LOG, OBSERVATIONS, FORMER_OBSERVATIONS)
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
IMPACT = "Impact on the Application Specs"  # a canon design's, and no other design's
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
RETIRED = "Retired Phrases"
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
SECTIONS = ("The Problem", "Design Goals", "Name Bindings", "The Design Frame", "Steering Decisions", "Design Plan Steps", RETIRED, IMPACT, LOG, "Out of Scope", OBSERVATIONS)
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the log is required once its first entry is appended, so a design with none holds no section; the Kept Observations once
# the builder keeps its first observation
OPTIONAL = ("Name Bindings", "Steering Decisions", RETIRED, LOG, OBSERVATIONS)
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the goals, required as the frame is, but in a design complete or abandoned
UNTIL_FINISHED = ("Design Goals",)
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the design frame's level-three headings, in order, two of them record sections
FRAME = ("Scope", "Assessed Areas", "Approach", "Frame Outcomes")
AREAS, OUTCOMES = "Assessed Areas", "Frame Outcomes"
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the part a frame carrying earlier research holds after its Assessed Areas: its title, and the one an older design holds
CARRIED_FORWARD = ("Question Links", "Research Carried Forward")
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Approach Principle
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Scope Case
# the frame's Scope's cases and the Approach's principles, each by its frame part, its field, its label and its own type's
# Plural Name
FRAME_RECORDS = (("Scope", "Cases", "a case", "Scope Cases"), ("Approach", "Principles", "a principle", "Approach Principles"))
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Frame Part
# the types extending the Frame Part, each part named and resting on goals
FRAME_PART_TYPES = ("Frame Outcomes", "Scope Cases", "Approach Principles")
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the text a frame part not yet stated holds, which no design approved or further holds
NOT_YET_STATED = "Not yet stated."
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# the text a step section holds until drafting states the steps, which no design approved or further holds
NOT_YET_DRAFTED = "Not yet drafted."
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
# where the Steering Decision type is declared: its fields and its Type's values are read from that declaration,
# this tooling holding no copy of them
STEER_HOME = ("specs/methodology/working-files/steering-decision.md", "Steering Decision")
# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
# where the table of which reports bind a design stands, run in place
OVER_APPLIED_HOME = "specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md"
# @canon-spec specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact
# where the table of which searches ask for exact stands, run in place
SEARCH_HOME = "specs/methodology/working-files/checks-report/search.md"
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding
# where the Name Binding type is declared, its fields and its kinds read from that declaration
BINDING_HOME = ("specs/methodology/working-files/design-document/parts-of-a-design-document.md",
                "Parts of a Design Document § Names Within a Design § Name Binding")
# @canon-spec specs/methodology/working-files/design-goal.md § Design Goal
GOAL_HOME = ("specs/methodology/working-files/design-goal.md", "Design Goal")
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step
STEP_HOME = ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step")
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
LOG_HOME = ("specs/methodology/working-files/design-log-entry.md", "Design Log Entry")
# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
RETIRED_HOME = ("specs/methodology/working-files/retired-phrase.md", "Retired Phrase")
# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
AREA_HOME = ("specs/methodology/working-files/design-document/assessed-area.md", "Assessed Area")
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Frame Outcome
OUTCOME_HOME = ("specs/methodology/working-files/design-document/frame-part.md", "Frame Outcome")
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Scope Case
CASE_HOME = ("specs/methodology/working-files/design-document/frame-part.md", "Scope Case")
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Approach Principle
PRINCIPLE_HOME = ("specs/methodology/working-files/design-document/frame-part.md", "Approach Principle")
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective
OBJECTIVE_HOME = ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step § Step Objective")
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
DRAFT_HOME = ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step § Design Plan Step Draft")
# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment
ASSESSMENT_HOME = ("specs/methodology/working-files/checks-report/read-assessment.md", "Read Assessment")
# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Read Assessment Impacts
IMPACTS_HOME = ("specs/methodology/working-files/checks-report/read-assessment.md", "Read Assessment § Read Assessment Impacts")


def declaration(home):
    """-> (the text of the section declaring a type, or None, and the file's path): a level-two section whole, or a
    section beneath one, named by its lineage, its own text, to its next heading. It is read from the canon of the
    files the script's own code stands in, whatever project the script is run in or root it is given, so a form is read from
    the canon as it stands, and what the script checks is read from that project or root."""
    from spec_text import own_files
    path, title = home
    base = own_files()
    if not (base / path).exists():
        return None, path
    text = read((base / path)).replace("\r\n", "\n")
    if " § " not in title:
        return section(text, title) or "", path
    found = sections(text).get(title)
    return ("\n".join(text.split("\n")[found[0] + 1:found[1]]) if found else ""), path


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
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
    extends = next((re.search(r"`§ ([^`]+)`", l) for l in lines if l.startswith("**Extends:** ")), None)
    base, base_problems = declared_type((home[0], extends.group(1)), None, key=key) if extends else ([], [])
    if not extends and "**Reference Key:** " + key not in lines:
        problems.append("the %s type declares no Reference Key %s" % (title, key))
    head = next((i for i, l in enumerate(lines) if l.startswith("| Field | Unique | Required | Default Value | Values |")), None)
    rows = []
    for l in lines[head + 2:] if head is not None else []:
        if not l.startswith("|"):
            break
        rows.append(constructs._cells(l))
    if not rows and not base:
        problems.append("the %s type gives no table of its record fields" % title)
    return base + rows, base_problems + [(path, p) for p in problems]


def steer_type():
    """The Steering Decision type as its declaration gives it -> (its fields in order, the fields it requires always,
    {field: its quoted values} for each field giving them, problems with the declaration)."""
    rows, problems = declared_type(STEER_HOME, "Steering Decisions")
    values = {row[0]: tuple(re.findall(r'"([^"]+)"', row[4])) for row in rows if len(row) > 4 and '"' in row[4]}
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), values, problems


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
# the field listing the parts of the design a steer changes
CHANGES = "Changes"
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type
# the old names of a steer's types, each read as the type it was renamed
OLD_STEER_TYPES = {"selection": "agreement", "perspective": "directive"}
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
# the values of Changes naming the goals or a part of the frame, a steer changing one of them material
MATERIAL = ("the goals", "the Scope", "the Assessed Areas", "the Approach", "the Frame Outcomes")
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
# the value of Changes for a steer approving an item of the design's Out of Scope as it is written
OUT_OF_SCOPE_ITEM = "Out of Scope item"
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
# the value of Changes for a steer recording the user's choice to research the application in a canon design, held
# beside the Assessed Areas and ranked with that part, so material() reads its set as changing the frame
APPLICATION_RESEARCH = "application research"
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
# the part of the frame beside which that value is held
ASSESSED_AREAS = "the Assessed Areas"


def steer_changes(text):
    """-> {Name: Changes} of each Steering Decision a design holds, an empty Changes where it holds none."""
    return {dict(r).get("Name", "").strip(): dict(r).get(CHANGES, "").strip()
            for r in records(section(text, "Steering Decisions")) or []}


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


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
VERSION = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
# The header omits the initial version. Agreement to the goals ends initial development.
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
FIRST_VERSION = (0, 1, 0)
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
AGREED_VERSION = (1, 0, 0)
# the entry the user's agreement to the goals appends
GOALS_AGREED = "goals-agreed"


def parse_version(value):
    """-> a version written major.minor.revision as a tuple of its counters, or None where it is not one."""
    m = VERSION.match((value or "").strip())
    return tuple(int(x) for x in m.groups()) if m else None


def version_text(version):
    return "%d.%d.%d" % version


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entry recording a design reassessment, and the old entry an earlier log holds in its place
DESIGN_REASSESSMENT, OLD_REASSESSMENT = "design-reassessment", "reassessment"
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the Cause a `design-reassessment` entry holds: the word opening each of its two forms, what a changed foundation says
# of each design the design was freed from, what brings a design to the step back, and the fields the entry holds
# only where its Cause is a step back
CAUSE = "Cause"
CHANGED_FOUNDATION, STEP_BACK = "changed foundation", "step back"
FINISHED_NAME, GONE_NAME = "finished", "gone"
STEP_BACK_CAUSES = ("a run of flaws", "a run of send-backs", "passes that did not converge", "the user's word")
STEP_BACK_FIELDS = ("Decision", "Diagnosis", "Reach")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def read_cause(value):
    """-> a `design-reassessment` entry's Cause as (the word opening its form, what it holds): for a changed
    foundation, [(design, `finished` or `gone`)], each design the design was freed from; for a step back, what brought
    the design to it; or None where the value holds neither form."""
    form, _, held = value.partition(":")
    form, held = form.strip(), held.strip()
    if form == STEP_BACK:
        return (STEP_BACK, held) if held in STEP_BACK_CAUSES else None
    if form == CHANGED_FOUNDATION:
        freed = [re.fullmatch(r"(\S+) (%s|%s)" % (FINISHED_NAME, GONE_NAME), item.strip()) for item in held.split(";")]
        return (CHANGED_FOUNDATION, [(m.group(1).strip("`"), m.group(2)) for m in freed]) if all(freed) else None
    return None


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def cause_fields(fields, given):
    """Return the applicable reassessment fields in the order supplied by the log schema."""
    if CAUSE not in fields:
        return tuple(k for k in given if k != CAUSE)
    cause = read_cause(fields[CAUSE])
    if cause is not None and cause[0] == CHANGED_FOUNDATION:
        return tuple(k for k in given if k not in STEP_BACK_FIELDS)
    return tuple(given)


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
# the entry reason's values for a send-back, a blocked design's, the step back's and an old log's among them, and its
# value for a design freed while it is approved or applying, which the freeing alone writes
SENT_BACK = ("sent back", "sent back for a dependency", "sent back to the step back", "sent back to reassess")
FREED = "freed"


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def starts_major(entry):
    kind, _, fields = entry
    if kind == DESIGN_REASSESSMENT:
        return fields.get("Cause", "").startswith("changed foundation:") or fields.get("Reach") != "within agreement"
    return kind == OLD_REASSESSMENT and fields.get("Decision", "").strip() != "go on"


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def entry_version(entry):
    """-> the version an entry holds, its Design Version, or 0.1.0, the default, where it holds none: the version of the
    design its work read, a check's taken from its report, and any other's the version as it was appended."""
    return parse_version(entry[2].get(VERSIONED, "")) or FIRST_VERSION


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def major_starts(entries):
    """-> the indexes of the entries raising the major as a design reassessment: each entry starts_major gives with a
    `goals-agreed` entry before it, a design reassessment in initial development raising nothing."""
    out, agreed = [], False
    for i, e in enumerate(entries):
        agreed = agreed or e[0] == GOALS_AGREED
        if starts_major(e) and agreed:
            out.append(i)
    return out


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def major_start(entries):
    """-> where the design's current major version starts among its log entries: after its last design reassessment
    raising the major, or at the log's start."""
    return max([i + 1 for i in major_starts(entries)], default=0)


def current_major(entries):
    """-> the major of the version the log gives, which no steer or plan-change raises: 0 in initial development, 1
    from the first goals-agreed entry, raised once by each design reassessment raising the major."""
    return (1 if any(e[0] == GOALS_AGREED for e in entries) else 0) + len(major_starts(entries))


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def of_current_major(entries):
    """-> the indexes of the log entries of the design's current major version, by the major of the version each holds, so
    research handed off before a design reassessment and handed back after it is of the major version it read."""
    major = current_major(entries)
    return [i for i, e in enumerate(entries) if entry_version(e)[0] == major]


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
    return later is not None and any(e[0] == REVIEWS[1] for e in entries[later + 1:])


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
def binding(entries, design=None, replaced=later_apply_replaced):
    """-> the indexes of the log entries whose reports bind the design, as the canon's table of which reports bind
    answers. Whether a report's check was cut short is read from the report's Ending where the design is given and the
    report states one, else from an old log's Cuts Short. Without the design, as for the stamp's hash, the Cuts Short
    alone is read, so a cut-short report's entry stamped there only makes the stamp go stale sooner. `replaced`,
    called with the entries and an index, answers whether a later apply replaced what that entry's report read."""
    cut, current = cut_short(entries), set(of_current_major(entries))
    values, rows, conditions = draft_decision_table("Which Reports Bind", OVER_APPLIED_HOME, level=3)
    answers = {}

    def stopped(i):
        k, n, _ = entries[i]
        if design is not None and owes_ending(k):
            path = report_file(design, k, n)
            ending = report_ending(read_report(read(path))) if path.is_file() else None
            if ending is not None:
                return ending == CUT_SHORT
        return (k, n) in cut

    def binds(i):
        # a report of an earlier major version is read no further
        facts = (i in current, i in current and stopped(i), apply_under(entries, i) is not None, replaced(entries, i))
        if facts not in answers:
            answers[facts] = constructs.evaluate(values, rows, conditions, ["Binds the Design"], dict(zip(
                ("Of the current major version?", "Cut short?", "Over an apply?", "Replaced by a later apply?"), facts)))["Binds the Design"]
        return answers[facts] == "true"
    return [i for i in range(len(entries)) if binds(i)]


# the script checks of the log the design script carries out, by the rules naming them
GOALS_AGREED_RULE = "specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]"
ENTRY_AT_VERSION_READ = "specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]"


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
def agreed_before(entries, i, read=None):
    """Whether a `goals-agreed` entry of a major version stands before the entry at index i. Given read, the version a
    check's work read, the major version is that version's, wherever the entry stands in the log: the entries from the
    design reassessment starting it, or from the log's start, to the one starting the next, so a check's entry appended
    after a design reassessment, at the earlier version its report read, is held to that version's agreement, and one
    whose own major version holds none is refused. With no read, the major version is the one the entry stands in:
    after the last design reassessment raising the major before it, or from the log's start."""
    starts = major_starts(entries[:i])
    if read is None:
        return any(e[0] == GOALS_AGREED for e in entries[max([s + 1 for s in starts], default=0):i])
    major = read[0]
    if not 1 <= major <= len(starts) + 1:
        return False
    start = starts[major - 2] + 1 if major > 1 else 0
    return any(e[0] == GOALS_AGREED for e in entries[start:starts[major - 1] if major <= len(starts) else i])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
def gate_problems(entries, checks):
    """-> problems with the log's order over the whole log: each check's entry, one of the kinds in checks, with no
    `goals-agreed` entry before it in its major version, the one of the Design Version it holds, or, where it
    holds none, the one it stands in, so no report is of major version 0 and the goals come before the research they
    direct."""
    return ["log entry %s-%d is a check's entry with no goals-agreed entry before it in its major version (%s)"
            % (k, n, GOALS_AGREED_RULE) for i, (k, n, f) in enumerate(entries)
            if k in checks and not agreed_before(entries, i, entry_version(entries[i]) if VERSIONED in f else None)]


def goal_type():
    """The Design Goal type as its declaration gives it -> (its fields in order, problems with the declaration)."""
    rows, problems = declared_type(GOAL_HOME, "Design Goals")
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
    rows, problems = declared_type(LOG_HOME, LOG, key="Entry")
    values = {row[0]: tuple(re.findall(r'"([^"]+)"', row[4])) for row in rows if len(row) > 5}
    counts = {row[0]: row[5].startswith("the count") for row in rows if len(row) > 5}
    kinds, table = {}, record_types.table_holding(declaration(LOG_HOME)[0] or "", "Kind")
    at = table[0].index("Fields") if table and "Fields" in table[0] else None
    for cells in table[1] if at is not None else []:
        if len(cells) == len(table[0]):
            given = [] if cells[at] == "none" else [f.strip() for f in cells[at].split(",")]
            kind = cells[0].strip("`")
            problems.extend((LOG_HOME[0], f"{kind} names an undeclared log field: {key}") for key in given if key not in values)
            kinds[kind] = tuple(given)
    # an earlier triage kind holds the check's fields of today's, and the audit's fields it was logged with
    if TRIAGE in kinds:
        check = tuple(key for key in kinds[TRIAGE] if key not in ("Audit", "Audit Report", "Request"))
        for kind, audit in HISTORICAL_TRIAGES.items():
            kinds[kind] = check + ("Audit Kind",) + (("Settled Sub-scopes",) if audit == "specs" else ())
    if not kinds:
        problems.append((LOG_HOME[0], "the Design Log Entry type gives no table of its kinds"))
    return values, counts, kinds, problems


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the field an entry holds its design's version in, right after its Timestamp, stamped by --log-entry
VERSIONED = "Design Version"
SETTLED_JUDGMENTS = "Settled Judgments"


def optional_entry_fields(root=None):
    """-> the Design Log Entry type's optional fields, each held only where it is
    given, Design Version and Cuts Short among them."""
    rows, _ = declared_type(LOG_HOME, LOG, key="Entry")
    return tuple(row[0] for row in rows if len(row) > 2 and row[2] == "false")


def retired_type():
    """The Retired Phrase type as its declaration gives it -> (its fields in order, the fields it requires,
    problems with the declaration)."""
    rows, problems = declared_type(RETIRED_HOME, RETIRED, key="Phrase")
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), problems


# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment
# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Approach Principle
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Frame Outcome
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Scope Case
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective
PLAN_TYPES = {AREAS: (AREA_HOME, "Area"), OUTCOMES: (OUTCOME_HOME, "Name"), "Scope Cases": (CASE_HOME, "Name"),
              "Approach Principles": (PRINCIPLE_HOME, "Name"), "Design Plan Steps": (STEP_HOME, "Name"),
              "Step Objectives": (OBJECTIVE_HOME, "Name"), "Design Plan Step Drafts": (DRAFT_HOME, "Place"),
              "Read Assessments": (ASSESSMENT_HOME, "Area")}


def plan_type(plural):
    """One of PLAN_TYPES as its declaration gives it -> (its fields in order, the fields it requires, problems with the
    declaration)."""
    home, key = PLAN_TYPES[plural]
    rows, problems = declared_type(home, plural, key=key)
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), problems


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def impact_members():
    """-> the members of a Read Assessment's Impacts as the canon declares them, the rows of its table keyed by Impact,
    in order, and problems with the declaration."""
    body, path = declaration(IMPACTS_HOME)
    table = record_types.table_holding(body or "", "Impact")
    members = [row[0].strip("`") for row in table[1]] if table else []
    return tuple(members), [] if members else [(path, "no table gives the members of Read Assessment Impacts")]


# a record's own fields, a design's header and every field's value are read through the one reader of a block of
# fields, record_types.read_block, wherever the form indents them


def field_of(body, key):
    """-> a section's field key as the one reader gives it, wherever the form indents the key, or None where the
    section has no such field."""
    if body is None:
        return None
    lines = body.split("\n")
    i = next((i for i, l in enumerate(lines) if record_types.opens_key(l) and record_types.opens_key(l)["key"] == key), None)
    if i is None:
        return None
    fields, _ = record_types.read_block(lines, i, record_types._indent(lines[i]), len(lines))
    return next((f for f in fields if f["key"] == key), None)


def records_read(body, key="Records"):
    """-> the items of a section's Records field, or of its field key holding records, as the one reader gives them,
    wherever the form indents the key, or None where the section has no such field."""
    field = field_of(body, key)
    return list(field["items"] or []) if field is not None else None


def records(body):
    """-> each record of a record section as [(field, value)], or None where it has no Records field; an item opening
    no field is a record of no fields."""
    items = records_read(body)
    if items is None:
        return None
    return [[(f["key"], str(record_types.value_of(f))) for f in it["fields"]] if it["fields"] is not None else [] for it in items]


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
STATES = ("not-started", "in-progress", "approved", "applying", "complete", "abandoned")
# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# the states a design finishes in
FINISHED = ("complete", "abandoned")
STATUS_RULE = ("specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks "
               "[Name: status-a-state-of-a-design]")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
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
    first = next((n for _, n in level_two(text)), None)
    return text if first is None else "\n".join(text.split("\n")[:first])


def field_blocks(body):
    """Yield the [(key, value)] of each block of fields a text holds at its margin, as the one reader gives each, a
    value's lines joined by a space."""
    lines, i = body.split("\n"), 0
    while i < len(lines):
        if record_types.opens_key(lines[i]) and not record_types._indent(lines[i]):
            block, after = record_types.read_block(lines, i, 0, len(lines))
            yield [(f["key"], " ".join(str(record_types.value_of(f)).split())) for f in block]
            i = max(after, i + 1)
        else:
            i += 1


def opening_fields(body):
    """-> [(key, value)] of the first block of fields a text holds."""
    return next(field_blocks(body), [])


def read_design(f):
    """-> (file name, [(key, value)], [level-two heading], text) for one design document: its header's fields, each
    under the key it is written with, and its headings, a former name given as the name the form gives now."""
    text = read(f).replace("\r\n", "\n")
    return f.stem, opening_fields(header_text(text)), [OBSERVATIONS if title == FORMER_OBSERVATIONS else title for title, _ in level_two(text)], text


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def is_design(f):
    return read(f).lstrip("\ufeff").startswith("# Design Document")


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def is_plans_folder(folder):
    """Whether a directory is a plans folder, a skill's plans directory, `.ai/plans/<skill-name>/`, there yet or not."""
    folder = Path(folder).resolve()
    return folder.name.casefold() != "briefs" and folder.parent.name == "plans" and folder.parent.parent.name == ".ai"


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
            fields = [(k, rename(v, other.name, folder.name)) if k in ("Spawned By", DEPENDS_ON) else (k, v) for k, v in fields]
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
        return GONE_NAME
    return FINISHED_NAME if designs[name].get("Status", "") in FINISHED else UNFINISHED_NAME


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def own_names(design):
    """-> [(name, what it means)] for each design the Depends On Designs of the design at this path names, each read
    by read_name from the plans folders as they stand, in the order the field holds them; or None where the design
    stands in no plans folder."""
    folder = Path(design).resolve().parent
    if not is_plans_folder(folder):
        return None
    designs = {name: dict(fields) for name, fields, _, _ in read_designs(folder)}
    held = rename(dict(read_design(Path(design))[1]).get(DEPENDS_ON, ""), folder.name, folder.name)
    return [(d, read_name(designs, d)) for d in named(held)]


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
def held_back(design, kind):
    """-> why --log-entry appends no entry of kind to the design at this path, by where it stands and what its Depends
    On Designs names, or [] where the entry may be appended: a design in no plans folder, or whose Status is no state,
    is written by no action; one naming a finished or gone design takes only observation triage until freed; one naming
    an unfinished design takes no entry that begins or continues work past its frame, which an entry of a check does
    not while the proposal is what is checked. A complete or an abandoned design's names are its history, and hold
    nothing back."""
    names = own_names(design)
    if names is None:
        return [NO_PLANS_FOLDER]
    status = dict(read_design(Path(design))[1]).get("Status", "")
    # a design whose own Status is no state takes no entry until the state the user names is written
    if status_unread(status):
        return [status_unread(status)]
    if status in FINISHED or kind == "observation-triaged":
        return []
    changed = ["%s, %s" % (d, r) for d, r in names if r != UNFINISHED_NAME]
    if changed:
        return ["its Depends On Designs names %s: its foundation has changed, and only observation triage is allowed until "
                "--free-design frees it (%s)" % ("; ".join(changed), BLOCKS_RULE)]
    blocking = [d for d, r in names if r == UNFINISHED_NAME]
    checks_the_proposal = kind in CHECKING_ENTRIES and review_stage(read(Path(design))) == "proposal"
    if blocking and kind in PAST_THE_FRAME and not checks_the_proposal:
        return ["%s %s entry begins or continues work past the frame, and its Depends On Designs names %s, unfinished: a "
                "blocked design is worked no further than its agreed goals and frame (%s)"
                % ("an" if kind[0] in "aeiou" else "a", kind, "; ".join(blocking), BLOCKS_RULE)]
    return []


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § The Research the Validation Reads
def read_entries(entries, changes, design=None, replaced=later_apply_replaced):
    """-> the indexes, among a design's log entries as log_entries gives them, of each `handed-off-judgment` entry whose
    report the validation review reads: each binding the design, as binding answers with the `replaced` given. The
    plan's approval freezes that reading until an `entered` entry, or a `steer` entry material by changes as
    steer_changes gives them, follows the log's last `plan-approval` entry. While it is frozen, no research logged after
    the approval is read, and whether a later apply replaced a report is answered from the entries before the
    approval."""
    approvals = [i for i, e in enumerate(entries) if e[0] == "plan-approval" and i >= major_start(entries)]
    last = approvals[-1] if approvals else None
    if last is not None and any(e[0] == "entered" or material(e, changes) for e in entries[last + 1:]):
        last = None
    read_ = entries if last is None else entries[:last]
    bound = binding(entries, design, lambda _, i: i < len(read_) and replaced(read_, i))
    return [i for i in bound if i < len(read_) and entries[i][0] == JUDGMENT]


# @canon-spec specs/methodology/working-files/stamp.md § A Stamp
def stamped_entry_lines(lines):
    """-> the 0-based lines of each log entry naming a report the validation review reads, which a design's stamp takes
    in, though it leaves out the rest of its Design Log Entries. A stamp takes in a report a later apply replaced too, so
    a report's ceasing to bind makes no stamp stale."""
    twos = level_two("\n".join(lines))
    head = next((n for title, n in twos if title == LOG), None)
    if head is None:
        return set()
    end = next((n for _, n in twos if n > head), len(lines))
    items = records_read("\n".join(lines[head + 1:end])) or []
    entries, spans = [], []
    for it in items:
        f = {x["key"]: str(record_types.value_of(x)).strip() for x in it["fields"] or []}
        m = re.fullmatch(r"([a-z-]+?)-(\d+)", f.get("Entry", ""))
        if m:
            entries.append((m.group(1), int(m.group(2)), f))
            spans.append(it["lines"])
    stamped = read_entries(entries, steer_changes("\n".join(lines)), replaced=lambda entries, i: False)
    return {head + 1 + n for i in stamped for n in spans[i]}


# @canon-spec specs/methodology/working-files/stamp.md § A Stamp
def content_hash(text, leave_out=UNSTAMPED, leave_out_sections=UNSTAMPED_SECTIONS, others=(), labelled_results=False):
    """SHA-256 of the text as UTF-8, line endings a line feed, the lines holding the left-out fields dropped, and each
    left-out section, its heading through the next heading of its level, but for each log entry naming a report the
    validation review reads. Where the log is left out, as for a design's stamp, the hash takes in, beside others, the
    search results saved at the approval and each original research report the design's Question Links rest on. Each
    other file, (path, bytes or None), follows in its paths' order, its path on a line of its own and its bytes after
    it, line endings a line feed, a file gone its path alone. labelled_results gives the hash as stamps were once made:
    the saved results before every other file, under one label in place of their paths, their bytes as they stand.
    -> its first 16 hexadecimal characters."""
    keys = "|".join(re.escape(k) for k in leave_out)
    raw = text.replace("\r\n", "\n").split("\n")
    kept = stamped_entry_lines(raw) if LOG in leave_out_sections else set()
    lines, dropping = [], False
    twos = {n: title for title, n in level_two("\n".join(raw))}
    for n, l in enumerate(raw):
        if n in twos:
            dropping = twos[n] in leave_out_sections
        if (not dropping or n in kept) and not re.match(r"\*\*(?:%s):\*\*" % keys, l):
            lines.append(l)
    digest = hashlib.sha256("\n".join(lines).encode("utf-8"))
    others = list(others)
    if LOG in leave_out_sections:
        # The route receipt is original approval evidence. An inspection view is disposable.
        for path in receipt_paths(text):
            if path.is_file() and labelled_results:
                digest.update(b"\nresearch-routes\n" + path.read_bytes())
            elif path.is_file():
                others.append((path.relative_to(repo_root()).as_posix(), path.read_bytes()))
    body = carried_forward(frame_parts(text)) if LOG in leave_out_sections else None
    if body is not None:
        sources = set()
        if records_read(body, "Links"):
            # Pin original inputs, never derived inspection files, at the approval boundary.
            for kind, number, fields in log_entries(text):
                if kind == JUDGMENT and entry_version((kind, number, fields))[0] in {
                        int(row["Earlier Major"]) for row in question_links(body)
                        if re.fullmatch("[1-9][0-9]{0,8}", row.get("Earlier Major", ""))}:
                    name = dict(opening_fields(header_text(text))).get("Name", "")
                    if re.fullmatch("[a-z0-9-]+", name):
                        for skill in ("design-specs", "implement-specs"):
                            rel = ".ai/tmp/%s/%s/reports/handed-off-judgment/%d.md" % (skill, name, number)
                            if (repo_root() / rel).is_file():
                                sources.add(rel)
        for group in ("Verdicts", "Searches"):
            for item in records_read(body, group) or []:
                fields = values_of(item)
                value = record_types.value_of(fields["Report"]) if "Report" in fields else ""
                place = place_of(str(value))
                if place and re.fullmatch(r"\.ai/tmp/(?:design|implement)-specs/[a-z0-9-]+/reports/handed-off-judgment/[1-9][0-9]*\.md", place[0]):
                    sources.add(place[0])
        root = repo_root()
        others += [(p, (root / p).read_bytes() if (root / p).is_file() else None) for p in sources]
    for path, data in sorted(others, key=lambda o: o[0]):
        digest.update(b"\n" + path.encode("utf-8"))
        if data is not None:
            digest.update(b"\n" + data.replace(b"\r\n", b"\n"))
    return "sha256:" + digest.hexdigest()[:16]


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
def hash_as_stamped(text, stamped):
    """-> a design's content hash as it stands, taken the way its stamped hash was: the stamped hash itself where the
    text matches it by the way stamps were once made, else the hash the form in force gives."""
    return stamped if stamped == content_hash(text, labelled_results=True) else content_hash(text)


def stamp(text):
    """A stamp for the text as it stands: the UTC time to the second, and its content hash."""
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return now + " " + content_hash(text)


def validation(text, fields):
    """-> (state, stamped hash, current hash): whether a design's Validated stamp matches
    it as it stands, read rather than recorded: none, validated or stale."""
    value = dict(fields).get("Validated", "")
    if not STAMP.match(value):
        return "none", None, content_hash(text)
    stamped = value.split(" ")[1]
    current = hash_as_stamped(text, stamped)
    return ("validated" if stamped == current else "stale"), stamped, current


# @canon-spec specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion
def kebab(text):
    """The text in kebab-case, by the canon's one conversion: letters lowercased, an ampersand the word and, an
    apostrophe dropped, the letters a to z and the digits kept, each run of any other characters one hyphen, none
    leading or trailing."""
    text = text.lower().replace("&", " and ").replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def level_two(text):
    """-> [(title, the 0-based line of its heading)] for each level-two heading of a text, as the one reading gives a
    heading, so a line of a fenced block is none."""
    return [(h.title, h.line - 1) for h in reading.headings(text) if h.level == 2]


def level_three(text):
    """-> [(title, the text beneath it, to the next level-three heading)] for each level-three heading of a text."""
    lines = text.split("\n")
    heads = [h.line - 1 for h in reading.headings(text) if h.level == 3]
    titles = [h.title for h in reading.headings(text) if h.level == 3]
    return [(title, "\n".join(lines[at + 1:heads[n + 1] if n + 1 < len(heads) else len(lines)])) for n, (title, at) in enumerate(zip(titles, heads))]


def part_span(text, title):
    """-> (the offset the level-two heading of that title starts at, the offset its part's text is read from) of the
    first such heading, or None. The part's text is read from the last line break before its first text, the blank
    lines beneath the heading set aside."""
    starts, at = [], 0
    for line in text.split("\n"):
        starts.append(at)
        at += len(line) + 1
    for found, n in level_two(text):
        if found == title:
            line_end = starts[n + 1] - 1 if n + 1 < len(starts) else len(text)
            after = line_end - (len(text[starts[n]:line_end]) - len(text[starts[n]:line_end].rstrip()))
            first = next((i for i in range(after, len(text)) if not text[i].isspace()), len(text))
            return starts[n], len(text) if first == len(text) else text.rfind("\n", after, first)
    return None


def section(text, title):
    """-> the text of the document's part under the level-two heading of that title, to the next level-two heading,
    or None where it holds none."""
    span = part_span(text, title)
    if span is None:
        return None
    lines, at = text.split("\n"), 0
    for n, line in enumerate(lines):
        if at > span[0] and any(n == k for _, k in level_two(text)):
            return text[span[1]:at]
        at += len(line) + 1
    return text[span[1]:]


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def not_stated(body):
    """-> whether a frame part reads `Not yet stated.`."""
    if body is None:
        return False
    b = body.strip()
    return b == NOT_YET_STATED or scope_holding_sub_scopes_alone(b)


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
def scope_holding_sub_scopes_alone(b):
    """-> whether a frame's Scope written before research searched every operative file reads `Not yet stated.` with its
    Search Sub-scopes field alone after it, which is read as not yet stated."""
    rest = b[len(NOT_YET_STATED):].strip() if b.startswith(NOT_YET_STATED + "\n") else ""
    keys = re.findall(r"^\*\*([^*]+):\*\*", rest, re.M)
    return keys == [SEARCH_SUB_SCOPES] and field_of(rest, SEARCH_SUB_SCOPES) is not None


def frame_parts(text):
    """The design frame's parts, each heading with what it holds."""
    return {title: body.strip() for title, body in level_three(section(text, "The Design Frame") or "")}


def carried_forward(parts):
    """-> what a frame's parts, by their titles, hold of the research it carries forward, under either title, or None."""
    return next((parts[title] for title in CARRIED_FORWARD if title in parts), None)


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/steering-decision.md § Steering Decision
def check_steers(body, logged=()):
    """-> problems with a Steering Decisions section: a Records field, and each record its type's fields in order,
    those it requires always present, Changes present where a `steer` entry names the record, by logged, and absent
    where none does, each field giving values holding one of them, a Changes holding `application research` holding
    `the Assessed Areas` beside it, no two sharing a Name."""
    items = records_read(body)
    if items is None:
        return ["Steering Decisions has no Records field"]
    if not items:
        return ["Steering Decisions holds no record"]
    problems, seen = [], set()
    fields, required, given, declared = steer_type()
    if not fields:
        return [p for _, p in declared] or ["the Steering Decision type declares no fields"]
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        if keys != [k for k in fields if k in keys] or not set(required) <= set(keys):
            problems.append(constructs.block_refusal("a steering decision", keys, fields, required))
            continue
        values = {f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"]}
        name = values["Name"]
        require(problems, "steering decision " + name, values, CHANGES, name in logged, "where a steer entry names it")
        for k, v in values.items():
            # Changes holds a list, each item one of its values
            for item in (changes_parts(v) if k == CHANGES else [v]):
                # a design written before a steer's types were renamed is read under their old names
                if k == "Type" and item in OLD_STEER_TYPES:
                    continue
                if given.get(k) and item not in given[k]:
                    problems.append("steering decision %s has a %s that is not one of %s: %s" % (name, k, ", ".join(given[k]), item))
        parts = changes_parts(values.get(CHANGES))
        # the mark of the user's choice to research the application is held only beside the part its research changes
        if APPLICATION_RESEARCH in parts and ASSESSED_AREAS not in parts:
            problems.append("steering decision %s has a %s holding `%s` without `%s`" % (name, CHANGES, APPLICATION_RESEARCH, ASSESSED_AREAS))
        if name in seen:
            problems.append("two steering decisions share the Name " + name)
        seen.add(name)
    return problems


# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation
# where the Kept Observation type is declared, its fields read from that declaration and its Triages from the table
# beneath it
OBSERVATION_HOME = ("specs/methodology/working-files/kept-observation.md", "Kept Observation")
TRIAGES_HOME = ("specs/methodology/working-files/kept-observation.md", "Kept Observation § Triages")
OBSERVATION_RULE = "specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]"
# a triage taking a route, and the triage the user has given none
ROUTED, OPEN_TRIAGE = ("folded in", "handed on"), "open"


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def canon_table(home, *columns):
    """-> (header, rows) of the table keyed by the first column in a section of the canon beside the script, the key
    first; raises CanonTableError where no table there holds every column asked for."""
    body, path = declaration(home)
    table = record_types.table_holding(body or "", columns[0])
    if table is None or any(c not in table[0] for c in columns):
        raise CanonTableError("%s § %s holds no table of %s" % (path, home[1], ", ".join(columns)))
    return table


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def triages():
    """-> the Triages the canon declares beneath the Kept Observation type, its table's key."""
    return tuple(row[0] for row in canon_table(TRIAGES_HOME, "Triage")[1])


def observations_section(text):
    """-> the text of a design's Kept Observations, or None where it holds none, a design holding the section and the
    field under their former names read as holding them under the names the form gives now."""
    body = section(text, OBSERVATIONS)
    if body is None:
        body = section(text, FORMER_OBSERVATIONS)
    return body and re.sub(r"(?m)^( *)\*\*%s:\*\*" % FORMER_USER_WORDS, r"\1**User Words:**", body)


def observation_records(text):
    """-> [{field: value}] of each record a design's Kept Observations holds, or None where it holds no Records field."""
    items = records_read(observations_section(text) or "")
    return None if items is None else [{f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"] or []}
                                       for it in items]


# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
def observation_problems(design, text):
    """-> problems with a design's Kept Observations, where it holds the section: a Records field, each record its type's
    fields in order, those it requires present, its Name a slug no other record shares, its Triages each one the canon
    declares, Route held where its Triage is folded in or handed on, User Words where its Triage is other than open,
    and its Source a Finding of a report standing in the design's folder, by its report and its key, or an Entry of the
    design's log."""
    body = observations_section(text)
    if body is None:
        return []
    rows, declared = declared_type(OBSERVATION_HOME, OBSERVATIONS)
    if declared:
        return [p for _, p in declared]
    fields = tuple(r[0] for r in rows)
    required = tuple(r[0] for r in rows if len(r) > 2 and r[2] == "true")
    items = records_read(body)
    if not items:
        return ["Kept Observations holds no record" if items is not None else "Kept Observations has no Records field"]
    given, problems, seen = triages(), [], set()
    root = as_given(design).parents[3]
    folder = rel_to(report_file(as_given(design), "x", 1).parents[2], root)
    logged = {"%s-%d" % (k, n) for k, n, _ in log_entries(text)}
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        if keys != [k for k in fields if k in keys] or not set(required) <= set(keys):
            problems.append(constructs.block_refusal("a kept observation", keys, fields, required))
            continue
        values = {f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"]}
        name, where = values["Name"], "kept observation " + values["Name"]
        if name in seen:
            problems.append("two kept observations share the Name " + name)
        seen.add(name)
        if kebab(name) != name:
            problems.append("%s's Name is no slug in kebab-case" % where)
        triage = values.get("Triage", OPEN_TRIAGE)
        for key in ("Recommended Triage", "Triage"):
            if key in values and values[key] not in given:
                problems.append("%s has a %s that is not one of %s: %s" % (where, key, ", ".join(given), values[key]))
        require(problems, where, values, "Route", triage in ROUTED, "where its Triage is folded in or handed on")
        require(problems, where, values, "User Words", triage != OPEN_TRIAGE, "where its Triage is other than open")
        source = values["Source"].strip("` ")
        if source in logged:
            continue
        place = place_of(values["Source"])
        if place and place[0] == rel_to(design, root) and place[1] == LOG and (place[2] or "")[len("Entry: "):] in logged:
            continue
        finding = (place[2] or "")[len("Finding: "):] if place and (place[2] or "").startswith("Finding: ") else ""
        path = root / place[0] if place else None
        if not (place and place[0].startswith(folder + "/") and place[1] == "Findings" and finding and path.is_file()
                and finding in {f.get("Finding", "") for f in read_report(read(path))["records"]["Findings"]}):
            problems.append("%s's Source names neither a Finding of a report standing in the design's folder, by its "
                            "report and its key, nor an Entry of the design's log: %s" % (where, values["Source"]))
    return problems



# @canon-spec specs/methodology/working-files/design-goal.md § Design Goal
def check_goals(body):
    """-> problems with a Design Goals section: `Not yet stated.`, or a Records field and each record its type's
    fields in order, its Name a slug, no two sharing a Name."""
    if body.strip() == NOT_YET_STATED:
        return []
    items = records_read(body)
    if items is None:
        return ["Design Goals has no Records field"]
    if not items:
        return ["Design Goals holds no record"]
    fields, declared = goal_type()
    if not fields:
        return [p for _, p in declared] or ["the Design Goal type declares no fields"]
    problems, seen = [], set()
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        if keys != list(fields):
            problems.append(constructs.block_refusal("a design goal", keys, fields, fields))
            continue
        name = str(record_types.value_of(it["fields"][0])).strip()
        # a Name in kebab-case, as a design document's Name is
        if kebab(name) != name:
            problems.append("a design goal's Name is not in kebab-case: " + name)
        if name in seen:
            problems.append("two design goals share the Name " + name)
        seen.add(name)
    return problems



def names_of(field):
    """-> the Names a field naming parts of the design holds, a list, one Name to an item, or `none`; None where it
    holds text on its key's line other than `none`, or nothing, so it is no such list."""
    if field["items"] is None:
        return [] if field["value"].strip().strip("`") == "none" else None
    if field["value"] or any(it["fields"] is not None for it in field["items"]):
        return None
    return [it["text"].strip().strip("`").strip() for it in field["items"]]


def values_of(it):
    return {f["key"]: f for f in record_types.record_fields(it)}


def typed(it, fields, required):
    """Whether a record holds its type's fields in their order, each it requires among them."""
    keys = [f["key"] for f in record_types.record_fields(it)]
    return [k for k in fields if k in keys] == keys and set(required) <= set(keys)


def read_steps(text):
    """-> the design's steps as its Design Plan Steps section holds them, read through the one reader, each {"name",
    "fields" {key: field}, "line", "lines", "item", "objectives", "drafts"}, its lines 0-based in the design's text and its
    Objectives' lines apart, each Objective {"name", "fields", "line", "lines", "state", "item"}, its lines any block
    nested beneath its State among them, as a construct nests within a field, which objective_constructs
    reports, and "state" the State's line followed by that block's, and "drafts" the records its Drafts field holds,
    each as step_drafts gives it; or None where the section holds no Records field."""
    lines = text.split("\n")
    twos = level_two(text)
    start = next((n for title, n in twos if title == "Design Plan Steps"), None)
    if start is None:
        return None
    end = next((n for _, n in twos if n > start), len(lines))
    at = start + 1
    items = records_read("\n".join(lines[at:end]))
    if items is None:
        return None
    steps = []
    for it in items:
        values = values_of(it)
        objectives = []
        for ob in (values["Objectives"]["items"] if "Objectives" in values else None) or []:
            state = next((f for f in ob["fields"] or [] if f["key"] == "State"), None)
            own = [at + n for n in ob["lines"]]
            under = [at + n for n in state["nested"]["lines"]] if state is not None and state["nested"] else []
            objectives.append({"name": str(record_types.value_of(ob["fields"][0])).strip() if ob["fields"] else None,
                               "fields": values_of(ob), "line": at + ob["line"], "lines": own, "item": ob,
                               "state": [at + state["line"]] + under if state is not None else own})
        held = {n for ob in objectives for n in ob["lines"]}
        steps.append({"name": str(record_types.value_of(it["fields"][0])).strip() if it["fields"] else "",
                      "fields": values, "line": at + it["line"], "item": it, "objectives": objectives,
                      "lines": [at + n for n in it["lines"] if at + n not in held],
                      "drafts": step_drafts(values, at)})
    return steps


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def step_drafts(values, at):
    """-> each record a step's Drafts field holds, read through the one reader, {"place", "path", "lineage", "selector",
    "operation", "info", "text", "line", "lines", "place_line"}: its Place's one Spec of Record address, the file it names, the
    section's lineage, or None where it names a file, and the keyed item's selector, or None where it names none; its
    Operation, or None; its Snippet's fenced block as record_types._read_fenced gives it, "info" and "text" None
    where it holds none; its lines, the Snippet's fence line "line" among them, and its Place's, 0-based in the
    design's text."""
    out = []
    for it in (values["Drafts"]["items"] if "Drafts" in values else None) or []:
        fv = values_of(it) if it["fields"] else {}
        cited = str(record_types.value_of(fv["Place"])).strip().strip("`").strip() if "Place" in fv else ""
        path, lineage, selector = parse_citation(cited, None)
        blocks = (fv["Snippet"]["blocks"] if "Snippet" in fv else None) or []
        b = blocks[0] if blocks else None
        operation = record_types.value_of(fv["Operation"]) if "Operation" in fv else None
        out.append({"place": cited, "path": (path or "").strip().lstrip("/"), "lineage": lineage or None,
                    "selector": selector, "operation": operation,
                    "info": b["info"] if b else None, "text": b["text"] if b else None,
                    "line": at + (b["line"] if b else it["line"]), "lines": [at + n for n in b["lines"]] if b else [],
                    "place_line": at + (fv["Place"]["line"] if "Place" in fv else it["line"])})
    return out


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective
def objective_constructs(objective, text):
    """-> the 1-based lines of the design opening each construct or table a step Objective holds, which it holds none
    of: a **Construct:** field, or a table's first line."""
    lines = reading.lines(text)
    own = sorted(set(objective["lines"]) | set(objective["state"]))
    table = lambda n: lines[n].kind == reading.TABLE
    key = lambda n: None if lines[n].fenced else record_types.opens_key(lines[n].text)
    return [n + 1 for k, n in enumerate(own)
            if (key(n) and key(n)["key"] == "Construct") or (table(n) and (k == 0 or not table(own[k - 1])))]


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def check_steps(body, text=None):
    """-> problems with a Design Plan Steps section: `Not yet drafted.`, or a Records field and each record its type's
    fields in order, each it requires among them, Objectives a list of Step Objective records and the last field, its
    Drafts, where they stand, a list of Design Plan Step Draft records, each Place one Spec of Record address used once among its
    step's and each Snippet one fenced block beneath its key, Depends On Steps `none` or a list of Names, its Name a slug, no two
    sharing a Name, each Objective its type's fields in order, its Goals and its Upholds Frame Outcomes each a list of
    Names, its Name a slug, and no construct and no table in it; and each step a step refers to one the section holds.
    check_form holds the Names to the parts the design holds, and a Draft's constructs to their forms."""
    if body.strip() == NOT_YET_DRAFTED:
        return []
    steps = read_steps(text) if text is not None else None
    if steps is None:
        items = records_read(body)
        if items is None:
            return ["Design Plan Steps has no Records field"]
        steps = [{"name": "", "fields": values_of(it), "item": it, "objectives": []} for it in items]
    if not steps:
        return ["Design Plan Steps holds no record"]
    fields, required, declared = plan_type("Design Plan Steps")
    if not fields:
        return [p for _, p in declared] or ["the Design Plan Step type declares no fields"]
    ob_fields, ob_required, ob_declared = plan_type("Step Objectives")
    problems, seen = [], set()
    for step in steps:
        it = step["item"]
        keys = [f["key"] for f in record_types.record_fields(it)]
        if not typed(it, fields, required):
            problems.append(constructs.block_refusal("a design plan step", keys, fields, required))
            continue
        name = step["name"]
        # a Name in kebab-case, as a design document's Name is
        if kebab(name) != name:
            problems.append("a design plan step's Name is not in kebab-case: " + name)
        if name in seen:
            problems.append("two design plan steps share the Name " + name)
        seen.add(name)
        # the last field, Objectives, a list: its key on a line of its own and its items beneath
        last = it["fields"][-1]
        if last["inline"] or not last["items"]:
            problems.append("design plan step %s's %s is not a list" % (name, fields[-1]))
        if "Drafts" in step["fields"]:
            problems += draft_record_problems(name, step["fields"]["Drafts"])
        if "Depends On Steps" in step["fields"] and names_of(step["fields"]["Depends On Steps"]) is None:
            problems.append("design plan step %s's Depends On Steps is neither none nor a list of steps' Names, one to an item" % name)
        if text is None:
            continue
        if not ob_fields:
            problems += [p for _, p in ob_declared] or ["the Step Objective type declares no fields"]
            break
        plain = [ob for ob in step["objectives"] if ob["item"]["fields"] is None]
        if plain:
            problems.append("design plan step %s's Objectives hold %d item%s that %s no Step Objective record"
                            % (name, len(plain), "" if len(plain) == 1 else "s", "is" if len(plain) == 1 else "are"))
        for ob in step["objectives"]:
            label = "design plan step %s's Objective %s" % (name, ob["name"] or "at line %d" % (ob["line"] + 1))
            for line in objective_constructs(ob, text):
                problems.append("%s holds a construct or a table at line %d, where an Objective states an outcome alone" % (label, line))
            if ob["item"]["fields"] is None:
                continue
            if not typed(ob["item"], ob_fields, ob_required) or [f["key"] for f in record_types.record_fields(ob["item"])] != list(ob_fields):
                problems.append(constructs.block_refusal(label, [f["key"] for f in record_types.record_fields(ob["item"])], ob_fields,
                                                       ob_fields))
                continue
            if kebab(ob["name"]) != ob["name"]:
                problems.append("a step objective's Name is not in kebab-case: " + ob["name"])
            for key in ("Goals", "Upholds Frame Outcomes"):
                if not names_of(ob["fields"][key]):
                    problems.append("%s's %s is not a list of Names, one to an item" % (label, key))
    for step in sorted({c.strip() for c in re.findall(r"`§ Design Plan Steps \[Name: ([^\]]+)\]`", body)} - seen - {"…"}):
        problems.append("a reference to a step the design does not hold: " + step)
    return problems


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def draft_record_problems(name, field):
    """-> problems with a step's Drafts field: a list of Design Plan Step Draft records, each its type's fields in
    order, each it requires among them, its Place one Spec of Record address used once among its step's Drafts, and its Snippet one
    fenced block beneath its key, as a field holds fenced blocks."""
    if field["inline"] or field["value"] or not field["items"]:
        return ["design plan step %s's Drafts is not a list of Design Plan Step Draft records" % name]
    fields, required, declared = plan_type("Design Plan Step Drafts")
    if not fields:
        return [p for _, p in declared] or ["the Design Plan Step Draft type declares no fields"]
    out, seen = [], set()
    for it in field["items"]:
        keys = [f["key"] for f in record_types.record_fields(it)] if it["fields"] else []
        if it["fields"] is None or not typed(it, fields, required):
            out.append(constructs.block_refusal("design plan step %s's Draft" % name, keys, fields, required))
            continue
        fv = values_of(it)
        place = str(record_types.value_of(fv["Place"])).strip()
        span = reading.SPAN.match(place)
        if not span or span.end() != len(place) or len(span[1]) != 1 + max(
                (len(run) for run in re.findall(r"`+", span[2])), default=0):
            out.append("design plan step %s's Draft's Place is not one Spec of Record address: %s" % (name, place))
        if place in seen:
            out.append("two Drafts of design plan step %s share the Place %s" % (name, place))
        seen.add(place)
        snippet = fv.get("Snippet")
        target = reading.parse_citation(place.strip("`"))
        keyed = target is not None and target.selector is not None
        operation = record_types.value_of(fv["Operation"]) if "Operation" in fv else None
        if keyed and operation not in ("add", "replace", "remove"):
            out.append("design plan step %s's keyed Draft %s needs an Operation of add, replace or remove" % (name, place))
        if not keyed and operation is not None:
            out.append("design plan step %s's Draft %s gives an Operation for a whole place" % (name, place))
        if (snippet is None) != (operation == "remove"):
            out.append("design plan step %s's Draft %s must omit its Snippet exactly for removal" % (name, place))
        if keyed and snippet and any(b["info"] != layout.MARKDOWN_INFO for b in snippet["blocks"] or []):
            out.append("design plan step %s's keyed Draft %s requires Markdown" % (name, place))
        if snippet is not None and (snippet["value"] or snippet["items"] is not None or len(snippet["blocks"] or []) != 1):
            out.append("design plan step %s's Draft %s holds in its Snippet other than one fenced block beneath its key"
                       % (name, place))
    return out


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Approach Principle
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Frame Outcome
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Frame Part
# @canon-spec specs/methodology/working-files/design-document/frame-part.md § Scope Case
def check_frame_records(plural, body, field="Records", label=None):
    """-> problems with the frame's Assessed Areas or Frame Outcomes, or with the Cases of the frame's Scope or the
    Approach's Principles, each read by field against its own kind's type, its base's fields first, under its label:
    `Not yet stated.`, or the field and each record its type's fields in order. An Assessed Area's Area is one place
    used once and its Impact a list of the members of Read Assessment Impacts other than `none`. Its Assessments are
    records, each a goal and the reports its verdict rests on, and an area of the older form holds one place as its
    Assessment. Each Frame Part's Name is a slug used once and its Goals a list of Names."""
    if body is None or not_stated(body):
        return []
    where = plural if field == "Records" else "the frame's " + field
    items = records_read(body, field)
    if items is None:
        return ["%s has no %s field" % (plural if field == "Records" else "the frame", field)]
    if not items:
        return ["%s holds no record" % where]
    fields, required, declared = plan_type(plural)
    if not fields:
        return [p for _, p in declared] or ["the %s type declares no fields" % PLAN_TYPES[plural][0][1].split(" § ")[-1]]
    label = label or ("an assessed area" if plural == AREAS else "a frame outcome")
    members = [m for m in impact_members()[0] if m != "none"]
    problems, seen = [], set()
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        legacy_area = plural == AREAS and keys == ["Area", "Impact", "Assessment"]
        if not legacy_area and not typed(it, fields, required):
            problems.append(constructs.block_refusal(label, keys, fields, required))
            continue
        values = values_of(it)
        key = str(record_types.value_of(values[PLAN_TYPES[plural][1]])).strip()
        if key in seen:
            problems.append("two %ss share the %s %s" % (label.split(" ", 1)[1], PLAN_TYPES[plural][1], key))
        seen.add(key)
        if plural in FRAME_PART_TYPES:
            noun = label.split(" ", 1)[1]
            if kebab(key) != key:
                problems.append("%s's Name is not in kebab-case: %s" % (label, key))
            if not names_of(values["Goals"]):
                problems.append("%s %s's Goals is not a list of goals' Names, one to an item" % (noun, key))
            continue
        for source in (record_types.value_of(values["Assessments"]) if "Assessments" in values else []):
            rec = as_record(source) if isinstance(source, list) else {}
            keys = list(rec)[1:]
            # an older source names its one Report
            held = [l for l in str(rec.get(keys[-1], "")).split("\n") if l.strip()] if keys else []
            if (keys not in (["Goal", "Reports"], ["Goal", "Report"]) or not held or len(place_list("\n".join(held))) != len(held)
                    or keys[-1] == "Report" and len(held) != 1):
                problems.append("assessed area %s needs a goal and its original reports in each Assessment" % key)
        for k in (("Area", "Assessment") if legacy_area else ("Area",)):
            if not place_of(str(record_types.value_of(values[k]))):
                problems.append("assessed area %s's %s is no one place named with its path" % (key, k))
        impact = names_of(values["Impact"])
        if not impact or any(i not in members for i in impact) or len(set(impact)) != len(impact):
            problems.append("assessed area %s's Impact is not a list of %s, one to an item" % (key, " or ".join(members)))
    return problems


def binding_type():
    """The Name Binding type as its declaration gives it -> (its fields in order, those every binding holds, the kinds
    of record it binds, problems with the declaration)."""
    rows, problems = declared_type(BINDING_HOME, "Name Bindings", key="Record, Kind, From")
    kinds = next((re.findall(r'"([^"]+)"', row[4]) for row in rows if len(row) > 4 and row[0] == "Kind"), [])
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), kinds, problems


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding
def name_history(text, plan):
    """Read each record's succession of names. Check ownership at every change of name."""
    history = collections.defaultdict(list)
    problems = []
    events = records(section(text, "Name Bindings"))
    if events is None and section(text, "Name Bindings") is not None:
        problems.append("Name Bindings needs a Records field")
    declared, required, kinds, _ = binding_type() if events else ((), (), (), [])
    for row in events or []:
        event = dict(row)
        kind, record = (event.get(k, "") for k in ("Kind", "Record"))
        version = parse_version(event.get("From"))
        name = event.get("Name")
        fields = [k for k in declared if k in required or k in event]
        if ([k for k, _ in row] != fields or not version or kind not in kinds
                or not record or kebab(record) != record
                or name is not None and (not name or kebab(name) != name)):
            problems.append("malformed Name Binding of " + record)
            continue
        history[version[0], kind, record].append((version, name))
    entries = log_entries(text)
    current = design_version(entries, steer_changes(text))
    plan["major"] = current[0]
    owners = collections.defaultdict(dict)
    for (major, kind, record), events in history.items():
        events.sort(key=lambda event: event[0])
        for i, (since, name) in enumerate(events):
            if since > current or i and (events[i-1][0] == since or events[i-1][1] is None):
                problems.append("conflicting, future or post-retirement binding for " + record)
            if name is None:
                if not i:
                    problems.append("no original spelling for " + record)
                continue
            end = events[i+1][0] if i + 1 < len(events) else (major + 1, 0, 0)
            intervals = owners[major, kind].setdefault(name, [])
            if any(start < end and since < stop for start, stop in intervals):
                problems.append("overlapping ownership of %s name %s" % (kind, name))
            intervals.append((since, end))
        if major == current[0]:
            active = events[-1][1]
            if active and active not in plan[kind + "s"]:
                problems.append("the current %s name %s is absent from the design" % (kind, active))
    for (major, kind), names in owners.items():
        if major == current[0]:
            for name, intervals in names.items():
                if name in plan[kind + "s"] and not any(start <= current < end for start, end in intervals):
                    problems.append("reused %s name %s needs its own binding" % (kind, name))
    return history, problems


def resolve_report_name(plan, kind, name, version):
    """Return (stable identity, current spelling or None if retired), or None for an unresolved reference."""
    history = plan["name_history"]
    candidates = []
    known = False
    for (major, record_kind, record), events in history.items():
        if record_kind != kind or version and major != version[0]:
            continue
        known |= any(spelling == name for _, spelling in events)
        at_read = [spelling for start, spelling in events if version and start <= version]
        if at_read and at_read[-1] == name:
            candidates.append((record, events[-1][1]))
    if known:
        return candidates[0] if len(candidates) == 1 else None
    if version and version[0] != plan["major"]:
        return None
    return (name, name) if name in plan[kind + "s"] else None


def read_plan(text):
    """-> the design's keyed parts by their Names, read from its records: {"goals": [Name], "cases": {Name: [goal]},
    "principles": {Name: [goal]}, "outcomes": {Name: [goal]},
    "steps": [step as read_steps gives it], "objectives": {Name: (step, its Goals, its Upholds Frame Outcomes)}, "areas":
    [(Area, [Impact], Assessment)], "whole": whether each step and each Objective holds its type's fields, "major": the
    design's major version, "name_history": the names each goal and Objective held, "binding_problems": problems with
    its Name Bindings}."""
    goals = [str(record_types.value_of(values_of(it)["Name"])).strip() for it in records_read(section(text, "Design Goals")) or []
             if "Name" in values_of(it)]
    frame = frame_parts(text)
    areas = []
    # the frame's named parts, each read by its Name with the goals it rests on: its cases, its principles and its
    # Frame Outcomes
    framed = {}
    for part, field in [(p, f) for p, f, _, _ in FRAME_RECORDS] + [(OUTCOMES, "Records")]:
        framed[part] = {}
        for it in records_read(frame.get(part), field) or []:
            v = values_of(it)
            if "Name" in v:
                framed[part][str(record_types.value_of(v["Name"])).strip()] = names_of(v["Goals"]) or [] if "Goals" in v else []
    outcomes = framed[OUTCOMES]
    for it in records_read(frame.get(AREAS)) or []:
        v = values_of(it)
        if "Area" in v:
            areas.append((str(record_types.value_of(v["Area"])).strip(),
                          names_of(v["Impact"]) or [] if "Impact" in v else [],
                          str(record_types.value_of(v["Assessment"])).strip() if "Assessment" in v else ""))
    steps, objectives = read_steps(text) or [], {}
    (fields, required, _), ob_fields = plan_type("Design Plan Steps"), plan_type("Step Objectives")[0]
    whole = bool(steps)
    for step in steps:
        whole = whole and typed(step["item"], fields, required) and bool(step["objectives"])
        for ob in step["objectives"]:
            v = ob["fields"]
            whole = whole and list(v) == list(ob_fields)
            if ob["name"] and "Goals" in v and "Upholds Frame Outcomes" in v:
                objectives[ob["name"]] = (step["name"], names_of(v["Goals"]) or [], names_of(v["Upholds Frame Outcomes"]) or [])
    plan = {"goals": goals, "cases": framed["Scope"], "principles": framed["Approach"], "outcomes": outcomes,
            "steps": steps, "objectives": objectives, "areas": areas, "whole": whole}
    plan["name_history"], plan["binding_problems"] = name_history(text, plan)
    return plan


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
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
        depends[s["name"]] = (names_of(field) or []) if field is not None else []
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



# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the fields holding sub-scopes, each a list of Sub-scopes
SUB_SCOPE_FIELDS = ("Settled Sub-scopes",)
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the field naming the kind of the audit an audit's entry settles
AUDIT_KIND = "Audit Kind"


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
def sub_scope_problems(an, kind, field, value):
    """-> problems with a field holding sub-scopes: each of its semicolon-separated items a sub-scope an audit of the
    specs is given, taken one at a time."""
    given = run_sub_scopes()
    return ["%s %s entry's %s names %s, not one of %s" % (an, kind, field, item or "nothing", ", ".join(given))
            for item in (s.strip() for s in value.split(";")) if item not in given]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@dataclass
class Attempt:
    entry: str
    audit: str
    path: str | None
    scope: tuple[str, ...]
    outcome: str | None = None
    triage: int | None = None
    targeted: bool = False
    unanswered: int = 0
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
        return TRIAGE if self.path else self.entry.rsplit("-", 1)[0]

    # @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
    # @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
    def answer(self, kind, number, audit, path, choice=None, unanswered=0):
        entry = f"{kind}-{number}"
        if (audit, path) != (self.audit, self.path):
            raise ValueError(f"{entry} conflicts with the Audit or Audit Report of {self.entry}")
        if kind == TRIAGE:
            if self.outcome != "audit-completed" or self.triage is not None:
                raise ValueError(f"{entry} requires a completed request awaiting triage: {self.entry}")
            if self.unanswered and self.choice != "accept":
                raise ValueError(f"{entry} triages {self.entry}, handed back with {self.unanswered} judgments unanswered, "
                                 f"with no {UNFINISHED_CALL} entry holding the Audit Choice accept")
            self.triage = number
        elif kind == UNFINISHED_CALL:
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
def spec_selection(root, design, text, previous, fields):
    """Bind all positions to the approved inputs at admission, before any reader starts."""
    audit = kept_answers()
    kind = fields.get(AUDIT_KIND)
    if kind not in ("targeted", "standard", "deep"):
        raise ValueError("Audit Kind for specifications must be targeted, standard or deep")
    requested = fields.get("Settled Sub-scopes", "")
    scope = sorted(set(settled_list(requested)))
    if not scope:
        raise ValueError("Settled Sub-scopes must name at least one sub-scope")
    invalid = sub_scope_problems("an", REQUEST, "Settled Sub-scopes", requested)
    if invalid:
        raise ValueError(", ".join(invalid))
    revision = evidence_revision(root)
    raw = fields.get("Selected Runs")
    include = fields.get("Requested Readings", "").split()
    prior = fields.get("Audit Inputs")
    previous = previous if isinstance(previous, Attempt) else None
    pending = previous and previous.selection and (not previous.triage or previous.remaining)
    reference = None
    position = 0
    if pending and not raw:
        position = previous.position + int(bool(previous.triage))
        reference = previous.first
        chosen = previous.selection
        item = chosen[position]
        if (kind != item["reading"]["kind"] or item["scope"] != scope or item["revision"] != revision
                or include and sorted(include) != item["reading"]["include"] or prior and prior != item["verify"]):
            raise ValueError("saved audit selection or inputs differ, settle a replacement with the user")
        if item["reading"]["catalog"] != audit.Selection(root).catalog:
            raise ValueError("the saved reading catalog has changed")
        record = {"first": reference, "position": position}
    else:
        if raw and (include or prior):
            raise ValueError("give the selection once, with its inputs")
        proposed = json.loads(raw) if raw else [{"kind": kind, "include": include, "verify": prior}]
        if pending:
            if not isinstance(proposed, dict) or proposed.get("replaces") != previous.first:
                raise ValueError("unfinished selection requires an explicit replacement")
            proposed = proposed.get("runs")
        if (not isinstance(proposed, list) or len(proposed) not in (1, 2) or
                not all(isinstance(r, dict) for r in proposed) or proposed[0].get("kind") != kind or
                len(proposed) == 2 and (kind != "targeted" or proposed[1].get("kind") not in ("standard", "deep"))):
            raise ValueError("invalid ordered specifications selection")
        chosen = []
        for spec in proposed:
            depth, choices = spec.get("kind"), spec.get("include", [])
            if set(spec) - {"kind", "include", "verify"} or not isinstance(choices, list):
                raise ValueError("unknown or invalid request inputs")
            targeted = depth == "targeted"
            base = targeted_base(root, design, text, AUDIT_KINDS["specs"])[0] if targeted else None
            if targeted and not base or spec.get("verify") and not targeted:
                raise ValueError("repair verification requires the apply base")
            reading = audit.Selection(root, None if targeted else depth, [] if choices == ["all"] else choices,
                                      choices == ["all"], targeted)
            _, earlier = audit.report_reference(root, spec.get("verify"), base)
            chosen.append({"reading": reading.record(), "base": base, "scope": scope, "revision": revision,
                           "verify": spec.get("verify"), "report": earlier["identity"] if earlier else None})
        item = chosen[0]
        record = {"runs": chosen}
        if pending:
            record["replaces"] = previous.first
    fields["Selected Runs"] = json.dumps(record, separators=(",", ":"))
    fields["Requested Readings"] = json.dumps(item["reading"], separators=(",", ":"))
    fields["Audit Inputs"] = json.dumps({k: v for k, v in item.items() if k != "reading"}, separators=(",", ":"))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def recover_selection(run, current, fields):
    """Reconstruct the choice and retry semantics from the event history alone."""
    record = json.loads(fields["Selected Runs"])
    if "runs" in record:
        run.first, run.selection = run.entry, record["runs"]
        if isinstance(current, Attempt) and current.selection and (not current.triage or current.remaining):
            if record.get("replaces") != current.first:
                raise ValueError("a pending choice has no replacement decision")
    else:
        if not isinstance(current, Attempt) or record.get("first") != current.first:
            raise ValueError("unknown audit choice")
        run.first, run.selection = current.first, current.selection
        run.position = current.position + int(bool(current.triage))
        if record.get("position") != run.position or run.position >= len(run.selection):
            raise ValueError("audit position skipped or repeated")
        if not current.triage:
            choice = current.choice or ("start again" if current.fresh else "answer the rest")
            run.fresh = choice == "start again"
            run.predecessor = current.entry
            run.fresh_reference = current.path if current.fresh and current.outcome == "audit-completed" else current.fresh_reference
    item = run.selection[run.position]
    if (item["reading"]["kind"] != fields[AUDIT_KIND] or sorted(run.scope) != item["scope"]
            or json.loads(fields["Requested Readings"]) != item["reading"]
            or json.loads(fields["Audit Inputs"]) != {k: v for k, v in item.items() if k != "reading"}):
        raise ValueError("request does not match the recorded audit selection")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def fresh_boundary(root, attempt):
    """Recover a position's exclusion from its completed fresh request, even if the shared cache is gone."""
    if not attempt.fresh_reference:
        return 0
    prior = root / attempt.fresh_reference
    audit = kept_answers()
    evidence = audit.load(prior.with_suffix(audit.RUN))
    if (not evidence.get("afresh") or not evidence.get("since") or not audit.reconciled(prior, evidence)
            or evidence.get("destination") != attempt.fresh_reference or
            evidence.get("selection") != attempt.selection[attempt.position]["reading"]):
        raise ValueError("missing or contradictory evidence of the fresh attempt")
    return evidence["since"]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def requested_boundary(root, path, fresh):
    owner = audit_owner(root, path)
    if owner is None:
        return 0
    attempts = audit_history(log_entries(read(owner)))[0]
    attempt = next(a for a in attempts.values() if isinstance(a, Attempt) and a.path == rel_to(path, root))
    if attempt.fresh != fresh:
        raise ValueError("requested retry does not match the fresh start choice")
    return fresh_boundary(root, attempt)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def matching_run(root, path, attempt):
    """Compare the returned evidence with the exact request, separately from whole-change credit."""
    if not attempt.selection:
        return []
    manifest = kept_answers().load(path.with_suffix(".assignment.json"))
    item = attempt.selection[attempt.position]
    if (not manifest.get("ended") or manifest.get("selection") != item["reading"]
            or manifest.get("revision") != item["revision"] or manifest.get("scope") != item["scope"]
            or manifest.get("base revision") != item["base"]
            or (manifest.get("prior") or {}).get("identity") != item["report"]
            or (manifest.get("prior") or {}).get("path") != item["verify"]
            or manifest.get("destination") != attempt.path):
        return ["audit run does not match its selection, inputs or destination"]
    try:
        boundary = fresh_boundary(root, attempt)
    except ValueError as error:
        return [str(error)]
    if (manifest.get("afresh") != attempt.fresh or attempt.fresh and not manifest.get("since")
            or manifest.get("since", 0) < boundary):
        return ["audit retry does not match the user's fresh start choice"]
    if manifest.get("incomplete") or not manifest.get("complete inventory"):
        return ["audit discovery incomplete"]
    if (manifest.get("accounted") != len(manifest.get("judgments", {}))
            or not kept_answers().reconciled(path, manifest)):
        return ["audit inventory does not reconcile"]
    if item["verify"]:
        original = root / item["verify"]
        if not original.is_file() or hashlib.sha256(original.read_bytes()).hexdigest() != item["report"]:
            return ["the earlier report changed"]
    return []


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def admit_request(entry, fields, current, applying, closed, occupied, dispatch):
    """Reconstruct one request. Only a new dispatch has a live design and destination to check."""
    audit, path = fields["Audit"], fields.get("Audit Report", "")
    scope = tuple(settled_list(fields.get("Settled Sub-scopes", "")))
    targeted = fields.get(AUDIT_KIND) == "targeted"
    run = Attempt(entry, audit, path, scope if audit == "specs" else (CODE,), targeted=targeted)
    pending = isinstance(current, Attempt) and current.pending
    keys = set()
    reasons = {}
    if pending:
        reasons["refuse overlapping attempts"] = f"cannot replace outstanding {current.entry} for {audit}"
    try:
        keys = {str(p).casefold() for p in report_destinations(AUDIT_SKILLS[audit], path)}
        if occupied.intersection(keys):
            reasons["refuse the unavailable destination"] = "reuses an audit request, report or assignment: " + path
        elif dispatch:
            audit_destination(repo_root(), AUDIT_SKILLS[audit], path, fresh=True)
    except (OSError, RuntimeError, ValueError) as error:
        reasons["refuse the path" if not keys else "refuse the unavailable destination"] = str(error)
    if dispatch:
        design, text = dispatch
        applying = applying and is_applying(text)
    try:
        if audit == "specs":
            if dispatch:
                spec_selection(repo_root(), design, text, current, fields)
                dropped = left_out(required_sub_scopes(repo_root(), text), scope)
                if dropped:
                    reasons["refuse the incomplete scope"] = (
                        "the audit-requested entry's Settled Sub-scopes drop %s, each one of the design's sub-scopes, "
                        "which its audit requires" % ", ".join(dropped))
            if "Selected Runs" in fields:
                recover_selection(run, current, fields)
            elif not scope and not targeted:
                raise ValueError("requires Settled Sub-scopes for specs only")
        elif "Settled Sub-scopes" in fields:
            raise ValueError("requires Settled Sub-scopes for specs only")
        elif dispatch and fields.get(AUDIT_KIND) not in ("full", "targeted"):
            raise ValueError("Audit Kind for code must be full or targeted")
    except (ValueError, OSError, KeyError, IndexError, TypeError, AttributeError) as error:
        reasons["refuse the selection or inputs"] = str(error)
    facts = {"Applying?": applying, "Pending?": pending, "Open?": not closed,
             "Valid path?": "refuse the path" not in reasons,
             "Available?": "refuse the unavailable destination" not in reasons,
             "Selection matches?": "refuse the selection or inputs" not in reasons,
             "Scope covered?": "refuse the incomplete scope" not in reasons}
    result = log_decision("Admission of an Audit Request", 3, "Disposition", facts)
    if result != "append the request":
        reasons["refuse after a set of steers closes"] = "cannot start another audit after a set of steers closed"
        raise ValueError(f"{entry} {reasons.get(result, result)}")
    occupied.update(keys)
    return run


def log_decision(title, level, output, facts):
    try:
        table = draft_decision_table(title, LOG_HOME[0], level)
        return constructs.evaluate(*table, [output], facts)[output]
    except (constructs.Undecided, constructs.Overlapping, KeyError) as error:
        raise ValueError(f"{LOG_HOME[0]} § {title}: missing or ambiguous decision for {facts}") from error


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_history(entries, *, finished=False, dispatch=None):
    """Replay the log alone. Keep every decision by entry and the current apply's latest one per type."""
    attempts, latest, occupied = {}, {}, set()
    applying = closed = False
    counts = collections.Counter()
    for kind, number, fields in entries:
        entry = f"{kind}-{number}"
        if kind in ("apply", "entered") or starts_major((kind, number, fields)):
            forced = kind == DESIGN_REASSESSMENT and (read_cause(fields.get(CAUSE, "")) or ("",))[0] == CHANGED_FOUNDATION
            if not forced:
                for run in latest.values():
                    if isinstance(run, Attempt) and run.pending:
                        raise ValueError(f"{entry} cannot leave the apply with {run.entry} outstanding")
            latest, applying, closed = {}, kind == "apply", False
            continue
        if kind == "steer" and applying:
            closed = True
        if kind not in AUDIT_OUTCOMES + AUDITS + (REQUEST, BYPASS, UNFINISHED_CALL):
            continue
        if kind != REQUEST and not applying:
            raise ValueError(f"{entry} stands outside an apply")
        counts[kind] += 1
        if number != counts[kind]:
            raise ValueError(f"{entry} is out of sequence, expected {kind}-{counts[kind]}")
        audit = HISTORICAL_TRIAGES.get(kind, fields.get("Audit"))
        if audit not in AUDIT_SKILLS:
            raise ValueError(f"{entry} must name a specs or code Audit")
        current = latest.get(audit)
        path = fields.get("Audit Report", "")
        if kind in AUDIT_OUTCOMES + (TRIAGE, UNFINISHED_CALL):
            request = fields.get("Request", "")
            run = attempts.get(request)
            if not isinstance(run, Attempt) or not run.path or latest.get(run.audit) is not run:
                raise ValueError(f"{entry} names no current Request in this apply: {request}")
            run.answer(kind, number, audit, path, fields.get("Audit Choice"),
                       int(fields.get("Unanswered") or 0) if str(fields.get("Unanswered") or "0").isdigit() else 0)
            continue
        if kind == REQUEST:
            run = admit_request(entry, fields, current, applying, closed, occupied, dispatch if dispatch and fields is entries[-1][2] else None)
        else:
            if isinstance(current, Attempt) and (current.bars_bypass if kind == BYPASS else current.pending):
                raise ValueError(f"{entry} cannot replace outstanding {current.entry} for {audit}")
            if kind == BYPASS:
                run = Bypass(entry, audit)
            else:
                scope = tuple(settled_list(fields.get("Settled Sub-scopes", "")))
                targeted = fields.get(AUDIT_KIND) == "targeted"
                if (audit == "specs" and not scope and not targeted) or (audit == "code" and "Settled Sub-scopes" in fields):
                    raise ValueError(f"{entry} requires Settled Sub-scopes for specs only")
                run = Attempt(entry, audit, None, scope if audit == "specs" else (CODE,), triage=number, targeted=targeted)
        attempts[entry] = latest[audit] = run
    if finished:
        for run in latest.values():
            if isinstance(run, Attempt) and run.pending:
                raise ValueError(f"cannot finish the apply with {run.entry} outstanding")
        latest = {}
    return attempts, latest


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def entry_fields(kind, fields, kinds, logged):
    """Return fields owed in schema order, taking the recorded form into account on replay."""
    held, keys = dict(fields), [k for k, _ in fields]
    if kind == DESIGN_REASSESSMENT:
        return reassessment_fields(held, kinds[kind], logged)
    if kind == REQUEST:
        omitted = {AUDIT_KIND} if logged and AUDIT_KIND not in held else set()
        selection = {"Requested Readings", "Selected Runs", "Audit Inputs"}
        if held.get("Audit") == "code":
            omitted.update(selection | {"Settled Sub-scopes"})
        elif logged and "Selected Runs" not in held:
            omitted.update(selection)
            if held.get(AUDIT_KIND) == "targeted" and "Settled Sub-scopes" not in held:
                omitted.add("Settled Sub-scopes")
        return [field for field in kinds[kind] if field not in omitted]
    run = kind in AUDIT_KINDS.values()
    earlier_run = run and logged and AUDIT_KIND not in keys
    leaves = (
        (logged and "Report Digests" not in keys, ["Report Digests"]),
        (logged and "Frame Changes" not in keys, ["Frame Changes"]),
        (run and not earlier_run and held.get(AUDIT_KIND) != "full", SUB_SCOPE_FIELDS),
        # only an audit of the specs counts its unanswered judgments
        (kind == "audit-completed" and held.get("Audit") != "specs", ["Unanswered"]),
        # entered under the form that held no count of unanswered judgments
        (kind == "audit-completed" and logged and "Unanswered" not in keys, ["Unanswered"]),
        # entered under the form that did not record the round's judgments
        (kind in REVIEWS and logged and SETTLED_JUDGMENTS not in keys, [SETTLED_JUDGMENTS]),
        # entered under the form that knew no targeted audit, its run a full one
        (earlier_run, [AUDIT_KIND]),
        # entered before its kind held an Activity
        (kind in (*READINGS, "direct-edit") and logged and ACTIVITY not in keys, [ACTIVITY]),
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
    optional = optional_entry_fields()
    if keys != [k for k in given if k in keys or k not in optional]:
        return [constructs.block_refusal("%s %s entry" % (an, kind), keys, given, [k for k in given if k not in optional],
                                         owner="its kind")]
    problems = judgment_key_problems(recorded_judgments(dict(fields))) if SETTLED_JUDGMENTS in keys else []
    for k, v in fields:
        if not v:
            problems.append("%s %s entry's %s is empty" % (an, kind, k))
        elif k == CAUSE and read_cause(v) is None:
            problems.append("%s %s entry's %s is neither `%s:` and each design the design was freed from, followed by %s "
                            "or %s, separated by semicolons, nor `%s:` and one of %s: %s"
                            % (an, kind, k, CHANGED_FOUNDATION, FINISHED_NAME, GONE_NAME, STEP_BACK, ", ".join(STEP_BACK_CAUSES), v))
        elif k in SUB_SCOPE_FIELDS:
            problems += sub_scope_problems(an, kind, k, v)
        elif values.get(k) and v not in values[k]:
            problems.append("%s %s entry's %s is not one of %s: %s" % (an, kind, k, ", ".join(values[k]), v))
        elif counts.get(k) and not re.fullmatch(r"\d+", v):
            problems.append("%s %s entry's %s is not a whole number: %s" % (an, kind, k, v))
    return problems


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def check_log(body, finished=False):
    """-> problems with a Design Log Entries section: a Records field, and each entry its kind's fields, its Entry
    its kind and its count among its kind from 1 in the order the entries stand, and its Timestamp a UTC time no
    earlier than the one before it."""
    entries = records(body)
    if entries is None:
        return ["%s has no Records field" % LOG]
    if not entries:
        return ["%s holds no entry" % LOG]
    values, counts, kinds, declared = log_type()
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
        seen[kind] = seen.get(kind, 0) + 1
        if int(m.group(2)) != seen[kind]:
            problems.append("log entry %s is not counted in order, it is %s-%d" % (entry, kind, seen[kind]))
        if not TIMESTAMP.match(stamp_):
            problems.append("log entry %s's Timestamp is not a UTC time as a stamp writes one: %s" % (entry, stamp_))
        elif stamp_ < last:
            problems.append("log entry %s's Timestamp is earlier than the one before it: %s" % (entry, stamp_))
        else:
            last = stamp_
        # an entry's Design Version stands right after its Timestamp, held to the log's version by check_form
        rest = [(k, v.strip()) for k, v in fields[2:]]
        rest = rest[1:] if rest and rest[0][0] == VERSIONED else rest
        problems += ["log entry %s: %s" % (entry, p) for p in entry_problems(kind, rest, values, counts, kinds, logged=True)]
        history.append((kind, seen[kind], dict(rest)))
    try:
        audit_history(history, finished=finished)
    except ValueError as error:
        problems.append(str(error))
    return problems


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def check_retired(body):
    """-> problems with a Retired Phrases section: a Records field, and each record its type's fields in order, those
    it requires present, no two sharing a Phrase."""
    phrases = records(body)
    if phrases is None:
        return ["%s has no Records field" % RETIRED]
    if not phrases:
        return ["%s holds no record" % RETIRED]
    fields, required, declared = retired_type()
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
    return steer_type()[3] + goal_type()[1] + binding_type()[3] + log_type()[3] + retired_type()[2] \
        + [p for plural in PLAN_TYPES for p in plan_type(plural)[2]] + impact_members()[1]


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def reliance_problems(scope, depends_on, own):
    """-> the problem of a design whose Scope holds a Reliances field, which its form does not take, a design naming
    the designs it depends on in its Depends On Designs alone: it names each design a Reliance names that depends_on,
    the design's Depends On Designs, does not, each name read as a design in the folder own writes it; [] where the
    Scope holds no such field."""
    items = records_read(scope, "Reliances")
    if items is None:
        return []
    relied = [str(record_types.value_of(values_of(it)["Design"])).strip().strip("`") for it in items if "Design" in values_of(it)]
    held = named(rename(depends_on, own, own))
    missing = [d for d in dict.fromkeys(named(rename("; ".join(relied), own, own))) if d not in held]
    return ["its frame's Scope holds a Reliances field, which its form does not take: a design names the designs it depends on in "
            "its Depends On Designs alone" + ("; its Reliances name %s, which its Depends On Designs does not"
                                              % "; ".join(missing) if missing else "")]


# @canon-spec specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
def header_problems(design, fields, text):
    """-> problems with the header of the design at this path, its fields [(key, value)] as read_design gives them and
    text its text, each naming the field it is a problem of: a field its form does not take, one it requires left
    out, or its fields out of their order; a Version that is no version, is written at its default or is not the one
    the design's log gives; a Name that is empty, no slug or not its file's name; a Status that is no state; a Scope
    that is no scope a design may declare, or code where its plans folder does not set it or not code where it does;
    and a Validated that is neither none nor a stamp, or not the stamp its Status asks."""
    problems, keys, values = [], [k for k, _ in fields], dict(fields)
    # each field the form does not take is reported by this one rule, whatever the design's Status
    if keys not in (list(FIELDS), list(UNVERSIONED)):
        problems.append(constructs.block_refusal("its header", keys, FIELDS, UNVERSIONED, owner="its form"))
    # the header's Version the one the log gives, never written at 0.1.0, its default
    given = design_version(log_entries(text), steer_changes(text))
    if "Version" in values and parse_version(values["Version"]) is None:
        problems.append("Version is not major.minor.revision: " + values["Version"])
    elif "Version" in values and parse_version(values["Version"]) == FIRST_VERSION:
        problems.append("Version is written at its default, %s" % version_text(FIRST_VERSION))
    elif "Version" in values and parse_version(values["Version"]) != given:
        problems.append("Version is %s, where its log gives %s" % (values["Version"], version_text(given)))
    # the Name is the design's slug, and its file is {Name}.md
    if not values.get("Name"):
        problems.append("Name is empty")
    elif kebab(values["Name"]) != values["Name"]:
        problems.append("Name is not a slug: " + values["Name"])
    elif values["Name"] != design.stem:
        problems.append("Name is not its file name without .md: " + values["Name"])
    if values.get("Status", "") not in STATES:
        problems.append("Status is not a state: " + values.get("Status", ""))
    declared = declared_scopes()
    if values.get(DESIGN_SCOPE, "") not in declared:
        problems.append("Scope is not %s: %s" % (scope_list(declared), values.get(DESIGN_SCOPE, "")))
    # the folder sets whether the Scope is code
    if values.get(DESIGN_SCOPE) and (values[DESIGN_SCOPE] == CODE) != (design.resolve().parent.name == CODE_PLANS):
        problems.append("Scope is code for a design under .ai/plans/%s/ and for no other: %s" % (CODE_PLANS, values[DESIGN_SCOPE]))
    # no design is validated by hand
    validated = values.get("Validated", "")
    if validated.lower() != "none" and not STAMP.match(validated):
        problems.append("Validated is neither none nor a stamp: %s" % validated)
    elif values.get("Status") == "approved" and not STAMP.match(validated):
        problems.append("approved, but no validation review has stamped it")
    elif values.get("Status") == "approved" and validation(text, fields)[0] != "validated":
        problems.append("approved, but edited since its validation review stamped it")
    elif values.get("Status") in ("applying", "complete") and not STAMP.match(validated):
        problems.append(values["Status"] + ", but no validation review stamped it")
    return problems


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def sections_owed(sections, values):
    """-> the sections the form gives a design holding these level-two headings and these header values, in the
    form's order: each it holds, and each it requires that it does not, the goals required but in a design complete or
    abandoned, and the Impact on the Application Specs a canon design's alone."""
    return [s for s in SECTIONS
            if (s in sections or (s not in OPTIONAL and (s not in UNTIL_FINISHED or values.get("Status") not in FINISHED)))
            and (s != IMPACT or values.get(DESIGN_SCOPE) == CANON_SPECS)]


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/design-goal.md § Design Goal
def goals_problems(goals, values):
    """-> problems with a design's Design Goals section, goals its body, or None where the design holds none, and
    values its header's: the problems check_goals gives of its records, and goals not yet stated in a design approved
    or further."""
    if goals is None:
        return []
    problems = check_goals(goals)
    if goals.strip() == NOT_YET_STATED and values.get("Status") in ("approved", "applying", "complete"):
        problems.append(values["Status"] + ", but its design goals are not yet stated")
    return problems


# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/spec-style/markdown.md § Blank Lines
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec specs/methodology/working-files/design-goal.md § Design Goal
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
def check_form(design):
    """-> [(file name, problem)]: one design document against its form, its header by header_problems, its
    sections by sections_owed and its goals by goals_problems, the three the showing of a design reads too."""
    name, fields, sections, text = read_design(design)
    values = dict(fields)
    problems = ["it does not open with the heading Design Document"] if not text.startswith("# Design Document\n") else []
    problems += header_problems(design, fields, text)
    # each entry's Design Version the version of the design its work read: a check's a version the log held before it,
    # any other's the version as it was appended; none written at 0.1.0, its default
    entries = log_entries(text)
    given = versions(entries, steer_changes(text))
    checks = {k for k, fs in log_type()[2].items() if report_fields(fs)}
    for i, ((kind, n, f), version) in enumerate(zip(entries, given)):
        stamped = parse_version(f["Design Version"]) if "Design Version" in f else FIRST_VERSION
        if stamped is None:
            problems.append("log entry %s-%d's Design Version is not major.minor.revision: %s" % (kind, n, f["Design Version"]))
        elif "Design Version" in f and stamped == FIRST_VERSION:
            problems.append("log entry %s-%d's Design Version is written at its default, %s" % (kind, n, version_text(FIRST_VERSION)))
        elif kind in checks and stamped not in [FIRST_VERSION] + given[:i]:
            problems.append("log entry %s-%d's Design Version is %s, a version its log never held before it, "
                            "where a check's entry stands at the version its report read (%s)"
                            % (kind, n, version_text(stamped), ENTRY_AT_VERSION_READ))
        elif kind not in checks and stamped != version:
            problems.append("log entry %s-%d's Design Version is %s, where its log gives %s"
                            % (kind, n, version_text(stamped), version_text(version)))
    # read over the whole log
    problems += gate_problems(entries, checks)
    log = section(text, LOG)
    if log is not None:
        problems += check_log(log, finished=values.get("Status") in FINISHED)
    problems += check_retired(section(text, RETIRED)) if section(text, RETIRED) is not None else []
    want = sections_owed(sections, values)
    if sections != want:
        problems.append(constructs.block_refusal("the design", sections, [s for s in SECTIONS if s != IMPACT or values.get(DESIGN_SCOPE) == CANON_SPECS],
                                                 want, noun="section", owner="its form"))
    frame = frame_parts(text)
    heads = [title for title, _ in level_three(section(text, "The Design Frame") or "")]
    expected_heads = list(FRAME)
    expected_heads[2:2] = [title for title in CARRIED_FORWARD if title in heads][:1]
    if "The Design Frame" in sections and heads != expected_heads:
        problems.append(constructs.block_refusal("its design frame", heads, expected_heads, expected_heads, noun="heading", owner="its form"))
    if values.get("Status") in ("approved", "applying", "complete"):
        problems += [values["Status"] + ", but its design frame's " + part + " is not yet stated" for part in FRAME if not_stated(frame.get(part))]
    for plural in (AREAS, OUTCOMES):
        problems += check_frame_records(plural, frame.get(plural))
    for part, field, label, plural in FRAME_RECORDS:
        problems += check_frame_records(plural, frame.get(part), field, label)
    problems += reliance_problems(frame.get("Scope"), values.get(DEPENDS_ON, ""), design.resolve().parent.name)
    # a steer entry names a Steering Decision the design holds
    body = section(text, "Steering Decisions")
    logged = [n for e in entries if e[0] == "steer" for n in set_names(e)]
    problems += check_steers(body, logged) if body is not None else []
    # a canon design's choice to research the application named by its Impact, and no other steer named there
    problems += application_research_chosen(text)[1]
    problems += ["a steer entry names a Steering Decision the design does not hold: " + s
                 for s in sorted(set(logged) - set(steer_changes(text)))]
    problems += observation_problems(design, text)
    goals = section(text, "Design Goals")
    problems += goals_problems(goals, values)
    # a goal named in the frame's or the steps' prose is one the design holds
    held = {dict(rec).get("Name", "").strip() for rec in records(goals) or []}
    text = review_text(text)
    steps = section(text, "Design Plan Steps")
    cites = re.findall(r"`§ Design Goals \[Name: ([^\]]+)\]`", (section(text, "The Design Frame") or "") + (steps or ""))
    problems += ["a reference to a goal the design does not hold: " + cited for cited in sorted({c.strip() for c in cites} - held - {"…"})]
    problems += check_steps(steps, text) if steps is not None else []
    if steps is not None and steps.strip() == NOT_YET_DRAFTED and values.get("Status") in ("approved", "applying", "complete"):
        problems.append(values["Status"] + ", but its steps are not yet drafted")
    problems += reference_problems(text, read_plan(text))
    # the design's layout, each block of fields and each list a field holds by the reader's checks, and each blank
    # line by the layout check
    table, table_problems = layout.rules()
    problems += [msg for _, _, _, msg in table_problems]
    problems += ["line %d: %s" % (line, msg) for _, line, msg in layout.findings(text, table) + record_types.block_findings(text)]
    # each step's Drafts: each Place against its step's What, and each Draft read where it stands
    # the project the design stands in, whose specs a Draft is checked among
    base = as_given(design).parents[3]
    problems += draft_problems(design, text, base if (base / ".ai/plans").is_dir() else repo_root())
    return [(name, p) for p in problems]


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def definitions_in(files):
    """projected_definitions over each file of `files` holding a table of fields, the constructs' and the diagrams'."""
    return {**projected_definitions(files.get(constructs.HOME, "")),
            **projected_definitions(files.get(constructs.DIAGRAMS_HOME, ""))}


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def projected_definitions(home):
    """Read complete tables after standing the step, including individual row changes."""
    from spec_text import sections, strip_fences
    lines = strip_fences(home).split("\n")
    drafted = {}
    for title, (h, end) in sections(home).items():
        if title not in constructs.FIELD_TABLES:
            continue
        own = lines[h + 1:end]
        drafted[title] = {"columns": constructs.column_tables_of("\n".join(own))}
        for index, head in enumerate(constructs._field_table_heads(own), 1):
            key = title if index == 1 else f"{title} #{index}"
            rows, _ = constructs._field_rows(own, head)
            if key in constructs.FIELD_TABLES and all(len(row) == 4 for _, row in rows):
                drafted.setdefault(key, {})["fields"] = tuple(row for _, row in rows)
    return drafted



# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def draft_place_problems(step, what, drafts, root):
    """-> {id(draft): problem} for each Draft of a step whose Place lies within no place its step's What names: within
    one is that place or a section beneath it, or, under a directory the What names, a file not yet standing at that
    path or a section of such a file. Such a Draft stands nowhere and is checked no further, its spec annotations among
    it."""
    named, dirs = named_places(what), [d for d in what_paths(what) if d.endswith("/")]

    def within(path, lineage, selector):
        if any(p.lstrip("/") == path and (lin is None or lineage == lin or (lineage or "").startswith(lin + " § "))
               and (not key or (lin == lineage and key == selector)) for p, lin, key in named):
            return True
        return not (root / path).is_file() and any(d == "./" or path.startswith(d) for d in dirs)

    return {id(d): "design plan step %s's Draft, line %d: its Place %s lies within no place its "
                   "step's What names" % (step, d["place_line"] + 1, d["place"])
            for d in drafts if not within(d["path"], d["lineage"], d.get("selector"))}


def snippet_lines(text):
    """-> (a Snippet's lines, its blank lines before and after taken off, the count of blank lines taken off before)."""
    lines = text.split("\n")
    lead = 0
    while lead < len(lines) and not lines[lead].strip():
        lead += 1
    end = len(lines)
    while end > lead and not lines[end - 1].strip():
        end -= 1
    return lines[lead:end], lead


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
def own_text_alone(lines):
    """Whether a Snippet standing for a section holds its own text alone: one heading, its first line, and no other."""
    return [h.line for h in reading.headings("\n".join(lines))] == [1]


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations
def keyed_edit(files, draft, bounds, tables):
    """Locate one source interval and verify the complete replacement against the declared key."""
    path, section = draft["path"], draft["lineage"]
    body = files[path]
    lines = body.split("\n")
    citation = reading.parse_citation(draft["place"])
    if not citation or not citation.part:
        raise ValueError("its Place has no valid key")
    columns = [".".join(parts) for parts, value in citation.part]
    wanted = tuple(value for parts, value in citation.part)
    operation = draft["operation"]
    if operation not in ("add", "replace", "remove"):
        raise ValueError("its keyed Place needs an Operation")
    supplied, _ = snippet_lines(draft["text"] or "")
    snippet = "absent" if draft["text"] is None else "invalid"
    markdown_item = supplied and draft.get("info", layout.MARKDOWN_INFO) == layout.MARKDOWN_INFO
    pairs = draft["selector"].split("; ")
    if (len(pairs) != len(citation.part)
            or any(not record_types.KEY_VALUE.fullmatch(pair) or ";" in pair for pair in pairs)
            or any(not value for value in wanted)):
        raise ValueError("its Place must supply every key value")
    table_matches = []
    for table in tables.get(section, []):
        prefix = table["name"] + "." if table["name"] else ""
        if [prefix + column for column in table["key"]] == columns:
            table_matches.append(table)
    record_type = record_types.type_of(section.split(" § ")[-1], path)
    is_record = bool(record_type and record_type["identifying"] == columns)
    if len(table_matches) + int(is_record) != 1:
        raise ValueError("its key must identify one record section or keyed Basic Table")
    matches = []
    if is_record:
        start, end = bounds
        records_at = next((n for n in range(start + 1, end) if lines[n] == "**Records:**"), None)
        if records_at is None:
            raise ValueError("its owning section has no Records field")
        insert_at = records_at + 1
        def item_key(item):
            fields = values_of(item)
            return tuple(record_types.value_of(fields[k]) if k in fields else None for k in columns)
        n = insert_at
        while n < end:
            if not lines[n].strip():
                n += 1
                continue
            if not lines[n].startswith("  - "):
                break
            item, following = record_types.read_item(lines, n, end)
            last = following
            while last > n and not lines[last - 1].strip():
                last -= 1
            if item["fields"] and item_key(item) == wanted:
                matches.append((n, last))
            insert_at = last
            n = following
        if markdown_item and supplied[0].startswith("  - "):
            errors = []
            item, stop = record_types.read_item(supplied, 0, len(supplied), errors)
            if not errors and stop == len(supplied) and item["fields"] and item_key(item) == wanted:
                snippet = "complete"
    else:
        table = table_matches[0]
        indexes = [table["header"].index(k) for k in table["key"] if k in table["header"]]
        def row_key(cells):
            if len(cells) == len(table["header"]):
                return tuple(cells[i].strip() for i in indexes)
        insert_at = table["line"] + 1
        for line, cells in table["rows"]:
            if row_key(cells) == wanted:
                matches.append((line - 1, line))
            insert_at = line
        if markdown_item and len(supplied) == 1 and supplied[0].startswith("|"):
            if row_key(constructs._cells(supplied[0])) == wanted:
                snippet = "complete"
    values, rows, conditions = draft_decision_table("Keyed Item Operations")
    facts = {"Operation": operation, "Match count": ("zero", "one", "many")[min(len(matches), 2)], "Snippet": snippet}
    try:
        result = constructs.evaluate(values, rows, conditions, ["Result"], facts)["Result"]
    except (KeyError, constructs.Undecided, constructs.Overlapping) as exc:
        raise ValueError(f"Keyed Item Operations does not decide {facts}") from exc
    if result == "addition":
        return insert_at, insert_at, supplied, is_record
    if result in ("replacement", "removal") and len(matches) == 1:
        start, end = matches[0]
        return start, end, supplied if result == "replacement" else [], is_record
    if result == "invalid":
        raise ValueError(f"its {operation} operation matches {len(matches)} existing items with a {snippet} Snippet")
    raise ValueError(f"unsupported Keyed Item Operations result: {result}")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
def require_fixture_file(body):
    """Reject edits through a malformed container or to an incomplete result."""
    records, errors = fixtures_of(body)
    if errors or not records:
        line, reason = errors[0] if errors else (1, "expected a fixture")
        raise ValueError("line %d: %s" % (line, reason))


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations
def stand_step(files, drafts):
    """Project each keyed group as one section edit, alongside ordinary file and section Drafts."""
    from spec_text import FIXTURES_INDEX, canon_texts, sections
    keyed = [d for d in drafts if d.get("selector")]
    if not keyed:
        return stand_whole_places(files, drafts)
    record_types.TYPES.clear()
    home = files.get(constructs.HOME, "")
    with constructs.drafted_copy(definitions_in(files), constructs.draft_conventions(home)[0]):
        record_types.declared_types({**canon_texts(), **files})
    whole = [d for d in drafts if not d.get("selector")]
    groups = collections.defaultdict(list)
    for d in keyed:
        groups[d["path"], d["lineage"]].append(d)
    fixture_paths = set()
    proxies, errors = [], {}
    for (path, section), members in groups.items():
        try:
            body = files.get(path, "")
            if durable_kind(path) == FIXTURE and path != FIXTURES + "/" + FIXTURES_INDEX:
                require_fixture_file(body)
                fixture_paths.add(path)
            bounds = sections(body).get(section)
            if not bounds:
                raise ValueError("its keyed collection does not exist before the step")
            conflicts = [d for d in whole if d["path"] == path and d["lineage"] in (None, section)]
            if conflicts:
                raise ValueError("its keyed Draft overlaps a whole file or section Draft")
            tables = record_types.basic_tables(body)
            edits = []
            seen = set()
            for d in members:
                key = reading.parse_citation(d["place"]).part
                if key in seen:
                    raise ValueError("multiple Drafts identify the same item")
                seen.add(key)
                start, end, replacement, record = keyed_edit(files, d, bounds, tables)
                edits.append((start, end, key, replacement, record, d))
            first, last = bounds
            lines = body.split("\n")[first:last]
            result, spans = [], []
            cursor = first
            for start, end, key, replacement, record, d in sorted(edits, key=lambda e: e[:3]):
                result.extend(lines[cursor-first:start-first])
                if record and start == end and result and result[-1].strip() not in ("", "**Records:**"):
                    result.append("")
                spans.append((d, len(result), len(replacement)))
                result.extend(replacement)
                cursor = end
            lines = result + lines[cursor-first:]
            proxy = dict(members[0], selector=None, text="\n".join(lines), projected_lines=lines)
            proxies.append((proxy, spans))
        except (ValueError, TypeError) as exc:
            errors.update((id(d), str(exc)) for d in members)
    if errors:
        return files, {id(d): errors.get(id(d), "its step contains an invalid keyed change") for d in drafts}
    after, where = stand_whole_places(files, whole + [proxy for proxy, _ in proxies])
    for path in sorted(fixture_paths):
        try:
            require_fixture_file(after[path])
        except ValueError as exc:
            return files, {id(d): str(exc) if d["path"] == path else "its step contains an invalid keyed change"
                           for d in drafts}
    for proxy, spans in proxies:
        path, at, _, _ = where.pop(id(proxy))
        # each keyed Draft stands on its own item's lines, a removal on none
        where.update((id(d), (path, at + first, at + first + count - 1, snippet_lines(d["text"] or "")[1]))
                     for d, first, count in spans)
    return after, where


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
def stand_whole_places(files, drafts):
    """-> (files with a step's Drafts of text standing in them, {id(draft): (path, first, last, lead) 0-based in those
    files, or a reason it stands nowhere}): each Draft's place found in `files`, the files as the earlier steps' Drafts
    leave them, and answered by the canon's table of where a Draft stands."""
    from spec_text import sections
    files, where = dict(files), {}
    for d in drafts:
        if d["lineage"] is None:
            lines, lead = snippet_lines(d["text"])
            files[d["path"]] = "\n".join(lines) + "\n"
            where[id(d)] = (d["path"], 0, len(lines) - 1, lead)
    secs = {p: sections(files[p]) for p in {d["path"] for d in drafts} if p in files}
    placed = {(d["path"], d["lineage"]): d for d in drafts if d["lineage"] is not None}
    edits, children = {}, {}
    for d in drafts:
        if d["lineage"] is None:
            continue
        if "projected_lines" in d:
            lines, lead = d["projected_lines"], 0
        else:
            lines, lead = snippet_lines(d["text"])
        if not own_text_alone(lines):
            where[id(d)] = "its Snippet holds more than the own text of the section its Place names"
            continue
        held = secs.get(d["path"], {})
        if d["lineage"] in held:
            h, end = held[d["lineage"]]
            edits.setdefault(d["path"], []).append((h, end, 1, d, lines, lead))
            continue
        parent = d["lineage"].rsplit(" § ", 1)[0] if " § " in d["lineage"] else None
        if (d["path"], parent) in placed and parent is not None and parent not in held:
            children.setdefault((d["path"], parent), []).append((d, lines, lead))
            continue
        if d["path"] not in files or (parent is not None and parent not in held):
            where[id(d)] = "its Place's parent neither stands in the files nor is drafted by its step"
            continue
        body = files[d["path"]].split("\n")
        at = len(body) - (1 if body and body[-1] == "" else 0)
        if parent is not None:
            at = max(e for lin, (_, e) in held.items() if lin == parent or lin.startswith(parent + " § "))
        edits.setdefault(d["path"], []).append((at, at, 0, d, lines, lead))

    def descend(path, d, lines, lead, out):
        out.append((d, lines, lead))
        for c in children.pop((path, d["lineage"]), []):
            descend(path, *c, out)

    for path, eds in edits.items():
        body = files[path].split("\n")
        out = []
        pos = 0
        for start, end, kind, d, lines, lead in sorted(eds, key=lambda e: (e[0], e[2])):
            out += body[pos:start]
            run = []
            descend(path, d, lines, lead, run)
            for k, (dd, ls, ld) in enumerate(run):
                if out and out[-1].strip() and (kind == 0 or k):
                    out.append("")
                where[id(dd)] = (path, len(out), len(out) + len(ls) - 1, ld)
                out += ls
            if end < len(body) and body[end].strip() and "projected_lines" not in d:
                out.append("")
            pos = end
        out += body[pos:]
        files[path] = "\n".join(out)
    for (path, _), left in children.items():
        for d, _, _ in left:
            where[id(d)] = "its Place's parent neither stands in the files nor is drafted by its step"
    return files, where


def stood_steps(text, root, source=None):
    """-> [(step, the files before its Drafts, the files after them, its Drafts within its bound, each of text with
    where it stands as stand_step gives it, {id(draft): problem} of its Drafts outside its bound as
    draft_place_problems gives it)] in the steps' order: the files as the specs
    stand, read from `source` where given, each step's Drafts of text standing in them as the earlier steps' leave
    them, a reference's link set aside in each Snippet as spec_texts sets it aside; a file a Draft stands for that the
    specs' texts hold none of read from the project where it stands there, else from the canon beside the script, as
    held_text reads it."""
    from spec_text import spec_texts
    steps = read_steps(text) or []
    if not any(s["drafts"] for s in steps):
        return []
    source = Path(root) if source is None else source
    files = dict(spec_texts(source))
    for fixture in (source / FIXTURES).glob("*.md"):
        files[FIXTURES + "/" + fixture.name] = read(fixture)
    out = []
    for s in steps:
        what = str(record_types.value_of(s["fields"]["What"])) if "What" in s["fields"] else ""
        drafts = [d for d in s["drafts"] if d["info"] is not None or d.get("selector")]
        outside = draft_place_problems(s["name"], what, drafts, source)
        inside = [d for d in drafts if id(d) not in outside]
        texts = [dict(d, text=citation_links.strip(d["text"]) if d["text"] is not None else None)
                 for d in inside if d["info"] == layout.MARKDOWN_INFO or d.get("selector")]
        for d in texts:
            if d["path"] not in files:
                place = source / d["path"]
                body = read(place) if place.is_file() else held_text(d["path"], files)
                if body is not None:
                    files[d["path"]] = body
        before = files
        files, where = stand_step(files, texts) if texts else (files, {})
        out.append((s, before, files, [(d, where.get(id(d))) for d in texts] +
                    [(d, None) for d in inside if d["info"] != layout.MARKDOWN_INFO and not d.get("selector")], outside))
    return out


def held_text(path, files):
    """-> the text of a file as the Drafts leave it: the files' where they hold it, else the canon's beside the script,
    as the construct checks read the canon, else None."""
    from spec_text import canon_texts
    return files[path] if path in files else canon_texts().get(path)


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
@functools.lru_cache(maxsize=None)  # one entry to each table the script runs, each read from the canon beside it
def draft_decision_table(title, home="specs/methodology/working-files/design-plan-step.md", level=5):
    text = canon_texts()[home]
    headings = [h for h in reading.headings(text) if h.level == level and h.title == title]
    if len(headings) != 1:
        raise ValueError(f"{home} § {title}: expected one section")
    heading = headings[0]
    body = "\n".join(text.split("\n")[heading.line:heading.ends - 1])
    for _, kind, fields, tables, _ in constructs.declarations(body, {}):
        if kind == "Decision Table" and tables:
            values = {key: value for _, key, value in fields}
            conditions = [key.strip() for key in values["Conditions"].split(",")]
            table = tables[0]
            rows = [dict(zip(table["header"], cells)) for _, cells in table["rows"]]
            return values, rows, conditions
    raise ValueError(f"{home} § {title}: missing Decision Table")


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Fixture References in a Draft
@functools.lru_cache(maxsize=1)
def fixture_citation_policy():
    """Read the reference classification once from the canon that ships with the checker."""
    home = "specs/methodology/working-files/design-plan-step.md"
    title = "Fixture References in a Draft"
    try:
        values, rows, conditions = draft_decision_table(title)
    except ValueError as error:
        raise FixtureCitationTableError(str(error)) from error
    decisions = {}
    for location in ("fixture Snippet", "fixture index description", "elsewhere"):
        for matched in (False, True):
            facts = {"Reference location": location, "Matches the listed fixture?": matched}
            try:
                result = constructs.evaluate(values, rows, conditions, ["Resolve against the project?"], facts)
                answer = result["Resolve against the project?"]
                if answer not in ("true", "false"):
                    raise ValueError("expected a boolean outcome")
            except (KeyError, ValueError, constructs.Undecided, constructs.Overlapping) as error:
                raise FixtureCitationTableError(f"{home} § {title}: invalid decision for {facts}: {error}") from error
            decisions[location, matched] = answer == "false"
    return decisions


class CanonTableError(ValueError):
    """A table of the canon the script runs as it checks gives no decision the script can carry out."""


class FixtureCitationTableError(CanonTableError):
    """The canon supplies no usable decision for a draft reference."""


def valid_fixture_records(text):
    """Keep each parsed record whose own declaration and fenced body passed the fixture parser."""
    records, problems = fixtures_of(text)
    return [record for record in records if not any(record["line"] <= line <= record["body_lines"][1] + 1
                                                    for line, _ in problems)]


def fixture_examples(path, text, files, source, selected=None):
    """Yield the spans the canon classifies as test input, retaining per-citation decisions in a catalog row."""
    from spec_text import FIXTURES_INDEX
    decisions = fixture_citation_policy()
    lines = text.split("\n")
    if durable_kind(path) != FIXTURE:
        if decisions["elsewhere", False]:
            yield 0, len(lines), None
        return
    if path != f"{FIXTURES}/{FIXTURES_INDEX}":
        after = 0
        body = text if selected is None else files[path]
        for record in valid_fixture_records(body):
            first, end = record["body_lines"]
            if selected is not None:
                if record["key"] != selected:
                    continue
                # The Draft begins at this item, possibly after blank lines, rather than at the file heading.
                _, lead = snippet_lines(text)
                offset = record["line"] - 1 - lead
                first, end = first - offset, end - offset
            if decisions["elsewhere", False] and after < first:
                yield after, first, None
            if decisions["fixture Snippet", False]:
                yield first, end, None
            after = end
        if decisions["elsewhere", False] and after < len(lines):
            yield after, len(lines), None
        return

    for n, line in enumerate(lines):
        row = re.fullmatch(r"\s*\|\s*`([\w.-]+\.md)`\s*\|(.+?)\|\s*", line)
        if not row:
            if decisions["elsewhere", False]:
                yield n, n + 1, None
            continue
        labels = {held for _, held in reading.spans(row[2])
                  if (citation := reading.parse_citation(held)) and citation.lineage}
        if not labels:
            continue
        rel = f"{FIXTURES}/{row[1]}"
        body = files.get(rel)
        if body is None:
            fixture = source / rel
            body = read(fixture) if fixture.is_file() else ""
        quoted = {held for record in valid_fixture_records(body) for _, held in reading.spans(record["snippet"])}
        literals = {label for label in labels if decisions["fixture index description", label in quoted]}
        if literals:
            yield n, n + 1, literals


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def specimen_blocks(body):
    """A worked Markdown file owns its own heading tree inside its fence."""
    from spec_text import sections
    titles = list(sections(body).items())
    cases = [span for (intro, _), (title, span) in zip(titles, titles[1:])
             if intro.endswith(" § Example Introductions")
             and intro.rpartition(" § ")[0] == title.rpartition(" § ")[0]]
    return [block for block in reading.blocks(body) if block.closed and block.word == "markdown"
            and any(h < block.opens - 1 < end for h, end in cases)]


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def heading_findings(files, root):
    """-> a finding (rule, path, 1-based line, message) for each reference in the Markdown files given that names a file or
    a heading they do not hold, and for each keyed reference to a fixture file, or in one or in a worked example, that
    selects no part. A reference naming no file is read in the file it stands in, one in a worked example in the file the
    example depicts. A reference a fixture holds as test input is passed over."""
    out, headings = [], {}
    for path, text in files.items():
        if not path.endswith(".md"):
            continue
        examples = list(fixture_examples(path, text, files, root))
        specimens = specimen_blocks(text)
        for n, line in enumerate(text.split("\n")):
            for _, held in reading.spans(line):
                if any(start <= n < end and (literals is None or held in literals)
                       for start, end, literals in examples):
                    continue
                c = reading.parse_citation(held)
                if c is None or not c.lineage or (c.file and not c.file.endswith(".md")):
                    continue
                specimen = next((b for b in specimens if b.opens <= n < b.closes - 1), None)
                if specimen and not c.file:
                    cited, body = record_types.block_path(path, specimen.opens - 1), specimen.content
                else:
                    cited = (c.file or path).lstrip("/")
                    body = held_text(cited, files)
                if body is None:
                    out.append((DRAFT_RULE, path, n + 1, "a reference naming a file no file holds as its step leaves "
                                "them: " + held))
                    continue
                if body not in headings:
                    headings[body] = lineages(body)
                if c.path not in headings[body]:
                    out.append((DRAFT_RULE, path, n + 1, "a reference naming a heading %s does not hold as its step "
                                "leaves it: %s" % (cited, held)))
                elif c.selector and (specimen or durable_kind(path) == FIXTURE or durable_kind(cited) == FIXTURE):
                    record_types.record_citation(c.selector, cited, c.path, {**files, cited: body}, path, n + 1, out)
    return out


DRAFT_RULE = "working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft"


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def annotation_findings(code, files, keyed_sections=(), source_path=""):
    """Report missing files and headings cited in a code Draft, and unresolved canon-spec
    selectors in collections affected by this step or an earlier step."""
    out = []
    for n, line in enumerate(code.split("\n")):
        m = reading.ANNOTATION.match(line)
        if not m:
            continue
        path, _, target = (x.strip() for x in m.group(2).partition(" § "))
        target = re.sub(r"\s*\[[^\]]*\]$", "", target)
        body = held_text(path, files)
        if body is None:
            out.append((n, "names no file that exists: " + path))
        elif target and target not in lineages(body):
            out.append((n, "names no section that exists: " + m.group(2)))
        elif m.group(1) == "canon" and (path, target) in keyed_sections:
            citation = reading.parse_citation(m.group(2))
            if citation and citation.selector:
                found = []
                record_types.record_citation(citation.selector, path, target, files, source_path, n + 1, found)
                out.extend((n, message) for _, _, _, message in found)
    return out


def review_collections(path, body, section):
    """For each eligible section, retain its structure and the complete items in source order."""
    lines = body.split("\n")
    tables = record_types.basic_tables(body)
    result = {}
    for owner, (first, last) in sections(body).items():
        if section and section != owner:
            continue
        form = record_types.type_of(owner.split(" § ")[-1], path)
        items, hidden = {}, set()
        if form and form["identifying"]:
            columns = form["identifying"]
            n = next((i for i in range(first + 1, last) if lines[i] == "**Records:**"), None)
            if n is not None:
                n += 1
                while n < last:
                    if not lines[n].strip():
                        hidden.add(n)
                        n += 1
                        continue
                    if not lines[n].startswith("  - "):
                        break
                    item, end = record_types.read_item(lines, n, last)
                    if not item["fields"]:
                        break
                    fields = values_of(item)
                    key = tuple((k, record_types.value_of(fields[k])) for k in columns if k in fields)
                    if len(key) != len(columns) or any(not isinstance(v, str) for _, v in key) or key in items:
                        break
                    items[key] = snippet_lines("\n".join(lines[n:end]))[0]
                    hidden.update(range(n, end))
                    n = end
        for table in tables.get(owner, []):
            if not table["key"] or not set(table["key"]) <= set(table["header"]):
                continue
            prefix = table["name"] + "." if table["name"] else ""
            for line, cells in table["rows"]:
                if len(cells) != len(table["header"]):
                    continue
                key = tuple((prefix + k, cells[table["header"].index(k)].strip()) for k in table["key"])
                items[key] = [lines[line - 1]]
                hidden.add(line - 1)
        if items:
            structure = [lines[i] for i in range(first, last) if i not in hidden]
            result[owner] = snippet_lines("\n".join(structure))[0], items
    return result


def draft_targets(path, body, section):
    """Enumerate reference identities even when a structural Draft has no item selector."""
    return {(path, owner, tuple((tuple(column.split(".")), value) for column, value in key))
            for owner, (_, items) in review_collections(path, body, section).items()
            for key in items}


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Wider Draft Review
def unnecessary_draft(draft, before, after):
    """Compare with the input of this step without preventing validation of the projected files."""
    path, section = draft["path"], draft["lineage"]
    if path not in before or path not in after:
        return None
    if draft.get("selector"):
        if draft["operation"] != "replace":
            return None
        body = before[path]
        first, end, supplied, _ = keyed_edit(before, draft, sections(body)[section], record_types.basic_tables(body))
        if body.split("\n")[first:end] == supplied:
            return f"{draft['place']} replaces an unchanged item"
        return None
    old = review_collections(path, before[path], section)
    if not old:
        return None
    new = review_collections(path, after[path], section)
    values, rows, conditions = draft_decision_table("Wider Draft Review")
    reports = []
    for owner, (structure, source) in old.items():
        current, result = new.get(owner, (None, {}))
        unchanged = [", ".join(f"{c}: {v}" for c, v in key) for key in source if source[key] == result.get(key)]
        facts = {"Same owner?": owner in new,
                 "Same structure?": structure == current,
                 "Same surviving order?": [k for k in source if k in result] == [k for k in result if k in source],
                 "Repeats unchanged items?": bool(unchanged)}
        decision = constructs.evaluate(values, rows, conditions, ["Result"], facts)["Result"]
        if decision == "context":
            continue
        detail = ". Unchanged items: " + "; ".join(unchanged) if decision == "report place and keys" else ""
        reports.append(f"{owner} needs only keyed item Drafts{detail}")
    return draft["place"] + ": " + " / ".join(reports) if reports else None


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Application Migration
def prior_decisions(source):
    """Use the prior checker's defaults for a role first declared during application."""
    if isinstance(source, CommitTree):
        import ast
        path = source / ".ai/skills/lib/constructs.py"
        if path.is_file():
            for node in ast.parse(path.read_text(encoding="utf-8")).body:
                if (isinstance(node, ast.Assign) and len(node.targets) == 1
                        and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "INSTALLED"):
                    return ast.literal_eval(node.value)
    return constructs.INSTALLED


def decision_migration(before, files, checked):
    """Recheck previous targets with only the new answer spellings, never the new targets."""
    home = constructs.HOME
    prior = before.get(home, "")
    roles, errors = constructs.draft_conventions(files.get(home, ""))
    old, _ = constructs.draft_conventions(prior)
    if errors or not roles or roles == old:
        return []
    from spec_text import sections
    lines = prior.splitlines()
    for owner, (start, end) in sections(prior).items():
        for i in range(start + 1, min(len(lines), end)):
            if not lines[i].startswith("|"):
                continue
            cells = lines[i].split("|")
            role = constructs.field_role(home, owner, cells[1].strip())
            if role in roles and len(cells) in (7, 8):
                positive, negative = roles[role]
                cells[-4:-2] = [f" {negative} ", f' "{positive}", "{negative}" ']
                lines[i] = "|".join(cells)
    baseline = {p: before[p] for p in checked if p in before}
    baseline[home] = "\n".join(lines)
    return constructs.run_checks(baseline, definitions=definitions_in({**before, **baseline}),
                                 citations=True, draft=True, decisions=roles)[0]


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def draft_problems(design, text, root):
    """-> the problems of each step, read in the files its Drafts would leave. A step answers for each finding on a line
    of a Draft's Snippet, a file's, a section's or a keyed item's, and for each finding its change newly causes anywhere in those files, a
    surviving reference or annotation of a part or heading it removes among them. Of a code Draft, its annotations are
    read."""
    from spec_text import FIXTURES_INDEX, spec_texts
    # the files at the last commit while the design is applying, its writing among the files, and while a send-back's
    # or a design reassessment's changes are kept, as check_cited_headings reads a Draft's references then
    source = CommitTree(root) if (is_applying(text) or kept_changes(root, text)) and last_commit(root) else Path(root)
    stood = stood_steps(text, root, source)
    if not stood:
        return []
    checked = set(spec_texts(source))
    problems, definitions = [], {}
    keyed_sections = set()
    source_annotations = None
    code_drafts = {}
    found = None
    for s, before, files, drafts, outside in stood:
        name = s["name"]
        problems += list(outside.values())
        texts = [(d, w) for d, w in drafts if d["info"] == layout.MARKDOWN_INFO or d.get("selector")]
        problems += ["design plan step %s's Draft, line %d: it stands nowhere: %s" % (name, d["line"] + 1, w)
                     for d, w in texts if isinstance(w, str)]
        spans = [(d, w) for d, w in texts if isinstance(w, tuple)]
        for path in {d["path"] for d, _ in spans if not d.get("selector")}:
            if durable_kind(path) == FIXTURE and path != FIXTURES + "/" + FIXTURES_INDEX:
                for line, error in fixtures_of(files[path])[1]:
                    problems.append(f"design plan step {name}: {path}, line {line}: {error}")
        for draft, _ in spans:
            reason = unnecessary_draft(draft, before, files)
            if reason:
                problems.append(f"design plan step {name}'s Draft, line {draft['line'] + 1}: {reason}")
        # a new operative Markdown file a Draft creates is checked as the files it joins are
        checked |= {w[0] for _, w in spans if w[0].endswith(".md") and durable_kind(w[0]) == OPERATIVE
                    and not is_working_file(w[0])}
        keyed = [(d, w) for d, w in spans if d.get("selector")]
        proposed_code = [d for d, _ in drafts if d["info"] != layout.MARKDOWN_INFO and not d.get("selector")]
        prior_targets, projected_targets = set(), set()
        for draft, _ in spans:
            if draft.get("selector"):
                continue
            path, owner = draft["path"], draft["lineage"]
            prior_targets.update(draft_targets(path, before.get(path, ""), owner))
            projected_targets.update(draft_targets(path, files[path], owner))
        previous, _ = constructs.draft_conventions(before.get(constructs.HOME, ""))
        proposed, _ = constructs.draft_conventions(files.get(constructs.HOME, ""))
        changed = {d["path"] for d, _ in spans}
        removed_headings = {(path, heading) for path in changed
                            for heading in lineages(before.get(path, "")) - lineages(files.get(path, ""))}
        if keyed or prior_targets != projected_targets or previous != proposed or removed_headings:
            keyed_sections.update((d["path"], d["lineage"]) for d, _ in keyed)
            keyed_sections.update((path, owner) for path, owner, _ in prior_targets | projected_targets)
            removed = prior_targets - projected_targets
            removed.update((d["path"], d["lineage"], reading.parse_citation(d["place"]).part)
                           for d, _ in keyed if d["operation"] == "remove")
            if removed or removed_headings:
                if source_annotations is None:
                    from spec_checks import canon_spec_annotations
                    source_annotations = collections.defaultdict(list)
                    for _, path, line, content in canon_spec_annotations(source):
                        source_annotations[path].append((line, content))
                # Code Snippets describe proposed means. Only untouched sources and explicit
                # annotations from earlier steps can establish a surviving reference here.
                known = dict(source_annotations)
                known.update(code_drafts)
                for draft in proposed_code:
                    known.pop(draft["path"], None)
                for path, annotations in known.items():
                    for line, content in annotations:
                        match = reading.ANNOTATION.match(content)
                        citation = reading.parse_citation(match.group(2)) if match and match.group(1) == "canon" else None
                        if citation and (citation.file, citation.path, citation.part) in removed:
                            problems.append(f"design plan step {name}: {path}, line {line}: annotation cites a removed item: {match.group(2)}")
                        elif citation and (citation.file, citation.path) in removed_headings:
                            problems.append(f"design plan step {name}: {path}, line {line}: annotation cites a removed heading: {match.group(2)}")
        for draft in proposed_code:
            code_drafts[draft["path"]] = [(n, line) for n, line in enumerate(draft["text"].splitlines(), 1)
                                           if reading.ANNOTATION.match(line)]
        if spans:
            # the same checks read the files before the step and after it, a role the step first declares among them. A
            # step changing no decision convention is compared with the reading the step before it ended on
            if found is None or previous != proposed:
                installed = prior_decisions(source)
                coverage = {role: installed[role] for role in proposed if role in installed}
                coverage.update(previous)
                old, _, _ = constructs.run_checks({p: before[p] for p in checked if p in before},
                                                  definitions=definitions or definitions_in(before),
                                                  citations=True, draft=True, decisions=coverage)
                old += heading_findings(before, source)
            else:
                old = found
            if changed & {constructs.HOME, constructs.DIAGRAMS_HOME}:
                definitions = definitions_in(files)
            found, _, _ = constructs.run_checks({p: files[p] for p in checked if p in files}, definitions=definitions,
                                                citations=True, draft=True)
            found += heading_findings(files, source)

            def identity(finding, state, cache):
                rule, path, line, message = finding
                if path not in cache:
                    cache[path] = state.get(path, "").splitlines()
                lines = cache[path]
                source_line = lines[line - 1].strip() if line and 0 < line <= len(lines) else ""
                return rule, path, message, source_line
            old_lines, new_lines = {}, {}
            existing = collections.Counter(identity(f, before, old_lines) for f in old)
            migration = collections.Counter()
            if constructs.HOME in changed and not application_research_chosen(text)[0]:
                migration.update(identity(f, before, old_lines)
                                 for f in decision_migration(before, files, checked)
                                 if constructs.in_application_specs(f[1]) and f[1] not in changed)
                migration -= existing
            deferred = 0
            for finding in sorted(found, key=lambda f: (str(f[1]), f[2] or 0)):
                rule, path, line, message = finding
                held = [(d, first, lead) for d, (at, first, last, lead) in spans
                        if at == path and line is not None and first + 1 <= line <= last + 1]
                problems += ["design plan step %s's Draft, line %d: %s: %s" % (
                    name, d["line"] + 2 + lead + line - 1 - first, rule, message) for d, first, lead in held]
                if held:
                    continue
                signature = identity(finding, files, new_lines)
                if existing[signature]:
                    existing[signature] -= 1
                elif migration[signature]:
                    migration[signature] -= 1
                    deferred += 1
                else:
                    problems.append("design plan step %s: %s, line %s: %s: %s" % (name, path, line, rule, message))
            if deferred:
                print(f"{name} leaves {deferred} application findings for migration", file=sys.stderr)
        problems += ["design plan step %s's Draft, line %d: %s" % (name, d["line"] + 2 + n, msg)
                     for d in proposed_code
                     for n, msg in annotation_findings(d["text"], files, keyed_sections, d["path"])]
    return problems


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def declared_scopes():
    """-> the scopes a design may declare, each Scope the table of its home gives, in its order, read from the canon
    beside the script."""
    return [m.group(1) for row in canon_table(DECLARED_HOME, "Scope")[1] for m in [re.match(r"`([^`]+)`", row[0])] if m]


def scope_list(scopes):
    return ", ".join(scopes[:-1]) + " or " + scopes[-1] if len(scopes) > 1 else "".join(scopes) or "a scope the canon gives"


class UndeclaredScope(ValueError):
    """A design's Scope holds a value the table of its home does not give, so nothing can be worked out from it."""


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def design_scope_of(design_text):
    """-> the Scope a design's header declares, or None where it declares none; raises UndeclaredScope, naming the
    value, where it is no Scope a design may declare."""
    value = dict(opening_fields(header_text(design_text))).get(DESIGN_SCOPE, "").strip("`")
    if value and value not in declared_scopes():
        raise UndeclaredScope("a design's Scope is not %s: %s" % (scope_list(declared_scopes()), value))
    return value or None


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def within_bound(tree, path, scope):
    """Whether a path a design's step names lies within the bound of the design's Scope, read from the Scope alone: a
    file of the Scope, or one a scope above it names, an overview of `specs` for a design of either kind of specs;
    a file of `documentation` or `other`, or a file outside the scope, which any design may name; or code, whose
    annotation lines alone a design of another Scope may edit."""
    named = tree.scope_naming(path)
    if named is None:
        return True
    lies_in = tree.above(named)
    return scope in lies_in or named in tree.above(scope) or bool(set(lies_in) & set(ANY_DESIGN_NAMES + (CODE,)))


def is_working_file(path):
    return spec_text.is_working_file(path)


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def check_scope(design, root):
    """-> [(file name, problem)]: a design's Scope where its header gives none or none the canon declares, and each place
    its steps' What names that is a working file or lies outside the bound of that Scope."""
    if not registry(root)[0]:
        return [(REGISTRY, "no registered skills read, so a skill's files cannot be placed")]
    title, fields, _, text = read_design(design)
    tree, declared, value = scope_tree(root), declared_scopes(), dict(fields).get(DESIGN_SCOPE)
    if not value:
        return [(title, "no Scope field")]
    if value not in declared:
        return [(title, "Scope is not %s: %s" % (scope_list(declared), value))]
    problems = []
    for path in sorted(step_places(review_text(text))):
        if is_working_file(path):
            problems.append((title, "a step's What names a working file, which no design changes: " + path))
        elif not within_bound(tree, path, value):
            problems.append((title, "a step's What names a file of %s, outside the bound of a design whose Scope is %s: %s"
                             % (tree.scope_naming(path), value, path)))
    return problems


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation
def check_stack(folder):
    """-> (report lines, [(file name, problem)]) for the designs of the plans folders.

    Each name a design not yet finished holds in its Depends On Designs is read by read_name from the plans folders as
    they stand. The name of an unfinished design, one whose Status is no state among them, blocks the design naming it.
    The name of a finished or gone design leaves it waiting to be freed. A name a finished design holds is its history,
    and reads as nothing.

    The lines draw each Spawned By tree and the standalone designs, then list in turn: what to work next, a design
    waiting to be freed shown as one to free; each design whose Status is no state, kept out of what to work next; the
    blocked designs; and each finished design, for --archive-design to archive.

    The problems are: a field of a design's header its form does not take, named as check_form names it, since the
    workstack is drawn from the form's fields alone; an approved or applying design naming an unfinished design; and a
    loop in Depends On Designs or in Spawned By."""
    read = read_designs(folder)
    designs = {name: dict(fields) for name, fields, _, _ in read}
    # the header's fields are the ones a design document's table of parts gives
    out_of_form = {name: constructs.block_faults([k for k, _ in fields if k not in FIELDS], FIELDS, owner="its form")
                   for name, fields, _, _ in read}
    checked = {name: validation(text, fields)[0] for name, fields, _, text in read}
    # the kept observations of each design whose Triage is open, counted beside it
    open_kept = {name: sum(1 for r in observation_records(text) or [] if r.get("Triage", OPEN_TRIAGE) == OPEN_TRIAGE)
                 for name, _, _, text in read}
    status = lambda n: designs[n].get("Status", "")
    names = lambda n, key: named(designs[n].get(key, ""))
    readings = {n: [(d, read_name(designs, d)) for d in names(n, DEPENDS_ON)] if status(n) not in FINISHED else []
                for n in designs}
    blocked_by = lambda n: [d for d, r in readings[n] if r == UNFINISHED_NAME]
    # the finished or gone designs a design waits to be freed from, each with which of the two it is
    changed = lambda n: ["%s %s" % (d, r) for d, r in readings[n] if r != UNFINISHED_NAME]
    problems = []
    for n in designs:
        problems += [(n, "its header " + fault) for fault in out_of_form[n]]
        if status(n) in ("approved", "applying") and blocked_by(n):
            problems.append((n, "%s, but its Depends On Designs names %s, unfinished: no agent takes a blocked design past "
                                "its framing, so it goes back to in-progress as its builder next works it" % (status(n), "; ".join(blocked_by(n)))))

    def loops(edges):
        found, seen = [], set()
        for n in designs:
            path, cur = [n], edges(n)
            while cur:
                if cur[0] in path:
                    loop = path[path.index(cur[0]):] + [cur[0]]
                    if frozenset(loop) not in seen:
                        seen.add(frozenset(loop))
                        found.append((n, loop))
                    break
                path.append(cur[0])
                cur = edges(cur[0])
        return found

    def dep_cycles(n, path):
        if n in path:
            return path[path.index(n):] + [n]
        for d in blocked_by(n):
            hit = dep_cycles(d, path + [n])
            if hit:
                return hit
        return None
    reported = set()
    for n in designs:
        hit = dep_cycles(n, [])
        if hit and frozenset(hit) not in reported:
            reported.add(frozenset(hit))
            problems.append((n, "Depends On Designs runs in a cycle: " + " -> ".join(hit)))
    parent = lambda n: [p for p in names(n, "Spawned By")[:1] if p in designs]
    for n, loop in loops(parent):
        problems.append((n, "Spawned By runs in a loop: " + " -> ".join(loop)))

    waits_on = {n: set() for n in designs}
    for n in designs:
        for d in blocked_by(n):
            waits_on[d].add(n)

    def behind(n, seen):
        for w in waits_on[n] - seen:
            seen.add(w)
            behind(w, seen)
        return seen

    def label(n):
        notes = [status(n)]
        if blocked_by(n):
            notes.append("blocked by " + "; ".join(blocked_by(n)))
        if changed(n):
            notes.append("waiting to be freed of " + "; ".join(changed(n)))
        if status(n) in ("in-progress", "approved") and checked[n] != "none":
            notes.append("validated" if checked[n] == "validated" else "validation stale")
        if open_kept[n]:
            notes.append("%d open observation%s" % (open_kept[n], "" if open_kept[n] == 1 else "s"))
        return "%s [%s]" % (n, ", ".join(notes))

    children, drawn = {}, set()
    for n in designs:
        children.setdefault((parent(n) or [None])[0], []).append(n)
    lines = []

    def draw(n, depth, up):
        drawn.add(n)
        lines.append("%s%s%s" % ("  " * depth, label(n), ", blocks " + up if up and n in blocked_by(up) else ""))
        for child in sorted(children.get(n, [])):
            if child not in drawn:
                draw(child, depth + 1, n)
    roots = sorted(children.get(None, []))
    for n in roots:
        if n in children:
            lines.append("Workstack: " + n)
            draw(n, 1, None)
    if not lines:
        lines += ["Workstacks:", "  none"]
    standalone = [n for n in roots if n not in children]
    if standalone:
        lines.append("Standalone designs:")
        for n in standalone:
            draw(n, 1, None)
    # A Spawned By loop has no root. Keep its designs visible without inventing one.
    if len(drawn) < len(designs):
        lines.append("Designs with cyclic ancestry:")
        lines.extend("  " + label(n) for n in sorted(designs.keys() - drawn))

    def action(n):
        if changed(n):
            return "free"
        return {"not-started": "start", "in-progress": "design", "approved": "apply", "applying": "finish applying"}[status(n)]
    unfinished = [n for n in designs if status(n) in STATES and status(n) not in FINISHED]
    ready = [n for n in unfinished if not blocked_by(n)]
    ready.sort(key=lambda n: (-len(behind(n, set())), n))
    lines.append("Work next:")
    lines += ["  %s: %s, %d waiting on it" % (action(n), label(n), len(behind(n, set()))) for n in ready] or ["  none"]
    held = sorted(n for n in unfinished if blocked_by(n))
    # a design whose Status is no state is listed on its own, so no design waits on one nothing shows
    lines.append("Status no state, each one a design whose state the user names before any act on it:")
    lines += ["  %s: %s" % (n, ("`%s`" % status(n)) if status(n) else "no Status")
              for n in sorted(designs) if status_unread(status(n))] or ["  none"]
    lines.append("Blocked, worked no further than its agreed goals and frame:")
    lines += ["  %s: %s" % ("free" if changed(n) else "move back" if status(n) in ("approved", "applying") else "frame or wait",
                            label(n)) for n in held] or ["  none"]
    lines.append("Finished, each one a design to archive by --archive-design:")
    lines += ["  " + n for n in sorted(designs) if status(n) in FINISHED] or ["  none"]
    return lines, problems

# a cross-file reference is a span holding a Markdown file's path, then the headings of a section in it, each after a
# section sign. A span carrying no path is a same-file reference and is not checked here; the design skill's own file
# says how a proposal is verified. Its span opens with one backtick or more and closes on a run of as many, a run of
# another length inside it literal, as GitHub Flavored Markdown has a code span.
def cross_file_citations(text):
    """-> [(the offset of its span, the path it names, its heading path)] for each reference to a section of another
    Markdown file, the span and the reference's form each as the one reading reads them, a keyed part
    left off."""
    out = []
    for at, held in reading.spans(text):
        c = reading.parse_citation(held)
        if c is not None and c.lineage and c.file.endswith(".md"):
            out.append((at, c.file, c.path))
    return out


def folder_file(folder, target=""):
    """-> the file of a document laid out as a folder holding the section `target` names, else None."""
    files = sorted(p for p in folder.glob("*.md") if p.name != "index.md")
    return next((p for p in files if target and target in lineages(read(p))), None)


def resolve(path, root, target=""):
    """-> (Path, note). A proposal is prose, so it may name a file in shorthand.

    An exact path wins. Otherwise the path is treated as a suffix, which is how a
    proposal refers back to a file whose full path it gave earlier. A suffix
    matching more than one file is not resolved: in a project with several
    files of one name, a bare name names nothing in particular, and saying so
    is more useful than guessing which was meant. A suffix matching no file may
    name a document laid out as a folder, and resolves to the folder's file
    holding the section target names.
    """
    exact = root / path
    if exact.is_file():
        return exact, ""
    tail = "/" + path.lstrip("./")
    # a shorthand is resolved over the operative files, as the scripts' one listing gives them: the specifications' files
    # as the index walk finds them and each other operative Markdown file, never a fixture file, which may end in a
    # spec's path, and never a file outside the scope. Each is judged by its place within the root, so the root's own
    # place decides nothing, a copy of the project's files kept beneath its working files resolving as the project root does
    hits = sorted(p for p in md_files(root) if ("/" + p.relative_to(root).as_posix()).endswith(tail))
    if len(hits) == 1:
        return hits[0], ""
    if hits:
        names = ", ".join(h.relative_to(root).as_posix() for h in hits[:3])
        return None, "ambiguous shorthand, %d files match: %s" % (len(hits), names)
    # a folder's index file is never a document
    if path.endswith(".md") and PurePosixPath(path).name != "index.md":
        index, _ = resolve(path[:-3] + "/index.md", root)
        found = index is not None and folder_file(index.parent, target)
        if found:
            return found, ""
    return None, "no such file"


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back
def check_citations(proposal, root, kept=(), extra=""):
    """-> [(ok, path, target, note)] for each cross-file reference, in order, of the proposal and of extra, the file it
    names found and read by citation_file, or, for a reference a step's Draft makes, as draft_readings reads it."""
    text = read(Path(proposal)).replace("\r\n", "\n")
    if is_design(Path(proposal)):
        text = review_text(text)
    text += "\n" + extra
    head = CommitTree(root) if kept else None
    seen, results = set(), []
    readings = draft_readings(text, root, head) if is_design(Path(proposal)) else []
    # a record reference's [...] selector names a record; only its section resolves here. A reference is read once for
    # each place it stands in, a Draft's Place or its Snippet, or another part of the design
    for at, path, target in cross_file_citations(text):
        within = next((rd for rd in readings if rd["start"] <= at < rd["end"]), None)
        if within is not None and any(a <= at < b for a, b in within["skip"]):
            continue
        key = (path, target, id(within) if within is not None else None)
        if key in seen:
            continue
        seen.add(key)
        if within is not None:
            p = path.lstrip("/")
            if (p, target) == within["own"]:
                results.append((True, path, target, "the place its step's Draft creates"))
                continue
            if p in within["files"]:
                found = lineages(within["files"][p])
                if target not in found:
                    results.append((False, path, target, citation_miss(target, found)))
                    continue
                stands, _ = citation_file(path, root, target, head, kept)
                results.append((True, path, target, "" if stands is not None and target in lineages(read(stands)) else
                                "a heading the design's Drafts create" if stands is not None else
                                "a heading in a file the design's Drafts create"))
                continue
        target_file, note = citation_file(path, root, target, head, kept)
        if target_file is None:
            results.append((False, path, target, note))
            continue
        found = lineages(read(target_file))
        results.append((True, path, target, "") if target in found else
                       (False, path, target, citation_miss(target, found)))
    return results


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
def draft_readings(text, root, head=None):
    """-> a reading for each place a step's Draft refers from, {"start", "end", "files", "own", "skip"}, its offsets in
    the design's text: its Place, read in the files as the steps before it leave them, "own" the place its Draft
    creates where it stands and those files hold none, so the Place of a place the step creates resolves; and its
    Snippet, read in the
    files as its own step and the steps before it leave them, a fixture's Snippet a Draft of the fixture files holds
    skipped, its contents no references to resolve; the files those stood_steps gives."""
    starts = [0] + [i + 1 for i, c in enumerate(text) if c == "\n"] + [len(text) + 1]
    out = []
    for s, before, after, drafts, outside in stood_steps(text, root, head):
        for d, where in drafts + [(d, None) for d in s["drafts"] if id(d) in outside]:
            made = isinstance(where, tuple) and (d["path"] not in before or (
                d["lineage"] is not None and d["lineage"] not in lineages(before[d["path"]])))
            out.append({"start": starts[d["place_line"]], "end": starts[d["place_line"] + 1], "files": before,
                        "own": (d["path"], d["lineage"]) if made else None, "skip": []})
            if not d["lines"]:
                continue
            first = min(d["lines"])
            skip = []
            if d["info"] == layout.MARKDOWN_INFO:
                selected = None
                if isinstance(where, tuple) and d.get("selector") and d["lineage"] == "Test Fixtures":
                    selected = reading.parse_citation(d["place"]).part[0][1]
                source = head if head is not None else Path(root)
                for start, end, literals in fixture_examples(d["path"], d["text"], after, source, selected):
                    begin = starts[first + 1 + start]
                    finish = starts[first + 1 + end]
                    if literals is None:
                        skip.append((begin, finish))
                    else:
                        skip.extend((begin + at, begin + at + 1)
                                    for at, held in reading.spans(text[begin:finish]) if held in literals)
            out.append({"start": starts[first], "end": starts[max(d["lines"]) + 1], "files": after, "own": None,
                        "skip": skip})
    return out


def citation_file(path, root, target, head, kept):
    """-> (file, note): the file a reference names, found in the files as they stand; while a send-back's or a
    design reassessment's kept changes stand, head the last commit's tree and kept the paths they change, found in the files
    at the last commit, a file they moved or removed among them, and a working file, which no commit holds, alone found
    as it stands."""
    if head is None:
        return resolve(path, root, target)
    found, note = resolve(path, head, target)
    if found is not None or note != "no such file":
        return found, note
    here, _ = resolve(path, root, target)
    if here is not None and here.relative_to(root).as_posix() not in kept:
        return here, ""
    return None, "no such file at the last commit"

def citation_miss(target, found):
    """-> why a section is missing from a file's lineages: a wrong ancestor is a different fix from a wrong title, so
    say which."""
    leaf = target.split(" § ")[-1]
    near = [f for f in found if f.split(" § ")[-1] == leaf]
    return f"right title, wrong lineage: {near[0]}" if near else "no such heading"


def report(heading, problems):
    """Print a check's problems under its heading; -> its exit status."""
    print("== " + heading)
    for title, problem in problems:
        print("%s\n  %s" % (title, problem))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0


def design_file(value):
    design = Path(value)
    if not design.is_file():
        sys.stderr.write("no design document: %s\n" % value)
        return None
    return design


def named_places(text):
    """-> each place a step's What names, a Spec of Record address with a path to a file or a directory, written as the canon
    writes a reference."""
    return [p for p in cited_places(text) if "/" in p[0] or re.search(r"\.\w+$", p[0])]


def what_paths(text):
    """-> the path of each place a step's What names, as written: a directory it names as created under keeps the
    slash its path ends in, `./` naming the project's root."""
    out = []
    for raw in re.findall(r"`([^`]+)`", text or ""):
        path = re.split(r" § | \[", raw, maxsplit=1)[0].strip()
        path = path if path == "./" else path.lstrip("/")
        if "/" in path or re.search(r"\.\w+$", path):
            out.append(path)
    return out


def standing_places(text):
    """-> each standing place a step's What names, each directory it names as created under, a path ending in a
    slash, left out."""
    dirs = {d.rstrip("/") or "." for d in what_paths(text) if d.endswith("/")}
    return [p for p in named_places(text) if not (p[1] is None and p[2] is None and (p[0].strip("/") or ".") in dirs)]


def reaches(a, b):
    """Whether place a reaches place b, as a What reaches an Area: a is b, lies within it or holds it, a directory
    holding each file under it and a part a keyed instance holds lying within its section."""
    return (covers(a, b) or covers(b, a)
            or a[0].endswith("/") and b[0].startswith(a[0])
            or b[0].endswith("/") and a[0].startswith(b[0]))


def research_reports(design, text):
    """-> [(path, report)] of the handed-off judgments the design's log names, in its order, but those read_entries
    leaves out."""
    entries = log_entries(text)
    return [(rel_to(report_file(design, entries[i][0], entries[i][1]), repo_root()),
             load_report(design, entries[i][0], entries[i][1])) for i in read_entries(entries, steer_changes(text), design)]


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def lineage_problems(design, text, plan=None):
    """-> each break of the lineage from research to the steps, read against the Read Assessments of the reports of the
    handed-off judgments the design's log names, but those read_entries leaves out. None where the frame holds no
    Assessed Areas yet, its form reported apart.

    verdict_lineage holds a design that gives each goal its own verdict: one whose frame carries earlier research
    forward or whose Assessed Areas hold Assessments, one whose research holds Verdicts, and one not yet approved with
    a Read Assessment naming more than one goal, which must say what it found for each.

    Any other design breaks the lineage by:
    - a place a step's What names reaching no Assessed Area whose Impact holds `changes`;
    - past the proposal, such an Assessed Area no step's What reaches;
    - an Assessed Area whose Impact and Assessment are not those of the latest Read Assessment of its Area, an
      Assessment naming a report the review does not read reported once for the report;
    - an Area whose latest Read Assessment holds an Impact other than `none` and which is no Assessed Area, unless its
      Impact holds `changes` and it is named right after the bold lead-in of an item of the Out of Scope or of the
      Impact on the Application Specs, a section a canon design alone holds."""
    body = frame_parts(text).get(AREAS)
    if body is None or body.strip() == NOT_YET_STATED or records_read(body) is None:
        return []
    plan = plan or read_plan(text)
    root = repo_root()
    entries = log_entries(text)
    reports = research_reports(design, text)
    frozen = dict(read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    needs_attribution = not frozen and any(len(names_of_text(a.get("Goals"))) > 1 for _, rep in reports
                                          for a in rep["records"]["Read Assessments"])
    if (carried_forward(frame_parts(text)) is not None or any("Assessments" in values_of(it) for it in records_read(body))
            or needs_attribution
            or any("Verdicts" in a for _, rep in reports for a in rep["records"]["Read Assessments"])):
        return verdict_lineage(design, text, plan, reports)
    latest = {}
    for path, rep in reports:
        for ra in rep["records"].get("Read Assessments", []):
            place = place_of(ra.get("Area", ""))
            if place:
                latest[place_key(place)] = (path, sorted(names_of_text(ra.get("Impact", ""))), place)
    problems = []
    areas = [(place_of(a), a, impact, place_of(assessment)) for a, impact, assessment in plan["areas"]]
    changing = [p for p, _, impact, _ in areas if p and "changes" in impact]
    # a directory a step's What names is a place created under, holding no text to assess, so it reaches no Assessed
    # Area, is reported for none and answers for none
    whats = [(s["name"], standing_places(str(record_types.value_of(s["fields"]["What"]))))
             for s in plan["steps"] if "What" in s["fields"]]
    for step, places_ in whats:
        problems += ["design plan step %s's What names %s, which reaches no Assessed Area whose Impact holds changes"
                     % (step, cite(p)) for p in dict.fromkeys(places_) if not any(reaches(p, a) for a in changing)]
    named_anywhere = [p for _, ps in whats for p in ps]
    problems += ["assessed area %s holds changes, and no step's What reaches it" % cite(p)
                 for p in changing if review_stage(text) != "proposal" and not any(reaches(w, p) for w in named_anywhere)]
    read = {path for path, _ in reports}
    unread = collections.OrderedDict()
    for p, area, impact, assessment in areas:
        if not p:
            continue
        if assessment and assessment[0] not in read:
            unread.setdefault(assessment[0], []).append(area)
            continue
        found = latest.get(place_key(p))
        if found is None:
            problems.append("assessed area %s has no Read Assessment of its Area in the reports the validation review reads" % cite(p))
            continue
        if sorted(impact) != found[1]:
            problems.append("assessed area %s's Impact is %s, not %s, the Impact of the latest Read Assessment of its Area, in %s"
                            % (cite(p), ", ".join(impact) or "none", ", ".join(found[1]) or "none", found[0]))
        if assessment and assessment[0] != found[0]:
            problems.append("assessed area %s's Assessment is %s, not %s, the report holding the latest Read Assessment of its Area"
                            % (cite(p), assessment[0], found[0]))
    problems += ["%d assessed area%s rest%s on %s, a report the validation review does not read: no handed-off-judgment "
                 "entry of the design's current major version names it, its check was cut short, or its entry stands "
                 "after the last plan-approval entry with neither an entered entry nor a steer entry changing the goals "
                 "or a part of the frame after that"
                 % (len(a), "" if len(a) == 1 else "s", "s" if len(a) == 1 else "", path) for path, a in unread.items()]
    held = {place_key(p) for p, _, _, _ in areas if p}
    items = (section(text, "Out of Scope") or "") + "\n" + (section(text, IMPACT) or "")
    left_out = {place_key(p) for p in (place_of(m.group(1)) for m in LEAD_IN_PLACE.finditer(items)) if p}
    for key, (path, impact, place) in latest.items():
        if impact and impact != ["none"] and key not in held and not ("changes" in impact and key in left_out):
            problems.append("%s, assessed %s in %s, is neither an Assessed Area nor, its Impact holding changes, named right "
                            "after the bold lead-in of an item of the Out of Scope or of the Impact on the Application "
                            "Specs" % (cite(place), ", ".join(impact), path))
    return problems


def evidence_fingerprint(root, area, kept):
    """Hash the named section and its children, or the file when a verdict covers it all."""
    filename, lineage, selector = area
    if Path(filename).is_absolute() or ".." in Path(filename).parts:
        return None
    source = text_at(root, filename, kept)
    if source is None:
        return None
    lines = source.splitlines()
    if lineage:
        headings = sections(source)
        if lineage not in headings:
            return None
        lines = [lines[i] for i in sorted(whole_section(headings, lineage)) if i < len(lines)]
    return fingerprint(lines)


def directly_assigned(rep, area, goal):
    reading = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}
    if "Assignments" not in reading:
        # The previous form reserved Reads for the places the builder assigned.
        return any(covers(p, area) for p in place_list(reading.get(OWN_READING, "")))
    assignments = reading["Assignments"]
    for item in assignments if isinstance(assignments, list) else []:
        row = as_record(item)
        place = place_of(row.get("Place", ""))
        if place and covers(place, area) and goal in names_of_text(row.get("Goals")):
            return True
    return False


def search_reaches_area(search, area):
    return any(covers(area, hit) for hit in place_list(search.get("Places", "")))


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
COMPARISONS = "Change Comparisons"
INPUT_MARK = re.compile(r"^- Research inputs = ([0-9a-f]{64})$")
SAVED_RESEARCH = "research inputs"


def input_key(value):
    return fingerprint([json.dumps(value, sort_keys=True, ensure_ascii=False)])


def input_mark(rep):
    for line in part_texts(rep.get("text", "")).get(HAND_BACK, []):
        if match := INPUT_MARK.fullmatch(line.strip()):
            return match[1]


def input_folder(design):
    return design_folder(design) / "research" / "inputs"


def recovered(folder, key):
    """Neither the inspection cache nor an unverified blob establishes an earlier input."""
    if not isinstance(key, str) or not re.fullmatch("[0-9a-f]{64}", key):
        return None
    try:
        value = json.loads((folder / (key + ".json")).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return value if input_key(value) == key else None


def keep_input(folder, value):
    key = input_key(value)
    if recovered(folder, key) is None:
        save_attempt(folder / (key + ".json"), value)
    return key


def research_entry(rep):
    return rep["title"].get("Entry", ("",))[0].strip("`")


def research_request(search):
    return {k: v for k, v in search.items() if k not in ("Places", "_line", "For", "Search", "Goals")}


def research_requests(reports):
    requests = {}
    for path, rep in reports:
        for s in rep["records"]["Searches"]:
            if navigation(s) or logged_form(s):
                continue
            if unquoted(s.get("Kind", "")) == MEANING and not requested_window(s):
                continue
            request = research_request(s)
            requests[input_key(request)] = (request, s)
    return requests


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
def research_findings(design, text, root, entries, named=None):
    """Index current checks and the protected return of a review still being settled."""
    sources = {}
    for i in of_current_major(entries):
        kind, n, _ = entries[i]
        if not report_fields(log_type()[2].get(kind, ())):
            continue
        path = report_file(design, kind, n)
        if path.is_file():
            rel = rel_to(path, root)
            sources[rel] = kind, named[rel] if named is not None and rel in named else load_report(design, kind, n)
    kind = "post-apply-review" if over_applied(entries) else "adversarial-review"
    number = next_count(text, kind)
    path = report_file(design, kind, number)
    if path.is_file():
        report = read_report(read(path))
        version = report_version(report)
        if (version and version[0] == current_major(entries)
                and research_entry(report) == "%s-%d" % (kind, number)
                and report["title"].get("Design", ("",))[0] == design.stem
                and HAND_BACK in part_texts(report["text"]) and not cold_parts_problems(report, kind)):
            sources[rel_to(path, root)] = kind, report
    return {(path, row["Finding"]): row
            for path, (kind, report) in sources.items()
            for row in report["records"]["Findings"] if row.get("Finding") and
            (row.get("Verdict") == "design flaw" or kind in REVIEWS and row.get("Verdict") in MARKS)}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def research_design_text(text):
    """Keep the author's decisions wherever they stand. Recording research must not change its own inputs."""
    lines = text.split("\n")
    headings = list(reading.headings(text))
    header_end = next((h.line - 1 for h in headings if h.level == 2), len(lines))
    for heading in reversed(headings):
        end = heading.subtree_ends - 1
        if tuple(heading.lineage) == (LOG,):
            del lines[heading.line - 1:end]
        elif tuple(heading.lineage) == ("The Design Frame", AREAS):
            before, after = beside_records(lines[heading.line:end])
            lines[heading.line:end] = [""] + before + after
    lines[:header_end] = [line for line in lines[:header_end]
                          if not line.startswith(("**Version:**", "**Validated:**", "**Status:**"))]
    return "\n".join(lines)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def research_inputs(design, text, reports, ctx):
    """One inventory and set of file bodies shared by all the questions in this reading.

    Identify a search by the request, independently of the share giving it a name.
    An additional route in a later share does not alter the original request.
    """
    import search as searching
    root, kept = ctx["root"], ctx.get("kept_paths", ())
    include = sweep_includes(root, text)
    files, blobs, searches = {}, {}, {}
    targets = {(CURRENT_FILES, None), (CURRENT_FIXTURES, None)}
    working = set()
    for key, (request, s) in research_requests(reports).items():
        target, commit, paths = search_target(s)
        if target == WORKING_FILES_TARGET:
            working.update(paths)
        else:
            targets.add((target, commit))
        places, nothing, why, _ = run_search(s, ctx)
        if why or nothing or places is None:
            raise ValueError("unavailable research search " + s["Search"] + ": " + str(why or nothing))
        searches[key] = {"request": request, "places": [cite(p) for p in places]}
    trees = {}

    def add(target, path, body):
        if body is None:
            raise ValueError("missing current input " + path)
        key = input_key(body)
        files.setdefault(target, {})[path] = key
        blobs[key] = body

    for target, commit in sorted(targets, key=str):
        revision = commit or ("HEAD" if kept or target in (COMMITTED_FILES, COMMITTED_FIXTURES) else None)
        tree = root
        if revision:
            if revision not in trees:
                trees[revision] = CommitTree(root, revision)
            tree = trees[revision]
        kind = FIXTURE if target in (CURRENT_FIXTURES, COMMITTED_FIXTURES) else OPERATIVE
        label = target + ("@" + (commit or "HEAD") if target in (COMMITTED_FILES, COMMITTED_FIXTURES) else "")
        files[label] = {}
        for path in searching.listed(tree, root, kind):
            if include(path):
                body = text_at(tree, path, ())
                # a file standing there that cannot be read as text is no input: nothing can judge it
                if body is None and tree is root and (Path(root) / path).is_file():
                    continue
                add(label, path, body)
    active = rel_to(design, root)

    def local_body(path, kept_paths):
        return research_design_text(text) if path == active else text_at(root, path, kept_paths)

    for path in sorted(working):
        if Path(path).is_absolute() or ".." in Path(path).parts or not path:
            raise ValueError("invalid working input " + path)
        add(WORKING_FILES_TARGET, path, local_body(path, ()))
    # Explicit supporting passages can be outside the ordinary inventory.
    known = {p for name in (CURRENT_FILES, CURRENT_FIXTURES, WORKING_FILES_TARGET) for p in files.get(name, {})}
    for _, rep in reports:
        for assessment in rep["records"]["Read Assessments"]:
            places = place_list(assessment.get("Area"))
            for verdict in assessment_verdicts(assessment):
                places.extend(place_list(verdict.get("Context")))
            for path, _, _ in places:
                if path in known or Path(path).is_absolute() or ".." in Path(path).parts:
                    continue
                body = local_body(path, kept)
                if body is not None:
                    add("support", path, body)
                    known.add(path)
    frame = frame_parts(text)
    perspectives = {path + ", " + key: finding for (path, key), finding in
                    research_findings(design, text, root, log_entries(text)).items()}
    basis = {"goals": section(text, "Design Goals"), "scope": frame.get("Scope"), "findings": perspectives,
             "bound": sweep_bound(text), "links": carried_forward(frame),
             "steers": section(text, "Steering Decisions"), "files": files, "searches": searches}
    return basis, blobs


def prior_scope(basis, other):
    """Use exactly the earlier requests. Each new search supplies its own coverage duties."""
    files = {name: basis["files"].get(name, {}) for name in other["files"]}
    for name in ("support", WORKING_FILES_TARGET):
        if name in files:
            files[name] = {p: files[name].get(p) for p in other["files"][name]}
    return dict(basis, files=files, searches={k: basis["searches"].get(k) for k in other["searches"]})


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Search Facts
def search_facts_hold(answer, basis):
    """Verify the answer's own observations, even when the saved and current requests are identical."""
    searches = {row["Search"]: row for row in answer.rep["records"]["Searches"]}
    try:
        _, facts = answer_inputs(answer.verdict, searches)
    except ValueError:
        return False
    for name, operation, expected in facts:
        if not name:
            return False
        request = research_request(searches[name])
        observation = basis["searches"].get(input_key(request))
        if not observation or "places" not in observation:
            return False
        start = (requested_window(searches[name]) or (1,))[0]
        observed = search_fact(operation, [place_of(p) for p in observation["places"]], start)
        if observed is None or observed != expected:
            return False
    return True


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Search Facts
def only_route_changed(answer, before, after):
    """Prove independence of the changed routes from the text and the observations used."""
    return (dict(before, searches={}) == dict(after, searches={})
            and search_facts_hold(answer, before) and search_facts_hold(answer, after))


def changes_in_inputs(before, after, read_blob):
    """Collect the complete edits once per pair of states, including removals and new files."""
    import difflib
    changes = []
    for target in sorted(set(before["files"]) | set(after["files"])):
        a, b = before["files"].get(target, {}), after["files"].get(target, {})
        for path in sorted(set(a) | set(b)):
            if a.get(path) == b.get(path):
                continue
            old = read_blob(a[path]) if path in a else ""
            new = read_blob(b[path]) if path in b else ""
            diff = difflib.unified_diff((old or "").splitlines(), (new or "").splitlines(), path, path,
                                        n=6, lineterm="")
            changes.append({"target": target, "path": path, "before": a.get(path), "after": b.get(path),
                            "edits": list(diff), "available": old is not None and new is not None})
    for field in sorted((before.keys() | after.keys()) - {"files"}):
        if before.get(field) != after.get(field):
            changes.append({"field": field, "before": before.get(field), "after": after.get(field)})
    return changes


# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict
@dataclass
class ResearchAnswer:
    area: tuple
    goal: str
    path: str
    rep: dict
    verdict: dict
    basis: str
    reference: str = ""
    comparison: str = ""
    proof: tuple = ()

    def source(self):
        parts = [research_entry(self.rep), cite(self.area).strip("`"), self.verdict["Goal"]]
        return ", ".join(parts + [x for x in (self.reference, self.comparison) if x])

    def identity(self):
        return self.goal, self.source()


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Interrupted Question
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@dataclass
class ReadingDue:
    source: str
    goal: str
    area: tuple
    cause: str
    basis: str
    questions: dict
    answers: dict
    proof: tuple
    loss: bool = False
    origin: str = ""

    def key(self):
        return (self.goal, self.source, self.origin) if self.source == "none" else (self.goal, self.source)

    def missing(self):
        return self.questions.keys() - self.answers.keys()

    def interrupted(self):
        return {ref: {"claim": q["Claim"], "place": q["Place"],
                      "return": research_entry(self.answers[ref].rep) if ref in self.answers else None}
                for ref, q in self.questions.items() if self.source != "none" or ref not in self.answers}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
class ResearchHistory:
    """Replay the immutable reports. Pending replacements hide only their own source."""

    def __init__(self, plan):
        self.plan = plan
        self.answers = {}
        self.open = {}
        self.discovery = {}
        self.errors = []
        self.reports = []
        self.events = {}
        self.checked = {}
        self.routes = {}

    def goal_at_reading(self, rep, spelling):
        identity = resolve_report_name(self.plan, "goal", spelling, report_version(rep))
        return identity[1] if identity else None

    def begin_discovery(self, goal, basis, area):
        if not any(g == goal for g, _ in self.discovery):
            self.discovery[goal, ""] = basis, area, (basis,) if basis else ()

    def effective(self):
        for key, answer in self.answers.items():
            if key not in self.open:
                yield answer

    def finish(self, task):
        key = task.key()
        if task.source == "none":
            for ref, answer in task.answers.items():
                self.answers[answer.identity()] = answer
        if task.missing():
            self.open[key] = task
            return
        self.open.pop(key, None)
        if task.source != "none":
            self.answers.pop(key, None)
            for answer in task.answers.values():
                self.answers[answer.identity()] = answer

    def compare(self, rep, record, basis, assignment):
        if not assignment or any(record[k] != assignment[k] for k in ("Comparison", "Source", "Goal", "Area", "Change")):
            raise ValueError("unassigned or obsolete comparison, source or change")
        # Authenticate the literal spelling before resolving it in the version the reader saw.
        goal = self.goal_at_reading(rep, record["Goal"])
        if not goal:
            return
        source, origin = record["Source"], assignment.get("origin", "")
        discovery = source == "none"
        key = (goal, source, origin) if discovery else (goal, source)
        original = self.answers.get(key)
        result, area = record["Result"], place_of(record["Area"])
        cause = research_entry(rep) + ", " + record["Comparison"]
        if not discovery and (not original or area != original.area):
            raise ValueError("comparison has no active original")
        allowed = ("first reading", "no reading") if discovery else ("stands", "reread", "no reading")
        lost = bool(assignment.get("lost"))
        if lost and (result == "stands" or not assignment["interrupted"] and result != "no reading"):
            raise ValueError("lost grounds require a direct reading or a justified retirement")
        if result not in allowed or not record.get("Reason") or record["Reason"] == "none":
            raise ValueError("wrong comparison result or missing grounds")
        questions = record.get("Questions", [])
        if bool(questions) != (result in ("reread", "first reading")):
            raise ValueError("questions required exactly for first reading or reread")
        expected = {}
        for q in questions:
            name, place = q["Question"], place_of(q["Place"])
            ref = cause + ", " + name
            if not place or not name or "," in name or ref in expected or not q["Claim"]:
                raise ValueError("invalid or duplicate reading " + ref)
            if not discovery and not covers(area, place):
                raise ValueError("replacement outside its assigned area " + ref)
            expected[ref] = q
        prior = self.open.get(key)
        earlier = prior.interrupted() if prior else {}
        if assignment.get("interrupted", {}) != earlier:
            raise ValueError("interrupted assignment has changed")
        proof = original.proof if original else self.discovery.get((goal, origin), (None, None, ()))[2]
        if prior:
            proof += prior.proof
        if lost or discovery and assignment.get("missing"):
            proof = ()
        proof = tuple(dict.fromkeys((*proof, basis)))
        task = ReadingDue(source, goal, area, cause, basis, expected, {}, proof, origin=origin)
        seen = set()
        for disposition in record.get("Interrupted Questions", []):
            old = disposition["Earlier"]
            current = names_of_text(disposition["Current"])
            if old not in earlier or old in seen or not disposition["Reason"] or not current:
                raise ValueError("missing, foreign or repeated interruption " + old)
            seen.add(old)
            if current == ["none"]:
                current = []
            refs = [cause + ", " + name for name in current]
            if len(set(refs)) != len(refs) or not set(refs) <= expected.keys():
                raise ValueError("unknown current reading for " + old)
            retained = disposition["Retained"]
            if retained == "none":
                continue
            entry, _, name = retained.rpartition(", ")
            ref = cause + ", " + name
            answer = prior.answers.get(old)
            if (not answer or research_entry(answer.rep) != entry or ref not in refs or ref in task.answers
                    or lost or prior.loss or old in assignment.get("unverified", ())
                    or not covers(answer.area, place_of(expected[ref]["Place"]))):
                raise ValueError("no verified return to retain for " + old)
            task.answers[ref] = ResearchAnswer(answer.area, goal, answer.path, answer.rep, answer.verdict,
                                               basis, ref, cause, tuple(dict.fromkeys((*answer.proof, *proof))))
        if seen != earlier.keys():
            raise ValueError("missing interrupted questions " + str(sorted(earlier.keys() - seen)))
        if lost and expected:
            # Each current question now has its own direct key. The disposition
            # supplied the correspondence, never evidence for a verdict.
            task.questions = {"loss-" + input_key([assignment["Comparison"], ref, basis]): q
                              for ref, q in expected.items()}
            task.loss = True
        self.open.pop(key, None)
        if discovery:
            self.discovery[goal, origin] = basis, area, proof
            self.checked[goal, origin] = basis, area
        if result == "stands":
            del self.answers[key]
            original.comparison, original.basis, original.proof = cause, basis, proof
            self.answers[original.identity()] = original
        elif result == "no reading":
            self.answers.pop(key, None)
        else:
            self.finish(task)

    def accept(self, answer, refs, cause, checked_inputs=None):
        if not refs or len(set(refs)) != len(refs):
            raise ValueError("missing or duplicate answer reference")
        tasks = [t for t in self.open.values() if t.goal == answer.goal and set(refs) <= t.questions.keys()]
        if len(tasks) != 1:
            raise ValueError("obsolete, repeated or unassigned answer " + ", ".join(refs))
        task = tasks[0]
        if task.loss and refs != [cause]:
            raise ValueError("each lost question needs its direct reading")
        expected = "" if task.source == "none" else task.cause
        if (cause != expected or task.goal != answer.goal or
                task.basis != answer.basis and (checked_inputs or {}).get(task.cause) != task.basis):
            raise ValueError("wrong cause, goal or inputs for " + refs[0])
        if task.source != "none" and answer.area != task.area:
            raise ValueError("wrong replacement area for " + refs[0])
        for ref in refs:
            place = place_of(task.questions[ref]["Place"])
            if ref in task.answers or not covers(answer.area, place):
                raise ValueError("duplicate answer or wrong place for " + ref)
            task.answers[ref] = ResearchAnswer(answer.area, answer.goal, answer.path, answer.rep, answer.verdict,
                                               answer.basis, ref, "", tuple(dict.fromkeys((*task.proof, answer.basis))))
        self.finish(task)

    def direct(self, answer, cause, assignment):
        if not assignment:
            existing = [t for t in self.open.values()
                        if t.loss and t.goal == answer.goal and cause in t.missing() and t.area == answer.area]
            if len(existing) != 1 or existing[0].basis != answer.basis:
                raise ValueError("unverified loss or obsolete assignment " + cause)
            existing[0].cause = cause
            self.accept(answer, [cause], cause)
            return
        if cause not in assignment.get("direct", {}):
            raise ValueError("unverified loss or wrong direct assignment " + cause)
        issued = assignment["Goal"]
        if issued != answer.verdict["Goal"] or self.goal_at_reading(answer.rep, issued) != answer.goal:
            raise ValueError("wrong goal for direct assignment " + cause)
        key = answer.goal, assignment["Source"]
        if key not in self.answers or self.answers[key].area != answer.area:
            raise ValueError("no active source for " + cause)
        prior = self.open.get(key)
        if not prior or not prior.loss or prior.basis != answer.basis:
            if assignment["interrupted"] != (prior.interrupted() if prior else {}):
                raise ValueError("unverified interrupted loss")
            self.open[key] = ReadingDue(key[1], key[0], answer.area, "", answer.basis,
                                        assignment["direct"], {}, (answer.basis,), True)
        task = self.open[key]
        task.cause = cause
        self.accept(answer, [cause], cause)

    def append(self, path, rep, seal):
        basis = seal.get("basis", "")
        self.reports.append((path, rep))
        assigned = seal.get("assignments", {})
        for record in rep["records"].get(COMPARISONS, []):
            try:
                self.compare(rep, record, basis, assigned.get(record["Comparison"]))
            except (KeyError, TypeError, ValueError) as exc:
                self.errors.append("%s for %s in %s: %s" % (record.get("Area"), record.get("Goal"), path, exc))
        # a verdict whose take-up kept no evidence of its Area is no answer: kept_verdicts passes it over
        for area, v in kept_verdicts(rep):
            resolved = resolve_report_name(self.plan, "goal", v.get("Goal"), report_version(rep))
            if not area or not resolved or not resolved[1]:
                continue
            goal = resolved[1]
            answer = ResearchAnswer(area, goal, path, rep, v, basis, proof=(basis,) if basis else ())
            cause = v.get(ASSESSED_AGAIN_FOR, "").strip("`")
            try:
                if cause.startswith("loss-"):
                    if "Answers" in v:
                        raise ValueError("loss needs a direct reading")
                    self.direct(answer, cause, assigned.get(cause))
                elif "Answers" in v:
                    self.accept(answer, names_of_text(v["Answers"]), cause, seal.get("checked"))
                elif ", " in cause and cause.startswith(JUDGMENT):
                    raise ValueError("a comparison requires its assigned answer references")
                else:
                    previous = [k for k, a in self.answers.items() if a.area == area and a.goal == goal]
                    if basis and (len(previous) > 1 or any(k in self.open for k in previous)):
                        raise ValueError("identify the affected question by its comparison")
                    for k in previous:
                        del self.answers[k]
                    self.answers[answer.identity()] = answer
                if basis:
                    self.begin_discovery(goal, basis, area)
            except (KeyError, TypeError, ValueError) as exc:
                self.errors.append("%s for %s in %s: %s" % (cite(area), goal, path, exc))
        if basis:
            for search in rep["records"]["Searches"]:
                for goal in names_of_text(search.get("Goals", "")):
                    if current := self.goal_at_reading(rep, goal):
                        self.begin_discovery(current, basis, None)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def replay_research(plan, reports, folder, history=None):
    history = history or ResearchHistory(plan)
    for path, rep in reports:
        mark = input_mark(rep)
        if mark and cold_parts_problems(rep, JUDGMENT):
            history.errors.append("changed protected hand-back for " + path)
            continue
        seal = recovered(folder, mark) if mark else {}
        if mark and (not seal or seal.get("report") != input_key(cleared_report(rep["text"], JUDGMENT))):
            history.errors.append("missing or changed protected research inputs for " + path)
            continue
        if mark:
            history.events[path] = mark
        history.append(path, rep, seal)
    return history


def research_context(design, text, root):
    kept = [] if over_applied(log_entries(text)) else kept_changes(root, text)
    return {"root": root, "kept_paths": kept, "kept": bool(kept), "design_rel": rel_to(design, root)}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § Coverage of Research's Matches
class ResearchWork:
    """One requested state, used for inspection, take-up, frame derivation and approval."""

    def __init__(self, design, history, basis, blobs, ctx, frozen=False):
        self.history, self.basis, self.blobs = history, basis, blobs
        self.folder = input_folder(design)
        self.frozen = frozen
        self.tasks, self.changes, self.readings = {}, {}, {}
        self.gaps = list(history.errors)
        self.unavailable = set()
        self.saved = {}
        for answer in history.answers.values():
            if not answer.basis:
                carried = history.routes.get(answer.identity())
                if not carried and not modern_research(answer.rep):
                    continue
                why = check_answer(answer.rep, answer.area, answer.verdict, ctx, frozen)
                if not why:
                    routes = carried or [(history.reports, answer.verdict["Goal"])]
                    if any(discovery_routes(group, answer.area, name, ctx, frozen) for group, name in routes):
                        continue
                history.begin_discovery(answer.goal, "", answer.area)
            self.consider(answer.goal, answer.area, answer.source(), answer.basis, answer.proof, answer)
        for (goal, origin), (key, area, proof) in history.discovery.items():
            self.consider(goal, area, "none", key, proof, None, origin)

    def recover(self, key):
        if key not in self.saved:
            self.saved[key] = self.blobs.get(key)
            if self.saved[key] is None:
                self.saved[key] = recovered(self.folder, key)
        return self.saved[key]

    def missing(self, proof, answer=None):
        # The inventory supports discovery. An individual answer rests on its own area,
        # its stated context and the search observations protected in each state.
        required = None
        if answer:
            required = {answer.area[0]} | {p[0] for p in place_list(answer.verdict.get("Context", ""))}

        missing = set()
        if answer and answer.basis:
            original = self.recover(answer.basis)
            if original and not search_facts_hold(answer, original):
                missing.add("unverified search evidence")
        for key in proof:
            state = self.recover(key)
            if not state:
                missing.add(key)
                continue
            for files in state["files"].values():
                for path, digest in files.items():
                    if required is not None and path not in required:
                        continue
                    if self.recover(digest) is None:
                        missing.add(digest)
        return sorted(missing)

    def covers_match(self, goal, place, search):
        """A discovery answers only matches inside its area and the exact request it read."""
        request = input_key(research_request(search))
        for (g, origin), (key, area) in self.history.checked.items():
            if g != goal or not covers(area, place) or (goal, "none", origin) in self.history.open:
                continue
            state = self.recover(key)
            if not state:
                continue
            row = state["searches"].get(request)
            if row and row == self.basis["searches"].get(request) and cite(place) in row["places"]:
                return True
        return False

    def consider(self, goal, area, source, key, proof, answer, origin=""):
        task = self.history.open.get((goal, source) if answer else (goal, source, origin))
        before = self.recover(key)
        changed = before is None or before != prior_scope(self.basis, before)
        missing = self.missing(proof, answer) if key else ["legacy evidence"]
        if (answer and before and not missing and not task and changed
                and only_route_changed(answer, before, prior_scope(self.basis, before))):
            return
        unverified = []
        if task:
            previous = self.recover(task.basis)
            missing = self.missing(task.proof, answer)
            unverified = sorted(ref for ref, part in task.answers.items() if self.missing(part.proof, part))
            if previous and not missing and not unverified and prior_scope(self.basis, previous) == previous:
                for ref in sorted(task.missing()):
                    self.readings[ref] = dict(task.questions[ref], Goal=goal, Source=source,
                                              Cause=ref if task.loss else task.cause if source != "none" else None)
                    self.gaps.append("missing answer for %s at %s: %s" % (goal, task.questions[ref]["Place"], ref))
                return
        elif not changed and not missing:
            return
        if answer:
            self.unavailable.add(answer.identity())
        if self.frozen:
            self.gaps.append("missing or changed saved proof for %s, %s" % (goal, source))
            return
        if area is None:
            path = next((p for files in self.basis["files"].values() for p in sorted(files)), None)
            if not path:
                self.gaps.append("no authorized discovery area for " + goal)
                return
            area = path, None, None
        interrupted = task.interrupted() if task else {}
        after = prior_scope(self.basis, before) if before else self.basis
        change = input_key([key, after, task.basis if task else None, task.cause if task else None,
                            interrupted, missing] + ([unverified] if unverified else []))
        if change not in self.changes:
            edits = changes_in_inputs(before, after, self.recover) if before else []
            if task and (unfinished := self.recover(task.basis)):
                edits += [{"since": task.cause, "changes": changes_in_inputs(
                    unfinished, prior_scope(self.basis, unfinished), self.recover)}]
            self.changes[change] = {"edits": edits, "unrecoverable": missing, "targets": list(after["files"])}
        identity = [goal, cite(area), source, change]
        if origin:
            identity.append(origin)
        if answer:
            identity += [answer.path, report_version(answer.rep), answer.verdict]
        name = "compare-" + input_key(identity)
        record = {"Comparison": name, "Change": change, "Area": cite(area), "Goal": goal,
                  "Source": source, "interrupted": interrupted, "prior": key, "missing": missing}
        if unverified:
            record["unverified"] = unverified
        if origin:
            record["origin"] = origin
        if missing and answer:
            # Loss cannot establish that a question is still needed. Require an accounting
            # of every interrupted reference, and forbid credit for the earlier proof.
            record["lost"] = True
            if not interrupted:
                loss = "loss-" + input_key([identity, source])
                question = {"Place": cite(area), "Claim": answer.verdict["Reason"], "Earlier": source}
                self.tasks[loss] = dict(record, direct={loss: question})
        self.tasks[name] = record
        self.gaps.append("%s due for %s at %s: %s" % (
            "fresh reading after loss" if record.get("lost") else "discovery" if not answer else "comparison",
            goal, cite(area), source))

    def holds(self, place):
        path, lineage, selector = place
        for files in self.basis["files"].values():
            if path not in files:
                continue
            text = self.recover(files[path])
            if text is not None and (not lineage or lineage in spec_text.lineages(text)):
                if not selector or holds_part(text, lineage, selector):
                    return True
        return False

    def assign(self, path, rep):
        """Check only what this share returns. Other shares remain explicitly outstanding."""
        assignments = {}
        for row in rep["records"][COMPARISONS]:
            name = row.get("Comparison")
            if name not in self.tasks or name in assignments or "direct" in self.tasks[name]:
                raise ValueError("unassigned, stale or duplicate comparison " + str(name))
            assignment = self.tasks[name]
            # A historical area identifies the assigned source. Only the places of
            # questions that still need answers must stand in the requested state.
            for question in row.get("Questions", []):
                place = place_of(question["Place"])
                if not place or not self.holds(place):
                    raise ValueError("question has no current place " + question["Place"])
            assignments[name] = assignment
        for a in rep["records"]["Read Assessments"]:
            for v in assessment_verdicts(a):
                cause = v.get(ASSESSED_AGAIN_FOR, "").strip("`")
                if cause in self.tasks and cause.startswith("loss-"):
                    if self.tasks[cause]["Comparison"] in assignments or not self.holds(place_of(a["Area"])):
                        raise ValueError("conflicting or unavailable direct reading " + cause)
                    assignments[cause] = self.tasks[cause]
                elif cause.startswith("loss-") and cause not in self.readings:
                    raise ValueError("unverified loss or obsolete key " + cause)
                if "Answers" in v:
                    for ref in names_of_text(v["Answers"]):
                        if ref not in self.readings:
                            raise ValueError("unassigned, duplicate or obsolete answer " + ref)
        seal = {"basis": input_key(self.basis), "report": input_key(cleared_report(rep["text"], JUDGMENT)),
                "checked": {t.cause: t.basis for t in self.history.open.values() if t.missing() <= self.readings.keys()},
                "assignments": assignments}
        self.history.append(path, rep, seal)
        if self.history.errors:
            raise ValueError("\n".join(self.history.errors))
        return seal

    def handoff(self, goal, area):
        """Lay out the assignment, exact references and shared change for this place and goal."""
        comparisons, readings = {}, {}
        for name, row in sorted(self.tasks.items()):
            if row["Goal"] != goal or place_of(row["Area"]) != area:
                continue
            if "direct" in row:
                readings.update(row["direct"])
                continue
            comparison = {k: row[k] for k in ("Comparison", "Goal", "Area", "Source", "Change")}
            comparison["Interrupted Questions"] = [{"Earlier": key, **earlier}
                                                   for key, earlier in sorted(row["interrupted"].items())]
            comparisons[name] = comparison
        readings.update({ref: row for ref, row in sorted(self.readings.items())
                         if row["Goal"] == goal and place_of(row["Place"]) == area})
        assignment = {"Place": cite(area), "Goals": [goal]}
        if comparisons and not readings:
            assignment["Comparison Only"] = [goal]
        return {"Assignments": [assignment], COMPARISONS: list(comparisons.values()), "readings": readings,
                "changes": {row["Change"]: self.changes[row["Change"]] for row in comparisons.values()}}

    def view(self):
        return {"assignments": self.tasks, "changes": self.changes, "readings": self.readings,
                "inventory": self.basis["files"], "searches": self.basis["searches"],
                "questions": [{"source": a.source(), "goal": a.goal, "report": a.path,
                               "reason": a.verdict.get("Reason"), "context": a.verdict.get("Context"),
                               "facts": a.verdict.get("Search Evidence")} for a in self.history.answers.values()]}

    def combine(self, evidence, details=None):
        for answer in self.history.effective():
            area, goal, path = answer.area, answer.goal, answer.path
            why = "comparison or fresh reading due" if answer.identity() in self.unavailable else None
            if not why:
                combine_answer(evidence, (area, goal), names_of_text(answer.verdict["Impact"]), path)
            if details is not None:
                row = answer_detail(path, area, goal, answer.verdict, [answer.source()], why, answer.basis)
                row["reference"] = answer.reference
                details.append(row)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § The Results Kept at Approval
def research_work(design, text, history, ctx, frozen=False, approval=None, candidate=None):
    folder = input_folder(design)
    if frozen:
        saved = ctx.get("approved", {}).get(SAVED_RESEARCH, {})
        basis, blobs = recovered(folder, saved.get("basis")), {}
        if not basis or saved.get("events") != history.events:
            raise ValueError("missing or changed saved research inputs")
    else:
        reports = history.reports + ([candidate] if candidate else [])
        basis, blobs = research_inputs(design, text, reports, ctx)
    work = ResearchWork(design, history, basis, blobs, ctx, frozen)
    if approval is not None and not work.gaps:
        for body in blobs.values():
            keep_input(folder, body)
        approval[SAVED_RESEARCH] = {"basis": keep_input(folder, basis), "events": history.events}
    return work


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
def check_research_return(design, path, rep, publish=False):
    text = read(design).replace("\r\n", "\n")
    root, folder = repo_root(), input_folder(design)
    entries, plan = log_entries(text), read_plan(text)
    ctx = research_context(design, text, root)
    reports = []
    for i in research_indexes(design, entries, binding(entries, design)):
        kind, n, _ = entries[i]
        earlier = report_file(design, kind, n)
        old = load_report(design, kind, n)
        if (input_mark(old) or rep["records"][COMPARISONS] or any(
                v.get(ASSESSED_AGAIN_FOR, "").startswith("loss-")
                for a in rep["records"]["Read Assessments"] for v in assessment_verdicts(a))) and (
                stamp_problems(root, text, kind, entries[:i], earlier) or cold_parts_problems(old, kind)):
            raise ValueError("unverified original report " + str(earlier))
        reports.append((rel_to(earlier, root), old))
    history = research_history(design, text, plan, reports)
    work = research_work(design, text, history, ctx, candidate=(path, rep))
    seal = work.assign(path, rep)
    if publish:
        for body in work.blobs.values():
            keep_input(folder, body)
        keep_input(folder, work.basis)
        again, _ = research_inputs(design, text, history.reports, research_context(design, text, root))
        if again != work.basis or read(design).replace("\r\n", "\n") != text:
            raise ValueError("research inputs changed during take-up")
        return keep_input(folder, seal)
    return None


def linked_reports(design, text):
    body = carried_forward(frame_parts(text)) or ""
    if "**Links:**" not in body:
        return [], {}
    links = question_links(body)
    entries = log_entries(text)
    versions = {row["Earlier Major"] for row in links}
    earlier = {}
    for end in major_starts(entries):
        for i in read_entries(entries[:end], steer_changes(text), design):
            kind, n, _ = entries[i]
            version = str(entry_version(entries[i])[0])
            if version in versions:
                rel = rel_to(report_file(design, kind, n), repo_root())
                earlier.setdefault(version, {})[rel] = load_report(design, kind, n)
    return links, earlier


def legacy_support_lost(reports, ctx):
    """An identifiable older answer can lose its last verifiable evidence without gaining a new cause."""
    return any(check_answer(rep, place_of(a["Area"]), v, ctx)
               for _, rep in reports if modern_research(rep)
               for a in rep["records"]["Read Assessments"] for v in assessment_verdicts(a)
               if "Context" in v and "Search Evidence" in v)


def has_research_inputs(reports, design, text):
    if any(input_mark(rep) for _, rep in reports):
        return True
    _, earlier = linked_reports(design, text)
    return any(input_mark(rep) for group in earlier.values() for rep in group.values()) if earlier else False


def research_history(design, text, plan, reports):
    """Bring across individual effective answers, keeping their original question distinct."""
    folder = input_folder(design)
    history = ResearchHistory(plan)
    links, groups = linked_reports(design, text)
    for version, group in groups.items():
        names = {row["Original Goal"] for row in links if row["Earlier Major"] == version}
        earlier = replay_research(dict(plan, major=int(version), goals=sorted(names)), list(group.items()), folder)
        history.errors.extend(earlier.errors)
        history.events.update(earlier.events)
        history.reports.extend(earlier.reports)
        for link in links:
            if link["Earlier Major"] != version:
                continue
            goal, old = link["Goal"], link["Original Goal"]
            def carry(task, origin=""):
                rebound = replace(task, goal=goal, origin=origin,
                                  answers={ref: replace(a, goal=goal) for ref, a in task.answers.items()})
                history.open[rebound.key()] = rebound

            for a in earlier.answers.values():
                if a.goal != old:
                    continue
                copied = replace(a, goal=goal)
                history.answers[copied.identity()] = copied
                if not copied.basis:
                    history.routes[copied.identity()] = [(list(group.items()), old), (reports, goal)]
                if a.identity() in earlier.open:
                    carry(earlier.open[a.identity()])
            for (owner, stream), state in earlier.discovery.items():
                if owner != old:
                    continue
                origin = input_key([version, old, stream])
                history.discovery[goal, origin] = state
                if (old, stream) in earlier.checked:
                    history.checked[goal, origin] = earlier.checked[old, stream]
                pending = earlier.open.get((old, "none", stream))
                if pending:
                    carry(pending, origin)
    return replay_research(plan, reports, folder, history)


def checked_work(design, text, plan, reports, ctx, frozen=False, approval=None):
    history = research_history(design, text, plan, reports)
    return research_work(design, text, history, ctx, frozen, approval)


def fold_supported(design, text, plan, reports, evidence):
    if not has_research_inputs(reports, design, text):
        fold_verdicts(plan, reports, evidence)
        return []
    frozen = dict(read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    ctx = research_context(design, text, repo_root())
    if frozen:
        ctx["approved"] = approval_routes(design, text)
    evidence.clear()
    try:
        work = checked_work(design, text, plan, reports, ctx, frozen=frozen)
        work.combine(evidence)
        return work.gaps
    except (OSError, ValueError) as exc:
        return [str(exc)]


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def earlier_research(design, text, plan, entries, root):
    """-> (sources, eligible, judged_names) of the research each major version of a design bound: sources each report's
    path to (its entry's index, its file, the report read); eligible each (major, area, goal record) to the path of the
    last report judging it in that major; judged_names the same key to the goal's spelling there."""
    sources, eligible, judged_names = {}, {}, {}
    for end in major_starts(entries) + [len(entries)]:
        for i in read_entries(entries[:end], steer_changes(text), design):
            kind, n, _ = entries[i]
            path = report_file(design, kind, n)
            if not path.is_file():
                continue
            rel = rel_to(path, root)
            rep = load_report(design, kind, n)
            sources[rel] = (i, path, rep)
            for a in rep["records"]["Read Assessments"]:
                for goal in (names_of_text(a.get("Goals")) or [v.get("Goal") for v in assessment_verdicts(a)]):
                    resolved = resolve_report_name(plan, "goal", goal, report_version(rep))
                    record = resolved[0] if resolved else goal
                    eligible[entry_version(entries[i])[0], place_of(a.get("Area", "")), record] = rel
                    judged_names[entry_version(entries[i])[0], place_of(a.get("Area", "")), record] = (
                        resolved[1] if resolved else goal)
    return sources, eligible, judged_names


def report_set(value):
    return {value} if isinstance(value, str) else set(value)


def combine_answer(evidence, key, impacts, path):
    """Keep every contributor, including an explicit exception to a broader judgment."""
    previous, paths = evidence.get(key, (set(), ()))
    impacts = previous | set(impacts)
    paths = report_set(paths) | {path}
    evidence[key] = (impacts - {"none"} or {"none"}, path if len(paths) == 1 else frozenset(paths))


def receipt_paths(text):
    fields = dict(opening_fields(header_text(text)))
    name, version = fields.get("Name", ""), fields.get("Version", "")
    if re.fullmatch(r"[a-z0-9-]+", name) and re.fullmatch(r"\d+\.\d+\.\d+", version):
        for skill in ("design-specs", "implement-specs"):
            yield repo_root() / ".ai/tmp" / skill / name / "research" / (version + ".json")


def approval_routes(design, text):
    path = next((p for p in receipt_paths(text) if p.parent.parent == design_folder(design).resolve()), None)
    if path is None or not path.is_file():
        return {}
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return saved if isinstance(saved, dict) else {}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def save_routes(design, text, results):
    if results:
        if SAVED_RESEARCH in results:
            root = repo_root()
            reports = research_reports(design, text)
            history = research_history(design, text, read_plan(text), reports)
            current = research_work(design, text, history, research_context(design, text, root))
            saved = results[SAVED_RESEARCH]
            if (current.gaps or saved["basis"] != input_key(current.basis) or saved["events"] != history.events
                    or read(design).replace("\r\n", "\n") != text):
                raise ValueError("research changed during approval")
        path = next(p for p in receipt_paths(text) if p.parent.parent == design_folder(design).resolve())
        save_attempt(path, results)


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def carries_search(search, original_goal):
    """Evaluate carry eligibility in the version that owns the search."""
    table = draft_decision_table("Research Carried Forward", AREA_HOME[0], level=3)
    facts = {"Assigned to original goal?": original_goal in names_of_text(search.get("Goals")),
             "Navigation?": navigation(search)}
    return constructs.evaluate(*table, ["Carry search?"], facts)["Carry search?"] == "true"


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def linked_research(design, text, plan, links, *, details=None, ctx=None):
    """Resolve each link from original reports. A derived view is never an input."""
    root, entries = repo_root(), log_entries(text)
    sources, eligible, names = earlier_research(design, text, plan, entries, root)
    major = current_major(entries)
    frozen = dict(read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    kept = [] if frozen else kept_changes(root, text)
    if ctx is None:
        ctx = {"root": root, "kept": bool(kept)}
    ctx["kept_paths"] = kept
    if frozen:
        ctx["approved"] = approval_routes(design, text)
    evidence, searches, issues = {}, [], []
    verified, seen, identifiers = {}, set(), set()
    current, by_major = {}, {}
    for rel, (index, _, report) in sources.items():
        by_major.setdefault(entry_version(entries[index])[0], []).append((rel, report))
    current_reports = by_major.get(major, [])
    fold_verdicts(plan, current_reports, current)
    protected = any(input_mark(report) for _, report in current_reports)
    linked = set()
    for link in links:
        key, old, goal = (link.get(k, "") for k in ("Link", "Original Goal", "Goal"))
        version = link.get("Earlier Major", "")
        if (not key or key in identifiers or not re.fullmatch("[1-9][0-9]{0,8}", version)
                or int(version) >= major or not old or goal not in plan["goals"] or not link.get("Basis")
                or not agreed_before(entries, len(entries)) or (version, old, goal) in seen):
            issues.append("invalid or duplicate question link " + str(link))
            continue
        identifiers.add(key)
        seen.add((version, old, goal))
        found = False
        for rel, (i, path, rep) in sources.items():
            if entry_version(entries[i])[0] != int(version):
                continue
            original = rep["records"]
            assigned = [s for s in original["Searches"] if carries_search(s, old)]
            answers = [(area, v) for area, v in kept_verdicts(rep) if v.get("Goal") == old]
            if not assigned and not answers:
                continue
            found = True
            if rel not in verified:
                verified[rel] = not (stamp_problems(root, text, JUDGMENT, entries[:i], path)
                                     or cold_parts_problems(rep, JUDGMENT))
            if not verified[rel]:
                issues.append("unverified original report " + rel)
                continue
            for search in assigned:
                if unquoted(search.get("Kind", "")) == MEANING and not requested_window(search):
                    issues.append("missing original Requested Window for " + rel + " " + search["Search"])
                    continue
                searches.append((rel, dict(search, Goals=goal)))
            linked.add(rel)
            if input_mark(rep):
                protected = True
                continue
            for area, verdict in answers:
                record = resolve_report_name(plan, "goal", old, report_version(rep))
                identity = (int(version), area, record[0] if record else old)
                if eligible.get(identity) != rel or (area, goal) in current:
                    continue
                why = check_answer(rep, area, verdict, ctx, frozen)
                if any(int(version) < m < major and a == area and spelling in (old, goal)
                       for (m, a, _), spelling in names.items()):
                    why = "later judgment supersedes this answer"
                same_major = by_major[int(version)]
                routes = discovery_routes(same_major, area, old, ctx, frozen)
                routes += discovery_routes(current_reports, area, goal, ctx, frozen)
                if not routes:
                    why = why or "no remaining assignment or discovery route"
                if details is not None:
                    details.append(answer_detail(rel, area, goal, verdict, routes, why, link["Basis"]))
                if why:
                    issues.append("%s for %s from %s at %s: %s" % (old, goal, rel, cite(area), why))
                    continue
                combine_answer(evidence, (area, goal), names_of_text(verdict["Impact"]), rel)
        if not found:
            issues.append("missing original research for " + old + " in major " + version)
    if protected:
        try:
            work = checked_work(design, text, plan, current_reports, ctx, frozen=frozen)
            for answer in work.history.effective():
                if answer.path in linked and not answer.basis:
                    continue
                if answer.identity() in work.unavailable:
                    continue
                combine_answer(evidence, (answer.area, answer.goal), names_of_text(answer.verdict["Impact"]), answer.path)
                if details is not None:
                    details.append(answer_detail(answer.path, answer.area, answer.goal, answer.verdict,
                                                 [answer.source()], None, answer.basis))
            issues += work.gaps
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
    return evidence, searches, issues


def answer_detail(path, area, goal, verdict, routes, why, basis):
    return {"goal": goal, "area": cite(area), "question": verdict["Goal"], "report": path,
            "impact": names_of_text(verdict["Impact"]), "reason": verdict.get("Reason"), "basis": basis,
            "context": verdict.get("Context"), "facts": verdict.get("Search Evidence"),
            "routes": routes, "decision": why or "verified"}


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link
def question_links(body):
    return [{key: str(record_types.value_of(field)).strip() for key, field in values_of(item).items()}
            for item in records_read(body, "Links") or []]


def discovery_routes(reports, area, question, ctx, frozen):
    """Find surviving ways to the same question, including hits new to a different share."""
    routes = []
    for path, rep in reports:
        if directly_assigned(rep, area, question):
            routes.append(path + " direct")
        for search in rep["records"]["Searches"]:
            if navigation(search) or question not in names_of_text(search.get("Goals")):
                continue
            if frozen:
                recorded = ctx.get("approved", {}).get(path, {}).get(search["Search"])
                if recorded is None:
                    continue
                places = [place_of(p) for p in recorded]
            else:
                places, nothing, why, _ = run_search(search, ctx)
                if why or nothing:
                    continue
            if any(covers(area, hit) or covers(hit, area) for hit in places):
                routes.append(path + " " + search["Search"])
    return routes


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def current_support(plan, reports, ctx, *, frozen=False, details=None):
    """Check only the effective answer for each place and question. Keep stale exceptions visible. A verdict
    kept_verdicts passes over is no answer and is not checked."""
    latest, issues = {}, []
    for path, rep in reports:
        for area, verdict in kept_verdicts(rep):
            goal = resolve_report_name(plan, "goal", verdict.get("Goal"), report_version(rep))
            if goal and goal[1] and area:
                latest[area, goal[1]] = path, rep, verdict
    for (area, goal), (path, rep, verdict) in latest.items():
        if "Context" not in verdict and "Search Evidence" not in verdict:
            # Earlier reports retain their original reading within the plan that took them up.
            if details is not None:
                details.append(answer_detail(path, area, goal, verdict, [], "historical evidence only", "original plan"))
            continue
        why = check_answer(rep, area, verdict, ctx, frozen)
        routes = discovery_routes(reports, area, verdict["Goal"], ctx, frozen)
        if not routes:
            why = why or "no remaining assignment or discovery route"
        if why:
            issues.append("%s for %s in %s: %s" % (cite(area), goal, path, why))
        if details is not None:
            details.append(answer_detail(path, area, goal, verdict, routes, why, "current judgment"))
    return issues


# @canon-spec specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep
# @canon-spec specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § Research Assignment
def research_brief(design, text, plan, entries, root, selection):
    """Fill the canonical brief for a selected share with the current assignments and evidence."""
    if not isinstance(selection, dict) or set(selection) - {
            "Number", "Research Scope", "Cause", "Assignments", "Searches", "Share"}:
        raise ValueError("expected a research selection with known fields")
    scope, cause = selection.get("Research Scope"), selection.get("Cause")
    pairs = selection.get("Assignments", [])
    searches, share = selection.get("Searches", []), selection.get("Share", [])
    first = next_count(text, JUDGMENT)
    number = selection.get("Number", first)
    if type(number) is not int or number < first or report_file(design, JUDGMENT, number).exists():
        raise ValueError("expected an unused report number")
    if scope not in ("initial sweep", "focused research") or not isinstance(cause, str) or not cause.strip():
        raise ValueError("expected Research Scope and Cause")
    for rows in (share, searches):
        if not isinstance(rows, list) or any(not isinstance(x, str) or not x.strip() for x in rows):
            raise ValueError("expected a list of nonempty lines")
    if not isinstance(pairs, list) or not (pairs or searches):
        raise ValueError("expected a direct assignment or a search")
    among = binding(entries, design)
    if scope == "focused research" and not research_indexes(design, entries, among) and not major_starts(entries):
        raise ValueError("the first sweep must be initial")
    views, assignments, comparisons, readings, state = [], {}, {}, {}, None
    for pair in pairs:
        if not isinstance(pair, dict) or set(pair) != {"Place", "Goals"}:
            raise ValueError("each assignment takes Place and Goals")
        area = place_of(pair["Place"]) if isinstance(pair["Place"], str) else None
        goals = pair["Goals"]
        if (not area or area in assignments or not isinstance(goals, list) or not goals
                or not all(isinstance(g, str) and g in plan["goals"] for g in goals)
                or len(goals) != len(set(goals))):
            raise ValueError("invalid or duplicate place or goal")
        if scope == "initial sweep" and set(goals) != set(plan["goals"]):
            raise ValueError("an initial sweep must assign every goal at each place")
        row = assignments[area] = {"Place": cite(area), "Goals": goals}
        for goal in goals:
            state = state or research_state(design, text, plan, entries, among, root, False)
            view = research_view(plan, state, goal, area)
            packet = view["handoff"]
            if goal in packet["Assignments"][0].get("Comparison Only", []):
                if scope == "initial sweep":
                    raise ValueError("comparison-only assignments require focused research")
                row.setdefault("Comparison Only", []).append(goal)
            comparisons.update((item["Comparison"], item) for item in packet.get(COMPARISONS, []))
            readings.update(packet.get("readings", {}))
            views.append({"Place": cite(area), "Goal": goal, "evidence": view})
    handoff = {"Assignments": list(assignments.values()), COMPARISONS: list(comparisons.values()), "readings": readings}
    evidence = "none"
    if views:
        filename = design_folder(design) / "scratch" / "research" / (input_key(views) + ".json")
        save_attempt(filename, views)
        evidence = rel_to(filename, root)
    fields = {"Design": rel_to(design, root), "Report": rel_to(report_file(design, JUDGMENT, number), root),
              "Entry": "%s-%d" % (JUDGMENT, number), "Research Scope": scope, "Cause": cause,
              "Assigned places and goals": json.dumps(handoff, ensure_ascii=False) if pairs else "none",
              "Change evidence": evidence, "Share": "\n".join(share) or "none",
              "Searches": "\n".join(searches) or "none"}
    home = "specs/methodology/design-workflow/cold-agent-briefs.md"
    body = section(canon_texts()[home], "A Research Brief") or ""
    template = re.search(r"^```text\n(.*?)\n```$", body, re.M | re.S)
    if not template:
        raise ValueError("missing research brief")
    def fill(match):
        name = match[1]
        if name not in fields:
            raise ValueError("unexpected research brief field " + name)
        return name + ": " + fields.pop(name)
    result = re.sub(r"^([^:\n]+): \{[^\n]*\}$", fill, template[1], flags=re.M)
    if fields:
        raise ValueError("missing research brief fields: " + ", ".join(fields))
    return result


# @canon-spec specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep
def show_research(value):
    """Reconstruct the selected answer without reading a previous derived file."""
    filename, goal, citation = value
    design = design_file(filename)
    if design is None:
        return 2
    area = place_of(reading.code_span(citation.strip("`")))
    _, fields, _, text = read_design(design)
    entries, plan, root = log_entries(text), read_plan(text), repo_root()
    if goal == "@brief":
        try:
            selection = json.loads(Path(citation).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_evidence_fields)
            print(research_brief(design, text, plan, entries, root, selection))
        except (OSError, ValueError) as error:
            print("Cannot prepare research brief: " + str(error))
            return 1
        return 0
    if not area or goal not in plan["goals"]:
        print("Expected a current goal and one place")
        return 2
    frozen = dict(fields).get("Status") in ("approved", "applying", "complete")
    if frozen and validation(text, fields)[0] != "validated":
        print("Missing or changed approval evidence")
        return 1
    saved = read_entries(entries, steer_changes(text), design)
    result = research_view(plan, research_state(design, text, plan, entries, saved, root, frozen), goal, area)
    if dict(fields).get("Status") == "applying":
        live = research_state(design, text, plan, entries, binding(entries, design), root, False)
        result["live"] = research_view(plan, live, goal, area)
    filename = fingerprint([goal, cite(area)]) + ".json"
    save_attempt(design_folder(design) / "scratch" / "research" / filename, result)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    selected = result["answers"]
    return int(bool(result["gaps"]) or not selected or any(row["decision"] != "verified" for row in selected))


def research_state(design, text, plan, entries, among, root, frozen):
    """Read the reports and run their searches once, for every question asked of the same design and files.

    Keep the approved answer independent of work still to do in the applying design."""
    ctx = research_context(design, text, root) if not frozen else {
        "root": root, "kept": False, "kept_paths": (), "approved": approval_routes(design, text)}
    body = carried_forward(frame_parts(text))
    details, issues = [], []
    if body and "**Links:**" in body:
        _, _, issues = linked_research(design, text, plan, question_links(body), details=details, ctx=ctx)
    reports = []
    for i in research_indexes(design, entries, among):
        kind, number, _ = entries[i]
        path = report_file(design, kind, number)
        if not path.is_file() or stamp_problems(root, text, kind, entries[:i], path):
            issues.append("missing or unverified report " + str(path))
            continue
        rep = load_report(design, kind, number)
        if cold_parts_problems(rep, kind):
            issues.append("unverified hand-back " + str(path))
            continue
        reports.append((rel_to(path, root), rep))
    work = None
    if has_research_inputs(reports, design, text) or not frozen and legacy_support_lost(reports, ctx):
        details.clear()
        try:
            work = checked_work(design, text, plan, reports, ctx, frozen=frozen)
            work.combine({}, details)
            issues += work.gaps
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
    else:
        issues += current_support(plan, reports, ctx, frozen=frozen, details=details)
    first = not reports and not major_starts(entries)
    return {"answers": details, "gaps": issues, "frozen": frozen, "work": work, "first": first}


def research_view(plan, state, goal, area):
    """Select one question's answers and assignment from the research already read."""
    details, work = state["answers"], state["work"]
    selected = [row for row in details if row["goal"] == goal and covers(place_of(row["area"]), area)]
    selected = [row for row in selected if not any(row["area"] != other["area"] and
                covers(place_of(row["area"]), place_of(other["area"])) for other in selected)]
    result = {"answers": selected, "gaps": state["gaps"], "frozen": state["frozen"]}
    if work:
        result.update(work.view())
        result["handoff"] = work.handoff(goal, area)
    else:
        goals = plan["goals"] if state["first"] else [goal]
        result["handoff"] = {"Assignments": [{"Place": cite(area), "Goals": goals}]}
    return result


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def admitted_research(design, text, plan):
    """Verify each admission against the original report. Renewed search coverage is independent of verdicts."""
    evidence, searches, problems = {}, [], []
    body = carried_forward(frame_parts(text))
    if body is None:
        return evidence, searches, problems
    if "**Links:**" in body:
        links = question_links(body)
        if not links or "**Verdicts:**" in body or "**Searches:**" in body:
            return {}, [], ["Question Links needs question links alone"]
        return linked_research(design, text, plan, links)
    entries = log_entries(text)
    major = current_major(entries)
    root = repo_root()
    seen = set()
    sources, eligible, judged_names = earlier_research(design, text, plan, entries, root)
    frozen = dict(read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    kept = [] if frozen else kept_changes(root, text)
    keys = set()
    renewed = {}
    for group, plural in (("Searches", "Search Admissions"), ("Verdicts", "Verdict Admissions")):
        schema = report_types().get(plural, {})
        for item in records_read(body, group) or []:
            row = {key: str(record_types.value_of(v)).strip() for key, v in values_of(item).items()}
            key = row.get("Admission")
            if not schema or not key or key in keys or not typed(item, schema["fields"], schema["required"]):
                problems.append("%s needs a unique admission in its declared form" % group)
                continue
            keys.add(key)
            report = place_of(row.get("Report", ""))
            original = row.get("Original Goal", "")
            current = row.get("Goal", "")
            source = sources.get(report[0]) if report and not any(report[1:]) else None
            if (not source or current not in plan["goals"] or not row.get("Basis") or not original
                    or row.get("For Major") != str(major) or not agreed_before(entries, len(entries))):
                problems.append("research admission needs a logged source, agreed goal, current major and basis: " + str(row))
                continue
            i, path, rep = source
            source_major = entry_version(entries[i])[0]
            if source_major >= major:
                problems.append("an admission needs an original report from an earlier major version")
                continue
            if (row.get("Fingerprint") != fingerprint(rep["text"].splitlines()) or
                    stamp_problems(root, text, JUDGMENT, entries[:i], path) or cold_parts_problems(rep, JUDGMENT)):
                problems.append("unverified stamp or hand-back for " + report[0])
                continue
            if group == "Searches":
                key = row.get("Search")
                asked = next((s for s in rep["records"]["Searches"] if s.get("Search") == key), None)
                if not asked or original not in names_of_text(asked.get("Goals")) or not asked.get("Snapshot"):
                    problems.append("no attributable search %s for %s in %s" % (key, original, report[0]))
                    continue
                if "Rerun Report" in row or "Rerun Search" in row:
                    rerun_place = place_of(row.get("Rerun Report", ""))
                    rerun = sources.get(rerun_place[0]) if rerun_place and not any(rerun_place[1:]) else None
                    found = next((s for s in rerun[2]["records"]["Searches"]
                                  if s.get("Search") == row.get("Rerun Search")), None) if rerun else None
                    parameters = ("Kind", "Query", "Exact")
                    old_target, old_commit, old_paths = search_target(asked)
                    expected_targets = rerun_targets(old_target, kept, frozen, search_target(found)[0] if found else None)
                    # Ranking Part records returned positions. A changed result count is expected on new ground.
                    old_part = unquoted(asked.get("Ranking Part", "none"))
                    new_part = unquoted(found.get("Ranking Part", "none")) if found else "none"
                    if (not found or current not in names_of_text(found.get("Goals")) or
                            entry_version(entries[rerun[0]])[0] != major or
                            any(found.get(field) != asked.get(field) for field in parameters) or
                            search_target(found)[0] not in expected_targets or search_target(found)[1:] != (old_commit, old_paths) or
                            ("none" not in (old_part, new_part) and old_part.split()[:1] != new_part.split()[:1]) or
                            cold_parts_problems(rerun[2], JUDGMENT) or
                            stamp_problems(root, text, JUDGMENT, entries[:rerun[0]], rerun[1])):
                        problems.append("the rerun must verify the original question and search scope for " + current)
                        continue
                    asked = dict(found, Search=key)
                target, commit, narrowed = search_target(asked)
                if not frozen:
                    try:
                        import search as searching
                        ground = {CURRENT_FILES: COMMITTED_FILES, CURRENT_FIXTURES: COMMITTED_FIXTURES}.get(target, target) if kept else target
                        snapshot = searching.snapshot(root, target=ground, commit=commit, paths=narrowed, verify_contents=True)
                    except Exception as exc:
                        problems.append("cannot verify search %s: %s" % (key, exc))
                        continue
                    if unquoted(asked.get("Snapshot", "")) != snapshot:
                        problems.append("rerun search %s on the rebuilt ground and assess newly reached places for %s" % (key, current))
                        continue
                searches.append((report[0], dict(asked, Goals=current)))
                renewed[report[0], original, current, key] = asked
                continue
            area = place_of(row.get("Area", ""))
            assessment = next((a for a in rep["records"]["Read Assessments"] if place_of(a.get("Area", "")) == area), None)
            identified = resolve_report_name(plan, "goal", original, report_version(rep))
            record = identified[0] if identified else original
            spellings = {original, current, identified[1] if identified else original} - {None}
            later = any(source_major < m < major and a == area and spelling in spellings
                        for (m, a, _), spelling in judged_names.items())
            if not area or not assessment or later or eligible.get((source_major, area, record)) != report[0]:
                problems.append("superseded or missing original verdict in " + report[0])
                continue
            key = (area, current)
            verdict = next((v for v in assessment_verdicts(assessment) if v.get("Goal") == original), None)
            impacts = set(names_of_text(row.get("Impact")))
            joint = "Verdicts" not in assessment and len(names_of_text(assessment.get("Goals"))) > 1
            if ("Attribution" in row) != joint:
                problems.append("Attribution belongs only on an older joint verdict")
                continue
            if not verdict and original in names_of_text(assessment.get("Goals")):
                quote = row.get("Attribution", "")
                if quote and quote in assessment.get("Reason", ""):
                    verdict = assessment
            if (not verdict or not impacts or not impacts <= set(names_of_text(verdict.get("Impact"))) or
                    ("Verdicts" in assessment and impacts != set(names_of_text(verdict.get("Impact")))) or key in seen):
                problems.append("unattributed, duplicate or unsupported verdict for %s at %s" % (current, cite(area)))
                continue
            supporting = names_of_text(row.get("Searches"))
            if supporting == ["none"]:
                supported = directly_assigned(rep, area, original)
            else:
                originals = {s["Search"] for s in rep["records"]["Searches"]
                             if original in names_of_text(s.get("Goals")) and search_reaches_area(s, area)}
                supported = bool(originals) and set(supporting) == originals and all(
                    search_reaches_area(renewed.get((report[0], original, current, k), {}), area) for k in originals)
            if not supported:
                problems.append("re-establish the direct assignment or supporting searches for %s at %s" % (current, cite(area)))
                continue
            digest = row.get("Evidence Fingerprint", "")
            original_digest = evidence_marks(rep).get(area)
            legacy_ground = not original_digest and any(
                path == report[0] and search["Goals"] == current and search.get("Snapshot") == original_search.get("Snapshot")
                and search_target(original_search)[0] in (CURRENT_FILES, COMMITTED_FILES)
                and any(covers(p, area) or covers(area, p) for p in place_list(original_search.get("Places", "")))
                for path, search in searches for original_search in rep["records"]["Searches"]
                if search.get("Search") == original_search.get("Search"))
            if (not re.fullmatch(r"[0-9a-f]{64}", digest) or not (original_digest == digest or legacy_ground)
                    or not frozen and evidence_fingerprint(root, area, kept) != digest):
                problems.append("the evidence has changed or cannot be verified for %s at %s" % (current, cite(area)))
                continue
            seen.add(key)
            evidence[key] = impacts, report[0]
    return evidence, searches, problems


def with_admissions(text, part):
    """-> a design's text with its frame's Question Links written as given, in place of the research it carries forward
    under either title or, where it carries none, right after its Assessed Areas; None where the frame holds neither."""
    heads = {h.title: h for h in reading.headings(text) if h.level == 3 and h.lineage[0] == "The Design Frame"}
    held, areas = carried_forward(heads), heads.get("Assessed Areas")
    if not held and not areas:
        return None
    start, end = (held.line, held.subtree_ends) if held else (areas.subtree_ends, areas.subtree_ends)
    lines = text.split("\n")
    return "\n".join(lines[:start - 1] + part.split("\n") + [""] + lines[end - 1:])


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def draft_admissions(value):
    """Draft links for the builder to explain, retaining every earlier question independently."""
    design, pairs = design_file(value[0]), value[1:]
    if design is None:
        return 2
    mapping = [tuple(p.split("=", 1)) for p in pairs]
    if not mapping or any(len(m) != 2 or not all(m) for m in mapping):
        sys.stderr.write("--draft-admissions takes a design and at least one OLD=NEW pair of goal names\n")
        return 2
    raw = design.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n")
    plan, entries, root = read_plan(text), log_entries(text), repo_root()
    major = current_major(entries)
    unknown = sorted({new for _, new in mapping if new not in plan["goals"]})
    if major < 2 or not agreed_before(entries, len(entries)) or unknown:
        sys.stderr.write("--draft-admissions drafts for a rebuilt design whose goals are agreed in its current major "
                         "version, each NEW one of them%s\n" % (": not " + ", ".join(unknown) if unknown else ""))
        return 2
    if dict(read_design(design)[1]).get("Status") != "in-progress":
        print("Cannot change a frozen design")
        return 2
    sources, _, _ = earlier_research(design, text, plan, entries, root)
    links, lines = [], ["### " + CARRIED_FORWARD[0], "", "**Links:**"]
    for old, goal in dict.fromkeys(mapping):
        versions = [entry_version(entries[i])[0] for i, _, rep in sources.values()
                    if entry_version(entries[i])[0] < major and
                    (any(v.get("Goal") == old for a in rep["records"]["Read Assessments"]
                         for v in assessment_verdicts(a)) or
                     any(old in names_of_text(s.get("Goals")) for s in rep["records"]["Searches"]))]
        if not versions:
            print("No earlier question for " + old)
            return 1
        row = {"Link": "link-%d" % (len(links) + 1), "Earlier Major": str(max(versions)),
               "Original Goal": old, "Goal": goal,
               "Basis": "The question about %s survives in %s on the original answer's recorded premises." % (old, goal)}
        links.append(row)
        lines.extend(("  - " if key == "Link" else "    ") + "**%s:** %s" % (key, field)
                     + (" \\" if key != "Basis" else "") for key, field in row.items())
        lines.append("")
    verdicts, searches, gaps = linked_research(design, text, plan, links)
    new_text = with_admissions(text, "\n".join(lines).rstrip("\n"))
    if new_text is None:
        print("The design's frame holds no Assessed Areas for the links to follow")
        return 2
    write_design(design, raw, new_text)
    print("== draft-admissions " + design.stem)
    print("%d verdict%s and %d search%s admitted" % (len(verdicts), "" if len(verdicts) == 1 else "s",
                                                    len(searches), "" if len(searches) == 1 else "es"))
    for why in sorted(gaps):
        print("  for research: " + why)
    print("%d left for research\n" % len(gaps))
    return 1 if gaps else 0


def fold_verdicts(plan, reports, evidence):
    """Replay replacements in report order, then fold the surviving questions at each exact pair."""
    folder = next(((repo_root() / path).parents[2] / "research" / "inputs"
                   for path, rep in reports if input_mark(rep)), None)
    history = replay_research(plan, reports, folder)
    contributions = {}
    for answer in history.effective():
        combine_answer(contributions, (answer.area, answer.goal), names_of_text(answer.verdict["Impact"]), answer.path)
    evidence.update(contributions)



def at_place(evidence, place):
    """Most specific covering verdict, independently for each goal. Keep explicit none for shadowing."""
    selected = {}
    for (area, goal), verdict in evidence.items():
        if covers(area, place) and (goal not in selected or covers(selected[goal][0], area)):
            selected[goal] = (area, verdict)
    return {goal: verdict for goal, (_, verdict) in selected.items()}


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def own_at(evidence, place):
    """-> {goal: verdict} the place holds of its own, given at that place itself, none it inherits among them."""
    return {goal: verdict for (area, goal), verdict in evidence.items() if area == place}


def contributions(evidence, place):
    """-> {goal: verdict} of the verdicts the place holds of its own whose impact is other than `none`."""
    return {goal: verdict for goal, verdict in own_at(evidence, place).items() if verdict[0] - {"none"}}


def combined_impact(verdicts):
    """-> the impacts, other than `none`, of the verdicts a place holds by goal."""
    return set().union(*(impact for impact, _ in verdicts.values())) - {"none"}


def declined_places(text):
    """-> the places an item of the Out of Scope, or of the Impact on the Application Specs, names after its lead-in."""
    items = (section(text, "Out of Scope") or "") + "\n" + (section(text, IMPACT) or "")
    return {place_of(m.group(1)) for m in LEAD_IN_PLACE.finditer(items)}


def beside_records(lines):
    """-> (the lines before, the lines after) the Records field a section's lines hold, the builder's own prose, blank
    lines at their ends aside; a section holding none is prose whole, but for `Not yet stated.`."""
    start = next((n for n, l in enumerate(lines) if l.startswith("**Records:**")), None)
    if start is None:
        before, after = [l for l in lines if l.strip() != NOT_YET_STATED], []
    else:
        end = next((n for n in range(start + 1, len(lines)) if lines[n].strip() and not re.match(r"\s|- \*\*Area:\*\*", lines[n])),
                   len(lines))
        before, after = lines[:start], lines[end:]
    return tuple("\n".join(part).strip("\n").split("\n") + [""] if any(l.strip() for l in part) else [] for part in (before, after))


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def write_assessed_areas(value):
    """--write-assessed-areas DESIGN: the frame's Assessed Areas written from the design's research, the prose beside
    them kept. A completed retirement clears the last area. Without research, or with only gaps, keep the
    frame. Return 0 for areas written without gaps, 1 for gaps or no remaining area, 2 for an invalid design."""
    design = design_file(value)
    if design is None:
        return 2
    raw = design.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    if dict(read_design(design)[1]).get("Status") != "in-progress":
        print("Cannot change a frozen design")
        return 2
    held = next((h for h in reading.headings(text) if tuple(h.lineage) == ("The Design Frame", AREAS)), None)
    if held is None:
        print("The design's frame holds no Assessed Areas to write")
        return 2
    plan = read_plan(text)
    evidence, _, gaps = admitted_research(design, text, plan)
    reports = research_reports(design, text)
    gaps += fold_supported(design, text, plan, reports, evidence)
    declined, lines, count, left = declined_places(text), ["**Records:**"], 0, 0
    for place in sorted({area for area, _ in evidence}, key=cite):
        given = contributions(evidence, place)
        impact = combined_impact(given)
        if not given:
            continue
        if "changes" in impact and place in declined:
            left += 1
            continue
        count += 1
        lines += ["  - **Area:** %s \\" % cite(place), "    **Impact:**"] + ["      - " + i for i in sorted(impact)]
        lines += ["", "    **Assessments:**"]
        for goal, (_, paths) in sorted(given.items()):
            lines += ["      - **Goal:** %s \\" % goal, "        **Reports:**"]
            lines += ["          - " + cite((path, None, None)) for path in sorted(report_set(paths))] + [""]
    completed = bool(evidence or reports and not gaps)
    if completed:
        whole = text.split("\n")
        before, after = beside_records(whole[held.line:held.subtree_ends - 1])
        body = lines if count else [NOT_YET_STATED, ""]
        write_design(design, raw, "\n".join(whole[:held.line] + [""] + before + body + after + whole[held.subtree_ends - 1:]))
    print("== write-assessed-areas " + design.stem)
    for why in sorted(gaps):
        print("  for research: " + why)
    why = ("" if count else ": each area that would change is declined" if left else
           ": no verdict of the design's research contributes" if completed else
           ": the design's research gives no verdict, and its frame stands as it was")
    print("%d assessed area%s written%s\n" % (count, "" if count == 1 else "s", why))
    return 0 if count and not gaps else 1


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def verdict_lineage(design, text, plan, reports):
    evidence, _, problems = admitted_research(design, text, plan)
    problems += fold_supported(design, text, plan, reports, evidence)
    locations = {area for area, _ in evidence}
    left = declined_places(text)
    frame = {}
    for item in records_read(frame_parts(text).get(AREAS)) or []:
        fields = values_of(item)
        if "Area" not in fields:
            continue
        place = place_of(str(record_types.value_of(fields["Area"])))
        if not place:
            continue
        frame[place] = set(names_of(fields["Impact"]) or []) if "Impact" in fields else set()
        sources = {}
        raw = record_types.value_of(fields["Assessments"]) if "Assessments" in fields else []
        for row in raw if isinstance(raw, list) else []:
            source = as_record(row)
            goal = source.get("Goal")
            paths = place_list(source.get("Reports", source.get("Report", "")))
            if (goal in sources or not paths or any(any(p[1:]) for p in paths)
                    or len(set(paths)) != len(paths) or ("Reports" in source) == ("Report" in source)):
                problems.append("duplicate or invalid Assessment Source for %s in %s" % (goal, cite(place)))
            sources[goal] = {p[0] for p in paths}
        expected = contributions(evidence, place)
        if place in left and "changes" in combined_impact(expected):
            problems.append("declined or handed-on change still in Assessed Areas: " + cite(place))
        if place not in locations or not expected:
            problems.append("no contributing verdict for assessed area " + cite(place))
        if frame[place] != combined_impact(expected):
            problems.append("combined Impact disagrees with the effective verdicts for " + cite(place))
        if sources != {g: report_set(path) for g, (_, path) in expected.items()}:
            problems.append("Assessments must identify every contributing goal and original report for " + cite(place))
    for place in locations:
        impact = combined_impact(own_at(evidence, place))
        if impact and place not in frame and not ("changes" in impact and place in left):
            problems.append("effective verdict for %s needs a frame entry or a supported scope decision" % cite(place))
    reached = set()
    for step in plan["steps"]:
        goals = {g for _, (parent, gs, _) in plan["objectives"].items() if parent == step["name"] for g in gs}
        for place in standing_places(str(record_types.value_of(step["fields"]["What"]))) if "What" in step["fields"] else []:
            supported = set()
            for area, impacts in frame.items():
                if "changes" not in impacts or not covers(area, place):
                    continue
                if any("changes" in impact for g, (impact, _) in at_place(evidence, place).items() if g in goals):
                    supported.add(area)
            if not supported:
                problems.append("step %s has no surviving change verdict for its goals at %s" % (step["name"], cite(place)))
            reached.update(supported)
    if review_stage(text) == "proposal":
        return problems
    problems.extend("no step reaches the change at " + cite(p) for p, impacts in frame.items() if "changes" in impacts and p not in reached)
    return problems


def names_of_text(value):
    """-> the items of a list field's value as the one reader gives it, one to a line, backticks and list markers aside."""
    return [l.strip(" -`") for l in str(value or "").split("\n") if l.strip(" -`")]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def design_problems(design, approval=None, *, for_review=False):
    """Check the document and the research supporting its current validation stage.
    Include earlier reports reached through Question Links. Report unreadable declarations as validation problems."""
    name, fields, _, text = read_design(design)
    text = review_text(text)
    found = check_form(design) + steer_table_problems()
    found += [(name, p) for p in lineage_problems(design, text)]
    # over the research reports the validation review reads, of a design not yet approved alone: once the plan is
    # approved the frame is frozen and the files come to hold the apply's writing, so research taken in from then on
    # is held as the entry of the round taking it in is appended
    approved = dict(fields).get("Status") in ("approved", "applying", "complete")
    if not approved:
        entries = log_entries(text)
        read_ = research_indexes(design, entries, read_entries(entries, steer_changes(text), design))
        found += [(name, "%s (%s)" % (msg, rule)) for rule, msg in
                  union_coverage_problems(repo_root(), design, text, entries, among=read_, approval=approval)
                  + goals_searched_problems(repo_root(), design, text, entries, among=read_)]
    found += [(name, p) for p in item_citation_problems(text) + activity_problems(design.resolve(), text, for_review=for_review)]
    if not approved:
        found += [(name, "its design frame's %s is not yet stated" % p) for p in FRAME if not_stated(frame_parts(text).get(p))]
        if (section(text, "Design Goals") or "").strip() == NOT_YET_STATED:
            found.append((name, "its design goals are not yet stated"))
        if review_stage(text) == "drafting":
            found.append((name, "current drafting completion missing or unknown"))
        if review_stage(text) != "proposal" and (section(text, "Design Plan Steps") or "").strip() == NOT_YET_DRAFTED:
            found.append((name, "its steps are not yet drafted"))
    return found


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back
def standing_sent_back(text):
    """Whether a design stands sent back from its last apply, whose changes the project keeps until it applies again
    or is abandoned."""
    entries = log_entries(text)
    return (any(e[0] == "apply" for e in entries) and not over_applied(entries) and not is_applying(text)
            and dict(opening_fields(header_text(text))).get("Status") != "abandoned")


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read
# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def check_cited_headings(proposal):
    """--check-cited-headings: each heading a proposal refers to resolved against the files as they stood before its
    apply. Those are the files as they stand, or, while the design is applying or a send-back's changes stand kept in
    the project, its own or another design's, the files at the last commit. A design sent back has each Area its
    current major version's research assessed read among its references; -> 1 where one is broken, 2 where none is
    referred to."""
    root, kept, extra = Path.cwd(), (), ""
    if Path(proposal).is_file() and is_design(Path(proposal)):
        root = repo_root()
        text = read(Path(proposal)).replace("\r\n", "\n")
        text = review_text(text)
        entries, rebuilding = log_entries(text), standing_sent_back(text)
        writing = (is_applying(text) or rebuilding
                   or any(standing_sent_back(t) for _, _, _, t in read_designs(Path(proposal).resolve().parent)))
        kept = tuple(uncommitted_changes(root)) if writing else ()
        if kept and rebuilding:
            extra = "\n".join(a.get("Area", "") for i in read_entries(entries, steer_changes(text), Path(proposal))
                              for a in load_report(Path(proposal), entries[i][0], entries[i][1])["records"]["Read Assessments"])
    try:
        results = check_citations(proposal, root, kept, extra)
        if is_design(Path(proposal)) and any(d.get("selector") for step in read_steps(text) or [] for d in step["drafts"]):
            for problem in draft_problems(proposal, text, root):
                results.append((False, str(proposal), "keyed Draft", problem))
    except OSError as exc:
        sys.stderr.write("cannot read proposal: %s\n" % exc)
        return 2
    if not results:
        sys.stderr.write("no cross-file references found\n")
        return 2
    print("== check-cited-headings")
    width, failed = max(len(p) for _, p, _, _ in results), 0
    for ok, path, target, note in results:
        if not ok:
            failed += 1
        print("%-9s %-*s  § %s" % ("ok" if ok else "BROKEN", width, path, target))
        if note:
            print("%s\\- %s" % (" " * 10, note))
    print("%d reference%s, %d broken\n" % (len(results), "" if len(results) == 1 else "s", failed))
    return 1 if failed else 0


def check_design_form(value):
    design = design_file(value)
    return 2 if design is None else report("check-design-form " + design.stem, check_form(design))


def check_scope_of_steps(value):
    """--check-scope DESIGN: the places the design's steps' What names against the bound of its Scope; -> 1 where one
    lies outside it, 0 where none does, 2 where the design is not found."""
    design = design_file(value)
    return 2 if design is None else report("check-scope " + design.stem, check_scope(design, Path.cwd()))


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
STEER_CITED = re.compile(r"§ Steering Decisions \[Name: ([^\]]+)\]")


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def item_citation_problems(text):
    """The Out of Scope check a design's record is held to: each item of the design's Out of Scope, a list item opening
    at the line's start, names a steer of its Steering Decisions whose Changes holds `Out of Scope item`, read of this
    design alone. Of the working files, it names by path the one its work goes to and no other: another design in a
    plans folder, or the list of follow-ups."""
    changes, own = steer_changes(text), dict(opening_fields(header_text(text))).get("Name", "")
    out = []
    for item in re.split(r"(?m)^- ", section(text, "Out of Scope") or "")[1:]:
        lead = item.split("\n")[0].strip()[:80]
        if not any(OUT_OF_SCOPE_ITEM in changes_parts(changes.get(n.strip())) for n in STEER_CITED.findall(item)):
            out.append("its Out of Scope item %s names no steer whose Changes holds `%s`" % (lead, OUT_OF_SCOPE_ITEM))
        # the design's own path, as an item may name its steer by it, names no other file
        named_files = list(dict.fromkeys(p for p in what_paths(item) if is_working_file(p)
                                         and not (a_design(p) and PurePosixPath(p).stem == own)))
        taking = [p for p in named_files if p == follow_ups.PATH.as_posix() or a_design(p)]
        out += ["its Out of Scope item %s names the working file %s, to which no work goes" % (lead, p)
                for p in named_files if p not in taking]
        if len(taking) > 1:
            out.append("its Out of Scope item %s names %s, where its work goes to one" % (lead, " and ".join(taking)))
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
HISTORY = "history-started"
ACTIVITY = "Activity"
VALIDATIONS = ("validation-passed", "validation-failed", "validation-interrupted")
AUTHORIZED = {"direct-edit": "change-authorized", "branch-created": "branch-authorized",
              "commit-failed": "commit-authorized", "committed": "commit-authorized",
              "design-spawned": "handoff-chosen", "follow-up-logged": "handoff-chosen",
              "handoff-updated": "handoff-chosen", "feedback-resolved": "feedback-received",
              "review-stopped": "review-started", "step-back-choice": "step-back"}
APPLY_ACTIVITY = {"result-reviewed", "feedback-received", "commit-authorized", "change-authorized",
                  "review-requested", "applied-without-commit"}


def activity_fields(subject, value=None):
    data = {"subject": subject}
    if value is not None:
        data["value"] = value
    return [(ACTIVITY, json.dumps(data, ensure_ascii=False, separators=(",", ":")))]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records
def valued_activities():
    """-> {kind: whether its Activity holds a value}, from the canon's table of what each kind's Activity records."""
    header, rows = canon_table((LOG_HOME[0], "Design Log Entry § What an Activity Records"), "Entry Kind", "Value")
    at = header.index("Value")
    return {row[0].strip("`"): row[at] != "none" for row in rows}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def activity_data(fields):
    """-> an entry's Activity, {} where it holds none or one out of its form: a `subject`, and a `value` of one
    string or a list of them where its kind gives it one."""
    try:
        data = json.loads(fields.get(ACTIVITY, "null"))
    except ValueError:
        return {}
    if not isinstance(data, dict) or set(data) - {"subject", "value"}:
        return {}
    subject, value = data.get("subject"), data.get("value", "")
    if not isinstance(subject, str) or not subject.strip():
        return {}
    if "value" in data:
        parts = value if isinstance(value, list) else [value]
        if not parts or not all(isinstance(v, str) and v.strip() for v in parts):
            return {}
    return data


def activity_progress(entries, changes):
    """Use None for a milestone the earlier form cannot establish."""
    agreed, drafted = (None, None) if entries else (False, False)
    for entry in entries:
        kind, _, fields = entry
        if starts_major(entry) or material(entry, changes) or kind == "frame-invalidated":
            agreed = drafted = False
        elif kind == HISTORY:
            initial = activity_data(fields).get("value", [])
            if isinstance(initial, list) and len(initial) >= 3:
                agreed, drafted = ({"yes": True, "no": False}.get(v) for v in initial[:2])
        elif kind == "frame-agreed":
            if agreed is not True:
                drafted = False
            agreed = True
        elif kind == "drafting-finished" and agreed is True:
            drafted = True
    return agreed, drafted


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
BASIS = "Review Basis"


def review_stage(text, *, self_review=False):
    entries = log_entries(text)
    if not any(k == HISTORY for k, _, _ in entries) or over_applied(entries):
        return None
    agreed, drafted = activity_progress(entries, steer_changes(text))
    if agreed is not True:
        return "proposal"
    # The builder checks the written steps before recording drafting completion.
    return "steps" if drafted or self_review else "drafting"


def launch_stage(entries, assignment):
    """A returning report answers the assignment it received, even after withdrawal."""
    stopped = set()
    for kind, _, fields in reversed(entries):
        if kind == "review-stopped":
            stopped.add(activity_data(fields).get("subject"))
        elif (kind == "review-started" and fields["Entry"] not in stopped
              and activity_data(fields).get("subject") == assignment):
            return fields.get(BASIS, "").partition(":")[0] or None
    return None


def review_text(text, stage=None):
    """Keep earlier steps on disk while reviewing a replacement proposal."""
    if (stage or review_stage(text)) == "proposal":
        body = section(text, "Design Plan Steps")
        if body is not None:
            start = part_span(text, "Design Plan Steps")[1]
            return text[:start] + "\n" + NOT_YET_DRAFTED + "\n\n" + text[start + len(body):]
    return text


def review_basis(text, stage):
    fields = ("The Problem", "Design Goals", "The Design Frame", "Out of Scope", IMPACT)
    digest = hashlib.sha256(json.dumps([section(text, key) for key in fields]).encode()).hexdigest()
    if stage == "steps":
        digest += ":" + hashlib.sha256((section(text, "Design Plan Steps") or "").encode()).hexdigest()
    else:
        digest += "+" + proposal_decisions(text)
    return stage + ":" + digest


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def withdraws_reading(kind, fields):
    """Both validation and launch lose their reading when this revision changes."""
    return kind in ("frame-invalidated", "plan-change") or bool(fields.get("Diagnosis"))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def review_evidence(design, entries, changes):
    """Replay each launch against its own reading. A late settlement cannot revive superseded work."""
    checked = validated = settled = agreement = None
    launches, errors = {}, []
    for entry in entries:
        kind, n, fields = entry
        key, basis = fields["Entry"], fields.get(BASIS)
        if starts_major(entry) or material(entry, changes) or kind == "frame-invalidated":
            agreement = None
        if (starts_major(entry) or material(entry, changes) or withdraws_reading(kind, fields)
                or (kind == "entered" and fields.get("Reason") != "taken up")
                or kind in ("apply", "another-round", "steer")):
            checked = validated = settled = None
            launches.clear()
        if kind == "frame-agreed" and basis:
            if agreement != basis:
                if settled != basis or not basis.startswith("proposal:"):
                    errors.append(f"{key}: current proposal needs completed independent review")
                checked = validated = settled = None
                agreement = basis
        if kind == "self-review" and basis:
            rep = load_report(design, kind, n)
            path = report_file(design, kind, n)
            output = section(read(path), "Script Output") if path.is_file() else None
            if "Review Basis: " + basis not in (output or "").splitlines():
                errors.append(f"{key}: self-review belongs to different work")
            complete = (STOPPED_AT not in rep["title"] and GOAL_COMPARISON in rep["title"]
                        and FRAME_COMPARISON in rep["title"] and report_ending(rep) != CUT_SHORT)
            checked = basis if complete else None
            launches.clear()
            validated = None
            # Proving an unchanged decision preserves its independent reading.
            if checked != settled:
                settled = None
        if kind == "validation-passed" and basis and basis == checked:
            validated = basis
        if kind in ("validation-failed", "validation-interrupted"):
            validated = settled = None
        if kind == "review-started" and basis:
            if validated != basis:
                errors.append(f"{key}: current self-review followed by successful validation required")
            launches[activity_data(fields).get("subject")] = (key, basis)
            settled = None
        if kind == "review-stopped":
            launches = {k: v for k, v in launches.items() if v[0] != activity_data(fields).get("subject")}
        if kind == "adversarial-review" and key in launches:
            _, launch = launches.pop(key)
            rep = load_report(design, kind, n)
            if (launch == validated and STOPPED_AT not in rep["title"] and GOAL_COMPARISON in rep["title"]
                    and FRAME_COMPARISON in rep["title"] and report_ending(rep) == OWN_SETTLING
                    and fields.get("Design Flaws") == "0"):
                settled = launch
    return errors, agreement, settled


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def destination_records(design, destination):
    """Read only the named record, using the source design's naming convention."""
    parent = design.parent
    found = {}
    for folder in parent.parent.iterdir():
        if folder.name not in ("design-specs", "implement-specs"):
            continue
        for path in folder.glob("*.md"):
            if path != design and rename(path.stem, folder.name, parent.name) == destination:
                found["design-spawned"] = read(path)
    follow = parent.parent.parent / "follow-ups.md"
    if follow.is_file():
        matches = [item for item in follow_ups.read_items(follow) if item.name == destination]
        if len(matches) == 1:
            found["follow-up-logged"] = follow_ups.item_revision(matches[0])
    return found


def linked_activities(design):
    """Stable identities for existing linked records, including archived children."""
    links = set()
    parent = design.parent
    for folder in parent.parent.iterdir():
        if not folder.is_dir():
            continue
        for catalog in (folder, folder / "archive"):
            for path in catalog.glob("*.md"):
                if path == design:
                    continue
                source_text = read(path)
                end = next((h.line - 1 for h in reading.headings(source_text) if h.level == 2), None)
                header = "\n".join(source_text.splitlines()[:end])
                source = re.search(r"^\*\*Spawned By:\*\*\s*([^\s\\]+)", header, re.M)
                if source and rename(source[1], folder.name, parent.name) == design.stem:
                    links.add("design-spawned:" + rename(path.stem, folder.name, parent.name))
    follow = parent.parent.parent / "follow-ups.md"
    if follow.is_file():
        for item in follow_ups.read_items(follow):
            if follow_ups.mentions(item, design.stem):
                links.add("follow-up-logged:" + item.name)
    for kind in REVIEWS:
        for path in (design_folder(design) / "reports" / kind).glob("*.md"):
            if path.stem.isdigit():
                links.add("review-started:" + kind + "-" + path.stem)
    return links


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Earlier Log Establishes
def earlier_entry(entry, changes):
    """-> what a log entry records, in the words the canon's table of what an earlier log establishes gives it."""
    kind, _, fields = entry
    if starts_major(entry):
        return "a design reassessment"
    if material(entry, changes):
        return "a set of steers changing the goals or the frame"
    if kind == "entered" and fields.get("Reason") in SENT_BACK:
        return "a send-back"
    return {AUTOPILOT_ENABLED: "an enabling of the autopilot", "plan-approval": "a plan's approval", "apply": "an apply",
            REVIEWS[0]: "an adversarial review"}.get(kind, "any other")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Earlier Log Establishes
def proves_what_stands(design, entries, i, changes):
    """Whether the log shows that the adversarial review whose entry stands at index i read a complete draft and began
    after every earlier entry withdrawing what was agreed: a design reassessment, a send-back or a set of steers
    changing the goals or the frame. Its start shows it, where a `review-started` entry names it. With no start, the
    version its work read shows it: a version the design first held at or after the last withdrawing entry. Where the
    review's report stands and gives no version, its entry's version is the one it was appended at, which shows
    nothing. A review with no withdrawing entry before it began after each of them. A review of a proposal read no
    complete draft."""
    kind, n, fields = entries[i]
    start = next((j for j in range(i - 1, -1, -1) if entries[j][0] == "review-started"
                  and activity_data(entries[j][2]).get("subject") == f"{kind}-{n}"), None)
    if start is not None and entries[start][2].get(BASIS, "").startswith("proposal:"):
        return False
    withdrawn = [j for j, e in enumerate(entries[:i]) if starts_major(e) or material(e, changes)
                 or (e[0] == "entered" and e[2].get("Reason") in SENT_BACK)]
    if not withdrawn:
        return True
    if start is not None:
        return start > withdrawn[-1]
    if report_file(design, kind, n).is_file() and report_version(load_report(design, kind, n)) is None:
        return False
    held = versions(entries, changes)
    return entry_version(entries[i]) > (held[withdrawn[-1] - 1] if withdrawn[-1] else FIRST_VERSION)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Earlier Log Establishes
def history_fields(design, text):
    """-> the fields of the `history-started` entry a design's log takes: whether its goals and frame are agreed and
    whether its steps are drafted, each worked out entry by entry by the canon's table of what an earlier log
    establishes, or `no` at a design's creation; the last entry setting either, one leaving both as they stood passed
    over; the current revision; and the identity
    of each linked design, follow-up and report already present."""
    entries, changes = log_entries(text), steer_changes(text)
    agreed, drafted = ("unknown", "unknown") if entries else ("no", "no")
    proof = "earlier history" if entries else "new design"
    if entries:
        table = draft_decision_table("What an Earlier Log Establishes", LOG_HOME[0], level=3)
    for i, entry in enumerate(entries):
        records = earlier_entry(entry, changes)
        if records == "any other":
            continue
        facts = {"The entry": records,
                 "Proves what stands?": records == "an adversarial review" and proves_what_stands(design, entries, i, changes)}
        row = constructs.evaluate(*table, ["Goals and Frame Agreed", "Steps Drafted"], facts)
        said = (row["Goals and Frame Agreed"], row["Steps Drafted"])
        if all(value == "as it stood" for value in said):
            continue
        agreed, drafted = (stood if value == "as it stood" else value.strip("`") for stood, value in zip((agreed, drafted), said))
        proof = f"{entry[0]}-{entry[1]}"
    previous = entries[-1][2]["Entry"] if entries else "none"
    baseline = last_commit(repo_root()) or "none"
    return activity_fields(previous, [agreed, drafted, proof, "revision:" + baseline, *sorted(linked_activities(design))])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entry kinds of the builder's own two readings of the plan
READINGS = ("design-refactor-refine", "self-review")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def plan_digest(text):
    """Keep nested field names and examples. Exclude only header bookkeeping and the log."""
    lines = text.split("\n")
    dropping = False
    header = True
    kept = []
    headings = {n: title for title, n in level_two(text)}
    for i, line in enumerate(lines):
        if i in headings:
            header = False
            dropping = headings[i] == LOG
        if not dropping and not (header and re.match(r"\*\*(Status|Version|Validated):\*\*", line)):
            kept.append(line)
    return content_hash("\n".join(kept), leave_out=(), leave_out_sections=())


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reading_before(entries, wanted):
    """Use only the latest reading of the current revision in this phase."""
    applied = over_applied(entries)
    for i in range(len(entries) - 1, phase_start(entries, applied) - 1, -1):
        kind, n, fields = entries[i]
        if kind == wanted:
            data = activity_data(fields)
            value = data.get("value")
            if data.get("subject") == f"{kind}-{n}" and isinstance(value, str) and not value.startswith("failed:"):
                return i, [fields["Entry"], value]
            break
        if withdraws_reading(kind, fields) or kind in (HISTORY, "design-refactor-refine", "frame-agreed"):
            break
    return None, None


def review_digest(kind, entries):
    if kind == "self-review" and not over_applied(entries):
        _, proof = reading_before(entries, READINGS[0])
        return proof and proof[1]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def launch_proof(design, text, entries, subject):
    applied = over_applied(entries)
    kind = REVIEWS[int(applied)]
    n = next_count(text, kind)
    if subject != f"{kind}-{n}":
        return None
    i, proof = reading_before(entries, "self-review")
    if not proof:
        return None
    path = report_file(design, "self-review", entries[i][1])
    if applied:
        if applied_reading_problems(design, text, entries) or report_stamp(read(path)) != proof[1]:
            return None
    else:
        stage = review_stage(text)
        if stage not in ("proposal", "steps") or entries[i][2].get(BASIS) != review_basis(text, stage):
            return None
        if stage == "proposal":
            if proof[1] != review_basis(text, stage):
                return None
        elif proof[1] != plan_digest(text) or proof[1] != review_digest("self-review", entries[:i]):
            return None
        if not path.is_file() or stamp_problems(repo_root(), text, "self-review", entries[:i], path):
            return None
    return proof


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def run_limit(name):
    body = canon_texts()["specs/methodology/design-workflow/order-of-a-designs-work.md"]
    fact = body.split("**Name:** " + name + " run length", 1)[1].split("\n\n", 1)[0]
    return int(fact.split("**Initial Value:**", 1)[1].split()[0])


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply
def reached_the_commit(entries, design=None):
    """Infer an unrecorded move to awaiting the commit from an apply and its settlements."""
    approved = bypassed = triaged = False
    required = set()
    if design is not None and Path(design).is_file():
        required = audit_types(repo_root(), read(design))
    held, last = set(), {}
    for kind, number, fields in entries:
        key, data = fields.get("Entry", f"{kind}-{number}"), activity_data(fields)
        if kind == "steer":
            return False
        if kind in (*AUDITS, REVIEWS[1], "self-review"):
            if fields.get("Design Flaws", "0") != "0":
                return False
            if fields.get("Implementation Flaws", "0") != "0":
                settlements = load_report(design, kind, number)["settlements"] if design else []
                if not settlements or any(s.get("Lies In") == "the design plan" for s in settlements):
                    return False
        if kind == "result-reviewed":
            approved = data.get("value") == "approved"
        elif kind == "feedback-received":
            held.add(key)
        elif kind == "feedback-resolved":
            held.discard(data.get("subject"))
        elif kind in (REQUEST, BYPASS, UNFINISHED_CALL, *AUDIT_OUTCOMES, *AUDITS):
            last[fields.get("Audit")] = kind
            bypassed = kind == BYPASS
            triaged = kind in AUDITS and fields.get("Led To") == "proving the fixes"
        elif (kind == "self-review" and triaged and not held and fields.get("Implementation Flaws", "0") == "0"
              and not str(data.get("value", "")).startswith("failed:")):
            if required <= last.keys() and all(k == BYPASS or k in AUDITS for k in last.values()):
                return True
        if approved and bypassed and not held and required <= last.keys() and all(k == BYPASS or k in AUDITS for k in last.values()):
            return True
    return False


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length
def step_back_due(entries, blocked=False, design=None):
    counts = [0, 0]
    due = approval = False
    active = False
    waiting = None
    limits = None
    sent_back, from_send_backs = 0, False
    applied = None
    for at, entry in enumerate(entries):
        kind, _, fields = entry
        if kind == "apply":
            applied = at
        elif kind == "entered" and applied is not None:
            if reached_the_commit(entries[applied + 1:at], design):
                sent_back = 0
            applied = None
        if starts_major(entry) or kind == "step-back":
            if from_send_backs and kind == "step-back":
                sent_back = 0
            else:
                counts = [0, 0]
                due = False
            from_send_backs = False
            waiting = fields["Entry"] if kind == "step-back" else None
            approval = active = False
        elif kind == "abandonment-chosen":
            due, from_send_backs, waiting = False, False, None
        elif kind == "step-back-choice" and activity_data(fields).get("subject") == waiting:
            waiting = None
        elif kind in ("committed", "applied-without-commit", "commit-authorized") or fields.get("Led To") == "awaiting the commit":
            sent_back = 0
        elif kind in ("review-started", "review-stopped", "entered"):
            if kind == "entered":
                reason = fields.get("Reason")
                if reason in SENT_BACK and reason != "sent back for a dependency":
                    sent_back += 1
                if reason in ("sent back to the step back", "sent back to reassess") or (
                        reason == "sent back" and sent_back >= run_limit("send-back")):
                    from_send_backs = True
            active = kind == "review-started"
            approval = False
        elif kind == "plan-approval":
            approval = active
        elif kind == REVIEWS[0]:
            if limits is None:
                limits = [run_limit("design flaw"), run_limit("implementation flaw")]
            for j, key in enumerate(("Design Flaws", "Implementation Flaws")):
                counts[j] = counts[j] + 1 if fields.get(key, "0") != "0" else 0
            if any(n >= limit for n, limit in zip(counts, limits)):
                table = draft_decision_table("A Run at Its Length", "specs/methodology/design-workflow/design-refactor-refine.md")
                facts = {"The run": "a run of flaws", "Blocked?": blocked, "Approval ended the round?": approval}
                due |= constructs.evaluate(*table, ["Follows"], facts)["Follows"] == "the step back"
            approval = active = False
    return due or from_send_backs or waiting is not None


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def dependency_named(text):
    field = field_of(header_text(text), DEPENDS_ON)
    return bool(field and named(record_types.value_of(field)))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def already_reported(design, subject):
    """Whether the report the assignment a launch names would write already exists."""
    kind, _, n = str(subject or "").rpartition("-")
    return kind in REVIEWS and n.isdigit() and report_file(design, kind, int(n)).exists()


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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
        key, data = fields.get("Entry"), activity_data(fields)
        subject, value = data.get("subject"), data.get("value")
        problems = []
        if kind == "review-started" and isinstance(subject, str):
            if (subject in self.open or any(f.get("Entry") == subject for _, _, f in prior)
                    or not re.fullmatch(r"(adversarial|post-apply)-review-[1-9]\d*", subject)):
                problems.append(f"{key}: invalid or already active review assignment")
            _, proof = reading_before(prior, "self-review")
            # Older starts recorded the assignment alone. Preserve their observed order
            # without granting that reading a digest usable for a new dispatch.
            phase = phase_start(prior, over_applied(prior))
            previous = next((f for k, _, f in reversed(prior[phase:]) if k in (*READINGS, "plan-change")), {})
            legacy = (value is None and ACTIVITY not in previous and previous.get("Entry", "").startswith("self-review-")
                      and previous.get("Design Version") == fields.get("Design Version"))
            earned = (legacy or (proof and value == proof)) and not step_back_due(prior, self.blocked, self.design)
            self.open[subject] = (key, bool(earned))
        elif kind == "review-stopped" and data:
            assignment = next((a for a, launch in self.open.items() if launch[0] == subject), None)
            if assignment is None:
                problems.append(f"{key}: no live launch for {subject}")
            else:
                del self.open[assignment]
        elif kind in REVIEWS:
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def lapse_undecided(entries, blocked=False, design=None):
    """Whether a review of the design has lapsed and the user has not yet acknowledged the lapse, or not yet chosen how
    to proceed. A log with no history boundary shows no lapse."""
    start = next((i for i, e in enumerate(entries) if e[0] == HISTORY), None)
    if start is None:
        return False
    values = activity_data(entries[start][2]).get("value")
    launches = Launches(blocked, values[3:] if isinstance(values, list) else (), design)
    for i in range(start + 1, len(entries)):
        launches.read(entries[:i], entries[i])
    return bool(launches.lapses or launches.acknowledged)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def readiness(entries, launch, proof, blocked=False, reported=False, design=None):
    """-> the Action the canon's table gives an attempted revision, or an attempted launch: proof is the current
    self-review qualifying the launch, and reported is whether its assignment's report already exists."""
    table = draft_decision_table("Readiness for Review", LOG_HOME[0], level=3)
    facts = {"Stop due or unanswered?": step_back_due(entries, blocked, design), "Launch?": launch,
             "Lapse undecided?": lapse_undecided(entries, blocked, design), "Already reported?": reported,
             "Current self-review?": bool(proof)}
    return constructs.evaluate(*table, ["Action"], facts)["Action"]


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def proposal_with_prior_sources(text, evidence):
    """Restore only the assessment lists. Leave each area, its combined impact and all decisions byte-for-byte intact."""
    body = frame_parts(text).get(AREAS)
    records = records_read(body)
    if not records or text.count(body) != 1:
        return None
    lines = body.split("\n")
    for record in reversed(records):
        fields = values_of(record)
        items = fields.get("Assessments", {}).get("items")
        if not items or "Area" not in fields:
            return None
        place = place_of(str(record_types.value_of(fields["Area"])))
        sources = []
        for goal, (impact, path) in own_at(evidence, place).items():
            if not impact - {"none"}:
                continue
            if not isinstance(path, str):
                return None  # No unique original ordering for a joint attribution.
            sources.append(f"      - **Goal:** {goal} \\\n        **Report:** `{path}`")
        if not sources:
            return None
        lines[items[0]["line"]:items[-1]["lines"][-1] + 1] = ["\n\n".join(sources)]
    return text.replace(body, "\n".join(lines), 1)


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def corroborates_agreement(design, text, entries, changes, agreement):
    """Replay the research available at agreement. Full review and launch checks still use the current reading."""
    end = next((i for i in reversed(range(len(entries))) if entries[i][0] == "frame-agreed"
                and entries[i][2].get(BASIS) == agreement), None)
    if end is None or not any(k == JUDGMENT for k, _, _ in entries[end + 1:]):
        return False
    plan = read_plan(text)
    if lineage_problems(design, text, plan):
        return False
    evidence, _, problems = admitted_research(design, text, plan)
    if problems:
        return False
    prior = entries[:end]
    reports = []
    for i in read_entries(prior, changes, design):
        kind, number, _ = prior[i]
        path = rel_to(report_file(design, kind, number), repo_root())
        reports.append((path, load_report(design, kind, number)))
    fold_verdicts(plan, reports, evidence)
    original = proposal_with_prior_sources(text, evidence)
    return original_agreement_matches(original, agreement)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def activity_problems(design, text, *, external=True, appending=None, for_review=False):
    entries, changes = log_entries(text), steer_changes(text)
    blocked = dependency_named(text)
    start = next((i for i, e in enumerate(entries) if e[0] == HISTORY), None)
    if start is None:
        if step_back_due(entries, blocked, design):
            return ["step back required: await the user's choice"]
        if any(e[0] in VALIDATIONS or e[0] in ("frame-agreed", "drafting-finished", "applied-reading", "frame-change", "inventory-started") for e in entries):
            return ["missing history boundary"]
        return []
    first = activity_data(entries[start][2])
    values = first.get("value")
    previous = entries[start - 1][2]["Entry"] if start else "none"
    if (first.get("subject") != previous or not isinstance(values, list) or len(values) < 3
            or any(x not in ("yes", "no", "unknown") for x in values[:2])):
        return ["invalid history boundary or initial milestones"]
    expected = set(values[3:])
    seen, used, problems, attempts = {}, set(), [], {}
    problems.extend(diagnosis_gaps(entries[start:], appending))
    pending_frames = []
    try:
        pending_frames = inventory_queue(entries, changes)
        check_issue_history(design, text, entries, appending)
    except (KeyError, TypeError, ValueError, OSError) as exc:
        problems.append("cannot establish decision history: " + str(exc))
    errors, agreement, _ = review_evidence(design, entries[start:], changes)
    problems.extend(errors)
    if (agreement and not pending_frames and not over_applied(entries) and agreement != review_basis(text, "proposal")
            and not agreement_stands(design, text, entries, changes, agreement)):
        problems.append("proposal changed since agreement, record frame invalidation")
    current = next((e[2]["Entry"] for e in reversed(entries[:start]) if e[0] == "apply"), None)
    agreements = activity_progress(entries[:start + 1], changes)
    permission, abandoned, finished = None, False, False
    accepted, pending, placements = False, set(), {}
    launches = Launches(blocked, expected, design)
    step_back = answer = chosen = None
    kinds, valued = log_type()[2], valued_activities()
    for index, entry in enumerate(entries[start + 1:], start + 1):
        kind, _, fields = entry
        key, data = fields["Entry"], activity_data(fields)
        subject, value = data.get("subject"), data.get("value")
        if kind == HISTORY:
            problems.append("history already started")
        if ACTIVITY in kinds.get(kind, ()) and not data and not (kind in READINGS and ACTIVITY not in fields):
            problems.append(f"{key}: invalid or missing Activity")
            continue
        if kind in {"drafting-finished", "autopilot-enabled", "plan-approval", "plan-change"} and agreements[0] is not True:
            problems.append(f"{key}: current frame agreement missing or unknown")
        # an older launch recorded its assignment alone, and Launches judges what proves each launch
        if data and valued.get(kind) and not value and kind != "review-started":
            problems.append(f"{key}: missing activity detail")
        if valued.get(kind) is False and "value" in data:
            problems.append(f"{key}: an activity detail its kind does not take")
        if kind == "audit-repeated":
            last = {e[2].get("Audit"): e[2]["Entry"] for e in entries[:index] if e[0] == REQUEST}
            if subject not in last.values():
                problems.append(f"{key}: not the last {REQUEST} entry of an audit: {subject}")
        proposal_launch = (kind == "review-started" and agreements[0] is not True
                           and fields.get(BASIS, "").startswith("proposal:") and str(subject).startswith("adversarial-review-"))
        if kind in ("plan-approval", "review-started", "apply-authorized") and not proposal_launch and agreements[1] is not True:
            problems.append(f"{key}: current drafting completion missing or unknown")
        if kind == "branch-authorized" and (not isinstance(value, str) or not re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", value)):
            problems.append(f"{key}: expected a full base commit ID")
        if kind == "handoff-chosen" and not isinstance(value, str):
            problems.append(f"{key}: expected one destination")
        if kind == "result-reviewed" and value not in ("approved", "another round", "feedback"):
            problems.append(f"{key}: invalid applied result answer")
        if kind == "step-back":
            step_back, answer = key, None
        elif kind == "step-back-choice":
            if not is_apply_choice(value) and value not in ("design reassessment", "approved", "steer"):
                problems.append(f"{key}: invalid step-back answer")
            if subject != step_back:
                problems.append(f"{key}: choice for a different step back")
            else:
                answer, chosen = value, key
        elif kind == DESIGN_REASSESSMENT and fields.get(CAUSE, "").startswith(STEP_BACK + ":"):
            if answer != "design reassessment":
                problems.append(f"{key}: missing reassessment choice for {step_back}")
            step_back = answer = None
        if kind == "feedback-received":
            pending.add(key)
        elif kind == "feedback-resolved":
            pending.discard(subject)
        if kind in ("entered", "abandoned", "apply", "result-reviewed", "commit-authorized",
                    "applied-without-commit", "committed") and (kind != "result-reviewed" or value == "approved") and pending:
            problems.append(f"{key}: unresolved feedback {', '.join(sorted(pending))}")
        if kind == "result-reviewed":
            accepted = value == "approved"
        elif kind in ("entered", "apply", "feedback-received", "review-requested", "direct-edit", "user-edit"):
            accepted = False
        if kind in ("commit-authorized", "committed", "applied-without-commit") and not accepted:
            problems.append(f"{key}: missing applied result approval for {current}")
        if kind in ("drafting-finished", "frame-agreed") and not agreed_before(entries, index):
            problems.append(f"{key}: goals not agreed")
        if kind in ("frame-agreed", "drafting-finished", "frame-invalidated") or starts_major(entry) or material(entry, changes):
            agreements = activity_progress(entries[:index + 1], changes)
        if starts_major(entry) or material(entry, changes) or kind == "frame-invalidated":
            permission = None
        if kind == "plan-approval" and over_applied(entries[:index]):
            problems.append(f"{key}: a plan is approved before its apply, never during it")
        if kind in ("apply-authorized", "apply"):
            # a send-back takes the design to in-progress, and only an approved design moves into applying
            since = max([major_start(entries[:index])] + [i + 1 for i, e in enumerate(entries[:index]) if e[0] == "entered"])
            if not any(e[0] == "plan-approval" for e in entries[since:index]):
                problems.append(f"{key}: no plan-approval before it in the design's current major version and since its "
                                "last entered entry")
        if kind == "apply-authorized":
            permission = key
        elif kind == "apply":
            if not permission:
                problems.append(f"{key}: missing apply authorization")
            current, permission, finished = key, None, False
        elif kind == "entered":
            current, permission = None, None
        if kind in APPLY_ACTIVITY and subject != current:
            problems.append(f"{key}: expected current apply {current}")
        if kind in AUTHORIZED:
            origin = seen.get(subject)
            if not origin or origin[0] != AUTHORIZED[kind] or subject in used:
                problems.append(f"{key}: missing or reused {AUTHORIZED[kind]} for {subject}")
            else:
                origin_data = activity_data(origin[2])
                if kind == "branch-created" and value != [origin_data["subject"], origin_data.get("value")]:
                    problems.append(f"{key}: branch or starting revision differs from {subject}")
                if origin[0] == "handoff-chosen":
                    if origin_data.get("value") != value or not isinstance(value, str):
                        problems.append(f"{key}: destination differs from {subject}")
                    placements[subject] = [key, origin_data.get("subject"), value]
                if origin[0] in APPLY_ACTIVITY and origin_data.get("subject") != current:
                    problems.append(f"{key}: authorization belongs to another apply")
                if kind == "direct-edit":
                    approved = origin_data.get("value", [])
                    allowed = approved if isinstance(approved, list) else approved.split(";")
                    if {p.strip() for p in allowed} != {p.strip() for p in fields.get("Places", "").split(";")}:
                        problems.append(f"{key}: edit outside the authorized places")
                if kind == "committed":
                    offered = origin_data.get("value")
                    if not isinstance(offered, str) or not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40,64}", value):
                        problems.append(f"{key}: missing offered or committed revision")
                    elif external:
                        result = subprocess.run(["git", "show", "-s", "--format=%T", value], cwd=repo_root(),
                                                capture_output=True, text=True, **NO_WINDOW)
                        if result.returncode or result.stdout.strip() != offered or "revision:" + value in expected:
                            problems.append(f"{key}: commit does not match the authorized tree")
                if kind != "commit-failed":
                    used.add(subject)
        if kind in VALIDATIONS:
            if subject not in ("review", "approval") or not isinstance(value, str) or value in attempts:
                problems.append(f"{key}: invalid or repeated validation attempt")
            else:
                attempts[value] = (subject, kind, fields.get(BASIS))
        if kind in ("design-spawned", "follow-up-logged"):
            if not isinstance(value, str):
                problems.append(f"{key}: missing destination")
            else:
                expected.add(kind + ":" + value)
        problems.extend(launches.read(entries[:index], entry))
        if kind in REVIEWS:
            expected.add("review-started:" + key)
        if kind == "abandoned":
            abandoned = True
            if not any(e[0] == "abandonment-chosen" for e in seen.values()):
                problems.append(f"{key}: missing abandonment decision")
        if kind in ("committed", "applied-without-commit"):
            finished = kind
        seen[key] = entry
    if appending in (None, "review-started", "frame-agreed", "plan-approval", "apply", "result-reviewed", "commit-authorized",
                     "committed", "applied-without-commit", "apply-authorized", *VALIDATIONS):
        problems.extend(f"{key}: missing review launch proof, user acknowledgement required" for key in sorted(launches.lapses))
        problems.extend(f"{key}: user decision required after acknowledgement" for key in launches.acknowledged)
        if not for_review and appending not in ("review-started", *VALIDATIONS):
            # Entering the next apply still answers for the plan. Its review comes after writing.
            review = REVIEWS[int(current is not None and appending != "apply")]
            if review in launches.repeat:
                problems.append(f"repeat {review} before approval")
    if appending in (None, "apply-authorized", "apply", "committed", "applied-without-commit") and step_back_due(entries, blocked, design):
        problems.append("step back required: await the user's choice")
    if external:
        expected.update("review-started:" + key for key in launches.open)
        for receipt in (design_folder(design) / "scratch" / "placements").glob("*.json"):
            if placements.get(receipt.stem) != json.loads(read(receipt)):
                problems.append("missing or changed handoff for " + receipt.stem)
        for path in validation_folder(design).glob("*.recorded"):
            if path.stem not in attempts:
                problems.append("missing validation result for " + path.stem)
            else:
                saved = json.loads(read(path))
                outcome = saved.get("outcome", "interrupted")
                proof = saved.get("basis") if outcome == "passed" else None
                if attempts[path.stem] != (saved.get("purpose"), "validation-" + outcome, proof):
                    problems.append("conflicting validation result for " + path.stem)
        actual = linked_activities(design)
        for decision, (event, _, record) in seen.items():
            if event != "handoff-chosen" or decision in placements:
                continue
            baseline = design_folder(design) / "scratch" / "destinations" / (decision + ".json")
            data = activity_data(record)
            if baseline.is_file() and isinstance(data.get("value"), str):
                before = json.loads(read(baseline))
                after = destination_records(design, data["value"])
                work = data["subject"]
                if (before.get("approved") and before["approved"] == after.get("follow-up-logged")
                        or any(k == "design-spawned" and k in before and body.count(work) > before[k].count(work)
                               for k, body in after.items())):
                    problems.append("missing handoff update for " + decision)
        for decision, (entry, work, destination) in placements.items():
            if not isinstance(destination, str):
                continue
            occurrence = entry.rsplit("-", 1)[0] + ":" + destination
            receipt = design_folder(design) / "scratch" / "placements" / (decision + ".json")
            if entry.startswith("handoff-updated-"):
                baseline = design_folder(design) / "scratch" / "destinations" / (decision + ".json")
                if baseline.is_file() and "approved" in json.loads(read(baseline)):
                    expected.add("follow-up-logged:" + destination)
                if receipt.is_file():
                    continue
                records = destination_records(design, destination)
                if appending == "handoff-updated" and entry == entries[-1][2]["Entry"] and "follow-up-logged" in records:
                    # log_entry verifies the approved revision before writing this new receipt.
                    continue
                if work not in records.get("design-spawned", ""):
                    problems.append(f"{entry}: missing destination work")
            elif entry.startswith("follow-up-logged-") and receipt.is_file():
                continue
            elif occurrence not in actual:
                problems.append(f"{entry}: missing linked destination {destination}")
        # A later rename leaves the original placement receipt intact. Match only
        # a unique remaining entry carrying both that design and its work.
        if any(link.startswith("follow-up-logged:") for link in actual - expected):
            follow = design.parents[2] / "follow-ups.md"
            items = follow_ups.read_items(follow)
            for decision, (entry, work, destination) in placements.items():
                if "follow-up-logged:" + destination not in expected:
                    continue
                receipt = design_folder(design) / "scratch" / "placements" / (decision + ".json")
                if not receipt.is_file():
                    continue
                matches = [i.name for i in items if follow_ups.mentions(i, design.stem) and follow_ups.mentions(i, work)]
                if len(matches) == 1:
                    expected.add("follow-up-logged:" + matches[0])
        for occurrence in sorted(actual - expected):
            problems.append("missing activity for " + occurrence)
        status = dict(read_design(design)[1]).get("Status")
        if status == "abandoned" and not abandoned:
            problems.append("missing abandonment")
        if status == "complete":
            owed = "committed" if last_commit(repo_root()) else "applied-without-commit"
            if finished != owed:
                problems.append("missing " + owed)
    return problems


def validation_folder(design):
    return design_folder(design) / "scratch" / "validation"


def save_attempt(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        try:
            f.write(json.dumps(data).encode())
            f.flush()
            os.fsync(f.fileno())
            f.close()
            os.replace(f.name, path)
        finally:
            f.close()
            Path(f.name).unlink(missing_ok=True)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reconcile_attempt(design, path):
    """Under the validation turn, finish one reservation exactly once."""
    item = json.loads(read(path))
    outcome = item.get("outcome", "interrupted")
    raw = design.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    if not any(k == HISTORY for k, _, _ in log_entries(text)) or check_log(section(text, LOG) or ""):
        raise ValueError("repair the log before recovering validation " + path.stem)
    kind = "validation-" + outcome
    matches = [(k, activity_data(f).get("subject")) for k, _, f in log_entries(text)
               if k in VALIDATIONS and activity_data(f).get("value") == path.stem]
    if matches and matches != [(kind, item["purpose"])]:
        raise ValueError("conflicting outcome for " + path.stem)
    if not matches:
        fields = activity_fields(item["purpose"], path.stem)
        if outcome == "passed" and "basis" in item:
            fields.append((BASIS, item["basis"]))
        text, _ = with_entry(text, kind, fields)
    if item.get("stamp") and hash_as_stamped(text, item["stamp"].split()[-1]) == item["stamp"].split()[-1]:
        text = re.sub(r"^\*\*Validated:\*\*.*$", lambda m: "**Validated:** " + item["stamp"]
                      + (" \\" if m.group(0).rstrip().endswith("\\") else ""), text, count=1, flags=re.M)
    if raw.replace("\r\n", "\n") != text:
        write_design(design, raw, text)
    path.replace(path.with_suffix(".recorded"))


def validation_turn(design):
    import search
    lock = search.FileLock(validation_folder(design) / "turn")
    lock.take()
    return lock


# what an action other than a validation says of a validation that ended before its entry was written, naming the
# action that started it, and of one another process is running
UNRECORDED_ATTEMPT = "an earlier validation has no entry of its outcome: run %s, which records it before validating again"
STARTED_BY = {"review": "--check-design", "approval": "--stamp-validation"}  # each purpose of a validation, its action
VALIDATION_RUNNING = "a validation of this design is running"


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def unrecorded_attempts(design):
    """-> (whether another process is validating the design now, [what to say of each action that started a validation
    which ended before its entry was written]). A validation holds the turn while it runs, so an attempt standing while
    the turn is free is one whose writer has gone. Writes no file."""
    import search
    folder, turn = validation_folder(design), None
    if not any(folder.glob("*.pending")):
        return False, []
    if (folder / "turn").is_file():
        turn = search.FileLock(folder / "turn")
        if not turn.take(wait=False):
            return True, []
    try:
        purposes = {json.loads(read(path)).get("purpose") for path in folder.glob("*.pending")}
    finally:
        if turn:
            turn.free()
    return False, [UNRECORDED_ATTEMPT % action for action in sorted({STARTED_BY.get(p, STARTED_BY["review"]) for p in purposes})]


def recover_attempts(design):
    for path in sorted(validation_folder(design).glob("*.pending")):
        reconcile_attempt(design, path)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def check_activities(value):
    """--check-activities DESIGN: the design's recorded history against its log's rules, each milestone of its work as
    the log gives it, and an earlier validation whose outcome no entry records; writes no file; -> 1 where it reports,
    0 where it reports nothing, 2 where the design is not found."""
    design = design_file(value)
    if design is None:
        return 2
    design = design.resolve()
    if not is_plans_folder(design.parent):
        return report("check-activities", [(design.stem, NO_PLANS_FOLDER)])
    try:
        _, _, _, text = read_design(design)
        running, errors = unrecorded_attempts(design)
        if running:
            print(VALIDATION_RUNNING)
        errors += check_log(section(text, LOG) or "") + activity_problems(design, text)
        status = {True: "yes", False: "no", None: "unknown"}
        agreed, drafted = activity_progress(log_entries(text), steer_changes(text))
        print(f"frame agreed: {status[agreed]}; drafting finished: {status[drafted]}")
    except (OSError, ValueError) as error:
        errors = [str(error)]
    return report("check-activities", [(design.stem, p) for p in errors])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def run_validation(design, purpose):
    """Record the outcome of each validation that ended before its entry was written, then validate the design for its
    purpose, `review` or `approval`, and record this one's outcome. -> 1 where it reports, 0 where it reports nothing."""
    # a design every writing refuses, as it refuses the triage of an observation, keeps an unrecorded outcome too
    refused = held_back(design, "observation-triaged")
    if refused:
        return report("validation", [(design.stem, p) for p in refused])
    folder = validation_folder(design)
    turn = validation_turn(design)
    try:
        recover_attempts(design)
        refused = held_back(design, "validation")
        if refused:
            return report("validation", [(design.stem, p) for p in refused])
        receipt = folder / (os.urandom(16).hex() + ".pending")
        result = {"purpose": purpose}
        save_attempt(receipt, result)
        name, fields, _, text = read_design(design)
        routes = {} if purpose == "approval" else None
        problems = design_problems(design, approval=routes, for_review=purpose == "review")
        stage = review_stage(text)
        if stage in ("proposal", "steps"):
            result["basis"] = review_basis(text, stage)
        if purpose == "approval":
            entries = log_entries(text)
            latest = next((k for k, _, _ in reversed(entries) if k in
                           ("plan-approval", "another-round", "entered", "plan-change", "steer",
                            "frame-invalidated", DESIGN_REASSESSMENT, "drafting-finished")), None)
            if stage and (stage != "steps" or (review_evidence(design, entries, steer_changes(text))[2] != result.get("basis")
                                               and latest != "plan-approval")):
                problems.append((name, "approval needs completed independent review of the current steps"))
            problems = [(k, v) for k, v in problems if not re.search(r"validation review (has )?stamped", v)]
            if "Validated" not in dict(fields):
                problems.append((name, "no Validated field to stamp"))
            if not problems:
                save_routes(design, text, routes)
                result["stamp"] = approval_stamp(text, fields)
        result["outcome"] = "failed" if problems else "passed"
        save_attempt(receipt, result)
        reconcile_attempt(design, receipt)
        heading = ("stamp-validation, not stamped" if problems else "stamp-validation") if purpose == "approval" else "check-design"
        return report(heading, problems)
    except (ValueError, OSError) as error:
        return report("validation", [(design.stem, str(error))])
    finally:
        turn.free()


def check_design(value):
    design = design_file(value)
    if design is None:
        return 2
    if any(k == HISTORY for k, _, _ in log_entries(read(design))):
        return run_validation(design.resolve(), "review")
    return report("check-design " + design.stem, design_problems(design))


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts
def plan_parts(text):
    """-> the design's parts in the order the canon gives a change to them, as [(label, kind, Name, [0-based
    lines])]: its goals; its frame, each case of its
    frame's Scope then the rest of that Scope, its Assessed Areas, each principle of its Approach, then its Frame Outcomes; then
    its steps in their Depends On Steps order, each followed by its Objectives."""
    lines, found, out = text.split("\n"), sections(text), []

    def records_in(lineage, key, field="Records"):
        if lineage not in found:
            return []
        h, end = found[lineage]
        return [(str(record_types.value_of(values_of(it)[key])).strip(), [h + 1 + n for n in it["lines"]])
                for it in records_read("\n".join(lines[h + 1:end]), field) or [] if key in values_of(it)]

    def framed(part, field, label):
        # a frame part's records under field, each by its Name, then the rest of the part
        noun = label.split(" ", 1)[1]
        recs = records_in(frame + part, "Name", field)
        own = {n for _, ls in recs for n in ls}
        h, end = found.get(frame + part, (0, 0))
        rest = [n for n in range(h + 1, end) if n not in own and lines[n].strip()]
        return [(noun + " " + n, noun, n, ls) for n, ls in recs] + [("the rest of the " + part, part.lower(), None, rest)]

    out += [("goal " + n, "goal", n, ls) for n, ls in records_in("Design Goals", "Name")]
    frame = "The Design Frame § "
    out += framed(*FRAME_RECORDS[0][:3])
    out += [("assessed area " + a, "area", a, ls) for a, ls in records_in(frame + "Assessed Areas", "Area")]
    out += framed(*FRAME_RECORDS[1][:3])
    out += [("frame outcome " + n, "outcome", n, ls) for n, ls in records_in(frame + "Frame Outcomes", "Name")]
    steps = [s for s in read_steps(text) or [] if s["name"]]
    placed, ordered = set(), []
    while len(ordered) < len(steps):
        # each step after the steps it depends on, else in the order the design holds them; a loop is reported apart
        left = [s for s in steps if s["name"] not in placed]
        needs = lambda s: set(names_of(s["fields"]["Depends On Steps"]) or []) - {"none"} if "Depends On Steps" in s["fields"] else set()
        ready = [s for s in left if needs(s) <= placed] or left
        ordered.append(ready[0])
        placed.add(ready[0]["name"])
    for s in ordered:
        out.append(("step " + s["name"], "step", s["name"], s["lines"]))
        out += [("step objective %s, of step %s" % (ob["name"], s["name"]), "objective", ob["name"], sorted(ob["lines"]))
                for ob in s["objectives"] if ob["name"]]
    return [p for p in out if p[3]]


def rename_reference(line, field, kind, own, old, new, design):
    """-> a line of the plan with OLD written as NEW where it names the goal or the step Objective: an item or the value
    of the field naming goals it stands under, the record's own Name where `own`, or a reference to the record. A
    reference giving a path is of this record only where the path is that of the design itself."""
    home = {"goal": "Design Goals", "objective": "Design Plan Steps"}[kind]

    def cited(m):
        path = m[1] and m[1].strip().strip("[").lstrip("/")
        return m[0] if path and path.endswith(".md") and not ("/" + design.resolve().as_posix()).endswith("/" + path) else (m[1] or "") + m[2] + new
    line = re.sub(r"([^\s`(]+\s+)?(§ %s(?: § [^`\[]*)? \[(?:[^`\]]*\.)?Name: )%s(?=\])" % (re.escape(home), re.escape(old)), cited, line)
    if own:
        return re.sub(r"^(\s*- \*\*Name:\*\* `?)%s(?=`?(?: \\)?$)" % re.escape(old), lambda m: m[1] + new, line)
    if kind == "goal" and field in ("Goals", "Goal"):
        return re.sub(r"^(\s*(?:- )?(?:\*\*Goals?:\*\* )?`?)%s(?=`?(?: \\)?$)" % re.escape(old), lambda m: m[1] + new, line)
    return line


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding
def rename_part(value):
    """--rename-part DESIGN OLD NEW: once the design's Name Bindings hold the rename of a goal or a step Objective from
    OLD to NEW, writes NEW in the record's own Name and in each reference to it in the design's plan: its goals, its
    frame, its steps and its Out of Scope. It leaves the Problem, the steers, the bindings, the log and each step's
    Drafts as they stand, and prints the lines it wrote and the lines of the plan still naming OLD, for the builder to
    read. The new text replaces the design's file whole, or the file stays as it was. -> 0, 1 where the bindings hold no
    such rename, another part of the kind already holds NEW, the design stands in no plans folder or its Status is no
    state, 2 for a usage error."""
    path, old, new = (v.strip().strip("`") for v in value)
    design = design_file(path)
    if design is None:
        return 2
    refused = NO_PLANS_FOLDER if own_names(design) is None else status_unread(dict(read_design(design)[1]).get("Status", ""))
    if refused:
        return report("rename-part, not renamed", [(design.stem, refused)])
    raw = design.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    plan = read_plan(text)
    history = name_history(text, plan)[0]
    major = design_version(log_entries(text), steer_changes(text))[0]
    kinds = [kind for (at, kind, _), events in history.items()
             if at == major and len(events) > 1 and [name for _, name in events[-2:]] == [old, new]]
    if not kinds:
        return report("rename-part, not renamed", [(design.stem, "its Name Bindings hold no rename of a goal or a step "
                                                    "Objective of its current major version from %s to %s" % (old, new))])
    kind, lines, wrote, left = kinds[0], text.split("\n"), [], []
    if {old, new} <= set(plan[kind + "s"]):
        return report("rename-part, not renamed", [(design.stem, "another part of its plan already holds the Name " + new)])
    headings = {n: title for title, n in level_two(text)}
    title = field = fence = None
    naming = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(old))
    objectives = -1
    for n, line in enumerate(lines):
        title = headings.get(n, title)
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence:
            fence = None if mark and mark[1].startswith(fence) and not line.strip().strip(fence[0]) else fence
            continue
        if mark:
            fence = mark[1]
            continue
        if title not in ("Design Goals", "The Design Frame", "Design Plan Steps", "Out of Scope"):
            continue
        key = re.match(r"(\s*(?:- )?)\*\*([^*]+):\*\*", line)
        if key:
            field, deep = key[2], len(key[1])
            objectives = deep if field == "Objectives" else -1 if deep <= objectives else objectives
        own = field == "Name" and (title == "Design Goals" if kind == "goal" else title == "Design Plan Steps" and objectives >= 0)
        lines[n] = rename_reference(line, field, kind, own, old, new, design)
        if lines[n] != line:
            wrote.append(n + 1)
        if naming.search(lines[n]):
            left.append(n + 1)
    if wrote:
        write_design(design, raw, "\n".join(lines))
    print("== rename-part %s %s -> %s" % (design.stem, old, new))
    print("%d line%s written%s" % (len(wrote), "" if len(wrote) == 1 else "s", ": " + ", ".join(map(str, wrote)) if wrote else ""))
    if left:
        print("lines of the plan still naming %s: %s" % (old, ", ".join(map(str, left))))
    print()
    return 0


def show_dependents(value):
    """--show-dependents DESIGN NAME: each part of the design naming or referring to the goal, case, principle, Frame
    Outcome, step or step Objective NAME names, in the order a change runs down; writes no file and decides nothing;
    -> 0, or 2 where the design or NAME is not found."""
    path, name = value
    design = design_file(path)
    if design is None:
        return 2
    text = read(design).replace("\r\n", "\n")
    lines, parts = text.split("\n"), plan_parts(text)
    name = name.strip().strip("`")
    target = next((p for p in parts if p[2] == name and p[1] != "area"), None)
    if target is None:
        sys.stderr.write("%s holds no goal, case, principle, Frame Outcome, step or step Objective named %s\n"
                         % (design.name, name))
        return 2
    naming = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(name))
    print("== show-dependents %s %s (%s)" % (design.stem, name, target[0]))
    count = 0
    for label, _, _, own in parts:
        if (label, own) == (target[0], target[3]):
            continue
        at = [n + 1 for n in own if naming.search(lines[n])]
        if at:
            count += 1
            print("%s: line%s %s" % (label, "" if len(at) == 1 else "s", ", ".join(map(str, at))))
    print("%d part%s name%s or refer%s to %s\n" % (count, "" if count == 1 else "s", "s" if count == 1 else "",
                                               "s" if count == 1 else "", name))
    return 0


def plans_folder(value, heading):
    """-> the plans directory, or an exit status: 2 for a directory given that is not there or is no plans folder,
    since no design standing outside the plans folders is read as a design of the workstack, and 0 when the default
    is not there yet, since no design has been written."""
    folder = Path(value)
    if not is_plans_folder(folder):
        sys.stderr.write("no plans folder, a skill's plans directory under .ai/plans/: %s\n" % folder)
        return 2
    # the skill's own folder not there yet still reads the plans folders beside it
    if folder.is_dir() or (value == PLANS and folder.parent.is_dir()):
        return folder
    if value != PLANS:
        sys.stderr.write("no plans directory: %s\n" % folder)
        return 2
    print("== %s\n0 design documents: %s is not there yet\n" % (heading, folder))
    return 0


def question_keys(inventory):
    """The identity of a question is local to its owning spec."""
    if not isinstance(inventory, dict) or not isinstance(inventory.get("questions"), dict):
        raise ValueError("expected an inventory from --show-open-questions")
    keys = set()
    for owner, names in inventory["questions"].items():
        if not owner or not isinstance(names, list) or not all(isinstance(n, str) and n.strip() for n in names):
            raise ValueError(f"invalid question list for {owner}")
        keys.update((owner, name) for name in names)
        if len(names) != len(set(names)):
            raise ValueError(f"duplicate question in {owner}")
    if inventory.get("total") != len(keys):
        raise ValueError("question count does not match the inventory")
    return keys


def show_open_questions(baseline):
    """List the indexed application records. An unreadable baseline is never an empty baseline."""
    try:
        before = question_keys(json.loads(Path(baseline).read_bytes())) if baseline else None
        root = Path.cwd()
        owners = {}
        for path in sorted(set(indexed(root, spec_text.scope_folder(APPLICATION_SPECS).rstrip("/")))):
            body = read(path)
            if "Open Questions" not in sections(body):
                continue
            records, problems = record_types.parse_records(body, "Open Questions")
            if problems:
                raise ValueError(f"{path}:{problems[0][1] + 1}: {problems[0][2]}")
            names = []
            for record in records:
                fields = {key: value for key, value, _ in record}
                if not all(fields.get(key) for key in ("Name", "Open Question", "Provisional Answer", "Impacts")):
                    raise ValueError(f"{path}: incomplete Open Question")
                names.append(fields["Name"])
            owners[path.relative_to(root).as_posix()] = sorted(names)
        inventory = {"total": sum(map(len, owners.values())), "questions": owners}
        current = question_keys(inventory)
        if before is not None:
            inventory["added"] = sorted(current - before)
        print(json.dumps(inventory, indent=2))
        return 0
    except (OSError, ValueError) as error:
        print(f"Cannot list open questions: {error}", file=sys.stderr)
        return 1


def show_workstack(value):
    folder = plans_folder(value, "show-workstack")
    if not isinstance(folder, Path):
        return folder
    print("== show-workstack\n" + "\n".join(check_stack(folder)[0]) + "\n")
    return 0


def check_workstack(value):
    folder = plans_folder(value, "check-workstack")
    return folder if not isinstance(folder, Path) else report("check-workstack", check_stack(folder)[1])


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check § What Another Design Decides
def show_design(value):
    """--show-design DESIGN: shows the header and the goals of one design standing in a plans folder, and nothing else
    of it, so a builder learns what a design it links to decides without opening it. DESIGN is the design's file, or
    its name as a Depends On Designs of the skill's own plans folder names it. The design is found among those
    read_designs gives, so one standing in no plans folder, in an `archive/` beneath one among them, is not shown.
    Its header is held to its form by header_problems and its goals by sections_owed and goals_problems, the checks
    check_form makes of them: where they report, each field the design holds is still shown as far as it reads, and
    each field missing or not valid is named after them. Writes no file; -> 0 where the header and the goals hold the
    form, 1 where a field is missing or not valid or the design stands in no plans folder."""
    given = Path(value)
    by_file = given.is_file()
    folder = given.resolve().parent if by_file else Path(PLANS).resolve()
    name = given.stem if by_file else "; ".join(named(rename(str(value), folder.name, folder.name)))
    held = {n: (fields, sections, text) for n, fields, sections, text in read_designs(folder)}
    if name not in held:
        print("== show-design %s\nno design of that name stands in a plans folder, so nothing of it is shown (%s)\n"
              % (name or value, BLOCKS_RULE))
        return 1
    fields, sections, text = held[name]
    values = dict(fields)
    # the design's file, which gives its header's Name and Kind what they are held to: a name holding a slash is of
    # another skill's plans folder, beside this one
    design = given if by_file else Path("%s.md" % ((folder.parent if "/" in name else folder) / name))
    goals = section(text, "Design Goals")
    problems = header_problems(design, fields, text)
    problems += ["it holds no Design Goals section"] if goals is None and "Design Goals" in sections_owed(sections, values) else []
    problems += goals_problems(goals, values)
    print("== show-design %s [%s]" % (name, values.get("Status") or "no Status"))
    for key, held_value in fields:
        print("%s: %s" % (key, held_value))
    print("Design Goals:")
    shown = [rec for rec in records(goals) or [] if rec] if goals is not None else []
    for rec in shown:
        print("\n".join("  %s%s: %s" % ("- " if i == 0 else "  ", k, " ".join(v.split())) for i, (k, v) in enumerate(rec)))
    if not shown:
        # goals not held as records are shown as the section holds them, `Not yet stated.` among them
        stated = " ".join(goals.split()) if goals is not None and records(goals) is None else ""
        print("  " + (stated or "none held"))
    if problems:
        print("Missing or not valid, so the design is old and suspect, and stays as it is until its own builder takes it up:")
        print("\n".join("  " + p for p in problems))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design
def check_design_names(value):
    """--check-design-names DESIGN: reads each name in the design's Depends On Designs from the plans folders as they
    stand, writing no file, so a misspelled name is seen before --free-design writes anything. It reports each named
    design that is finished or gone, and which of the two; the design's own Status where it is no state of a design;
    and a design standing in no plans folder, which no action works. It lists each unfinished design named, which
    blocks this one, saying so where that design's Status is no state. A finished design's names are its history, and
    none is reported; -> 0, 1 where it reports, 2 where the design is not found."""
    design = design_file(value)
    if design is None:
        return 2
    names = own_names(design)
    if names is None:
        return report("check-design-names " + design.stem, [(design.stem, NO_PLANS_FOLDER)])
    status = dict(read_design(design)[1]).get("Status", "")
    print("== check-design-names %s [%s]" % (design.stem, status or "no Status"))
    if status in FINISHED:
        print("%s, so each design its Depends On Designs names is its history, and nothing follows from it\n0 problems\n" % status)
        return 0
    statuses = {n: dict(f).get("Status", "") for n, f, _, _ in read_designs(design.resolve().parent)}
    for d, reading in names:
        if reading == UNFINISHED_NAME:
            print("blocked by %s, unfinished%s: it is worked no further than its agreed goals and frame"
                  % (d, ", its Status %s, no state, until its own builder writes a state"
                     % (("`%s`" % statuses.get(d)) if statuses.get(d) else "missing") if status_unread(statuses.get(d, "")) else ""))
    own = status_unread(status)
    problems = ([(design.stem, own)] if own else []) + [(design.stem, "its Depends On Designs names %s, %s: %s; its foundation has changed, and --free-design frees "
                              "it before any other act on it (%s)"
                 % (d, reading, "a design of that name stands in a plans folder complete or abandoned" if reading == FINISHED_NAME
                    else "no design of that name stands in a plans folder", BLOCKS_RULE))
                for d, reading in names if reading != UNFINISHED_NAME]
    for title, problem in problems:
        print("%s\n  %s" % (title, problem))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
# the state each of these entries records the design moving into
STATUS_ENTERED = {"entered": "in-progress", "plan-approval": "approved", "apply": "applying"}


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
def with_status(text, status):
    """-> this design's text, its header's Status written as this state."""
    return re.sub(r"^(\*\*Status:\*\*[ \t]*)[\w-]+", lambda m: m.group(1) + status, text, count=1, flags=re.M)


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
def free_design(value):
    """--free-design DESIGN: frees the design of each finished or gone design its Depends On Designs names, read from
    the plans folders as they stand, writing that design alone, once: it removes each such name; where the user's
    agreement to its goals stands in its log in its current major version, it appends the `design-reassessment`
    entry, its Cause a changed foundation naming each design it was freed from and whether that design finished or
    is gone; where no such agreement stands and its history has started, it appends the `dependencies-cleared` entry
    naming them; and where the design then stood approved or applying, it moves its Status to in-progress and appends the
    `entered` entry of that move, its Reason freed. A design whose own Status is no state is refused, writing nothing,
    until the user names its state. A complete or an abandoned design, one naming no finished or gone design and one
    standing in no plans folder are left as they stand; -> 0, 1 where the design stands in no plans folder or its
    Status is no state, 2 where it is not found."""
    design = design_file(value)
    if design is None:
        return 2
    names = own_names(design)
    if names is None:
        return report("free-design, not freed", [(design.stem, NO_PLANS_FOLDER)])
    raw = design.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    status = dict(read_design(design)[1]).get("Status", "")
    if status_unread(status):
        return report("free-design, not freed", [(design.stem, status_unread(status))])
    changed = [(d, reading) for d, reading in names if reading != UNFINISHED_NAME]
    print("== free-design %s [%s]" % (design.stem, status or "no Status"))
    if status in FINISHED:
        print("%s, so it is never written: each design its Depends On Designs names is its history\n" % status)
        return 0
    if not changed:
        print("its Depends On Designs names no finished or gone design, so nothing is written\n")
        return 0
    kept = [d for d, reading in names if reading == UNFINISHED_NAME]
    m = re.search(r"^\*\*%s:\*\*[ \t]*(.*?)([ \t]*\\)?[ \t]*$" % DEPENDS_ON, text, re.M)
    text = text[:m.start()] + "**%s:** %s%s" % (DEPENDS_ON, "; ".join(kept) or "none", m.group(2) or "") + text[m.end():]
    print("freed of %s; its Depends On Designs now %s" % ("; ".join("%s, %s" % c for c in changed), "; ".join(kept) or "none"))
    entries = log_entries(text)
    if not agreed_before(entries, len(entries)):
        if any(k == HISTORY for k, _, _ in entries):
            text, block = with_entry(text, "dependencies-cleared", activity_fields(design.stem, [d for d, _ in changed]))
            print(block)
        else:
            print("its goals are not agreed in its current major version, so no entry is appended: its work goes on from its Problem\n")
        write_design(design, raw, text)
        return 0
    cause = "%s: %s" % (CHANGED_FOUNDATION, "; ".join("%s %s" % c for c in changed))
    text, block = with_entry(text, DESIGN_REASSESSMENT, [(CAUSE, cause)])
    blocks = [block]
    if status in ("approved", "applying"):
        text = with_status(text, STATUS_ENTERED["entered"])
        text, block = with_entry(text, "entered", [("Reason", FREED)])
        blocks.append(block)
        print("moved back from %s to in-progress" % status)
    write_design(design, raw, text)
    print("reassessed, its goals to agree again:\n" + "\n".join(blocks) + "\n")
    return 0


def _clear_read_only(remove, path, _):
    """Let rmtree delete a file a reader marked read-only, as Windows refuses to delete one."""
    os.chmod(path, stat.S_IWRITE)
    remove(path)


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Whether a Design Is Archived
def archive_design(value):
    """--archive-design DESIGN: archives a finished design, deleting its folder of working files,
    `.ai/tmp/<skill-name>/<design>/`, whole, then moving its design document to the `archive/` beneath its plans
    folder, which keeps its record; a deletion cut short leaves the document where it stood, for the action run again
    to finish. Where it refuses, it moves and deletes nothing. It writes no other design;
    -> 0, 1 where it refuses or the folder cannot be deleted, 2 where the design is not found."""
    design = design_file(value)
    if design is None:
        return 2
    design = as_given(design)
    if not is_plans_folder(design.parent):
        return report("archive-design, not archived", [(design.stem, NO_PLANS_FOLDER)])
    status = dict(read_design(design)[1]).get("Status", "")
    if status not in FINISHED:
        return report("archive-design, not archived", [(design.stem, "its Status is %s, and only a finished design, "
                      "complete or abandoned, is archived (%s)" % (status or "none", BLOCKS_RULE))])
    running, unrecorded = unrecorded_attempts(design.resolve())
    gaps = activity_problems(design.resolve(), read(design)) + ([VALIDATION_RUNNING] if running else unrecorded)
    if gaps:
        return report("archive-design, not archived", [(design.stem, p) for p in gaps])
    archived = design.parent / "archive" / design.name
    if archived.exists():
        return report("archive-design, not archived", [(design.stem, "an archived design already holds its name, at %s, "
                      "so neither is moved over the other" % archived.relative_to(design.parents[3]).as_posix())])
    folder = design_folder(design)
    shown = lambda p: p.relative_to(design.parents[3]).as_posix()
    print("== archive-design %s [%s]" % (design.stem, status))
    # the folder goes first: a deletion cut short leaves the design in its plans folder, so the action run again
    # finishes it, and no document is archived while any of its folder stands
    with contextlib.ExitStack() as locks:
        locks.callback(spec_text.take_run_turn(folder / "tests", project=design.parents[3], clean=False).free)
        if folder.exists():
            try:
                shutil.rmtree(folder, **{"onexc" if sys.version_info >= (3, 12) else "onerror": _clear_read_only})
            except OSError as e:
                print("its folder %s could not be deleted whole: %s\nits design document stays in its plans folder, "
                      "so run --archive-design again once nothing holds the folder open\n" % (shown(folder), e))
                return 1
            print("its folder %s deleted" % shown(folder))
        else:
            print("it had no folder under .ai/tmp/, so none was deleted")
        archived.parent.mkdir(exist_ok=True)
        os.replace(design, archived)
        print("its design document moved to %s\n" % shown(archived))
    return 0


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles
def show_index_rows(value):
    """--show-index-rows DESIGN: each index file with a row the design's changes reach, and each file and subdirectory of
    its directory the design added, changed or removed, a subdirectory by its own index file; writes no file; -> 0, and
    2 where the design is not found."""
    design = design_file(value)
    if design is None:
        return 2
    root, rows = repo_root(), {}
    for path in sorted(design_changes(root, read_design(design)[3])):
        entry = PurePosixPath(path).parent if PurePosixPath(path).name == "index.md" else PurePosixPath(path)
        index = entry.parent / "index.md"
        if not is_working_file(path) and entry.name and (root / index).is_file():
            rows.setdefault(index.as_posix(), []).append((entry.name + ("/" if entry != PurePosixPath(path) else ""), (root / path).exists()))
    print("== show-index-rows " + design.stem)
    for index, entries in sorted(rows.items()):
        print(index)
        for name, stands in sorted(entries):
            print("  %s%s" % (name, "" if stands else ", removed"))
    print("%d index.md\n" % len(rows))
    return 0


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record
def show_phase(value):
    """--show-phase DESIGN: the reports of the record of the design's current phase, with the Misses each holds and
    their number, and, over applied work, how many passes in a row over the current fixes each found a flaw; writes no
    file; -> 0, and 2 where the design is not found."""
    design = design_file(value)
    if design is None:
        return 2
    design = design.resolve()
    entries = log_entries(read_design(design)[3])
    applied, total = over_applied(entries), 0
    print("== show-phase %s\nthe %s's phase" % (design.stem, REVIEWS[int(applied)]))
    for path, rep in phase_record(design, entries, applied, repo_root()):
        held = sum(isinstance(m, dict) for cause in rep["records"]["Causes"] for m in cause.get("Misses") or [])
        total += held
        print("  %s: %d Misses" % (path, held))
    print("%d Misses in the phase's record" % total)
    if applied:
        print("%d passes in a row over the current fixes, each finding a flaw" % unsuccessful_passes(entries))
    print()
    return 0


def show_validation(value):
    design = design_file(value)
    if design is None:
        return 2
    name, fields, _, text = read_design(design)
    state, stamped, current = validation(text, fields)
    print("== show-validation\n%s: %s; stamped %s, content now %s\n" % (name, {"none": "never stamped"}.get(state, state), stamped or "none", current))
    return 0


def approval_stamp(text, fields):
    """Keep the original approval time when a successful recheck covers the same content."""
    return dict(fields)["Validated"] if validation(text, fields)[0] == "validated" else stamp(text)


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def stamp_validation(value):
    design = design_file(value)
    if design is None:
        return 2
    # a design in no plans folder is written by no action
    if own_names(design) is None:
        return report("stamp-validation, not stamped", [(design.stem, NO_PLANS_FOLDER)])
    name, fields, _, text = read_design(design)
    if status_unread(dict(fields).get("Status", "")):
        return report("stamp-validation, not stamped", [(design.stem, status_unread(dict(fields).get("Status", "")))])
    if any(k == HISTORY for k, _, _ in log_entries(text)):
        return run_validation(design.resolve(), "approval")
    if validation(text, fields)[0] == "validated" and carried_forward(frame_parts(text)) is None:
        print("== stamp-validation\nalready validated, the stamp current: %s\n" % dict(fields)["Validated"])
        return 0
    # every check but the stamp's own absence, which this is about to write; the design's place in the workstack is
    # --check-workstack's, which runs before each validation
    routes = {}
    problems = [(t, p) for t, p in design_problems(design, routes) if not re.search(r"validation review (has )?stamped", p)]
    if problems:
        report("stamp-validation, not stamped", problems)
        return 1
    save_routes(design, text, routes)
    raw = design.read_bytes().decode("utf-8")
    new, n = re.subn(r"^\*\*Validated:\*\*.*$", lambda m: "**Validated:** " + approval_stamp(text, fields) + (" \\" if m.group(0).rstrip().endswith("\\") else ""), text, count=1, flags=re.M)
    if not n:
        print("== stamp-validation\nno Validated field to stamp\n")
        return 1
    write_design(design, raw, new)
    print("== stamp-validation\n" + re.search(r"^\*\*Validated:\*\*.*$", new, re.M).group(0) + "\n")
    return 0


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def with_version(text, version):
    """-> a design's text with its header's Version set to version, the field added right after its Name where it holds
    none, and left out at 0.1.0, its default."""
    head = header_text(text)
    rest = text[len(head):]
    if version == version_text(FIRST_VERSION):
        head = re.sub(r"( \\)?\n\*\*Version:\*\* \S+( \\)?$", lambda m: m.group(2) or "", head, count=1, flags=re.M)
    elif re.search(r"^\*\*Version:\*\* ", head, re.M):
        head = re.sub(r"^(\*\*Version:\*\* )\S+", lambda m: m.group(1) + version, head, count=1, flags=re.M)
    else:
        head = re.sub(r"^(\*\*Name:\*\* [^\n]*?)( \\)?$", lambda m: m.group(1) + " \\\n**Version:** " + version + (m.group(2) or ""),
                      head, count=1, flags=re.M)
    return head + rest


LOG_RULE = "specs/methodology/working-files/design-log-entry.md § Design Log Entry"
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
CUTS_SHORT = "Cuts Short"
DIAGNOSIS_RULE = "specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]"
# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis
# a diagnosis's Title fields, as its parts table gives them
DIAGNOSIS_FIELDS = ("Design", "Design Reassessment", "Flaw Set", "Earlier Diagnoses")
DIAGNOSIS_HOME = "specs/methodology/working-files/diagnosis.md"


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
def design_folder(design):
    """-> a design's folder of working files, `.ai/tmp/<skill-name>/<design>/`."""
    return design.parents[2] / "tmp" / design.parent.name / design.stem


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def fact_values(name):
    """-> the quoted Values of a Fact the design's work states declare, a form, read from the canon of the files the
    script's own code stands in and from no file of the project it is run over."""
    from spec_text import own_files
    body = read(own_files() / "specs/methodology/design-workflow/order-of-a-designs-work.md")
    m = re.search(r"- \*\*Name:\*\* %s \\\n(?:\s+\*\*[A-Za-z ]+:\*\*[^\n]*\n)*?\s+\*\*Values:\*\* ([^\n]*)" % re.escape(name), body)
    return tuple(re.findall(r'"([^"]+)"', m.group(1))) if m else ()


def diagnosis_file(design, entry_fields):
    """-> the diagnosis a `design-reassessment` entry's Diagnosis names, a path in the design's folder, given from the
    repository's root or from the folder."""
    value = entry_fields.get("Diagnosis", "").strip().strip("`")
    root, folder = repo_root(), design_folder(design)
    for path in (root / value, folder / value):
        if value and path.is_file():
            return path
    return None


def read_diagnosis(text):
    """-> (its title's fields {key: value}, its Flaws [{field: value}], its Root Causes [{field: value}], its Scope's
    fields {key: value}, the level-two headings it holds) of a diagnosis."""
    text = text.replace("\r\n", "\n")
    head = header_text(text)
    recs = lambda name: [{k: str(v).strip() for k, v in r} for r in records(section(text, name)) or []]
    # prose may stand between a part's fields, so every block of them is read
    fields = lambda part: {key: value for block in field_blocks(part) for key, value in block}
    return (fields(head) if head.startswith("# Diagnosis") else None, recs("Flaws"), recs("Root Causes"),
            fields(section(text, "Scope") or ""), [title for title, _ in level_two(text)])


def flaw_set(design, entries):
    """-> {(kind, n, Finding)} for each finding a Settlement of the design's checks keeps as a design flaw or an
    implementation flaw, read from the reports of every major version, a report cut short among them."""
    kinds = log_type()[2]
    return {(k, n, f) for k, n, _ in entries if report_fields(kinds.get(k, ()))
            for f, verdict in last_words(load_report(design, k, n)).items() if verdict in FLAWS}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment
def show_flaw_set(value):
    """--show-flaw-set DESIGN: the design's flaw set, each finding as the reference a diagnosis's Flaw is keyed by, with
    the verdict it was settled at, in the order the log holds the reports; writes no file; -> 0, and 2 where the design
    is not found."""
    design = design_file(value)
    if design is None:
        return 2
    design = design.resolve()
    entries = log_entries(read(design))
    order = {(k, n): i for i, (k, n, _) in enumerate(entries)}
    flaws = sorted(flaw_set(design, entries), key=lambda flaw: (order[flaw[:2]], flaw[2]))
    print("== show-flaw-set " + design.stem)
    for kind, n, finding in flaws:
        place = (rel_to(report_file(design, kind, n), repo_root()), "Findings", "Finding: " + finding)
        print("- %s: %s" % (cite(place), last_words(load_report(design, kind, n))[finding]))
    print("%d finding%s in the flaw set\n" % (len(flaws), "" if len(flaws) == 1 else "s"))
    return 0


FLAW_KEY = re.compile(r"([a-z-]+)/(\d+)\.md\s*(?:§[^\[]*)?\[Finding:\s*([^\]]+?)\s*\]")


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
def diagnosis_problems(root, design, text, count, entry_fields):
    """-> problems with the diagnosis a `design-reassessment` entry whose Cause is a step back names, the entry being
    appended to the design's text as its count among its kind: one standing in the design's folder at
    `diagnosis/{n}.md`, n counting the diagnoses the design's `design-reassessment` entries name, whatever the count of
    the entry naming it; its title's fields and its parts as its form gives them, its Design Reassessment the entry
    naming it; a Flaw for each finding of its flaw set, each holding its Still Applies, its Root Cause, that Root Cause
    one the diagnosis holds, and its Why Not where it no longer applies; each Root Cause holding its fields; and its
    Scope its Question and Answer."""
    path = diagnosis_file(design, entry_fields)
    entries = log_entries(text)
    nth = 1 + sum(1 for k, _, f in entries if k == DESIGN_REASSESSMENT and "Diagnosis" in f)
    want = design_folder(design) / "diagnosis" / ("%d.md" % nth)
    if path is None:
        return ["the design-reassessment entry's Diagnosis names no diagnosis standing in the design's folder: %s (%s)"
                % (entry_fields.get("Diagnosis", "none"), DIAGNOSIS_RULE)]
    if path.resolve() != want.resolve():
        return ["the design-reassessment entry's Diagnosis is %s, not %s, diagnosis %d of the diagnoses the design's "
                "design-reassessment entries name (%s)" % (rel_to(path, root), rel_to(want, root), nth, DIAGNOSIS_RULE)]
    body = read(path)
    out = []
    for label in ("Flaw", "Root Cause"):
        plural = label + "s"
        declaration_name = "A Diagnosis § " + label
        rows, errors = declared_type((DIAGNOSIS_HOME, declaration_name), plural, label)
        out.extend(reason for _, reason in errors)
        order = [row[0] for row in rows]
        required = [row[0] for row in rows if row[2] == "true"]
        for record in records(section(body, plural)) or []:
            names = [key for key, _ in record]
            if constructs.block_faults(names, order, required):
                out.append(constructs.block_refusal(label, names, order, required))
            for field in required:
                if not any(k == field and str(v).strip() for k, v in record):
                    out.append("%s %s holds no %s" % (label, dict(record).get(label, "?"), field))
    title, flaws, causes, scope, parts = read_diagnosis(body)
    if title is None:
        return ["%s does not open with its title, # Diagnosis (%s)" % (rel_to(path, root), DIAGNOSIS_RULE)]
    if list(title) != list(DIAGNOSIS_FIELDS):
        out.append(constructs.block_refusal("its title", list(title), list(DIAGNOSIS_FIELDS), DIAGNOSIS_FIELDS, owner="its form"))
    elif title["Design Reassessment"].strip("`") != "%s-%d" % (DESIGN_REASSESSMENT, count):
        out.append("its Design Reassessment is %s, not %s-%d, the entry naming it" % (title["Design Reassessment"], DESIGN_REASSESSMENT, count))
    if title.get("Design", "").strip("`") != design.stem:
        out.append("its Design must identify " + design.stem)
    if parts != ["Flaws", "Root Causes", "Scope"]:
        out.append(constructs.block_refusal("the diagnosis", parts, ["Flaws", "Root Causes", "Scope"], noun="part", owner="its form"))
    if list(scope) != ["Question", "Answer"] or not all(scope.values()):
        out.append("its Scope holds %s, not its Question and its Answer" % (", ".join(scope) or "no field"))
    keys = {c.get("Root Cause", "") for c in causes}
    if len(keys) != len(causes):
        out.append("duplicate Root Cause key")
    expected = flaw_set(design, entries)
    held = set()
    for f in flaws:
        key = f.get("Flaw", "")
        m = FLAW_KEY.search(key)
        if m:
            identity = m.group(1), int(m.group(2)), m.group(3).strip()
            place = place_of(key)
            source = rel_to(report_file(design, identity[0], identity[1]), root)
            if not place or place != (source, "Findings", "Finding: " + identity[2]):
                out.append("Flaw refers to a different report: " + key)
            elif identity in held:
                out.append("duplicate Flaw key: " + key)
            else:
                held.add(identity)
        else:
            out.append("invalid Flaw key: " + key)
        applies = f.get("Still Applies", "")
        if applies not in ("true", "false"):
            out.append("Flaw %s's Still Applies is neither true nor false: %s" % (key, applies or "none"))
        elif applies == "false" and not f.get("Why Not"):
            out.append("Flaw %s no longer applies, and holds no Why Not" % key)
        elif applies == "true" and "Why Not" in f:
            out.append("Flaw %s still applies, and must omit Why Not" % key)
        if not f.get("Root Cause"):
            out.append("Flaw %s holds no Root Cause" % key)
        elif not valid_cause_links(f, keys):
            out.append("Flaw %s names the Root Cause %s, which the diagnosis does not hold" % (key, f.get("Root Cause")))
    out += ["it leaves out %s/%d.md [Finding: %s], a finding of its flaw set" % k
            for k in sorted(expected - held)]
    out += ["not a retained finding: %s/%d.md [Finding: %s]" % k for k in sorted(held - expected)]
    kinds = log_type()[2]
    reports = {rel_to(report_file(design, k, n), root) for k, n, _ in entries if report_fields(kinds.get(k, ()))}
    required = {rel_to(report_file(design, k, n), root) for k, n, _ in expected}
    earlier = {f["Diagnosis"].strip("`") for k, _, f in entries if k == DESIGN_REASSESSMENT and "Diagnosis" in f}
    for field, allowed, needed in (("Flaw Set", reports, required), ("Earlier Diagnoses", earlier, earlier)):
        value = title.get(field, "")
        paths = [] if value == "none" else re.findall(r"`([^`]+)`", value)
        if (value != "none" and (not paths or re.sub(r"`[^`]+`", "", value).strip())
                or len(paths) != len(set(paths)) or not needed <= set(paths) <= allowed):
            out.append(field + " must identify the relevant earlier records of this design")
    return ["%s: %s (%s)" % (rel_to(path, root), p, DIAGNOSIS_RULE) for p in out]


def write_design(design, raw, new):
    """Write a design's new text, keeping the line endings its file had."""
    atomic_result(design, (new.replace("\n", "\r\n") if "\r\n" in raw else new).encode("utf-8"))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def next_count(text, kind):
    """-> the count an entry of kind appended to a design's text takes, among its kind from 1."""
    return 1 + len(re.findall(r"^\s*- \*\*Entry:\*\* %s-\d+(?: \\)?\s*$" % re.escape(kind), section(text, LOG) or "", re.M))


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def with_entry(text, kind, fields, read_version=None):
    """-> (a design's text with an entry of kind holding fields, [(field, value)], appended to its log, the entry as
    it is written): the entry takes its count among its kind and the UTC time it is appended; the header's Version is
    set to the version the log gives with the entry appended; the entry holds the version its work read, a
    check's the version its report read, read_version, and any other's the version as it is appended, each left out
    at 0.1.0, its default; and the log's section is created where the design holds none, where the form puts it."""
    count, body = next_count(text, kind), section(text, LOG)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    version = version_text(design_version(log_entries(text) + [(kind, count, dict(fields))], steer_changes(text)))
    text = with_version(text, version)
    at = version_text(read_version) if read_version is not None else version
    stamp = [] if at == version_text(FIRST_VERSION) else ["  **%s:** %s" % (VERSIONED, at)]
    # the entry a record, an item two spaces beyond its key, each line a line opening a field's key follows ending with
    # a space and a backslash
    own = ["- **Entry:** %s-%d" % (kind, count), "  **Timestamp:** " + now] + stamp + ["  **%s:** %s" % f for f in fields]
    block = "\n".join("  " + l + (" \\" if n < len(own) - 1 else "") for n, l in enumerate(own))
    if body is not None and not re.search(r"^\*\*Records:\*\*\s*$", body, re.M):
        # a section copied from the form holds its placeholder alone, which the first entry replaces
        m = part_span(text, LOG)
        text = text[:m[0]] + text[m[1] + len(body):].lstrip("\n")
        body = None
    if body is None:
        # the section stands where the form puts it, before the sections that follow it
        after = SECTIONS[SECTIONS.index(LOG) + 1:]
        m = next((m for m in (part_span(text, s) for s in after) if m), None)
        start = m[0] if m else len(text.rstrip("\n")) + 1
        return text[:start] + "## %s\n\n**Records:**\n%s\n\n" % (LOG, block) + text[start:], block
    m = part_span(text, LOG)
    end = m[1] + len(body)
    return text[:m[1]] + body.rstrip("\n") + "\n\n" + block + "\n" + ("\n" if end < len(text) else "") + text[end:], block


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entries enabling the autopilot, disabling it and stopping it at a call
AUTOPILOT_ENABLED, AUTOPILOT_DISABLED, AUTOPILOT_USER_ANSWER = "autopilot-enabled", "autopilot-disabled", "autopilot-user-answer"
AUTOPILOT_RULE = ("specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks "
                  "[Name: autopilot-entries-where-the-log-allows]")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
def autopilot_enabled(entries):
    for entry in reversed(entries):
        if entry[0] == AUTOPILOT_DISABLED or starts_major(entry):
            return False
        if entry[0] == AUTOPILOT_ENABLED:
            return True
    return False


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
def autopilot_problems(entries, kind, changes=None):
    """Return refusal reasons for appending kind to this history, using the recorded steering changes."""
    enabled = autopilot_enabled(entries)
    if kind == AUTOPILOT_ENABLED and not agreed_before(entries + [(kind, 0, {})], len(entries)):
        return ["an %s entry standing before the %s entry of the design's current major version: the autopilot is "
                "enabled only once its goals and its frame are agreed" % (kind, GOALS_AGREED)]
    if (kind == AUTOPILOT_ENABLED and any(e[0] == HISTORY for e in entries)
            and activity_progress(entries, changes or {})[0] is not True):
        return ["an %s entry while the log shows no agreement to the frame of the design's current major version: the "
                "autopilot is enabled only once its goals and its frame are agreed" % kind]
    if kind == AUTOPILOT_ENABLED and enabled:
        return [f"an {kind} entry while the autopilot is enabled in this major version"]
    if kind in (AUTOPILOT_DISABLED, AUTOPILOT_USER_ANSWER) and not enabled:
        return [f"an {kind} entry while the autopilot is not enabled in this major version"]
    return []


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against
# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: autopilot-entries-where-the-log-allows]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-names-a-stamped-report]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
def log_entry(value):
    """--log-entry DESIGN KIND [FIELD=VALUE ...]: appends an entry to the design's log, its count among its kind and
    the UTC time it is appended. It refuses an entry out of its type; an entry the freeing of a design alone appends;
    any entry to a design outside a plans folder or with an invalid Status; any entry except observation-triaged
    pending release from a finished or gone design; an entry of work past the frame to a design naming an unfinished
    design, as held_back gives them; and a check's entry until its report holds a current stamp or a verified failure
    receipt for a completed unsuccessful pass proving fixes with a counted finding. The counts and the version its
    Reading holds are taken from the report. An entry answering an audit's Request takes the audit and its report from
    that Request, and an `audit-completed` entry of the specs is refused until the run has ended and takes its
    Unanswered count from the run. It reads the design's header and log, for a steer the names of its steering
    decisions, for an entry naming sub-scopes the canon's table of them, and for a refusal guarding the workflow what
    that refusal reads. It checks a check's report no further and runs no test. An `entered`, `plan-approval` or
    `apply` entry moves the design's Status to the state it records, in the same write, and a finished design keeps
    its Status. Appending the `apply` entry in a project with no version control, it keeps in the design's folder a
    copy of the files under review, which a targeted run reads its change against; -> 0, 1 where it is refused, 2 for
    a usage error."""
    if len(value) < 2:
        sys.stderr.write("--log-entry takes a design document, a kind and the kind's fields as FIELD=VALUE\n")
        return 2
    design = design_file(value[0])
    if design is None:
        return 2
    kind, pairs = value[1], value[2:]
    if any("=" not in p for p in pairs):
        sys.stderr.write("--log-entry: each field is given as FIELD=VALUE\n")
        return 2
    fields = [tuple(s.strip() for s in p.split("=", 1)) for p in pairs]
    values, counts, kinds, declared = log_type()
    if declared or kind not in kinds:
        return report("log-entry, not logged", [(design.stem, p) for p in
                                                     [p for _, p in declared] + entry_problems(kind, fields, values, counts, kinds)])
    if kind in HISTORICAL_TRIAGES:
        return report("log-entry, not logged", [(LOG_RULE, f"{kind} is a read-only historical triage, use {TRIAGE}")])
    if kind == OLD_REASSESSMENT:
        return report("log-entry, not logged", [(LOG_RULE, "a `reassessment` entry, written in no entry now: the step "
                                                 "back takes a `step-back` entry, and a design reassessment a "
                                                 "`design-reassessment` entry")])
    if any(k == CUTS_SHORT for k, _ in fields):
        return report("log-entry, not logged", [(LOG_RULE, "a Cuts Short, written in no entry now: a check's report "
                                                 "states how it ended, and the Running Work holds the calls on work "
                                                 "that had handed nothing back")])
    given = [k for k, _ in fields if counts.get(k)]
    if given:
        return report("log-entry, not logged", [(COUNT_RULE, "a count given, which is taken from the check's report "
                                                      "alone: " + ", ".join(given))])
    held = dict(fields)
    if SETTLED_JUDGMENTS in held:
        return report("log-entry, not logged", [(LOG_RULE, "Settled Judgments is derived from the checked round")])
    if "Report Digests" in held or "Frame Changes" in held:
        return report("log-entry, not logged", [(LOG_RULE, "evidence fields are generated by the script")])
    # a design reassessment's entry states its cause, and holds what the user decided and its diagnosis where that
    # cause is a step back, and neither for a changed foundation
    if kind == DESIGN_REASSESSMENT and CAUSE not in held:
        return report("log-entry, not logged", [(LOG_RULE, "a design-reassessment entry holding no Cause: it states "
                                                 "what caused the design reassessment, `%s:` and each design the design "
                                                 "was freed from, or `%s:` and what brought the design to the step back"
                                                 % (CHANGED_FOUNDATION, STEP_BACK))])
    # the entries of a design freed for a changed foundation are appended by the freeing alone, with the names it
    # removes
    freeing = (kind == DESIGN_REASSESSMENT and (read_cause(held[CAUSE]) or ("",))[0] == CHANGED_FOUNDATION) \
        or (kind == "entered" and held.get("Reason") == FREED)
    if freeing:
        return report("log-entry, not logged", [(BLOCKS_RULE, "an entry of a design freed for a changed foundation, which "
                                                 "--free-design alone appends, as it removes each name of a finished or "
                                                 "gone design from the design's Depends On Designs")])
    refused = held_back(design, kind)
    if refused:
        return report("log-entry, not logged", [(design.stem, p) for p in refused])
    raw = design.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    so_far = log_entries(text)
    active = any(k == HISTORY for k, _, _ in so_far)
    if kind == "observation-triaged" and not active:
        # This call can precede freeing. Publish the boundary and the triage in the same write.
        text, _ = with_entry(text, HISTORY, history_fields(design.resolve(), text))
        so_far = log_entries(text)
        active = True
    if kind == HISTORY:
        if fields or active:
            return report("log-entry, not logged", [(design.stem, "history boundary is generated once")])
        fields = history_fields(design.resolve(), text)
    elif kind in VALIDATIONS or kind == "dependencies-cleared":
        return report("log-entry, not logged", [(design.stem, "only the originating action records " + kind)])
    elif not active and (ACTIVITY in kinds[kind] or kind in ("frame-agreed", "drafting-finished")):
        if kind in (*READINGS, "direct-edit") and ACTIVITY not in held:
            kinds[kind] = tuple(k for k in kinds[kind] if k != ACTIVITY)
        else:
            return report("log-entry, not logged", [(design.stem, "start activity history first")])
    running, unrecorded = unrecorded_attempts(design.resolve()) if active else (False, [])
    if running or unrecorded:
        return report("log-entry, not logged", [(design.stem, p) for p in unrecorded or [
            VALIDATION_RUNNING + ": log the entry once it ends"]])
    if kind in (*READINGS, "review-started") and (ACTIVITY in held or "Value" in held or (kind in READINGS and "Subject" in held)):
        return report("log-entry, not logged", [(LOG_RULE, "the script supplies the reading proof")])
    if kind in (*READINGS, "plan-change", "review-started") and (active or step_back_due(so_far, dependency_named(text), design)):
        launch = kind == "review-started"
        if launch and review_stage(text) == "drafting":
            return report("log-entry, not logged", [(design.stem, "current drafting completion missing or unknown")])
        proof = launch_proof(design, text, so_far, held.get("Subject")) if launch else None
        action = readiness(so_far, launch, proof, dependency_named(text), launch and already_reported(design, held.get("Subject")), design)
        if action not in ("allow revision", "record the start before dispatch"):
            if launch and not over_applied(so_far) and action.endswith("the missing reading"):
                action += ": current self-review followed by successful validation required for a plan or proposal"
            return report("log-entry, not logged", [(LOG_RULE, action)])
        if launch:
            fields.extend(("Value", item) for item in proof)
        if kind == "self-review" and review_stage(text, self_review=True) == "steps" and review_digest(kind, so_far) != plan_digest(text):
            return report("log-entry, not logged", [(LOG_RULE, "repeat design-refactor-refine on the current plan")])
    if kind == "frame-change":
        if len(fields) != 1 or not held.get("Subject"):
            return report("log-entry, not logged", [(LOG_RULE, "frame-change needs only Subject")])
        try:
            fields = frame_change_activity(text, held.pop("Subject"))
        except ValueError as exc:
            return report("log-entry, not logged", [(LOG_RULE, str(exc))])
    if "Subject" in held:
        parts = [v for k, v in fields if k == "Value"]
        fields = [(k, v) for k, v in fields if k not in ("Subject", "Value")]
        if ACTIVITY not in kinds[kind] or sum(p.split("=", 1)[0].strip() == "Subject" for p in pairs) != 1:
            return report("log-entry, not logged", [(design.stem, "expected one activity subject")])
        position = kinds[kind].index(ACTIVITY)
        fields[position:position] = activity_fields(held["Subject"], parts if len(parts) > 1 else next(iter(parts), None))
    if BASIS in held:
        return report("log-entry, not logged", [(LOG_RULE, "Review Basis is generated by the script")])
    if active and kind == "review-started" and over_applied(so_far):
        if not str(activity_data(dict(fields)).get("subject")).startswith("post-apply-review-"):
            return report("log-entry, not logged", [(design.stem, "expected post-apply review over applied work")])
    if active and kind in ("frame-agreed", "review-started", "self-review") and not over_applied(so_far):
        stage = review_stage(text, self_review=kind == "self-review")
        if kind == "frame-agreed":
            stage = "proposal"
        elif stage == "drafting":
            return report("log-entry, not logged", [(design.stem, "current drafting completion missing or unknown")])
        if kind == "self-review" and stage == "steps" and (section(text, "Design Plan Steps") or "").strip() == NOT_YET_DRAFTED:
            return report("log-entry, not logged", [(design.stem, "its steps are not yet drafted")])
        if kind == "review-started" and not str(activity_data(dict(fields)).get("subject")).startswith("adversarial-review-"):
            return report("log-entry, not logged", [(design.stem, "expected adversarial review before the apply")])
        if kind != "frame-agreed" or activity_progress(so_far, steer_changes(text))[0] is not True:
            fields.append((BASIS, review_basis(text, stage)))
    # an autopilot entry only where the log allows it, by whether the autopilot stands enabled as it is appended
    refused = autopilot_problems(so_far, kind, steer_changes(text))
    if refused:
        return report("log-entry, not logged", [(AUTOPILOT_RULE, p) for p in refused])
    # each kept observation held to its form as each entry is appended, through the apply as before it
    kept = observation_problems(design, text)
    if kept:
        return report("log-entry, not logged", [(OBSERVATION_RULE, p) for p in kept])
    count = next_count(text, kind)
    if kind in AUDIT_OUTCOMES + (REQUEST, TRIAGE, BYPASS, UNFINISHED_CALL):
        if kind != REQUEST and not is_applying(text):
            return report("log-entry, not logged", [(LOG_RULE, f"{kind} stands outside an apply")])
        if len(held) != len(fields) or any("\n" in v or "\r" in v for _, v in fields):
            return report("log-entry, not logged", [(LOG_RULE, "duplicate or multiline audit field")])
        if kind in AUDIT_OUTCOMES + (TRIAGE, UNFINISHED_CALL):
            request = held.get("Request", "")
            origin = next((f for k, n, f in so_far if k == REQUEST and f"{k}-{n}" == request), None)
            if not origin:
                return report("log-entry, not logged", [(LOG_RULE, "unknown audit Request: " + request)])
            for key in ("Audit", "Audit Report"):
                held.setdefault(key, origin.get(key, ""))
            # the count the report names, taken from the run and never from its writer
            if kind == "audit-completed" and held["Audit"] == "specs":
                count_left = kept_answers().unanswered(repo_root() / held["Audit Report"])
                if count_left is None:
                    return report("log-entry, not logged", [(LOG_RULE, "the audit's run has not ended: run --join-answers until it writes its report")])
                held["Unanswered"] = str(count_left)
    try:
        dispatch = (design, text) if kind == REQUEST else None
        _, current = audit_history(so_far + [(kind, count, held)], dispatch=dispatch)
        if kind in AUDIT_OUTCOMES + (REQUEST, TRIAGE, BYPASS, UNFINISHED_CALL):
            fields = [(k, held[k]) for k in kinds[kind] if k in held] + [(k, v) for k, v in fields if k not in kinds[kind]]
        if kind == "audit-completed":
            run = current[held["Audit"]]
            path = audit_destination(repo_root(), AUDIT_SKILLS[run.audit], run.path)
            mismatch = assignment_scope_problems(path, run.scope, run.targeted) + matching_run(repo_root(), path, run)
            if run.audit == CODE:
                mismatch += incomplete_code_report(path)
            if mismatch:
                raise ValueError(mismatch[0] + ". Record audit-failed for a confirmed unusable return.")
    except (ValueError, OSError, RuntimeError) as error:
        return report("log-entry, not logged", [(LOG_RULE, str(error))])
    # a check's entry, distinct from a launch recording its settings, names its report, which stands in the design's folder before the entry does
    read_version = None
    if report_fields(kinds[kind]):
        root = repo_root()
        report_path = report_file(design, kind, count)
        if not report_path.is_file():
            return report("log-entry, not logged", [(design.stem, "a check's entry whose report does not stand in "
                                                          "the design's folder: " + rel_to(report_path, root))])
        # no check's entry before the agreement of its major version's goals, the major version its report's Reading
        # records, or, where the Reading records none, the design's current one
        accepted_text = report_path.read_text(encoding="utf8")
        found = read_report(accepted_text)
        if not agreed_before(so_far + [(kind, count, {})], len(so_far), report_version(found)):
            return report("log-entry, not logged", [(GOALS_AGREED_RULE, "a check's entry with no goals-agreed entry "
                                                     "before it in its major version, the one its report's Reading "
                                                     "records, or the design's current one where it records none")])
        # the report validated apart, by its stamp, which the appending reads in place of checking the report again or
        # running a test
        judgments = round_judgments(design, so_far) if kind in REVIEWS else None
        problems = stamp_problems(root, text, kind, so_far, report_path, judgments, accepted_text)
        if problems and kind == "self-review" and proving_fixes(so_far):
            negative = report_path.with_suffix(".unsuccessful")
            files = report_stamp_files(root, text, kind, so_far, design)
            receipt = negative.read_bytes() if negative.is_file() else None
            if report_stamp(accepted_text) is None and receipt == report_hash(root, accepted_text, files).encode():
                problems = []
        if problems:
            return report("log-entry, not logged", problems)
        if judgments is not None:
            keys = (f"{JUDGMENT}-{path.stem}" for path in judgments.reports)
            fields.append((SETTLED_JUDGMENTS, "; ".join(keys) or "none"))
        # the entry holds the version its report read, one the log held
        read_version = report_version(found)
        versions_held = [FIRST_VERSION] + versions(so_far, steer_changes(text))
        if read_version is not None and read_version not in versions_held:
            return report("log-entry, not logged", [(ENTRY_AT_VERSION_READ, "%s's Reading holds Design Version %s, a "
                                                     "version the design's log never held"
                                                     % (rel_to(report_path, root), version_text(read_version)))])
        if active and kind in READINGS:
            value = plan_digest(text)
            if kind == "self-review" and review_stage(text, self_review=True) == "proposal":
                value = dict(fields)[BASIS]
            if kind == "self-review" and over_applied(so_far):
                value = report_stamp(accepted_text) or "failed:" + receipt.decode("utf8")
            fields.extend(activity_fields(f"{kind}-{count}", value))
        if "Report Digests" in kinds[kind]:
            bodies = [accepted_text]
            if judgments is not None:
                bodies.extend(data.decode("utf8") for data in judgments.reports.values())
            fields.append(("Report Digests", report_digests(bodies)))
        taken = report_counts(found)
        if BASIS in dict(fields) and ("Review Basis: " + dict(fields)[BASIS]) not in (section(accepted_text, "Script Output") or "").splitlines():
            return report("log-entry, not logged", [(design.stem, "self-review belongs to different work")])
        # the kind's fields in their declared order, each count the report's; a field the kind does not give kept, so it
        # is refused as one out of its type
        fields = [(k, str(taken[k])) if counts.get(k) else (k, dict(fields)[k]) for k in kinds[kind]
                  if counts.get(k) or k in dict(fields)] + [(k, v) for k, v in fields if k not in kinds[kind]]
    if active and kind in ("frame-change", "steer", "frame-invalidated"):
        if not any(k == "inventory-started" for k, _, _ in so_far):
            text, _ = with_entry(text, "inventory-started", activity_fields(so_far[-1][2]["Entry"]))
            so_far = log_entries(text)
        if kind != "frame-change":
            changes = steer_changes(text)
            try:
                pending = inventory_queue(so_far, changes)
                links = frame_links(pending, (kind, count, dict(fields)), changes)
            except (KeyError, ValueError) as exc:
                return report("log-entry, not logged", [(LOG_RULE, str(exc))])
            fields.append(("Frame Changes", links))
    problems = entry_problems(kind, fields, values, counts, kinds)
    if kind == DESIGN_REASSESSMENT and not problems and "Diagnosis" in dict(fields):
        decisions = fact_values("design reassessment")
        if dict(fields).get("Decision") not in decisions:
            problems.append("a design-reassessment entry's Decision is not one of %s: %s"
                            % (", ".join(decisions), dict(fields).get("Decision")))
        problems += diagnosis_problems(repo_root(), design, text, count, dict(fields))
    # the Reason of an `entered` entry is a value the entry reason takes now, so an old log's value is appended in
    # no entry
    if kind == "entered" and not problems:
        reasons = fact_values("entry reason")
        if dict(fields).get("Reason") not in reasons:
            problems.append("an entered entry's Reason is not one of %s: %s" % (", ".join(reasons), dict(fields).get("Reason")))
    if kind == TRIAGE and not problems:
        run = current[held["Audit"]]
        try:
            triaged_report(root, found, run)
        except (ValueError, OSError, RuntimeError) as error:
            problems.append(str(error))
    if problems:
        return report("log-entry, not logged", [(design.stem, p) for p in problems])
    # the version after this entry raises it, written to the header, and stamped on the entry, a check's at the
    # version its report read
    new, block = with_entry(text, kind, fields, read_version)
    if kind in STATUS_ENTERED and dict(read_design(design)[1]).get("Status") not in FINISHED:
        new = with_status(new, STATUS_ENTERED[kind])
    if active or kind == HISTORY:
        errors = activity_problems(design.resolve(), new, appending=kind)
        if errors:
            return report("log-entry, not logged", [(design.stem, p) for p in errors])
    if active and kind == "branch-created":
        branch, base = activity_data(dict(fields))["value"]
        head = subprocess.run(["git", "show-ref", "--verify", "--hash", "refs/heads/" + branch],
                              cwd=repo_root(), capture_output=True, text=True, **NO_WINDOW)
        if head.returncode or head.stdout.strip() != base:
            return report("log-entry, not logged", [(design.stem, "branch does not point to authorized base")])
    if active and kind == "handoff-chosen":
        baseline = design_folder(design.resolve()) / "scratch" / "destinations" / f"{kind}-{count}.json"
        save_attempt(baseline, destination_records(design.resolve(), activity_data(dict(fields))["value"]))
    if active and kind in ("design-spawned", "follow-up-logged", "handoff-updated"):
        execution = activity_data(dict(fields))
        decision = execution["subject"]
        work = next(activity_data(f)["subject"] for _, _, f in so_far if f["Entry"] == decision)
        baseline = design_folder(design.resolve()) / "scratch" / "destinations" / (decision + ".json")
        before = json.loads(read(baseline)) if baseline.is_file() else {}
        after = destination_records(design.resolve(), execution["value"])
        if kind == "follow-up-logged" or kind == "handoff-updated" and "approved" in before:
            witnessed = (("follow-up-logged" in before) == (kind == "handoff-updated")
                         and after.get("follow-up-logged") is not None
                         and after["follow-up-logged"] == before.get("approved")
                         and after["follow-up-logged"] != before.get("follow-up-logged"))
        elif kind == "handoff-updated":
            witnessed = any(k == "design-spawned" and k in before and body.count(work) > before[k].count(work)
                            for k, body in after.items())
        else:
            witnessed = (kind not in before and kind in after
                         and kind + ":" + execution["value"] in linked_activities(design.resolve()))
        if not witnessed:
            return report("log-entry, not logged", [(design.stem, "no matching destination write for " + decision)])
        receipt = design_folder(design.resolve()) / "scratch" / "placements" / (decision + ".json")
        save_attempt(receipt, [f"{kind}-{count}", work, execution["value"]])
    # entering applying, where the project has no version control, the design script keeps a copy of the files
    # under review in the design's folder, which a targeted run reads its change against and which goes as the design
    # finishes. A refused entry leaves the copy that stands.
    if kind == "apply" and last_commit(repo_root()) is None:
        root, copy = repo_root(), design_folder(design) / APPLYING_COPY
        shutil.rmtree(copy, ignore_errors=True)
        keep_files(root, copy, evidence_revision(root))
    write_design(design, raw, new)
    print("== log-entry\n" + block + "\n")
    return 0


# ---------------------------------------------------------------- a check's report

REPORT_FORM = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md"
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
# where a report's form is declared: its parts are read from that declaration and its record types through the one
# reader of the record types the specs declare
REPORT_HOME = (REPORT_FORM, "Parts of a Check's Report")
FORM_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report"
COUNT_RULE = "specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts"
FIELDS_RULE = "specs/methodology/modeling-constructs.md § Fields"
BLANK_LINES_RULE = "specs/methodology/spec-style/markdown.md § Blank Lines"
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
REPORT_TITLE = "# Check's Report"
# the title's fields, and the one an adversarial review's report whose round stopped at the structure holds, with its
# one value
TITLE_FIELDS = ("Design", "Entry")
STOPPED_AT, THE_STRUCTURE = "Stopped At", "the structure"
# @canon-spec specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment
GOAL_COMPARISON, GOAL_JUDGMENTS = "Goal Comparison", "Goal Judgments"
COMPARED_GOALS, REVIEWER_ACCOUNT = "compared with reviewed goals", "reviewer's account only"
FRAME_COMPARISON, FRAME_JUDGMENTS = "Frame Comparison", "Frame Judgments"
COMPARED_FRAME = "compared with reviewed frame"
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entry kinds of the two reviews, the plan's first, and of a judgment handed to a cold agent
REVIEWS = ("adversarial-review", "post-apply-review")
JUDGMENT = "handed-off-judgment"
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Reading's Fields
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Settlement's Fields
# of the Reading's fields, the version of the design the check read, first, written by whoever writes the Reading, then a
# review's field or every other report's, a research report's further fields aside; and the Settlement's fields, in
# their order
READ_VERSION = "Design Version"
REVIEW_READING, OWN_READING = "Reviewer Readings", "Reads"
SETTLEMENT_FIELDS = ("Validated", "Ending", "Earlier Reports", "Settling Reads", "Settlements")
# @canon-spec specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp
# the Settlement's field holding the report's stamp, which the stamp leaves out
REPORT_STAMPED = ("Validated",)
STAMPED_REPORT_RULE = "specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-names-a-stamped-report]"
RECORDED_JUDGMENTS_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]"
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement
# the endings a report's Settlement states, the first held alone and each other followed by a comma and what ended it
OWN_SETTLING, DECIDED, CUT_SHORT = "its own settling", "decided", "cut short"
# @canon-spec specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part
# the parts a cold agent writes in a review's or a handed-off judgment's report, its Title among them, the parts the
# builder and the design script write in it, and the parts holding records, each by its type's Plural Name
REVIEWER_PARTS = ("Title", "Reading", GOAL_JUDGMENTS, FRAME_JUDGMENTS, "Findings", "Searches", COMPARISONS, "Read Assessments", "Traces", "Builder Checks",
                  "Delivery Records")
# the one part of a review's report both hands write: its reviewer's Searches, and the builder's after them
SEARCHES_PART = "Searches"
BUILDER_PARTS = ("Hand-back", "Script Output", "Causes", "Settlement")
HAND_BACK = "Hand-back"
# a Hand-back line: a part's name and the fingerprint of its text, and, for a review's Searches, the lines it covers
FINGERPRINT = re.compile(r"^- (?P<part>[A-Z][A-Za-z -]*?): (?P<sha>[0-9a-f]{64})(?:, (?P<n>\d+) lines)?$")
RECORD_PARTS = (GOAL_JUDGMENTS, FRAME_JUDGMENTS, "Findings", "Searches", COMPARISONS, "Read Assessments", "Traces", "Builder Checks",
                "Delivery Records", "Causes")
# @canon-spec specs/methodology/working-files/checks-report/finding.md § Finding
# a Finding's fields naming the parts of the design it bears on, by their Names, and the one citing the rules it breaks
ANCHORS = {"Affected Goals": "goals", "Affected Frame Outcomes": "outcomes", "Affected Step Objectives": "objectives"}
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
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Builder Check
# @canon-spec specs/methodology/working-files/checks-report/cause.md § Cause
# @canon-spec specs/methodology/working-files/checks-report/cause.md § Miss
# @canon-spec specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place
# @canon-spec specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record
# @canon-spec specs/methodology/working-files/checks-report/finding.md § Finding
# @canon-spec specs/methodology/working-files/checks-report/finding.md § Report Evidence
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading
# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Reading's Fields
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Settlement's Fields
# @canon-spec specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading
# @canon-spec specs/methodology/working-files/checks-report/search.md § Search
# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement
# the fields holding places, by the Plural Name of the type giving them or the part holding them, a Lands On and a
# Cause's Continues aside, which key_problems holds to their form and to a record that stands; those holding a single
# place; and those holding `none` where they hold no place
PLACE_FIELDS = {"Reading": ("Reads",), "Settlement": ("Earlier Reports", "Settling Reads"),
                "Reviewer Readings": ("Collecting Reads", "Earlier Reports", "Weighing Reads"),
                "Findings": (BROKEN_RULES,), "Report Evidence Items": ("Places",),
                COMPARISONS: ("Area",), "Questions for Reading": ("Place",),
                "Searches": ("Places",), "Read Assessments": ("Area",), "Builder Checks": ("Places Checked",),
                "Delivery Records": ("Places",),
                "Causes": ("Conflicting Steers",), "Misses": ("Place", "Reads"),
                "Settlements": ("Justifying Rules", CONFIRMED_BY), "Changed Places": ("Place", "Follows")}
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading
ONE_PLACE = {(COMPARISONS, "Area"), ("Questions for Reading", "Place"), ("Misses", "Place"), ("Read Assessments", "Area"), ("Changed Places", "Place"), ("Changed Places", "Follows"),
             ("Settlements", CONFIRMED_BY)}
NONE_HELD = {("Reading", "Reads"), ("Settlement", "Earlier Reports"), ("Settlement", "Settling Reads"),
             ("Reviewer Readings", "Collecting Reads"),
             ("Reviewer Readings", "Earlier Reports"), ("Reviewer Readings", "Weighing Reads"), ("Searches", "Places"),
             ("Findings", BROKEN_RULES)}
# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# the checks every self-review requires, and those it requires for each item its phase gives
EVERY_SELF_REVIEW = ("steers against the user's messages", "linked work")
USER_EDIT, WORKED_CASE, MISS_QUESTION, DIFFERENTIAL = "user edit", "worked case", "miss's question", "differential test"
CARRIED = "carried finding"
DIAGNOSIS_ANSWERED = "diagnosis answered"
# the check the first self-review of a major version requires, for each place the design's Problem names
PROBLEM_RE_EVALUATION = "problem re-evaluation"
# the check no self-review now requires, read for the mechanisms it identifies in a report that holds one
CONSTRUCT_CHOICE = "construct choice"
# the field naming the construct such a check gives the sections it names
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


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def report_parts():
    """-> [(part, heading, required, the rules its Holds cites)] from the table of parts the canon gives a check's
    report, in order."""
    path = REPORT_HOME[0]
    header, rows = canon_table(REPORT_HOME, "Part", "Heading", "Required", "Holds")
    out = []
    for row in rows:
        cells = dict(zip(header, row))
        if len(row) < len(header):
            continue
        heading = re.match(r"`([^`]+)`", cells["Heading"])
        rules = [path + " " + c if c.startswith("§") else c for c in re.findall(r"`([^`]+)`", cells["Holds"])]
        out.append((cells["Part"], heading.group(1) if heading else "", cells["Required"], rules))
    return out


# @canon-spec specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def canon_rule(rule, root=None):
    """-> a rule the shared readers name by its file's name alone, cited with its path: a document laid out as a folder
    named by its bare file name resolves to the file of its folder holding the section named. The folder is read from the root given, or from the canon of the files the script's own code stands in."""
    if rule.startswith("specs/"):
        return rule
    name, sep, rest = rule.partition(" § ")
    from spec_text import own_files
    base = Path(root) if root is not None else own_files()
    folder = base / "specs/methodology" / name[:-3]
    if not (base / "specs/methodology" / name).is_file() and folder.is_dir():
        found = folder_file(folder, rest)
        if found:
            return f"specs/methodology/{name[:-3]}/{found.name}{sep}{rest}"
    return "specs/methodology/" + rule


def report_types():
    """-> the record types the canon beside the script's own code declares, by their Plural Names, read through the one reader once, and
    read again where a check of another project's texts left its own setup in place."""
    canon = canon_texts()
    if record_types.SET_UP_FROM[0] is not canon:
        for state in (record_types.TYPES, record_types._TEXT_OF):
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def read_report(text):
    """-> a check's report as its form reads it: {"in_form", "title" {field: (value, 0-based line)}, "parts"
    [(part, 0-based line)], "blocks" {part: [field]}, "raw" {plural: records as the one reader gives them}, "records"
    {plural: [record]}, "settlements", "lines", "problems" [(rule, 1-based line, message)], "text"}. A report not opening with
    its title is one written before the form, read as holding no records. A Weighs Again, the field's name before Lands
    On, is read as its Lands On, as the canon has the design script read a logged report."""
    text = re.sub(r"^(\s*(?:- )?)\*\*Weighs Again:\*\*", r"\1**%s:**" % LANDS_ON, text.replace("\r\n", "\n"), flags=re.M)
    lines = text.split("\n")
    out = {"in_form": False, "title": {}, "parts": [], "blocks": {}, "raw": {}, "records": {p: [] for p in RECORD_PARTS},
           "settlements": [], "lines": lines, "problems": [], "text": text}
    first = next((i for i, l in enumerate(lines) if l.strip()), None)
    if first is None or lines[first].strip() != REPORT_TITLE:
        return out
    out["in_form"] = True
    k = record_types._next_nonblank(lines, first + 1, len(lines))
    if k < len(lines) and record_types.opens_key(lines[k]) and not record_types._indent(lines[k]):
        block, _ = record_types.read_block(lines, k, 0, len(lines))
        out["title"] = {f["key"]: (str(record_types.value_of(f)).strip(), f["line"]) for f in block}
    for lineage, (h, end) in sorted(sections(text).items(), key=lambda s: s[1][0]):
        if " § " in lineage:
            out["problems"].append((FORM_RULE, h + 1, "a heading beneath a part's, where the form gives none: " + lineage))
            continue
        out["parts"].append((lineage, h))
        if lineage in RECORD_PARTS:
            recs, problems = record_types.parse_records(text, lineage)
            out["problems"] += [(rule, i + 1, msg) for rule, i, msg in problems]
            out["raw"][lineage] = recs
            out["records"][lineage] = [as_record(r) for r in recs if r and r[0][0] is not None]
        elif lineage in ("Reading", "Settlement"):
            k = next((i for i in range(h + 1, end) if record_types.opens_key(lines[i]) and not record_types._indent(lines[i])), None)
            block, j = record_types.read_block(lines, k, 0, end) if k is not None else ([], h + 1)
            out["blocks"][lineage] = block
            rest = record_types._next_nonblank(lines, j, end)
            if rest < end:
                out["problems"].append((FORM_RULE, rest + 1, "the %s part holds something other than its fields" % lineage))
            # a field of the part holding records: the Reading's Reviewer Readings and the Settlement's Settlements
            for f in block:
                value = record_types.value_of(f)
                if (lineage, f["key"]) in (("Reading", REVIEW_READING), ("Settlement", "Settlements")):
                    recs = value if isinstance(value, list) else []
                    out["raw"][f["key"]] = recs
                    if f["key"] == "Settlements":
                        out["settlements"] = [as_record(r) for r in recs if r and r[0][0] is not None]
    return out


# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement
def report_version(rep):
    """-> the version of the design a report's check read, its Reading's Design Version, or None where it holds none,
    a report written before the field."""
    value = next((str(record_types.value_of(f)) for f in rep["blocks"].get("Reading", []) if f["key"] == READ_VERSION), "")
    return parse_version(value.strip().strip("`"))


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
    path, target, selector = parse_citation(m.group(2), None)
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
def places_problems(rep, types, taken_up=frozenset()):
    """-> [(rule, message)]: each value holding places in a report out of the form the canon gives a report, a list
    of Spec of Record addresses with their paths, one to an item, or one such address alone; `none` where its field holds it; a
    value standing at a line taken_up gives passed over."""
    out = []

    def check(line, where, owner, key, value):
        items = [l.strip() for l in str(value).split("\n") if l.strip()]
        if line in taken_up or (items == ["none"] and (owner, key) in NONE_HELD):
            return
        where = "line %d, %s" % (line + 1, where)
        if (owner, key) in ONE_PLACE and len(items) != 1:
            out.append("%s's %s holds %d places, where it holds one Spec of Record address" % (where, key, len(items)))
        out.extend("%s's %s holds an item that is no Spec of Record address of a place with its path: %s" % (where, key, i)
                   for i in items if not place_of(i))

    def walk(plural, recs):
        for rec in recs:
            for key, value, line in rec:
                if key is None:
                    continue
                if isinstance(value, list):
                    held = types.get(plural, {}).get("holds", {}).get(key)
                    if held:
                        walk(held[0], value)
                elif key in PLACE_FIELDS.get(plural, ()):
                    check(line, "a record of %s" % plural, plural, key, value)
    for plural, recs in rep["raw"].items():
        walk(plural, recs)
    for part, fields in rep["blocks"].items():
        for f in fields:
            if f["key"] in PLACE_FIELDS.get(part, ()):
                check(f["line"], "the %s part" % part, part, f["key"], record_types.value_of(f))
    return [(FORM_RULE, p) for p in out]


# @canon-spec specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def report_places(rep, taken_up=frozenset()):
    """Collect live citations and their search keys. An assigned historical identifier belongs to its
    own comparison only. Exempt its Reads entry only when no current comparison needs that place."""
    out = []
    comparisons = rep["records"].get(COMPARISONS, [])
    def historical(row):
        return row.get("Result") == "no reading" or row.get("Source") == "none"

    retired = {place_of(row["Area"]) for row in comparisons if row.get("Area") and historical(row)}
    live = {place_of(row["Area"]) for row in comparisons if row.get("Area") and not historical(row)}
    historical_reads = retired - live

    def walk(plural, recs, search=None):
        for rec in recs:
            key_of = next((str(v).strip().strip("`") for k, v, _ in rec if k == "Search"), None) if plural == "Searches" else search
            for key, value, line in rec:
                if key is None:
                    continue
                if isinstance(value, list):
                    held = report_types().get(plural, {}).get("holds", {}).get(key)
                    if held:
                        walk(held[0], value, key_of)
                elif key in PLACE_FIELDS.get(plural, ()) and line not in taken_up:
                    if plural == COMPARISONS and key == "Area" and historical(as_record(rec)):
                        continue
                    out.extend((p, key_of) for p in place_list(value))
    for plural, recs in rep["raw"].items():
        walk(plural, recs)
    for part, fields in rep["blocks"].items():
        for f in fields:
            if f["key"] in PLACE_FIELDS.get(part, ()) and f["line"] not in taken_up:
                out.extend((p, None) for p in place_list(record_types.value_of(f))
                           if part != "Reading" or f["key"] != OWN_READING or p not in historical_reads)
    return out


def search_commits(rep):
    """-> {a Search's key: the commit it names}, for each Search of a report naming one."""
    return {s.get("Search", "").strip().strip("`"): search_target(s)[1] for s in rep["records"]["Searches"]
            if search_target(s)[1]}


def a_design(path):
    """-> whether a path is a design document's, a working file in a plans folder. A brief, which stands beside the
    plans folders, is none."""
    return path.endswith(".md") and is_working_file(path) and "/plans/" in "/" + path and "/plans/briefs/" not in "/" + path


# @canon-spec specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def versions_read(root, design_text, search_commits=()):
    """-> a reading, given a path and the key of the Search naming it or None, of the file's text in each version its
    check could read: as it stands at root, as the last commit held it and as the commit search_commits gives that
    Search held it, None standing for a directory, and design_text first for a design document."""
    root, trees = Path(root), {}

    def tree(commit):
        if commit not in trees:
            try:
                trees[commit] = spec_text.CommitTree(root, commit)
            except (OSError, subprocess.CalledProcessError, ValueError, UnicodeDecodeError):
                trees[commit] = None
        return trees[commit]

    def texts(path, search=None):
        held = [design_text] if a_design(path) else []
        for base in [root] + [t for t in (tree("HEAD"), tree(search_commits[search]) if search in search_commits else None) if t]:
            try:
                node = base / path
                if node.is_file():
                    held.append(node.read_text(encoding="utf-8").replace("\r\n", "\n"))
                elif node.is_dir():
                    held.append(None)
            except (OSError, subprocess.CalledProcessError, UnicodeDecodeError):
                continue
        return held

    return texts


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
# @canon-spec specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def unresolved_places(root, design_text, places, search_commits):
    """-> a problem line for each of places, each a (place, Search), that resolves in no version its check could
    read, naming the first of its file, section or part that is missing. A place is looked up in the files as they
    stand at root, as the last commit held them and, for a Search's places, as the commit search_commits gives
    that Search; a place naming a step's Draft is looked up in design_text."""
    texts, out, seen = versions_read(root, design_text, search_commits), [], set()
    for place, search in places:
        if (place, search) in seen:
            continue
        seen.add((place, search))
        path, lineage, selector = place
        held = texts(path, search)
        if not held:
            out.append("%s names a file that stands in no version its check could read: %s" % (cite(place), path))
            continue
        files = [t for t in held if t is not None]
        if lineage and not any(lineage in spec_text.lineages(t) for t in files):
            out.append("%s names a section that stands in no version its check could read: %s" % (cite(place), lineage))
            continue
        key = "; ".join(reading.squeeze(p) for p in selector.split(";")) if selector else ""
        if key and not a_design(path) and not any(holds_part(t, lineage, key) for t in files):
            out.append("%s names a part that stands in no version its check could read: %s" % (cite(place), selector))
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def holds_part(text, lineage, key):
    """-> whether a file's text holds the keyed part a key names within the section a lineage names, or within any
    section where the lineage is empty: a record or a table's row whose key equals the key, read as the search
    lists a file's keyed parts."""
    import search
    rows = search.markdown_lines(text)
    return any(k == key and (not lineage or title == lineage)
               for title, k, _, _ in search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search.markdown_headings(rows)))


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def words_at(text, lineage, key):
    """-> what a file's text holds at a place, each run of its white space one space: the whole of it, the section a
    lineage names with every section within it, or the keyed part a key names, the section where it holds no such
    part; None where it holds no such section."""
    import search
    lines, secs = text.split("\n"), sections(text)
    if lineage and lineage not in secs:
        return None
    at = sorted(whole_section(secs, lineage)) if lineage else range(len(lines))
    if key:
        rows, key = search.markdown_lines(text), reading.squeeze(key)
        parts = search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search.markdown_headings(rows))
        at = next((range(first - 1, last) for title, k, first, last in parts
                   if k == key and (not lineage or title == lineage)), at)
    return " ".join(" ".join(lines[n] for n in at if n < len(lines)).split())


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Finding's Quoted Words
def quoted_problems(root, design_text, rep):
    """-> [(rule, message)]: each item of a Finding's Quoted Words out of its double quotation marks, or standing at
    none of the Places beside it in any version its check could read. Evidence naming a design whose Version, 0.1.0
    where its header leaves it out, is no longer the one the report read is passed over."""
    texts, out = versions_read(root, design_text), []
    version = dict(opening_fields(header_text(design_text))).get("Version")
    moved_on = (FIRST_VERSION if version is None else parse_version(version)) != report_version(rep)
    for finding in rep["records"]["Findings"]:
        for evidence in finding.get("Evidence") or []:
            quoted = evidence.get("Quoted Words", "") if isinstance(evidence, dict) else ""
            places = place_list(evidence.get("Places", "")) if quoted else []
            if moved_on and any(a_design(p) for p, _, _ in places):
                continue
            read_ = [(place, t) for place in places for t in texts(place[0])]
            held = [words_at(t, place[1], place[2]) for place, t in read_ if t is not None]
            folders = [cite(place) for place in places if (place, None) in read_]
            for item in filter(None, (line.strip() for line in quoted.split("\n"))):
                words = re.fullmatch(r'"(.+)"', item)
                if not words:
                    said = "holds a Quoted Words item outside double quotation marks"
                elif any(" ".join(words[1].split()) in h for h in held if h):
                    continue
                else:
                    said = "quotes words that stand at none of its Places"
                    if folders:
                        said += ", and %s is a directory, which holds no words, so its Places must name the file" % folders[0]
                out.append((QUOTED_RULE, "Finding %s %s: %s" % (finding.get("Finding", ""), said, item)))
    return out


def settled_findings(settlement):
    """-> the keys of the Findings a Settlement settles, one to an item of its Settled Findings."""
    return [k.strip().strip("`").strip() for k in settlement.get("Settled Findings", "").split("\n") if k.strip()]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts
def last_words(rep):
    """-> {a Finding's key: the verdict it is counted by}: the Verdict of the Settlement settling it, else its own while no
    Settlement settles it."""
    out = {f.get("Finding", ""): f.get("Verdict", "") for f in rep["records"]["Findings"]}
    for s in rep["settlements"]:
        for k in settled_findings(s):
            if k in out:
                out[k] = s.get("Verdict", "")
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
def report_counts(rep):
    """-> each count of a check's entry from its report, each Finding counted once, by the Verdict of the
    Settlement settling it."""
    words = collections.Counter(last_words(rep).values())
    return {field: words[word] for field, word in COUNTED.items()}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
def require(out, where, rec, key, required, condition):
    """Holds a field its condition requires to the record, and one its condition does not give out of it."""
    if required and key not in rec:
        out.append("%s holds no %s, which its form requires %s" % (where, key, condition))
    elif not required and key in rec:
        out.append("%s holds a %s, which its form gives it only %s" % (where, key, condition))


def cause_key(value, report_rel):
    """-> the key of the Cause of the report at report_rel a value names, by its key alone or by a reference; else None."""
    place = place_of(value)
    if place is None:
        return value.strip() or None
    if place[0] == report_rel and place[1] == "Causes" and (place[2] or "").startswith("Cause: "):
        return place[2][len("Cause: "):]
    return None


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def goal_judgment_problems(rep, ctx):
    """Check the report author's account. Accepted cold parts never reach this check."""
    title = rep["title"]
    part_held = GOAL_JUDGMENTS in dict(rep["parts"])
    basis = title.get(GOAL_COMPARISON, ("",))[0]
    stopped = STOPPED_AT in title
    preapproval = ctx["kind"] == REVIEWS[0] or ctx["trace_outcome"]
    out = []
    if stopped and (not preapproval or title[STOPPED_AT][0].strip("`") != THE_STRUCTURE):
        out.append((FORM_RULE, "Stopped At is the structure in a pre-approval review"))
    logged = ctx.get("logged", False)
    changes = steer_changes(ctx["design_text"])
    entries = ctx["entries"]
    version = report_version(rep)
    history = versions(entries, changes) if preapproval and not logged else []
    if preapproval and not logged and version is not None:
        if version > (history or [FIRST_VERSION])[-1]:
            out.append((FORM_RULE, "the review names a future design version"))
        elif not any(v == version and agreed_before(entries, i + 1, version) for i, v in enumerate(history)):
            out.append((FORM_RULE, "the review needs a version the log held with agreed goals"))
    if stopped and not logged:
        if ctx.get("stage") == "proposal":
            out.append((FORM_RULE, "a proposal has no steps at which to stop"))
        structural_rules = {
            ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step § Step Objective § Semantic Checks", "Name: objective-serves-its-goals"),
            ("specs/methodology/working-files/design-plan-step.md", "Design Plan Step § Step Objective § Semantic Checks", "Name: objective-states-an-outcome"),
            ("specs/methodology/working-files/design-document/frame-part.md", "Frame Outcome § Semantic Checks", "Name: outcome-upheld"),
        }
        failures = [f for f in rep["records"]["Findings"] if f.get("Verdict") in MARKS]
        affected = {n for f in failures for k in ("Affected Step Objectives", "Affected Frame Outcomes")
                    for n in names_of_text(f.get(k)) if n != "none"}
        cited = {p for f in failures for p in named_places(f.get(BROKEN_RULES, ""))}
        if not affected and not structural_rules.intersection(cited):
            out.append((FORM_RULE, "a structural stop needs a marked finding about the plan's structure"))
    if not preapproval or stopped:
        if part_held or GOAL_COMPARISON in title or FRAME_JUDGMENTS in dict(rep["parts"]) or FRAME_COMPARISON in title:
            out.append((FORM_RULE, "goal judgments and their comparison belong only to a full pre-approval review"))
        return out
    if GOAL_JUDGMENTS in ctx.get("written_before", ()):
        return out
    judgments = rep["records"][GOAL_JUDGMENTS]
    if not judgments:
        out.append((FORM_RULE, "a full pre-approval review holds no goal judgments"))
    if basis not in (COMPARED_GOALS, REVIEWER_ACCOUNT):
        out.append((FORM_RULE, "a full pre-approval review must state its Goal Comparison"))
    expected = None
    frame_known = False
    if not logged:
        version = version or FIRST_VERSION
        current = (history or [FIRST_VERSION])[-1]
        later_parts = {part for entry in entries if entry[0] == "steer" and entry_version(entry) > version
                       for name in set_names(entry) for part in changes_parts(changes.get(name))}
        goals_known = version[0] == current[0] and "the goals" not in later_parts
        frame_known = goals_known and later_parts.isdisjoint({"the Scope", "the Approach", "the Frame Outcomes"})
        if goals_known:
            expected = {r.get("Name"): r.get("Description") for r in
                        map(dict, records(section(ctx["design_text"], "Design Goals")) or [])}
        required = COMPARED_GOALS if expected is not None else REVIEWER_ACCOUNT
        if basis != required:
            out.append((FORM_RULE, "Goal Comparison must read %s" % required))
    findings = {f.get("Finding"): f for f in rep["records"]["Findings"]}
    plan = read_plan(ctx["design_text"])
    seen = set()
    for judgment in judgments:
        goal = judgment.get("Goal", "")
        if goal in seen:
            out.append((FORM_RULE, "repeated goal judgment for " + goal))
        seen.add(goal)
        if (not logged and any(spelling == goal for (_, kind, _), events in plan["name_history"].items()
                               if kind == "goal" for _, spelling in events)
                and not resolve_report_name(plan, "goal", goal, version)):
            out.append((FORM_RULE, "no historical binding for goal judgment " + goal))
        if expected is not None and (goal not in expected or judgment.get("Wording") != expected[goal]):
            out.append((FORM_RULE, "unrecognized goal or wording for " + goal))
        for question in ("Outcome Only", "Genuine Change"):
            answer = judgment.get(question)
            if answer == "met":
                continue
            finding = findings.get(answer, {})
            if finding.get("Verdict") != "design flaw" or goal not in names_of_text(finding.get("Affected Goals")):
                out.append((FORM_RULE, "%s for %s needs an upheld design flaw on this goal" % (question, goal)))
    if expected is not None:
        out.extend((FORM_RULE, "missing goal judgment for " + goal) for goal in sorted(expected.keys() - seen))
    if FRAME_JUDGMENTS not in ctx.get("written_before", ()):
        for judgment in judgments:
            if not judgment.get("Reason", "").strip():
                out.append((FORM_RULE, "missing directional reason for goal " + judgment.get("Goal", "")))
        out.extend(frame_judgment_problems(rep, ctx, findings, frame_known))
    return out


def frame_finding_places(finding):
    """The places named by the evidence for a failed frame judgment."""
    return {place for evidence in finding.get("Evidence", []) if isinstance(evidence, dict)
            for place in place_list(evidence.get("Places", ""))}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def frame_judgment_problems(rep, ctx, findings, frame_known):
    """Compare the frame of the version read when available. Failures name the exact part judged."""
    out = []
    basis = rep["title"].get(FRAME_COMPARISON, ("",))[0]
    if basis not in (COMPARED_FRAME, REVIEWER_ACCOUNT):
        out.append((FORM_RULE, "a full pre-approval review must state its Frame Comparison"))
    elif not ctx.get("logged") and basis != (COMPARED_FRAME if frame_known else REVIEWER_ACCOUNT):
        out.append((FORM_RULE, "Frame Comparison must read " + (COMPARED_FRAME if frame_known else REVIEWER_ACCOUNT)))
    framed = frame_parts(ctx["design_text"]) if frame_known else {}
    parts = [(heading, field) for heading, field, _, _ in FRAME_RECORDS] + [(OUTCOMES, "Records")]
    expected = {}
    for heading, field in parts:
        for item in records_read(framed.get(heading), field) or []:
            fields = values_of(item)
            if "Name" in fields and "Description" in fields:
                expected[record_types.value_of(fields["Name"])] = (heading, record_types.value_of(fields["Description"]))
    headings = {"The Design Frame § " + heading for heading, _ in parts}
    judgments = rep["records"][FRAME_JUDGMENTS]
    if not judgments:
        out.append((FORM_RULE, "a full pre-approval review holds no frame judgments"))
    seen = set()
    for judgment in judgments:
        part = judgment.get("Part", "")
        if part in seen:
            out.append((FORM_RULE, "repeated frame judgment for " + part))
        seen.add(part)
        item = expected.get(part)
        if frame_known and (item is None or judgment.get("Wording") != item[1]):
            out.append((FORM_RULE, "unrecognized frame part or wording for " + part))
        if not judgment.get("Reason", "").strip():
            out.append((FORM_RULE, "missing directional reason for frame part " + part))
        if judgment.get("Direction") == "met":
            continue
        finding = findings.get(judgment.get("Direction"), {})
        places = frame_finding_places(finding)
        possible = {"The Design Frame § " + item[0]} if item else headings
        if finding.get("Verdict") != "design flaw" or not any(
                (ctx["design_rel"], heading, "Name: " + part) in places for heading in possible):
            out.append((FORM_RULE, "Direction for " + part + " needs an upheld design flaw naming this frame part"))
    if frame_known:
        out.extend((FORM_RULE, "missing frame judgment for " + part) for part in sorted(expected.keys() - seen))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def form_problems(rep, ctx, types, parts):
    """-> [(rule, message)]: a report out of the form the canon gives a report: its title, its parts in their order
    and those its kind and its settling require, its Reading's and its Settlement's fields, and each record of the type
    its part or field names, with each field its conditions require and no other. Which hand's parts it holds turns on
    when it reads the report: ctx["reviewer"], as a cold agent's report is handed back or taken up, holds the parts
    that agent wrote, and no check after the take-up holds them again, each line ctx["taken_up"] gives being passed
    over, so such a report is then held in the builder's parts and in the order of its parts alone. A report the
    builder writes alone is held whole. A report the log holds is read under the form it was written with, as
    written_before gives it. A round the user ended, by the plan's approval or by a set of steers changing the goals or
    the frame, is settled with no Causes."""
    import spec_checks
    if not rep["in_form"]:
        return [(FORM_RULE, "the report does not open with its title, %s" % REPORT_TITLE)]
    taken_up, at = ctx["taken_up"], dict(rep["parts"])
    out = [(canon_rule(rule), "line %d: %s" % (line, msg)) for rule, line, msg in rep["problems"] if line - 1 not in taken_up]
    reviewer, kind, review, rule = ctx["reviewer"], ctx["kind"], ctx["kind"] in REVIEWS, ctx["rule"]
    # its title, which opens the report at its first line
    titled = 0 not in taken_up
    title = rep["title"] if titled else {}
    if titled:
        extra = [key for key in (STOPPED_AT, GOAL_COMPARISON, FRAME_COMPARISON) if key in title]
        if list(title) != list(TITLE_FIELDS) + extra:
            out.append((FORM_RULE, constructs.block_refusal("its title", list(title), list(TITLE_FIELDS) + extra,
                                                          TITLE_FIELDS, owner="its form")))
    for key, want in (("Design", ctx["design"]), ("Entry", ctx["entry"])):
        if key in title and title[key][0] != want:
            out.append((FORM_RULE, "its title's %s is %s, not %s" % (key, title[key][0], want)))
    if titled:
        out += goal_judgment_problems(rep, ctx)
    # its parts, in their order, each once, and those required: the order is the whole report's, held at every check
    order = [p for p, _, _, _ in parts]
    held = [p for p, _ in rep["parts"]]
    out += [(FORM_RULE, "a part the form does not give: " + p) for p in held if p not in order]
    known = [p for p in held if p in order]
    if known != sorted(known, key=order.index) or len(set(known)) != len(known):
        out.append((FORM_RULE, constructs.block_refusal("the report", known, order, noun="part", owner="its form")))
    # recs, every record the report holds, which a check of another part reads; own, the records this reading holds to
    # the form
    recs = rep["records"]
    own = {plural: [r for r in found if r["_line"] not in taken_up] for plural, found in recs.items()}
    settlements = rep["settlements"] + ctx["judgment_settlements"]
    required = {"Reading"} if reviewer else {"Settlement"} if taken_up else {"Reading", "Settlement"}
    # whether the round ended other than by its own settling: read from its Ending where it states one, else, for a
    # report written before the statement, from the log
    ending = report_ending(rep)
    ended = ctx.get("ended", False) if ending is None else ending != OWN_SETTLING
    if not reviewer:
        if kind == "self-review":
            required.add("Script Output")
        if review and ended is False and any(s.get("Verdict") in MARKS for s in settlements):
            required.add("Causes")
    for p in sorted(required - set(held), key=order.index):
        out.append((rule(p), "it holds no %s part, which its form requires of it" % p))
    if ended and "Causes" in held:
        out.append((rule("Causes"), "it holds a Causes part, though its round ended %s" % (
            "by the user" if ending is None else "`%s`" % ending)))
    # its Reading's field, and its Settlement's fields, in their order
    earlier = ctx.get("written_before", ())
    keys = [f["key"] for f in rep["blocks"].get("Reading", [])]
    want = [READ_VERSION, REVIEW_READING if review else OWN_READING]
    if "Assignments" in keys or ("Read Assessments" in held or COMPARISONS in held) and reviewer:
        if reviewer or "Research Scope" in keys:
            want.append("Research Scope")
        want.append("Assignments")
    reading = "Reading" in held and at["Reading"] not in taken_up
    if reading and keys != (want[1:] if READ_VERSION in earlier else want):
        out.append((rule("Reading"), constructs.block_refusal("its Reading", keys, want, want, owner="its form")))
    elif reading and READ_VERSION in keys and report_version(rep) is None:
        out.append((rule("Reading"), "its Reading's %s is not major.minor.revision" % READ_VERSION))
    cond = []
    if "Settlement" in held and not reviewer:
        keys = [f["key"] for f in rep["blocks"].get("Settlement", [])]
        if keys != [k for k in SETTLEMENT_FIELDS if k in keys] or any(k not in SETTLEMENT_FIELDS for k in keys):
            out.append((rule("Settlement"), constructs.block_refusal("its Settlement", keys, SETTLEMENT_FIELDS, owner="its form")))
        has = dict.fromkeys(keys)
        require(cond, "its Settlement", has, "Ending", owes_ending(kind) and "Ending" not in earlier,
                "where the report owes the statement of how its check ended")
        if "Ending" in keys and owes_ending(kind):
            ending = report_ending(rep)
            if ending is None:
                cond.append("its Settlement's Ending is neither `%s` nor `%s` or `%s` followed by a comma and what ended it"
                            % (OWN_SETTLING, DECIDED, CUT_SHORT))
            elif ending == DECIDED and not review:
                cond.append("its Settlement's Ending is `%s`, which only a review's round is" % DECIDED)
        require(cond, "its Settlement", has, "Earlier Reports", True, "always")
        require(cond, "its Settlement", has, "Settling Reads", review, "where the report is a review's")
        require(cond, "its Settlement", has, "Settlements", bool(recs["Findings"]), "where the report holds a Finding")
    out += [(rule("Settlement"), c) for c in cond]
    # each record of its type, a part's or a field's, its required fields and its values
    found, raw = [], rep["raw"]
    for plural in RECORD_PARTS + (REVIEW_READING, "Settlements"):
        if reviewer and plural not in REVIEWER_PARTS + (REVIEW_READING,):
            continue
        if plural in raw and plural in types:
            rows = [r for r in raw[plural] if not r or r[0][2] not in taken_up]
            got = []
            for read_as, spec in rows_as_written(plural, rows, types[plural], earlier, ctx.get("logged")):
                spec_checks._check_records(read_as, spec, REPORT_FORM, "the report", lambda i: i + 1, got, "its %s" % plural)
            found += [g for g in got if not ("Order" in earlier and plural == "Causes" and legacy_places(g[3]))]
    out += [(canon_rule(r), "line %d: %s" % (line, msg)) for r, _, line, msg in found]
    # each field its conditions require, and no other
    cond = []
    for f in own["Findings"]:
        where, mark = "line %d, Finding %s" % (f["_line"] + 1, f.get("Finding", "")), f.get("Verdict") in MARKS
        for key in ("Decision", "Possible Fix"):
            require(cond, where, f, key, mark, "where its Verdict is a mark")
        require(cond, where, f, "Evidence", f.get("Verdict") != "review observation", "where its Verdict is not a review observation")
        require(cond, where, f, "Lies In", mark and ctx["applied"], "where its Verdict is a mark and the report lies over applied work")
        if AUDIT_FINDINGS not in earlier:
            require(cond, where, f, AUDIT_FINDINGS, kind in AUDITS and f.get("Verdict") != "review observation",
                    "where the report is an audit's triage and its Verdict is not a review observation")
        for fix in f.get("Possible Fix") or []:
            if isinstance(fix, dict):
                require(cond, where + "'s Possible Fix", fix, "Fix", fix.get("Kind") == "tactical fix", "where its Kind is tactical fix")
                require(cond, where + "'s Possible Fix", fix, "Delivers", fix.get("Kind") in FIXES_OF_THE_PLAN, "where its Kind is design fix or step fix")
    out += [(rule("Findings"), c) for c in cond]
    members = impact_members()[0]
    plan = read_plan(ctx["design_text"])
    for assessment in own["Read Assessments"]:
        area = assessment.get("Area", "")
        for verdict in assessment_verdicts(assessment):
            goal = verdict.get("Goal", "")
            if not resolve_report_name(plan, "goal", goal, report_version(rep)):
                out.append((rule("Read Assessments"), "%s's Goals name %s, which is no design goal's Name" % (area, goal)))
            impact = names_of_text(verdict.get("Impact", ""))
            if not impact or set(impact) - set(members) or len(set(impact)) != len(impact) or "none" in impact and len(impact) > 1:
                out.append((rule("Read Assessments"), "%s for %s: Impact is not a list holding none alone or one or both of applies and changes" % (area, goal)))
    cond = []
    for s in own["Searches"]:
        where = "line %d, Search %s" % (s["_line"] + 1, s.get("Search", ""))
        named = names_of_text(s.get("Goals", ""))
        if logged_form(s):
            require(cond, where, s, "Goals", research_report(rep), "where it stands in a report of research")
        else:
            cond += search_form_problems(s, where)
            if navigation(s) and (not research_report(rep) or named != ["none"]):
                # An evidence search cannot be relabeled to avoid its coverage obligations.
                cond.append(where + " needs research navigation with Goals none")
            if "Requested Window" in s and (not research_report(rep) or unquoted(s.get("Kind", "")) != MEANING or not requested_window(s)):
                cond.append(where + " needs a positive Requested Window for research by meaning")
            if named == ["none"]:
                if not serves_no_goal(s, rep, ctx):
                    cond.append("%s's Goals hold none, which a reviewer's Search, one in the report of an audit's triage and one a "
                                "tactical fix names whose settled Findings each name no goal alone may hold" % where)
                continue
            if "none" in named:
                cond.append("%s's Goals hold none beside a goal, where none stands alone" % where)
        cond += ["%s's Goals name %s, which is no design goal's Name" % (where, g)
                 for g in named if g != "none" and not resolve_report_name(plan, "goal", g, report_version(rep))]
    out += [(rule("Searches"), c) for c in cond]
    cond = []
    for t in own["Traces"]:
        require(cond, "line %d, Trace %s" % (t["_line"] + 1, t.get("Trace", "")), t, "Outcome", ctx["trace_outcome"],
                "where the report is a self-review's before the apply, and no plan-approval entry of the phase stands "
                "before it but one an another-round entry follows")
        require(cond, "line %d, Trace %s" % (t["_line"] + 1, t.get("Trace", "")), t, "Paths", ctx["applied"],
                "where the report lies over applied work")
    out += [(rule("Traces"), c) for c in cond]
    cond = []
    for check in own["Builder Checks"]:
        if CONSTRUCT not in earlier:
            require(cond, "line %d, Builder Check %s" % (check["_line"] + 1, check.get("Check", "")), check, CONSTRUCT,
                    check.get("Kind") == CONSTRUCT_CHOICE, "where its Kind is construct choice")
    out += [(rule("Builder Checks"), c) for c in cond]
    # the parts the builder writes, which a report handed back does not hold yet
    if reviewer:
        return out
    cond = []
    for c in recs["Causes"]:
        where = "line %d, Cause %s" % (c["_line"] + 1, c.get("Cause", ""))
        naming = [s for s in settlements if cause_key(s.get("Cause", ""), ctx["report_rel"]) == c.get("Cause")]
        flaw = any(s.get("Verdict") in FLAWS for s in naming)
        unwritten = kind == REVIEWS[1] and any(s.get("Lies In") in ("the design plan", "handed on") for s in naming)
        require(cond, where, c, "Outcome", "Continues" in c, "where Continues is held")
        # Earlier rounds did not record membership. Their own Settlements can establish that Misses
        # is required, but cannot establish that no judgment justified a Misses already present.
        if flaw or SETTLED_JUDGMENTS not in earlier:
            require(cond, where, c, "Misses", flaw, "where it settles a design flaw or an implementation flaw")
        # a Cause settling only nits may hold the change that fixes them, but no Cause holds one its round does not write
        if flaw or unwritten or "Proposed Change" not in c:
            require(cond, where, c, "Proposed Change", flaw and not unwritten,
                    "where it settles a flaw, no Settlement naming it giving Lies In the design plan or handed on in a post-apply round")
        for miss in c.get("Misses") or []:
            if isinstance(miss, dict):
                asked, at = miss.get("Kind") == "question not asked", where + "'s Miss " + miss.get("Miss", "")
                for k in ("Place", "Reads"):
                    require(cond, at, miss, k, not asked, "where its Kind is not question not asked")
                for k in ("Question", "Answer"):
                    require(cond, at, miss, k, asked, "where its Kind is question not asked")
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict):
                for k in ("Search", "Reason"):
                    require(cond, where + "'s Proposed Change", change, k, change.get("Kind") == "tactical fix", "where its Kind is tactical fix")
                require(cond, where + "'s Proposed Change", change, "Decision Rewritten", change.get("Kind") in FIXES_OF_THE_PLAN, "where its Kind is design fix or step fix")
    out += [(rule("Causes"), c) for c in cond]
    cond = []
    for s in rep["settlements"]:
        where, mark = "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", "")), s.get("Verdict") in MARKS
        require(cond, where, s, "Lies In", mark and ctx["applied"], "where its Verdict is a mark and the report lies over applied work")
        # a Settlement answers each earlier change a finding it settles names, a change or none
        if any(f.get(LANDS_ON, "").strip("` ") not in ("", "none") for f in findings_of(rep, s)):
            require(cond, where, s, LANDS_ON, True, "where a finding it settles names an earlier change it lands on")
        # a judgment's Settlement names the round's Cause where it is settled with a round, checked at the round's entry
        if kind != JUDGMENT or "Cause" not in s:
            require(cond, where, s, "Cause", mark and "Causes" in held, "where the report holds Causes and its Verdict is a mark")
        # a fix made with no Cause carrying it, as an audit's triage, a self-review and a pass make one, records its places;
        # a nit's fix, or a design flaw's the user triaged, may
        if "Order" not in earlier:
            fixed = s.get("Verdict") == FLAWS[1] and "Causes" not in held and kind not in REVIEWS + (JUDGMENT,) \
                and s.get("Lies In") not in ("the design plan", "handed on") and "Carried By" not in s \
                and s.get("User Decision") not in UNFIXED
            if fixed or "Places" not in s or "Cause" in s:
                require(cond, where, s, "Places", fixed, "where its findings' fix is made and no Cause of the report carries it")
    causes = {c.get("Cause") for c in recs["Causes"]}
    for settlement in ctx["judgment_settlements"]:
        subject = "a handed-off judgment's Settlement %s, settled with the round" % settlement.get("Settlement", "")
        citation = settlement.get("Cause", "")
        if "Causes" not in held:
            if "Cause" in settlement:
                cond.append(subject + ", names a Cause although the round holds no Causes")
        elif settlement.get("Verdict") in MARKS and not (place_of(citation) and cause_key(citation, ctx["report_rel"]) in causes):
            cond.append(subject + ", names no Cause of its report by the report and the Cause's key")
    out += [(rule("Settlement"), c) for c in cond]
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]
def layout_problems(rep, root, taken_up=frozenset()):
    """-> [(rule, message)]: the report laid out otherwise than the canon's rules of a block of fields and of blank
    lines have a block of fields laid out, each line taken_up gives passed over."""
    found = record_types.block_findings(rep["text"]) + layout.findings(rep["text"], layout.rules()[0])
    return [(FIELDS_RULE if "Fields" in rule else BLANK_LINES_RULE, "line %d: %s" % (line, msg)) for rule, line, msg in found
            if line - 1 not in taken_up]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
def settled_problems(rep, ctx):
    """-> [(rule, message)]: a Finding settled by no Settlement, or by more than one."""
    times = collections.Counter(k for s in rep["settlements"] for k in settled_findings(s))
    out = [(ctx["rule"]("Settlement"), "Finding %s is settled by %d Settlements, not exactly one" % (f.get("Finding", ""), times[f.get("Finding", "")]))
           for f in rep["records"]["Findings"] if times[f.get("Finding", "")] != 1]
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
def audit_carried_problems(rep, ctx):
    """-> [(rule, message)]: a triage of an audit leaving out its run's report, a review observation or a finding it
    holds, checked as it is appended, a triage the log holds having been checked so then."""
    if ctx["kind"] not in AUDITS or ctx.get("logged"):
        return []
    try:
        audit, run, text = triaged_run(rep, ctx)
    except (OSError, ValueError, RuntimeError) as error:
        return [(ctx["rule"]("Findings"), str(error))]
    problems = audit_observation_problems(rep, run, text)
    if AUDIT_FINDINGS not in ctx["written_before"]:
        problems += audit_finding_problems(rep, audit, run, text)
    return [(ctx["rule"]("Findings"), p) for p in problems]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report
RUN_OBSERVATIONS = "Review Observations"
AUDIT_FINDINGS = "Audit Findings"
# a finding as the report of an audit of the specs writes it: a judgment in bold, or, among its Script Checks, a place and
# a rule, a colon within the rule's own keyed part no end of it
JUDGED_FINDING = re.compile(r"^- \*\*(.+?)\.\*\* ", re.M)
SCRIPT_FINDING = re.compile(r"^- (`[^`]+` (?:\[[^\]]*\]|[^\[\n])*?): ", re.M)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def triage_read(rep):
    """Identify exactly one audit report across all current and historical report directories."""
    names = "|".join(re.escape(name) for name in sorted({*AUDIT_SKILLS.values(), *HISTORICAL_TRIAGES}))
    # a run's own folder, or the one an earlier form kept within a design's
    of_a_run = re.compile(r"\.ai/tmp/(?:(?:design|implement)-specs/[^/]+/)?(?:%s)/" % names)
    runs = [p for f in rep["blocks"].get("Reading", []) if f["key"] == "Reads"
            for p, *_ in place_list(record_types.value_of(f)) if of_a_run.match(p)]
    if not runs:
        raise ValueError("the triage names in its Reads no report of the audit run it triages, one under "
                         + " or ".join(".ai/tmp/%s/" % name for name in AUDIT_SKILLS.values()))
    if len(runs) != 1:
        raise ValueError("the triage must identify one audit run in its Reads")
    return runs[0]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def triaged_report(root, rep, run):
    path = triage_read(rep)
    if run.path and path != run.path:
        raise ValueError(f"the triage must read the exact Audit Report of {run.entry}: {run.path}")
    skill = AUDIT_SKILLS[run.audit] if run.path else run.kind
    return audit_destination(root, skill, path)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def triaged_run(rep, ctx):
    """Match the next shared triage by its Reads before the builder supplies the request at append.
    -> (the audit, the path of the report it settles, that report's text); raises ValueError where it settles none."""
    if ctx["kind"] in HISTORICAL_TRIAGES:
        raise ValueError("a historical audit triage is read only")
    entries = ctx["entries"]
    run = triage_read(rep)
    _, latest = audit_history(entries)
    if ctx["entry"] != f"{TRIAGE}-{1 + sum(k == TRIAGE for k, _, _ in entries)}":
        raise ValueError("the report must name the next audit-triaged entry")
    attempt = next((r for r in latest.values() if isinstance(r, Attempt) and r.path == run), None)
    if not attempt or not attempt.pending or attempt.outcome != "audit-completed":
        raise ValueError("the triage must read the exact Audit Report of a completed request awaiting triage: " + run)
    path = audit_destination(ctx["root"], AUDIT_SKILLS[attempt.audit], run)
    return attempt.audit, run, read(path).replace("\r\n", "\n")


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
def audit_finding_problems(rep, audit, run, text):
    """-> [message]: a finding of an audit run's report no Finding of its triage names among its Audit Findings, and
    a name there that no finding of the run bears. The code audit's findings are its Check Evidence Records' alone,
    whatever else its report writes; an audit of the specs lists its own among its Findings and its Script Checks."""
    bare = lambda name: " ".join(name.replace("`", "").split())
    if audit == "code":
        names = [r["Judgment"] for r in map(dict, records(section(text, "Check Evidence Records") or "") or []) if r.get("Result") == "finding"]
    else:
        names = JUDGED_FINDING.findall(section(text, "Findings") or "") + SCRIPT_FINDING.findall(
            (section(text, "Script Checks") or "").split("\n### ")[0])
    names = {bare(n): n for n in names}
    given = {bare(n): f.get("Finding", "") for f in rep["records"]["Findings"] for n in names_of_text(f.get(AUDIT_FINDINGS))}
    return ["the triage names in no Finding's %s the finding %s of %s" % (AUDIT_FINDINGS, names[n], run) for n in names if n not in given] + [
        "Finding %s names in its %s a finding %s does not hold: %s" % (given[n], AUDIT_FINDINGS, run, n) for n in given if n not in names]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
def audit_observation_problems(rep, run, text):
    """-> [message]: an audit run's report holding no Review Observations part, or one out of its form, and a review
    observation of it that its triage holds as no Finding under its key."""
    body = section(text, RUN_OBSERVATIONS)
    if body is None:
        return ["%s holds no %s part, which every audit run's report holds, `none` where it noticed none"
                % (run, RUN_OBSERVATIONS)]
    if body.strip() == "none":
        return []
    items = records_read(body)
    if not items:
        return ["%s's %s part holds neither `none` nor records in a Finding's form" % (run, RUN_OBSERVATIONS)]
    held, out = {f.get("Finding", "") for f in rep["records"]["Findings"]}, []
    for it in items:
        values = {f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"] or []}
        key = values.get("Finding", "")
        if not key or values.get("Verdict") != "review observation" or not {"Description", "Rationale"} <= set(values):
            out.append("%s's %s part holds a record out of a Finding's form, its key, its Verdict review "
                       "observation, its Description and its Rationale: %s" % (run, RUN_OBSERVATIONS, key or "no key"))
        elif key not in held:
            out.append("the triage leaves out review observation %s of %s, which it holds as a Finding of its own "
                       "under its key" % (key, run))
    return out


def change_places(change):
    """-> the places a change records: each Changed Place's Place, or, in a report settled before a change recorded
    its Changed Places, each item of its Places."""
    value = change.get("Places", "")
    if isinstance(value, list):
        return [p for r in value if isinstance(r, dict) for p in [place_of(r.get("Place", ""))] if p]
    return place_list(value)


def cause_change(s, rep, report_rel):
    """-> the Changed Places of the Proposed Change of the Cause of the report a Settlement names, else []."""
    key = cause_key(s.get("Cause", ""), report_rel)
    return [p for c in rep["records"]["Causes"] if key and c.get("Cause") == key
            for change in c.get("Proposed Change") or [] if isinstance(change, dict)
            for p in (change.get("Places") if isinstance(change.get("Places"), list) else []) if isinstance(p, dict)]


def own_places(s):
    """-> the Changed Places a Settlement's own Places records, else []."""
    return [p for p in (s.get("Places") if isinstance(s.get("Places"), list) else []) if isinstance(p, dict)]


def findings_of(rep, s):
    """-> the Findings of a report a Settlement settles, in the order the report holds them."""
    keys = set(settled_findings(s))
    return [f for f in rep["records"]["Findings"] if f.get("Finding") in keys]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
def users_call(s, rep, report_rel, kind):
    """-> why the report or its entry shows Whose Fix It Is giving the user the call on a Settlement's findings, else
    None. A dropped finding has no fix, so no one is given a call on it. For any other Verdict the user has the call
    where the report is the builder's triage of an audit; where its Verdict or a finding's is a design flaw, a review
    observation, set aside or not caused, a finding's own design flaw aside where research the Settlement names in its
    Confirmed By confirmed another verdict; where its Lies In or a finding's is the design plan or handed on; where its
    findings are tertiary, or a change settling them reaches a tertiary place; and where a change settling them is made
    and nothing requires it."""
    if s.get("Verdict") == "dropped":
        return None
    change = own_places(s) + cause_change(s, rep, report_rel)
    found = findings_of(rep, s)
    if kind in AUDITS:
        return "the report is the builder's triage of an audit, its entry's kind %s" % kind
    # a departure from a finding's writer never moves its fix to the builder's own authority: the writer's Verdict and
    # Lies In read beside the builder's, but a writer's design flaw that research confirmed another verdict, whose fix
    # takes the authority the confirmed verdict gives
    for who, rec in [("its", s)] + [("Finding %s's" % f.get("Finding", ""), f) for f in found
                                    if not (f.get("Verdict") == MARKS[0] and CONFIRMED_BY in s)]:
        if rec.get("Verdict") in (MARKS[0], "review observation", "set aside", "not caused"):
            return "%s Verdict is %s" % (who, rec["Verdict"])
    # a finding lying handed on is settled as Changes After Approval settles an audit's finding, the user's call
    placed = next((rec["Lies In"] for rec in [s] + found if rec.get("Lies In") in ("the design plan", "handed on")), None)
    if placed:
        return "its findings lie %s, by its own Lies In or a Finding's" % ("in the design plan" if placed == "the design plan" else placed)
    if s.get("Order") == ORDERS[2] or any(p.get("Order") == ORDERS[2] for p in change):
        return "its findings are tertiary, or a change settling them reaches a tertiary place"
    if change and s.get("Required By") == "nothing":
        return "a change settling its findings is made, and nothing requires them"
    return None


def settlement_line(s):
    """-> a Settlement as a problem names it, by its line and its key."""
    return "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", ""))


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
def justified_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement holding Justifying Goals or Justifying Rules other than its Required By names,
    or naming in its Justifying Goals a goal the design does not hold."""
    out, rule, cond = [], ctx["rule"]("Settlement"), []
    for s in rep["settlements"]:
        where, named = settlement_line(s), REQUIRED_BY.get(s.get("Required By"))
        if named is not None:
            for key in ("Justifying Goals", "Justifying Rules"):
                require(cond, where, s, key, key in named, "where its Required By names the %s" % key.split()[1].lower())
        plan = read_plan(ctx["design_text"])
        entries = ctx["entries"]
        # The builder writes the settlement after hand-back. The log position preserves its version at entry.
        own = next((i for i, (kind, n, _) in enumerate(entries) if "%s-%d" % (kind, n) == ctx["entry"]), len(entries))
        settled_at = design_version(entries[:own], steer_changes(ctx["design_text"]))
        out += [(rule, "%s's Justifying Goals name %s, which is no design goal's Name at settlement" % (where, g))
                for g in names_of_text(s.get("Justifying Goals", ""))
                if not resolve_report_name(plan, "goal", g, settled_at)]
    return out + [(rule, c) for c in cond]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts
def authority_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement holding its Fix Authority the builder's where the report shows the call the
    user's, or a Fix Authority where its findings take no fix; one holding a User Decision where its Fix Authority is
    not the user's, or none where it is; and, at whatever order it stands, one approving its fix under its goal whose
    Required By names no goal, and one approving its fix as one no goal requires whose Required By names the goals."""
    out, rule, cond = [], ctx["rule"]("Settlement"), []
    for s in rep["settlements"]:
        where = settlement_line(s)
        # a review observation takes the builder's sift and no fix, but where the Settlement departs from a finding its
        # writer marked, which stays the user's call, a writer's design flaw whose verdict research confirmed aside; a
        # report settled before the sift settles one as a finding
        observation = s.get("Verdict") == "review observation" and "Sift" not in ctx.get("written_before", ())
        departs = observation and any(f.get("Verdict") in MARKS and not (f.get("Verdict") == MARKS[0] and CONFIRMED_BY in s)
                                      for f in findings_of(rep, s))
        # a Fix Authority held only where the finding is kept, a dropped finding having no fix
        require(cond, where, s, "Fix Authority", s.get("Verdict") != "dropped" and (not observation or departs),
                "where its Verdict is other than dropped or a review observation, or is a review observation departing "
                "from a writer's mark")
        if observation and not departs:
            require(cond, where, s, "User Decision", False, "where its Fix Authority is the user's")
        why = users_call(s, rep, ctx["report_rel"], ctx["kind"])
        if why and s.get("Fix Authority") == AUTHORITIES[0]:
            out.append((rule, "%s holds Fix Authority %s, where Whose Fix It Is gives the user the call: %s"
                        % (where, AUTHORITIES[0], why)))
        if s.get("Fix Authority") in AUTHORITIES:
            require(cond, where, s, "User Decision", s["Fix Authority"] == AUTHORITIES[1], "where its Fix Authority is the user's")
        # each fix the user approves says whether a goal requires it, at whatever order it stands: one approved under its
        # goal is made under a goal its Justifying Goals name, held to the design's goals above, and one a goal
        # requires is approved under that goal and never as a fix no goal requires
        goals = "Justifying Goals" in REQUIRED_BY.get(s.get("Required By"), ())
        if s.get("User Decision") == UNDER_ITS_GOAL and not goals:
            out.append((rule, "%s holds User Decision %s, where its Required By names no goal to make the fix under"
                        % (where, UNDER_ITS_GOAL)))
        if s.get("User Decision") == FIX_APPROVED and goals:
            out.append((rule, "%s holds User Decision %s, where its Required By names the goals: a goal requires its fix, "
                        "so it is %s" % (where, FIX_APPROVED, UNDER_ITS_GOAL)))
    return out + [(rule, c) for c in cond]


# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts
SIFTS = ("kept", "passed over")


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
def sift_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement of a review observation holding no Sift, any other holding one, a kept Sift
    holding no Kept As, any other holding one, and a kept Sift whose Kept As kept_as_problems refuses. A report settled
    before the sift is held to none of it."""
    out, rule, cond = [], ctx["rule"]("Settlement"), []
    for s in [] if "Sift" in ctx.get("written_before", ()) else rep["settlements"]:
        where, kept = settlement_line(s), s.get("Sift") == SIFTS[0]
        require(cond, where, s, "Sift", s.get("Verdict") == "review observation", "where its Verdict is a review observation")
        require(cond, where, s, "Kept As", kept, "where its Sift is kept")
        if kept:
            out += [(rule, p) for p in kept_as_problems(s, rep, ctx, where)]
    return out + [(rule, c) for c in cond]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
def kept_as_problems(s, rep, ctx, where):
    """-> [message]: a kept Sift naming in its Kept As no record of the design's Kept Observations, or, for a Finding it
    settles, no record whose Source names that Finding by the report and its key."""
    records = {r.get("Name", ""): r for r in observation_records(ctx["design_text"]) or []}
    named = [n.strip().lstrip("-").strip().strip("`") for n in s.get("Kept As", "").split("\n") if n.strip()]
    out = ["%s's Kept As names %s, which is no record of the design's Kept Observations" % (where, n)
           for n in named if n not in records]
    sources = {place_key(p) for p in (place_of(records[n].get("Source", "")) for n in named if n in records) if p}
    for key in settled_findings(s):
        if (ctx["report_rel"], "Findings", "Finding: " + key) not in sources:
            out.append("%s keeps Finding %s, but its Kept As names no record of the design's Kept Observations whose Source "
                       "names that Finding" % (where, key))
    return out


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
def departure_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement departing from a finding it settles, in Verdict, in Lies In or in Lands On,
    holding no Departure Reason, a departure in Verdict from a writer's design flaw to the verdict its Confirmed By's
    research confirmed aside; one settling a finding its writer marked a design flaw as a verdict other than a design
    flaw or set aside, whoever has the call on it, naming in no Confirmed By the research report confirming that verdict; and one holding a Confirmed By where it settles no such finding so, or
    naming in it no report a `handed-off-judgment` entry of the design's log names. A Lands On is compared by the
    place it names, `none` or no Lands On naming none, and a Lies In only where the finding holds one. A report the log
    holds already, settled before a field none of its Settlements holds, is refused for nothing that field is checked
    for: for no departure where none holds a Departure Reason, and for no confirmation where none holds a Confirmed By."""
    out, rule = [], ctx["rule"]("Settlement")
    lands = lambda rec: place_key(place_of(rec.get(LANDS_ON, "")) or ("", None, None))
    research = {rel_to(report_file(ctx["design_path"], k, n), ctx["root"]) for k, n, _ in ctx["entries"] if k == JUDGMENT}
    for s in rep["settlements"]:
        where = "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", ""))
        found, confirmed = findings_of(rep, s), CONFIRMED_BY in s
        # a writer's design flaw settled as a verdict other than a design flaw or set aside, which research distilled
        # from its issue confirms
        reported = [f for f in found if f.get("Verdict") == MARKS[0] and s.get("Verdict") not in (MARKS[0], "set aside")]
        if CONFIRMED_BY not in ctx.get("written_before", ()):
            if confirmed and not reported:
                out.append((rule, "%s holds a %s, which its form gives it only where it settles a finding its writer "
                            "marked a design flaw as a verdict other than a design flaw or set aside" % (where, CONFIRMED_BY)))
            elif confirmed:
                place = place_of(s[CONFIRMED_BY].strip())
                if place and not (place[1] is None and place[0] in research):
                    out.append((rule, "%s's %s names %s, which is no research report a %s entry of the design's log "
                                "names" % (where, CONFIRMED_BY, s[CONFIRMED_BY].strip(), JUDGMENT)))
            elif reported:
                out += [(rule, "%s settles Finding %s, which its writer marked a design flaw, as %s, and names in no %s "
                         "the research report confirming that verdict"
                         % (where, f.get("Finding", ""), s.get("Verdict", "no verdict"), CONFIRMED_BY)) for f in reported]
        if DEPARTURE_REASON in s or DEPARTURE_REASON in ctx.get("written_before", ()):
            continue
        for f in found:
            departs = [field for field, differs in (
                ("Verdict", f.get("Verdict") != s.get("Verdict") and not (confirmed and f in reported)),
                ("Lies In", "Lies In" in f and f.get("Lies In") != s.get("Lies In")),
                (LANDS_ON, lands(f) != lands(s))) if differs]
            if departs:
                out.append((rule, "%s departs from Finding %s in %s and holds no %s"
                            % (where, f.get("Finding", ""), " and ".join(departs), DEPARTURE_REASON)))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def legacy_places(message):
    """-> whether a record check's message is one a Proposed Change's Places draws where written as a list of paths,
    as a report settled before a Changed Place was a record writes it."""
    return message == "a field holding records whose value is no list of records: Places" \
        or message.startswith("an item of the Places field ")


def deeper(order):
    """-> the order one deeper than an order, a tertiary's staying tertiary."""
    return ORDERS[min(ORDERS.index(order) + 1, len(ORDERS) - 1)] if order in ORDERS else ORDERS[0]


def earlier_order(place, reports):
    """-> the order of the earlier change a Lands On names, as the canon has the design script work it out: the
    shallowest Order among the Settlements naming the Cause whose Proposed Change made it, or the Order of the
    Settlement whose Places record it, primary where a report settled before Orders holds none, whatever User Decision
    those Settlements hold, so no decision starts a line again; None where no report of the design's current major
    version holds it."""
    path, part, selector = place
    held = reports.get(path)
    if held is None or not selector or ": " not in selector:
        return None
    key, value = selector.split(": ", 1)
    if part == "Causes" and key == "Cause":
        if not any(c.get("Cause") == value for c in held["records"]["Causes"]):
            return None
        naming = [x for x in held["settlements"] if cause_key(x.get("Cause", ""), path) == value]
    elif part == "Settlement" and key == "Settlement":
        naming = [x for x in held["settlements"] if x.get("Settlement") == value][:1]
        if not naming:
            return None
    else:
        return None
    orders = [x.get("Order") for x in naming if x.get("Order") in ORDERS]
    return min(orders, key=ORDERS.index) if orders else ORDERS[0]


def is_change(place):
    """Whether a Lands On's place names an earlier change: a Cause or a Settlement, by its report and its key."""
    return bool(place) and (place[1], (place[2] or "").split(": ", 1)[0]) in (("Causes", "Cause"), ("Settlement", "Settlement"))


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
def place_order_problems(value, settles, where, rule, known_findings=None):
    """-> [(rule, message)]: a change's Changed Place stating an order other than its lineage gives, primary where it
    names in Settles the findings its change settles, and one deeper than the place of its own change it Follows."""
    recs = [r for r in value if isinstance(r, dict)] if isinstance(value, list) else []
    by_place = {place_of(r.get("Place", "")): r for r in recs}
    out = []
    for r in recs:
        at = "%s's Changed Place %s" % (where, r.get("Place", ""))
        if "Order" not in r:
            continue
        if ("Settles" in r) == ("Follows" in r):
            out.append((rule, "%s holds %s Settles and Follows, where it holds one" % (at, "both" if "Settles" in r else "neither")))
            continue
        if "Settles" in r:
            derived, why = ORDERS[0], "it names the findings whose fix it is"
            out += [(rule, "%s names %s in its Settles, a finding its change does not settle" % (at, k))
                    for k in names_of_text(r["Settles"]) if k not in settles and (known_findings is None or k in known_findings)]
        else:
            followed = by_place.get(place_of(r["Follows"]))
            if followed is None or followed is r:
                out.append((rule, "%s follows %s, which is no other place of its own change" % (at, r["Follows"])))
                continue
            derived = deeper(followed.get("Order"))
            why = "it follows %s, whose order is %s" % (r["Follows"], followed.get("Order"))
        if r["Order"] != derived:
            out.append((rule, "%s states Order %s, where its lineage gives %s: %s" % (at, r["Order"], derived, why)))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
def order_problems(rep, ctx, named):
    """-> [(rule, message)]: a Settlement or a Changed Place stating an order other than its lineage gives, as the
    canon has the design script work it out: a Settlement's from its own Lands On and from the Lands On of each finding
    it settles, taking the deeper. A Lands On counts only where the report it names is of the design's current major
    version, and the change it names counts for its line whatever decision settled it, so a finding
    landing on a secondary finding's fix is tertiary whatever was approved up its line."""
    out, settling, causing = [], ctx["rule"]("Settlement"), ctx["rule"]("Causes")
    reports = dict(named, **{ctx["report_rel"]: rep})

    def reading(value):
        """-> (the order a Lands On's value gives, why), or None where it names no change a report holds, its key
        reported apart."""
        place = place_of(value or "")
        if not place:
            return ORDERS[0], "it lands on no earlier change"
        earlier = earlier_order(place, reports) if is_change(place) else None
        if earlier is None:
            return None
        if place[0] not in ctx["counted"]:
            return ORDERS[0], "it lands on %s, of no report of the design's current major version" % value
        return deeper(earlier), "it lands on %s, whose order is %s" % (value, earlier)

    for s in rep["settlements"]:
        where = "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", ""))
        if s.get("Order") not in ORDERS:
            continue
        # the builder's reading and each writer's, the deeper deciding
        readings = [reading(s.get(LANDS_ON))] + [reading(f.get(LANDS_ON)) for f in findings_of(rep, s) if f.get(LANDS_ON)]
        readings = [r for r in readings if r is not None]
        if not readings:
            continue
        derived, why = max(readings, key=lambda r: ORDERS.index(r[0]))
        if s["Order"] != derived:
            out.append((settling, "%s states Order %s, where its lineage gives %s: %s" % (where, s["Order"], derived, why)))
    known_findings = {f.get("Finding") for f in rep["records"]["Findings"]} if SETTLED_JUDGMENTS in ctx.get("written_before", ()) else None
    for c in rep["records"]["Causes"]:
        settles = {k for s in rep["settlements"] + ctx["judgment_settlements"]
                   if cause_key(s.get("Cause", ""), ctx["report_rel"]) == c.get("Cause") for k in settled_findings(s)}
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict):
                out += place_order_problems(change.get("Places"), settles, "Cause %s's Proposed Change" % c.get("Cause", ""), causing, known_findings)
    for s in rep["settlements"]:
        out += place_order_problems(s.get("Places"), set(settled_findings(s)), "Settlement %s" % s.get("Settlement", ""), settling)
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
def key_problems(rep, ctx, named, handed_back=False):
    """-> [(rule, message)]: each key the report refers to that names no record.

    Read in this report by its key alone: a Finding a Settlement settles, the Cause it lies in and the Search a Proposed
    Change names. Read in the design: the step a Settlement's Carried By names. Named with its report: each Lands On
    other than `none`, a Finding's or a Settlement's, naming a Cause or a Settlement; the Cause a Cause continues; and
    each record any other reference to a report in the design's folder names. The report so named is this one, one an
    entry of the design's current major version names, or one this report's Earlier Reports names.

    As the report is handed back, before the builder's Settlement names its Earlier Reports, a reference to a report
    standing in the design's folder that no entry names yet, the round being settled, is read from that report;
    settling holds it to the Earlier Reports. A key a cold agent named is held as its report is handed back and as it
    is taken up, and by no check after: each line ctx["taken_up"] gives is passed over."""
    recs, out, taken_up = rep["records"], [], ctx["taken_up"]
    keys = lambda part, field: {r.get(field) for r in recs[part]}
    settling, causing = ctx["rule"]("Settlement"), ctx["rule"]("Causes")
    for s in rep["settlements"]:
        where = "Settlement %s" % s.get("Settlement", "")
        out += [(settling, "%s settles %s, which no Finding of the report is" % (where, k))
                for k in settled_findings(s) if k not in keys("Findings", "Finding")]
        if "Cause" in s and place_of(s["Cause"]) is None and s["Cause"] not in keys("Causes", "Cause"):
            out.append((settling, "%s names a Cause the report does not hold: %s" % (where, s["Cause"])))
        if s.get("Carried By", "").strip() not in ("", "none") \
                and s["Carried By"].strip() not in set(step_lines(ctx["design_text"]).values()):
            out.append((settling, "%s is carried by a step the design does not hold: %s" % (where, s["Carried By"])))
    # each Lands On, a Finding's as it is handed back and a Settlement's as it is settled, `none` or naming a Cause or a
    # Settlement by its report and its key
    for rule, one, rec in [(ctx["rule"]("Findings"), "Finding %s" % f.get("Finding", ""), f) for f in recs["Findings"]
                           if f["_line"] not in taken_up] \
            + [(settling, "Settlement %s" % s.get("Settlement", ""), s) for s in rep["settlements"]]:
        value = rec.get(LANDS_ON, "").strip()
        if not value or value.strip("`") == "none":
            continue
        if place_of(value) is None:
            out.append((rule, "%s lands on an earlier change not named with its report: %s" % (one, value)))
        elif not is_change(place_of(value)):
            out.append((rule, "%s lands on %s, which is neither a Cause nor a Settlement" % (one, value)))
    for c in recs["Causes"]:
        if "Continues" in c and place_of(c["Continues"]) is None:
            out.append((causing, "Cause %s continues a Cause not named with its report: %s" % (c.get("Cause", ""), c["Continues"])))
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict) and "Search" in change and change["Search"] not in keys("Searches", "Search"):
                out.append((causing, "Cause %s's Proposed Change names a Search the report does not hold: %s" % (c.get("Cause", ""), change["Search"])))
    reports = dict(named, **{ctx["report_rel"]: rep})
    # a report its Earlier Reports names stands in the design's folder, its entry of an earlier major version or, for the
    # round a report of research waits on, not yet made
    for path in earlier_paths(rep) - set(reports):
        if path.startswith(ctx["folder"]) and (Path(ctx["root"]) / path).is_file():
            reports[path] = read_report(read(Path(ctx["root"]) / path))
    cited = [p for i, line in enumerate(strip_fences(rep["text"]).split("\n")) if i not in taken_up for p in cited_places(line)]
    for place in cited:
        path, part, selector = place
        if not path.startswith(ctx["folder"]) or not part or not selector or ": " not in selector:
            continue
        key, value = selector.split(": ", 1)
        held = reports.get(path)
        if held is None and handed_back and (Path(ctx["root"]) / path).is_file():
            # the round being settled, its report handed back while its entry waits on the settling's end; the
            # report's Earlier Reports, the builder's part, does not exist yet to name it
            held = reports[path] = read_report(read(Path(ctx["root"]) / path))
        if held is None:
            out.append((FORM_RULE, "it names %s, in a report no entry of the design's current major version names, nor its Earlier Reports" % cite(place)))
        elif not any(r.get(key) == value for r in (held["settlements"] if part == "Settlement" else held["records"].get(part, []))):
            out.append((FORM_RULE, "it names %s, a record that report does not hold" % cite(place)))
    return out


def text_at(root, path, kept):
    """-> a file's text as a search reads it: at the last commit where a send-back's kept changes stand, as the canon
    has a send-back's reading made, else as it stands; None where it cannot be read."""
    if path in kept:
        shown = subprocess.run(["git", "show", "HEAD:" + path], capture_output=True, cwd=root, **NO_WINDOW)
        return shown.stdout.decode("utf-8", "replace").replace("\r\n", "\n") if shown.returncode == 0 else None
    try:
        return (root / path).read_text(encoding="utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        return None


def step_lines(design_text):
    """-> {0-based line: the Name of the design's step holding it}."""
    out = {}
    for step in read_steps(design_text) or []:
        if step["item"]["fields"]:
            out.update({n: step["name"] for n in step["lines"] + [n for ob in step["objectives"] for n in ob["lines"]]})
    return out


def line_places(path, text, steps=None):
    """-> each 0-based line's place: in a design's step, that step; in a Markdown file, the section holding it; else, or
    before a file's first section, the file."""
    holding = {}
    if path.endswith(".md"):
        for lineage, (h, end) in sections(text).items():
            holding.update({n: lineage for n in range(h, end)})
    steps = steps or {}
    return lambda n: (path, "Design Plan Steps", "Name: " + steps[n]) if n in steps else (path, holding.get(n), None)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed
def design_changes(root, design_text):
    """-> the paths of a design's changes, read the one way: with version control, the files changed against the last
    commit, a file added, edited or removed, the untracked files among them; with none, the files and directories its
    steps' What names, a directory read in place of the files created under it, and the places its direct-edit and
    user-edit entries log."""
    changed = git_change_paths(root)
    if changed is not None:
        return set(changed)
    return declared_design_changes(design_text)


def declared_design_changes(design_text):
    """File and directory scope available from the design without a commit: the paths its steps' What names, and the
    places its direct-edit and user-edit entries log."""
    paths = set(step_places(design_text))
    paths |= {place.split(" § ")[0].strip().strip("`") for kind, _, f in log_entries(design_text)
              if kind in ("direct-edit", "user-edit") for place in f.get("Places", "").split(";") if place.strip()}
    return {p.rstrip("/") for p in paths if p}


def apply_begun(design_text):
    """Whether a design's apply has begun: its log holds an `apply` entry, or its Status is applying or complete."""
    status = re.search(r"^\*\*Status:\*\*\s*(\S+)", design_text, re.M)
    return any(k == "apply" for k, _, _ in log_entries(design_text)) or bool(status and status.group(1) in ("applying", "complete"))


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def design_files(root, design_text):
    """-> the files a design's sub-scopes are read from: each file or directory its steps' What names and, once its
    apply has begun, each file its apply changed, read as design_changes reads them; the working files aside, which no
    design changes."""
    files = {p.rstrip("/") for p in step_places(design_text) if p.rstrip("/")}
    if apply_begun(design_text):
        files |= design_changes(root, design_text)
    return sorted(p for p in files if not is_working_file(p))


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def design_sub_scopes(root, design_text, tree=None):
    """-> {sub-scope: [file]}: the design's sub-scopes, each with the files of the design's lying in it, as the tree
    of scopes places each file for a design's change under the design's Scope, a served file in the sub-scopes it
    serves alone and a file no scope names in `other`."""
    tree = tree or scope_tree(root)
    scope, out = design_scope_of(design_text), {}
    for path in design_files(root, design_text):
        for s in tree.sub_scopes_of(path, scope or OTHER):
            out.setdefault(s, []).append(path)
    return {s: out[s] for s in tree.leaves() if s in out}


def settled_list(value):
    """-> the sub-scopes a value settles, its semicolon-separated items, or each given alone."""
    items = value if isinstance(value, (list, tuple, set)) else str(value or "").split(";")
    return [s.strip().strip("`") for s in items if s.strip().strip("`")]


def left_out(required, settled):
    """-> each required sub-scope the settled ones leave out, in the required order."""
    return [s for s in required if s not in set(settled)]


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
# the home of the table giving the further sub-scopes a design's audit of the specs is offered, and the title of its section
AUDIT_CHOICE_HOME = ("specs/methodology/design-workflow/designs-reviews.md", "The Sub-scopes of a Design's Audit")


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def audit_choice_table():
    """-> (the Decision Table's fields, rows, conditions, outcome column, {condition: the leaf it asks of}) giving the
    further sub-scopes a design's audit of the specs is offered, read from the canon beside the script. A canon holding
    no such table, or a condition whose question names no leaf, stops the action: CanonTableError."""
    import constructs
    body = section_at_level(canon_texts().get(AUDIT_CHOICE_HOME[0], ""), AUDIT_CHOICE_HOME[1], 4) or ""
    asks = {q.strip(): leaf for q, leaf in re.findall(r"^- \*\*([^*]+?)\*\*\s*Whether (?:one lies in )?`([^`]+)`", body, re.M)}
    for _, name, fields, tables, _ in constructs.declarations(spec_text.strip_fences(body), spec_text.sections(body)):
        if name != "Decision Table" or not tables:
            continue
        values = dict((k, v) for _, k, v in fields)
        conditions = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
        header = tables[0]["header"]
        outcome = next((c for c in header if c not in conditions), None)
        rows = [dict(zip(header, cells)) for _, cells in tables[0]["rows"] if len(cells) == len(header)]
        unread = [c for c in conditions if c not in asks]
        if unread:
            raise CanonTableError("%s § %s: the question of %s names no leaf in the words this script reads: Whether `leaf`, "
                                  "or Whether one lies in `leaf`" % (*AUDIT_CHOICE_HOME[:2], ", ".join(unread)))
        return values, rows, conditions, outcome, asks
    raise CanonTableError("%s § %s holds no Decision Table" % AUDIT_CHOICE_HOME[:2])


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def audit_choice(root, design_text):
    """-> ({sub-scope: count of the files in it the design changed}, the required sub-scopes, the sub-scopes offered):
    the design's sub-scopes read once, those offered the required ones with the sub-scopes of each row of the canon's
    table the design's files a leaf names match, with each sub-scope a served file of the design's lies in; `code`, the
    code audit's, aside. A file a step's What names and the apply left unchanged counts for none."""
    import constructs
    tree = scope_tree(root)
    held = design_sub_scopes(root, design_text, tree)
    given_to_run = run_sub_scopes()
    required = [s for s in held if s in given_to_run]
    named = {tree.scope_naming(p) for files in held.values() for p in files}
    served = {s for files in held.values() for p in files if tree.scope_naming(p) and not tree.is_leaf(tree.scope_naming(p))
              for s in tree.sub_scopes_of(p, design_scope_of(design_text) or OTHER)}
    default = set(served)
    values, rows, conditions, outcome, asks = audit_choice_table()
    given = {c: asks[c] in named or (asks[c] == OTHER and None in named) for c in conditions}
    hits = constructs.evaluate(values, rows, conditions, [outcome], given) or []
    cells = [hit[outcome] if isinstance(hit, dict) else " ".join(map(str, hit)) for hit in hits]
    default |= {s for cell in cells for s in re.findall(r"`([^`]+)`", str(cell))}
    default |= set(required)
    order = tree.leaves()
    changed = design_changes(root, design_text) if apply_begun(design_text) else set()
    counts = {s: sum(p in changed for p in held[s]) for s in order if s in held and s in given_to_run}
    return ({s: n for s, n in counts.items() if n}, required,
            [s for s in order if s in default and s in given_to_run])


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Options Shown
def choice_options(required, default):
    """-> the lettered options of the sub-scope choice of an audit of the specs, at every depth, each (letter,
    text): A Required only, the default; B every further sub-scope offered, the default's beyond the required ones;
    and, where two or more are offered, each further letter one of them alone."""
    extra = [s for s in default if s not in required]
    if not extra:
        return [("A", "Required only (Default)")]
    options = [("A", "Required only (Default)"), ("B", "Required + " + ", ".join(extra))]
    if len(extra) > 1:
        options += [(chr(ord("C") + i), "Required + " + s) for i, s in enumerate(extra)]
    return options


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the audit an entry's kind runs, and the kind running an audit
AUDIT_KINDS = {"specs": "audit-specs", "code": "verify-spec-implementation"}
# the copy of the files under review the design script keeps in a design's folder as the design enters applying,
# where the project has no version control
APPLYING_COPY = "applying.files"


def settled_runs(root, design, text, kind, targeted=True):
    """-> [(entry number, run report, its assignment, whether the user accepted what it left unanswered)] of each
    settled run of an audit's kind logged since the design's last apply entry, the Targeted runs or, with `targeted`
    False, current specification readings or Full code audits, in the log's order; a run whose report or assignment cannot be read held with None."""
    entries = log_entries(text)
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    out = []
    if not applies:
        return out
    attempts, _ = audit_history(entries)
    for k, n, f in entries[applies[-1] + 1:]:
        attempt = attempts.get(f"{k}-{n}")
        if (not isinstance(attempt, Attempt) or attempt.targeted != targeted or not attempt.triage
                or AUDIT_KINDS[attempt.audit] != kind):
            continue
        n = attempt.triage
        run, _ = audit_run(root, design, attempt)
        try:
            manifest = json.loads(run.with_suffix(".assignment.json").read_text(encoding="utf-8")) if run else None
        except (OSError, ValueError):
            manifest = None
        out.append((n, run, manifest if isinstance(manifest, dict) else None, attempt.choice == "accept"))
    return out


def targeted_base(root, design, text, kind):
    """Return the comparison revision and its source, or (None, reason) when unavailable."""
    runs = [r for r in settled_runs(root, design, text, kind) if r[2]] if kind == AUDIT_KINDS["code"] else []
    if runs:
        return runs[-1][2].get("revision"), "the Revision %s-%d read" % (kind, runs[-1][0])
    commit = last_commit(root)
    if commit:
        return commit, "the last commit"
    marker = design_folder(design) / APPLYING_COPY / KEPT_REVISION
    if marker.is_file():
        return marker.read_text(encoding="utf-8").strip(), "the copy kept as the design entered applying"
    return None, "no last commit, and no copy kept as the design entered applying"


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def show_audit_choice(value, settled=()):
    """Show the audits on offer, the comparison bases and the sub-scope options for every specifications run.
    Given a selection, report any missing required sub-scopes and return 1 if any are missing."""
    if isinstance(value, (list, tuple)):
        value, settled = value[0], tuple(value[1:])
    design = design_file(value)
    if design is None:
        return 2
    settled = settled_list(list(settled))
    unknown = [s for s in settled if s not in run_sub_scopes()]
    if unknown:
        sys.stderr.write("--show-audit-choice takes sub-scopes an audit run of the specs is given, %s: %s\n"
                         % (", ".join(run_sub_scopes()), ", ".join(unknown)))
        return 2
    text = read(design).replace("\r\n", "\n")
    changed, required, default = audit_choice(repo_root(), text)
    if settled:
        missing = left_out(required, settled)
        return report("show-audit-choice " + design.stem,
                      [(design.stem, "the settled sub-scopes leave out %s, which the design's audit requires" % s) for s in missing])
    print("== show-audit-choice " + design.stem)
    for audit in ("specs",) + (("code",) if CODE in design_sub_scopes(repo_root(), text) else ()):
        root, kind = repo_root(), AUDIT_KINDS[audit]
        base, source = targeted_base(root, design, text, kind)
        print("Targeted %s audit (Recommended): the change since %s, %s" % (audit, base or "none", source))
        full = [rel_to(path, root) for _, path, _, _ in settled_runs(root, design, text, kind, False) if path] if audit == "code" else []
        if full:
            print("  the full code audit standing, given as --full-run: " + full[-1])
    print("Standard reads the current specifications. Deep adds: " + ", ".join(kept_answers().Selection(root).options))
    print("Choose either alone or alongside Targeted. Current files cannot establish comparisons with replaced text.")
    if CODE in design_sub_scopes(root, text):
        print("A full code audit is also available.")
    print("Sub-scopes for every specifications audit:")
    print("Changed:")
    print("\n".join("- %s: %d file%s" % (s, n, "" if n == 1 else "s") for s, n in changed.items()) or "- none")
    print("Required: " + (", ".join(required) or "none"))
    print("Options:")
    print("\n".join("- %s. %s" % option for option in choice_options(required, default)))
    print()
    return 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def required_sub_scopes(root, design_text, tree=None):
    """-> the sub-scopes a design's audit requires: the design's sub-scopes an audit of the specs is given, `code`,
    the code audit's, aside."""
    return [s for s in design_sub_scopes(root, design_text, tree) if s in run_sub_scopes()]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def revision_paths(root):
    """-> the files a Revision is taken over: the operative and fixture files."""
    import search
    import spec_text
    return sorted(set(search.listed(root, root)) | set(search.listed(root, root, spec_text.FIXTURE)))


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def evidence_revision(root):
    """Identify the files under review, including the fixture files an audit can select."""
    return revision_digest(root, revision_paths(root))


def snapshot_revision(folder):
    return revision_digest(folder, sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")
                                          if p.is_file() and p.name != KEPT_REVISION))


def revision_digest(root, paths):
    """The digest requires every input. After a failure, check the remaining paths for the same report."""
    digest = hashlib.sha256()
    failures = []
    for path in paths:
        try:
            source = root / path
            if failures:
                # The revision has already failed. Find other blocked inputs without another round of waits.
                with source.open("rb") as stream:
                    stream.read(1)
                continue
            data = audit_read(source.read_bytes)
        except OSError as error:
            failures.append(f"{path}: {error}")
            continue
        if bytes(1) not in data:
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                pass
            else:
                data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        for part in (path.encode("utf-8"), data):
            digest.update(len(part).to_bytes(8, "big"))
            digest.update(part)
    if failures:
        raise OSError("cannot read the required revision files:\n" + "\n".join(failures))
    return digest.hexdigest()


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
# @canon-spec specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks
# the column of the reading audits' table naming the scopes each reads
READS = "Reads"


def covered_scopes(tree, scope):
    """-> the scopes a run's sub-scopes or a selection of files covers, as a check's Reads names them: each scope a
    sub-scope given lies in, and `fixture-files` where a fixture file lies in it for a run; and for a path given, each
    scope whose readers read it."""
    out, leaves, fixtures = set(), set(tree.leaves()), None
    for place in scope:
        if place in leaves:
            out.update(tree.above(place))
            if fixtures is None:
                fixtures = {s for f in tree.walk([FIXTURES]) for s in tree.sub_scopes_of(f)}
            if place in fixtures:
                out.add(FIXTURE_FILES)
        else:
            out |= tree.read_by(place)
    return out


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def prescribed_readings(root, scope, require_catalog=False):
    """The methodology supplies the applicable check names independently of a reader's results: each reading audit
    whose Reads names a scope the run or the selection covers, the code's where it covers code."""
    import spec_text
    tree = scope_tree(root)
    covered = covered_scopes(tree, [p for p in scope if p != CODE])
    required = {}
    import spec_checks
    catalogs = (
        (spec_text.READING_CHECKS, "Specification Reading Checks", 2, "Audit", covered - {CODE}),
        (spec_text.CODE_READING_CHECKS, "Code Reading Checks", 2, "Check", covered_scopes(tree, scope) & {CODE}),
    )
    for path, title, level, column, selected in catalogs:
        if not selected:
            continue
        home = root / path
        table = spec_checks.first_table(read(home), title, column, level) if home.is_file() else None
        if not table or not table[1] or table[0][0] != column or (column == "Audit" and READS not in table[0]):
            if require_catalog:
                raise ValueError(f"{path} has no populated {title} table with its required columns")
            continue
        header, rows = table
        for cells in rows:
            if len(cells) != len(header) or not cells[0]:
                if require_catalog:
                    raise ValueError(f"{path} has an incomplete {title} row")
                continue
            reads = {CODE} if column == "Check" else set(re.findall(r"`([^`]+)`", cells[header.index(READS)]))
            if selected.intersection(reads):
                required[cells[0]] = reads
    return required


def resting_on_nothing(text):
    """-> the lines of a Markdown text whose references rest no passage on the section referred to: those an example only
    shows, in a section titled `Specimen` or in a fenced block of an example, a section with its Example
    Introductions beneath it; and the rows of a table holding an Enforces column, whose cell says where a check runs
    from."""
    lines, out, header = reading.lines(text), set(), None
    examples = {line.lineage[:line.lineage.index("Example Introductions")] for line in lines
                if "Example Introductions" in line.lineage}
    for line in lines:
        of_example = any(line.lineage[:n] in examples for n in range(1, len(line.lineage) + 1))
        if "Specimen" in line.lineage or (line.fenced and of_example):
            out.add(line.number)
        if line.kind != reading.TABLE:
            header = None
            continue
        header = header or constructs._cells(line.text)
        if "Enforces" in header:
            out.add(line.number)
    return out


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def scoped_evidence_sources(root, scope, citation_sources=None):
    """The routed file universe and caller comparisons, from the project search over the audited tree."""
    import search
    import spec_text
    tree = scope_tree(root)
    leaves = set(tree.leaves())
    paths = set(revision_paths(root))
    scope = set(scope)
    def selected(path):
        return path in scope or bool(scope.intersection(tree.sub_scopes_of(path)))
    files = {path for path in paths if selected(path)}
    # A removed or renamed file remains an applied change even though the current tree cannot list it.
    files.update(path for path in scope if path not in leaves)
    edges = set()
    if citation_sources == set() or "Whether the home holds the fact" not in prescribed_readings(root, scope):
        return files, edges
    applied = not scope.intersection(leaves)
    diff = work_changes(root, last_commit(root))[0] if applied and last_commit(root) else {}
    touched = {}
    standing = {}
    unjudged = {}
    for path in files:
        if path not in diff or not path.endswith(".md") or not (root / path).is_file():
            continue
        rows = search.markdown_lines(read(root / path))
        headings = search.markdown_headings(rows)
        changed = diff[path]
        affected = {(title, None) for title, _, _, start, end, _ in headings
                    if any(start <= line < end for line in changed)}
        targets = {(title, None) for title, *_ in headings}
        for title, key, start, end in search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], headings):
            targets.add((title, key))
            if any(start <= line <= end for line in changed):
                affected.add((title, key))
        touched[path] = affected
        standing[path] = targets
    instructions = spec_text.ROOT_INSTRUCTIONS
    added = spec_text.lines_reached(instructions, read(root / instructions)) if (root / instructions).is_file() else ()
    answer = search.search_of(root).cited_sections()
    if answer.completeness != "complete":
        raise ValueError("the project search did not complete the reference inventory")
    for place in answer.places:
        match = search.PLACE.fullmatch(str(place))
        target = reading.code_span(match["target"]) if match and match["target"] else None
        if not target:
            raise ValueError("unreadable reference search result: " + str(place))
        host = match["cited"].split(" § ")[0].split(" [")[0]
        if citation_sources is not None and not citation_sources.includes("Whether the home holds the fact", host):
            continue
        line = int(match["line"] or match["first"])
        destination, title, key = place_of(target)
        if destination not in paths and destination not in files:
            # A citation can reach another sub-scope. Naming an exclusion cannot put it back in the revision.
            continue
        if host not in unjudged:
            unjudged[host] = resting_on_nothing(read(root / host)) if host.endswith(".md") else set()
        if line in unjudged[host]:
            continue
        if host == instructions and line not in added:
            continue
        if destination == instructions and (spec_text.ADDED_SECTION not in title.split(" § ") if title else not added):
            continue
        host_due = host in files and (host not in diff or line in diff[host])
        target_due = destination in files and (destination not in touched or not title
                     or (title, key) not in standing[destination] or (title, key) in touched[destination])
        if host_due or target_due:
            edges.add(f"{host}:{line} -> " + target.strip("`"))
    return files, edges


def unique_evidence_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("repeated evidence key")
    return fields


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def evidence_gaps(root, text, scope, obligations=None, no_units=(), assignment=None, read_revision=None,
                  impact_scope=None):
    """Reconcile the inventory established before reading with each returned judgment; given `read_revision`, the
    Revision an earlier targeted run read, its evidence is read as complete for that revision, not the files as they
    stand."""
    import json
    body = section(text, "Check Inventory") or ""
    block = re.fullmatch(r"\s*(`{3,}|~{3,})json\s*\n(.*?)\n\1\s*", body, re.S)
    try:
        inventory = json.loads(block[2], object_pairs_hook=unique_evidence_fields) if block else None
    except ValueError:
        inventory = None
    if not isinstance(inventory, dict):
        return ["missing or malformed Check Inventory"]
    if inventory.get("revision") != (evidence_revision(root) if read_revision is None else read_revision):
        return ["Check Inventory describes another revision"]
    if inventory.get("scope") != sorted(scope):
        return ["Check Inventory scope differs from " + ", ".join(sorted(scope))]
    required = inventory.get("judgments")
    if not isinstance(required, dict) or not required:
        return ["no required judgments in Check Inventory"]
    gaps = [] if read_revision is not None else [
        "missing prescribed reading: " + key for key in sorted(prescribed_readings(root, scope).keys() - required.keys())]
    if assignment is not None:
        gaps.extend("unassigned judgment: " + key for key in sorted(required.keys() - assignment.keys()))
        for key, ids in assignment.items():
            places = required.get(key)
            if isinstance(places, list):
                extras = {p for p in places if isinstance(p, str)} - set(ids)
                gaps.extend(key + ": unassigned unit " + unit for unit in sorted(extras))
    if obligations is not None:
        for key, units in obligations.items():
            recorded = required.get(key)
            if not isinstance(recorded, list):
                gaps.append("missing required judgment: " + key)
                continue
            missing = units - {unit for unit in recorded if isinstance(unit, str)}
            gaps.extend(key + ": inventory missing " + unit for unit in sorted(missing))
    comparisons = {key for key in obligations or {} if key.startswith("Rule comparison: ")}
    gaps.extend(impact_gaps(root, inventory, comparisons, impact_scope))
    returned = {}
    for row in records(section(text, "Check Evidence Records")) or []:
        try:
            fields = unique_evidence_fields(row)
        except ValueError:
            key = dict(row).get("Judgment", "")
            gaps.append(key + ": repeated evidence field")
            continue
        key = fields.get("Judgment", "")
        if key in returned:
            gaps.append("conflicting or repeated judgment: " + key)
        returned[key] = fields
    for key, places in required.items():
        if not isinstance(places, list) or (not places and key not in no_units) or not all(isinstance(p, str) and p.strip() for p in places):
            gaps.append("missing required evidence for " + key)
            continue
        if len(set(places)) != len(places):
            gaps.append("repeated inventory unit: " + key)
        row = returned.get(key)
        if row is None:
            gaps.append("missing judgment: " + key)
            continue
        for field in ("Required Evidence", "Examined"):
            try:
                reported = json.loads(row.get(field, ""))
                if not isinstance(reported, list) or not all(isinstance(p, str) for p in reported):
                    raise ValueError
            except ValueError:
                gaps.append(key + ": invalid " + field)
                continue
            if len(set(reported)) != len(reported):
                gaps.append(key + ": repeated " + field)
            gaps.extend(key + ": " + field + " missing " + place for place in sorted(set(places) - set(reported)))
            gaps.extend(key + ": unexpected " + field + " " + place for place in sorted(set(reported) - set(places)))
        if row.get("Result") not in ("satisfied", "finding") or not all(row.get(f, "").strip() for f in ("Basis", "Required By")):
            gaps.append("unresolved judgment: " + key)
    gaps.extend("unexpected judgment: " + key for key in sorted(returned.keys() - required.keys()))
    return gaps


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def instructions_reached(root, items):
    """-> the units and pairs a check reads, the project's root instructions giving way to each unit of the part Spec of
    Record adds to them, and a passage of theirs kept only where it stands in that part."""
    name = spec_text.ROOT_INSTRUCTIONS
    home = root / name
    text = read(home) if home.is_file() else ""
    lines = spec_text.lines_reached(name, text)
    out = set()
    units = {unit: held and min(held) in lines for unit, (_, held) in text_units(name, text).items()} if text else {}
    for item in items:
        unit = item.partition(" -> ")[0]
        passage = re.match(re.escape(name) + r":(\d+)", item)
        if item == name:
            out.update(unit for unit, reached in units.items() if reached)
        elif int(passage.group(1)) in lines if passage else units.get(unit, True):
            out.add(item)
    return out


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def independent_readings(root, scope, owed=None, *, selection=None):
    """Scope membership and reference comparisons never come from a submitted report. With `owed` given, for an
    applied self-review or a pass, every reading owes of its audit's obligations those owed_obligations keeps for
    those units, whatever unit its audit takes; without it, for an audit, each reading owes its audit's
    unit."""
    if selection is None:
        files, comparisons = scoped_evidence_sources(root, scope)
    else:
        # A reference outside the subject files still supplies evidence about a selected target.
        citing = selection if selection.needs("Whether the home holds the fact") else set()
        files, comparisons = scoped_evidence_sources(root, scope, citing)
    import code_checks
    import search
    tree = scope_tree(root)
    full_run = bool(set(scope).intersection(tree.leaves()))
    # @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
    shared_code = ".ai/skills/lib/"
    of_skills = tuple(".ai/skills/%s/" % name for name in skill_dirs(root) if name != "lib")
    is_text = lambda p: p.endswith(".md") and not p.startswith(TEST_FOLDER + "/")
    read_by = {path: tree.read_by(path) for path in files}
    obligations = {"Scope membership": files}
    code_units = None
    for method, reads in prescribed_readings(root, scope).items():
        if selection is not None and not selection.needs(method):
            continue
        sources = {path for path, scopes in read_by.items() if scopes & reads and
                   (selection is None or selection.includes(method, path))}
        if method in ("Ordinals and counts", "Markup", "Glossary terms"):
            obligations[method] = {path for path in sources if path.endswith(".md")}
        elif method == "Agent agnostic":
            # the project's `.gitignore` and the opt-in helpers stand in no scope, and are read with the files no scope
            # but `other` holds
            home = root / spec_text.ROOT_INSTRUCTIONS
            lines = read(home).split("\n") if home.is_file() else []
            added = spec_text.lines_reached(spec_text.ROOT_INSTRUCTIONS, "\n".join(lines))
            named = [name for n in added for name in re.findall(r"`([^`\n]+)`", lines[n - 1])]
            outside = {p for p in [".gitignore"] + named
                       if (root / p).is_file() and not PurePosixPath(p).is_absolute() and not tree.sub_scopes_of(p)}
            obligations[method] = {p for p in sources if p in ("AGENTS.md", "specs/AGENTS.md") or p.startswith(of_skills)}
            obligations[method] |= outside if OTHER in scope else outside & files
        elif method == "Where a rule lives":
            commit = None if full_run else last_commit(root)
            changed = work_changes(root, commit)[0] if commit else None
            obligations[method] = search.rule_comparison_units(
                root, {p for p in sources if is_text(p) or p.startswith(of_skills)}, changed)
        elif method == "Feedback received":
            obligations[method] = {p for p in sources if is_text(p)
                                   and (p.startswith(("specs/methodology/", ".ai/skills/")) or p == "specs/AGENTS.md")}
        elif method == "Construct choice and form":
            obligations[method] = {p for p in sources if (is_text(p) or p.startswith(of_skills))
                                   and not p.endswith("-template.md")}
        elif method == "Principles held":
            obligations[method] = {p for p in sources if is_text(p) or p.startswith((*of_skills, shared_code))}
        elif method == "Finished style":
            obligations[method] = {p for p in sources if is_text(p) or p.startswith(of_skills)}
        elif method == "Skill form":
            obligations[method] = search.skill_form_units(root, sources, files, full_run) if sources else set()
        elif method == "Diagram currency":
            obligations[method] = search.diagram_reading_units(root, sources)
        elif method == "Placement":
            obligations[method] = search.placement_reading_units(root, sources)
        elif method == "Directory summary currency":
            obligations[method] = search.summary_reading_units(root, sources)
        elif method == "Counterpart currency":
            obligations[method] = search.counterpart_reading_units(root, sources)
        elif method == "Scenario coverage":
            obligations[method] = {p for p in sources if p.startswith("specs/application/product/")}
        elif reads == {"code"}:
            if code_units is None:
                code_units = search.code_reading_units(root, sources, full_run)
            obligations[method] = code_units.get(method, sources)
    if "Whether the home holds the fact" in prescribed_readings(root, scope):
        obligations["Whether the home holds the fact"] = comparisons
    obligations = {method: items if method == "Scope membership" else instructions_reached(root, items)
                   for method, items in obligations.items()}
    if owed is None:
        return obligations
    commit = last_commit(root)
    if commit:
        placed = set(subprocess.run(["git", "diff", "--name-only", "--diff-filter=ADR", commit], capture_output=True,
                                    text=True, cwd=root, **NO_WINDOW).stdout.split())
        placed |= set(subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], capture_output=True,
                                     text=True, cwd=root, **NO_WINDOW).stdout.split())
    else:
        # with no last commit, what the work added, moved or removed cannot be told from what it changed
        placed = set(scope)
    # a section owed whole is one whose parts text_units gives no unit of their own, a logic construct
    wholes, spans = set(), {}
    for path in {unit_file(u) for u in owed}:
        units = units_of(root, path)
        wholes |= {u for u in owed if u in units and " [" not in u and unit_file(u) != u
                   and not any(v.startswith(u + " [") for v in units)}
        full = root / path
        lines = full.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").split("\n") if full.is_file() else []
        spans.update({u: (nums, "\n".join(lines[n - 1] for n in sorted(nums) if 0 < n <= len(lines)))
                      for u, (_, nums) in units.items() if u in owed})
    return owed_obligations(obligations, owed, placed, wholes, spans)


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def owed_obligations(obligations, owed, placed=frozenset(), wholes=frozenset(), spans=None):
    """-> the obligations an applied self-review or a pass owes of an audit's: each whole-file obligation becoming the
    owed units its file holds; a section, a keyed part or a state kept where it is an owed unit or holds one, or is a
    part of a section owed whole, a logic construct, those `wholes` holds; a comparison or a pair kept where either side
    does, a side naming a line related where an owed unit holds that line; a pair of a summary with a file it covers
    kept where that file is related or an owed unit of the summary names it, by a row naming it or a reference to
    it; Placement kept only for a file the work added, moved or removed, those `placed` holds; and
    Scope membership as it is. `spans` gives each owed unit's lines and text; without it a line or a summary is related
    wherever its file holds an owed unit."""
    by_file = {}
    for unit in owed:
        by_file.setdefault(unit_file(unit), set()).add(unit)

    def related(side):
        side = side.strip().strip("`")
        line = re.fullmatch(r"(.+?):(\d+)(?:-(\d+))?", side)
        if line:
            if spans is None:
                return line.group(1) in by_file
            wanted = set(range(int(line.group(2)), int(line.group(3) or line.group(2)) + 1))
            return any(wanted & spans.get(u, (set(), ""))[0] for u in by_file.get(line.group(1), ()))
        path = unit_file(side)
        if side == path:
            return path in by_file
        return any(u == side or u.startswith(side + " § ") or u.startswith(side + " [")
                   or (u in wholes and side.startswith(u + " [")) for u in by_file.get(path, ()))

    def names(summary, source):
        if spans is None:
            return summary in by_file
        rel = posixpath.relpath(source, posixpath.dirname(summary))
        named = (source, "`" + rel + "`", "`" + rel.removesuffix("index.md") + "`")
        return any(any(n in spans.get(u, (set(), ""))[1] for n in named) for u in by_file.get(summary, ()))
    out = {}
    for method, items in obligations.items():
        if method == "Scope membership":
            out[method] = set(items)
            continue
        if method == "Placement":
            out[method] = {item for item in items if item.split(" -> ")[-1] in placed}
            continue
        kept = set()
        for item in items:
            if item in by_file:
                kept |= by_file[item]
            elif method == "Directory summary currency" and " -> " in item:
                summary, source = item.split(" -> ", 1)
                if related(source) or names(summary, source):
                    kept.add(item)
            elif " -> " in item:
                if any(related(side) for side in item.split(" -> ")):
                    kept.add(item)
            elif related(item):
                kept.add(item)
        out[method] = kept
    return out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def owed_script_comparisons(comparisons, owed):
    """-> the fixture-to-test comparisons, each `FIXTURE-FILE [Fixture: KEY] -> TEST-ID`, an applied self-review or a
    pass owes: those whose fixture is an owed unit, its keyed part, or whose test is, the test's code unit
    `TEST-FILE::NAME` read from its id, its parameters dropped."""
    owed = set(owed)
    kept = set()
    for item in comparisons:
        fixture, _, test = item.partition(" -> ")
        path, _, key = fixture.partition(" [")
        module, _, name = test.partition("::")
        unit = "%s/%s.py::%s" % (TEST_FOLDER, module.replace(".", "/"), name.split("[")[0])
        if unit in owed or any(unit_file(u) == path and u.endswith(" [" + key) for u in owed):
            kept.add(item)
    return kept


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def assigned_evidence(root, report_path, text, scope, code=False, audit=False):
    """Check an audit or applied self-review against the assignment saved before reading."""
    import json
    assignment = report_path.with_suffix(".assignment.json")
    try:
        manifest = json.loads(assignment.read_text(encoding="utf-8"), object_pairs_hook=unique_evidence_fields)
    except (OSError, ValueError):
        return ["missing or unreadable independent assignment " + rel_to(assignment, root)]
    import search
    base = manifest.get("base revision") if isinstance(manifest, dict) else None
    targeted, cases_scope = None, scope
    revision = manifest.get("revision") if isinstance(manifest, dict) else None
    units = None
    if isinstance(revision, dict) and not audit:
        units = set(revision)
        scope = sorted({unit_file(u) for u in units})
        if manifest.get("scope") != scope:
            return ["self-review assignment scope differs from its units"]
    if base and audit:
        # a targeted run's assignment: its scope is the change since its Base Revision, read again here, the files
        # a full code audit it names read as they stand left to that audit, as the assignment left them
        try:
            judged, left_to = None, manifest.get("accounted by")
            if left_to:
                earlier = json.loads((root / left_to).with_suffix(".assignment.json").read_text(encoding="utf-8"))
                judged = set(revision_paths(root)) - set(files_at(root, earlier.get("revision") or ""))
            changed, cases_scope, targeted = targeted_readings(root, base, code, judged)
        except (ValueError, OSError, search.CannotSearch, search.MissingRequirements) as error:
            return ["cannot establish required evidence: " + str(error)]
        scope = changed
    if units is None and (not isinstance(manifest, dict) or revision != evidence_revision(root) or manifest.get("scope") != sorted(scope)):
        return ["independent assignment belongs to another scope or revision"]
    authoritative = manifest.get("judgments")
    if not isinstance(authoritative, dict) or not authoritative:
        return ["independent assignment has no required judgments"]
    try:
        if units is not None:
            # Settling can change the files. Use the assigned units, validated below.
            obligations = {key: set() for key, ids in authoritative.items() if isinstance(ids, list)}
        elif targeted is not None:
            obligations = targeted
        else:
            if audit:
                prescribed_readings(root, scope, require_catalog=True)
            obligations = independent_readings(root, scope)
    except (ValueError, OSError, search.CannotSearch, search.MissingRequirements) as error:
        return ["cannot establish required evidence: " + str(error)]
    if targeted is not None:
        def comparisons_of(judgments):
            return {k: sorted(v) for k, v in judgments.items() if k.startswith("Rule comparison: ")
                    and isinstance(v, (set, list)) and all(isinstance(x, str) for x in v)}
        if comparisons_of(authoritative) != comparisons_of(targeted):
            return ["independent assignment differs from the changed rule sources"]
    no_units = {key for key, units in obligations.items() if not units}
    for key, ids in authoritative.items():
        if not isinstance(ids, list) or (not ids and key not in no_units) or not all(isinstance(item, str) and item.strip() for item in ids):
            return ["invalid assignment of " + key]
        if len(ids) != len(set(ids)):
            return ["repeated assignment unit: " + key]
        obligations.setdefault(key, set()).update(ids)
    gaps = []
    if not audit:
        if units is None and "Skill form" in obligations:
            _, comparisons, issue = scoped_script_cases(root, report_path, scope)
            if issue:
                return [issue]
            obligations["Skill form"].update(comparisons)
        return evidence_gaps(root, text, scope, obligations, no_units, authoritative, revision if units is not None else None)
    eval_cases, eval_gaps = declared_eval_cases(root, cases_scope, manifest)
    gaps.extend(eval_gaps)
    script_cases = {}
    if covers_the_tests(root, cases_scope):
        script_cases, comparisons, issue = scoped_script_cases(root, report_path, cases_scope)
        if issue:
            gaps.append(issue)
        else:
            if comparisons and "Skill form" in obligations:
                obligations["Skill form"].update(comparisons)
            gaps.extend(script_assignment_gaps(script_cases, manifest.get("cases")))
    assigned_cases = manifest.get("cases")
    if isinstance(assigned_cases, dict):
        named = {case for cases in assigned_cases.values() if isinstance(cases, list)
                 for case in cases if isinstance(case, str)}
        gaps.extend("undeclared audit case: " + case for case in sorted(named - script_cases.keys() - eval_cases))
    gaps.extend(case_evidence_gaps(report_path, text, manifest, script_cases, eval_cases, root=root))
    return gaps + evidence_gaps(root, text, scope, obligations, no_units, authoritative,
                                impact_scope=cases_scope if targeted is not None else None)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def impact_gaps(root, inventory, comparisons, scope):
    """Reproduce the coverage claimed for each obligation, leaving the reason for its boundary to the reader.
    An earlier run retains its own revision and completed reading, never replayed on today's files."""
    import search
    impacts = inventory.get("impacts", {})
    if not isinstance(impacts, dict) or impacts.keys() != comparisons:
        return ["Impacts must account for exactly the assigned rule comparisons"]
    if not comparisons:
        return []
    ctx = {"root": root, "complete": True}
    full, sources = None, {}
    gaps = []
    for key, obligations in impacts.items():
        if not isinstance(obligations, list):
            gaps.append(key + ": expected a list of affected requirements")
            continue
        method = key[len("Rule comparison: "):].split(" / ", 1)[0]
        seen = set()
        for item in obligations:
            if not isinstance(item, dict) or set(item) != {"requirement", "searches", "examined"}:
                gaps.append(key + ": invalid impact record")
                continue
            rule, queries, examined = item["requirement"], item["searches"], item["examined"]
            if not isinstance(rule, str) or not rule.strip() or rule.strip() in seen:
                gaps.append(key + ": missing or repeated requirement")
                continue
            seen.add(rule.strip())
            if not isinstance(examined, list) or not all(isinstance(p, str) and p.strip() for p in examined) or len(set(examined)) != len(examined):
                gaps.append(key + ": invalid or repeated examination")
                continue
            try:
                if queries != "all" and (not isinstance(queries, list) or not queries):
                    raise ValueError("expected complete searches or all")
                if scope is None:
                    continue
                if queries == "all":
                    if full is None:
                        full = independent_readings(root, scope)
                    if method not in full:
                        raise ValueError("cannot establish the governed population")
                    due = full[method]
                else:
                    if method not in sources:
                        tree = scope_tree(root)
                        reads = prescribed_readings(root, scope)[method]
                        files, _ = scoped_evidence_sources(root, scope)
                        sources[method] = {p for p in files if tree.read_by(p) & reads}
                    due = impact_matches(queries, sources[method], ctx)
                if set(examined) != due:
                    gaps.append(key + ": examinations differ from the required places for " + rule)
            except (ValueError, OSError, search.CannotSearch, search.MissingRequirements) as error:
                gaps.append(key + ": cannot verify impact: " + str(error))
    return gaps


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def impact_matches(queries, files, ctx):
    """Replay unrestricted searches once per run. Match identifiers use the search's place addresses."""
    targets, due = set(), set()
    for request in queries:
        if (not isinstance(request, dict) or set(request) != {"kind", "query", "target"}
                or not all(isinstance(v, str) and v.strip() for v in request.values())
                or request["target"] not in (CURRENT_FILES, CURRENT_FIXTURES)
                or request["kind"] not in ("terms", "citers", "code structure", "pattern")):
            raise ValueError("expected an unranked search of current files")
        targets.add(request["target"])
        places, missing, problem, _ = run_search({k.title(): v for k, v in request.items()}, ctx)
        if problem or missing:
            raise ValueError(problem or "search names an unavailable source")
        due.update(cite(p).strip("`") for p in places if p[0] in files)
    if any((CURRENT_FIXTURES if durable_kind(p) == FIXTURE else CURRENT_FILES) not in targets for p in files):
        raise ValueError("searches leave a file population uncovered")
    return due



# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def declared_eval_cases(root, scope, manifest):
    """Preserve the association between each versioned eval task and all checks that require it."""
    assigned = manifest.get("cases")
    if not isinstance(assigned, dict):
        return set(), ["missing eval case inventory"]
    cases, gaps = eval_case_checks(root, scope)
    for case, checks in cases.items():
        for check in checks:
            if not isinstance(assigned.get(check), list) or case not in assigned[check]:
                gaps.append(check + ": missing declared eval case: " + case)
    for check, ids in assigned.items():
        if isinstance(ids, list):
            for case in ids:
                if isinstance(case, str) and case in cases and check not in cases[case]:
                    gaps.append(check + ": unrelated eval case: " + case)
    return set(cases), gaps


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Agent Evaluations § Offline Eval Case
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def eval_case_checks(root, scope):
    """Return the declared eval identities and their checks for the requested sub-scopes."""
    cases, gaps = {}, []
    folder = root / TEST_FOLDER / "evals"
    for source in sorted(folder.glob("*.json")):
        try:
            case = json.loads(source.read_text(encoding="utf-8"), object_pairs_hook=unique_evidence_fields)
        except (ValueError, OSError):
            case = None
        said = lambda value: isinstance(value, str) and bool(value.strip())
        if (not isinstance(case, dict) or not all(said(case.get(field)) for field in ("task", "criteria"))
                or not all(isinstance(case.get(field), list) and case[field] and all(map(said, case[field]))
                           for field in ("scope", "checks"))):
            gaps.append("invalid eval declaration: " + rel_to(source, root))
            continue
        if set(case["scope"]) - set(scope_tree(root).leaves()):
            gaps.append("unknown scope in eval declaration: " + rel_to(source, root))
            continue
        if set(case["scope"]).intersection(scope):
            cases[source.stem] = set(case["checks"])
    return cases, gaps


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation
def checks_without_cases(cases, results):
    """-> a line for each check holding no test case, with what its prescribed reading gave. `cases` maps a check to its
    cases' identities, and `results` a check to the result of each of its judgments, None where one has none."""
    return ["%s: no test case; its reading: %s" % (check, ", ".join(
                "%d %s" % (results[check].count(kind), kind or "without a result")
                for kind in sorted(set(results[check]), key=str)))
            for check in sorted(results) if not cases.get(check)]


def code_checks_without_cases(report_path):
    """-> checks_without_cases of a code audit's saved report and its assignment, none where either cannot be read, which
    audit_report_gaps reports."""
    import json
    try:
        cases = json.loads(report_path.with_suffix(".assignment.json").read_text(encoding="utf-8"))["cases"]
        returned = {row.get("Judgment"): row.get("Result") for row in map(dict, records(
            section(read(report_path), "Check Evidence Records")) or [])}
        return checks_without_cases(cases, {check: [returned.get(check)] for check in cases})
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Case Result
def collected_script_cases(root, report_path, reading_scope=None):
    """Collect the script case associations and the fixture-to-reader comparisons on this revision."""
    import external_references
    import tempfile
    try:
        external_references.check_version("pytest")
    except (ImportError, RuntimeError, ValueError) as error:
        return {}, set(), "cannot establish runner identities: " + str(error)
    with tempfile.TemporaryDirectory(dir=report_path.parent) as folder:
        rows, issue = collect_test_links(root, Path(folder))
    if issue:
        return {}, set(), issue
    cases, comparisons = {}, set()
    owners = {path: suite["actions_in"] or suite["folder"] for suite in script_test_suites(root)
              for path in suite["tests"]}
    for row in rows:
        identity = runner_identity(row["test"])
        ways = row["ways"]
        declared = set(row["script_checks"]) | set(row["actions"])
        credited = declared if not ways or any(not names for names in ways.values()) else {
            name for names in ways.values() for name in names if name in declared}
        checks = credited.intersection(row["script_checks"])
        checks.update(f"{owners.get(row['file'], row['file'])} {flag}" for flag in row["actions"] if flag in credited)
        # A test without an action or rule still has to execute under the final audit's coverage rule.
        cases[identity] = checks or {"specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage"}
        for file, key in row["reads"]:
            fixture = f"{FIXTURES}/{file}"
            if reading_scope is None or fixture in reading_scope or row["file"] in reading_scope:
                comparisons.add(f"{fixture} [Fixture: {key}] -> {identity}")
    return cases, comparisons, None


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def covers_the_tests(root, scope):
    """Whether a run's sub-scopes cover the tests: one of them a sub-scope the tree places a set of tests in."""
    return bool(set(scope).intersection(scope_tree(root).tests_sub_scopes()))


def scoped_script_cases(root, report_path, scope):
    """Discover every script case in a skills audit, or the fixture comparisons touched by a builder's file selection."""
    scope = set(scope)
    tests = root / TEST_FOLDER
    full = covers_the_tests(root, scope)
    if not full and not any(path.startswith(TEST_FOLDER + "/") for path in scope):
        return {}, set(), None
    if not (tests / "pytest.ini").is_file():
        if any((tests / "scripts").rglob("test_*.py")):
            return {}, set(), f"cannot collect script tests without {TEST_FOLDER}/pytest.ini"
        return {}, set(), None
    return collected_script_cases(root, report_path, None if full else scope)


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against
# the folder beside a code run's report holding the files its Revision is taken over, and the file in such a
# folder naming that Revision, by which a later run tells which files still stand as that run read them
KEPT, KEPT_REVISION = ".files", ".revision"


def keep_files(root, folder, revision):
    """Copy the files a Revision is taken over into `folder`, with the file naming the revision, so a later run
    can tell which files still stand as they were read."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for path in revision_paths(root):
        target = folder / path
        target.parent.mkdir(parents=True, exist_ok=True)
        audit_read(shutil.copyfile, root / path, target)
    (folder / KEPT_REVISION).write_text(revision + "\n", encoding="utf-8")


def kept_copy(root, revision):
    """-> the folder of the copy a code run, or the design script entering applying, kept of the files at
    `revision`, found under the working files' folder of reports; None where none is kept."""
    tmp = root / SCRATCH_SPACE
    for marker in sorted(tmp.rglob(KEPT_REVISION)) if tmp.is_dir() else []:
        try:
            if marker.read_text(encoding="utf-8").strip() == revision:
                return marker.parent
        except OSError:
            continue
    return None


def apply_origin(root, base):
    """-> the revision the apply's change starts from: `base` traced back through the targeted runs that read up to
    it, each run's kept copy standing beside its inventory, which names the base that run read from, to the first
    run's base, which no run's copy holds."""
    seen = {base}
    while True:
        folder = kept_copy(root, base)
        inventory = folder.with_suffix(".assignment.json") if folder else None
        try:
            earlier = json.loads(inventory.read_text(encoding="utf-8")).get("base revision") if inventory else None
        except (OSError, ValueError):
            earlier = None
        if not earlier or earlier in seen:
            return base
        seen.add(earlier)
        base = earlier


def text_of_bytes(data):
    """-> a file's text with its line endings made LF, as a Revision reads it."""
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def changed_audit_files(root, commit, now):
    """Read all comparison blobs through one Git process. A missing blob must never look like a new file."""
    import io
    listing = subprocess.run(["git", "ls-tree", "-rz", commit], cwd=root, capture_output=True,
                             **NO_WINDOW)
    if listing.returncode:
        raise ValueError("cannot list the audit base")
    by_id = collections.defaultdict(list)
    tree = scope_tree(root)
    for entry in listing.stdout.split(b"\0"):
        if not entry:
            continue
        metadata, path = entry.split(b"\t", 1)
        _, kind, blob = metadata.split()
        name = path.decode("utf-8")
        if kind == b"blob" and (name in now or name.endswith((".md", ".py")) and not is_working_file(name)
                                and not tree.excluded_from_code(name)):
            by_id[blob].append(name)
    read = subprocess.run(["git", "cat-file", "--batch"], input=b"".join(b + b"\n" for b in by_id),
                          cwd=root, capture_output=True, **NO_WINDOW)
    if read.returncode:
        raise ValueError("cannot read the audit base")
    stream, old = io.BytesIO(read.stdout), {}
    for expected, paths in by_id.items():
        header = stream.readline().split()
        if len(header) != 3 or header[:2] != [expected, b"blob"]:
            raise ValueError("missing file in the audit base")
        raw = stream.read(int(header[2]))
        if stream.read(1) != b"\n":
            raise ValueError("incomplete file in the audit base")
        old.update(dict.fromkeys(paths, text_of_bytes(raw)))
    return {p: old.get(p) for p in sorted(set(old) | set(now)) if old.get(p) != now.get(p)}


def revision_texts(root):
    """The current side of the comparison contains only material in the current revision."""
    return {p: text_of_bytes(audit_read((root / p).read_bytes)) for p in revision_paths(root)}


def files_at(root, base, *, now=None):
    """Compare current texts with a verified saved copy or the blobs listed for a Git commit."""
    if now is None:
        now = revision_texts(root)
    kept = kept_copy(root, base)
    if kept is not None:
        if snapshot_revision(kept) != base:
            raise ValueError("the saved comparison files changed")
        old = {f.relative_to(kept).as_posix(): text_of_bytes(audit_read(f.read_bytes)) for f in kept.rglob("*")
               if f.is_file() and f.name != KEPT_REVISION}
        return {p: old.get(p) for p in sorted(set(old) | set(now)) if old.get(p) != now.get(p)}
    try:
        found = subprocess.run(["git", "rev-parse", "--verify", "-q", base + "^{commit}"], capture_output=True, text=True,
                               cwd=root, **NO_WINDOW)
    except FileNotFoundError:
        found = None
    if found is None or found.returncode != 0:
        raise ValueError("no copy is kept of the files at %s, and no commit is named by it" % base)
    commit = found.stdout.strip()
    return changed_audit_files(root, commit, now)


def change_since(root, base, edits=None):
    """-> ({path: the 1-based lines the change wrote, a deletion marking the line it stands before}, [the text each
    change to a Markdown file replaced, by its lines]) for each file under review differing from the files at
    `base`."""
    import difflib
    lines, replaced = {}, []
    now = revision_texts(root)
    for path, old in files_at(root, base, now=now).items():
        new = now[path].split("\n") if path in now else []
        before = old.split("\n") if old is not None else []
        wrote, removed, added = set(), set(), set()
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, before, new, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            removed.update(range(a1 + 1, a2 + 1))
            added.update(range(b1 + 1, b2 + 1))
            wrote |= set(range(b1 + 1, b2 + 1)) if b2 > b1 else {min(b1 + 1, max(len(new), 1))}
            gone = "\n".join(l for l in before[a1:a2] if l.strip())
            if gone and path.endswith(".md"):  # wording a passage may still state: prose, not code
                replaced.append(gone)
        if edits is not None:
            edits[path] = ((old or "", removed), ("\n".join(new), added))
        if new and wrote:
            lines[path] = wrote
    return lines, replaced


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
def rewritten_units(root, changes):
    """-> {path: [(first, last) 1-based lines of each run of lines of a unit the change rewrote]}: each unit
    text_units gives that holds a line the change wrote."""
    out = {}
    for path, wrote in changes.items():
        units = text_units(path, text_of_bytes((root / path).read_bytes()))
        got = {run for _, lines in units.values() if not lines.isdisjoint(wrote) for run in ranges(lines)}
        if got:
            out[path] = sorted(got)
    return out


def ranges(numbers):
    """-> the contiguous runs of a set of line numbers, as (first, last)."""
    out = []
    for n in sorted(numbers):
        if out and n == out[-1][1] + 1:
            out[-1] = (out[-1][0], n)
        else:
            out.append((n, n))
    return out


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule
def rule_comparisons(root, edits, prescribed, code):
    """Pair each assigned check with its changed sources on either side of this run's diff."""
    import spec_checks
    import spec_text
    path, title, level, key = ((spec_text.CODE_READING_CHECKS, "Code Reading Checks", 2, "Check") if code else
                               (spec_text.READING_CHECKS, "Specification Reading Checks", 2, "Audit"))
    if not prescribed:
        return {}
    current = read(root / path) if (root / path).is_file() else ""
    hits = collections.defaultdict(lambda: [set(), set()])
    for side in (0, 1):
        catalog = edits[path][side][0] if path in edits else current
        table = spec_checks.first_table(catalog, title, key, level)
        if not table:
            continue
        header, rows = table
        lines = catalog.split("\n")
        changed = edits[path][side][1] if path in edits else set()
        headings = reading.sections(catalog)
        parent = next(h for h in headings.values() if h.title == title and h.level == level)
        for row in rows:
            method = row[0]
            if method not in prescribed:
                continue
            # A check's own instructions can contain tables and nested sections.
            child = headings.get(parent.lineage + (method,))
            for n in changed:
                if child and child.line <= n < child.subtree_ends:
                    hits[method, path + " [instructions]"][side].add(n)
                elif parent.line <= n < parent.ends:
                    line = lines[n - 1].strip()
                    if line.startswith("|"):
                        if method in constructs._cells(line):
                            hits[method, path + " [row]"][side].add(n)
                    elif code:
                        hits[method, path + " [instructions]"][side].add(n)
            method_file = re.sub(r"[^a-z0-9]+", "-", method.lower()).strip("-")
            if code:
                if method in ("Annotations", "Governed code and wiring", "Tests", "American English in code"):
                    method_file = "code-against-its-specs"
                elif method == "The technical overview's account of the code":
                    method_file = "technical-overview-against-the-code"
            sources = {f"specs/methodology/semantic-check-methods/{method_file}.md"}
            if "Enforces" in header:
                sources.update(m.group(1) for m in spec_checks.CITATION.finditer(row[header.index("Enforces")]))
            for source in sources:
                file, _, heading = source.partition(" § ")
                if file not in edits:
                    continue
                body, numbers = edits[file][side]
                if heading:
                    lineage = tuple(heading.split(" [", 1)[0].split(" § "))
                    span = reading.sections(body).get(lineage)
                    numbers = {n for n in numbers if span and span.line <= n < span.subtree_ends}
                if numbers:
                    hits[method, source][side].update(numbers)

    def spans(numbers):
        return ",".join("%d-%d" % pair for pair in ranges(numbers)) or "absent"

    return {"Rule comparison: %s / %s" % pair: {"before %s -> after %s" % (spans(old), spans(new))}
            for pair, (old, new) in sorted(hits.items())}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def targeted_readings(root, base, code=False, judged=None):
    """-> (the change's files, the required sub-scopes, {reading audit: its judgments}) of a targeted run reading the
    change since `base`. Every check reads alike: each part the change wrote, with the zoom-out's reach from it, and
    the instruction to read, where the check's method compares a unit with other places, its matches around and up,
    one judgment to a section its matches fall in. A changed source of a check has a judgment of its own. Every
    reading check's judgment names the units the apply rewrote, its change since the revision its first targeted run
    read, the boundary of its findings for an older breach.

    `judged` lists files with unchanged evidence from the apply's full code audit."""
    import search
    tree = scope_tree(root)
    edits = {}
    changes, replaced = change_since(root, base, edits)
    changes = {p: l for p, l in changes.items() if (CODE in tree.read_by(p)) == code}
    rewritten = rewritten_units(root, changes)
    origin = apply_origin(root, base)
    if origin != base:
        whole, _ = change_since(root, origin)
        whole = {p: l for p, l in whole.items() if (CODE in tree.read_by(p)) == code}
        applied = rewritten_units(root, whole)
    else:
        whole, applied = changes, rewritten
    told = ["%s:%d-%d" % unit for unit in sorted((p, a, b) for p, spans in applied.items() for a, b in spans)]
    boundary = " -> findings: a breach the change caused, and an older breach in a unit the apply rewrote: " + ", ".join(told)
    paths = sorted(changes)
    # the required sub-scopes of the design's audit, those the apply's whole change lies in
    required = sorted({s for p in sorted(set(paths) | set(whole)) for s in tree.sub_scopes_of(p)
                       if s in run_sub_scopes() or (code and s == CODE)})
    prescribed = prescribed_readings(root, required) if required else {}
    judged = set(judged or ())
    reach = search.zoom_out_reach(root, {p: l for p, l in changes.items() if p not in judged}, code=code, replaced=replaced)
    compare = (" -> where the check's method compares a unit with other places, its matches by citation, by terms "
               "and by meaning, each read around and up and no further, one judgment to a section its matches fall in")
    alone = " -> its change alone, read against what it replaced: a full code audit judged the unit as it stands"
    reads_a_change = change_reading_checks(root, code)
    judgments = {"Scope membership": set(paths)}
    for method, reads in prescribed.items():
        judgments[method] = {"%s:%d-%d%s%s" % (p, a, b, compare, boundary) for p, lines in reach.items()
                             if tree.read_by(p) & reads for a, b in ranges(lines)}
        if method in reads_a_change:
            judgments[method] |= {"%s:%d-%d%s%s" % (p, a, b, alone, boundary) for p, spans in rewritten.items()
                                  if p in judged and tree.read_by(p) & reads for a, b in spans}
    judgments.update(rule_comparisons(root, edits, prescribed, code))
    return paths, required, judgments


# @canon-spec specs/methodology/code-reading-checks.md § Code Reading Checks
# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def change_reading_checks(root, code):
    """-> the reading checks that read a change against what it replaced: those whose row holds `true` in the Reads
    Changes column, of the code's checks or of the reading units. A commit made before the column is read by what it
    said in its place: the words of a code check's row, or of the file of a specs check's method."""
    import spec_checks
    import spec_text
    path, title, key = ((spec_text.CODE_READING_CHECKS, "Code Reading Checks", "Check") if code else
                        ("specs/methodology/semantic-check-methods/reading-units.md", "Reading Units", "Audit"))
    table = spec_checks.first_table(read(root / path), title, key, 2) if (root / path).is_file() else None
    header, rows = table or ([], [])
    if "Reads Changes" not in header and type(root) is spec_text.CommitTree:
        said = "against what it replaced"
        method = lambda name: root / ("specs/methodology/semantic-check-methods/%s.md" % re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"))
        return {row[0] for row in rows if (any(said in cell for cell in row[1:]) if code else
                                           method(row[0]).is_file() and said in read(method(row[0])))}
    return {row[0] for row in rows if dict(zip(header, row)).get("Reads Changes") == "true"}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def start_inventory(report_path, assignment):
    """Write a report's starting Check Inventory, the assignment's revision, scope and judgments, where the report does
    not stand yet. A report already standing is left as it is, with whatever its coordinator added -> whether it
    wrote."""
    inventory = {key: assignment[key] for key in ("revision", "scope", "judgments")}
    try:
        with open(report_path, "x", encoding="utf-8", newline="\n") as file:
            file.write("## Check Inventory\n\n~~~json\n%s\n~~~\n" % json.dumps(inventory, ensure_ascii=False, indent=2, sort_keys=True))
    except FileExistsError:
        return False
    return True


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def prepare_audit_assignment(root, report_path, base=None, full_run=None):
    """Prepare the code audit's independent assignment and starting inventory at a new report path.
    A targeted comparison takes its revision from base and any earlier full report from full_run."""
    import search
    import tempfile
    root = Path(root).resolve()
    scope = [CODE]
    try:
        relative = (root / report_path).relative_to(root).as_posix()
        report_path = audit_destination(root, AUDIT_SKILLS["code"], relative, fresh=True)
        assignment = report_path.with_suffix(".assignment.json")
        if base is not None:
            # the Base Revision and the change's places are written to the inventory, and the files the run's
            # Revision is taken over are copied beside its evidence for the next run
            judged, accounted = set(), None
            if full_run:
                accounted = (root / full_run).relative_to(root).as_posix()
                earlier = json.loads((root / accounted).with_suffix(".assignment.json").read_text(encoding="utf-8"))
                if earlier.get("base revision") or not kept_copy(root, earlier.get("revision") or ""):
                    raise ValueError("no full code audit's run and kept copy stand at " + accounted)
                judged = set(revision_paths(root)) - set(files_at(root, earlier["revision"]))
            scope, cases_scope, judgments = targeted_readings(root, base, True, judged)
            if not scope:
                print("no change since " + base)
                return 1
            revision = evidence_revision(root)
        else:
            cases_scope = scope
            revision = evidence_revision(root)
            needed = prescribed_readings(root, scope, require_catalog=True)
            judgments = independent_readings(root, scope)
            unsupported = set(needed) - set(judgments)
            if unsupported:
                print("no reading-unit selector for: " + ", ".join(sorted(unsupported)))
                return 1
        cases, gaps = eval_case_checks(root, cases_scope)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        if covers_the_tests(root, cases_scope):
            scripts, comparisons, issue = scoped_script_cases(root, report_path, cases_scope)
            if issue:
                gaps.append(issue)
            if set(scripts).intersection(cases):
                gaps.append("a script and offline eval share a case identity")
            cases.update(scripts)
            if "Skill form" in judgments:
                judgments["Skill form"].update(comparisons)
        if gaps:
            print("\n".join(gaps))
            return 1
        assigned = {check: [] for check in judgments}
        for case, checks in sorted(cases.items()):
            for check in checks:
                judgments.setdefault(check, {check})
                assigned.setdefault(check, []).append(case)
        if evidence_revision(root) != revision:
            print("source files changed while preparing the assignment")
            return 1
        data = dict(revision=revision, scope=scope,
                    judgments={key: sorted(units) for key, units in judgments.items()}, cases=assigned)
        if base is not None:
            data["base revision"] = base
            if accounted:
                data["accounted by"] = accounted
        # each run keeps the files its Revision is taken over: a targeted run's for the next run's change, and a
        # full run's to tell which files still stand as it read them
        keep_files(root, report_path.with_suffix(KEPT), revision)
        with tempfile.NamedTemporaryFile(dir=assignment.parent, delete=False) as file:
            temporary = Path(file.name)
        try:
            temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            # Publish a complete assignment once, including when two coordinators choose the same report.
            if os.name == "nt":
                temporary.rename(assignment)
            else:
                os.link(temporary, assignment)
        finally:
            temporary.unlink(missing_ok=True)
        start_inventory(report_path, data)
    except (OSError, ValueError, RuntimeError, search.CannotSearch, search.MissingRequirements) as error:
        print("could not prepare assignment: " + str(error))
        return 1
    print(str(assignment))
    return 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def script_assignment_gaps(collected, assigned):
    """Preserve every link to a governing check, including several checks sharing one test."""
    if not isinstance(assigned, dict):
        return ["missing collected script cases"]
    by_case = {}
    for check, identities in assigned.items():
        if isinstance(identities, list):
            for case in identities:
                if isinstance(case, str):
                    by_case.setdefault(case, set()).add(check)
    gaps = []
    for case, checks in collected.items():
        if case not in by_case:
            gaps.append("missing collected script case: " + case)
        elif checks:
            gaps.extend(check + ": missing script case: " + case for check in sorted(checks - by_case[case]))
            gaps.extend(check + ": unrelated script case: " + case for check in sorted(by_case[case] - checks))
    return gaps


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
def audit_owner(root, report):
    """-> the applying design whose log requests the audit whose report stands at this path, or None for a standalone
    audit. An audit's report stands in its own skill's folder, never in a design's. Raises ValueError for a path anywhere
    else, and where more than one applying design claims the report."""
    parts = report.resolve().relative_to(root.resolve() / ".ai" / "tmp").parts
    if len(parts) < 2 or parts[0] not in AUDIT_SKILLS.values():
        raise ValueError("expected a report inside the audit working directory")
    # The caller gives the auditor a neutral path. Resolve the owner privately from
    # the current apply's request, without passing the design name to the auditor.
    relative = report.resolve().relative_to(root.resolve()).as_posix()
    owners = []
    for skill in ("design-specs", "implement-specs"):
        for design in (root / ".ai" / "plans" / skill).glob("*.md"):
            text = read(design)
            if relative not in text or not is_applying(text):
                continue
            for kind, number, fields in reversed(log_entries(text)):
                if kind in ("apply", "entered"):
                    break
                if kind == REQUEST and fields.get("Audit Report") == relative:
                    owners.append(design)
                    break
    if len(owners) > 1:
        raise ValueError("audit report claimed by multiple applying designs")
    return owners[0] if owners else None


def publish_audit_results(run, audit, selected, state):
    """Keep immutable originals and per-case applicability beside the current audit report."""
    path = audit["report"]
    manifest = audit["manifest"]
    cases = {}
    for group in selected.values():
        for row in group:
            node = row["test"]
            record = state[node]
            identity = runner_identity(node)
            if record.get("status") not in ("passed", "failed"):
                continue
            filename = record["xml"] + ".xml"
            source = run / "evidence" / filename
            atomic_result(path.parent / filename, source.read_bytes())
            proof = {"node": node, "record": record, "assignment": audit["assignment"]}
            raw = json.dumps(proof, sort_keys=True).encode()
            proof_name = result_digest(raw) + ".proof.json"
            atomic_result(path.parent / proof_name, raw)
            cases[identity] = {"status": record["status"], "evidence": filename, "verification": proof_name}
    bundle = {"revision": manifest["revision"], "cases": cases}
    incomplete = sorted(audit["wanted"] - cases.keys())
    if incomplete:
        bundle["incomplete"] = incomplete
    atomic_result(path.with_suffix(".cases.json"), json.dumps(bundle, indent=2).encode())


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def audit_proof_matches(root, path, identity, row, inputs, state, run, parsed):
    name = row.get("verification")
    if not isinstance(name, str) or not re.fullmatch("[a-f0-9]{64}\\.proof\\.json", name):
        return False
    try:
        raw = (path.parent / name).read_bytes()
        proof = json.loads(raw, object_pairs_hook=unique_evidence_fields)
        node = proof["node"]
        record = state[node]
        return (result_digest(raw) == name.split(".")[0] and runner_identity(node) == identity
                and proof["record"] == record and row.get("status") in ("passed", "failed")
                and record["status"] == row["status"]
                and proof["assignment"] == file_digest(path.with_suffix(".assignment.json"))
                and row["evidence"] == record["xml"] + ".xml"
                and file_digest(path.parent / row["evidence"]) == record["xml"]
                and result_matches(run, record, inputs[node][0], identity, parsed, row["status"]))
    except (ValueError, OSError, TypeError, KeyError):
        return False


def audit_tests(root, path):
    """Run the script portion of an independent assignment, retaining all case-to-check associations."""
    try:
        owner = audit_owner(root, path)
        assignment = path.with_suffix(".assignment.json")
        raw = assignment.read_bytes()
        manifest = json.loads(raw, object_pairs_hook=unique_evidence_fields)
        scope = manifest["scope"]
        if manifest["revision"] != evidence_revision(root):
            raise ValueError("stale assignment")
        cases = manifest["cases"]
        wanted = {case for group in cases.values() for case in group}
        script, _, issue = collected_script_cases(root, path)
        if issue:
            raise ValueError(issue)
        audit = {"manifest": manifest, "report": path, "assignment": result_digest(raw),
                 "wanted": wanted.intersection(script)}
        output, problems = tests_run(root, [], design=owner, audit=audit)
    except (KeyError, TypeError, OSError, ValueError) as error:
        return report("audit tests", [(TESTS_RULE, "invalid assignment: " + str(error))])
    print(output)
    return report("audit tests", problems)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def receipt_outcomes(receipt, revision):
    """-> {case: its outcome} as a runner's XML result or an eval's graded trial gives it, or {} where the file cannot be
    read in its form or names another revision than the one given."""
    if receipt.suffix == ".xml":
        results, document = read_test_report(receipt)
        outcomes = {r["test"]: r["outcome"] for r in results or []}
        whole = results and len(results) == len(outcomes)
        return outcomes if whole and all(s.get("name") == revision for s in document.iter("testsuite")) else {}
    if receipt.suffix != ".json":
        return {}
    try:
        trial = json.loads(receipt.read_text(encoding="utf-8"), object_pairs_hook=unique_evidence_fields)
    except (OSError, ValueError):
        return {}
    grades = trial.get("cases") if isinstance(trial, dict) and trial.get("revision") == revision else None
    return {key: grade["status"] for key, grade in (grades.items() if isinstance(grades, dict) else ())
            if isinstance(grade, dict) and isinstance(grade.get("basis"), str) and grade["basis"].strip()
            and grade.get("status") in ("passed", "failed")}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def case_evidence_gaps(report_path, text, manifest, script_cases=(), eval_cases=(), root=None):
    """-> the gaps in an audit report's Case Results: each assigned case needs a completed result borne out by its
    evidence. An outcome of the audited revision is borne out by a result naming that revision. A pass reused from an
    earlier execution is borne out by its verification alone, and a verification given for any other script outcome is
    checked beside its result."""
    expected = manifest.get("cases")
    if not isinstance(expected, dict) or set(expected) != set(manifest["judgments"]):
        return ["assignment lacks a case inventory for its required checks"]
    owed = set()
    for key, ids in expected.items():
        if not isinstance(ids, list) or not all(isinstance(item, str) and item.strip() for item in ids):
            return ["invalid case inventory for " + key]
        if len(ids) != len(set(ids)):
            return ["repeated case in " + key]
        owed.update(ids)
    body = section(text, "Case Results") or ""
    block = re.fullmatch(r"\s*(`{3,}|~{3,})json\s*\n(.*?)\n\1\s*", body, re.S)
    try:
        returned = json.loads(block[2], object_pairs_hook=unique_evidence_fields) if block else None
    except ValueError:
        returned = None
    if not isinstance(returned, dict) or returned.get("revision") != manifest["revision"]:
        return ["missing or stale Case Results"]
    cases = returned.get("cases")
    if not isinstance(cases, dict):
        return ["no completed case results"]
    gaps = []
    receipts = {}
    verification = None
    for case in sorted(owed):
        row = cases.get(case)
        if not isinstance(row, dict) or row.get("status") not in ("passed", "failed"):
            gaps.append("missing completed case: " + case)
            continue
        name = row.get("evidence")
        if not isinstance(name, str) or not name or Path(name).name != name:
            gaps.append("missing execution evidence: " + case)
            continue
        receipt = report_path.parent / name
        if case in script_cases and receipt.suffix != ".xml":
            gaps.append("missing JUnit result for collected script case: " + case)
            continue
        if case in eval_cases and receipt.suffix != ".json":
            gaps.append("missing graded trial for declared eval case: " + case)
            continue
        verified = receipt.suffix == ".xml" and "verification" in row
        if verified and verification is None and root is not None:
            try:
                owner = audit_owner(root, report_path)
                run = design_folder(owner) / "tests" if owner else test_run_folder(root)
                with tempfile.TemporaryDirectory(dir=report_path.parent) as tmp:
                    collected, issue = collect_test_links(root, Path(tmp))
                if not issue:
                    verification = (case_inputs(root, script_test_suites(root), collected), read_results(run), run, {})
            except (OSError, ValueError):
                pass
        borne_out = not verified or bool(verification) and audit_proof_matches(root, report_path, case, row, *verification)
        if borne_out and not (verified and row["status"] == "passed"):
            if name not in receipts:
                receipts[name] = receipt_outcomes(receipt, manifest["revision"])
            borne_out = receipts[name].get(case) == row["status"]
        if not borne_out:
            gaps.append("execution evidence disagrees or is missing: " + case)
    evidence = map(dict, records(section(text, "Check Evidence Records")) or [])
    results = {row.get("Judgment"): row.get("Result") for row in evidence}
    for check, identities in expected.items():
        failed = [case for case in identities if isinstance(cases.get(case), dict) and cases[case].get("status") == "failed"]
        if failed and results.get(check) != "finding":
            gaps.append(check + ": failed cases require a finding: " + ", ".join(failed))
    gaps.extend("unassigned case result: " + case for case in sorted(cases.keys() - owed))
    return gaps


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_run(root, design, run):
    """Resolve the settled report from the entry's own sequence and directory."""
    triage = report_file(design, run.kind, run.triage)
    if not triage.is_file():
        return None, ["missing audit triage " + rel_to(triage, root)]
    try:
        rep = read_report(read(triage))
        if rep["title"].get("Entry", ("",))[0] != f"{run.kind}-{run.triage}":
            return None, ["wrong audit triage Entry in " + rel_to(triage, root)]
        return triaged_report(root, rep, run), []
    except (OSError, ValueError, RuntimeError) as error:
        return None, [str(error)]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def audit_report_gaps(root, run, scope, code=False):
    """Read the saved run and compare it with the assignment for the selected audit scope."""
    try:
        evidence = read(run)
    except (OSError, UnicodeError) as error:
        return [f"cannot read audit report {run}: {error}"]
    return assigned_evidence(root, run, evidence, sorted(set(scope)), code=code or CODE in scope, audit=True)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def assignment_scope_problems(path, requested, targeted=False):
    """At hand-back compare the recorded scope, leaving evidence completeness and currency to the gate."""
    assignment = path.with_suffix(".assignment.json")
    if not assignment.is_file():
        return []
    try:
        manifest = json.loads(assignment.read_text(encoding="utf-8"), object_pairs_hook=unique_evidence_fields)
        actual = manifest.get("scope")
        if targeted != bool(manifest.get("base revision")):
            return ["audit assignment does not match requested Audit Kind"]
        if targeted and list(requested) == [CODE]:
            return []  # a targeted code run's assignment names the files of its change
    except (OSError, ValueError, AttributeError) as error:
        return ["cannot read audit assignment scope: " + str(error)]
    if actual != sorted(set(requested)):
        return ["audit assignment does not match the requested scope: " + ", ".join(requested)]
    return []


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def incomplete_code_report(path):
    """-> what a code audit's report lacks of a completed audit's: one of its parts, or a Check Evidence Record of a
    judgment its inventory owes. The report prepared with the assignment holds its starting inventory alone. Whether
    the evidence is right and current is left to the gate."""
    text = read(path)
    lacking = [part for part in ("Review Observations", "Check Inventory", "Check Evidence Records", "Case Results")
               if not (section(text, part) or "").strip()]
    if lacking:
        return ["the code audit's report is not complete: it holds no " + ", no ".join(lacking)]
    block = re.search(r"(`{3,}|~{3,})json\s*\n(.*?)\n\1", section(text, "Check Inventory"), re.S)
    try:
        owed = set(json.loads(block[2])["judgments"])
    except (TypeError, ValueError, KeyError):
        return ["the code audit's report is not complete: its Check Inventory cannot be read"]
    unanswered = sorted(owed - {dict(row).get("Judgment") for row in records(section(text, "Check Evidence Records")) or []})
    return ["the code audit's report is not complete: it holds no Check Evidence Record of " + ", ".join(unanswered)] if unanswered else []


def kept_answers():
    """-> the module of the audit of the specs run by readers, which is built on this one and so loaded as asked for."""
    import audit_run
    return audit_run


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
def audit_run_gaps(root, design, run, required):
    """Return the unresolved status or discrepancies between this attempt, its request and its evidence."""
    if run.outcome in ("audit-failed", "audit-interrupted"):
        return [run.outcome + ", awaiting a retry decision"]
    if run.triage is None:
        if not run.outcome:
            return ["outcome unknown, awaiting hand-back"]
        if run.unanswered and run.choice is None:
            return ["returned unfinished with %d judgments unanswered, awaiting the user's choice" % run.unanswered]
        if run.choice not in (None, "accept"):
            return ["returned unfinished, awaiting another run, the user's choice being: " + run.choice]
        return ["audit-completed, awaiting triage"]
    path, gaps = audit_run(root, design, run)
    if run.audit == "code":
        return gaps or audit_report_gaps(root, path, run.scope)
    missing = left_out(required, run.scope) if run.scope else []
    if missing:
        gaps.append("missing required sub-scope: " + ", ".join(missing))
    if path:
        gaps.extend(assignment_scope_problems(path, run.scope, run.targeted))
        gaps.extend(matching_run(root, path, run))
        gaps.extend(kept_answers().unended(path))
    return gaps


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_types(root, text):
    tree = scope_tree(root)
    changed = {s for p in design_changes(root, text) if not is_working_file(p)
               for s in tree.sub_scopes_of(p, design_scope_of(text) or OTHER)}
    return ({"specs"} if changed & set(run_sub_scopes()) else set()) | ({"code"} if CODE in changed else set())


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_credit(run, covered, current):
    if run is None:
        decision = "missing"
    elif isinstance(run, Bypass):
        decision = "bypass"
    elif run.triage:
        decision = "settled"
    elif run.choice in ("start again", "answer the rest"):
        decision = "set aside"
    elif run.outcome == "audit-completed":
        decision = "returned unfinished" if run.unanswered and not run.choice else "returned"
    else:
        decision = (run.outcome or "audit-requested").removeprefix("audit-")
    try:
        return log_decision("Audit Credit", 3, "Result", {
            "Decision": decision, "Another position due?": decision == "settled" and bool(run.remaining),
            "Scope covered?": covered, "Current evidence?": current})
    except ValueError as error:
        raise CanonTableError(str(error)) from error


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
def check_audits(value):
    """Report outstanding decisions, selections and evidence for the design's current apply."""
    design = design_file(value)
    if design is None:
        return 2
    heading = "check-audits " + design.stem
    _, fields, _, text = read_design(design)
    if dict(fields).get("Status") in FINISHED:
        return report(heading, [(design.stem, "a finished design has no current apply")])
    try:
        attempts, latest = audit_history(log_entries(text))
    except ValueError as error:
        return report(heading, [(design.stem, str(error))])
    root = repo_root()
    owed = audit_types(root, text)
    pending = {audit for audit, run in latest.items()
               if isinstance(run, Attempt) and (run.pending or run.remaining)}
    problems = []
    required = required_sub_scopes(root, text)
    for audit in sorted(owed | pending):
        run = latest.get(audit)
        start = len(problems)
        if isinstance(run, Bypass):
            verdict = audit_credit(run, False, False)
            if verdict != "credit for this type":
                problems.append((design.stem, f"{audit}: {verdict}"))
            continue
        name = f"the {audit} audit, .ai/skills/{AUDIT_SKILLS[audit]}/"
        kind = AUDIT_KINDS[audit]
        runs = settled_runs(root, design, text, kind)
        full_runs = settled_runs(root, design, text, kind, False)
        if run is None:
            problems.append((design.stem, "neither run nor bypassed since the last apply entry: " + name))
        else:
            if run.selection:
                required_runs = [r for r in attempts.values() if isinstance(r, Attempt) and r.first == run.first
                                 and (r.triage or r is run)]
                outstanding = run.remaining if run.triage else run.selection[run.position:]
                for item in outstanding:
                    status = "selected run due after triage" if run.triage else "outstanding selection"
                    problems.append((design.stem, f"{name}: {status}: " + json.dumps(item)))
            elif not run.triage or (run.path and not runs):
                required_runs = [run]
            else:
                required_runs = []
                if audit == "specs" and run.scope:
                    missing = left_out(required, run.scope)
                    if missing:
                        problems.append((design.stem, f"{name} {run.entry}: missing required sub-scope: " + ", ".join(missing)))
            for attempt in required_runs:
                label = f"{name} {attempt.entry} {attempt.path}"
                if attempt.triage:
                    label += f" audit-completed, {TRIAGE}-{attempt.triage}"
                problems.extend((design.stem, label + ": " + gap)
                                for gap in audit_run_gaps(root, design, attempt, required))
        first, source = targeted_base(root, design, "", kind)
        if audit == "specs":
            try:
                if not first:
                    raise ValueError(source)
                gaps = kept_answers().owed_for_change(
                    root, design_folder(design) / AUDIT_SKILLS[audit], required, first,
                    [path for _, path, _, accepted in runs + full_runs if path and accepted])
            except (OSError, ValueError, RuntimeError) as error:
                gaps = ["cannot establish the judgments owed: " + str(error)]
            problems.extend((design.stem, name + ": " + gap) for gap in gaps)
        elif run and run.triage:
            if not runs:
                problems.append((design.stem, "targeted audit neither run nor bypassed since the last apply entry: " + name))
            expected = first
            for i, (number, path, manifest, accepted) in enumerate(runs):
                label = "%s-%d" % (kind, number)
                if path is None or manifest is None:
                    problems.append((design.stem, label + ": its run or its assignment cannot be read"))
                    break
                if manifest.get("base revision") != expected:
                    problems.append((design.stem, "%s: its change starts from %s, where the runs before it end at %s: a gap "
                                     "or an overlap between the targeted runs" % (label, manifest.get("base revision"), expected)))
                gaps = audit_report_gaps(root, path, [], True) if i == len(runs) - 1 else earlier_run_gaps(root, path, manifest)
                # a full run this run leaves judgments to stands settled in this apply, its evidence complete
                left_to = manifest.get("accounted by")
                if left_to:
                    stands = next(((p, m) for _, p, m, _ in full_runs if p and m and rel_to(p, root) == left_to), None)
                    gaps += (["it leaves judgments to %s, no settled full run of this apply" % left_to] if stands is None
                             else earlier_run_gaps(root, *stands))
                problems.extend((design.stem, label + ": " + gap) for gap in gaps)
                expected = manifest.get("revision")
        covered = not (audit == "specs" and run and run.scope and left_out(required, run.scope))
        verdict = audit_credit(run, covered, len(problems) == start)
        if verdict != "credit for this type" and len(problems) == start:
            problems.append((design.stem, f"{name}: {verdict}"))
    return report(heading, problems)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def earlier_run_gaps(root, run, manifest):
    """-> the gaps in an earlier targeted run's evidence, read as complete for the Revision it read."""
    try:
        evidence = read(run)
    except (OSError, UnicodeError) as error:
        return [f"cannot read audit report {run}: {error}"]
    judgments = manifest.get("judgments")
    if not isinstance(judgments, dict) or not judgments:
        return ["independent assignment has no required judgments"]
    obligations = {k: set(v) for k, v in judgments.items() if isinstance(v, list)}
    return evidence_gaps(root, evidence, manifest.get("scope") or [], obligations,
                         {k for k, v in obligations.items() if not v}, read_revision=manifest.get("revision"))


TEST_RUN_RULE = "specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run"
ORDER_RULE = ("specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks "
              "[Name: post-apply-review-started-after-the-self-review]")
# the rule of the same check made as the commit is offered or approved
COMMIT_RULE = ("specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks "
               "[Name: commit-offered-after-the-last-reading]")


# @canon-spec specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs
def logic_constructs():
    """-> the names of the logic constructs, read from the canon's Logic Constructs table, so a touched part of one
    stands for its whole construct."""
    import spec_checks
    from spec_text import own_files
    home = own_files() / "specs/methodology/modeling-constructs.md"
    table = spec_checks.first_table(read(home), "Logic Constructs", "Construct", level=3) if home.is_file() else None
    names = {m.group(1).strip() for cells in (table[1] if table else []) for m in [re.search(r"§ Constructs § ([^`\]]+)", cells[0])] if m}
    if not names:
        raise CanonTableError("specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs holds no table naming the logic constructs")
    return names


UNIT_HOME = "specs/methodology/design-workflow/design-refactor-refine.md"
# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
# where a change lies, as the table's input values name it, and the unit text_units gives it
UNITS_CARRIED_OUT = {"a part of a collection of entries": "that part alone",
                     "a part of a logic construct": "the whole construct",
                     "a section's own text outside its parts": "that text",
                     "a file's text before its first heading": "that text",
                     "a unit of code the search reads": "that unit of code",
                     "any other file": "the whole file"}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
@functools.lru_cache(maxsize=None)
def unit_table_held(body=None):
    """A Unit's table, read in place from the canon or from the section text given, run for each place a change can
    lie; raises CanonTableError where the table names a place text_units does not carry out, leaves out one it does,
    or gives a place a unit other than the one text_units carries out, so the code holds no reading of the table of
    its own."""
    body = (section_at_level(canon_texts()[UNIT_HOME], "A Unit", 5) or "") if body is None else body
    for _, kind, fields, tables, _ in constructs.declarations(body, {}):
        if kind == "Decision Table" and tables:
            values = {key: value for _, key, value in fields}
            conditions = [key.strip() for key in values["Conditions"].split(",")]
            places = re.findall(r'"([^"]*)"', values.get("Input Values", ""))
            if sorted(places) != sorted(UNITS_CARRIED_OUT):
                raise CanonTableError(f"{UNIT_HOME} § A Unit names the places {', '.join(places)}, where the script carries "
                                      f"out {', '.join(UNITS_CARRIED_OUT)}")
            header = tables[0]["header"]
            rows = [dict(zip(header, cells)) for _, cells in tables[0]["rows"]]
            for where, unit in UNITS_CARRIED_OUT.items():
                given = constructs.evaluate(values, rows, conditions, [header[-1]], {conditions[0]: where})[header[-1]].strip()
                if given != unit:
                    raise CanonTableError(f"{UNIT_HOME} § A Unit gives {where} {given}, where the script carries out {unit}")
            return True
    raise CanonTableError(f"{UNIT_HOME} § A Unit: missing Decision Table")


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def text_units(path, text, logic=None, *, parsed=None):
    """-> {unit: (digest, lines)} for each unit of a file's text, a unit as the scope a check runs over has one: in
    Markdown, each keyed part of a collection of entries alone, a section's own text outside its parts, a section
    holding a logic construct whole with its parts, and the file's text before its first heading; in code of a
    language the search parses, each unit of code standing at the top of the file, as the search reads it, named
    `path::name`, and the rest of the module; any other file whole. Each digest
    is the first sixteen hexadecimal digits of the SHA-256 of the unit's lines. The canon's table of units is held to
    first, so a unit it no longer gives stops the reading."""
    import search
    unit_table_held()
    lines = text.replace("\r\n", "\n").split("\n")

    def digest(nums):
        return hashlib.sha256("\n".join(lines[n - 1] for n in sorted(nums) if 0 < n <= len(lines)).encode("utf-8")).hexdigest()[:16]
    every = set(range(1, len(lines) + 1))
    out = {}
    if path.endswith(".md"):
        logic = logic_constructs() if logic is None else logic
        rows = search.markdown_lines("\n".join(lines))
        heads = search.markdown_headings(rows)
        parts = {}
        for title, key, first, last in search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], heads):
            parts.setdefault(title, []).append((key, set(range(first, last + 1))))
        owns = {}
        for title, _, _, start, own_end, _ in heads:
            owns.setdefault(title, set()).update(range(start, own_end))
        for title, own in owns.items():
            name = "%s § %s" % (path, title) if title else path
            declared = {constructs.construct_named(field[1])[0] for n in own
                        if 0 < n <= len(rows) and not rows[n - 1][1] and rows[n - 1][0].startswith("**Construct:**")
                        and (field := search.bare_field(rows[n - 1][0]))}
            if declared & logic:
                out[name] = (digest(own), own)
                continue
            inner = set()
            for key, span in parts.get(title, []):
                out["%s [%s]" % (name, key)] = (digest(span), span)
                inner |= span
            out[name] = (digest(own - inner), own - inner)
    elif language := (search.LANGUAGES.get(PurePosixPath(path).suffix.lower()) or search.languages.variant(path)):
        found, _, gap, _ = parsed if parsed is not None else search.read_units("\n".join(lines), PurePosixPath(path).stem, language)
        if gap and (gap != search.TAG_LIMIT or not any(kind not in ("file", "module") for _, kind, _, _ in found)):
            raise ValueError(f"{path}: cannot verify enclosing units: {gap}")
        # a constant the search names stays in the rest of the module, which holds what no definition does
        held = [(name, first, last) for name, kind, first, last in found if kind not in ("module", "file", "constant")]
        spans, inner = {}, set()
        for name, first, last in held:
            # a unit standing inside another is part of that unit, whatever name the search gives it
            if not any(f <= first and last <= l and (f, l) != (first, last) for _, f, l in held):
                spans.setdefault(name, set()).update(range(first, last + 1))
        for name, span in spans.items():
            out["%s::%s" % (path, name)] = (digest(span), span)
            inner |= span
        out[path] = (digest(every - inner), every - inner)
    else:
        out[path] = (digest(every), every)
    return out


def units_of(root, path, commit=None):
    """-> text_units of a file as it stands, or as a commit held it; {} for a file not there."""
    if commit is None:
        full = root / path
        if not full.is_file():
            return {}
        text = full.read_text(encoding="utf-8", errors="replace")
    else:
        shown = subprocess.run(["git", "show", "%s:%s" % (commit, path)], capture_output=True, cwd=root, **NO_WINDOW)
        if shown.returncode != 0:
            return {}
        text = shown.stdout.decode("utf-8", errors="replace")
    return text_units(path, text)


def unit_file(unit):
    """-> the path of the file a unit lies in."""
    return unit.split(" § ")[0].split("::")[0].split(" [")[0]


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § What a Reading's Work Is
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def touched_units(root, design_text=None):
    """-> {path: units} the apply touched against the last commit, for the first self-review over the applied work and
    for the post-apply review, each unit as text_units decides it: those whose lines the diff touched, a file removed
    standing for itself; with no version control, each unit of each file the places declared_design_changes gives."""
    commit = last_commit(root)
    if commit is None:
        out = {}
        for path in sorted(declared_design_changes(design_text or "")):
            out[path] = set(units_of(root, path)) or {path}
        return out
    out = {}
    for path, changed in work_changes(root, commit)[0].items():
        units = units_of(root, path)
        hit = {u for u, (_, span) in units.items() if span & changed}
        out[path] = hit or {path}
    removed = subprocess.run(["git", "diff", "--name-only", "--diff-filter=D", commit], capture_output=True, text=True,
                             cwd=root, **NO_WINDOW).stdout.split()
    for path in removed:
        if not is_working_file(path):
            out[path] = {path}
    return out


# the line opening the stamped units' digests in a self-review's Script Output
STAMPED_UNITS = "$ --stamped-units"


def stamped_units_of(report_text):
    """-> {unit: digest} a self-review's Script Output keeps for the units its stamp takes in, or None where it keeps
    none, a report stamped before the digests were kept."""
    body = section(report_text.replace("\r\n", "\n"), "Script Output") or ""
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if line.strip() == STAMPED_UNITS and i + 1 < len(lines):
            try:
                found = json.loads(lines[i + 1])
            except ValueError:
                return None
            return found if isinstance(found, dict) else None
    return None


def applied_self_reviews(design, entries):
    """-> [(index, report path)] of each self-review entry after the design's last apply entry, in log order."""
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    if not applies:
        return []
    return [(i, report_file(design, "self-review", e[1])) for i, e in enumerate(entries)
            if e[0] == "self-review" and i > applies[-1]]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
def changed_since_stamp(root, design, design_text, entries):
    """-> the units no reading has read as they stand, or None where no self-review after the last apply keeps its
    units' digests: each unit of the design's changes, and of the files the last stamp took in, whose digest differs
    from the one the last self-review's Script Output keeps, the digest it had as that reading read it, a unit added or
    removed since among them, so a fix the reading's own settling made and an edit made while it ran or since are named
    alike. Where the user accepted the last pass's fixes as good enough after it and nothing changed since its stamp,
    none is named. The same with or without version control."""
    reviews = applied_self_reviews(design, entries)
    if not reviews or not reviews[-1][1].is_file():
        return None
    index, path = reviews[-1]
    stamped = stamped_units_of(path.read_text(encoding="utf-8"))
    if stamped is None:
        return None
    accepted = any(kind == "passes-choice" and fields.get("Choice") == "good enough" for kind, _, fields in entries[index + 1:])
    if accepted and not stamp_problems(root, design_text, "self-review", entries[:index], path):
        return set()
    files = {p for p in design_changes(root, design_text) if not is_working_file(p)} | {unit_file(u) for u in stamped}
    current = {}
    for file in files:
        current.update({u: d for u, (d, _) in units_of(root, file).items()})
    return {u for u, d in current.items() if stamped.get(u) != d} | (stamped.keys() - current.keys())


# @canon-spec specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp
def stamped_digests(root, design, design_text, entries, report_path):
    """-> {unit: digest} for each unit of each file a self-review's stamp takes in, written into the report's Script
    Output by --stamp-settled-report, each the digest the unit had as this reading read it: for a unit its assignment
    owed, the digest its Revision holds; for any other, its digest as it stands where it did not change while the
    reading ran, and otherwise the digest the last stamp kept, or the last commit held for the first self-review over
    the applied work, none for a unit new since. So a fix the reading's own settling made, and a change made while it
    ran, are named at the next check as unread; no copy of the files is kept and nothing is written to the version
    control."""
    files = report_stamp_files(root, design_text, "self-review", entries, design)
    reviews = applied_self_reviews(design, entries)
    prior = stamped_units_of(reviews[-1][1].read_text(encoding="utf-8")) if reviews and reviews[-1][1].is_file() else None
    try:
        manifest = json.loads(report_path.with_suffix(".assignment.json").read_text(encoding="utf-8"))
        revision = manifest.get("revision") if isinstance(manifest, dict) else None
    except FileNotFoundError:
        revision = None
    else:
        if not isinstance(revision, (str, dict)):
            raise ValueError("missing self-review assignment revision")
        if isinstance(revision, dict) and sorted({unit_file(u) for u in revision}) != manifest.get("scope"):
            raise ValueError("self-review assignment scope differs from its units")
    current = {}
    for path in files:
        current.update({u: d for u, (d, _) in units_of(root, path).items()})
    if not isinstance(revision, dict):
        # an assignment of the whole changed files, written before units were owed, read them all as they stand
        return current
    commit = last_commit(root) if prior is None else None
    base = prior
    if prior is None and commit is not None:
        base = {}
        for path in files:
            base.update({u: d for u, (d, _) in units_of(root, path, commit).items()})
    out = {}
    for unit in set(current) | set(revision):
        if unit in revision:
            if revision[unit] is not None:
                out[unit] = revision[unit]
        elif base is None or base.get(unit) == current[unit]:
            out[unit] = current[unit]
        elif unit in base:
            out[unit] = base[unit]
    return out


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply
def is_pass(before):
    """-> whether a self-review over the applied work is a pass, given the entries of its apply standing before it: one
    standing after an earlier self-review of the same apply, whatever sent the work to proving the fixes, a check's
    settling, a check of the stamp or the user's word, so the traces and the builder checks its report owes are those
    of its own Reads."""
    return any(kind == "self-review" for kind, _, _ in before)


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over
# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def prepare_assignment(value):
    """--prepare-assignment REPORT: writes an applied self-review's or a pass's independent assignment beside its
    report, its Revision the digest of each of its units, its Scope the files holding them and its Judgments the units
    independent_readings gives, with the fixture comparisons owed_script_comparisons keeps of them under Skill form:
    touched_units for the first self-review over the applied work, and for each pass after it the units
    changed_since_stamp names, those no reading has read as they stand. It writes the same into the report as its
    starting Check Inventory, where the report does not stand yet. Leaves an assignment already written, and a report
    already standing, as they are; -> 0, 1 where the report is no self-review over applied work."""
    report_path = Path(value[0] if isinstance(value, (list, tuple)) else value)
    root = repo_root()
    found = report_of(str(report_path))
    if found is None or found[1] != "self-review":
        return report("prepare-assignment " + str(report_path), [(str(report_path), "takes a self-review's report at its path in a design's folder")])
    design, _, _ = found
    text = read(design).replace("\r\n", "\n")
    entries = log_entries(text)
    if not over_applied(entries):
        return report("prepare-assignment " + rel_to(report_path, root), [(design.stem, "the design's apply has not begun: a self-review before it reads the plan")])
    assignment = report_path.with_suffix(".assignment.json")
    if assignment.is_file():
        print("== prepare-assignment %s\nkept as written: %s" % (rel_to(report_path, root), rel_to(assignment, root)))
        return 0
    changed = changed_since_stamp(root, design, text, entries) if applied_self_reviews(design, entries) else None
    owed = changed if changed is not None else {u for units in touched_units(root, text).values() for u in units}
    revision = {}
    for path in sorted({unit_file(u) for u in owed}):
        here = {u: d for u, (d, _) in units_of(root, path).items()}
        revision.update({u: here.get(u) for u in owed if unit_file(u) == path})
    scope = sorted({unit_file(u) for u in owed})
    judgments = independent_readings(root, scope, set(owed))
    if "Skill form" in judgments:
        _, comparisons, issue = scoped_script_cases(root, report_path.resolve(), scope)
        if issue:
            return report("prepare-assignment " + rel_to(report_path, root), [(design.stem, issue)])
        judgments["Skill form"] |= owed_script_comparisons(comparisons, owed)
    judgments = {key: sorted(units) for key, units in judgments.items()}
    manifest = {"revision": revision, "scope": scope, "judgments": judgments}
    assignment.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    started = start_inventory(report_path, manifest)
    print("== prepare-assignment %s\nwrote %s: %d units in %d files" % (rel_to(report_path, root), rel_to(assignment, root), len(owed), len(scope)))
    print("wrote them into the report as its Check Inventory" if started else "left the report as it stands")
    return 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
def check_self_review(value):
    """--check-self-review DESIGN: run before a post-apply review starts, as awaiting the commit is entered and as the
    user's approval of the commit is acted on; refuses where the design's log, after its last apply entry, holds no
    self-review entry, or where the work as it stands holds a unit no reading has read, a fix no pass read or the
    user's edit, naming each unit changed_since_stamp gives, so the work goes to the passes first; writes no file;
    -> 0, 1 where it refuses, 2 where the design is not found."""
    design = design_file(value)
    if design is None:
        return 2
    text = design.read_bytes().decode("utf-8").replace("\r\n", "\n")
    entries = log_entries(text)
    problems = applied_reading_problems(design, text, entries)
    problems.extend(activity_problems(design, text, for_review=True))
    # one action makes the check before the post-apply review and before the commit; the refusal names both rules
    rules = "%s; %s" % (ORDER_RULE, COMMIT_RULE)
    return report("check-self-review " + design.stem, [(design.stem, "%s (%s)" % (p, rules)) for p in problems])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
def applied_reading_problems(design, text, entries):
    root = repo_root()
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    reviews = applied_self_reviews(design, entries)
    problems = []
    if not applies:
        problems.append("its log holds no apply entry, so there is no applied work for a post-apply review to read")
    elif not reviews:
        problems.append("its log holds no self-review entry after its last apply entry: make the self-review of the "
                        "applied work before the post-apply review starts")
    else:
        i, path = reviews[-1]
        changed = changed_since_stamp(root, design, text, entries) or set()
        if changed or not path.is_file() or stamp_problems(root, text, "self-review", entries[:i], path):
            problems.append("the applied work holds changes no reading has read since its last self-review, "
                            "self-review-%d: prove them by passes at proving the fixes before going on" % entries[i][1])
            problems.extend("changed since it was read: " + u for u in sorted(changed))
    return problems


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
# the field a canon design's Scope held before research searched every operative file, naming the sub-scopes its
# research was settled on: read only for the ground of a Search logged before a Search held a Kind
SEARCH_SUB_SCOPES = "Search Sub-scopes"


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § A Logged Report § A Search Holding a Pattern
def search_ground(root, design_rel, design_text, target, kept):
    """-> a function giving a Search's ground as {path: text}, read once: the design document and the files of each
    scope a design may declare that a file its steps' What names lies in, read as a reader naming the scope reads it,
    a canon design's own Scope among them, with, for canon-specs, the files of each sub-scope its frame's Search
    Sub-scopes names, and, for application-specs, the code; the working files aside."""
    held = {}

    def ground():
        if not held:
            tree, declared = scope_tree(root), set(declared_scopes())

            def scopes(p):
                # the scopes a design may declare whose readers read a file, a file outside the scope `other`'s
                if is_working_file(p):
                    return set()
                if durable_kind(p.rstrip("/")) == FIXTURE:
                    return {FIXTURE_FILES}
                return (tree.read_by(p) & declared) or ({OTHER} if tree.scope_naming(p) is None else set())
            # a canon design's ground holds the canon's sub-scopes before its steps' What names a file
            design_scope = design_scope_of(design_text)
            held_scopes = {s for p in target for s in scopes(p)} - {FIXTURE_FILES} | ({CANON_SPECS} if design_scope == CANON_SPECS else set())
            field = field_of(frame_parts(design_text).get("Scope"), SEARCH_SUB_SCOPES)
            settled = set(names_of(field) or []) if CANON_SPECS in held_scopes and field is not None else set()
            scope = set(scope_files(root)) if settled else set()
            for path in sorted(tracked(root, others=True) or scope_files(root)):
                k = scopes(path)
                if k & held_scopes or (path in scope and settled.intersection(tree.sub_scopes_of(path))) \
                        or (APPLICATION_SPECS in held_scopes and CODE in k):
                    text = text_at(root, path, kept)
                    if text is not None:
                        held[path] = text
            held[design_rel] = design_text
        return held
    return ground


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § A Logged Report § A Search Holding a Pattern
# the fields a Search held before its record held a Kind, under which a report the log holds is still read
LOGGED_SEARCH_FIELDS = ("Search", "For", "Pattern", "Places", "Goals")
# the kind of search giving a part of a ranking, every other giving every place
MEANING = "meaning"
CURRENT_FILES, COMMITTED_FILES, WORKING_FILES_TARGET = "current-operative-files", "committed-operative-files", "working-files"
CURRENT_FIXTURES, COMMITTED_FIXTURES = "current-fixture-files", "committed-fixture-files"


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def earlier_targets(root):
    """-> {a name a target held before: the target it is read as}, read from the table of earlier names standing
    beside the Search record type in the canon the root holds, so no code holds such a name; {} where the canon holds no
    such table."""
    held = earlier_targets.held
    key = str(root)
    if key not in held:
        path = Path(root) / "specs/methodology/working-files/checks-report/search.md"
        table = record_types.table_holding(read(path), "Earlier Name") if path.is_file() else None
        at = table[0].index("Read As") if table and "Read As" in table[0] else None
        held[key] = {unquoted(row[0]): unquoted(row[at]) for row in table[1] if at < len(row)} if at is not None else {}
    return held[key]


earlier_targets.held = {}
# where a question names nothing to ask of, as the search tells its caller, by what each refusal of a research's report
# turns on: the Query alone, or what the files worked over hold
NAMES_NO_WORD = "a term or a passage reducing to no word"
NAMES_NO_PLACE = "a Spec of Record address naming no place among the files the search reads"
NAMES_NO_FILE = "a path under which no file of the target stands"
SNAPSHOT_CODE = re.compile(r"[0-9a-f]{16}")


def logged_form(s):
    """Whether a Search is written as one was before its record held a Kind: it holds a Pattern and no Kind."""
    return "Pattern" in s and "Kind" not in s


def unquoted(value):
    """-> a field's value with the one pair of backticks or quotes around the whole of it taken off."""
    value = str(value or "").strip()
    return value[1:-1] if len(value) > 1 and value[0] == value[-1] and value[0] in "`\"" else value


def rerun_targets(old_target, kept, frozen, found_target):
    """-> the targets a rerun of a search asked of old_target may name to stand for it. Where the design's reading is the
    last commit's, kept changes standing or the frame frozen, the rerun asks the committed counterpart of the files
    the original asked. While kept changes stand, a rerun asked of the files as they stood before the changes were
    written also stands: those files were the last commit's then, and the snapshot of its ground, which the caller
    checks against the ground as it stands, shows it read them, the snapshot's code being one whatever the target."""
    committed = {CURRENT_FILES: COMMITTED_FILES, CURRENT_FIXTURES: COMMITTED_FIXTURES}.get(old_target, old_target)
    if kept:
        return {old_target, committed}
    if frozen and found_target in (COMMITTED_FILES, COMMITTED_FIXTURES):
        return {committed}
    return {old_target}


def search_target(s):
    """-> (the target a Search names, the commit it holds or None, the paths it is narrowed to). A target logged under
    a name it held before is given as the canon's table of earlier names reads it, so each reader of a Search runs it
    and measures it over the files that target reads as they stand."""
    commit, target = unquoted(s.get("Commit", "")), unquoted(s.get("Target", "")) or CURRENT_FILES
    from spec_text import own_files
    return (earlier_targets(own_files()).get(target, target), commit if commit and commit != "none" else None,
            [n for n in names_of_text(s.get("Narrowed To", "")) if n != "the whole"])


def reviewer_keys(rep):
    """-> what the key of a reviewer's Search opens with, its Reviewer Reading's key and a hyphen, for each reviewer."""
    return tuple(k for k in (as_record(r).get("Reviewer", "") + "-" for r in rep["raw"].get(REVIEW_READING, []) if r and r[0][0] is not None) if k != "-")


def navigation(search):
    return unquoted(search.get("Navigation", "false")) == "true"


def requested_window(search):
    raw = unquoted(search.get("Requested Window", ""))
    match = re.fullmatch(r"start ([1-9][0-9]{0,8}) count ([1-9][0-9]{0,8})", raw)
    return tuple(map(int, match.groups())) if match else None


def search_fact(operation, places, start=1):
    """A failed replay is never an empty search. Rank is absolute within the original request."""
    if places is None:
        return None
    if operation == "empty":
        return not places
    if operation == "count":
        return len(places)
    if operation == "members":
        return frozenset(places)
    if operation.startswith("contains "):
        place = place_of(reading.code_span(operation[9:].strip("`")))
        return place in places if place else None
    rank = re.fullmatch(r"rank ([1-9][0-9]{0,8})", operation)
    if rank and start <= int(rank[1]) < start + len(places):
        return places[int(rank[1]) - start]
    return None


# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict
def answer_inputs(verdict, searches):
    """Return additional places and precisely the observations that support this answer."""
    context, facts = [], []
    for key in ("Context", "Search Evidence"):
        raw = verdict.get(key, "")
        items = names_of_text(raw)
        if items == ["none"]:
            continue
        if not items or "none" in items or len(items) != len(set(items)):
            raise ValueError("missing or ambiguous " + key)
        if key == "Context":
            context = place_list(raw)
            if len(context) != len(items):
                raise ValueError("invalid Context address")
            continue
        for line in items:
            if line == "unverified":
                facts.append((None, line, None))
                continue
            name, _, operation = line.partition(" ")
            search = searches.get(name)
            if not search or navigation(search) or verdict.get("Goal") not in names_of_text(search.get("Goals")):
                raise ValueError("no evidence search for " + name)
            ranked = unquoted(search.get("Kind", "")) == MEANING
            window = requested_window(search)
            if ranked and not window or operation.startswith("rank ") and not ranked:
                raise ValueError("invalid ranking for " + name)
            observed = search_fact(operation, place_list(search.get("Places")), window[0] if window else 1)
            if observed is None:
                raise ValueError("unknown search fact or unobserved position: " + line)
            facts.append((name, operation, observed))
    return context, facts


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def check_answer(rep, area, verdict, ctx, frozen=False):
    """Return why proof is absent or stale. Inputs are taken only from the verified original."""
    searches = {s.get("Search"): s for s in rep["records"]["Searches"]}
    try:
        context, facts = answer_inputs(verdict, searches)
    except ValueError as exc:
        return str(exc)
    marks = evidence_marks(rep)
    for place in [area] + context:
        if not marks.get(place):
            return "missing original evidence for " + cite(place)
        if not frozen and evidence_fingerprint(ctx["root"], place, ctx.get("kept_paths", ())) != marks[place]:
            return "changed evidence for " + cite(place)
    for key, operation, expected in facts:
        if not key:
            return "unverified search evidence"
        if not frozen:
            search = searches[key]
            places, nothing, why, _ = run_search(search, ctx)
            start = (requested_window(search) or (1,))[0]
            if why or nothing or search_fact(operation, places, start) != expected:
                return "changed or unavailable search fact: " + key + " " + operation
    return None


def serves_no_goal(s, rep, ctx):
    """Whether a Search may hold `none` in its Goals: a reviewer's, one in the report of an audit's triage, or one a
    tactical fix's Proposed Change names where each Finding its Cause settles names no goal in its Affected Goals. A
    research lookup may omit goals only for navigation."""
    if research_report(rep):
        return navigation(s)
    key = s.get("Search", "")
    if ctx["kind"] in AUDITS or (reviewer_keys(rep) and key.startswith(reviewer_keys(rep))):
        return True
    for c in rep["records"]["Causes"]:
        if any(isinstance(ch, dict) and ch.get("Kind") == "tactical fix" and ch.get("Search") == key for ch in c.get("Proposed Change") or []):
            settled = [f for st in rep["settlements"] if cause_key(st.get("Cause", ""), ctx["report_rel"]) == c.get("Cause") for f in findings_of(rep, st)]
            if settled and not any(names_of_text(f.get("Affected Goals", "")) for f in settled):
                return True
    return False


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
def search_form_problems(s, where):
    """-> [message]: a Search written in the form out of what its fields' conditions give: its Snapshot no snapshot
    code, its Narrowed To wanting where its Target is the working files, and, where its Kind is a ranking's, its
    Ranking Part wanting or its Places more than that part spans, or `none` other than where the part is none."""
    out, kind = [], unquoted(s.get("Kind", ""))
    if "Snapshot" in s and not SNAPSHOT_CODE.fullmatch(unquoted(s["Snapshot"])):
        out.append("%s's Snapshot is %s, not a snapshot code, sixteen hexadecimal digits" % (where, s["Snapshot"]))
    require(out, where, s, "Narrowed To", search_target(s)[0] == WORKING_FILES_TARGET or "Narrowed To" in s, "where its Target is working-files")
    require(out, where, s, "Ranking Part", kind == MEANING, "where its Kind is meaning")
    if kind == MEANING and "Ranking Part" in s:
        part, held = unquoted(s["Ranking Part"]), len(place_list(s.get("Places", "")))
        span = re.fullmatch(r"(\d+) to (\d+)", part)
        if not span and part != "none":
            out.append("%s's Ranking Part is %s, neither none nor its first place's number in the ranking and its last's, as 1 to 20" % (where, part))
        elif part == "none" and held:
            out.append("%s's Ranking Part is none, and its Places hold %d" % (where, held))
        elif span and (int(span.group(1)) < 1 or held > int(span.group(2)) - int(span.group(1)) + 1):
            out.append("%s holds %d Places, more than its Ranking Part, %s, spans" % (where, held, part))
        elif span and not held and "".join(names_of_text(s.get("Places", ""))) == "none":
            out.append("%s's Places hold none, which a Search by meaning holds only where its Ranking Part is none" % where)
    return out


def search_place(place):
    """-> a place the search gave as a place a report names, (path, lineage or None, selector or None), or None."""
    m = reading.SPAN.match(str(place))
    return place_of(m.group(0)) if m else None


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search
def run_search(s, ctx):
    """-> (the places a Search written in the form gives, where its question names nothing, None, False), run through the
    search the skills share exactly as it was asked: its Kind and its Query, a search by terms asking for exact where
    its Exact is "true" and by default where it holds "false" or none, over the files its Target asks of, within the paths
    it was narrowed to; or (None, None, why, whether the search itself refused what was asked) where it
    cannot be run. A Search naming the operative files or the fixture files as they stand is run over them as every
    reading of the files as they stand is made, at the last commit where ctx["kept"] has such a reading take it; one naming the committed files
    is run over the commit it holds, and over the last commit where it holds none; and the working files it names are
    read as they stand. Each Search is run once for each reading, and the design script keeps nothing of a run: the
    search gives the answer it kept, for a kind of search whose answer it keeps, where what was asked, the files
    and its own reading stand."""
    kind, query = unquoted(s.get("Kind", "")), unquoted(s.get("Query", ""))
    target, commit, narrowed = search_target(s)
    exact = kind == "terms" and asked_exact(s, historical=ctx.get("logged", False))
    window = requested_window(s)
    asked = (kind, query, exact, target, commit, tuple(narrowed), window, bool(ctx.get("kept")))
    held = ctx.setdefault("runs", {})
    if asked in held:
        return held[asked]
    try:
        import search as searching
    except ImportError as exc:
        held[asked] = (None, None, "the search the skills share cannot be loaded: %s" % exc, False)
        return held[asked]
    reads = {CURRENT_FILES: COMMITTED_FILES, CURRENT_FIXTURES: COMMITTED_FIXTURES}.get(target, target) if ctx.get("kept") else target
    try:
        # asked through the search's SDK, as every searcher asks: a search of the project's own files is answered by
        # the project's serving process, and one of a copy's files in this process under that folder's search lock
        engine = searching.search_of(ctx["root"], target=reads, commit=commit, paths=narrowed if reads == WORKING_FILES_TARGET else None)
        if kind == "citers":
            result = engine.citers(query, narrowed)
        elif kind == "cited sections":
            result = engine.cited_sections(narrowed)
        elif kind == "lines":
            result = engine.lines(query)
        elif kind == "terms":
            result = engine.terms(query, narrowed, exact=exact)
        elif kind == "code structure":
            structure, _, name = query.partition(" ")
            result = engine.code_structure(structure, name.strip(), narrowed)
        elif kind == MEANING:
            if not window:
                raise ValueError("missing Requested Window")
            start, count = window
            result = engine.meaning(query, narrowed, start=start, limit=count)
            if (result.completeness != "ranked" or len(result.places) > count
                    or result.places and tuple(result.part) != (start, len(result.places))):
                raise ValueError("ranking does not answer Requested Window")
        elif kind == "pattern":
            result = engine.pattern(query, narrowed)
        else:
            raise ValueError("no kind of search giving every place: %s" % (kind or "none named"))
        if kind == "code structure" and result.coverage != "verified" and (ctx.get("complete") or not result.places):
            raise ValueError(f"incomplete structural coverage for {query}: {result.coverage}")
        if kind != MEANING and ctx.get("complete") and result.completeness != "complete":
            raise ValueError("incomplete search or unreadable place")
        places = [p for p in (search_place(x) for x in result.places) if p]
        if len(places) != len(result.places):
            raise ValueError("unreadable result place")
        held[asked] = (places if kind == MEANING else list(dict.fromkeys(places)), list(result.names_nothing), None, False)
    except searching.NotServed as exc:
        held[asked] = (None, None, "the search cannot be run, since no process serving the project could answer it: %s" % exc, False)
    except searching.MissingRequirements as exc:
        held[asked] = (None, None, "the search cannot be run, since something it requires is missing: %s" % exc, False)
    except searching.CannotSearch as exc:
        held[asked] = (None, None, str(exc), True)
    except (ValueError, re.error) as exc:
        held[asked] = (None, None, "the search refuses what it asks: %s" % exc, True)
    return held[asked]


# @canon-spec specs/methodology/working-files/checks-report/search.md § Search
def asked_exact(s, historical=False):
    """Whether a Search by terms was asked for exact: its Exact "true", a Search holding none read as its default."""
    value = s["Exact"] if "Exact" in s else report_types()["Searches"]["defaults"]["Exact"]
    return value == "true" or (historical and value == "yes")


# @canon-spec specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact
def exact_owed(s, rep):
    """-> (the kind of search a Search by terms is, as the canon's table of who asks for exact names it, whether the
    table has that kind ask for exact). It is a round's tactical fix's where a tactical fix's Proposed Change names it,
    or where it asks the same of the fixture files as they stand beside one so named. It is research's where it stands
    in a report of research, and otherwise the builder's, a reviewer's or another cold agent's own."""
    searches = {x.get("Search"): x for x in rep["records"]["Searches"]}
    named = [searches[ch["Search"]] for c in rep["records"]["Causes"] for ch in c.get("Proposed Change") or []
             if isinstance(ch, dict) and ch.get("Kind") == "tactical fix" and ch.get("Search") in searches]
    same = lambda a, b: unquoted(a.get("Kind", "")) == unquoted(b.get("Kind", "")) and unquoted(a.get("Query", "")) == unquoted(b.get("Query", ""))
    if any(n is s for n in named) or (search_target(s)[0] == CURRENT_FIXTURES and any(same(n, s) for n in named)):
        whose = "a round's tactical fix's"
    elif research_report(rep):
        whose = "research's"
    else:
        whose = "the builder's, a reviewer's or another cold agent's own, for its check"
    table = draft_decision_table("Who Asks for Exact", SEARCH_HOME, level=3)
    return whose, constructs.evaluate(*table, ["Asks for exact"], {"Search": whose})["Asks for exact"] == "true"


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
def search_problems(rep, ctx):
    """-> [(rule, message)]: each Search of a report, held to what the search gives. A Search is run as it was asked. Where
    its Kind gives every place, each place it gives must stand among its Places, each place counting as its reference
    alone. A research's ranking needs its Requested Window, and its Places and its Ranking Part must be what the run
    gives over that window. One the search refuses refuses the report, and so does a Search by terms asked other than
    the canon's table has its kind of search ask, by its Exact or its default. A Search in a report of research refuses
    its report too where its term or passage reduces to no word, its Spec of Record address names no place, a path it is narrowed to
    holds no file, or its Places hold one its run does not give. A Search a cold agent recorded is run as its report is
    handed back and as it is taken up, and by no check after: it stands at a line ctx["taken_up"] gives, and
    cold_parts_problems holds the part to its fingerprint. The builder's own is run as the settled report is checked. A
    Search logged holding a Pattern, before the record held a Kind, has its Pattern run over its ground and its matches
    held to its Places, a research's held here to nothing."""
    out, research = [], research_report(rep)
    for s in rep["records"]["Searches"]:
        key = s.get("Search", "")
        if s["_line"] in ctx["taken_up"]:
            continue
        if not logged_form(s) and unquoted(s.get("Kind", "")) == "terms":
            whose, owed = exact_owed(s, rep)
            exact = asked_exact(s, historical=ctx.get("logged", False))
            if exact != owed:
                out.append("Search %s, %s, is a search by terms the canon has ask %s, and it was asked %s"
                           % (key, whose, "for exact" if owed else "by default", "for exact" if exact else "by default"))
        if logged_form(s):
            if research:
                continue
            matched = search_matches(s, ctx)
            if isinstance(matched, re.error):
                out.append("Search %s's Pattern is no regular expression Python's re reads: %s" % (key, matched))
                continue
            listed = place_list(s.get("Places", ""))
            out += ["Search %s's Pattern matches in %s, which its Places do not cover" % (key, cite(p))
                    for p in matched if not covered(listed, p)]
            continue
        ranked = unquoted(s.get("Kind", "")) == MEANING
        if ranked and not research:
            continue
        if ranked and not requested_window(s):
            out.append("Search %s requires its original Requested Window" % key)
            continue
        places, nothing, why, _ = run_search(s, ctx)
        if why:
            out.append("Search %s cannot be run as it was asked: %s" % (key, why))
        else:
            if research and NAMES_NO_WORD in nothing:
                out.append("Search %s asks nothing: its term or passage reduces to no word" % key)
            if research and NAMES_NO_PLACE in nothing:
                out.append("Search %s asks nothing: its Spec of Record address names no place among the files its Target asks of" % key)
            if research and NAMES_NO_FILE in nothing:
                out.append("Search %s asks nothing under a path it is narrowed to, where no file of its Target stands" % key)
            listed = place_list(s.get("Places", ""))
            if ranked:
                start = requested_window(s)[0]
                part = "%d to %d" % (start, start + len(places) - 1) if places else "none"
                if places != listed or unquoted(s.get("Ranking Part", "")) != part:
                    out.append("Search %s has different ranked Places or Ranking Part" % key)
            else:
                out += ["Search %s gives %s, which its Places do not cover" % (key, cite(p)) for p in places if not covered(listed, p)]
                if research and set(listed) - set(places):
                    out.append("Search %s lists places outside its result" % key)
    return [(ctx["rule"]("Searches"), p) for p in out]


def search_matches(s, ctx):
    """-> the places the Pattern of a Search logged before its record held a Kind matches in, run again over its ground
    by the design script's own reading of a regular expression, `^` and `$` matching where a file's text starts and
    ends, each once in the order found, or the error where Python's re reads no regular expression in it; run once for
    each such Search a report holds."""
    pattern = s.get("Pattern", "")
    pattern = pattern[1:-1] if len(pattern) > 1 and pattern[0] == pattern[-1] == "`" else pattern
    held = ctx.setdefault("matches", {})
    if pattern in held:
        return held[pattern]
    try:
        compiled = re.compile(pattern)
    except re.error as exc:
        held[pattern] = exc
        return exc
    found = []
    for path, text in ctx["ground"]().items():
        place_at = line_places(path, text, ctx["steps"] if path == ctx["design_rel"] else None)
        starts = [0] + [m.end() for m in re.finditer("\n", text)]
        for m in compiled.finditer(text):
            if m.end() == m.start():
                continue
            place = place_at(bisect.bisect_right(starts, m.start()) - 1)
            if place not in found:
                found.append(place)
    held[pattern] = found
    return found


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § Research Assignment
def reads_assessed_problems(rep, ctx):
    """Check the returned assessments and comparisons against the assigned places and goals."""
    assessed = [a for a in rep["records"]["Read Assessments"] if a["_line"] not in ctx["taken_up"]]
    fields = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}
    if ctx["taken_up"] or not assessed and "Assignments" not in fields:
        return []
    reads = place_list(fields.get(OWN_READING, ""))
    assignments, compare_only = {}, {}

    def gives(where, p):
        """-> whether an assigned place gives its goals to a place: one its section or its file covers, a keyed part
        giving by the section or the file holding it as a Search's hit does, or one in a file beneath it, a folder."""
        return covers((where[0], where[1], None), p) or beneath(where, p)

    out = []
    rule = ctx["rule"]("Read Assessments")
    direct = fields.get("Assignments", "")
    if not isinstance(direct, list) and str(direct).strip("`") != "none":
        out.append((rule, "research Reading must give the assigned places and goals"))
    order = [field[0] for field in report_types()["Assignments"]["table"]]
    for item in direct if isinstance(direct, list) else []:
        keys = [key for key, _, _ in item]
        if keys != [key for key in order if key in keys]:
            out.append((rule, "unexpected, repeated or misplaced field in a research assignment"))
            continue
        rec = as_record(item)
        place = place_of(rec.get("Place", ""))
        goals = names_of_text(rec.get("Goals", ""))
        if not place or not goals or place in assignments or len(goals) != len(set(goals)):
            out.append((rule, "invalid or duplicate direct research assignment"))
            continue
        assignments[place] = set(goals)
        only = names_of_text(rec.get("Comparison Only", ""))
        if len(only) != len(set(only)) or not set(only) <= set(goals):
            out.append((rule, "comparison goals must belong to their assignment at " + cite(place)))
        compare_only[place] = set(only)
    plan = read_plan(ctx["design_text"])
    named_goals = set(plan["goals"])
    prior = research_indexes(ctx["design_path"], ctx["entries"], binding(ctx["entries"], ctx["design_path"]))
    first_sweep = not prior and not major_starts(ctx["entries"])
    scope = fields.get("Research Scope")
    if scope and scope not in ("initial sweep", "focused research"):
        out.append((rule, "Research Scope must identify the initial sweep or focused research"))
    if first_sweep and scope == "focused research":
        out.append((rule, "Research Scope must identify the first sweep as initial sweep"))
    initial = first_sweep or scope == "initial sweep"
    for p, goals in assignments.items():
        if initial and goals != named_goals:
            out.append((rule, "the initial assignment for %s must cover every agreed goal" % cite(p)))
    matches = {}
    for search in rep["records"]["Searches"]:
        goals = set(names_of_text(search.get("Goals", ""))) - {"none"}
        if initial and goals:
            goals = named_goals
        for p in place_list(search.get("Places", "")):
            matches.setdefault(p, set()).update(goals)
    areas = {}
    searches = {s.get("Search"): s for s in rep["records"]["Searches"]}
    # the reading the take-up keeps its evidence from, so an Area passing here is one the take-up writes a fingerprint of
    kept = kept_changes(ctx["root"], ctx["design_text"])
    for a in assessed:
        p = place_of(a.get("Area", ""))
        for verdict in assessment_verdicts(a):
            try:
                context, _ = answer_inputs(verdict, searches)
                for place in context:
                    if not evidence_fingerprint(ctx["root"], place, ()):
                        out.append((rule, "cannot verify Context " + cite(place)))
            except ValueError as exc:
                out.append((rule, "%s for %s: %s" % (a.get("Area"), verdict.get("Goal"), exc)))
        if p:
            if p[2]:
                out.append((rule, "a Read Assessment Area must be a file or section: " + cite(p)))
            elif not evidence_fingerprint(ctx["root"], p, kept):
                out.append((rule, "a Read Assessment Area must hold text the take-up can keep as evidence, and this one "
                                  "holds none: it is a folder, or no file or section of that name can be read as text "
                                  "in the files the take-up reads: " + cite(p)))
            goals = [v.get("Goal", "") for v in assessment_verdicts(a)]
            if p in areas or len(set(goals)) != len(goals):
                out.append((rule, "duplicate verdict for %s" % cite(p)))
            areas[p] = set(goals)
            assigned = set().union(*(gs for where, gs in assignments.items() if gives(where, p)))
            for hit, search_goals in matches.items():
                if covers((hit[0], hit[1], None), p):
                    assigned.update(search_goals)
            for g in sorted(set(goals) - assigned):
                out.append((rule, "%s has an unassigned verdict for %s" % (cite(p), g)))
    comparisons = set()
    for row in rep["records"][COMPARISONS]:
        p, goal = place_of(row.get("Area", "")), row.get("Goal")
        if goal not in assignments.get(p, ()) or goal not in named_goals:
            out.append((rule, "unassigned change comparison " + str(row.get("Comparison"))))
        else:
            comparisons.add((p, goal))
    for p in reads:
        if p[0] == ctx["design_rel"]:
            continue
        if not covered(areas, p) and not any(area == p for area, _ in comparisons):
            out.append((rule, "%s, a place its Reads hold, lies within no Read Assessment's Area or assigned comparison" % cite(p)))
        if (p not in assignments and p not in matches and not any(covers(p, hit) for hit in matches)
                and not any(gives(where, p) for where in assignments)):
            out.append((rule, "%s has no assigned goals" % cite(p)))
    for p, assigned in assignments.items():
        if p[0] == ctx["design_rel"]:
            continue
        # a folder, or a place no text can be read at, owes no verdict of its own: left_unread tells of it
        readable = bool(evidence_fingerprint(ctx["root"], (p[0], p[1], None), kept))
        for goal in sorted(assigned):
            if goal in compare_only[p]:
                if initial or (p, goal) not in comparisons:
                    out.append((rule, "%s lacks an eligible focused comparison for %s" % (cite(p), goal)))
            elif not any(covers(area, p) and goal in goals for area, goals in areas.items()) and readable:
                out.append((rule, "%s lacks a verdict for %s" % (cite(p), goal)))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]
def anchor_problems(rep, ctx):
    """-> [(rule, message)]: a Finding whose Verdict is a mark naming in its Affected Goals, Affected Frame Outcomes and
    Affected Step Objectives no part of the design and citing in its Broken Rules no rule it breaks, or naming a goal, a
    Frame Outcome or step Objective that its reviewed design and permitted goal evidence cannot identify. A cold agent's Finding is read against
    the design as its report is handed back and as it is taken up, and by no check after, where ctx["taken_up"] gives
    its line: a part of the design the builder removes while settling leaves the taken-up Finding naming it standing."""
    plan, out = read_plan(ctx["design_text"]), []
    rule = "specs/methodology/working-files/checks-report/finding.md § Finding"
    for f in rep["records"]["Findings"]:
        if f.get("Verdict") not in MARKS or f["_line"] in ctx["taken_up"]:
            continue
        where = "line %d, Finding %s" % (f["_line"] + 1, f.get("Finding", ""))
        named = {key: [n for n in names_of_text(f.get(key, "")) if n != "none"] for key in ANCHORS}
        if not any(named.values()) and not place_list(f.get(BROKEN_RULES, "")):
            verdict = f.get("Verdict", "")
            out.append((rule, "%s, marked %s %s, names no goal, Frame Outcome or step Objective it bears on and cites no rule "
                              "it breaks" % (where, "an" if verdict[:1] in ("a", "e", "i", "o", "u") else "a", verdict)))
        # The earlier reviewed names can survive only in the reviewer's account.
        comparison = rep["title"].get(GOAL_COMPARISON, ("",))[0]
        recorded = {j.get("Goal") for j in rep["records"][GOAL_JUDGMENTS]
                    if f.get("Finding") in (j.get("Outcome Only"), j.get("Genuine Change"))}
        outcomes = plan["outcomes"]
        if rep["title"].get(FRAME_COMPARISON, ("",))[0] == REVIEWER_ACCOUNT:
            evidence = frame_finding_places(f)
            judgments = rep["records"][FRAME_JUDGMENTS]
            reviewed_names = {j.get("Part") for j in judgments}
            # A current name alone cannot identify a historical outcome. A removed name
            # is anchored by the failed judgment and this finding's keyed outcome evidence.
            outcomes = reviewed_names.intersection(outcomes)
            outcomes.update(j["Part"] for j in judgments
                            if j.get("Direction") == f.get("Finding") and j.get("Part")
                            and (ctx["design_rel"], "The Design Frame § " + OUTCOMES,
                                 "Name: " + j["Part"]) in evidence)
        for key, kind in ANCHORS.items():
            historical = recorded if key == "Affected Goals" and (comparison == REVIEWER_ACCOUNT or ctx.get("logged")) else set()
            for n in named[key]:
                if kind == "outcomes":
                    identified = n in outcomes
                else:
                    identified = resolve_report_name(plan, kind[:-1], n, report_version(rep))
                    if not identified and n in historical:
                        identified = not any(n == spelling for (_, k, _), events in plan["name_history"].items()
                                             if k == kind[:-1] for _, spelling in events)
                if not identified:
                    out.append((rule, "%s's %s names %s, which the design %s does not hold" % (where, key, n, ctx["design"])))
    return out


def log_entries(text):
    """-> each entry of a design's log as (kind, count, {field: value}), in the order the entries stand."""
    out = []
    for record in records(section(text, LOG)) or []:
        f = {k: v.strip() for k, v in record}
        m = re.fullmatch(r"([a-z-]+?)-(\d+)", f.get("Entry", ""))
        if m:
            out.append((m.group(1), int(m.group(2)), f))
    return out


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def over_applied(entries):
    """Whether an entry appended after these lies over applied work: after the design's last apply entry, with no
    entered entry after that."""
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    return bool(applies) and not any(e[0] == "entered" for e in entries[applies[-1] + 1:])


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record
def phase_start(entries, applied):
    """Return the first entry index in the requested review phase."""
    restart = max((i + 1 for i, e in enumerate(entries)
                   if (starts_major(e) and not e[2].get("Design Version", "").startswith("0."))
                   or (e[0] == "entered" and e[2].get("Reason") in SENT_BACK)), default=0)
    facts = {"The review": "a post-apply review" if applied else "an adversarial review", "Restarted?": bool(restart)}
    table = draft_decision_table("A Phase's Record", OVER_APPLIED_HOME, level=3)
    start = constructs.evaluate(*table, ["The phase starts"], facts)["The phase starts"]
    if start == "at the log's start":
        return 0
    if start == "after the last restarting entry":
        return restart
    return max(i for i, e in enumerate(entries) if e[0] == "apply") + 1


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def phase_record(design, entries, applied, root):
    """-> [(path, report)] for each report of the phase's record: every report binding the design whose entry stands in
    the phase, whatever check it is of, each of the current major version and none cut short; no steer unbinds one."""
    kinds = log_type()[2]
    start, held = max(phase_start(entries, applied), major_start(entries)), set(binding(entries, design))
    return [(rel_to(report_file(design, k, n), root), load_report(design, k, n))
            for i, (k, n, _) in enumerate(entries) if i >= start and i in held and report_fields(kinds.get(k, ()))]


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record
# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
def carried_reports(entries, design=None):
    """-> [(kind, n)] for each check's entry over an apply the design was sent back from whose report binds the design
    still, one whose apply no later apply under a post-apply review has replaced."""
    return [(entries[i][0], entries[i][1]) for i in binding(entries, design)
            if entries[i][0] in REVIEWS + (JUDGMENT,) + AUDITS and apply_under(entries, i) is not None
            and any(e[0] == "entered" for e in entries[i + 1:])]


def load_report(design, kind, n):
    path = report_file(design, kind, n)
    return read_report(read(path)) if path.is_file() else read_report("")


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
def named_reports(design, entries, root):
    """-> {path: report} for each report a check's entry of the design's current major version names, the reports whose
    records a key a report refers to must name."""
    kinds = log_type()[2]
    return {rel_to(report_file(design, k, n), root): load_report(design, k, n)
            for k, n, _ in (entries[i] for i in of_current_major(entries)) if report_fields(kinds.get(k, ()))}


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record § A Self-Review That Follows a Round's Change
def follows_a_rounds_change(design, entries, applied):
    """Whether the next self-review follows a change in this phase."""
    phase = entries[phase_start(entries, applied):]
    last = max((i for i, e in enumerate(phase) if e[0] == REVIEWS[int(applied)]), default=None)
    causes = [] if last is None else load_report(design, *phase[last][:2])["records"]["Causes"]
    facts = {"Latest review proposed a change?": any(c.get("Proposed Change") for c in causes),
             "Intervening self-review?": last is not None and any(e[0] == "self-review" for e in phase[last + 1:])}
    table = draft_decision_table("A Self-Review That Follows a Round's Change", OVER_APPLIED_HOME, level=4)
    return constructs.evaluate(*table, ["Follows the change?"], facts)["Follows the change?"] == "true"


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def rounds_since_the_last_reading(design, entries, root):
    """-> [(path, report)] of each review round since the last self-review of the design's major version, in any phase, a
    fix carried across a send-back among them, whose changes the next self-review is the first to cover."""
    last = max((i for i, e in enumerate(entries) if e[0] == "self-review" or starts_major(e)), default=-1)
    return [(rel_to(report_file(design, k, n), root), load_report(design, k, n))
            for k, n, _ in entries[last + 1:] if k in REVIEWS]


RoundJudgments = collections.namedtuple("RoundJudgments", "reports settlements problems")


def recorded_judgments(entry):
    """The keys recorded on one review entry, empty also for an entry in the earlier form."""
    value = entry.get(SETTLED_JUDGMENTS, "none")
    return [] if value == "none" else [key.strip() for key in value.split(";")]


JUDGMENT_KEY = re.compile(JUDGMENT + r"-[1-9][0-9]*")


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
def judgment_key_problems(keys):
    """Validate canonical positive judgment numbers without converting unbounded input to integers."""
    problems, seen, previous = [], set(), ""
    for key in keys:
        if not JUDGMENT_KEY.fullmatch(key) or key in seen:
            problems.append(f"invalid or repeated judgment reference: {key!r}")
            continue
        if (len(key), key) < (len(previous), previous):
            problems.append(f"judgment reference {key} follows {previous} out of numeric order")
        seen.add(key)
        previous = key
    return problems


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
def round_judgments(design, entries, recorded=None):
    """Select once at settlement; on recheck resolve only the round's recorded keys. Keep the exact report
    bytes whose Settlements were read so the stamp and the log writer can use the same evidence."""
    used = {f"{JUDGMENT}-{n}" for kind, n, _ in entries if kind == JUDGMENT}
    used.update(key for kind, _, fields in entries if kind in REVIEWS for key in recorded_judgments(fields))
    folder = report_file(design, JUDGMENT, 1).parent
    if recorded is None:
        keys = {f"{JUDGMENT}-{p.stem}" for p in folder.glob("*.md") if re.fullmatch(r"[1-9][0-9]*", p.stem)}
        keys = sorted(keys - used, key=lambda k: (len(k), k))
    else:
        keys = recorded_judgments(recorded)
    reports, settlements = {}, []
    problems = judgment_key_problems(keys) if recorded is not None else []
    for key in dict.fromkeys(keys):
        if not JUDGMENT_KEY.fullmatch(key):
            continue
        if key in used:
            problems.append(f"already settled judgment reference: {key}")
            continue
        path = folder / (key[len(JUDGMENT) + 1:] + ".md")
        try:
            data = path.read_bytes()
            rep = read_report(data.decode("utf-8"))
        except (OSError, UnicodeError) as exc:
            problems.append(f"cannot read judgment reference {key}: {exc}")
            continue
        if research_report(rep):
            if recorded is not None:
                problems.append(f"judgment reference {key} names research settled on its own")
            continue
        title = rep["title"]
        if title.get("Design", ("",))[0] != design.stem or title.get("Entry", ("",))[0] != key:
            problems.append(f"judgment reference {key} does not identify this design and judgment")
            continue
        reports[path] = data
        settlements.extend(rep["settlements"])
    return RoundJudgments(reports, settlements, problems)


def constructs_in(path, text, lines1=None):
    """-> [(place, construct, its paths)] for each Decision Table and State Machine a file states, or, given 1-based
    lines, each standing in a section those lines change."""
    secs, out = sections(text), []
    for _, name, fields, tables, lineage in constructs.declarations(strip_fences(text), secs):
        if name not in TRACED_CONSTRUCTS or lineage not in secs:
            continue
        h, end = secs[lineage]
        if lines1 is None or any(h <= n - 1 < end for n in lines1):
            out.append(((path, lineage, None), name, constructs.paths(name, fields, tables)))
    return out


def traced_constructs(ctx, reads=None):
    """-> [(the places naming it, construct, its paths)] for each Decision Table and State Machine a self-review's phase
    records a Trace of, as the canon has the design script check them: before the apply, each
    standing in a section a step's What names, in the files as they stand, its Trace holding the mechanism test's
    Outcome and no paths; over applied work, each a section the diff changed holds, its paths traced; for a self-review
    proving the fixes, given its Reads, only those its Reads cover, its Reads holding the reach of those fixes."""
    text_of = spec_texts(ctx["root"])
    if ctx["applied"]:
        found = [([place], name, paths) for path, lines in sorted(ctx["changes"].items()) if path in text_of
                 for place, name, paths in constructs_in(path, text_of[path], lines)]
        return [f for f in found if reads is None or covered(reads, f[0][0])]
    out, seen = [], set()
    for step in read_plan(review_text(ctx["design_text"]))["steps"]:
        if "What" not in step["fields"]:
            continue
        for path, lineage, _ in named_places(str(record_types.value_of(step["fields"]["What"]))):
            if path not in text_of:
                continue
            for place, name, _ in constructs_in(path, text_of[path]):
                if place_key(place) not in seen and (lineage is None or place[1] == lineage
                                                     or place[1].startswith(lineage + " § ")):
                    seen.add(place_key(place))
                    out.append(([place], name, []))
    return out


def path_name(text):
    return re.sub(r"\s*,\s*", ", ", re.sub(r"\s+", " ", text.replace("`", ""))).strip()


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def required_checks(ctx, reads=None):
    """-> [(Builder Check kind, the places its Places Checked must cover)] for each Builder Check required of a
    self-review. Each step requires its own check keyed by the capture and step name, so a repeated entry
    reference alone cannot establish coverage. A report holding the construct choice, which none
    requires, is read for the mechanisms it identifies. Beside those every self-review owes, the list holds:
    - a problem re-evaluation, for each place the design's Problem names, in the first self-review of a major version;
    - a carried finding, after a send-back and before the plan's next approval, for each Finding a binding report over
      the apply gives Lies In the design plan or a Carried By;
    - a user edit, for the places of each `user-edit` entry since the last self-review;
    - a question check, for each question a Miss of the phase names;
    - a worked case, for each change and each implementation flaw of each round since the last self-review;
    - a diagnosis answered, for each Root Cause and Flaw still due until a complete independent reading of the steps;
    - a step at frame change, for every step in each inventory since the last reading;
    - a differential test, over applied work, of each script the changes cover, or, for a pass proving fixes, each its
      Reads cover."""
    entries, out = ctx["entries"], [(k, []) for k in EVERY_SELF_REVIEW]
    own = next((i for i, (k, m, _) in enumerate(entries) if "%s-%d" % (k, m) == ctx["entry"]), len(entries))
    if not any(e[0] == "self-review" for e in entries[major_start(entries[:own]):own]):
        out.append((PROBLEM_RE_EVALUATION, list(dict.fromkeys(named_places(section(ctx["design_text"], "The Problem") or "")))))
    back = max((i for i, e in enumerate(entries) if e[0] == "entered" and e[2].get("Reason") in SENT_BACK), default=-1)
    if back > max((i for i, e in enumerate(entries) if e[0] == "apply"), default=-1) \
            and not any(e[0] == "plan-approval" for e in entries[back + 1:]):
        carried = [(rel_to(report_file(ctx["design_path"], k, n), ctx["root"]), "Findings", "Finding: " + f)
                   for k, n in carried_reports(entries, ctx["design_path"])
                   for s in load_report(ctx["design_path"], k, n)["settlements"]
                   if (s.get("Lies In") == "the design plan" or s.get("Carried By", "").strip() not in ("", "none"))
                   and s.get("Verdict") in MARKS for f in settled_findings(s)]
        out += [(CARRIED, carried)] if carried else []
    last = max((i for i, e in enumerate(entries) if e[0] == "self-review"), default=-1)
    # an edit's place read as a Spec of Record address, a part a keyed instance holds among them
    out += [(USER_EDIT, [p for p in (place_of(reading.code_span(" § ".join(x for x in ps if x))) for ps in places(f.get("Places", ""))) if p])
            for k, _, f in entries[last + 1:] if k == "user-edit"]
    # one item for each question a Miss of the phase names, in every self-review
    asked = [(p, "Causes", "Cause: " + c.get("Cause", "")) for p, r in ctx["record"] for c in r["records"]["Causes"]
             for m in c.get("Misses") or [] if isinstance(m, dict) and m.get("Kind") == "question not asked"]
    out += [(MISS_QUESTION, asked)] if asked else []
    worked = []
    for path, rep in ctx["rounds"]:
        worked += [(path, "Causes", "Cause: " + c.get("Cause", "")) for c in rep["records"]["Causes"] if c.get("Proposed Change")]
        worked += [(path, "Findings", "Finding: " + k) for k, w in last_words(rep).items() if w == "implementation flaw"]
    out += [(WORKED_CASE, list(dict.fromkeys(worked)))] if worked else []
    # A proposal alone cannot discharge the cases owed by the steps.
    for kind, _, fields in entries[last + 1:own]:
        if kind == "frame-change":
            steps = inventory_steps(fields)
            if steps:
                event = (rel_to(ctx["design_path"], ctx["root"]), "Design Log Entries", "Entry: " + fields["Entry"])
                out.append(("step at frame change", [event]))

    def completed(entry):
        rep = load_report(ctx["design_path"], entry[0], entry[1])
        return STOPPED_AT not in rep["title"] and report_ending(rep) == OWN_SETTLING

    for diagnosis in diagnoses_due(entries, own, completed):
        path = diagnosis_file(ctx["design_path"], {"Diagnosis": diagnosis})
        if path is None:
            raise ValueError("cannot verify answers to missing diagnosis " + diagnosis)
        _, flaws, causes, _, _ = read_diagnosis(read(path))
        rel = rel_to(path, ctx["root"])
        answered = [(rel, "Root Causes", "Root Cause: " + c.get("Root Cause", "")) for c in causes] + \
                   [(rel, "Flaws", "Flaw: " + f.get("Flaw", "").strip("`")) for f in flaws]
        out += [(DIAGNOSIS_ANSWERED, answered)] if answered else []
    if ctx["applied"]:
        tree = scope_tree(ctx["root"])
        # the code the specs govern is no script, its tests checking it
        scripts = [(p, None, None) for p in sorted(ctx["changes"]) if p.endswith(SCRIPTS) and not is_working_file(p)
                   and not p.startswith(TEST_FOLDER + "/") and CODE not in tree.scopes_of(p)
                   and (reads is None or any(r[0] == p for r in reads))]
        out += [(DIFFERENTIAL, scripts)] if scripts else []
    return out


TRACE_HEADER = "Trace obligations: "


def trace_output(ctx, selected):
    """The first line of this self-review's Script Output, covered by its stamp."""
    required = [{"place": cite(places[-1])[1:-1], "kind": kind, "paths": paths}
                for places, kind, paths in selected]
    evidence = {"review": ctx["entry"], "basis": "applied" if ctx["applied"] else "before apply", "required": required}
    if ctx["applied"] and not ctx["trace_baseline"]:
        evidence["complete"] = False
    return TRACE_HEADER + json.dumps(evidence, ensure_ascii=False) + "\n"


def earlier_trace_requirements(rep, ctx):
    """-> [([place], construct, [])]: each mechanism a construct-choice Builder Check over applied work establishes, by the
    Construct it names at each section it names. One naming none, or logged before the field, establishes nothing."""
    if not ctx["applied"]:
        return []
    selected = {}
    for check in rep["records"]["Builder Checks"]:
        if check.get("Kind") != CONSTRUCT_CHOICE:
            continue
        raw = str(check.get("Places Checked", "")).splitlines()
        places = [place_of(line) for line in raw]
        if not places or any(not p or not p[1] or p[2] for p in places) or len(set(places)) != len(places):
            continue
        kind = check.get(CONSTRUCT)
        if kind not in TRACED_CONSTRUCTS:
            continue
        for place in places:
            if not ctx.get("proving") or covered(own_reads(rep), place):
                selected[place] = ([place], kind, [])
    return list(selected.values())


def current_trace_requirements(rep, ctx):
    if not ctx["applied"] or ctx["trace_baseline"]:
        return traced_constructs(ctx, own_reads(rep) if ctx.get("proving") else None)
    # Without a diff, the steps' What identifies files but cannot identify changed sections.
    # A contemporaneous construct choice can identify them. Read their current paths.
    texts = spec_texts(ctx["root"])
    scope = declared_design_changes(ctx["design_text"])
    required = []
    for places, kind, _ in earlier_trace_requirements(rep, ctx):
        place = places[0]
        if not any(path == "." or place[0] == path or place[0].startswith(path + "/") for path in scope):
            continue
        paths = next((paths for found, name, paths in constructs_in(place[0], texts.get(place[0], ""))
                      if found == place and name == kind), [])
        required.append((places, kind, paths))
    return required


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
def recorded_trace_requirements(rep, ctx):
    """Read only the leading record in this report's own output, never a quoted command transcript."""
    lines = rep["lines"]
    header = next((n for name, n in rep["parts"] if name == "Script Output"), None)
    pos = header + 1 if header is not None else len(lines)
    while pos < len(lines) and not lines[pos].strip():
        pos += 1
    if (pos + 1 >= len(lines) or not re.fullmatch(r"`{3,}text", lines[pos])
            or not lines[pos + 1].startswith(TRACE_HEADER.rstrip())):
        return earlier_trace_requirements(rep, ctx), []
    problem = (ctx["rule"]("Traces"), "invalid review-time trace obligations in Script Output")
    try:
        data = json.loads(lines[pos + 1][len(TRACE_HEADER):])
    except (ValueError, RecursionError):
        return [], [problem]
    basis = "applied" if ctx["applied"] else "before apply"
    if (not isinstance(data, dict) or data.get("review") != ctx["entry"] or data.get("basis") != basis
            or not isinstance(data.get("complete", True), bool) or not isinstance(data.get("required"), list)):
        return [], [problem]
    selected, errors = [], []
    for item in data["required"]:
        if not isinstance(item, dict):
            errors.append(problem)
            continue
        raw, kind, paths = item.get("place"), item.get("kind"), item.get("paths")
        place = place_of("`" + raw + "`") if isinstance(raw, str) else None
        if (not place or not place[1] or place[2] or kind not in TRACED_CONSTRUCTS
                or not isinstance(paths, list) or not all(isinstance(p, str) and p.strip() for p in paths)
                or (not ctx["applied"] and paths)):
            errors.append(problem)
            continue
        selected.append(([place], kind, paths))
    return selected, errors[:1]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
def trace_problems(rep, ctx):
    """-> [(rule, message)]: a construct a self-review's phase traces with no Trace, or a Trace leaving out a path."""
    out, rule = [], ctx["rule"]
    if ctx.get("logged"):
        selected, out = recorded_trace_requirements(rep, ctx)
    elif "trace_selection" in ctx:
        selected = ctx["trace_selection"]
    else:
        selected = current_trace_requirements(rep, ctx)
    for mechanisms, name, paths in selected:
        traced = [t for t in rep["records"]["Traces"] if set(cited_places(t.get("Mechanism", ""))) & set(mechanisms)]
        if not traced:
            out.append((rule("Traces"), "no Trace of the %s at %s" % (name, cite(mechanisms[-1]))))
            continue
        done = {path_name(p.get("Path", "")) for t in traced for p in t.get("Paths") or [] if isinstance(p, dict)}
        # a row named by all its cells names its condition cells first
        out += [(rule("Traces"), "the Trace of the %s at %s leaves out a path: %s" % (name, cite(mechanisms[-1]), p))
                for p in paths if not any(d == path_name(p) or d.startswith(path_name(p) + ", ") for d in done)]
    return out


def own_reads(rep):
    """-> the places a report's own Reads hold."""
    return place_list(next((record_types.value_of(f) for f in rep["blocks"].get("Reading", []) if f["key"] == OWN_READING), ""))


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def builder_check_problems(rep, ctx):
    """-> [(rule, message)]: a Builder Check required of a self-review missing, or not covering its items."""
    out, rule = [], ctx["rule"]
    try:
        obligations = required_checks(ctx, own_reads(rep) if ctx.get("proving") else None)
        if ctx.get("applied"):
            entries = ctx["entries"]
            own = next((i for i, (_, _, f) in enumerate(entries) if f["Entry"] == ctx["entry"]), len(entries))
            start = next((i for i in reversed(range(own)) if entries[i][0] in ("applied-reading", "apply", "entered")), None)
            if start is not None and entries[start][0] == "applied-reading":
                path = rel_to(ctx["design_path"], ctx["root"])
                choice = activity_data(entries[start][2])["value"]
                accepted = []
                pending, _, _ = applied_history(ctx["root"], path, choice, ctx["design_text"],
                                                through=start + 1, accepted=accepted)
                checks = rep["records"].get("Builder Checks", [])
                issues_after_pass(issues_due(set(pair for _, pairs in accepted for pair in pairs), pending),
                                  applied_answers(path, accepted, checks))
    except ValueError as exc:
        return [(rule("Builder Checks"), str(exc))]
    captures = {f["Entry"]: f for k, _, f in ctx["entries"] if k == "frame-change"}
    for check, items in obligations:
        made = [b for b in rep["records"]["Builder Checks"] if b.get("Kind") == check]
        if not made:
            out.append((rule("Builder Checks"), "no Builder Check of %s, which is required of it" % check))
            continue
        if check == "step at frame change":
            path, _, key = items[0]
            name = key.removeprefix("Entry: ")
            try:
                for step in sorted(missing_step_answers(path, captures[name], made)):
                    out.append((rule("Builder Checks"), "missing answer for " + name + " " + step))
            except (ValueError, KeyError) as exc:
                out.append((rule("Builder Checks"), str(exc)))
            continue
        # an item asked more than once, a Cause naming several questions, takes a check for each time
        for p in dict.fromkeys(items):
            n = sum(1 for b in made if covered(place_list(b.get("Places Checked", "")), p))
            if not n:
                out.append((rule("Builder Checks"), "its Builder Checks of %s leave out %s" % (check, cite(p))))
            elif n < items.count(p):
                out.append((rule("Builder Checks"), "%s names %d questions, and only %d of its Builder Checks of %s name it"
                            % (cite(p), items.count(p), n, check)))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]
def miss_read_problems(rep, ctx):
    """-> [(rule, message)]: a place a Miss of the phase names that the Reads of a self-review following a round's
    change leave out."""
    if not ctx["follows_change"]:
        return []
    reads = own_reads(rep)
    missed = [place_of(m.get("Place", "")) for _, r in ctx["record"] for c in r["records"]["Causes"]
              for m in c.get("Misses") or [] if isinstance(m, dict)]
    return [(ctx["rule"]("Reading"), "its Reads leave out %s, a place a Miss of the phase names" % cite(p))
            for p in sorted(set(p for p in missed if p), key=place_key) if not covered(reads, p)]


def settlement_block(rep):
    return {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Settlement", [])}


# @canon-spec specs/methodology/working-files/checks-report/check-ending.md § Ending Statement Owed
def owes_ending(kind):
    """Whether the report of a check of this kind states how its check ended: a review's round, a research share or a
    handed-off judgment, and the audit's triage, but not the builder's own pass or self-review."""
    return kind in REVIEWS + (JUDGMENT,) + AUDITS


# @canon-spec specs/methodology/working-files/checks-report/check-ending.md § Check Ending
def report_ending(rep):
    """-> the ending a report's Settlement states, `its own settling`, `decided` or `cut short`; None where it states
    none, or one out of the field's form."""
    value = str(settlement_block(rep).get("Ending", "") or "").replace("`", "").strip()
    if value == OWN_SETTLING:
        return OWN_SETTLING
    for ending in (DECIDED, CUT_SHORT):
        if value.startswith(ending + ",") and value[len(ending) + 1:].strip():
            return ending
    return None


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]
def earlier_report_problems(rep, ctx):
    """-> [(rule, message)]: a report of the phase's record a round's Earlier Reports leave out."""
    earlier = place_list(settlement_block(rep).get("Earlier Reports", ""))
    return [(ctx["rule"]("Settlement"), "its Earlier Reports leave out `%s`, a report of the phase's record" % p)
            for p, _ in ctx["record"] if not covered(earlier, (p, None, None))]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]
def settling_read_problems(rep, ctx):
    """-> [(rule, message)]: a place the Evidence of a marked Finding names that a round's Settling Reads leave out and
    no Area covers of a Read Assessment taking effect in a handed-off judgment's report the design's log names. A folder the
    Evidence names is covered by its files alone: each file beneath it that no Settling Read and no such Area lies in
    is reported, whether or not the folder's own name is listed. A file there that cannot be read as text is owed
    nothing: no Area may judge it and no Settling Read may name it."""
    reads = place_list(settlement_block(rep).get("Settling Reads", "")) + ctx["assessed"]()
    evidence = {p for f in rep["records"]["Findings"] if f.get("Verdict") in MARKS for ev in f.get("Evidence") or []
                if isinstance(ev, dict) for p in place_list(ev.get("Places", ""))}
    out = []
    kept = None
    for p in sorted(evidence, key=place_key):
        if p[1] is None and p[2] is None and (Path(ctx["root"]) / p[0]).is_dir():
            # the reading the hand-back tells a folder's unreadable files by, read once
            kept = kept_changes(ctx["root"], ctx["design_text"]) if kept is None else kept
            out += [(ctx["rule"]("Settlement"), "its Settling Reads leave out `%s`, a file beneath %s, a folder the Evidence of a marked "
                                                "Finding names, and no Read Assessment taking effect in a logged handed-off judgment's report covers it" % (f, cite(p)))
                    for f in folder_files(ctx["root"], p[0])
                    if not any(a[0] == f for a in reads) and text_at(ctx["root"], f, kept) is not None]
        elif not covered(reads, p):
            out.append((ctx["rule"]("Settlement"), "its Settling Reads leave out %s, a place the Evidence of a marked Finding names, "
                                                   "and no Read Assessment taking effect in a logged handed-off judgment's report covers it" % cite(p)))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
def tactical_fix_problems(rep, ctx):
    """-> [(rule, message)]: a tactical fix naming a Search by meaning, or one of files its defect cannot stand in: over
    applied work a Search of the operative files narrowed to no path, and before it a Search of the working files with
    the design document among its paths. Over applied work whose steps name a fixture file, a tactical fix with no
    Search of the current fixture files asking the same beside it is reported too. A place either Search found that the
    fix's Places leave out is reported. A Search logged before its record held a Kind is held to its Places alone."""
    out, searches = [], {s.get("Search"): s for s in rep["records"]["Searches"]}
    for c in rep["records"]["Causes"]:
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict) and change.get("Kind") == "tactical fix" and change.get("Search") in searches:
                s, where, also = searches[change["Search"]], "Cause %s's tactical fix" % c.get("Cause"), []
                if not logged_form(s):
                    target, _, narrowed = search_target(s)
                    if unquoted(s.get("Kind", "")) == MEANING:
                        out.append((ctx["rule"]("Causes"), "%s names Search %s, a search by meaning, which gives a part of a ranking and "
                                                           "never every place its defect stands in" % (where, s.get("Search"))))
                    elif ctx["applied"] and (target != CURRENT_FILES or narrowed):
                        out.append((ctx["rule"]("Causes"), "%s names Search %s, which over applied work is to name %s and be narrowed "
                                                           "to no path, so it reads every operative file" % (where, s.get("Search"), CURRENT_FILES)))
                    elif ctx["applied"] and holds_fixture_file(step_places(ctx["design_text"])):
                        # the Search of the fixture files standing beside it: one asking the same of them, narrowed to no path
                        beside = [b for b in searches.values() if not logged_form(b) and search_target(b)[0] == CURRENT_FIXTURES and not search_target(b)[2]
                                  and unquoted(b.get("Kind", "")) == unquoted(s.get("Kind", "")) and unquoted(b.get("Query", "")) == unquoted(s.get("Query", ""))]
                        if not beside:
                            out.append((ctx["rule"]("Causes"), "%s names Search %s of the operative files with no Search of %s asking the same "
                                                               "beside it, though a step's What names a fixture file or a directory holding one" % (where, s.get("Search"), CURRENT_FIXTURES)))
                        also += [p for b in beside for p in place_list(b.get("Places", ""))]
                    elif not ctx["applied"] and (target != WORKING_FILES_TARGET or ctx["design_rel"] not in narrowed):
                        out.append((ctx["rule"]("Causes"), "%s names Search %s, which before the apply is to name %s with the design "
                                                           "document among the paths it is narrowed to" % (where, s.get("Search"), WORKING_FILES_TARGET)))
                wrote = change_places(change)
                out += [(ctx["rule"]("Causes"), "%s leaves out %s, a place its Search found" % (where, cite(p)))
                        for p in place_list(s.get("Places", "")) + also if not covered(wrote, p)]
    return out


# @canon-spec specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def delivery_problems(rep, plan):
    """-> each goal, step Objective and Frame Outcome of the plan an applied self-review's report leaves without a
    Delivery Record naming a place, and each record naming none of them."""
    owed = {**{g: "goal" for g in plan["goals"]}, **{o: "step Objective" for o in plan["objectives"]},
            **{f: "Frame Outcome" for f in plan["outcomes"]}}
    held = {r.get("Delivers"): r for r in rep["records"].get("Delivery Records", [])}
    problems = ["%s %s has no Delivery Record naming a place" % (kind, name) for name, kind in owed.items()
                if not names_of_text(held.get(name, {}).get("Places"))]
    return problems + ["Delivery Record %s names no goal, step Objective or Frame Outcome" % name
                       for name in held if name not in owed]


def cover_problems(rep, ctx):
    """-> [(rule, message)]: what a self-review's records or a round's settlement leave uncovered of what the canon
    has the design script check of them, by the unit of each record."""
    if ctx["kind"] not in REVIEWS + ("self-review",):
        return []
    units = ((trace_problems, builder_check_problems, miss_read_problems) if ctx["kind"] == "self-review"
             else (earlier_report_problems, settling_read_problems, tactical_fix_problems))
    problems = [p for unit in units for p in unit(rep, ctx)]
    if ctx["kind"] == "self-review" and ctx["applied"] and not ctx.get("logged"):
        changed = {p for p in design_changes(ctx["root"], ctx["design_text"]) if not is_working_file(p)}
        if ctx["proving"]:
            changed = {path for path, _, _ in own_reads(rep) if not is_working_file(path)}
        problems.extend((ctx["rule"]("Check Evidence Records"), gap)
                        for gap in assigned_evidence(ctx["root"], ctx["root"] / ctx["report_rel"], rep["text"], changed))
        if not ctx["proving"]:
            problems.extend((ctx["rule"]("Delivery Records"), gap)
                            for gap in delivery_problems(rep, read_plan(ctx["design_text"])))
    return problems


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def steer_cut(design_text, kind, n, read_at=None):
    """Whether a set of steers ended a round, read from the version and the log's order together -> True, False, or None
    where the log cannot tell: a set whose highest Changes holds the goals or a part of the frame, its steer entry
    standing before the round's entry, or before the entry the round is to be appended as, and its version past
    read_at, the version the round's report read. A Steering Decision recorded and named by no steer entry ends
    nothing. A round whose report holds no version read, one written before the field, is read as its entry stamps it,
    a steer entry standing right after it, past the judgments settled with it, leaving it undecided."""
    full, changes = log_entries(design_text), steer_changes(design_text)
    own = next((i for i, (k, m, _) in enumerate(full) if k == kind and m == n), None)
    if read_at is None:
        if own is None:
            return None
        after = [k for k, _, _ in full[own + 1:]]
        while after and after[0] == JUDGMENT:
            after.pop(0)
        return None if after and after[0] == "steer" else False
    before = full if own is None else full[:own]
    return any(material(e, changes) and entry_version(e) > read_at for e in before)


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def counted_reports(root, design, entries):
    """-> the reports a line of fixes is read through, whose changes count in a later finding's order: those of the
    checks' entries among these of the design's current major version, whether or not a report still binds."""
    kinds = log_type()[2]
    return {rel_to(report_file(design, entries[i][0], entries[i][1]), root) for i in of_current_major(entries)
            if report_fields(kinds.get(entries[i][0], ()))}


def report_context(root, design, design_text, kind, n, entries, reviewer=False):
    """-> what a report's checks read of its design and its log: its kind and entry, the design's Name and Scope, whether
    it lies over applied work, whether its Traces give their Outcome, the Settlements of the judgments settled with a
    round, a Search's ground, the phase's record, the rounds since the last self-review, whether a self-review follows a
    round's change, the diff's changes over applied work, the rules each part's Holds cites, and the lines of the report
    a check passes over, none until entry_report_problems gives those a taken-up report's cold agent wrote."""
    applied = over_applied(entries)
    start = phase_start(entries, applied)
    approvals = [i for i, e in enumerate(entries) if i >= start and e[0] == "plan-approval"
                 and not any(x[0] == "another-round" for x in entries[i + 1:])]
    kept = [] if applied else kept_changes(root, design_text)
    fields = dict(read_design(design)[1])
    path = report_file(design, kind, n)
    commit = last_commit(root) if applied and kind == "self-review" and not reviewer else None
    rules = {p: ", ".join(r) or FORM_RULE for p, _, _, r in report_parts()}
    # the report's own entry, where the log holds it already, or the entry it is to be appended as, after the rest
    own = next((i for i, (k, m, _) in enumerate(entries) if k == kind and m == n), len(entries))
    stage = launch_stage(entries, f"{kind}-{n}") if kind == REVIEWS[0] else None
    stage = stage or review_stage(design_text)
    if not applied and own == len(entries):
        design_text = review_text(design_text, stage)
    held = []

    def assessed():
        """-> each area assessed in the research that stands for the design, read once: the areas of the verdicts carried
        forward from an earlier major version, then the Area of each verdict the binding research is read with, as
        researched_areas gives them."""
        if not held:
            admitted, _, _ = admitted_research(design, design_text, read_plan(design_text))
            held.append([p for p, _ in admitted] + researched_areas(design, entries, binding(entries, design)))
        return held[0]

    return {"assessed": assessed, "design_path": design, "stage": stage,
            # whether the user ended the round: True of an adversarial round whose phase holds the approval before its
            # entry, and of one a set of steers changing the goals or the frame ended while it ran or was settled; None
            # where a logged round's steer leaves it undecided, the round then held to neither rule of Causes
            "ended": kind == REVIEWS[0] and (any(i < own for i in approvals) or steer_cut(
                design_text, kind, n, report_version(read_report(read(path))) if path.is_file() else None)),
            "root": root, "kind": kind, "entry": "%s-%d" % (kind, n), "design": fields.get("Name", design.stem),
            "design_scope": fields.get(DESIGN_SCOPE, "").strip(), "applied": applied, "reviewer": reviewer, "entries": entries, "design_rel": rel_to(design, root),
            "design_text": design_text, "steps": step_lines(design_text), "report_rel": rel_to(path, root),
            "folder": rel_to(path.parents[1], root) + "/",
            "trace_outcome": kind == "self-review" and not applied and not approvals,
            # a pass: a self-review over the applied work standing after an earlier self-review of the same apply,
            # whatever sent the work to proving the fixes, as is_pass reads it
            "proving": kind == "self-review" and applied and is_pass(entries[start:own]),
            "judgment_settlements": [],
            "ground": search_ground(root, rel_to(design, root), design_text, sorted(step_places(design_text)), kept),
            "kept": bool(kept),
            "record": phase_record(design, entries, applied, root) if not reviewer else [],
            "goals": {dict(r).get("Name", "").strip() for r in records(section(design_text, "Design Goals")) or []},
            "counted": counted_reports(root, design, entries[:own]) | {rel_to(path, root)},
            "rounds": rounds_since_the_last_reading(design, entries, root) if kind == "self-review" else [],
            "follows_change": kind == "self-review" and follows_a_rounds_change(design, entries, applied),
            "changes": work_changes(root, commit)[0] if commit else {},
            "trace_baseline": commit,
            "taken_up": frozenset(),
            "rule": lambda part: rules.get(part, FORM_RULE)}


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
def written_before(rep, kind, fields, standing):
    """-> the parts of today's form a report was written before, each named by the field or the part it lacks. A report
    whose entry the log holds, its entry's fields given, is read under the form it was written with. So is one its
    current stamp says was found whole, where the field came after a stamped report could wait for its entry. This is
    the one place that decides it: a check of a part asks only whether the part is named here."""
    logged = fields is not None
    reading = [f["key"] for f in rep["blocks"].get("Reading", [])]
    lacks = lambda key, records: not any(key in r for r in records)
    unrecorded = logged and SETTLED_JUDGMENTS not in fields
    judged = {GOAL_COMPARISON, FRAME_COMPARISON}.intersection(rep["title"]) or {GOAL_JUDGMENTS, FRAME_JUDGMENTS}.intersection(dict(rep["parts"]))
    rows = ((READ_VERSION, logged and reading and READ_VERSION not in reading),
            ("Ending", logged and "Ending" not in settlement_block(rep)),
            (GOAL_JUDGMENTS, logged and not judged),
            (FRAME_JUDGMENTS, logged and FRAME_COMPARISON not in rep["title"] and FRAME_JUDGMENTS not in dict(rep["parts"])),
            (SETTLED_JUDGMENTS, unrecorded and kind in REVIEWS),
            ("Order", unrecorded and lacks("Order", rep["settlements"])),
            *((key, logged and lacks(key, rep["settlements"])) for key in ("Required By", DEPARTURE_REASON, CONFIRMED_BY, "Sift")),
            (AUDIT_FINDINGS, standing and lacks(AUDIT_FINDINGS, rep["records"]["Findings"])),
            (CONSTRUCT, standing and lacks(CONSTRUCT, rep["records"]["Builder Checks"])))
    return {part for part, holds in rows if holds}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def rows_as_written(plural, rows, spec, earlier, logged):
    """-> [(rows, the type they are read as)] of one kind of record of a report: today's type less each field the report
    was written before, `earlier` as written_before gives it. In a report the log holds, an old label of an Outcome is
    read as the label it became, and a Search written before its record held a Kind is read under the fields it was
    written with."""
    unheld = ()
    if plural == "Settlements":
        unheld = ASSESSED if "Order" in earlier else INDICATORS if "Required By" in earlier else ()
    elif plural == GOAL_JUDGMENTS and FRAME_JUDGMENTS in earlier:
        unheld = ("Reason",)
    spec = dict(spec, required=[f for f in spec["required"] if f not in unheld])
    if not logged:
        return [(rows, spec)]
    if plural in ("Causes", "Traces"):
        rows = [[(k, "cover the mechanism" if k == "Outcome" and v == "name the mechanism" else v, line)
                 for k, v, line in r] for r in rows]
    if plural == "Searches":
        old = [r for r in rows if logged_form({k: v for k, v, _ in r})]
        was = dict(spec, fields=list(LOGGED_SEARCH_FIELDS), required=list(LOGGED_SEARCH_FIELDS[:4]), values={}, defaults={})
        return [(old, was), ([r for r in rows if r not in old], spec)]
    return [(rows, spec)]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def entry_report_problems(root, design, design_text, kind, n, report_text=None, judgments=None, script_output=None):
    """-> ([(rule, message)] refusing a check's entry, the report read): the report held to its form and its layout,
    each value holding places in its form, each Finding settled once, each key naming a record, each Search's matches
    covered, each place its Reads hold assessed where it holds Read Assessments, each marked Finding anchored in the
    design, and its records covering what its check had to cover. A report the builder writes alone is held so in
    every part. One a cold agent wrote was held so in that agent's parts as it was handed back and as it was taken up,
    by handed_back_problems, and is held here in the builder's parts alone: each check passes over the lines cold_lines
    gives, so nothing the design or the files have come to hold since the take-up refuses a part the cold agent wrote,
    which cold_parts_problems holds to its fingerprint as the entry is appended. A report whose entry the log holds
    already is read against the log as it stood before that entry, and under the form it was written with, as
    written_before decides it; report_text, where given, is read in place of the file."""
    full = log_entries(design_text)
    own = next((i for i, (k, m, _) in enumerate(full) if k == kind and m == n), None)
    entries = full[:len(full) if own is None else own]
    path = report_file(design, kind, n)
    raw_report = read(path) if report_text is None else report_text
    rep = read_report(raw_report)
    ctx = report_context(root, design, design_text, kind, n, entries)
    if kind in REVIEWS:
        if judgments is None:
            judgments = round_judgments(design, entries, full[own][2] if own is not None else None)
        ctx["judgment_settlements"] = judgments.settlements
    ctx["logged"] = own is not None
    # a report the log holds, or one its current stamp says was found whole, is read under the form it was written with
    ctx["standing"] = own is not None or (report_text is None and report_stamp(raw_report) is not None
                                          and not stamp_problems(root, design_text, kind, entries, path, judgments))
    if script_output is not None:
        selected = current_trace_requirements(rep, ctx)
        ctx["trace_selection"] = selected
        raw_report = with_script_output(raw_report, trace_output(ctx, selected) + script_output)
        rep = read_report(raw_report)
        rep["checked_text"] = raw_report
    taken_up = ctx["taken_up"] = cold_lines(rep, kind)
    earlier = ctx["written_before"] = written_before(rep, kind, full[own][2] if own is not None else None, ctx["standing"])
    if own is not None:
        # a logged report was settled over the review's and the judgments' reports of its phase alone
        settled_over = tuple(report_file(design, k, 1).parent for k in (REVIEWS[int(ctx["applied"])], JUDGMENT))
        ctx["record"] = [(p, r) for p, r in ctx["record"] if (Path(root) / p).parent in settled_over]
    problems = form_problems(rep, ctx, report_types(), report_parts())
    if judgments is not None:
        problems.extend((RECORDED_JUDGMENTS_RULE if own is not None else LOG_RULE, msg) for msg in judgments.problems)
    if rep["in_form"]:
        named = named_reports(design, entries, root)
        problems += layout_problems(rep, root, taken_up) + places_problems(rep, report_types(), taken_up)
        if report_ending(rep) != CUT_SHORT:
            problems += [(PLACES_RULE, p) for p in unresolved_places(root, design_text, report_places(rep, taken_up), search_commits(rep))]
        problems += settled_problems(rep, ctx) + audit_carried_problems(rep, ctx) + key_problems(rep, ctx, named) + search_problems(rep, ctx)
        problems += reads_assessed_problems(rep, ctx) + anchor_problems(rep, ctx) + cover_problems(rep, ctx)
        if "Order" not in earlier:
            problems += order_problems(rep, ctx, named)
        if "Required By" not in earlier:
            problems += justified_problems(rep, ctx) + authority_problems(rep, ctx) + sift_problems(rep, ctx)
        problems += departure_problems(rep, ctx)
        # the checks run only as an entry is appended: a cold agent's parts against their fingerprints, and the
        # coverage of the binding research where the entry is the one it sits at
        if own is None:
            if kind in REVIEWS + (JUDGMENT,):
                problems += cold_parts_problems(rep, kind)
            if coverage_due(design, kind, entries):
                problems += union_coverage_problems(root, design, design_text, entries, ctx)
                problems += goals_searched_problems(root, design, design_text, entries)
    return [(rule, "%s: %s" % (ctx["report_rel"], msg)) for rule, msg in problems], rep


# the script checks of research the design script carries out, by the rules naming them
CAUSE_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]"
RESEARCH_COVERS_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]"
# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict
# the field a Goal Verdict names the cause of assessing an area again in
ASSESSED_AGAIN_FOR = "Assessed Again For"


def earlier_paths(rep):
    """-> the paths of the reports a report's Settlement lists in its Earlier Reports."""
    value = next((record_types.value_of(f) for f in rep["blocks"].get("Settlement", []) if f["key"] == "Earlier Reports"), "")
    return {p[0] for p in place_list(value)}


def research_report(rep):
    return bool(rep["records"].get("Read Assessments") or rep["records"].get(COMPARISONS) or
                any(f["key"] == "Assignments" for f in rep["blocks"].get("Reading", [])))


def research_indexes(design, entries, among):
    """-> the indexes among `among` of the `handed-off-judgment` entries whose reports hold Read Assessments, research."""
    indices = []
    for i in among:
        kind, n, _ = entries[i]
        if kind == JUDGMENT:
            rep = load_report(design, kind, n)
            if research_report(rep):
                indices.append(i)
    return indices


def assessment_verdicts(assessment):
    """Older joint reasons require explicit attribution before they can supply a goal's verdict."""
    verdicts = assessment.get("Verdicts")
    if isinstance(verdicts, list):
        return [v for v in verdicts if isinstance(v, dict)]
    goals = names_of_text(assessment.get("Goals", ""))
    return [dict(assessment, Goal=goals[0])] if len(goals) == 1 else []


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def kept_verdicts(rep):
    """-> [(area, verdict)] of a report's Read Assessments, in its order, each verdict the research is read with. A
    verdict of a report taken up, its Hand-back holding the fingerprints of its parts, that holds a Context or a Search
    Evidence and whose Area the Hand-back holds no evidence of is passed over: no text was kept to tell whether what it
    judged still stands, so it is no effective verdict and its place is still owed one. A report not yet taken up, and
    a verdict written before the take-up kept evidence, are read as they stand."""
    marks = evidence_marks(rep) if fingerprinted(part_texts(rep["text"])) else None
    out = []
    for assessment in rep["records"]["Read Assessments"]:
        area = place_of(assessment.get("Area", ""))
        for verdict in assessment_verdicts(assessment):
            if (marks is not None and area and not marks.get(area)
                    and ("Context" in verdict or "Search Evidence" in verdict)):
                continue
            out.append((area, verdict))
    return out


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def researched_areas(design, entries, among):
    """-> the Area of each verdict the research is read with, of the handed-off judgments' reports among the entries
    given by their indexes, in their order. A verdict kept_verdicts passes over gives no Area, so a place only such a
    verdict judged is not counted as assessed where a round is settled."""
    return [area for k, m, _ in (entries[i] for i in among) if k == JUDGMENT
            for area, _ in kept_verdicts(load_report(design, k, m)) if area]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments
def cause_problems(rep, ctx, design, entries, named):
    """Check first and repeated verdicts against eligible earlier answers. For a comparison or direct loss,
    replay verifies each assignment against its protected source. For ordinary replacements verify the
    timing of a steer or eligible finding against every earlier report the verdict supersedes."""
    if ctx["kind"] != JUDGMENT or not rep["records"]["Read Assessments"]:
        return []
    root, by_area = ctx["root"], {}
    plan = read_plan(ctx["design_text"])
    admitted, _, _ = admitted_research(design, ctx["design_text"], plan)
    for (area, name), (_, source) in admitted.items():
        for i, (k, n, _) in enumerate(entries):
            if k == JUDGMENT and rel_to(report_file(design, k, n), root) in report_set(source):
                identity = resolve_report_name(plan, "goal", name, report_version(rep))
                if identity:
                    by_area.setdefault((place_key(area), identity[0]), []).append(
                        (i, rel_to(report_file(design, k, n), root), load_report(design, k, n)))
    for i in research_indexes(design, entries, binding(entries, design)):
        k, n, _ = entries[i]
        erep = load_report(design, k, n)
        for p, verdict in kept_verdicts(erep):
            if p:
                identity = resolve_report_name(plan, "goal", verdict.get("Goal"), report_version(erep))
                if identity:
                    by_area[place_key(p), identity[0]] = [(i, rel_to(report_file(design, k, n), root), erep)]
    out = []
    findings = research_findings(design, ctx["design_text"], root, entries, named)

    table = draft_decision_table("Of a Report Holding Read Assessments",
                                 "specs/methodology/working-files/checks-report/what-the-design-script-checks.md", level=3)

    def why_not(cause, i, epath, erep):
        steer = re.fullmatch(r"steer-(\d+)", cause)
        later = qualifies = available = False
        if steer:
            j = next((x for x, e in enumerate(entries) if e[0] == "steer" and e[1] == int(steer.group(1))), None)
            if j is None:
                return "names %s, a set's entry the design's log does not hold" % cause
            read_at = report_version(erep) or entry_version(entries[i])
            later = j > i or entry_version(entries[j]) > read_at
            refusal = ("names %s, a set %s could have weighed: its entry stands before that report's, and its version "
                       "is not past the version that report read" % (cause, epath))
        else:
            place = place_of(reading.code_span(cause.strip("`")))
            if not place or place[1] != "Findings" or not (place[2] or "").startswith("Finding: "):
                return "names %s, neither a set's steer entry nor a finding named as a place" % cause
            fpath, key = place[0], place[2][len("Finding: "):]
            qualifies = (fpath, key) in findings
            available = fpath == epath or fpath in earlier_paths(erep)
            refusal = ("names a finding of %s, which %s could have weighed, its Earlier Reports naming it" % (fpath, epath)
                       if qualifies else "names no qualifying finding of a current check or returned round: %s, %s" %
                       (fpath, key))
        facts = {"Steer?": bool(steer), "Later steer?": later,
                 "Qualifying finding?": qualifies, "Already available?": available}
        return None if constructs.evaluate(*table, ["Cause counts?"], facts)["Cause counts?"] == "true" else refusal

    for assessment in rep["records"]["Read Assessments"]:
        area = place_of(assessment.get("Area", ""))
        for verdict in assessment_verdicts(assessment):
            cause = verdict.get(ASSESSED_AGAIN_FOR, "").strip().strip("`")
            if "Answers" in verdict or cause.startswith("loss-"):
                if not modern_research(rep):
                    out.append((CAUSE_RULE, "an assigned answer requires a research assignment"))
                continue
            identity = resolve_report_name(plan, "goal", verdict.get("Goal"), report_version(rep))
            earlier = by_area.get((place_key(area), identity[0]), []) if area and identity else []
            if not earlier:
                if ASSESSED_AGAIN_FOR in verdict:
                    out.append((ctx["rule"]("Read Assessments"), "a first verdict cannot name a replacement cause"))
            elif not cause:
                out.append((CAUSE_RULE, "Read Assessment %s assesses again an Area %s already assess%s, and names no cause in its %s"
                            % (cite(area), ", ".join(e[1] for e in earlier), "es" if len(earlier) == 1 else "", ASSESSED_AGAIN_FOR)))
            else:
                reasons = dict.fromkeys(why_not(cause, *entry) for entry in earlier)
                out += [(CAUSE_RULE, "Read Assessment %s %s" % (cite(area), why)) for why in reasons if why]
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § The Research Read Together
def coverage_due(design, kind, entries):
    """Whether the entry of a check of this kind, appended after these, sits where the binding research is read
    together: the builder's first check after research is taken in, other than a handed-off judgment's, a round whose
    settling took research in after the plan's last approval among them."""
    checks = {k for k, fs in log_type()[2].items() if report_fields(fs)}
    if kind == JUDGMENT or kind not in checks:
        return False
    research = research_indexes(design, entries, binding(entries, design))
    last_other = max((i for i, e in enumerate(entries) if e[0] in checks and e[0] != JUDGMENT), default=-1)
    return bool(research) and research[-1] > last_other


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def union_coverage_problems(root, design, design_text, entries, ctx=None, among=None, approval=None):
    """Replay evidence requests and check current answers independently of match coverage.
    Historical plans retain their original reading. Navigation contributes no proof."""
    idx = research_indexes(design, entries, binding(entries, design)) if among is None else among
    reports = [(rel_to(report_file(design, entries[i][0], entries[i][1]), root),
                load_report(design, entries[i][0], entries[i][1])) for i in idx]
    plan = read_plan(design_text)
    if ctx is None:
        fields = dict(read_design(design)[1])
        kept = [] if over_applied(entries) else kept_changes(root, design_text)
        ctx = {"ground": search_ground(root, rel_to(design, root), design_text, sorted(step_places(design_text)), kept),
               "kept": bool(kept), "root": root,
               "steps": step_lines(design_text), "design_rel": rel_to(design, root)}
    body = carried_forward(frame_parts(design_text)) or ""
    if "**Links:**" in body:
        evidence, renewed, issues = linked_research(design, design_text, plan, question_links(body), ctx=ctx)
    else:
        evidence, renewed, issues = admitted_research(design, design_text, plan)
    if not reports and not renewed and not has_research_inputs(reports, design, design_text):
        return [(RESEARCH_COVERS_RULE, issue) for issue in issues]
    if "kept_paths" not in ctx:
        ctx["kept_paths"] = kept_changes(root, design_text) if ctx.get("kept") else ()
    if has_research_inputs(reports, design, design_text):
        try:
            work = checked_work(design, design_text, plan, reports, ctx, approval=approval)
            evidence.clear()
            work.combine(evidence)
            issues += work.gaps
            ctx["discovery_covers"] = work.covers_match
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
    else:
        fold_verdicts(plan, reports, evidence)
        issues += current_support(plan, reports, ctx)
    out, seen = [(RESEARCH_COVERS_RULE, issue) for issue in issues], set()
    historical = [(path, rep, rep["records"]["Searches"]) for path, rep in reports]
    for path, rep, searches in historical + [(path, None, [search]) for path, search in renewed]:
        for s in searches:
            if navigation(s):
                continue
            if logged_form(s):
                gave, verb = search_matches(s, ctx), "matches in"
                if isinstance(gave, re.error):
                    out.append((RESEARCH_COVERS_RULE, "Invalid historical search in %s: %s" % (path, gave)))
                    continue
            elif unquoted(s.get("Kind", "")) == MEANING and not requested_window(s):
                out.append((RESEARCH_COVERS_RULE, "Missing Requested Window for historical search %s of %s" %
                            (s.get("Search", ""), path)))
                gave, verb = place_list(s.get("Places", "")), "holds"
            elif search_target(s)[0] == WORKING_FILES_TARGET and rep and not modern_research(rep):
                continue
            else:
                places, nothing, why, refused = run_search(s, ctx)
                if why and not refused or (why or nothing) and (not rep or modern_research(rep)):
                    out.append((RESEARCH_COVERS_RULE, "Search %s of %s cannot be run: %s" %
                                (s.get("Search", ""), path, why or nothing)))
                gave, verb = places or [], "gives"
            if approval is not None and (not rep or modern_research(rep)) and not logged_form(s):
                approval.setdefault(path, {})[s["Search"]] = [cite(hit) for hit in gave]
            for p in gave:
                if p[0] == ctx["design_rel"]:
                    continue
                for name in names_of_text(s.get("Goals")):
                    resolved = resolve_report_name(plan, "goal", name, report_version(rep)) if rep else (name, name)
                    goal = resolved[1] if resolved else name
                    if (not goal or goal in at_place(evidence, p) or (place_key(p), goal) in seen
                            or "discovery_covers" in ctx and ctx["discovery_covers"](goal, p, s)):
                        continue
                    seen.add((place_key(p), goal))
                    out.append((RESEARCH_COVERS_RULE, "Search %s of %s %s %s, which no binding research report's "
                                "Read Assessment's Area covers for %s" % (s.get("Search", ""), path, verb, cite(p), goal)))
    if any(modern_research(rep) for _, rep in reports) or "**Links:**" in body:
        includes = sweep_includes(root, design_text)
        out.extend((RESEARCH_COVERS_RULE, issue) for issue in citer_gaps(evidence, ctx, includes))
    return out


def modern_research(rep):
    """Assignments identify the research form even in a search-only share with no hits."""
    return any(f["key"] == "Assignments" for f in rep["blocks"].get("Reading", []))


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def citer_gaps(evidence, ctx, includes):
    """Require coverage of each in-scope citer of every changed area, including later corrections."""
    seen = set()
    for (area, goal), (impact, _) in evidence.items():
        if "changes" not in impact:
            continue
        target = CURRENT_FIXTURES if durable_kind(area[0]) == FIXTURE else CURRENT_FILES
        search = {"Kind": "citers", "Query": cite(area).strip("`"), "Target": target}
        places, nothing, why, _ = run_search(search, ctx)
        if why or nothing:
            yield "cannot check citers of %s: %s" % (cite(area), why or nothing)
            continue
        for place in places:
            if place[0] == ctx["design_rel"] or not includes(place[0]) or (place, goal) in seen:
                continue
            seen.add((place, goal))
            if goal not in at_place(evidence, place) and not (
                    "discovery_covers" in ctx and ctx["discovery_covers"](goal, place, search)):
                yield "citer %s of %s needs coverage for %s" % (cite(place), cite(area), goal)


GOALS_SEARCHED_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]"
# the kinds of search a goal is named by over the sweep's bound, each with how it is told: by terms, which gives
# every place and so searches every file it is asked over, and by meaning, which ranks every file it is asked over and
# counts as searching only the files its places show
COVERING_KINDS = (("terms", "by terms"), (MEANING, "by meaning"))
# the scopes a canon design's sweep leaves out unless the user chose to research the application: the application's
# specs, and its code, whose roots hold its tests
APPLICATION_SCOPES = (APPLICATION_SPECS, CODE)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def application_research_chosen(design_text):
    """-> (chosen, [message]): whether the user chose to research the application, a canon design's Impact on the
    Application Specs naming a steer it holds whose Changes holds `application research`, and each steer the record's
    checks refuse: one the Impact names that the Steering Decisions do not hold, or whose Changes holds no `application
    research`, and one whose Changes holds that value that the Impact does not name. A design of any Scope but
    canon-specs is read as choosing, its bound the table's for its Scope whatever it chose."""
    if design_scope_of(design_text) != CANON_SPECS:
        return True, []
    changes, chosen, refused = steer_changes(design_text), False, []
    cited = [n.strip() for n in STEER_CITED.findall(section(design_text, IMPACT) or "")]
    for name in sorted(set(n for n, c in changes.items() if APPLICATION_RESEARCH in changes_parts(c)) - set(cited)):
        refused.append("its Steering Decisions hold the steer %s, whose Changes holds `%s`, which its %s does not name"
                       % (name, APPLICATION_RESEARCH, IMPACT))
    for name in cited:
        if name not in changes:
            refused.append("its %s names the steer %s, which its Steering Decisions do not hold" % (IMPACT, name))
        elif APPLICATION_RESEARCH not in changes_parts(changes[name]):
            refused.append("its %s names the steer %s, whose Changes holds no `%s`" % (IMPACT, name, APPLICATION_RESEARCH))
        else:
            chosen = True
    return chosen, refused


SWEEP_BOUND_HOME = "specs/methodology/design-workflow/design-refactor-refine.md"
# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# the outcome of the bound's table leaving the application's files out, and the column holding it
BOUND_LEAVING_THE_APPLICATION = "every operative file but those of the application's specs, code and tests"
BOUND_OUTCOME = "The sweep's bound"


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
def sweep_bound(design_text):
    """-> the sweep's bound the canon's table gives a design, read in place and run for its Scope and the user's choice
    to research the application: every operative file, or BOUND_LEAVING_THE_APPLICATION."""
    body = section_at_level(canon_texts()[SWEEP_BOUND_HOME], "The Sweep's Bound", 4) or ""
    for _, kind, fields, tables, _ in constructs.declarations(body, {}):
        if kind == "Decision Table" and tables:
            values = {key: value for _, key, value in fields}
            conditions = [key.strip() for key in values["Conditions"].split(",")]
            rows = [dict(zip(tables[0]["header"], cells)) for _, cells in tables[0]["rows"]]
            facts = {conditions[0]: design_scope_of(design_text) or OTHER,
                     conditions[1]: application_research_chosen(design_text)[0]}
            return constructs.evaluate(values, rows, conditions, [BOUND_OUTCOME], facts)[BOUND_OUTCOME].strip()
    raise ValueError(f"{SWEEP_BOUND_HOME} § The Sweep's Bound: missing Decision Table")


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def sweep_includes(root, design_text):
    """Return the same file predicate for goal searches and incoming reference coverage."""
    if sweep_bound(design_text) != BOUND_LEAVING_THE_APPLICATION:
        return lambda path: True
    tree = scope_tree(root)
    return lambda path: tree.scope_naming(path) not in APPLICATION_SCOPES


def covering_files(root):
    """-> the operative files a design's research is asked to have searched: those the last commit holds, or those
    standing where the project is under no version control or holds no commit yet. No search is run and no index
    opened."""
    import search as searching
    return searching.operative_files(root, committed=last_commit(root) is not None)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
def goals_searched_problems(root, design, design_text, entries, among=None, files=None):
    """-> [(rule, message)]: each goal of the design whose research was not searched for over the whole of the sweep's
    bound, both by terms and by meaning, naming the goal, the kind of search and the files left out.

    The Searches read are those of the research binding the design, read together, and the renewed ones the frame
    carries forward from earlier research. Each names the goals it was made for. A goal breaks the rule where no Search
    of one of the two kinds names it, or where those naming it were narrowed to paths that together leave a file of
    the bound out. A Search narrowed to no path is asked over every file. A Search of the working files, one of a
    commit by name, one of any other Kind and one logged before a Search held a Kind count for nothing.

    The bound is the one sweep_bound gives, a bound leaving the application out leaving out the files the tree places in
    the application's specs or code. The check runs no search: it reads the paths against the operative files the last
    commit holds, so a file an apply has written and not committed is not asked for. A Search by terms gives every
    place, while one by meaning gives a part of a ranking, so of the latter this asks only that every file was ranked.

    among, where given, the indexes of the research entries read, else every binding research report; files, given by a
    test, the operative files asked of."""
    idx = research_indexes(design, entries, binding(entries, design)) if among is None else among
    reports = [load_report(design, entries[i][0], entries[i][1]) for i in idx]
    plan = read_plan(design_text)
    _, renewed, _ = admitted_research(design, design_text, plan)
    if not reports and not renewed and (not major_starts(entries) or not agreed_before(entries, len(entries))):
        return []
    asked = {}
    for rep, searches in [(r, r["records"]["Searches"]) for r in reports] + [(None, [s]) for _, s in renewed]:
        for s in searches:
            kind = unquoted(s.get("Kind", ""))
            target, commit, narrowed = search_target(s)
            if navigation(s) or logged_form(s) or kind not in dict(COVERING_KINDS) or target not in (CURRENT_FILES, COMMITTED_FILES) or commit:
                continue
            for goal in names_of_text(s.get("Goals", "")):
                identified = resolve_report_name(plan, "goal", goal, report_version(rep)) if rep else (goal, goal)
                if identified and identified[1]:
                    asked.setdefault((identified[1], kind), []).append([n.rstrip("/") for n in narrowed])
    out, held = [], None
    for goal in plan["goals"]:
        for kind, how in COVERING_KINDS:
            narrowings = asked.get((goal, kind))
            if not narrowings:
                out.append((GOALS_SEARCHED_RULE, "the goal %s is named by no Search %s of the operative files naming no commit, among "
                            "the research binding the design" % (goal, how)))
                continue
            if any(not n for n in narrowings):
                continue
            if held is None:
                try:
                    held = covering_files(root) if files is None else list(files)
                except Exception as exc:  # the search's own account of why the committed files cannot be listed
                    return out + [(GOALS_SEARCHED_RULE, "the operative files the last commit holds cannot be listed: %s" % exc)]
                includes = sweep_includes(root, design_text)
                held = [f for f in held if includes(f)]
            paths = [n for narrowed in narrowings for n in narrowed]
            left = [f for f in held if not any(f == n or f.startswith(n + "/") for n in paths)]
            if left:
                out.append((GOALS_SEARCHED_RULE, "the Searches %s naming the goal %s were narrowed to paths that together leave out %s%s"
                            % (how, goal, ", ".join("`%s`" % f for f in left[:5]),
                               ", and %d more operative file%s" % (len(left) - 5, "" if len(left) == 6 else "s") if len(left) > 5 else "")))
    return out


AUTHORING_HOME = "specs/methodology/skills/authoring-a-skill.md"
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
# where the skills' tests stand, as the canon's home has them: a set of tests a folder named for its script,
# whose declaring file, TEST_DECLARES, says which files are its script's by the names of SUITE_FILE_FIELDS, each a tuple of paths, and which
# file states its actions, under the name FLAGS; and the files every set is run
# with, the runner's settings and what each test is handed
TEST_SCRIPTS_DIR = TEST_FOLDER + "/scripts"
TEST_DECLARES, TEST_FILE_PATTERN = "conftest.py", "test_*.py"
SUITE_FILE_FIELDS, TEST_ACTIONS, TEST_ACTIONS_NAME = ("SCRIPT_FILES", "FORM_FILES"), "ACTIONS_IN", "FLAGS"
TEST_SHARED = (TEST_FOLDER + "/pytest.ini", TEST_FOLDER + "/conftest.py")
TEST_WAYS = ("passes", "reports")
TEST_CHECKS = AUTHORING_HOME + " § Authoring a Skill § Script Checks [Name: %s]"
TESTS_RULE = TEST_CHECKS % "tests-pass-at-the-self-review"
TEST_HELD_RULE = TEST_CHECKS % "each-script-check-and-action-held-by-a-test"
TEST_NO_INSTRUCTIONS_RULE = TEST_CHECKS % "no-instructions-file-under-the-tests"
TEST_INDEX_RULE = TEST_CHECKS % "fixtures-index-lists-its-folder"
TEST_FIXTURE_FORM_RULE = TEST_CHECKS % "fixture-file-holds-fixtures-in-their-form"
TEST_FIXTURE_READ_RULE = TEST_CHECKS % "each-fixture-read-by-a-test"
TEST_REPORT_RULE = AUTHORING_HOME + " § Authoring a Skill § Script Tests § A Run § Script Checks [Name: test-results-read-from-the-report]"
TEST_CANON_NAMED_RULE = ("specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code"
                         " § Script Checks [Name: canon-named-only-in-an-annotation]")
# @canon-spec specs/methodology/external-references.md § External References
INSTRUCTIONS_NAME = "AGENTS.md"


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
def script_test_suites(root):
    """-> [a set of tests] for each folder standing under TEST_SCRIPTS_DIR that holds a TEST_DECLARES file, read from the files'
    text and never run: {script, the folder's name; folder, its path from the root; files, the files it says are its
    script's, or None; actions_in, the file it says states the script's actions, or None; tests, its files of tests;
    why, why it cannot be read, or None}."""
    import ast
    out, folder = [], Path(root) / TEST_SCRIPTS_DIR
    for held in sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []:
        declares = held / TEST_DECLARES
        if not declares.is_file():
            continue
        rel, named = rel_to(held, root), {}
        one = {"script": held.name, "folder": rel, "files": None, "actions_in": None, "why": None,
               "tests": sorted(rel_to(p, root) for p in held.rglob(TEST_FILE_PATTERN))}
        out.append(one)
        try:
            for node in ast.parse(declares.read_text(encoding="utf-8")).body:
                if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) in SUITE_FILE_FIELDS + (TEST_ACTIONS,):
                    named[node.targets[0].id] = ast.literal_eval(node.value)
        except (SyntaxError, ValueError) as exc:
            one["why"] = "its %s cannot be read: %s" % (TEST_DECLARES, exc)
            continue
        wrong = [k for k in SUITE_FILE_FIELDS if not isinstance(named.get(k), (tuple, list)) or not all(isinstance(p, str) for p in named[k])]
        if wrong:
            one["why"] = "its %s names no %s as a tuple of paths at its top level" % (TEST_DECLARES, " and no ".join(wrong))
            continue
        one["files"] = tuple(p for k in SUITE_FILE_FIELDS for p in named[k])
        one["actions_in"] = named.get(TEST_ACTIONS) if isinstance(named.get(TEST_ACTIONS), str) else None
    return out


def suite_covers_path(files, path):
    """Whether a path is among the files a set of tests names: one it names, or one beneath a folder it names, a
    path ending in a slash."""
    return any(path == f or (f.endswith("/") and path.startswith(f)) for f in files)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
def stated_actions(root, path):
    """-> the flag of each action a script states in the home's form, read from the file's text and never run: the
    first of each row of the tuple named FLAGS at its top level; None where the file holds no such tuple."""
    import ast
    try:
        body = ast.parse((Path(root) / path).read_text(encoding="utf-8")).body
    except (OSError, SyntaxError, ValueError):
        return None
    for node in body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) == TEST_ACTIONS_NAME \
                and isinstance(node.value, (ast.Tuple, ast.List)):
            flags = [row.elts[0].value for row in node.value.elts if isinstance(row, (ast.Tuple, ast.List)) and row.elts
                     and isinstance(row.elts[0], ast.Constant) and isinstance(row.elts[0].value, str)]
            return flags if len(flags) == len(node.value.elts) else None
    return None


SCRIPT_CHECK_NAMED = re.compile(r"\s*- \*\*Name:\*\* (\S+)")
CARRIED_BY_SKILL = re.compile(r"`\.ai/skills/([^`/]+)/`")


def script_check_records(root):
    """-> {a Script Check record's Name: the registered skills its Carried Out By names} for each Script Check record
    standing in the specs as they stand, a record in a fenced block aside."""
    out = {}
    for path in md_files(root):
        if not rel_to(path, root).startswith("specs/"):
            continue
        stands, heading = reading.lines(read(path).replace("\r\n", "\n")), ""
        named = [None if ln.fenced else SCRIPT_CHECK_NAMED.match(ln.text) for ln in stands]
        for i, line in enumerate(stands):
            if line.kind == reading.HEADING:
                heading = line.text
            if not named[i] or not heading.rstrip().endswith("Script Checks"):
                continue
            end = next((j for j in range(i + 1, len(stands)) if named[j] or stands[j].kind == reading.HEADING), len(stands))
            held = "\n".join(ln.text for ln in stands[i:end] if not ln.fenced)
            out[named[i].group(1)] = set(CARRIED_BY_SKILL.findall(held.partition("**Carried Out By:**")[2]))
    return out


def held_by_script(files, records):
    """-> the Name of each Script Check record a script carries out: one whose Carried Out By names a skill whose
    scripts are among the script's files."""
    return sorted(name for name, skills in records.items() if any(suite_covers_path(files, ".ai/skills/%s/scripts/x" % s) for s in skills))


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def held_both_ways(names, rows):
    """-> [(a name, the way no test holds it)] for each action or Script Check among names that no test among rows,
    what the runner gave of each test, holds where it passes, or none where it reports. A test holds a name it names,
    among its actions or the Script Checks it cites, each way its markers say: a way's marker with no name given holds
    every name the test names that way, and one given names holds those alone."""
    out = []
    for name in names:
        naming = [r for r in rows if name in r["actions"] or name in r["script_checks"]]
        for way in TEST_WAYS:
            if not any(way in r["ways"] and (not r["ways"][way] or name in r["ways"][way]) for r in naming):
                out.append((name, way))
    return out


# @canon-spec specs/methodology/audit-script-checks.md § Audit Script Checks
# @canon-spec specs/methodology/code-reading-checks.md § Code Reading Checks
ENFORCING_COLUMNS = ("Section", "Enforces")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def table_enforced(root, files, missing=None):
    """-> the sections the tables of checks enforce of each registered skill whose entry script is among a script's
    files: each citation in a Section or an Enforces column of a table holding a Check column in the skill's
    assigned methodology table or its own file. A citation of a keyed part gives the section holding it, since a unit
    and its tests cite the section."""
    out = set()
    for skill in skill_dirs(Path(root)):
        if not suite_covers_path(files, ".ai/skills/%s/scripts/%s.py" % (skill, skill)):
            continue
        if skill in OWNED_CHECK_TABLES:
            path, title = OWNED_CHECK_TABLES[skill]
            source = Path(root) / path
            body = section_at_level(read(source), title) if source.is_file() else None
        else:
            source = Path(root) / ".ai/skills" / skill / "SKILL.md"
            body = read(source) if source.is_file() else None
        lines = (body or "").splitlines()
        has_rows = False
        for i, line in enumerate(lines):
            cells = constructs._cells(line) if line.startswith("|") and not (i and lines[i - 1].startswith("|")) else []
            columns = [k for k, c in enumerate(cells) if c in ENFORCING_COLUMNS] if "Check" in cells else []
            for row in lines[i + 2:] if columns else []:
                if not row.startswith("|"):
                    break
                values = constructs._cells(row)
                has_rows = True
                for k in columns:
                    for citation in re.findall(r"`([^`]+)`", values[k] if k < len(values) else ""):
                        path, target, _ = parse_citation(citation, source.relative_to(root).as_posix())
                        if target:
                            out.add(f"{path} § {target}")
        if skill in OWNED_CHECK_TABLES and not has_rows and missing is not None:
            missing.append(f"{source.relative_to(root).as_posix()} has no populated {title} table")
    return out


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def check_units(root, files, enforced):
    """-> {the place a unit carrying out a check cites by its canon-spec annotation: the unit's file and line} for
    each such unit among a script's files: an annotation citing a Script Check record by its Name, or a section among
    enforced, the sections the script's skill's table enforces. An annotation citing any other place marks a copy of
    the canon's values and no check, and is left out."""
    from spec_text import ANNOTATION, check_named
    out = {}
    paths = sorted({p for f in files for p in ([f] if not f.endswith("/") else
                    [rel_to(q, root) for q in sorted((Path(root) / f).rglob("*.py")) if "__pycache__" not in q.parts])
                    if p.endswith(".py") and (Path(root) / p).is_file()})
    for path in paths:
        lines = (Path(root) / path).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
        for n, line in enumerate(lines):
            m = ANNOTATION.match(line) if line.startswith("#") else None
            if not m:
                continue
            cited = m.group(1)
            place = check_named(cited) if " § Script Checks [Name: " in cited else (cited if cited in enforced else None)
            unit = next((k for k in range(n + 1, len(lines)) if not lines[k].startswith("#")), n)
            if place and place not in out:
                out[place] = (path, unit + 1)
    return out


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def coverage_problems(root, one, rows, records):
    """-> [(rule, message)] of one set of tests: its script stating no actions in the home's form, each action it
    states, each Script Check it carries out and each section its skill's table enforces that a unit of its files
    cites, that no test of the set holds both ways; and each test naming an action, a Script Check or a section its
    script does not hold."""
    where = "%s/%s" % (one["folder"], TEST_DECLARES)
    actions = stated_actions(root, one["actions_in"]) if one["actions_in"] else None
    if actions is None:
        return [(TEST_HELD_RULE, "%s names no file stating its script's actions under %s, or the file it names, %s, holds no tuple "
                 "named %s at its top level with a row to each action opening with its flag, so its actions cannot be read"
                 % (where, TEST_ACTIONS, one["actions_in"] or "none", TEST_ACTIONS_NAME))]
    checks = held_by_script(one["files"], records)
    missing = []
    enforced = table_enforced(root, one["files"], missing)
    sections = sorted(p for p in check_units(root, one["files"], enforced) if p not in records)
    mine = [r for r in rows if r["file"].startswith(one["folder"] + "/")]

    def what(name):
        return "action" if name in actions else "section" if name in sections else "Script Check"
    out = [(TEST_HELD_RULE, "the %s %s of %s is held by no test where it %s" % (what(name), name, one["script"], way))
           for name, way in held_both_ways(actions + checks + sections, mine)]
    out.extend((TEST_HELD_RULE, message) for message in missing)
    for r in mine:
        out += [(TEST_HELD_RULE, "%s names the action %s, which its script does not state" % (r["test"], a)) for a in r["actions"] if a not in actions]
        out += [(TEST_HELD_RULE, "%s cites the section %s, which no check unit of its script cites" % (r["test"], c) if " § " in c else
                 "%s cites the Script Check %s, which its script does not carry out" % (r["test"], c))
                for c in r["script_checks"] if c not in checks + sections]
    return out


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]
def tests_folder_problems(root, rows):
    """-> [(rule, message)] of the tests' folder as a whole, read from the files alone: a file kept there under
    the name of an agent instructions file; a line of the tests' code naming the canon in a comment or a docstring
    outside a spec annotation; a file of the fixtures' folder its index does not list, and one it lists
    that does not stand there; a file of the fixtures' folder that is neither the index nor a Markdown file holding
    fixtures in their form and no other text; and, rows being what the runner gave of each test, a fixture no test
    reads and a test naming a fixture that does not stand. rows None, the runner having given nothing, leaves the
    last two unread."""
    from spec_text import FIXTURES_INDEX
    folder, out = Path(root) / TEST_FOLDER, []
    if not folder.is_dir():
        return out
    standing = sorted(p for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    out += [(TEST_NO_INSTRUCTIONS_RULE, "%s carries the name of an agent instructions file" % rel_to(p, root))
            for p in standing if p.name.lower() == INSTRUCTIONS_NAME.lower()]
    fixtures, index = Path(root) / FIXTURES, Path(root) / FIXTURES / FIXTURES_INDEX
    import code_checks
    import spec_text
    canon = spec_text.canon_files(Path(root))
    for p in standing:
        if p.suffix == ".py" and fixtures not in p.parents:
            rel = rel_to(p, root)
            out += [(TEST_CANON_NAMED_RULE, "%s line %d names the canon outside a spec annotation: %s" % (rel, n, line.strip()))
                    for n, line in code_checks.canon_named_outside_an_annotation(rel, read(p), canon)]
    files = sorted(p.relative_to(fixtures).as_posix() for p in standing if fixtures in p.parents and p != index)
    if not files and not index.is_file():
        return out
    listed = re.findall(r"^\|\s*`([^`]+)`\s*\|", read(index), re.M) if index.is_file() else []
    if not index.is_file():
        out.append((TEST_INDEX_RULE, "%s holds no %s" % (FIXTURES, FIXTURES_INDEX)))
    out += [(TEST_INDEX_RULE, "%s/%s does not list %s, which stands in its folder" % (FIXTURES, FIXTURES_INDEX, f)) for f in files if f not in listed]
    out += [(TEST_INDEX_RULE, "%s/%s lists %s, which does not stand in its folder" % (FIXTURES, FIXTURES_INDEX, f)) for f in listed if f not in files]
    held = {}
    for f in files:
        rel = "%s/%s" % (FIXTURES, f)
        if not f.endswith(".md"):
            out.append((TEST_FIXTURE_FORM_RULE, "%s is neither the folder's index nor a Markdown file of fixtures" % rel))
            continue
        found, problems = fixtures_of((fixtures / f).read_text(encoding="utf-8"))
        out += [(TEST_FIXTURE_FORM_RULE, "%s line %d: %s" % (rel, line, problem)) for line, problem in problems]
        if not found and not problems:
            out.append((TEST_FIXTURE_FORM_RULE, "%s holds no fixture" % rel))
        held[f] = [x["key"] for x in found]
    if rows is not None:
        read_ = {(f, key): r["test"] for r in rows for f, key in r["reads"]}
        out += [(TEST_FIXTURE_READ_RULE, "the fixture %s of %s/%s is read by no test" % (key, FIXTURES, f))
                for f in sorted(held) for key in held[f] if (f, key) not in read_]
        out += [(TEST_FIXTURE_READ_RULE, "%s names the fixture %s of %s, which does not stand" % (test, key, f))
                for (f, key), test in sorted(read_.items()) if key not in held.get(f, [])]
    return out


# @canon-spec specs/methodology/external-references.md § External References
# the registered schema of a run's report, junit-10.xsd: each element it declares, with the attributes it requires, the
# attributes it allows beside them, and the elements it may hold
JUNIT_RERUN = (("type",), ("message",), ("stackTrace", "system-out", "system-err"))
JUNIT_OUTCOME = ((), ("type", "message"), ())
JUNIT = {
    "testsuites": ((), ("name", "time", "tests", "failures", "errors"), ("testsuite",)),
    "testsuite": (("name", "tests", "failures", "errors"),
                  ("group", "time", "skipped", "timestamp", "hostname", "id", "package", "file", "log", "url", "version"),
                  ("testsuite", "properties", "testcase", "system-out", "system-err")),
    "testcase": (("name",), ("time", "classname", "group"),
                 ("skipped", "error", "failure", "rerunFailure", "rerunError", "flakyFailure", "flakyError", "system-out", "system-err")),
    "failure": JUNIT_OUTCOME, "error": JUNIT_OUTCOME, "skipped": JUNIT_OUTCOME,
    "properties": ((), (), ("property",)), "property": (("name", "value"), (), ()),
    "system-out": ((), (), ()), "system-err": ((), (), ()), "stackTrace": ((), (), ()),
    "rerunFailure": JUNIT_RERUN, "rerunError": JUNIT_RERUN, "flakyFailure": JUNIT_RERUN, "flakyError": JUNIT_RERUN,
}
JUNIT_ROOTS = ("testsuites", "testsuite")
JUNIT_TIME = re.compile(r"(([0-9]{0,3},)*[0-9]{3}|[0-9]{0,3})*(\.[0-9]{0,3})?")  # the schema's SUREFIRE_TIME
JUNIT_FAILED = ("failure", "error")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run § Script Checks [Name: test-results-read-from-the-report]
def junit_problems(element, top=True):
    """-> [what puts a report out of the registered schema], for an element of it and each element beneath."""
    if element.tag not in JUNIT or (top and element.tag not in JUNIT_ROOTS):
        return ["an element the schema does not declare%s: %s" % (" as a report's root" if top else "", element.tag)]
    required, allowed, holds = JUNIT[element.tag]
    out = ["%s lacks the attribute %s" % (element.tag, a) for a in required if a not in element.attrib]
    out += ["%s holds the attribute %s, which the schema does not declare of it" % (element.tag, a) for a in element.attrib if a not in required + allowed]
    if element.tag in JUNIT_ROOTS and "time" in element.attrib and not JUNIT_TIME.fullmatch(element.attrib["time"]):
        out.append("%s holds a time out of the schema's form: %s" % (element.tag, element.attrib["time"]))
    for child in element:
        out += ["%s holds %s, which the schema does not declare within it" % (element.tag, child.tag)] if child.tag not in holds else junit_problems(child, False)
    return out


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run § Script Checks [Name: test-results-read-from-the-report]
def read_test_report(path):
    """-> ([{test, the test's name with its class before it; outcome, passed, failed or skipped; said, what a failing
    test reported; time, its seconds as the report holds them}], the report's root element) for a run's report, or
    (None, why it cannot be read): the file not standing, no XML, or out of the registered schema."""
    import xml.etree.ElementTree as ET
    path = Path(path)
    if not path.is_file():
        return None, "the run left no report at %s" % path.name
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        return None, "the run's report is no XML: %s" % exc
    problems = junit_problems(root)
    if problems:
        return None, "the run's report is out of the registered schema: %s" % "; ".join(problems[:3])
    out = []
    for case in root.iter("testcase"):
        failed = [c for c in case if c.tag in JUNIT_FAILED]
        said = (failed[0].text or failed[0].attrib.get("message", "")).strip() if failed else ""
        out.append({"test": "%s::%s" % (case.attrib.get("classname", ""), case.attrib["name"]), "said": said, "time": case.attrib.get("time", ""),
                    "outcome": "failed" if failed else "skipped" if case.find("skipped") is not None else "passed"})
    return out, root


def test_run_folder(root):
    from spec_text import TEST_RUN
    return Path(root) / TEST_RUN


def run_pytest(root, folder, args, threads=None):
    """Runs the registered runner over the tests, as a process of its own, from the root of the files worked over, told the
    folder it writes within, to compile no module to a file and, where threads is given, the threads the search's
    model works on -> the completed process."""
    from spec_text import pytest_environment
    env = pytest_environment(folder)
    env.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1", **model_threads_env(threads))
    return subprocess.run([sys.executable, "-B", "-m", "pytest"] + args, cwd=root, capture_output=True,
                          env=env, **background_worker())


def model_threads_env(threads):
    """-> the variable naming the threads the search's model works on, for a process a run starts, or nothing where
    no number is given."""
    from spec_text import MODEL_THREADS_NAMED
    return {MODEL_THREADS_NAMED: str(threads)} if threads else {}


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
def run_size(memory, processors, each=None):
    """How many processes of tests a run has at once, and how many threads the search's model works on in each: as
    many processes as keep their memory under half the machine's, each counted at the most a process holding the
    search's model takes and not at what it takes as it starts, and as many threads as keep their sum under half its
    processors, never fewer than one of either -> (processes, threads)."""
    import search
    each = each or search.MODEL_MEMORY
    half = max(1, processors // 2)
    processes = max(1, min(half, (memory // 2) // each))
    return processes, max(1, half // processes)


def collect_test_links(root, run):
    """-> (what the runner gives of each test it finds, running none: its file, the actions it names, the way it
    holds them, the Script Checks it cites and the fixtures it takes; None), or (None, why the runner could not find
    the tests)."""
    links = run / "links.json"
    found = run_pytest(root, run / "found", [TEST_FOLDER, "--collect-only", "-q", "--test-links", str(links)])
    try:
        rows = json.loads(links.read_text(encoding="utf-8")) if links.is_file() else None
    except ValueError:
        rows = None
    if found.returncode not in (0, 5) or rows is None:
        said = (found.stdout + found.stderr).decode("utf-8", "replace").replace("\r\n", "\n").strip().split("\n")
        return None, "the runner could not find the tests, exit %d: %s" % (found.returncode, " | ".join(l for l in said[-6:] if l.strip()))
    return rows, None


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
def runner_identity(node):
    """Use pytest's JUnit identity, preserving parameter text including dots and slashes."""
    path, opening, parameters = node.partition("[")
    parts = path.split("::")
    parts[0] = parts[0].removesuffix(".py").replace("/", ".")
    return ".".join(parts[:-1]) + "::" + parts[-1] + opening + parameters


def atomic_result(path, data):
    """Publish only complete files while holding the project turn."""
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_suffix(path.suffix + ".partial")
    pending.write_bytes(data)
    pending.replace(path)


def result_digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    try:
        return result_digest(path.read_bytes())
    except FileNotFoundError:
        return None


def result_history(run):
    """Newest complete attempt first. The independent digest log binds each snapshot to its predecessor."""
    folder = run / "evidence/history"
    return sorted(folder.glob("*.json"), reverse=True)


def read_results(run):
    """A mutable lookup table alone never certifies a pass."""
    history = result_history(run)
    if not history:
        return {}
    try:
        latest = history[0]
        raw = latest.read_bytes()
        if result_digest(raw) != latest.stem.split("-")[-1]:
            return {}
        snapshot = json.loads(raw, object_pairs_hook=unique_evidence_fields)
        state = json.loads((run / "evidence/index.json").read_text(encoding="utf8"),
                           object_pairs_hook=unique_evidence_fields)
        if isinstance(state, dict) and state == snapshot.get("cases") and all(isinstance(v, dict) for v in state.values()):
            return state
    except (OSError, ValueError, AttributeError):
        pass
    return {}


def write_results(run, state):
    """Record pending and completed generations in order, even when a later retry succeeds."""
    history = result_history(run)
    previous = history[0].name if history else None
    sequence = 1 + max((int(p.name[:12]) for p in history if p.name[:12].isdigit()), default=0)
    snapshot = {"previous": previous, "cases": state,
                "time": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    raw = json.dumps(snapshot, sort_keys=True).encode()
    name = "%012d-%s.json" % (sequence, result_digest(raw))
    atomic_result(run / "evidence/history" / name, raw)
    atomic_result(run / "evidence/index.json", json.dumps(state, sort_keys=True).encode())


class TestDecisionError(ValueError):
    """The authored test policy supplied no unique usable result."""


@functools.lru_cache(maxsize=None)
def test_policy(title):
    return draft_decision_table(title, "specs/methodology/skills/authoring-a-skill.md",
                                4 if title == "When Script Tests Run" else 5)


def test_decision(title, output, facts, expected):
    try:
        values, rows, conditions = test_policy(title)
        answer = constructs.evaluate(values, rows, conditions, [output], facts)[output]
        if answer in expected:
            return answer
    except (ValueError, KeyError, constructs.Undecided, constructs.Overlapping) as error:
        raise TestDecisionError(f"{title} cannot decide {facts}: {error}") from error
    raise TestDecisionError(f"{title} gave an unknown outcome for {facts}: {answer}")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § Test Selection Baseline
def selection_source(root, paths=False, audit=False, copy=None):
    return test_decision("Test Selection Baseline", "Source", {
        "Paths supplied?": bool(paths), "Audit assigned?": bool(audit),
        "Commit available?": bool(last_commit(root)), "Apply copy available?": bool(copy and copy.is_file())
    }, ("paths", "assignment", "commit", "copy", "all"))


def previous_declaration(root, path, design):
    """Read the declarations as data, including declarations removed from a surviving file."""
    import ast
    if last_commit(root):
        saved = subprocess.run(["git", "show", "HEAD:" + path], cwd=root, capture_output=True, **NO_WINDOW)
        if saved.returncode:
            return {}
        source = saved.stdout
    elif design and (design_folder(design) / APPLYING_COPY / path).is_file():
        source = (design_folder(design) / APPLYING_COPY / path).read_bytes()
    else:
        return {}
    try:
        return {node.targets[0].id: ast.literal_eval(node.value) for node in ast.parse(source).body
                if isinstance(node, ast.Assign) and len(node.targets) == 1
                and getattr(node.targets[0], "id", None) in SUITE_FILE_FIELDS + (TEST_ACTIONS,)}
    except (SyntaxError, TypeError, ValueError):
        return {}


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def lost_coverage(root, changed, sets, design):
    """Find surviving implementations independently of today's test directories."""
    held = [one["files"] for one in sets if one["files"]]
    action_files = {one["actions_in"] for one in sets if one["files"]}
    candidates = {}
    for path in changed:
        if not path.startswith(TEST_SCRIPTS_DIR + "/") or not path.endswith("/" + TEST_DECLARES):
            continue
        old = previous_declaration(root, path, design)
        for source in old.get("SCRIPT_FILES", ()):
            if not (root / source).exists() or any(suite_covers_path(files, source) for files in held):
                continue
            candidates[source] = (Path(path).parent.name, old.get(TEST_ACTIONS))
        actions = old.get(TEST_ACTIONS)
        if actions and actions not in action_files and (root / actions).is_file():
            candidates.setdefault(actions, (Path(path).parent.name, actions))
    for skill in skill_dirs(root):
        folder = ".ai/skills/%s/scripts/" % skill
        entry = folder + skill + ".py"
        if ((root / entry).is_file() and any(p.startswith(folder) for p in changed)
                and not any(suite_covers_path(files, entry) for files in held)):
            candidates[folder] = (skill, entry)
    if not candidates:
        return []
    records = script_check_records(root)
    gaps = set()
    for source, (script, entry) in candidates.items():
        files = (source,)
        actions = stated_actions(root, entry) if entry and entry not in action_files else []
        checks = held_by_script(files, records)
        sections = sorted(p for p in check_units(root, files, table_enforced(root, files)) if p not in records)
        for kind, names in (("action", actions or []), ("Script Check", checks), ("section", sections)):
            for name, way in held_both_ways(names, []):
                gaps.add((TEST_HELD_RULE, f"the {kind} {name} of {script} is held by no test where it {way}"))
    return sorted(gaps)


def case_inputs(root, sets, rows):
    """Map each case to its conservative input closure. No inference of independence within a source file."""
    import importlib.metadata
    import platform
    # Fingerprint the environment passed to pytest, excluding the location and liveness
    # tokens generated for each run. Never persist environment values.
    environment = spec_text.pytest_environment("")
    for key in (spec_text.TEST_RUN_NAMED, spec_text.TEST_RUN_STARTER, "PYTEST_CURRENT_TEST"):
        environment.pop(key, None)
    tools = (sys.executable, sys.version, platform.platform(), importlib.metadata.version("pytest"),
             sorted((dist.name or "", dist.version) for dist in importlib.metadata.distributions()),
             environment)
    environment = result_digest(json.dumps(tools, sort_keys=True).encode())
    digests, links, inputs = {}, {}, {}
    membership = {}
    script_paths = None
    shared_code = ".ai/skills/lib/"
    def digest(name):
        if name not in digests:
            digests[name] = file_digest(root / name)
        return digests[name]
    def references(name):
        if name not in links:
            data = (root / name).read_text(encoding="utf8") if digest(name) else ""
            links[name] = set(re.findall(r"(?m)^\s*#\s*@" r"canon-spec\s+`?([\w./-]+\.md)\b", data))
            links[name].update(re.findall(r"""['"]((?:specs|\.ai/skills)/[\w./-]+\.md)['"]""", data))
            links[name].update(imported(name, data))
        return links[name]

    def imported(name, data):
        """-> the project's files a script imports, wherever in it: each module standing beside it or in the code the
        skills share, so a test set's inputs follow the script's own imports and rest on no list kept by hand. Each
        place the import looks before it finds the module is one too, as where no file stands: a module deleted, or
        added there, changes what the script imports."""
        import ast
        try:
            nodes = list(ast.walk(ast.parse(data)))
        except (SyntaxError, ValueError):
            return set()
        modules = {a.name for node in nodes if isinstance(node, ast.Import) for a in node.names}
        modules |= {node.module for node in nodes if isinstance(node, ast.ImportFrom) and node.module}
        beside = name.rpartition("/")[0]
        found = set()
        for module in modules:
            for folder in (beside + "/" if beside else "", shared_code):
                path = folder + module.split(".")[0] + ".py"
                found.add(path)
                if (root / path).is_file():
                    break
        return found

    def closure(paths):
        # Follow transitive form dependencies separately from logical references. Missing
        # declared targets stay in the digest, so deletion and restoration both invalidate it.
        pending = list(paths)
        reached = set(paths)
        while pending:
            name = pending.pop()
            if name.endswith(".py"):
                more = references(name)
            elif name.startswith("specs/") and name.endswith(".md"):
                if name not in links:
                    source = (root / name).read_text(encoding="utf8") if digest(name) else ""
                    links[name] = set(re.findall(r"\]\(/(specs/[\w./-]+\.md)(?:#|\))", source))
                more = links[name]
            else:
                continue
            pending.extend(more - reached)
            reached.update(more)
        return reached

    for one in sets:
        if one["files"] is None:
            continue
        shared = set(TEST_SHARED)
        for path in one["files"]:
            if path.endswith("/"):
                shared.update(p.relative_to(root).as_posix() for p in (root/path).rglob("*")
                              if p.is_file() and "__pycache__" not in p.parts)
            else:
                shared.add(path)
        shared.update(p.relative_to(root).as_posix() for p in (root/one["folder"]).rglob("*.py")
                      if p.relative_to(root).as_posix() not in one["tests"])
        shared = closure(shared)
        per_file = {}
        for row in rows:
            name = row["file"]
            if name not in one["tests"]:
                continue
            if name not in per_file:
                per_file[name] = closure({name})
                # Collection declares fixture reads. Repository-wide readers also consume
                # directory membership, including paths not owned by the current suite.
                if "tracked paths" in row.get("repository", ()):
                    tracked = spec_text.tracked(root)
                    membership[name] = sorted(tracked) if tracked is not None else None
                if "test placement" in row.get("repository", ()):
                    for suite in sets:
                        per_file[name].add(suite["folder"] + "/" + TEST_DECLARES)
                        per_file[name].update(suite["tests"])
                if "skill scripts" in row.get("repository", ()):
                    if script_paths is None:
                        script_paths = {p.relative_to(root).as_posix() for p in (root / ".ai/skills").rglob("*.py")
                                        if p.is_file()}
                    per_file[name].update(script_paths)
            paths = shared | per_file[name]
            paths.update("%s/%s" % (FIXTURES, f) for f, _ in row["reads"])
            paths.update(v.split(" § ")[0] for v in row["script_checks"] if v.startswith("specs/"))
            hashes = {p: digest(p) for p in sorted(paths)}
            if name in membership:
                hashes["<tracked paths>"] = membership[name]
            manual = file_digest(spec_text.manual_attempt(root, name, row["test"]))
            fingerprint = result_digest(json.dumps((environment, row, hashes, manual), sort_keys=True).encode())
            inputs[row["test"]] = (fingerprint, paths)
    # Unresolved references may reach any consumer of canon forms. Include the
    # unassigned files in those consumers' closure so an unchanged retry stays cheap.
    known = set().union(*(paths for _, paths in inputs.values()))
    orphan = {p.relative_to(root).as_posix() for p in (root / "specs").rglob("*.md")} - known
    if orphan:
        fallback = result_digest(json.dumps({p: digest(p) for p in sorted(orphan)}).encode())
        for node, (fingerprint, paths) in inputs.items():
            if any(p.startswith("specs/") and p.endswith(".md") for p in paths):
                inputs[node] = (result_digest((fingerprint + fallback).encode()), paths)
    return inputs


def pass_applies(run, record, fingerprint, identity, parsed):
    """Re-read the original result. Never accept a label, a pending attempt or an ambiguous identity."""
    return result_matches(run, record, fingerprint, identity, parsed, "passed")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run § Script Checks [Name: test-results-read-from-the-report]
def result_matches(run, record, fingerprint, identity, parsed, status):
    """A failed result can support an audit finding but cannot authorize reuse."""
    if record.get("status") != status or record.get("inputs") != fingerprint:
        return False
    key = record.get("xml")
    if not isinstance(key, str) or not re.fullmatch("[a-f0-9]{64}", key):
        return False
    cache_key = (key, record.get("revision"))
    if not isinstance(cache_key[1], str):
        return False
    if cache_key not in parsed:
        path = run / "evidence" / (key + ".xml")
        cases, suite = read_test_report(path) if file_digest(path) == key else (None, None)
        parsed[cache_key] = ({c["test"]: c["outcome"] for c in cases}
                       if cases and len({c["test"] for c in cases}) == len(cases)
                       and all(s.get("name") == record.get("revision") for s in suite.iter("testsuite")) else {})
    return parsed[cache_key].get(identity) == status


def tests_run(root, changed, design=None, full=False, audit=None):
    """Runs `_tests_run`, freeing the run's turn over its folder however the run ends."""
    with contextlib.ExitStack() as at_end:
        return _tests_run(root, changed, at_end, design, audit=audit, full=full)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run § Script Checks [Name: test-results-read-from-the-report]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § The Cases to Run
def _tests_run(root, changed, at_end, design=None, full=False, audit=None):
    """Reconcile current case obligations under one project turn, publishing only completed reports."""
    import concurrent.futures
    import time
    import xml.etree.ElementTree as ET
    from spec_text import (TEST_REPORT, TEST_RUN, TEST_RUN_TURN, clear_run, machine,
                           take_run_turn, yield_the_machine)
    root = Path(root)
    # a run leaves the machine to the person using it: this process goes below the priority of a person's own work, and
    # each runner process takes that priority from it
    yield_the_machine()
    started = time.monotonic()
    sets, changed = script_test_suites(root), sorted(changed)
    run = design_folder(design) / "tests" if design else test_run_folder(root)
    lines = []
    problems = [(TESTS_RULE, "%s cannot be run: %s" % (one["folder"], one["why"])) for one in sets if one["why"]]
    under_tests = [p for p in changed if p == TEST_FOLDER or p.startswith(TEST_FOLDER + "/")]
    rows = None
    if sets or under_tests:
        at_end.callback(take_run_turn(run, project=root).free)
        rows, why = collect_test_links(root, run)
        if why:
            problems.append((TESTS_RULE, why))
    reads = {one["folder"]: {"%s/%s" % (FIXTURES, f) for r in rows or [] if r["file"].startswith(one["folder"] + "/") for f, _ in r["reads"]} for one in sets}
    inputs = case_inputs(root, sets, rows or [])
    before = read_results(run)
    state = dict(before)
    parsed = {}
    selected, due = {}, {}
    identities = collections.Counter(runner_identity(r["test"]) for r in rows or [])
    changed_paths = set(changed)
    all_dependencies = set().union(*(paths for _, paths in inputs.values()))
    unknown = {p for p in changed_paths - all_dependencies if p.startswith("specs/") and p.endswith(".md")}
    inventory, fresh, whole, affected = ("the cases in the inventory", "every current case for fresh execution",
                                         "every current case", "the affected cases")
    try:
        selection = test_decision("The Cases to Run", "Selection", {
            "Audit cases?": audit is not None,
            "Full run requested?": full or os.environ.get("SPEC_OF_RECORD_FULL_TESTS") == "1",
            "Affected set known?": not unknown,
        }, (inventory, fresh, whole, affected))
    except TestDecisionError as error:
        return "", [(TEST_RUN_RULE, str(error))]
    wanted = audit["wanted"] if selection == inventory else None
    full = selection == fresh
    called = []
    for one in sets:
        if one["files"] is None:
            continue
        members = [r for r in rows or [] if r["file"] in one["tests"]]
        names = one["files"] + (one["folder"] + "/",) + TEST_SHARED + tuple(sorted(reads[one["folder"]]))
        relevant = set().union(*(inputs[r["test"]][1] for r in members))
        held = [p for p in changed if suite_covers_path(names, p) or p in relevant]
        removed = any(not (root / p).is_file() for p in held)
        if selection == whole:
            held = sorted(set(held) | unknown)
            lines.append("unresolved canon reach, widening " + one["folder"])
        for row in members:
            node = row["test"]
            identity = runner_identity(node)
            fingerprint, paths = inputs[node]
            old = before.get(node, {})
            owed = identity in wanted if wanted is not None else (
                selection in (fresh, whole) or removed or changed_paths & paths or (design and old)
                or (row.get("repository") and changed_paths and old.get("inputs") != fingerprint))
            if not owed:
                continue
            selected.setdefault(row["file"], []).append(row)
            if identities[identity] != 1:
                problems.append((TEST_REPORT_RULE, "ambiguous test identity: " + identity))
            try:
                decision = test_decision("Test Result Reuse", "Action", {
                    "Fresh run requested?": full,
                    "Pass verified?": pass_applies(run, old, fingerprint, identity, parsed),
                    "Later attempt in doubt?": old.get("status") in ("pending", "failed")
                }, ("reuse", "execute"))
            except TestDecisionError as error:
                return "", [(TEST_RUN_RULE, str(error))]
            if decision == "reuse":
                continue
            due.setdefault(row["file"], []).append(row)
            reason = ("full request" if full else "no previous result" if not old
                      else "previous " + str(old.get("status")) if old.get("status") != "passed"
                      else "changed inputs" if old.get("inputs") != fingerprint else "unverifiable evidence")
            state[node] = {"status": "pending", "inputs": fingerprint, "reason": reason}
        if held or full or any(name in selected for name in one["tests"]):
            called.append((one, held))
    try:
        folder_checks = test_decision("When Script Tests Run", "Run folder checks", {
            "Tests changed?": bool(under_tests), "Tested script covered?": bool(called)}, ("true", "false"))
    except TestDecisionError as error:
        return "", [(TEST_RUN_RULE, str(error))]
    if full and not selected:
        problems.append((TESTS_RULE, "the requested full run collected no cases"))
    if wanted is not None and wanted - set(identities):
        problems.append((TESTS_RULE, "missing assigned cases: " + ", ".join(sorted(wanted - set(identities)))))
    problems.extend(lost_coverage(root, changed, sets, design))
    if rows is not None:
        for node in set(state) - set(inputs):
            del state[node]
    if due or state != before:
        write_results(run, state)
    revision = audit["manifest"]["revision"] if audit else (
        evidence_revision(root) if due else None)
    processes, threads = run_size(*machine())

    def run_file(numbered):
        n, rel = numbered
        folder = run / ("run-%d" % n)
        nodes = [r.get("selection", rel + "::" + r["test"].split("::", 1)[1]) for r in due[rel]]
        args = [rel] if len(nodes) == len(found_in[rel]) else nodes
        return run_pytest(root, folder, args + ["-q", "-o", "junit_suite_name=" + revision,
                                               "--junitxml", str(folder / TEST_REPORT)], threads), folder / TEST_REPORT

    found_in = {rel: [r for r in rows if r["file"] == rel] for one, _ in called for rel in one["tests"]} if rows is not None else {}
    none_found = {rel for rel, found in found_in.items() if not found}
    test_files = sorted(due)
    with concurrent.futures.ThreadPoolExecutor(max_workers=processes) as at_once:
        ran_tests = list(at_once.map(run_file, enumerate(test_files)))
    gave, joined = dict(zip(test_files, ran_tests)), ET.Element("testsuites", {"name": "the tests"})
    current = case_inputs(root, sets, rows or []) if due else inputs
    for one, held in called:
        lines += ["the tests of %s, run for %s" % (one["script"], ", ".join(held))]
        if not one["tests"]:
            problems.append((TESTS_RULE, "%s holds no file of tests" % one["folder"]))
        for rel in one["tests"]:
            if rel in none_found:
                problems.append((TESTS_RULE, "%s holds no test the runner finds" % rel))
                continue
            if rel not in gave:
                continue
            ran, report_at = gave[rel]
            cases, suite = read_test_report(report_at)
            lines.append("$ python -B -m pytest %s" % rel)
            if len(due[rel]) != len(found_in[rel]):
                lines.extend("  selected " + r["test"] for r in due[rel])
            if cases is None:
                said = (ran.stdout + ran.stderr).decode("utf-8", "replace").replace("\r\n", "\n").strip().split("\n")
                lines += ["  " + l for l in said[-8:] if l.strip()] + ["exit %d" % ran.returncode]
                problems.append((TEST_REPORT_RULE, "%s could not be run: %s, exit %d" % (rel, suite, ran.returncode)))
                continue
            failed = [c for c in cases if c["outcome"] == "failed"]
            lines.append("  %d test%s, %d failed" % (len(cases), "" if len(cases) == 1 else "s", len(failed)))
            for c in failed:
                lines += ["  FAILED %s" % c["test"]] + ["    " + l for l in c["said"].split("\n")[:12]]
                problems.append((TESTS_RULE, "%s holds a test that fails: %s" % (rel, c["test"])))
            for case in cases:
                if case["outcome"] == "skipped":
                    lines.append("  SKIPPED " + case["test"])
                    problems.append((TESTS_RULE, "%s holds a selected test that was skipped: %s" % (rel, case["test"])))
            if not cases:
                problems.append((TESTS_RULE, "%s holds no test the runner finds" % rel))
            elif ran.returncode and not failed:
                problems.append((TESTS_RULE, "%s could not be run whole, exit %d" % (rel, ran.returncode)))
            expected = {runner_identity(r["test"]): r["test"] for r in due[rel]}
            actual = {c["test"]: c["outcome"] for c in cases}
            original = report_at.read_bytes()
            key = result_digest(original)
            atomic_result(run / "evidence" / (key + ".xml"), original)
            valid = (len(cases) == len(actual) and set(expected) == set(actual)
                     and all(s.get("name") == revision for s in suite.iter("testsuite"))
                     and (ran.returncode == 0 or ran.returncode == 1 and failed))
            if not valid:
                problems.append((TEST_REPORT_RULE, rel + ": ambiguous, incomplete or unexpected pytest results"))
            for identity, node in expected.items():
                if inputs.get(node) != current.get(node):
                    problems.append((TEST_REPORT_RULE, "inputs changed while running " + node))
                elif valid:
                    state[node].update(xml=key, revision=revision, status=actual[identity])
            for element in ([suite] if suite.tag == "testsuite" else list(suite)):
                # Only the diagnostic aggregation is grouped by source file.
                element.set("name", rel)
                joined.append(element)
        if rows is not None:
            problems += coverage_problems(root, one, rows, script_check_records(root))
        lines.append("")
    if folder_checks == "true":
        problems += tests_folder_problems(root, rows)
        lines.append("the checks of %s as a whole were made" % TEST_FOLDER)
    if sets or under_tests:
        if due:
            write_results(run, state)
        clear_run(run, keep=(TEST_RUN_TURN, TEST_REPORT, "evidence"))
        if test_files:
            for total in ("tests", "failures", "errors"):
                joined.set(total, str(sum(int(s.attrib.get(total) or 0) for s in joined)))
            if len(joined) and all(state[r["test"]]["status"] != "pending" for group in due.values() for r in group):
                atomic_result(run / TEST_REPORT, ET.tostring(joined, encoding="utf-8", xml_declaration=True))
                lines.append("the run's report: %s/%s" % (rel_to(run, root), TEST_REPORT))
        if selected:
            executed = sum(map(len, due.values()))
            reused = sum(map(len, selected.values())) - executed
            lines.append("%s: %d executed, %d reused in %.2fs" % (
                "full" if full else "targeted", executed, reused, time.monotonic() - started))
            for group in selected.values():
                for row in group:
                    node = row["test"]
                    record = state[node]
                    if row not in due.get(row["file"], ()):
                        lines.append("  reused %s from %s" % (node, record["xml"]))
                    else:
                        status = record["status"]
                        lines.append("  %s %s (%s)" % ("passed" if status == "passed" else "outstanding " + status,
                                                       node, record["reason"]))
                        if before.get(node, {}).get("status") == "failed" and status == "passed":
                            lines.append("  previous failure now passes: " + node)
    if audit:
        publish_audit_results(run, audit, selected, state)
    tree = scope_tree(root)
    named = [one["files"] for one in sets if one["files"] is not None]
    # a script of the canon a leaf names, the tests' own code, which a scope above the leaves names, aside
    untested = [p for p in changed if p.endswith(SCRIPTS) and not is_working_file(p) and CANON_SPECS in tree.scopes_of(p)
                and tree.is_leaf(tree.scope_naming(p))
                and not any(suite_covers_path(files, p) for files in named)]
    lines += ["no set of tests names %s" % p for p in untested]
    if not lines:
        lines = ["no changed file is a file of a script holding tests"]
    return "\n".join(lines).rstrip("\n") + "\n", problems


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § A Path Given to the Tests
def check_tests(value):
    """--check-tests [FILE ...]: reconcile the cases affected by the given project changes, or by those selection_source
    gives where no path is given. Refuse invalid paths before executing tests.
    A deleted file counts as changed. Return 1 on refusal, a failed check or an unpassed case, else 0."""
    root = repo_root()
    try:
        source = selection_source(root, value, os.environ.get("SPEC_OF_RECORD_AUDIT_REPORT"))
    except TestDecisionError as error:
        return report("check-tests, not run", [(TEST_RUN_RULE, str(error))])
    if source == "assignment":
        return audit_tests(root, Path(os.environ["SPEC_OF_RECORD_AUDIT_REPORT"]).resolve())
    if source == "paths":
        changed = {rel_to(v, root) for v in value}
    elif source == "all":
        changed = set(revision_paths(root))
    else:
        changed = {p for p in uncommitted_changes(root) if not is_working_file(p)}
    # each path given is decided before any test runs, a refused one named with its reason and no test run, so a run
    # asked about what it cannot test never reads as a pass; a path the change deleted is a change
    if value:
        changes, top = set(uncommitted_changes(root)), Path(root).resolve()
        # a file of the project is a regular file standing under its root: a folder, or a file outside the project,
        # names none, and a path the change deleted names a change
        in_project = lambda p: not Path(p).is_absolute() and (top / p).resolve().is_relative_to(top) and (top / p).is_file()
        refused = []
        reasons = {"refused as a working file": "it is a working file, which holds no script's file",
                   "refused as naming neither a file nor a change":
                       "it names neither a file of the project nor a change against the last commit"}
        for p in sorted(changed):
            try:
                decision = test_decision("A Path Given to the Tests", "The Path", {
                    "A working file?": is_working_file(p), "A file of the project?": in_project(p),
                    "A change against the last commit?": p in changes
                }, (*reasons, "taken as a changed file"))
            except TestDecisionError as error:
                return report("check-tests, not run", [(TEST_RUN_RULE, str(error))])
            if decision in reasons:
                refused.append((p, reasons[decision]))
        if refused:
            return report("check-tests, not run", [(p, "refused: %s, so no test is run (%s)" % (why, TEST_RUN_RULE))
                                                         for p, why in refused])
    output, problems = tests_run(root, changed)
    print("== check-tests, over %d changed file%s\n%s" % (len(changed), "" if len(changed) == 1 else "s", output))
    for rule, problem in problems:
        print("%s\n  %s" % (rule, problem))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run
def show_test_coverage(value):
    """--show-test-coverage: for every script of the skills, a registered skill's entry script and each script holding a
    set of tests, what no test holds where it passes, or none where it reports: each action the script states, each
    Script Check it carries out, and each section its skill's table enforces that a unit of its files cites. A script
    holding no tests is shown too. It says of a script stating no actions in the home's form that its actions cannot be
    read. It runs no test; -> 0 whatever it shows, and 2 where the runner cannot find the tests."""
    root = repo_root()
    sets, records = script_test_suites(root), script_check_records(root)
    rows = []
    if sets:
        # it runs no test, so it takes no turn: it collects within a folder of its own the system makes outside the
        # project and removes that folder alone, so no run's clean-up reaches it, it clears nothing of a run's and it
        # leaves the project's files as they stood
        own = Path(tempfile.mkdtemp(prefix="spec-of-record-coverage-"))
        try:
            rows, why = collect_test_links(root, own)
        finally:
            shutil.rmtree(own, ignore_errors=True)
        if why:
            sys.stderr.write("--show-test-coverage: %s\n" % why)
            return 2
    print("== show-test-coverage")
    scripts = [(one["script"], one["files"] or (), one["actions_in"], [r for r in rows if r["file"].startswith(one["folder"] + "/")], True) for one in sets]
    held = [files for _, files, _, _, _ in scripts]
    for skill in skill_dirs(root):
        entry = ".ai/skills/%s/scripts/%s.py" % (skill, skill)
        if (root / entry).is_file() and not any(suite_covers_path(files, entry) for files in held):
            scripts.append((skill, (".ai/skills/%s/scripts/" % skill,), entry, [], False))
    unheld = 0
    for script, files, actions_in, mine, suite in scripts:
        actions = stated_actions(root, actions_in) if actions_in else None
        checks = held_by_script(files, records)
        missing = []
        enforced = table_enforced(root, files, missing)
        sections = sorted(p for p in check_units(root, files, enforced) if p not in records)
        print("%s: %s, %d test%s" % (script, "a set of tests" if suite else "no tests", len(mine), "" if len(mine) == 1 else "s"))
        for message in missing:
            print(f"  {message}")
        if actions is None:
            print("  its actions cannot be read: %s states none in the form of %s" % (actions_in or "no file", TEST_ACTIONS_NAME))
        for name, way in held_both_ways((actions or []) + checks + sections, mine):
            unheld += 1
            what = "action" if name in (actions or []) else "section" if name in sections else "Script Check"
            print("  %s %s: held by no test where it %s" % (what, name, way))
    print("%d not held\n" % unheld)
    return 0


def show_test_times(value):
    """--show-test-times: each test of the last run of the tests with its result and its time, the slowest
    first, read from the run's report. The run is the design's where SPEC_OF_RECORD_TEST_DESIGN names one, else the
    project's; -> 0, and 2 where no report in the registered schema stands or the design is not found."""
    from spec_text import TEST_REPORT, TEST_RUN
    owner = os.environ.get("SPEC_OF_RECORD_TEST_DESIGN")
    run, shown = test_run_folder(repo_root()), TEST_RUN
    if owner:
        design = design_file(owner)
        if design is None:
            return 2
        run = design_folder(design) / "tests"
        shown = rel_to(run, repo_root())
    cases, why = read_test_report(run / TEST_REPORT)
    if cases is None:
        sys.stderr.write("--show-test-times reads %s/%s: %s\n" % (shown, TEST_REPORT, why))
        return 2

    def seconds(case):
        try:
            return float(case["time"].replace(",", ""))
        except ValueError:
            return 0.0
    print("== show-test-times, %d test%s" % (len(cases), "" if len(cases) == 1 else "s"))
    for case in sorted(cases, key=seconds, reverse=True):
        print("%8.2f s  %-7s %s" % (seconds(case), case["outcome"], case["test"]))
    print()
    return 0


def self_review_output(root, design, design_text):
    """-> the output of the design script's checks the self-review runs for its phase, under a Review Basis line while the
    proposal or the steps are reviewed. Before the apply they are --check-cited-headings, --check-scope and, once the
    steps are drafted and the design records Retired Phrases, --show-reach. At the apply they are --check-constructs on
    each changed file holding a construct, --check-work, --check-retired-wording and, where version control lists the
    files changed, --check-changed-files, a line saying so where none does. Stamping an applied self-review adds the
    output of tests_run."""
    unlisted = False
    value = str(design)
    if not over_applied(log_entries(design_text)):
        runs = [("--check-cited-headings", check_cited_headings, value), ("--check-scope", check_scope_of_steps, value)]
        if review_stage(design_text) != "proposal" and retired_phrases(design_text):
            runs.append(("--show-reach", show_reach, value))
    else:
        commit = last_commit(root)
        changes = work_changes(root, commit)[0] if commit else {}
        text_of = spec_texts(root)
        runs = [("--check-constructs", check_constructs, str(root / p)) for p in sorted(changes)
                if p in text_of and any(constructs.declarations(strip_fences(text_of[p]), sections(text_of[p])))]
        runs += [("--check-work", check_work, value), ("--check-retired-wording", check_retired_wording, value)]
        unlisted = git_changes() is None
        if not unlisted:
            runs.append(("--check-changed-files", check_changed_files, value))
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        stage = review_stage(design_text, self_review=True)
        if stage in ("proposal", "steps"):
            print("Review Basis: " + review_basis(design_text, stage))
        for flag, run, arg in runs:
            print("$ %s %s" % (flag, rel_to(arg, root)))
            print("exit %d\n" % run(arg))
        if unlisted:
            print("--check-changed-files not run: no version control lists the files changed\n")
    return out.getvalue()


def with_script_output(raw, output):
    """-> a self-review's report text with its Script Output part replaced by output, or added where the form orders
    it."""
    lines = raw.replace("\r\n", "\n").rstrip("\n").split("\n")
    fence = "`" * max([3] + [len(m[1]) + 1 for m in re.finditer(r"^\s*(`{3,})", output, re.M)])
    part = ["## Script Output", "", fence + "text"] + output.rstrip("\n").split("\n") + [fence]
    secs = sections("\n".join(lines))
    order = [p for p, _, _, _ in report_parts()]
    if "Script Output" in secs:
        h, end = secs["Script Output"]
        before, after = lines[:h], lines[end:]
    else:
        later = order[order.index("Script Output") + 1:] if "Script Output" in order else []
        at = min((secs[p][0] for p in later if p in secs), default=None)
        before, after = lines[:at], lines[at:] if at is not None else []
    return "\n\n".join(block for block in ("\n".join(before).strip("\n"), "\n".join(part),
                                          "\n".join(after).strip("\n")) if block) + "\n"


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Plans
def report_of(value):
    """-> (design, kind, count) of a report at its path in a design's folder,
    `.ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md`, its design `.ai/plans/<skill-name>/<design>.md`; or None."""
    path = Path(value).resolve()
    if len(path.parents) < 6 or not path.stem.isdigit() or path.parents[1].name != "reports" or path.parents[4].name != "tmp":
        return None
    design = path.parents[5] / "plans" / path.parents[3].name / (path.parents[2].name + ".md")
    return (design, path.parent.name, int(path.stem)) if design.is_file() else None


def check_handed_back(value):
    """Check the cold part of a review or research report before settlement. Replay searches,
    validate findings and assignment coverage, and display changes to earlier contributions.
    Tell a research report what it was pointed at and did not read. Write no file. Return 0 on success, 1 for problems or 2 for an invalid invocation."""
    root = repo_root()
    found = report_of(value) if Path(value).is_file() else None
    if found is None or found[1] not in REVIEWS + (JUDGMENT,):
        sys.stderr.write("--check-handed-back takes a review's or a handed-off judgment's report at its path in a design's "
                         "folder, .ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    design_text = read(design).replace("\r\n", "\n")
    rep = read_report(read(Path(value)))
    issues = handed_back_problems(root, design, kind, n, value)
    if not issues and (rep["records"]["Read Assessments"] or rep["records"][COMPARISONS]):
        show_replacements(design, design_text, rep, rel_to(value, root))
    if kind == JUDGMENT:
        for line in left_unread(root, rep, rel_to(design, root), kept_changes(root, design_text)):
            print(line)
    return report("check-handed-back " + rel_to(value, root), issues)


def show_replacements(design, text, candidate, path):
    """Describe every change to a contribution, including a retirement or a split completed later."""
    plan = read_plan(text)
    evidence, _, _ = admitted_research(design, text, plan)
    entries = log_entries(text)
    reports = [(rel_to(report_file(design, entries[i][0], entries[i][1]), repo_root()),
                load_report(design, entries[i][0], entries[i][1])) for i in binding(entries, design)
               if entries[i][0] == JUDGMENT]

    def collect(answers):
        result = {}
        for answer in answers:
            combine_answer(result, (answer.area, answer.goal), names_of_text(answer.verdict["Impact"]), answer.path)
        return result

    def describe(item):
        if item is None:
            return "no contribution"
        impacts, sources = item
        return ", ".join(sorted(impacts)) + " in " + ", ".join(sorted(report_set(sources)))

    if has_research_inputs(reports, design, text):
        history = research_history(design, text, plan, reports)
        previous = collect(history.answers.values()) or evidence.copy()
        if input_mark(candidate):
            replay_research(plan, [(path, candidate)], input_folder(design), history)
        else:
            ctx = research_context(design, text, repo_root())
            work = research_work(design, text, history, ctx, candidate=(path, candidate))
            work.assign(path, candidate)
        evidence = collect(history.effective())
        for task in sorted(history.open.values(), key=lambda t: t.key()):
            for ref in sorted(task.missing()):
                print("still due for %s at %s: %s" % (task.goal, cite(task.area), ref))
    else:
        fold_verdicts(plan, reports, evidence)
        previous = evidence.copy()
        fold_verdicts(plan, [(path, candidate)], evidence)
    pairs = previous.keys() | evidence.keys()
    for area, goal in sorted(pairs, key=lambda pair: (cite(pair[0]), pair[1])):
        before, after = previous.get((area, goal)), evidence.get((area, goal))
        if before and before != after:
            print("%s for %s: %s -> %s" % (cite(area), goal, describe(before), describe(after)))
    for area in sorted({a for a, _ in pairs}, key=cite):
        old = set().union(*(v[0] for v in at_place(previous, area).values())) - {"none"}
        new = set().union(*(v[0] for v in at_place(evidence, area).values())) - {"none"}
        if old - new:
            print("%s loses %s" % (cite(area), ", ".join(sorted(old - new))))


def folder_files(root, folder):
    """-> the files beneath a folder, each by its path from root: those version control tracks or does not ignore or,
    where root is under no version control, each file standing there."""
    listed = tracked(root, others=True)
    if listed is None:
        base = Path(root) / folder
        listed = {p.relative_to(root).as_posix() for p in base.rglob("*") if p.is_file()} if base.is_dir() else set()
    return sorted(p for p in listed if p.startswith(folder.rstrip("/") + "/"))


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments
def left_unread(root, rep, design_rel, kept=()):
    """-> [line]: what a report of research was pointed at and did not read, told as it is handed back and as it is
    taken up, and no problem of the report. Each file beneath a folder its Assignments hold that has no verdict for a
    goal the folder was assigned, a verdict on any Area in the file counting; such a file whose text cannot be read,
    which is owed none; and each other assigned place that neither stands in its Reads nor lies in an Area. The folder
    itself is never read and takes no line."""
    fields = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}
    direct = fields.get("Assignments", "")
    reads = place_list(fields.get(OWN_READING, ""))
    areas, judged = [], {}
    for a in rep["records"]["Read Assessments"]:
        p = place_of(a.get("Area", ""))
        if p:
            areas.append(p)
            judged.setdefault(p[0], set()).update(v.get("Goal", "") for v in assessment_verdicts(a))
    out = []
    for item in direct if isinstance(direct, list) else []:
        rec = as_record(item)
        place, goals = place_of(rec.get("Place", "")), names_of_text(rec.get("Goals", ""))
        if not place or place[0] == design_rel:
            continue
        if place[1] is not None or place[2] is not None or not (Path(root) / place[0]).is_dir():
            if place not in reads and not covered(areas, place):
                held = evidence_fingerprint(root, (place[0], place[1], None), kept)
                out.append("%s, a place its Assignments hold, was not read%s"
                           % (cite(place), "" if held else ": no text can be read there"))
            continue
        for path in folder_files(root, place[0]):
            missing = [g for g in goals if g not in judged.get(path, ())]
            if not missing or path == design_rel:
                continue
            file = cite((path, None, None))
            if text_at(root, path, kept) is None:
                out.append("%s, a file of the folder %s its Assignments hold, cannot be read as text, and is owed no verdict"
                           % (file, cite(place)))
            else:
                out.append("%s, a file of the folder %s its Assignments hold, has no verdict for %s"
                           % (file, cite(place), ", ".join(missing)))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def handed_back_problems(root, design, kind, n, value):
    """-> [(rule, message)]: a review's or a handed-off judgment's report as its cold agent hands it back or the
    builder takes it up, its parts held to their form, its Searches run, and no part held that the builder or the
    design script writes. The two readings of a cold agent's parts read alike, and no check after the take-up makes
    this one again."""
    design_text = read(design).replace("\r\n", "\n")
    rep = read_report(read(Path(value)))
    ctx = report_context(root, design, design_text, kind, n, log_entries(design_text), reviewer=True)
    problems = form_problems(rep, ctx, report_types(), report_parts())
    if rep["in_form"]:
        problems += layout_problems(rep, root) + places_problems(rep, report_types()) + search_problems(rep, ctx)
        if report_ending(rep) != CUT_SHORT:
            problems += [(PLACES_RULE, p) for p in unresolved_places(root, design_text, report_places(rep), search_commits(rep))]
            problems += quoted_problems(root, design_text, rep)
        named = named_reports(design, ctx["entries"], root)
        problems += reads_assessed_problems(rep, ctx) + anchor_problems(rep, ctx)
        problems += key_problems(rep, ctx, named, handed_back=True)
        problems += cause_problems(rep, ctx, design, ctx["entries"], named)
        if rep["records"][COMPARISONS] and (kind != JUDGMENT or not modern_research(rep)):
            problems.append((CAUSE_RULE, "a comparison requires a research assignment"))
        elif not problems and kind == JUDGMENT and modern_research(rep):
            try:
                check_research_return(design, rel_to(value, root), rep)
            except (OSError, ValueError) as exc:
                problems.append((CAUSE_RULE, str(exc)))
        problems += [(COLD_PARTS_KEPT, "a part its cold agent does not write, the builder's or the design script's: " + p)
                     for p, _ in rep["parts"] if p in BUILDER_PARTS]
    return problems


PLACES_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]"
QUOTED_RULE = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]"
COLD_PARTS_KEPT = "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]"


def part_texts(text):
    """-> {part: [its lines, trailing blank lines dropped]} of a report: its Title, the lines from its title to its first
    part's heading, and each part, its heading among its lines."""
    lines = text.replace("\r\n", "\n").split("\n")
    heads = sorted((h, lineage) for lineage, (h, _) in sections(text).items() if " § " not in lineage)
    out = {}
    bounds = [(0, "Title")] + [(h, p) for h, p in heads]
    for k, (h, p) in enumerate(bounds):
        end = bounds[k + 1][0] if k + 1 < len(bounds) else len(lines)
        part = [l.rstrip() for l in lines[h:end]]
        while part and not part[-1]:
            part.pop()
        out[p] = part
    return out


def fingerprint(lines):
    """-> the SHA-256 of lines joined by line feeds, as UTF-8."""
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


EVIDENCE_MARK = re.compile(r"^- Evidence for (`.+`): ([0-9a-f]{64})$")


def evidence_marks(rep):
    lines = part_texts(rep["text"]).get(HAND_BACK, [])
    return {place_of(match[1]): match[2] for line in lines if (match := EVIDENCE_MARK.fullmatch(line))}


def hand_back_part(text, kind, root=None, kept=()):
    """-> the Hand-back part's lines for a report as its cold agent handed it back: a fingerprint of each part it wrote,
    in the report's order, a review's Searches with the count of the lines it covers. For a handed-off judgment given
    the project's root, a line follows for each place it assessed or read as context, holding the fingerprint of that
    place's text, read from the last commit for a path in kept, the changes standing outside an apply."""
    out = ["## " + HAND_BACK, ""]
    for p, lines in part_texts(text).items():
        if p not in REVIEWER_PARTS:
            continue
        if p == "Searches" and kind in REVIEWS:
            out.append("- %s: %s, %d lines" % (p, fingerprint(lines), len(lines)))
        else:
            out.append("- %s: %s" % (p, fingerprint(lines)))
    if kind == JUDGMENT and root is not None:
        places = {}
        for assessment in read_report(text)["records"]["Read Assessments"]:
            places[place_of(assessment.get("Area", ""))] = None
            for verdict in assessment_verdicts(assessment):
                places.update(dict.fromkeys(place_list(verdict.get("Context"))))
        for area in places:
            digest = evidence_fingerprint(root, area, kept) if area else None
            if digest:
                out.append("- Evidence for %s: %s" % (cite(area), digest))
    return out


def fingerprinted(texts):
    """-> {part: the count of its lines its fingerprint covers, or None where it covers the part whole} for each part a
    report's Hand-back holds a fingerprint of; texts as part_texts gives a report's parts."""
    found = (FINGERPRINT.match(line.strip()) for line in texts.get(HAND_BACK, [])[1:])
    return {m["part"]: int(m["n"]) if m["n"] else None for m in found if m}


# @canon-spec specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part
def cold_lines(rep, kind):
    """-> the 0-based lines of a review's or a handed-off judgment's report that its cold agent wrote, which each check
    made after the take-up passes over: each part its Hand-back holds a fingerprint of, from its heading to the next
    part's, the Title from the report's first line, and a review's Searches over the lines its fingerprint covers
    alone, so the builder's own Searches after them are held. A report holding no Hand-back, one logged before the
    part or one not yet taken up, which cold_parts_problems refuses, gives each part a cold agent writes. A report the
    builder writes alone gives no line."""
    if kind not in REVIEWS + (JUDGMENT,) or not rep["in_form"]:
        return frozenset()
    texts = part_texts(rep["text"])
    counts = fingerprinted(texts) if HAND_BACK in texts else dict.fromkeys(texts)
    starts = sorted([(0, "Title")] + [(h, p) for p, h in rep["parts"]])
    out = set()
    for k, (h, part) in enumerate(starts):
        if part in REVIEWER_PARTS and part in counts:
            end = starts[k + 1][0] if k + 1 < len(starts) else len(rep["lines"])
            out |= set(range(h, end if counts[part] is None else min(end, h + counts[part])))
    return frozenset(out)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def unmatched_cold_parts(texts):
    """-> [(rule, message)]: each part of a report taken up that no longer matches the fingerprint its Hand-back holds
    of it, changed or removed since the take-up, a review's Searches matched over the lines its fingerprint covers, so
    the builder's own Searches after them aside; texts as part_texts gives a report's parts."""
    out = []
    for line in texts.get(HAND_BACK, [])[1:]:
        m = FINGERPRINT.match(line.strip())
        now = texts.get(m["part"]) if m else None
        if m and now is None:
            out.append((COLD_PARTS_KEPT, "the %s part its cold agent handed back is removed" % m["part"]))
        elif m and fingerprint(now[:int(m["n"])] if m["n"] else now) != m["sha"]:
            out.append((COLD_PARTS_KEPT, "the %s part no longer holds what its cold agent handed back" % m["part"]))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def cold_parts_problems(rep, kind):
    """-> [(rule, message)]: a report a cold agent wrote, taken up by the builder: a Hand-back holding a fingerprint of
    each part the cold agent wrote, each part still matching it, as unmatched_cold_parts reads them, and no part the
    cold agent writes added after the take-up. A review's Searches are the one part both hands write: where its
    reviewer handed none back, the Hand-back holds no fingerprint of them, and the part the builder then adds holds the
    builder's Searches alone."""
    texts = part_texts(rep["text"])
    if HAND_BACK not in texts:
        return [(COLD_PARTS_KEPT, "it holds no Hand-back part: a report a cold agent wrote is taken up by "
                                  "--take-up-report before the builder writes its parts")]
    lines = [line.strip() for line in texts[HAND_BACK][1:] if line.strip()]
    held = {m["part"] for m in map(FINGERPRINT.match, lines) if m}
    out = [(COLD_PARTS_KEPT, "a Hand-back line that is no part's fingerprint: " + line) for line in lines
           if not FINGERPRINT.match(line) and not (kind == JUDGMENT and (EVIDENCE_MARK.fullmatch(line) or INPUT_MARK.fullmatch(line)))]
    out += unmatched_cold_parts(texts)
    for p in texts:
        if p in REVIEWER_PARTS and p not in held and not (p == SEARCHES_PART and kind in REVIEWS):
            out.append((COLD_PARTS_KEPT, "a part its cold agent writes, added after the builder took the report up: " + p))
    return out


# @canon-spec specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow
def cleared_report(text, kind):
    """-> a report's text holding the parts its cold agent wrote alone, every part the builder and the take-up wrote
    cleared: its Hand-back, its Script Output, its Causes, its Settlement, and the builder's Searches, those after a
    review's and the whole of a Searches part its reviewer handed none of."""
    texts, lines = part_texts(text), []
    counts = fingerprinted(texts)
    for p, held in texts.items():
        # a part the Hand-back holds no fingerprint of is none the cold agent wrote, where a Hand-back stands
        if p in REVIEWER_PARTS and (p in counts or not counts):
            lines += held[:counts.get(p)] + [""]
    return "\n".join(lines).rstrip("\n") + "\n"


# @canon-spec specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow
def returned_report(root, design, kind, n, path):
    """-> [(rule, message)] where a part the cold agent wrote of a review's or a handed-off judgment's report taken up
    no longer matches the fingerprint the take-up wrote of it, changed or removed since, the report then written back
    cleared of every part the builder and the take-up wrote, so it goes back to its cold agent; [] where each such part
    matches, the report left as it stands, with the builder, whatever a check refuses it for. It reads the report
    alone, and runs no Search and no check of the hand-back again, so nothing the files have come to hold since the
    take-up returns a report. A report whose entry the log holds already is never returned, since the return comes
    before its entry is appended."""
    if kind not in REVIEWS + (JUDGMENT,) or not path.is_file():
        return []
    if any(k == kind and m == n for k, m, _ in log_entries(read(design).replace("\r\n", "\n"))):
        return []
    text = read(path).replace("\r\n", "\n")
    refused = unmatched_cold_parts(part_texts(text))
    if not refused:
        return []
    path.write_text(cleared_report(text, kind), encoding="utf-8")
    return refused + [(REPORT_WORKFLOW, "%s goes back to its cold agent, every part the builder and the take-up wrote "
                                        "cleared: the cold agent puts the refused part right and hands it back" % rel_to(path, root))]


REPORT_WORKFLOW = "specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow"


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def take_up_report(value):
    """--take-up-report REPORT: the builder takes up a review's or a handed-off judgment's report its cold agent handed
    back. The hand-back check is run again and a report of research is told what it was pointed at and did not read.
    Where the check passes, the report's Hand-back part is written, a fingerprint of each part the cold agent wrote.
    A research report already taken up and not yet settled is held to those fingerprints instead, its replacements shown and nothing
    written; -> 0 where the report is taken up, now or before, 1 where it reports, writing nothing, 2 for a usage error."""
    root = repo_root()
    found = report_of(value) if Path(value).is_file() else None
    if found is None or found[1] not in REVIEWS + (JUDGMENT,):
        sys.stderr.write("--take-up-report takes a review's or a handed-off judgment's report at its path in a design's "
                         "folder, .ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    existing = read_report(read(Path(value)))
    if kind == JUDGMENT and research_report(existing) and HAND_BACK in dict(existing["parts"]):
        problems = cold_parts_problems(existing, kind)
        if not problems and "Settlement" not in dict(existing["parts"]):
            show_replacements(design, read(design), existing, rel_to(value, root))
            return report("take-up-report " + rel_to(value, root), [])
    problems = handed_back_problems(root, design, kind, n, value)
    if problems:
        return report("take-up-report, not taken up " + rel_to(value, root), problems)
    text = read(Path(value)).replace("\r\n", "\n").rstrip("\n")
    candidate = read_report(text)
    if candidate["records"]["Read Assessments"] or candidate["records"][COMPARISONS]:
        try:
            show_replacements(design, read(design), candidate, rel_to(value, root))
        except (OSError, ValueError) as exc:
            return report("take-up-report, not taken up " + rel_to(value, root), [(CAUSE_RULE, str(exc))])
    kept = kept_changes(root, read(design)) if kind == JUDGMENT else []
    if kind == JUDGMENT:
        for line in left_unread(root, candidate, rel_to(design, root), kept):
            print(line)
    hand_back = hand_back_part(text, kind, root, kept)
    if kind == JUDGMENT and modern_research(candidate):
        try:
            key = check_research_return(design, rel_to(value, root), candidate, publish=True)
        except (OSError, ValueError) as exc:
            return report("take-up-report, not taken up " + rel_to(value, root), [(CAUSE_RULE, str(exc))])
        hand_back.append("- Research inputs = " + key)
    Path(value).write_text(text + "\n\n" + "\n".join(hand_back) + "\n", encoding="utf-8")
    return report("take-up-report " + rel_to(value, root), [])


def check_settled_report(value):
    """--check-settled-report REPORT: a check's report at its path in a design's folder, once settled, held to every
    check --stamp-settled-report holds it to as it validates the report, a self-review's not yet logged read with the
    Script Output it would write into it but for the tests' run; writes no file and runs no test; -> 1 where it
    reports, 0 where it reports nothing, 2 for a usage error."""
    root = repo_root()
    found = report_of(value) if Path(value).is_file() else None
    kinds = log_type()[2]
    if found is None or not report_fields(kinds.get(found[1], ())):
        sys.stderr.write("--check-settled-report takes a check's report at its path in a design's folder, "
                         ".ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    text = read(design).replace("\r\n", "\n")
    # a self-review's report read with the Script Output its validation would write into it, unless the log holds its
    # entry
    logged = any(k == kind and m == n for k, m, _ in log_entries(text))
    output = self_review_output(root, design, text) if kind == "self-review" and not logged else None
    problems, _ = entry_report_problems(root, design, text, kind, n, script_output=output)
    if problems:
        problems = returned_report(root, design, kind, n, Path(value)) or problems
    return report("check-settled-report " + rel_to(value, root), problems)


# @canon-spec specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp
def report_stamp_files(root, design_text, kind, entries, design=None):
    """-> the paths of the project's files a report's stamp takes in beside its text, report_hash adding the working
    files the stamp covers, a settled judgment's report and a reading's saved assignment.

    For a self-review over applied work, they are each file the design changed, read against the last commit; with no
    commit, each differing from the copy kept as the design entered applying; and with neither, every file of the
    project's revision and each the design declares it changes. The working files are left out, the design and its own
    report among them. For any other report, none."""
    if kind != "self-review" or not over_applied(entries):
        return []
    marker = design_folder(design) / APPLYING_COPY / KEPT_REVISION if design else None
    source = selection_source(root, copy=marker)
    if source == "copy":
        files = files_at(root, marker.read_text(encoding="utf8").strip())
    elif source == "all":
        files = set(revision_paths(root)) | declared_design_changes(design_text)
    else:
        files = design_changes(root, design_text)
    return sorted(p for p in files if not is_working_file(p))


def report_hash(root, report_text, files, judgments=None, report_path=None, digest=None):
    """-> the content hash a report's stamp holds: of the report's text, its stamp's own field left out, and of each file
    given, read as it stands. The hash takes in three things more, each where the caller gives what it is read from: the
    assignment beside report_path, where the report holds a Check Inventory or that file stands; the reports of
    `judgments`, the judgments settled with the round; and `digest`, the digest of the plan."""
    if report_path is not None and (section(report_text, "Check Inventory") or report_path.with_suffix(".assignment.json").is_file()):
        files = [*files, rel_to(report_path.with_suffix(".assignment.json"), root)]
    others = [(p, (Path(root) / p).read_bytes() if (Path(root) / p).is_file() else None) for p in files]
    if judgments is not None:
        others.extend((rel_to(path, root), data) for path, data in judgments.reports.items())
    if digest:
        others.append(("plan", digest.encode()))
    return content_hash(report_text, leave_out=REPORT_STAMPED, leave_out_sections=(), others=others)


def report_stamp(report_text):
    """-> the stamp a report's Settlement holds, or None where it holds none in the stamp's form."""
    m = re.search(r"^\*\*Validated:\*\* (.*?)(?: \\)?$", report_text, re.M)
    return m.group(1).strip() if m and STAMP.match(m.group(1).strip()) else None


def with_report_stamp(report_text, value):
    """-> a report's text with its Settlement's Validated field holding value, opening the Settlement's fields, or with
    no Validated field where value is None."""
    lines = report_text.split("\n")
    held = next((n for n, l in enumerate(lines) if l.startswith("**Validated:**")), None)
    if held is not None:
        follows = lines[held].rstrip().endswith("\\")
        if value is not None:
            lines[held] = "**Validated:** " + value + (" \\" if follows else "")
        else:
            del lines[held:held + (1 if follows or held + 1 >= len(lines) or lines[held + 1].strip() else 2)]
        return "\n".join(lines)
    if value is None:
        return "\n".join(lines)
    head = next((n for title, n in level_two("\n".join(lines)) if title == "Settlement"), None)
    if head is None:
        return "\n".join(lines)
    at = next((n for n in range(head + 1, len(lines)) if lines[n].strip()), len(lines))
    opens_field = at < len(lines) and re.match(r"\*\*[^*]+:\*\*", lines[at])
    lines[at:at] = ["**Validated:** " + value + (" \\" if opens_field else "")] + ([] if opens_field else [""])
    return "\n".join(lines)


def write_report_stamp(path, value):
    """Write a report's stamp into its Settlement, or clear the one it holds where value is None, its line endings
    kept."""
    raw = path.read_bytes().decode("utf-8")
    new = with_report_stamp(raw.replace("\r\n", "\n"), value)
    if new != raw.replace("\r\n", "\n"):
        path.write_bytes((new.replace("\n", "\r\n") if "\r\n" in raw else new).encode("utf-8"))


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def unsuccessful_passes(entries):
    """Recover the current run of nonconverging passes from the persisted design log."""
    count = 0
    seen = set()
    for kind, n, fields in entries:
        if kind in ("post-apply-review", *AUDITS, "passes-choice", "apply"):
            count, seen = 0, set()
        elif kind == "self-review" and n not in seen:
            seen.add(n)
            count = count + 1 if any(int(fields.get(k, 0)) for k in ("Implementation Flaws", "Design Flaws")) else 0
    return count


def proving_fixes(entries):
    """Whether a self-review appended after these entries is a pass proving fixes: one over applied work with an earlier
    self-review of the same apply before it, as is_pass reads it."""
    return over_applied(entries) and is_pass(entries[phase_start(entries, True):])


def finding_texts(value):
    """Read actual field strings, keeping escape sequences in pytest parameter names literal."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        yield from finding_texts(list(value.values()))
    elif isinstance(value, (list, tuple)):
        for part in value:
            yield from finding_texts(part)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
def stamp_settled_report(value):
    """--stamp-settled-report REPORT: makes every check of the settled report, the research binding the design read
    together where its entry is one at which it is read, and stamps the report where none reports anything. The stamp is
    written into the Settlement's Validated field, taking in the text of each file the design's changes hold where the
    tests were run. Where a check reports something, a stamp the report held is cleared.

    For a self-review it writes the output of the checks into the report's Script Output. Over applied work the tests
    run too, but only where every check independent of them passed and no design or implementation flaw remains.

    In a pass proving fixes, a failed test run is kept as a `.failure` record, whose issues the report's findings must
    identify before the pass is accounted for. A pass that ends with a flaw is kept as an `.unsuccessful` receipt, and
    no report is stamped over it until its entry is appended.

    A historical triage is refused; -> 0, or 1 with what was reported, 2 for a usage error."""
    root = repo_root()
    found = report_of(value) if Path(value).is_file() else None
    kinds = log_type()[2]
    if found is None or not report_fields(kinds.get(found[1], ())):
        sys.stderr.write("--stamp-settled-report takes a check's report at its path in a design's folder, "
                         ".ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    path = Path(value)
    if kind in HISTORICAL_TRIAGES:
        sys.stderr.write(f"--stamp-settled-report cannot change a read-only historical triage: {value}\n")
        return 2
    text = read(design).replace("\r\n", "\n")
    entries = log_entries(text)
    if any(k == kind and m == n for k, m, _ in entries):
        sys.stderr.write("--stamp-settled-report takes a report whose entry the log does not hold yet: %s\n" % value)
        return 2

    def refused(rule, message, where=""):
        """Report a problem found before the checks of the report, clearing a stamp it held -> 1."""
        write_report_stamp(path, None)
        return report("stamp-settled-report, not stamped" + where, [(rule, message)])

    digest = review_digest(kind, entries)
    if kind == "self-review" and review_stage(text, self_review=True) == "steps" and digest != plan_digest(text):
        return refused(LOG_RULE, "repeat design-refactor-refine on the current plan")
    try:
        files = report_stamp_files(root, text, kind, entries, design)
    except TestDecisionError as error:
        return refused(TEST_RUN_RULE, str(error))
    receipt = path.with_suffix(".unsuccessful")
    if kind == "self-review" and proving_fixes(entries) and receipt.exists():
        matches = receipt.read_bytes() == report_hash(root, read(path), files).encode()
        message = ("completed unsuccessful pass, append its entry before continuing" if matches
                   else "completed unsuccessful pass changed, restore its original report and inputs")
        return refused(STAMPED_REPORT_RULE, message, " " + rel_to(path, root))
    judgments = round_judgments(design, entries) if kind in REVIEWS else None
    unpassed, output, failure_data = [], None, None
    failure = path.with_suffix(".failure")
    if kind == "self-review":
        output = self_review_output(root, design, text)
        if over_applied(entries):
            try:
                units = stamped_digests(root, design, text, entries, path)
            except (ValueError, OSError) as error:
                return refused(STAMPED_REPORT_RULE, str(error))
            output += "%s\n%s\n" % (STAMPED_UNITS, json.dumps(units, sort_keys=True))
        independent_failed = re.search(r"^exit (?!0$)\d+$", output, re.M)
        if proving_fixes(entries) and failure.is_file():
            try:
                failure_data = json.loads(failure.read_bytes())
                if (failure_data["attempt"] != n or failure_data["inputs"] != report_hash(root, "", files)
                        or not isinstance(failure_data["issues"], list) or not failure_data["issues"]
                        or not all(isinstance(issue, str) for issue in failure_data["issues"])
                        or not isinstance(failure_data["test_output"], str)):
                    raise ValueError("stale failure record")
                output += "$ --check-tests\n" + failure_data["test_output"]
            except (OSError, ValueError, KeyError, TypeError):
                return refused(STAMPED_REPORT_RULE, "restore the original failure record and inputs before retrying")
    problems, rep = entry_report_problems(root, design, text, kind, n,
                                          judgments=judgments, script_output=output)
    failed_pass = False
    if kind == "self-review" and over_applied(entries) and not problems:
        findings = set(last_words(rep).values())
        if independent_failed:
            problems.append((STAMPED_REPORT_RULE, "test-independent checks failed, no tests started"))
        elif findings & {"design flaw", "implementation flaw"}:
            failed_pass = True
            problems.append((STAMPED_REPORT_RULE, "semantic findings remain, no tests started"))
        elif failure_data is not None:
            problems.append((STAMPED_REPORT_RULE, "the unsuccessful attempt must be accounted for before retrying"))
        else:
            input_hash = report_hash(root, "", files)
            reviewed_report = read(path)
            test_output, unpassed = tests_run(root, set(files), design=design)
            output += "$ --check-tests\n" + test_output
            problems, rep = entry_report_problems(root, design, text, kind, n, script_output=output)
            if (files != report_stamp_files(root, text, kind, entries, design)
                    or reviewed_report != read(path) or input_hash != report_hash(root, "", files)
                    or read(design).replace("\r\n", "\n") != text):
                problems.append((STAMPED_REPORT_RULE, "reviewed inputs changed while testing"))
            if unpassed and proving_fixes(entries):
                problems.append((STAMPED_REPORT_RULE, "record the failed case as a finding before logging the unsuccessful pass"))
                atomic_result(failure, json.dumps({
                    "test_output": test_output,
                    "attempt": n, "issues": [why for _, why in unpassed], "inputs": input_hash
                }).encode())
    if output is not None:
        checked = rep["checked_text"]
        path.write_bytes((checked.replace("\n", "\r\n") if b"\r\n" in path.read_bytes() else checked).encode("utf-8"))
    problems = [(rule, "%s: %s" % (rel_to(path, root), msg)) for rule, msg in unpassed] + problems
    if problems:
        write_report_stamp(path, None)
        if failed_pass and proving_fixes(entries):
            print("unsuccessful pass %d over these fixes" % (unsuccessful_passes(entries) + 1))
            if failure_data is not None:
                evidence = list(finding_texts(rep["records"]["Findings"]))
                if not all(any(issue in field for field in evidence) for issue in failure_data["issues"]):
                    problems.append((STAMPED_REPORT_RULE, "the findings must identify each recorded test failure"))
                    return report("stamp-settled-report, not stamped " + rel_to(path, root), problems)
            atomic_result(receipt, report_hash(root, read(path), files).encode())
        return report("stamp-settled-report, not stamped " + rel_to(path, root),
                      returned_report(root, design, kind, n, path) or problems)
    # the field is written before the hash is taken, so the text hashed is the text the appending reads
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    write_report_stamp(path, now + " sha256:" + "0" * 16)
    write_report_stamp(path, now + " " + report_hash(root, path.read_text(encoding="utf-8"), files, judgments, path, digest))
    print("== stamp-settled-report %s\n**Validated:** %s\n" % (rel_to(path, root), report_stamp(path.read_text(encoding="utf-8"))))
    return 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-names-a-stamped-report]
def stamp_problems(root, design_text, kind, entries, path, judgments=None, held=None):
    """Report selection errors or a missing or stale stamp. Hash the same judgment bytes the selector read."""
    if held is None:
        held = path.read_text(encoding="utf-8")
    stamped = report_stamp(held)
    if judgments is not None and judgments.problems:
        return [(LOG_RULE, message) for message in judgments.problems]
    if stamped is not None:
        owner = report_of(path)
        try:
            files = report_stamp_files(root, design_text, kind, entries, owner[0] if owner else None)
        except TestDecisionError as error:
            return [(TEST_RUN_RULE, str(error))]
        if stamped.split(" ")[1] == report_hash(root, held, files, judgments, path, review_digest(kind, entries)):
            return []
    why = "holds no stamp" if stamped is None else "holds a stamp no longer current with it and the files it takes in"
    return [(STAMPED_REPORT_RULE, "%s %s: validate it by --stamp-settled-report before its entry is appended"
             % (rel_to(path, root), why))]


def retired_phrases(text):
    """-> each of a design's retired phrases as (phrase, replacement, [(path, section or None)] it stays right in)."""
    out = []
    for record in records(section(text, RETIRED)) or []:
        f = dict((k, v.strip()) for k, v in record)
        stays = "" if f.get("Stays Right", "none").lower() == "none" else f["Stays Right"]
        out.append((f.get("Phrase", ""), f.get("Replacement", ""), places(stays)))
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def places(value):
    """-> [(path, section or None)] for a Places or a Stays Right value: places separated by semicolons, each a path,
    its section after it, written as the path in backticks then a section sign and the section, as a reference to the
    section, or bare."""
    out = []
    for p in value.split(";"):
        p = p.strip().replace("`", "")
        if p:
            path, _, sect = p.partition("§")
            out.append((path.strip(), sect.strip() or None))
    return out


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def phrase_places(root, phrases, committed=False, fixtures=None):
    """-> [(path, line number, line, phrase, replacement)] for each line of an operative file holding a retired phrase
    in whatever form it takes, a plural and an identifier among them, outside the places it stays right: found by the
    search the skills share as it finds a term asked for exact, its words together, over the operative files as they stand or, committed, as the last
    commit held them. fixtures, where given, says of a fixture file's path whether it lies within a design's steps'
    bound: the fixture files are then searched too, each by a search of its own target, and a line of one within that
    bound is given. A fixture file within no design's steps' bound is read for no design's wording, and a file outside Spec of Record's scope
    is not read."""
    import search as searching
    asked = [(searching.COMMITTED_OPERATIVE if committed else searching.CURRENT_OPERATIVE, lambda path: True)]
    if fixtures is not None:
        asked.append((searching.COMMITTED_FIXTURE if committed else searching.CURRENT_FIXTURE, fixtures))
    out, texts, trees = [], {}, {}
    for target, read_of in asked:
        engine = searching.search_of(root, target=target)
        try:
            for phrase, replacement, stays in phrases:
                # asked for exact, as the canon's table of who asks has --show-reach and --check-retired-wording ask:
                # each judges a retired phrase's exact wording, and words standing apart are other wording
                found = engine.terms(phrase, exact=True)
                for place in found.places:
                    path, lineage = place.path, place.lineage or ""
                    if not read_of(path) or any(p == path and (s is None or lineage == s or lineage.startswith(s + " § ")) for p, s in stays):
                        continue
                    if path not in texts:
                        try:
                            if committed and found.last_commit not in trees:
                                trees[found.last_commit] = searching.spec_text.CommitTree(root, found.last_commit, run_git=searching.asked)
                            data = (trees[found.last_commit] / path).read_bytes() if committed else (Path(root) / path).read_bytes()
                            texts[path] = data.decode("utf-8", "replace").replace("\r\n", "\n").split("\n")
                        except (OSError, ValueError, KeyError):
                            texts[path] = []
                    for n in range(place.first, place.last + 1):
                        line = texts[path][n - 1].strip() if n <= len(texts[path]) else ""
                        if (path, n, phrase) not in {(a, b, c) for a, b, _, c, _ in out}:
                            out.append((path, n, line, phrase, replacement))
        finally:
            engine.close()
    return sorted(out)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On
def step_places(design_text):
    """-> the paths a design's steps' What names, read from its text, every reader of where a design may change and
    create taking this one reading: each standing file holding a place a step's What names, and each directory a
    step's What names as created under, a path ending in a slash, `./` naming the project's root; a design whose steps
    are not yet drafted names none."""
    return {p for s in read_plan(design_text)["steps"] if "What" in s["fields"]
            for p in what_paths(str(record_types.value_of(s["fields"]["What"])))}


def holds_fixture_file(places):
    """Whether the paths a design's steps' What names hold a fixture file: one it names, or the fixtures' folder or a
    folder holding it."""
    return any(durable_kind(p.rstrip("/")) == FIXTURE or FIXTURES.startswith(p.rstrip("/") + "/") for p in places)


def scope_files(root):
    """-> the operative files in Spec of Record's scope, tracked or new, the working files aside."""
    scope = scope_paths(root)
    found = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--"] + scope,
                           capture_output=True, text=True, encoding="utf-8", cwd=root, **NO_WINDOW)
    paths = found.stdout.split("\n") if found.returncode == 0 else \
        [s for s in scope if (root / s).is_file()] + \
        [p.relative_to(root).as_posix() for s in scope if (root / s).is_dir() for p in (root / s).rglob("*") if p.is_file()]
    # the specifications' files as the index walk finds them, so a file no index names is the index check's to report
    walked = {p.relative_to(root).as_posix() for p in indexed(root, "specs")}
    return sorted(p for p in paths if p and not is_working_file(p) and durable_kind(p) == OPERATIVE
                  and (not p.startswith("specs/") or p in walked))


def git_changes():
    """-> [(status, path)] for each file git reports changed against the last commit, a new untracked one among
    them, a rename's or a copy's new path alone; or None where there is no version control."""
    try:
        found = subprocess.run(["git", "status", "--porcelain=v1", "-uall", "-z"], capture_output=True, text=True, encoding="utf-8", **NO_WINDOW)
    except FileNotFoundError:
        return None
    if found.returncode:
        return None
    out, parts = [], found.stdout.split("\0")
    i = 0
    while i < len(parts):
        entry = parts[i]
        if len(entry) > 3:
            out.append((entry[:2], entry[3:]))
            if entry[0] in "RC":
                i += 1  # a rename's or a copy's source follows it
        i += 1
    return out


def created_paths():
    """-> the paths git reports new against the last commit, added or untracked: the files an apply created."""
    return {path for status, path in git_changes() or [] if status == "??" or status[0] == "A"}


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
def within_steps(path, places, created):
    """-> whether path lies within the steps' bound, places the paths step_places reads: a standing file a step's What
    names, or a file created under a directory it names, a path ending in a slash, `./` naming the project's root,
    which every path lies under; a file standing under such a directory before the apply lies outside it."""
    return path in places or (path in created and any(t.endswith("/") and (t == "./" or path.startswith(t)) for t in places))


def step_files(places, created):
    """-> the files the readers of the steps' bound read: each standing file a step's What names, and each file
    created under a directory it names."""
    return sorted({t for t in places if not t.endswith("/")} | {p for p in created if within_steps(p, places, created)})


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def show_reach(value):
    """--show-reach DESIGN: each line of an operative file holding a retired phrase in whatever form it takes, those
    outside the steps' bound marked, and each such line of a fixture file within that bound, found by the search the skills
    share over the files as they stand, and as the last commit held them while a design's uncommitted changes are
    kept; -> 0, and 2 where the search cannot be run."""
    design = design_file(value)
    if design is None:
        return 2
    _, fields, _, text = read_design(design)
    phrases, places = retired_phrases(text), step_places(text)
    created, root = created_paths(), repo_root()
    kept = [] if over_applied(log_entries(text)) else kept_changes(root, text)
    held = (lambda path: within_steps(path, places, created)) if holds_fixture_file(places) else None
    try:
        found = phrase_places(root, phrases, committed=bool(kept), fixtures=held) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--show-reach finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    print("== show-reach " + design.stem)
    for path, i, line, phrase, _ in found:
        inside = within_steps(path, places, created)
        print("%s:%d%s  [%s]  %s" % (path, i, "" if inside else "  (outside the steps' bound)", phrase, line[:160]))
    print("%d line%s\n" % (len(found), "" if len(found) == 1 else "s"))
    return 0


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def check_retired_wording(value):
    """--check-retired-wording DESIGN: each line of the operative files within the steps' bound, the operative files
    created under a directory a step's What names among them, and of each fixture file within that bound, holding a
    retired phrase in whatever form it takes, with its replacement, found by the search the skills share over those
    files as they stand; any other file within that bound outside Spec of Record's scope is not read; -> 1 where any
    stands, and 2 where the search cannot be run."""
    design = design_file(value)
    if design is None:
        return 2
    _, fields, _, text = read_design(design)
    phrases = retired_phrases(text)
    places = step_places(text)
    created = created_paths()
    read_ = set(step_files(places, created))
    held = (lambda path: within_steps(path, places, created)) if holds_fixture_file(places) else None
    try:
        found = phrase_places(repo_root(), phrases, fixtures=held) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--check-retired-wording finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    problems = [(path, "line %d holds %s, retired for %s: %s" % (i, phrase, replacement, line[:160]))
                for path, i, line, phrase, replacement in found if path in read_]
    return report("check-retired-wording " + design.stem, problems)


def logged_places(text, kind):
    """-> the paths a design's log entries of one kind name in their Places."""
    out = set()
    for record in records(section(text, LOG)) or []:
        f = dict(record)
        if f.get("Entry", "").startswith(kind + "-"):
            out |= {path for path, _ in places(f.get("Places", ""))}
    return out


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
def check_changed_files(value):
    """--check-changed-files DESIGN: each file changed against the last commit, a new untracked one among them,
    outside the working files and the steps' bound, a file created under a directory a step's What names within it, a
    user's edit or a direct edit the log names marked; -> 1 where one stands that no entry names, and 2 where the design
    is not found or the files changed cannot be listed, the project having no version control."""
    design = design_file(value)
    if design is None:
        return 2
    _, fields, _, text = read_design(design)
    changes = git_changes()
    if changes is None:
        sys.stderr.write("--check-changed-files %s: no version control, so the files changed cannot be listed\n" % design.stem)
        return 2
    created = {path for status, path in changes if status == "??" or status[0] == "A"}
    places = step_places(text)
    users, directs = logged_places(text, "user-edit"), logged_places(text, "direct-edit")
    problems, marked = [], []
    for path in sorted({path for _, path in changes}):
        if is_working_file(path) or within_steps(path, places, created):
            continue
        if path in users:
            marked.append((path, "changed outside the steps' bound, the user's edit"))
        elif path in directs:
            marked.append((path, "changed outside the steps' bound, a direct edit"))
        else:
            problems.append((path, "changed outside the steps' bound, and no entry of the log names it"))
    for path, note in marked:
        print("%s\n  %s" % (path, note))
    return report("check-changed-files " + design.stem, problems)


REFACTOR_AND_REFINE_PATHS = ("specs", ".ai/skills")  # the canon's specs and skills, and the application's specs


def refactor_and_refine_lines(text):
    """-> the lines of text a Refactor and Refine cycle carries, blank lines and bare markup set
    aside, and a heading read without its level, since a move raises or lowers it."""
    # a table's separator row, a code fence or a front matter fence carries no text of its own
    text = text.replace("\r\n", "\n")
    found = reading.blocks(text)
    fences = {n for b in found for n in ((b.opens, b.closes) if b.closed else (b.opens,))}
    return [re.sub(r"\s*\\$", "", (re.sub(r"^#+ ", "", ln.text.strip()) if ln.kind == reading.HEADING else ln.text).strip()).strip()
            for ln in reading.lines(text)
            if ln.text.strip() and ln.number not in fences and not re.fullmatch(r"[|:\- ]+", ln.text.strip())]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def show_refactor_and_refine_of_existing_specs(baseline):
    """What a Refactor and Refine cycle changed since its baseline commit, for a reader to trace:
    every line of six words or more now repeated more often than at the baseline, every line now
    held fewer times than at the baseline, and every line held more times, each with the files
    holding it. It decides nothing, since whether a repeat is a second home or one made by design,
    and whether a loss or a gain is a steer, is judgment."""
    def git(*a):
        return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", **NO_WINDOW)
    try:
        top = git("rev-parse", "--show-toplevel")
    except FileNotFoundError:
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: git is not installed, and this reads through it\n")
        return 2
    if top.returncode or Path(top.stdout.strip()).resolve() != Path.cwd().resolve():
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: run it from the repository's root\n")
        return 2
    if git("rev-parse", "--verify", "--quiet", baseline + "^{commit}").returncode:
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: no such commit: %s\n" % baseline)
        return 2

    def count(texts):
        n, where = {}, {}
        for path, text in texts:
            for t in refactor_and_refine_lines(text):
                n[t] = n.get(t, 0) + 1
                where.setdefault(t, []).append(path)
        return n, where
    then_files = git("ls-tree", "-r", "--name-only", baseline, "--", *REFACTOR_AND_REFINE_PATHS).stdout.split()
    now_files = sorted(set(git("ls-files", "--", *REFACTOR_AND_REFINE_PATHS).stdout.split())
                       | set(git("ls-files", "--others", "--exclude-standard", "--", *REFACTOR_AND_REFINE_PATHS).stdout.split()))
    # both sides are read the same way, each reference's link set aside, so a line differs only where its text does
    then, then_where = count((f, citation_links.strip(git("show", "%s:%s" % (baseline, f)).stdout)) for f in then_files)
    now, where = count((f, citation_links.strip(Path(f).read_text(encoding="utf-8"))) for f in now_files if Path(f).is_file())
    # a line of six words or more repeats only by being copied or by design; a shorter line,
    # a heading or a table's header, repeats by nature, so a gain in one is listed as new instead
    repeated = sorted(t for t in now if now[t] > 1 and now[t] > then.get(t, 0) and len(t.split()) >= 6)
    lost = sorted(t for t in then if then[t] > now.get(t, 0))
    new = sorted(t for t in now if now[t] > then.get(t, 0) and t not in repeated)
    print("== show-refactor-and-refine-of-existing-specs since %s" % baseline)
    for label, lines, held in (("repeated", repeated, where), ("lost", lost, then_where), ("new", new, where)):
        for t in lines:
            print("%-10s %s\n           in %s" % (label, t, ", ".join(sorted(set(held[t])))))
    print("%d repeated, %d lost, %d new; each for a reader to trace to a steer, the move map, or a repeat made by design\n" % (len(repeated), len(lost), len(new)))
    return 0


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def refresh_links(value):
    """--refresh-links: writes and refreshes each reference's link in the files a person reads; -> 0."""
    root = Path(value).resolve()
    if value == ".":
        # run from anywhere in the repository, the links are written over the whole of it
        found = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, **NO_WINDOW)
        root = Path(found.stdout.strip()) if found.returncode == 0 else root
    changed = citation_links.refresh_tree(root)
    report("refresh-links", [])
    print("%d files changed" % len(changed))
    return 0


def repo_root():
    try:
        found = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, **NO_WINDOW)
    except FileNotFoundError:  # no git on the machine
        return Path.cwd()
    return Path(found.stdout.strip()) if found.returncode == 0 else Path.cwd()


def is_applying(design_text):
    """Whether a design's own Status, its header's, reads applying."""
    return dict(opening_fields(header_text(design_text))).get("Status") == "applying"


def git_change_paths(root):
    """List both sides of a rename, including a deleted suite declaration. Preserve spaces in names."""
    paths = []
    for args in (["diff", "--no-renames", "--name-only", "-z", "HEAD"],
                 ["ls-files", "-z", "--others", "--exclude-standard"]):
        try:
            run = subprocess.run(["git", *args], capture_output=True, cwd=root, **NO_WINDOW)
        except FileNotFoundError:
            return None
        if run.returncode:
            return None
        paths.extend(p.decode("utf-8", "surrogateescape") for p in run.stdout.split(b"\0") if p)
    return paths


def uncommitted_changes(root):
    """The project changes, including untracked files outside the ignore rules."""
    return git_change_paths(root) or []


def kept_changes(root, design_text):
    """-> the paths the project holds changed against the last commit, where the design is not applying, so its
    reading is the last commit's, as the canon has a send-back's reading made while kept changes stand; else none.
    While a design is applying, the changes are its apply's own writing: a reading of the files takes them as they
    stand, and a reading of the plan's references alone takes the last commit, which check_cited_headings asks for
    itself."""
    return [] if is_applying(design_text) else uncommitted_changes(root)


def check_constructs(value):
    """--check-constructs: the construct checks of one spec, read as the audit reads them, with the places it lists for
    a reader. A design's Drafts are checked by --check-design; -> 0, 1 where a finding is reported, 2 for a path that
    is no file in scope, a design among them."""
    root, target = repo_root(), Path(value).resolve()
    try:
        rel = target.relative_to(root).as_posix()
    except ValueError:
        rel = None
    if not target.is_file() or rel is None:
        sys.stderr.write("no file in the repository: %s\n" % value)
        return 2
    text_of = spec_texts(root)
    if rel not in text_of:
        sys.stderr.write("no file in scope; a design's Drafts are checked by --check-design: %s\n" % value)
        return 2
    print("== check-constructs " + rel)
    found, _, cands = constructs.run_checks(text_of)
    findings = [(rule, line, msg) for rule, path, line, msg in found if path == rel]
    candidates = [(line, name, context) for path, line, name, context in cands if path == rel]
    for rule, line, msg in sorted(findings, key=lambda f: f[1]):
        print("%s:%d  %s\n  %s" % (rel, line, rule, msg))
    for line, name, context in candidates:
        print("candidate %s:%d  [%s]\n  %s" % (rel, line, name, context))
    print("%d finding%s, %d candidate%s\n" % (len(findings), "" if len(findings) == 1 else "s", len(candidates),
                                              "" if len(candidates) == 1 else "s"))
    return 1 if findings else 0


# the shared modules --check-work runs, the specs' and the code's script checks and candidate lists
WORK_MODULES = ("spec_checks", "code_checks")
# Runs the shared checks over one tree in a process of their own, so no state a module keeps reaches the other tree's
# run, and prints them as JSON: the working tree with the checks as they stand, or a commit read through git in memory
# with the checks as they stood in it, or as they stand where it holds none of WORK_MODULES. It writes no file.
WORK_RUN = r'''
import importlib.abc, importlib.util, json, subprocess, sys
sys.dont_write_bytecode = True
repo, commit, lib = sys.argv[1], sys.argv[2], sys.argv[3]
if lib == "commit":
    listed = subprocess.run(["git", "ls-tree", commit, ".ai/skills/lib/"], cwd=repo, capture_output=True, check=True)
    entries = [l.split(None, 3) for l in listed.stdout.decode("utf-8").splitlines()]
    sources = {e[3].rsplit("/", 1)[1][:-3]: subprocess.run(["git", "cat-file", "blob", e[2]], cwd=repo,
               capture_output=True, check=True).stdout.decode("utf-8") for e in entries if e[3].endswith(".py")}

    class Commit(importlib.abc.MetaPathFinder, importlib.abc.Loader):
        def find_spec(self, name, path, target=None):
            return importlib.util.spec_from_loader(name, self) if path is None and name in sources else None

        def create_module(self, spec):
            return None

        def exec_module(self, module):
            module.__file__ = commit + ":.ai/skills/lib/" + module.__name__ + ".py"
            exec(compile(sources[module.__name__], module.__file__, "exec"), module.__dict__)
    sys.meta_path.insert(0, Commit())
else:
    sys.path.insert(0, lib)
from pathlib import Path, PurePosixPath
import code_checks, spec_checks, spec_text
tree = Path(repo) if commit == "-" else spec_text.CommitTree(repo, commit)
groups = [(h, [list(c) for c in rows]) for h, rows, _ in spec_checks.candidate_groups(tree)]
json.dump({"findings": [list(f) for f in spec_checks.check(tree)],
           "code": [[code_checks.rule_of(f)] + list(f) for f in code_checks.check_annotations(tree)],
           "candidates": groups,
           "code_candidates": [list(c) for c in code_checks.list_candidates(tree)]}, sys.stdout)
'''


def last_commit(root):
    """-> the last commit's hash, or None where the project has no version control or no commit yet."""
    try:
        found = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], capture_output=True, text=True, cwd=root, **NO_WINDOW)
    except FileNotFoundError:
        return None
    return found.stdout.strip() if found.returncode == 0 and found.stdout.strip() else None


def checks_over(root, commit):
    """-> the shared checks' findings, candidates and code candidates over the working tree, commit None, or over a
    commit, each tree by the checks as they stood in it: the working tree by the modules the files the script is run
    in hold, and a commit by its own, or, where either holds none of the modules, by the ones beside this file."""
    lib = Path(root) / ".ai" / "skills" / "lib"
    lib = str(lib if all((lib / (m + ".py")).is_file() for m in WORK_MODULES) else Path(__file__).resolve().parent)
    if commit:
        held = subprocess.run(["git", "ls-tree", "--name-only", commit, ".ai/skills/lib/"], capture_output=True,
                              text=True, cwd=root, **NO_WINDOW).stdout.split()
        if all(".ai/skills/lib/%s.py" % m in held for m in WORK_MODULES):
            lib = "commit"
    run = subprocess.run([sys.executable, "-c", WORK_RUN, str(root), commit or "-", lib], capture_output=True,
                         cwd=root, **background_worker())
    if run.returncode:
        raise RuntimeError("the checks over %s failed:\n%s" % (commit or "the working tree",
                                                                run.stderr.decode("utf-8", "replace")))
    return json.loads(run.stdout.decode("utf-8"))


def work_changes(root, commit):
    """-> ({path: the lines the change added or changed, a deletion marking the line it stands before},
    {path: the lines the diff added alone}) for each file changed against the commit, a new untracked one among them,
    the working files aside."""
    status = subprocess.run(["git", "status", "--porcelain=v1", "-uall", "-z"], capture_output=True, text=True,
                            encoding="utf-8", cwd=root, **NO_WINDOW).stdout.split("\0")
    paths, i = [], 0
    while i < len(status):
        entry = status[i]
        if len(entry) > 3:
            paths.append(entry[3:])
            if entry[0] in "RC":
                i += 1  # a rename's or a copy's source follows it
        i += 1
    out, added = {}, {}
    for path in sorted(set(paths)):
        if is_working_file(path) or not (root / path).is_file():
            continue
        diff = subprocess.run(["git", "diff", "-U0", "--no-color", commit, "--", path], capture_output=True,
                              text=True, encoding="utf-8", errors="replace", cwd=root, **NO_WINDOW).stdout
        length = len((root / path).read_text(encoding="utf-8", errors="replace").split("\n"))
        lines, wrote = set(), set()
        for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", diff, re.M):
            start, count = int(m.group(1)), int(m.group(2) or 1)
            wrote |= set(range(start, start + count))
            # git gives a deletion the line before it, and the deletion stands before the line after
            lines |= set(range(start, start + count)) if count else {min(start + 1, length)}
        if not diff:  # a file git does not yet track: every line is the change's
            lines = wrote = set(range(1, length + 1))
        out[path], added[path] = lines, wrote
    return out, added


def whole_section(secs, lineage):
    """-> the 0-based lines of a section with every section within it."""
    start, end = secs[lineage]
    for other, (_, e) in secs.items():
        if other.startswith(lineage + " § "):
            end = max(end, e)
    return set(range(start, end))


def around_and_up(text, line):
    """-> (the 0-based lines read around and up from a 1-based line, the lineages read around and up), as the
    canon's zoom-out has the builder read them."""
    secs = sections(text)
    at = line - 1
    holding = next((l for l, (s, e) in secs.items() if s <= at < e), None)
    tops = sorted((s, l) for l, (s, _) in secs.items() if " § " not in l)
    first = tops[0][0] if tops else len(text.split("\n"))
    lines, names = set(range(0, first)), set()  # a file's text before its first section, read up from every line
    if holding is None or " § " not in holding:
        place = [l for _, l in tops].index(holding) if holding in [l for _, l in tops] else -1
        near = [l for n, (_, l) in enumerate(tops) if abs(n - place) <= 1] if place >= 0 else [l for _, l in tops[:1]]
    else:
        near = [holding.rsplit(" § ", 1)[0]]
    for lineage in near:
        lines |= whole_section(secs, lineage)
        names |= {l for l in secs if l == lineage or l.startswith(lineage + " § ")}
    parts = (holding or "").split(" § ")
    for depth in range(1, len(parts)):
        ancestor = " § ".join(parts[:depth])
        if ancestor in secs:
            names.add(ancestor)
            lines |= set(range(*secs[ancestor]))
    return lines, names


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
def citing_places(root):
    """-> [(the file a reference stands in, its 1-based line, the file it names, the heading path it names or "")] for
    each reference the operative files as they stand hold, found by the search the skills share, its search for every
    cited section, and by no pattern of the design script's own."""
    import search as searching
    engine = searching.search_of(root)
    try:
        given = engine.cited_sections().places
    finally:
        engine.close()
    out = []
    for place in given:
        at = searching.PLACE.fullmatch(str(place))
        if not at or not at["target"]:
            raise ValueError("unreadable reference search result: " + str(place))
        cited, _, lineage = re.sub(r" \[[^\]]*\]$", "", at["target"]).partition(" § ")
        out.append((at["cited"].split(" § ")[0], int(at["line"] or at["first"]), cited, lineage))
    return out


def markdown_reach(text_of, changes, citing):
    """-> {path: 0-based lines} the builder zooms out to from each line a change wrote in a Markdown file in scope:
    around, up, and across, each passage referring to what it read around, an ancestor or the file whole, read around and
    up in turn. citing gives each reference the operative files hold, as citing_places finds them by the search."""
    reach, read_names = {}, {}
    for path, lines in changes.items():
        if path not in text_of:
            continue
        for line in lines:
            got, names = around_and_up(text_of[path], line)
            reach.setdefault(path, set()).update(got)
            read_names.setdefault(path, set()).update(names)
    for host, n, cited, lineage in citing:
        if host in text_of and cited in read_names and (lineage in read_names[cited] or not lineage):
            got, _ = around_and_up(text_of[host], n)
            reach.setdefault(host, set()).update(got)
    return reach


def script_units(text):
    """-> [(first line, last line, name, names it calls)] for each function and class of a Python script, and each
    statement outside them, 1-based."""
    import ast
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return [(1, len(text.split("\n")), None, set())]
    out = []

    def calls(node):
        return {c.func.id if isinstance(c.func, ast.Name) else c.func.attr for c in ast.walk(node)
                if isinstance(c, ast.Call) and isinstance(c.func, (ast.Name, ast.Attribute))}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.append((node.lineno, node.end_lineno, node.name, calls(node)))
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.append((node.lineno, node.end_lineno, None, calls(node)))
    return out


def script_reach(root, changes, scripts=None):
    """-> {path: 1-based lines} of the reach in a script: the unit holding each change, the units it calls and the
    units calling it, as the canon's zoom-out gives it; a script not in Python read whole. `scripts`, {path: text},
    the scripts read for callers and callees, the scope's own where none are given."""
    if scripts is None:
        scripts = {p: (root / p).read_text(encoding="utf-8", errors="replace") for s in scope_paths(root)
                   for p in ([s] if (root / s).is_file() else
                             [f.relative_to(root).as_posix() for f in (root / s).rglob("*") if f.is_file()]
                             if (root / s).is_dir() else [])
                   if p.endswith((".py", ".ps1", ".sh"))}
    units = {p: script_units(t) for p, t in scripts.items() if p.endswith(".py")}
    reach = {}
    for path, lines in changes.items():
        if path not in scripts:
            continue
        if path not in units:
            reach.setdefault(path, set()).update(range(1, len(scripts[path].split("\n")) + 1))
            continue
        for line in lines:
            holding = [u for u in units[path] if u[0] <= line <= u[1]]
            if not holding:
                continue
            first, last, name, called = min(holding, key=lambda u: u[1] - u[0])
            reach.setdefault(path, set()).update(range(first, last + 1))
            for other, its in units.items():
                for f, l, n, c in its:
                    if (n and n in called) or (name and name in c):
                        reach.setdefault(other, set()).update(range(f, l + 1))
    return reach


def check_work(value):
    """--check-work DESIGN: the specs' and the code's script checks over the work, the files changed against the last
    commit: each finding new against it, by the checks as they stood in each tree, and each candidate in the reach the
    builder zooms out to; -> 1 where a finding is reported."""
    design = design_file(value)
    if design is None:
        return 2
    root = repo_root()
    commit = last_commit(root)
    now = checks_over(root, None)
    found = [tuple(f) for f in now["findings"]] + [tuple(f) for f in now["code"]]
    print("== check-work " + design.stem)
    if commit is None:
        reported, candidates = found, [(h, [tuple(c) for c in rows]) for h, rows in now["candidates"]]
        code_candidates = [tuple(c) for c in now["code_candidates"]]
        heading = ("no version control, so no last commit was read: %d finding%s the scope holds, each to read against "
                   "the builder's own account of the files it changed")
        changes = None
    else:
        then = checks_over(root, commit)
        changes, added_lines = work_changes(root, commit)
        before = collections.Counter((r, p, m) for r, p, _, m in
                                     [tuple(f) for f in then["findings"]] + [tuple(f) for f in then["code"]])
        reported = []
        by_key = {}
        for f in found:
            by_key.setdefault((f[0], f[1], f[3]), []).append(f)
        for key, now_found in by_key.items():
            # matched by rule, file and message, its repeats counted, never by its line; a matched finding on a line
            # the change added is reported too, the change having rewritten what holds it
            added = [f for f in now_found if f[2] and f[2] in added_lines.get(f[1], ())]
            others = sorted((f for f in now_found if f not in added), key=lambda f: f[2])
            new = max(0, len(now_found) - before[key])
            reported += added + others[:max(0, new - len(added))]
        text_of = {p: t for p, t in spec_texts(root).items()}
        if constructs.HOME in changes and not application_research_chosen(read(design))[0]:
            prior = spec_texts(CommitTree(root, commit))
            migration = collections.Counter(f for f in decision_migration(prior, text_of, prior)
                                            if constructs.in_application_specs(f[1]) and f[1] not in changes)
            deferred = []
            for finding in reported:
                if migration[finding]:
                    migration[finding] -= 1
                    deferred.append(finding)
            if deferred:
                reported = list((collections.Counter(reported) - collections.Counter(deferred)).elements())
                print(f"{len(deferred)} application findings for migration")
                for rule, path, line, message in sorted(deferred):
                    print(f"  {path}:{line}  {rule}\n    {message}")
        try:
            citing = citing_places(root)
        except Exception as exc:  # the search's own account of what it requires and lacks
            sys.stderr.write("--check-work finds the places referring to what the work changed by the search the skills share, which "
                             "cannot be run: %s\n" % exc)
            return 2
        reach = {p: {n + 1 for n in lines} for p, lines in markdown_reach(text_of, changes, citing).items()}
        for p, lines in script_reach(root, changes).items():
            reach.setdefault(p, set()).update(lines)
        candidates = [(h, [tuple(c) for c in rows if c[0] in reach and (not c[1] or c[1] in reach[c[0]])])
                      for h, rows in now["candidates"]]
        before_code = {(c[0], c[2]) for c in then["code_candidates"]}
        code_candidates = [tuple(c) for c in now["code_candidates"] if c[0] in changes or (c[0], c[2]) not in before_code]
        heading = "%d finding%s new against the last commit, over " + "%d changed file%s" % (
            len(changes), "" if len(changes) == 1 else "s")
    by_rule = {}
    for rule, path, line, msg in reported:
        by_rule.setdefault(rule, []).append((path, line, msg))
    for rule in sorted(by_rule):
        print("\n%s" % rule)
        for path, line, msg in sorted(by_rule[rule]):
            print("  %s\n    %s" % ("%s:%s" % (path, line) if line else path, msg))
    print("\n" + heading % (len(reported), "" if len(reported) == 1 else "s"))
    listed = [(h, rows) for h, rows in candidates if rows]
    if code_candidates:
        listed.append(("Candidates for audit-spec-implementation's reading, on a file the change added or changed or "
                       "new against the last commit: places to read, not findings",
                       [(p, n, "", what) for p, n, what in code_candidates]))
    if listed:
        print("\nCandidates %s, never findings" % ("in the reach the builder zooms out to" if changes is not None
                                                   else "over the whole scope"))
    for h, rows in listed:
        print("\n" + h)
        for path, line, name, context in sorted(rows):
            print("  %s:%s%s\n    %s" % (path, line, "  [%s]" % name if name else "", context))
    print()
    return 1 if reported else 0


# Actions are flags, as a skill's script takes them.
FLAGS = (
    ("--check-cited-headings", "PROPOSAL", check_cited_headings,
     "confirm every cross-file reference in the proposal points to a heading that exists"),
    ("--check-design-form", "DESIGN", check_design_form,
     "confirm a design document holds the form working-files/design-document/parts-of-a-design-document.md sets"),
    ("--check-scope", "DESIGN", check_scope_of_steps,
     "confirm every file and directory a design document's steps' What names lies within the bound of the Scope its header declares, and that none is a working file"),
    ("--check-activities", "DESIGN", check_activities,
     "show frame agreement and drafting, and report missing activity evidence and an earlier validation with no entry of its outcome, which --check-design or --stamp-validation records before it validates; writes no file"),
    ("--check-design", "DESIGN", check_design,
     "validate the document against its form, records, references, research lineage and drafts without stamping it. Follow binding research and links to original reports in earlier major versions under working-files/design-document/design-documents-checks.md § A Design Document's Checks"),
    ("--check-workstack", "PLANS_DIR", check_workstack,
     "report what is out of sync in the workstack, each name in a Depends On Designs read from the plans folders as they stand: a field of a design's header its form does not take, an approved or applying design naming an unfinished design, and a loop in Depends On Designs or Spawned By; a name of a finished or gone design is no problem of the workstack, and a complete or an abandoned design's names are its history; the builder runs it before each validation; reads the skill's plans folder, and those beside it, unless given another plans folder, and no design standing outside the plans folders"),
    ("--show-open-questions", "BASELINE", show_open_questions,
     "list and count application Open Questions by owner and name, with additions since an optional earlier JSON inventory"),
    ("--show-workstack", "PLANS_DIR", show_workstack,
     "draw the workstack and list what to work next, each name in a Depends On Designs read from the plans folders as they stand: a design blocked by each unfinished design it names, a design waiting to be freed of each finished or gone design it names, the blocked designs apart, each design whose Status is no state apart with its Status, never listed to work next, and each finished design, each to archive by --archive-design; beside each design holding kept observations whose triage is open, how many it holds, and nothing beside one holding none; writes no file; reads the skill's plans folder, and those beside it, unless given another plans folder, and no design standing outside the plans folders"),
    ("--show-design", "DESIGN", show_design,
     "show the header and the goals of a design standing in a plans folder, given by its file or by its name as a Depends On Designs names it, and nothing else of it, so a builder learns what a design it links to decides without opening it; of a design whose header or goals do not hold the form working-files/design-document/parts-of-a-design-document.md sets, show each field it can read and name each that is missing or not valid; of a design standing in no plans folder, show nothing and say so; writes no file and brings no design to its form"),
    ("--check-design-names", "DESIGN", check_design_names,
     "report a design's own Status where it is no state of a design, and each design its own Depends On Designs names that is finished or gone, and which of the two, read from the plans folders as they stand, listing beside them each unfinished design it names, which blocks it, a named design whose Status is no state said so; reports a design standing in no plans folder, and nothing of a complete or an abandoned design, whose names are its history; writes no file; the builder runs it before any other act on a design, so a misspelled name is seen before --free-design writes anything"),
    ("--free-design", "DESIGN", free_design,
     "free a design of each finished or gone design its Depends On Designs names, writing that design alone: remove each such name and, where its goals are agreed in its current major version, append its design-reassessment entry, its Cause a changed foundation naming each design it was freed from, and, where it stood approved or applying, move its Status to in-progress and append its entered entry; writes nothing to a complete or an abandoned design, to one naming no such design, or to one standing in no plans folder, and refuses a design whose own Status is no state until the user names its state; the builder runs it after --check-design-names, before any other act on the design"),
    ("--find-brief", "NAME", find_brief, "find a brief by ./NAME in the active and archived briefs together"),
    ("--archive-brief", "NAME SELECTION", archive_brief, "archive a user-selected ./NAME identified by --find-brief"),
    ("--archive-design", "DESIGN", archive_design,
     "archive a finished design, complete or abandoned: move its design document to the archive/ beneath its plans folder and delete its folder under .ai/tmp/ whole, refusing a design not yet finished, one standing in no plans folder and one whose name an archived design already holds"),
    ("--rename-part", "DESIGN OLD NEW", rename_part,
     "once a design's Name Bindings hold the rename of a goal or a step Objective from OLD to NEW, write NEW in the record's Name and in each of the plan's references to it, and list the lines of the plan still naming OLD; refuses a rename the bindings do not hold; leaves the Problem, the steers, the bindings, the log and the Drafts as they stand"),
    ("--show-flaw-set", "DESIGN", show_flaw_set,
     "list the design's flaw set, each finding a Settlement of its checks keeps as a design flaw or an implementation flaw, across every kind of check and every major version, as the reference a diagnosis's Flaw is keyed by, with its verdict; writes no file; the builder runs it as it diagnoses the design at the step back"),
    ("--show-dependents", "DESIGN NAME", show_dependents,
     "list each part of a design naming or referring to one of its goals, cases, principles, Frame Outcomes, steps or step Objectives by its Name, in the order specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts gives a change; writes no file and decides nothing; the builder runs it as a steer, a settlement or a pass changes a part"),
    ("--show-validation", "DESIGN", show_validation,
     "print a design document's stamped hash, its hash now, and whether it is validated, stale or never stamped"),
    ("--show-index-rows", "DESIGN", show_index_rows,
     "list each index.md with a row the design's changes reach, and the files and subdirectories of its directory the design added, changed or removed; writes no file"),
    ("--show-phase", "DESIGN", show_phase,
     "list the reports of the current phase's record, with the number of Misses each holds and of all, and, over applied work, how many passes in a row over the current fixes each found a flaw; writes no file"),
    ("--stamp-validation", "DESIGN", stamp_validation,
     "run the validation review on one design document and, if it passes, write its validation stamp, taking in each log entry naming a report the review reads; refuses a design standing in no plans folder or whose Status is no state; the builder runs it at validating on the way to the user's approval"),
    ("--show-audit-choice", "DESIGN [SUB-SCOPE ...]", show_audit_choice,
     "show recommended targeted audits with their bases and any settled full code audit, then Standard and Deep. Show changed and required sub-scopes and the options for all specifications runs. Given sub-scopes, report each missing requirement. Writes no file. Returns 0 for success, 1 for an incomplete choice or 2 for a usage error"),
    ("--log-entry", "DESIGN KIND [FIELD=VALUE ...]", log_entry,
     "append a design log entry with its sequence number, UTC time and version. Checks take counts and version from their stamped reports at reports/<kind>/{n}.md. For audit-requested supply Audit, Audit Kind and an unused Audit Report. Every specs run (targeted, standard or deep) requires Settled Sub-scopes. For deep also supply Requested Readings. For code the choices are full and targeted. For audit-completed, audit-failed, audit-interrupted and audit-triaged supply Request=audit-requested-N. The script takes Audit and Audit Report from that request. A triage also takes Model, Effort and Led To. For audit-bypass supply Audit. Refuses invalid fields, out-of-order audit events, stale report stamps, malformed observations and work blocked by the design's state or dependencies. Runs no tests"),
    ("--check-handed-back", "REPORT", check_handed_back,
     "check a returned review or research report without writing it. Check the cold agent's parts, searches, findings and references. Check full readings and comparison-only assignments separately and show changed contributions before take-up. Tell a research report what it was pointed at and did not read"),
    ("--take-up-report", "REPORT", take_up_report,
     "take up a review's or a handed-off judgment's report its cold agent handed back, as working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow has it: the hand-back check run again, a report of research told what it was pointed at and did not read and, where the check passes, the report's Hand-back part written, a fingerprint of each part the cold agent wrote; where it reports, nothing is written and the report goes back to its cold agent"),
    ("--check-settled-report", "REPORT", check_settled_report,
     "check a check's report at its path in a design's folder once it is settled, by every check --stamp-settled-report makes of it as it validates the report: its form, its layout, its values holding places in their form, each finding settled once, each key naming a record, each Search's matches covered, each marked Finding anchored in the design, and its records covering what working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks has the script check of them; of a report a cold agent wrote it reads the builder's parts alone, holding each part that agent wrote to the fingerprint the take-up wrote of it and to nothing the design or the files have come to hold since; writes no file and runs no test, a self-review's report read with the Script Output --stamp-settled-report would write into it but for the tests' run; the builder runs it as often as it likes while settling, before it validates the report"),
    ("--stamp-settled-report", "REPORT", stamp_settled_report,
     "validate a check's settled report at its path in a design's folder: every check --check-settled-report makes of it, and, for a self-review over applied work, --check-tests run over the design's changes, its output written into the report's Script Output with the script checks'; where nothing is reported, write the report's stamp into its Settlement's Validated field, taking in, for such a self-review, the text of each file the design's changes hold; where anything is, write no stamp and clear one the report held; takes no report whose entry the log holds; the builder runs it once a check's settling ends, before it appends the entry through --log-entry"),
    ("--draft-admissions", "DESIGN OLD=NEW ...", draft_admissions,
     "draft question links in a rebuilt design and list gaps for research"),
    ("--write-assessed-areas", "DESIGN", write_assessed_areas,
     "write the Assessed Areas of a design's frame from the reports of its research and the earlier research it carries forward, in place of those the frame holds, the prose beside them kept: each area with a contributing verdict of its own, its combined Impact, and each contributing goal with its reports; leave out an area holding changes that an item of the Out of Scope or of the Impact on the Application Specs names; write `Not yet stated.` where no area is left; list each carried question still wanting research; refuses a design that is not in-progress; the builder runs it at framing, once its research is taken up"),
    ("--show-research", "DESIGN GOAL PLACE", show_research,
     "display evidence for one judgment, or use DESIGN @brief SELECTION to print a research brief for a JSON selection"),
    ("--show-reach", "DESIGN", show_reach,
     "list each line of an operative file holding a phrase the design's Retired Phrases record in whatever form it takes, outside its Stays Right, marking those outside the steps' bound, found by the search the skills share, at the last commit while a design's uncommitted changes are kept; the builder runs it at drafting"),
    ("--check-retired-wording", "DESIGN", check_retired_wording,
     "report each line of the operative files within the steps' bound holding a retired phrase in whatever form it takes outside its Stays Right, with its replacement, found by the search the skills share; the builder runs it at its self-review before the post-apply review"),
    ("--check-changed-files", "DESIGN", check_changed_files,
     "list each file changed against the last commit outside the working files and the steps' bound, marking the user's edits and the direct edits the log names; the builder runs it at its self-review before the post-apply review"),
    ("--check-audits", "DESIGN", check_audits,
     "refuse a design until each audit owed since its last apply has its credit or an explicit user bypass: the audit of the specs where each judgment a targeted audit lists for the design's whole change, over its required sub-scopes, holds a good kept answer, whichever run gave it, at every depth, or stands unanswered in a report the user accepted; the code audit where each targeted run's evidence is complete for the Revision it read, the last run's current, and the runs' changes joined from where the design's change starts to the revision committed, with no gap or overlap between them, a run leaving judgments to a full code audit settled in this apply counted with that audit; the specs audit owed where it changed a file of a sub-scope an audit of the specs is given and the code audit where it changed code, its changes read as working-files/design-document/applying-and-committing.md § Applying and Committing has them read; keeps the list of the specs' judgments in the design's folder and writes no other file; the builder runs it before it brings the user the commit, or, with no version control, before the design becomes applied"),
    ("--prepare-assignment", "REPORT", prepare_assignment,
     "write an applied self-review's or a pass's independent assignment beside its report from the units it owes: those "
     "the apply touched for the first self-review, and for each pass the units whose digest differs from the one the "
     "last self-review's stamp keeps, those no reading has read as they stand"),
    ("--check-self-review", "DESIGN", check_self_review,
     "refuse to let a post-apply review start, or the commit be offered or made, where the design's log, after its last apply entry, holds no self-review entry, or where the applied work holds a unit no reading has read as it stands, naming each, as working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review] and [Name: commit-offered-after-the-last-reading] have it; writes no file; the builder runs it before each post-apply review starts, as awaiting the commit is entered and as it acts on the user's approval of the commit"),
    ("--check-work", "DESIGN", check_work,
     "run the specs' and the code's script checks over the design's work, the files changed against the last commit, whatever they touch: each finding the scope holds now that it did not hold then, each tree by the checks as they stood in it, matched by its rule, its file and its message, its repeats counted, a matched finding on a line the change added reported too; then, apart, each candidate in the reach the builder zooms out to from what the change wrote, the places referring to it found by the search the skills share; with no version control, every finding the scope holds; writes no file; the builder runs it at its self-review, and the post-apply review runs it"),
    ("--check-tests", "[FILE ...]", check_tests,
     "select and run script tests and check their placement and coverage. Verify eligible passes against their original JUnit output. A fresh run or a later attempt can require a rerun. Combine selected results in report.xml and list the scripts and changes they cover. With no files, use the audit assignment when SPEC_OF_RECORD_AUDIT_REPORT is set, otherwise changes since the last commit, or the saved apply copy without a commit, or all files without either. Exclude working files and include deletions. Refuse an explicit working file or unknown path. Fail on a failed case, unavailable suite or check problem. Applied self-review stamping runs this check over the design's changes"),
    ("--show-test-coverage", "", show_test_coverage,
     "show, for every script of the skills, each action it states and each Script Check it carries out that no test holds where it passes, or none where it reports, a script holding no tests among them, and say of a script stating no actions in the form the tests' rule gives that its actions cannot be read; runs no test and fails nothing for what it shows"),
    ("--show-test-times", "", show_test_times,
     "show each test of the last run of the tests with its result and its time, the slowest first, read from the run's report; refuses where no report in the registered schema stands"),
    ("--refresh-links", "ROOT", refresh_links,
     "write and refresh the link every reference in a file a person reads on GitHub carries, README.md, the files under docs/ and every spec but specs/AGENTS.md; the apply runs it once the text its steps call for is written; reads the repository holding the current directory unless given a root"),
    ("--check-constructs", "FILE", check_constructs,
     "run the construct checks on a file in scope, the file's constructs as the audit checks them, the specs alone, since a design's Drafts are checked by --check-design; candidates are listed apart; the builder runs it on the applied files at its self-review at the apply"),
    ("--show-refactor-and-refine-of-existing-specs", "BASELINE", show_refactor_and_refine_of_existing_specs,
     "show what a Refactor and Refine cycle over existing specs changed since the baseline commit, for a reader to trace: lines now repeated, lost and new, each with the files holding it; decides nothing; run from the repository's root on a tree with the cycle's changes applied"),
)


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § What a Run Exits With
def main(argv, plans=PLANS):
    global PLANS
    PLANS = plans
    parser = argparse.ArgumentParser(prog=Path(argv[0]).name, description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    for flag, metavar, _, help_text in FLAGS:
        # a flag given more than once runs once for each value it is given
        if flag in ("--check-workstack", "--show-workstack"):
            parser.add_argument(flag, metavar=metavar, nargs="?", const=PLANS, action="append", help=help_text)
        elif flag == "--show-open-questions":
            parser.add_argument(flag, metavar=metavar, nargs="?", const="", action="append", help=help_text)
        elif flag == "--refresh-links":
            parser.add_argument(flag, metavar=metavar, nargs="?", const=".", action="append", help=help_text)
        elif flag == "--archive-brief":
            parser.add_argument(flag, metavar=("NAME", "SELECTION"), nargs=2, action="append")
        elif flag == "--show-research":
            parser.add_argument(flag, metavar=("DESIGN", "GOAL", "PLACE"), nargs=3, action="append", help=help_text)
        elif flag == "--rename-part":
            parser.add_argument(flag, metavar=("DESIGN", "OLD", "NEW"), nargs=3, action="append", help=help_text)
        elif flag == "--show-dependents":
            parser.add_argument(flag, metavar=("DESIGN", "NAME"), nargs=2, action="append", help=help_text)
        elif flag in ("--log-entry", "--show-audit-choice", "--draft-admissions"):
            parser.add_argument(flag, metavar="ARG", nargs="+", action="append", help=metavar + ": " + help_text)
        elif flag == "--check-tests":
            parser.add_argument(flag, metavar="FILE", nargs="*", action="append", help=help_text)
        elif not metavar:
            # an action taking no value
            parser.add_argument(flag, action="append_const", const="", help=help_text)
        else:
            parser.add_argument(flag, metavar=metavar, action="append", help=help_text)
    args = vars(parser.parse_args(argv[1:]))
    chosen = [(run, value) for flag, _, run, _ in FLAGS for value in args[flag[2:].replace("-", "_")] or []]
    if not chosen:
        parser.print_usage(sys.stderr)
        return 2
    try:
        return max(run(value) for run, value in chosen)
    except (CanonTableError, UndeclaredScope) as error:
        print(error, file=sys.stderr)
        return 1


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reassessment_fields(held, given, logged):
    """Preserve historical forms while requiring the diagnosed reach for new choices."""
    expected = cause_fields(held, given)
    if "Reach" in expected and all(k in held for k in expected):
        if held.get("Decision") != "reassess" or held.get("Reach") not in ("within agreement", "agreement changes"):
            raise ValueError("missing or inconsistent diagnosis decision")
    if logged and "Reach" not in held:
        return tuple(k for k in expected if k != "Reach")
    return expected


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def diagnosis_gaps(entries, appending=None):
    # Run from activity_problems on the candidate history, including the proposed entry.
    # The existing diagnosis check verifies the named file, entry and flaw set.
    due = stop = choice_key = None
    problems = []
    dependent = {*READINGS, "goals-agreed", "validation-passed", "another-round", "plan-change", "review-started", "drafting-finished",
                 "frame-agreed", "plan-approval", "apply-authorized", "apply",
                 "committed", "applied-without-commit", "step-back", "step-back-choice"}
    for kind, _, fields in entries:
        if due and kind in dependent:
            problems.append(f"{fields['Entry']}: no design-reassessment entry since {choice_key} chose one")
            continue
        if kind == "step-back":
            stop = fields["Entry"]
        elif kind == "step-back-choice":
            choice = activity_data(fields)
            if stop and choice.get("subject") == stop and choice.get("value") == "design reassessment":
                due, choice_key = stop, fields["Entry"]
        elif (kind == DESIGN_REASSESSMENT and due
              and (read_cause(fields.get("Cause", "")) or (None,))[0] == STEP_BACK and fields.get("Diagnosis")):
            due = stop = None
    if due and appending is None:
        problems.append("resume diagnosis for " + due)
    return problems


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def diagnoses_due(entries, own, complete):
    launches, pending, reading = {}, [], None
    for entry in entries[:own]:
        kind, _, fields = entry
        if kind == DESIGN_REASSESSMENT:
            if fields.get("Diagnosis"):
                pending.append(fields["Diagnosis"])
            reading = None
            launches.clear()
        elif not pending:
            continue
        elif kind == "self-review":
            reading = (fields.get("Entry"), fields.get(BASIS))
            launches.clear()
        elif kind == "review-started":
            data = activity_data(fields)
            subject, proof = data.get("subject", ""), data.get("value")
            basis = fields.get(BASIS) or ""
            if (subject.startswith(REVIEWS[0] + "-") and basis.startswith("steps:")
                    and isinstance(proof, list) and proof and reading == (proof[0], basis)):
                launches[subject] = (fields["Entry"], basis)
        elif kind == "review-stopped":
            stopped = activity_data(fields)["subject"]
            launches = {k: v for k, v in launches.items() if v[0] != stopped}
        elif kind == REVIEWS[0]:
            launch = launches.pop(fields.get("Entry"), None)
            if launch and launch[1].startswith("steps:") and complete(entry):
                pending.clear()
    return pending


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Flaw
# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
def linked_causes(flaw, keys):
    links = [part.strip().strip("`") for part in flaw.get("Root Cause", "").split(";")]
    if not all(links) or len(links) != len(set(links)) or set(links) - keys:
        raise ValueError("invalid diagnosis links")
    return links


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def autopilot_call(prefix, user_answer):
    return autopilot_enabled(prefix) and not user_answer


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def proposal_decisions(text):
    # The agreement covers the commitments, including their stated grounds.
    frame = frame_parts(text)
    parts = [section(text, key) for key in ("The Problem", "Design Goals", "Out of Scope", IMPACT)]
    cases = records_read(frame.get("Scope"), "Cases")
    if not cases:
        raise ValueError("missing scope cases")
    parts.append([frame["Scope"].splitlines()[row] for case in cases for row in case["lines"]])
    parts.extend(frame.get(key) for key in ("Approach", "Frame Outcomes"))
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def agreement_stands(design, text, entries, changes, recorded):
    # Use only after replay has cleared material changes and invalidations.
    prior, separator, decision = recorded.partition("+")
    if separator:
        return decision == proposal_decisions(text)
    # Compare the historic full digest, without the new decision suffix.
    if prior == review_basis(text, "proposal").partition("+")[0]:
        return True
    return corroborates_agreement(design, text, entries, changes, prior)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def original_agreement_matches(original, prior):
    # Final comparison in corroborates_agreement after replay.
    return original is not None and review_basis(original, "proposal").partition("+")[0] == prior


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def inventory_queue(entries, changes):
    # On first write append inventory-started before the candidate, independently of history-started.
    active = False
    previous = "none"
    pending = []
    for entry in entries:
        kind, _, fields = entry
        if kind == "inventory-started":
            if active or activity_data(fields)["subject"] != previous:
                raise ValueError("invalid inventory boundary")
            active = True
        elif not active:
            if kind == "frame-change" or "Frame Changes" in fields:
                raise ValueError("missing inventory boundary")
        elif kind == "frame-change":
            pending.append(fields)
        elif kind in ("steer", "frame-invalidated"):
            frame_links(pending, entry, changes, replay=True)
            pending.clear()
        elif pending and (kind in ("review-started", "frame-agreed", "plan-approval", "apply",
                                    "drafting-finished", "autopilot-enabled", "apply-authorized")
                          or (kind == "step-back-choice" and
                              (activity_data(fields).get("value") == "approved" or
                               is_apply_choice(activity_data(fields).get("value"))))):
            raise ValueError("unresolved frame change before " + kind)
        previous = fields["Entry"]
    return pending


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def frame_links(pending, entry, changes, replay=False):
    # Accumulate frame-change fields since inventory-started or the last successful close.
    # Keep that queue across restarts. Clear it only after the decision is accepted.
    if entry[0] == "steer":
        subjects = {n for n in set_names(entry)
                    if any(part in MATERIAL for part in changes_parts(changes[n]))}
    elif entry[0] == "frame-invalidated":
        subjects = {activity_data(entry[2])["subject"]}
    else:
        raise ValueError("unexpected frame decision")
    names = [fields["Entry"] for fields in pending]
    if len(names) != len(set(names)) or {activity_data(f)["subject"] for f in pending} != subjects:
        raise ValueError("unmatched frame change")
    value = "; ".join(names) or "none"
    if replay and entry[2].get("Frame Changes") != value:
        raise ValueError("incorrect frame references")
    return value


def frame_change_activity(text, subject):
    # Capture before editing, even when the steer itself is logged at set closure.
    present = read_steps(text)
    if present is None and (section(text, "Design Plan Steps") or "").strip() != NOT_YET_DRAFTED:
        raise ValueError("cannot identify steps present at frame change")
    steps = [step["name"] for step in present or []]
    return activity_fields(subject, [str(len(steps)), *steps])


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def inventory_steps(fields):
    count, *steps = activity_data(fields)["value"]
    if str(len(steps)) != count or len(set(steps)) != len(steps):
        raise ValueError("invalid step inventory")
    return steps


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def missing_step_answers(design_path, fields, checks):
    steps = inventory_steps(fields)
    prefix = fields["Entry"] + "--"
    event = (design_path, "Design Log Entries", "Entry: " + fields["Entry"])
    answered = set()
    for check in checks:  # review["records"]["Builder Checks"]
        if check["Kind"] != "step at frame change" or not check["Check"].startswith(prefix):
            continue
        step = check["Check"][len(prefix):]
        if step not in steps or step in answered or event not in place_list(check["Places Checked"]):
            raise ValueError("invalid step answer", step)
        if check["Result"].strip():
            answered.add(step)
    return set(steps) - answered


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def offer_allowed(milestones, at_step_back, reviewed_current_steps):
    return milestones == (True, True) and (at_step_back or reviewed_current_steps)


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def applied_answers(design_path, sources, checks):
    index = issue_index(design_path, sources)
    for check in checks:
        if check["Kind"] != "applied issue":
            continue
        place, pair = index.get(check["Check"], (None, None))
        if not pair or place not in place_list(check["Places Checked"]):
            raise ValueError("unknown applied issue")
        yield pair, check["Result"]


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def issue_index(design_path, sources):
    # Read sources from logged settlements across versions through this reading.
    # Each holds the settling Entry and retained (report path, Finding) pairs in Finding order.
    index = {}
    for entry, pairs in sources:
        place = (design_path, "Design Log Entries", "Entry: " + entry)
        for number, pair in enumerate(pairs, 1):
            index[entry + "--" + str(number)] = (place, pair)
    return index


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def issues_after_pass(outstanding, checks):
    """Keys are (source report path, Finding key). For each completed pass supply applied_answers over its Builder Checks."""
    remaining = set(outstanding)
    seen = set()
    for key, result in checks:
        state, _, account = result.partition(" ")
        if key not in remaining or key in seen or not account.strip() or state not in ("open", "verified"):
            raise ValueError("invalid applied issue", key)
        seen.add(key)
        if state == "verified":
            remaining.remove(key)
    if outstanding - seen:
        raise ValueError("missing applied issue", outstanding - seen)
    return remaining


# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def issues_at_apply(retained, values):
    # Use the existing findings and their settlement verdicts, never a later edit to their report.
    if values == "apply":
        return issues_after_pass(set(retained), [])
    if not isinstance(values, list) or len(values) < 5 or values[0] != "apply" or (len(values) - 1) % 4:
        raise ValueError("invalid Apply decision")
    for state, reason in zip(values[3::4], values[4::4]):
        if state not in ("verified", "open") or not isinstance(reason, str) or not reason.strip():
            raise ValueError("invalid Apply state or reason")
    checks = [((path, key), state + " " + reason)
              for path, key, state, reason in zip(values[1::4], values[2::4], values[3::4], values[4::4])]
    return issues_after_pass(set(retained), checks)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def step_back_answer(values, standing_plan, retained, logged):
    if values == "apply" or isinstance(values, list):
        if not standing_plan:
            raise ValueError("Apply requires a standing plan")
        return "apply", issues_at_apply(retained, values)
    if values in ("design reassessment", "steer") or (values == "approved" and standing_plan):
        return values, set()
    raise ValueError("invalid step-back answer in " + ("recorded history" if logged else "proposed entry"))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def accepted_source(entry, path, contents, digest, proof):
    # Capture the report digest with the verified proof at append, before work can change.
    # For earlier records use their own acceptance checks before extracting pairs.
    kind, _, fields = entry
    if not proof or report_digests([contents]) != digest:
        raise ValueError("missing or changed issue evidence")
    stamp = report_stamp(contents)
    failed = kind == "self-review" and str(activity_data(fields).get("value", "")).startswith("failed:")
    if failed:
        if stamp or activity_data(fields)["value"] != "failed:" + proof:
            raise ValueError("failure receipt mismatch")
    elif not stamp or stamp != proof:
        raise ValueError("missing passing stamp")
    report = read_report(contents)
    verdicts = last_words(report)
    pairs = [(path, key) for key in verdicts if verdicts[key] in ("design flaw", "implementation flaw", "nit")]
    return (fields["Entry"], pairs), not failed


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def report_digests(accepted_texts):
    """Return the digest of each accepted text in log order."""
    canonical = (body.replace("\r\n", "\n").replace("\r", "\n") for body in accepted_texts)
    return "; ".join(hashlib.sha256(body.encode("utf8")).hexdigest() for body in canonical)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reload_failure(root, entry, path, body=None):
    digest = entry[2].get("Report Digests", "").split("; ")[0]
    # The retained digest is part of the accepted entry, never recomputed from live inputs.
    report = root / path
    receipt = report.with_suffix(".unsuccessful")
    if not receipt.is_file():
        raise ValueError("missing failure receipt")
    return accepted_source(entry, path, report.read_text(encoding="utf8") if body is None else body, digest, read(receipt))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def retained_sources(root, design_path, entry, prefix):
    # Read the accepted report and each judgment, in acceptance order. The
    # original proof for legacy records must be reconciled before migration.
    kind, count, fields = entry
    kinds = (*READINGS, *REVIEWS, JUDGMENT, *AUDITS)
    if kind not in kinds:
        return []
    retained = sum(int(fields.get(k, 0)) for k in ("Design Flaws", "Implementation Flaws", "Nits"))
    related = fields.get("Settled Judgments", "none")
    names = [fields["Entry"]] + ([] if related == "none" else related.split("; "))
    digests = fields.get("Report Digests", "").split("; ")
    legacy = "Report Digests" not in fields and not any("Report Digests" in f for _, _, f in prefix)
    if legacy:
        # Earlier plan reports with no linked inputs can still verify themselves.
        # For other historical inputs require reconciliation under the original form.
        if related != "none" or (kind == "self-review" and over_applied(prefix)):
            raise ValueError("reconcile prior settlement evidence")
        digests = [None]
    elif len(names) != len(digests) or not all(digests):
        raise ValueError("reconcile prior settlement evidence")
    out = []
    for name, digest in zip(names, digests):
        report_kind, number = name.rsplit("-", 1)
        path = report_file(root / design_path, report_kind, int(number))
        if not path.is_file():
            raise ValueError("missing settlement evidence")
        body = (path.read_bytes().decode("utf8") if name != fields["Entry"]
                else path.read_text(encoding="utf8"))
        report = read_report(body)
        if legacy:
            stamp = report_stamp(body)
            if not stamp or stamp.split()[1] != report_hash(root, body, [], None, path, review_digest(kind, prefix)):
                raise ValueError("reconcile prior settlement evidence")
        if report["title"].get("Entry", ("",))[0] != name or (not legacy and report_digests([body]) != digest):
            raise ValueError("changed settlement evidence")
        rel = path.relative_to(root).as_posix()
        if name == fields["Entry"] and kind == "self-review" and str(activity_data(fields).get("value")).startswith("failed:"):
            source, _ = reload_failure(root, entry, rel, body)
        else:
            proof = report_stamp(body)
            if not proof:
                raise ValueError("missing passing stamp")
            verdicts = last_words(report)
            source = name, [(rel, k) for k, v in verdicts.items() if v in ("design flaw", "implementation flaw", "nit")]
        out.append(source)
    if len(out[0][1]) != retained:
        raise ValueError("settlement count mismatch")
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def applied_history(root, design_path, choice_key, text, *, through=None, accepted=None):
    # In activity_problems pass its text argument unchanged and report ValueError before write_design.
    # The same decoder serves the append candidate, restart and summary. In the
    # candidate reading include the proposed entry before publishing the log.
    entries = log_entries(text)[:through]
    index, = [i for i, e in enumerate(entries) if e[0] == "step-back-choice" and e[2]["Entry"] == choice_key]
    choice = activity_data(entries[index][2])["value"]
    end = next((i for i, (kind, _, f) in enumerate(entries) if i > index and kind == "step-back-choice"
                and is_apply_choice(activity_data(f).get("value"))), len(entries))
    entries = entries[:end]
    if not is_apply_choice(choice):
        raise ValueError("no Apply")
    sources = {}
    for position, entry in enumerate(entries):
        if position > index and entry[0] == "self-review" and over_applied(entries[:position]):
            continue
        sources[entry[2]["Entry"]] = retained_sources(root, design_path, entry, entries[:position])
    events = []
    passed = False
    for position, entry in enumerate(entries[index + 1:], index + 1):
        kind, count, fields = entry
        if kind == "applied-reading":
            data = activity_data(fields)
            if data["value"] != choice_key:
                raise ValueError("wrong Apply")
            events.append((kind, fields["Entry"], data["subject"], []))
            passed = False
        elif kind == "self-review" and over_applied(entries[:position]):
            path = report_file(root / design_path, kind, count).relative_to(root).as_posix()
            body = (root / path).read_text(encoding="utf8")
            value = activity_data(fields)["value"]
            if value.startswith("failed:"):
                source, passed = reload_failure(root, entry, path, body)
            else:
                source, passed = accepted_source(entry, path, body, fields["Report Digests"].split("; ")[0], value)
            report = read_report(body)
            if report["title"]["Entry"][0] != fields["Entry"]:
                raise ValueError("wrong report")
            starts = [k.split(": ", 1)[1] for p, h, k in named_places(section(body, "Reading") or "")
                      if p == design_path and h == "Design Log Entries" and k and k.startswith("Entry: applied-reading-")]
            if len(starts) != 1:
                raise ValueError("missing or ambiguous start")
            events.append((kind, source, starts[0], report["records"].get("Builder Checks", [])))
        elif kind in ("entered", "apply"):
            passed = False
            events.append(("boundary", None, None, []))
        elif (kind == "result-reviewed" and activity_data(fields).get("value") == "approved"
              or kind in ("review-started", "commit-authorized", "committed", "applied-without-commit")):
            if kind in ("result-reviewed", "review-started", "commit-authorized") and over_applied(entries[:position + 1]) and not passed:
                raise ValueError("no successful applied reading")
            if kind != "review-started":
                events.append(("approval", fields["Entry"], None, []))
        else:
            # Expand all other accepted reports in log order, including accompanying judgments.
            for source in sources.get(fields["Entry"], []):
                events.append(("settlement", source, None, []))
    initial = [source for _, _, f in entries[:index] for source in sources.get(f["Entry"], [])]
    retained = {pair for _, pairs in initial for pair in pairs}
    due = replay_apply(retained, choice, events, design_path, initial)
    if accepted is not None:
        accepted.extend(initial)
        accepted.extend(record for kind, record, _, _ in events if kind in ("settlement", "self-review"))
    return due, passed, events


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def issues_due(accepted, outstanding):
    table = draft_decision_table("Issues Due at a Reading", "specs/methodology/working-files/checks-report/settlement.md", level=3)
    due = set()
    for pair in accepted:
        facts = {"Retained flaw or nit by the start?": True, "Source evidence accepted?": True,
                 "Already verified?": pair not in outstanding}
        if constructs.evaluate(*table, ["Answer due?"], facts)["Answer due?"] == "true":
            due.add(pair)
    return due


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def replay_apply(retained, choice, history, design_path, sources):
    # Decode the append-only log in order. Use only starts for this Apply.
    # Completion names the start in the authenticated report, never a caller's offset.
    due = issues_at_apply(retained, choice)
    known = set(retained)
    active = list(sources)
    started = None
    used = set()
    for kind, record, binding, checks in history:
        if kind == "boundary":
            started = None
            continue
        if kind == "approval":
            if due:
                raise ValueError("unresolved applied issues at " + record + ": " + str(sorted(due)))
            continue
        if kind == "applied-reading":
            if record in used:
                raise ValueError("reused start")
            used.add(record)
            started = (record, binding, issues_due(known, due))
            continue
        if kind == "self-review":
            if not started or started[:2] != (binding, record[0]):
                raise ValueError("unmatched reading")
            eligible = started[2]
            left = issues_after_pass(eligible, applied_answers(design_path, active, checks))
            due.difference_update(eligible - left)
            started = None
        elif kind != "settlement":
            raise ValueError("unknown event")
        active.append(record)
        new = set(record[1]) - known
        due.update(new)
        known.update(new)
    return due


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
def valid_cause_links(flaw, keys):
    try:
        linked_causes(flaw, keys)
        return True
    except ValueError:
        return False


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records
def is_apply_choice(value):
    return value == "apply" or (isinstance(value, list) and value[:1] == ["apply"])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def check_issue_history(design, text, entries, appending):
    choice = None
    for index, (kind, _, fields) in enumerate(entries):
        if kind == "step-back-choice":
            value = activity_data(fields).get("value")
            standing = offer_allowed(activity_progress(entries[:index], steer_changes(text)), True, False)
            if is_apply_choice(value):
                if not standing:
                    raise ValueError("Apply requires a standing plan")
                if choice:
                    root = repo_root()
                    applied_history(root, rel_to(design, root), choice, text)
                choice = fields["Entry"]
            elif value == "approved":
                step_back_answer(value, standing, set(), logged=not (appending == kind and index == len(entries) - 1))
        if kind == "applied-reading":
            data = activity_data(fields)
            number = 1 + sum(e[0] == "self-review" for e in entries[:index])
            if (not choice or not over_applied(entries[:index]) or data.get("value") != choice
                    or data.get("subject") != "self-review-" + str(number)):
                raise ValueError("unmatched reading")
    if choice:
        root = repo_root()
        accepted = []
        path = rel_to(design, root)
        due, _, _ = applied_history(root, path, choice, text, accepted=accepted)
        if appending is None:
            for answer, (_, pair) in issue_index(path, accepted).items():
                if pair in due:
                    print("open applied issue: %s [%s], Check %s" % (*pair, answer))


if __name__ == "__main__":
    sys.stderr.write("run a skill's entry script, not this shared code: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill\n")
    sys.exit(2)

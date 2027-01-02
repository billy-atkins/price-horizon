"""Resolve for constructs."""

import reading
from . import _parse_records as modeling_parse_records
import feel
from . import _citations as constructs_citations
from . import _declarations as constructs_declarations
from . import _feel as constructs_feel
from . import _fields as constructs_fields
from . import _forms as constructs_forms
from datetime import datetime
from datetime import timedelta
from datetime import timezone
import re


def computed_columns(values, table):
    return [c.strip() for c in values.get("Computed", "").split(",") if c.strip() and c.strip() in table["header"]]


# ---------------------------------------------------------------------------------------------------------------
# The one evaluator the skills share: a Decision Table of the canon run as it is written


class Undecided(Exception):
    """Raised in place of null for a case no row matches, in a Decision Table taking one row with no Default Output."""


class Overlapping(Exception):
    """A case two rows of a Decision Table match where its hit policy forbids it: any two under Unique, two giving
    different outcomes under Any."""


def absent_of(header, idx, domains, facts):
    """-> for each condition column, whether its values hold an absent one: its values matching null, or its
    Facts record saying its fact may be absent. The rule checks and the evaluator read `-` against it alike."""
    return [bool(domains.get(header[k]) and constructs_forms.matches(domains[header[k]], constructs_fields.NULL))
            or header[k] in facts and facts[header[k]][2] == constructs_declarations.answers("Fact.May Be Absent")[0] for k in idx]


def as_read(x):
    """A value a caller gives -> the form the checks read a cell against: a yes or no as the word FEEL writes it,
    `true` or `false`, and a number as a float; any other value as it is."""
    if x is True or x is False:
        return "true" if x else "false"
    if isinstance(x, int):
        return float(x)
    return x


def _given_text(x):
    """A value given for a fact, or an absent one -> the text a cell's test would write it as."""
    return "null" if x is constructs_fields.NULL else repr(x) if isinstance(x, float) else f'"{x}"' if isinstance(x, str) else str(x)


def resolve(cell, given):
    """A cell read by feel -> the same cell, each end of a comparison or a range naming a fact, as `< pause end` or
    `[1..max term]`, given that fact's value from `given`. A comparison or a range ending at an absent fact is
    ("unknown",), a test giving null. A fact the case does not give raises KeyError, a fault of the call, never matched
    as no hit."""
    neg, tests = cell

    def end(text):
        text = text.strip()
        return _given_text(given[text]) if constructs_fields._end(text) and constructs_fields._end(text)[0] == "name" else text

    out = []
    for t in tests:
        if t[0] != "sym" or not t[2]:
            out.append(t)
            continue
        m = re.fullmatch(r'([\[\(])\s*(.+?)\s*\.\.\s*(.+?)\s*([\]\)])', t[1])
        if m:
            low, high = end(m.group(2)), end(m.group(3))
            out.append(("unknown",) if "null" in (low, high) else constructs_forms._test(f"{m.group(1)}{low}..{high}{m.group(4)}"))
            continue
        op, rest = re.fullmatch(r'(<=|>=|<|>|=)\s*(.+)', t[1]).groups()
        value = end(rest)
        out.append(constructs_forms._test(value) if op == "=" else ("unknown",) if value == "null" else constructs_forms._test(f"{op} {value}"))
    return neg, out


def _outputs_ranked(values):
    """The table's Output Values -> {outcome column: [its values, the first highest]}, read as the checks read it."""
    return constructs_forms._ranked(values.get("Output Values", "")) or {}


def rank(values, outputs, row):
    """-> the place a row's outcome stands in the table's Output Values, read as the checks read that field."""
    ranked = _outputs_ranked(values)
    return tuple(ranked[o].index(_outcome(row[o].strip())) if o in ranked and _outcome(row[o].strip()) in ranked[o]
                 else len(ranked.get(o, ())) for o in outputs)


def aggregate(policy, outcomes):
    """-> the sum, the count, the least or the greatest of the matched rows' one outcome, as `Collect sum`,
    `Collect count`, `Collect min` or `Collect max` gives it."""
    if policy == "Collect count":
        return len(outcomes)
    nums = [constructs_fields._num(o.strip()) for o in outcomes]
    return {"Collect sum": sum, "Collect min": min, "Collect max": max}[policy](nums)


def _default_items(values, outputs):
    """-> {outcome column: value}, as a Default Output gives them, a column it leaves out among none."""
    field = values["Default Output"].strip()
    if len(outputs) == 1:
        return {outputs[0]: field}
    return {k.strip(): v.strip() for k, _, v in (i.partition(":") for i in field.split("\n"))}


def default_output(values, outputs):
    """-> the Default Output as a row the case matched, {outcome column: value}, its value read as the checks read
    that field: the field's one value for a table of one outcome column, and each column's value the field names for
    a table of several, so a case the Default Output takes reads as a case a row decides."""
    named = _default_items(values, outputs)
    return {o: named[o] for o in outputs}


def _has_default(values):
    return "Default Output" in values and values["Default Output"].strip() not in ("", "none")


def _outcome(v):
    """An outcome cell's value, a word quoted or plain alike; a quoted value that would read as another kind
    plain, `"5"`, stays quoted, a word and not that value."""
    if re.fullmatch(r'"[^"]*"', v) and constructs_fields._value(v[1:-1]) is None and v[1:-1] not in ("null", "-", "true", "false"):
        return v[1:-1]
    return v


def _shown(x, kinds):
    """A case's value as FEEL writes it, not as its place on its line: a date, a date and time, a time or a
    duration; an absent value as `null`."""
    if x is constructs_fields.NULL:
        return "null"
    if not isinstance(x, float) or kinds <= {"number"}:
        return x
    if kinds == {"date"} or kinds == {"date and time"}:
        s = (datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=x)).isoformat()
        return f'date("{s[:10]}")' if kinds == {"date"} else f'date and time("{s}")'
    if kinds == {"time"}:
        s = int(x) % 86400
        return f'time("{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}")'
    sign, n = ("-" if x < 0 else ""), abs(x)
    if kinds == {"years and months duration"}:
        return f'duration("{sign}P{int(n) // 12}Y{int(n) % 12}M")'
    if kinds == {"days and time duration"}:
        d, rest = divmod(n, 86400)
        h, rest = divmod(rest, 3600)
        mi, s = divmod(rest, 60)
        return f'duration("{sign}P{int(d)}DT{int(h)}H{int(mi)}M{s:g}S")'
    return x

# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# a Facts record's Values written as one citation, of the section holding a closed set, its record section or its keyed Basic Table; and the resolver
# the record types set, (the file's text, the cell) -> the identifying values of the records it cites, or None
CLOSED_SET = None

# the title of a file's Facts sections, the Fact type's Plural Name, which the record types read from its declaration
FACTS_SECTION = None

# and the resolver of a fact a Decision Table reads from another file, (the table's file, the citation, the fact's
# name) -> (Type, Values, May Be Absent), or None
READ_FACT = None


def configure_fact_readers(section, closed_set, read_fact):
    """Install the current record declarations for all readers of facts."""
    global FACTS_SECTION, CLOSED_SET, READ_FACT
    FACTS_SECTION, CLOSED_SET, READ_FACT = section, closed_set, read_fact


def with_reads(own, read):
    """A construct's facts in scope: its file's own `own`, then each its Reads cites that its file does not declare."""
    return dict(own, **{n: d for n, d in read.items() if n not in own})


def fact_records(body, sections):
    """Each record of a file's Facts sections, read through parse_records, the one reader -> [(line, name,
    {field: value})], a Values citing a closed set read as the quoted list of its members."""
    out = []
    for lineage, (h, end) in sections.items():
        if reading.leaf(lineage) != FACTS_SECTION:
            continue
        records, _ = modeling_parse_records.parse_records(body, lineage)
        for rec in records:
            values = {k: v for k, v, _ in rec if k is not None and isinstance(v, str)}
            out.append((rec[0][2] + 1, values.get("Name", ""), {k: v for k, v in values.items() if k != "Name"}))
    for _, _, d in out:
        members = CLOSED_SET(body, d["Values"]) if CLOSED_SET and constructs_citations.CITATION.fullmatch(d.get("Values", "")) else None
        if members is not None:
            # a key written in backticks is a value without them, as a guard or a cell tests it
            d["Values"], d["cited"] = ", ".join('"%s"' % re.sub(r"^`([^`]*)`$", r"\1", m) for m in members), d["Values"]
    return out


def facts_of(records):
    """The facts a file's Facts records declare -> {name: (Type, Values, May Be Absent)}."""
    return {n: (d.get("Type", ""), d.get("Values", "none"), d.get("May Be Absent", constructs_declarations.answers("Fact.May Be Absent")[1])) for _, n, d in records}


def _formless(problem):
    """Whether a problem the expression module reports is a form FEEL does not have."""
    return "in no form" in problem


def _unheld(problem):
    """The name a problem the expression module reports names outside its context, a fact's or a function's, or None."""
    m = re.match(r"(?:a name no fact declares|a call of a function FEEL does not build in): (.+)", problem)
    return m and m.group(1)


def _expression_problems(problems, what):
    """An expression's problems but its form, which its place reports -> [message], a name outside its context
    worded as one."""
    return [f"{what} naming what its context does not hold: {_unheld(p)}" if _unheld(p) else f"{p}, in {what}"
            for p in dict.fromkeys(problems) if not _formless(p)]


def _plain(cell):
    """Whether a cell is a word written plain, the canon's departure for a cell outside a Computed column."""
    return constructs_forms._tests(cell.strip()) == [("is", cell.strip(), "word")]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
def _value_list_problems(text, what):
    """A value list, a Facts record's Values or an Input Values item, as FEEL's unary tests read by FEEL's grammar
    alone, its context holding no fact -> [message], each problem once: a form they do not have, a name, or a call,
    an operator or a range's ends given what it does not take."""
    if text == "none":
        return []
    if not text.strip():
        return [f"{what} in no form FEEL's unary tests have: empty"]
    problems = list(dict.fromkeys(feel.check_tests(text, {})))
    return [f"{what} in no form FEEL's unary tests have: {p}" for p in problems if _formless(p)] \
        + _expression_problems(problems, what)


def _named(value):
    """A list field's items, `Header: cell` each -> {header: cell}."""
    out = {}
    for item in value.split("\n"):
        h, _, c = item.partition(":")
        if h.strip() and c.strip():
            out[h.strip()] = constructs_feel.feel(c.strip())
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Condition's Fact
def domains_of(header, idx, values, facts):
    """Each condition's values: its Input Values item, a question's `true` and `false`, or its Facts record's Values,
    `null` among them where its fact may be absent -> {header: cell}."""
    given = values.get("Input Values", "")
    # an item in a form the checks do not read gives its column no values, so its coverage is read
    domains = {h: d for h, d in _named(given).items() if not constructs_forms.symbolic(d)}
    for k in idx:
        h = header[k]
        if h.endswith("?"):
            domains[h] = (False, [("is", "true", "boolean"), ("is", "false", "boolean")])
        if h in facts:
            _, fvalues, absent = facts[h]
            dom = domains.get(h) or (constructs_feel.feel(fvalues) if fvalues != "none" else None)
            if dom and constructs_forms.symbolic(dom):
                dom = None  # Values in a form the checks do not read give the column none
            if dom and absent == constructs_declarations.answers("Fact.May Be Absent")[0]:
                dom = (dom[0], dom[1] + [("null",)])
            if dom:
                domains[h] = dom
    return domains

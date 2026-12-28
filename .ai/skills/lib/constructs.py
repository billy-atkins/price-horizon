"""The construct checks: what the canon's constructs let a script decide. audit-specs runs them over
the specs, the design script's --check-design over each construct a design's step holds in its Draft, before the apply,
and design-specs' --check-constructs on the files an apply wrote, each through run_checks, the one copy.

A construct is found by its declaration, a **Construct:** field, and read from the block the
declaration opens: its fields, then its tables. Each check here decides structure from the files
alone; what a guard's fact means, what a state's work is, and whether the right construct was
chosen stay with the Construct choice and form reading audit.
"""
import contextlib
import re
from contextvars import ContextVar
from datetime import datetime, timedelta, timezone
from functools import cache

import expressions
import reading

RULE = "modeling-constructs.md § Constructs"
DECLARING = "modeling-constructs.md § Defining Constructs § Declaring a Construct"
CONSTRUCT = f"{RULE} § Construct"
DECLARED_RULE = f"{RULE} § Declared Construct"
ORDERED = f"{RULE} § Ordered Construct"
CONFIGURED = f"{RULE} § Configured Construct"
KEYED = f"{RULE} § Keyed Construct"
# the file holding the definitions, so a Construct field written there cites one without its path
HOME = "specs/methodology/modeling-constructs.md"
# the file holding the table of a diagram's fields
DIAGRAMS_HOME = "specs/methodology/diagrams.md"
PART_IDENTIFIER = f"{KEYED} § Part Identifier"

DEFINING = "modeling-constructs.md § Defining Constructs"
FIELDS_RULE = "modeling-constructs.md § Fields"
INHERITANCE = f"{DEFINING} § Inheritance"
MODIFIERS = f"{DEFINING} § Modifiers"
INTERFACES = f"{DEFINING} § Interfaces and Members"
REFERENCES = f"{DEFINING} § References and Names"
# @canon-spec specs/methodology/modeling-constructs.md § Constructs
# each construct's definition as this script reads it, in its order: its Modifier, the definitions it extends and the
# interfaces it implements; definition_findings holds the copy to the definitions
DEFINITIONS = {
    "Construct": ("Abstract", (), ()),
    "Declared Construct": ("Interface", (), ()),
    "Ordered Construct": ("Interface", (), ()),
    "Configured Construct": ("Interface", (), ()),
    "Keyed Construct": ("Interface", (), ()),
    "Tabular Construct": ("Abstract", ("Construct",), ()),
    "Decision Table": (None, ("Tabular Construct",), ("Declared Construct", "Ordered Construct", "Configured Construct", "Keyed Construct")),
    "DAG": (None, ("Tabular Construct",), ("Declared Construct", "Ordered Construct", "Keyed Construct")),
    "State Machine": (None, ("Tabular Construct",), ("Declared Construct", "Configured Construct", "Keyed Construct")),
    "Algorithm": (None, ("Tabular Construct",), ("Declared Construct", "Ordered Construct", "Configured Construct", "Keyed Construct")),
    "Constraint": (None, ("Tabular Construct",), ("Declared Construct", "Configured Construct", "Keyed Construct")),
    "Basic Table": (None, ("Tabular Construct",), ("Keyed Construct",)),
    "Record Form": (None, ("Construct",), ("Declared Construct", "Keyed Construct")),
}
# the constructs a **Construct:** field may name: each concrete definition implementing Declared Construct, a Record Form
# among them, declaring a record type
NAMES = tuple(n for n, (modifier, _, implements) in DEFINITIONS.items() if modifier is None and "Declared Construct" in implements)
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs
# each table of the fields a definition, a construct or an interface's members declare, by the section defining it, copied here as this script reads it,
# in its order: each field's Required, Default Value and Values cells, and an interface's member's Specified By in SPECIFIED_BY;
# field_table_findings holds each copy to its table
DECLARED = "Constructs § Declared Construct"
FIELD_TABLES = {
    # @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
    # the root's own field, which every construct's instance may declare
    "Constructs § Construct": (
        ("Why", "false", "none", "text"),
    ),
    "Defining Constructs": (
        ("Modifier", "false", "none", '"Abstract", "Interface"'),
        ("Extends", "where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces", "", "text"),
        ("Implements", "false", "none", "text"),
    ),
    DECLARED: (
        ("Construct", "true", "", "text"),
        ("Extends", "false", "none", "text"),
    ),
    "Constructs § Ordered Construct": (
        ("Order", "where the construct leaves open the order it takes its inputs or gives its results in", "", "text"),
    ),
    "Constructs § Configured Construct": (
        ("Held In", "false", "none", "text"),
    ),
    "Constructs § Decision Table": (
        ("Hit Policy", "false", "Unique", "`§ Constructs § Decision Table`"),
        ("Reads", "false", "none", "text"),
        ("Conditions", "true", "", "text"),
        ("Computed", "false", "none", "text"),
        ("Annotations", "false", "none", "text"),
        ("Input Values", "false", "none", "text"),
        ("Output Values", "where its hit policy is Priority or Output order", "", "text"),
        ("Default Output", "false", "none", "text"),
    ),
    "Constructs § Algorithm": (
        ("Inputs", "true", "", "text"),
        ("Output", "true", "", "text"),
        ("Runs When", "true", "", "text"),
        ("Precision", "false", "34", "text"),
        ("Rounding Mode", "false", "half even", "text"),
    ),
    # @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
    "Constructs § DAG": (
        ("Runs When", "true", "", "text"),
        ("Reads", "false", "none", "text"),
    ),
    "Constructs § State Machine": (
        ("Protocol", "false", "false", '"true", "false"'),
        ("Recorded In", "false", "none", "text"),
        ("Reads", "false", "none", "text"),
    ),
    # @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
    "Constructs § Constraint": (
        ("Reads", "false", "none", "text"),
    ),
    # @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
    "Constructs § Record Form": (
        ("Plural Name", "true", "", "text"),
        ("Modifier", "false", "none", '"Abstract"'),
        ("Reference Key", "where it extends no type", "", "text"),
    ),
    # @canon-spec specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
    "Constructs § Tabular Construct": (
        ("Table Name", "where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table", "", "text"),
    ),
    # @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
    "Constructs § Basic Table": (
        ("Required", "false", "none", "text"),
    ),
    "Constructs § Keyed Construct": (
        ("Reference Key", "false", "none", "text"),
        ("Locator", "true", "", "text"),
    ),
    # a record section's own fields, the Record Form's second table of fields
    "Constructs § Record Form #2": (
        ("Diagrams", "false", "none", "text"),
        ("Records", "true", "", "text"),
    ),
    # @canon-spec specs/methodology/diagrams.md § Diagrams
    "Diagrams": (
        ("Caption", "true", "", "text"),
        ("Sources", "true", "", "text"),
    ),
}
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
# who gives each interface's members, in its table's order: Definition, Instance, or Definition Or Instance
SPECIFIED_BY = {
    "Constructs § Declared Construct": ("Instance", "Instance"),
    "Constructs § Ordered Construct": ("Instance",),
    "Constructs § Configured Construct": ("Instance",),
    "Constructs § Keyed Construct": ("Definition Or Instance", "Definition"),
}


# @canon-spec specs/methodology/modeling-constructs.md § Fields
INSTALLED = {
    "Field.Required": ("true", "false"), "Record.Unique": ("true", "false"),
    "State.Initial": ("true", "false"), "State.Terminal": ("true", "false"),
    "State Machine.Protocol": ("true", "false"), "Fact.May Be Absent": ("true", "false"),
    "Task.Tolerated": ("true", "false"),
}
_conventions = {}


def answers(role):
    return _conventions.get(role, INSTALLED[role])


def table_home(title):
    """-> the file holding the table of fields FIELD_TABLES keeps by `title`."""
    return DIAGRAMS_HOME if title == "Diagrams" else HOME


def table_rule(title):
    """-> the section holding the table of fields FIELD_TABLES keeps by `title`, as a finding names it."""
    return table_home(title).rpartition("/")[2] + " § " + title


def _derive():
    """Each constant worked out from FIELD_TABLES and SPECIFIED_BY, set as the module's own: run once as the module
    loads, and again by drafted_copy as a design's Drafts leave the copy and as it is restored."""
    global MEMBERS, SPECIFIED, OWN_DEFINITION_FIELDS, DEFINITION_FIELDS, FIELD_TABLE, ROOT_FIELDS, OWN_FIELDS, REQUIRED
    global FIELD_RULE, FIELD_VALUES, DEFAULTS
    # the members each interface asks for, its table of members' fields
    MEMBERS = {t.split(" § ")[-1]: tuple(f for f, _, _, _ in rows) for t, rows in FIELD_TABLES.items()
               if DEFINITIONS.get(t.split(" § ")[-1], (None,))[0] == "Interface"}
    # each interface's members with who gives them
    SPECIFIED = {t.split(" § ")[-1]: dict(zip(MEMBERS[t.split(" § ")[-1]], who)) for t, who in SPECIFIED_BY.items()}
    # a definition's own fields, never an interface's members though a member share a key
    OWN_DEFINITION_FIELDS = tuple(f for f, _, _, _ in FIELD_TABLES["Defining Constructs"])
    # the fields a definition, never an instance, gives: its own, and each member Specified By Definition
    DEFINITION_FIELDS = tuple(f for f, _, _, _ in FIELD_TABLES["Defining Constructs"] if f != "Extends") \
        + tuple(m for ms in SPECIFIED.values() for m, who in ms.items() if who == "Definition")
    # each field with the section giving it; and the fields each declared construct's instances declare beyond its
    # Construct field, in order: each member Specified By Instance of the interfaces it implements, in its Implements'
    # order, then its own, a member Specified By Definition Or Instance it leaves to its instances among them
    FIELD_TABLE = tuple((f, title.split(" § ")[-1], r, d) for title, rows in FIELD_TABLES.items() for f, r, d, _ in rows)
    # every construct's instance may declare the root's fields, after every field its interfaces and its own section give
    ROOT_FIELDS = tuple(f for f, _, _, _ in FIELD_TABLES["Constructs § Construct"])
    OWN_FIELDS = {c: tuple(f for i in DEFINITIONS[c][2] for f, who in SPECIFIED.get(i, {}).items() if who == "Instance" and f != "Construct")
                  + tuple(f for f, fc, _, _ in FIELD_TABLE if fc == c and f not in ROOT_FIELDS) + ROOT_FIELDS for c in NAMES}
    REQUIRED = {c: tuple(f for f, fc, req, _ in FIELD_TABLE if fc == c and req == answers("Field.Required")[0]) for c in NAMES}
    # each field with the section defining it, and with its Values cell
    FIELD_RULE = {f: table_rule(title.split(" #")[0]) for title, rows in FIELD_TABLES.items() for f, _, _, _ in rows}
    FIELD_VALUES = {f: v for rows in FIELD_TABLES.values() for f, _, _, v in rows}
    DEFAULTS = {f: d for f, _, _, d in FIELD_TABLE if d}


_derive()


def field_rule(name, key):
    """The section defining a construct's field: the construct's own where it declares the field, else the shared."""
    for title, rows in FIELD_TABLES.items():
        if title.endswith("§ " + name) and any(f == key for f, _, _, _ in rows):
            return table_rule(title)
    return FIELD_RULE[key]


def field_values(name, key):
    """The Values cell of a construct's field: the construct's own where it declares the field, as a record type's Modifier, else the shared."""
    for title, rows in FIELD_TABLES.items():
        if title.endswith("§ " + name):
            for f, _, _, v in rows:
                if f == key:
                    return v
    return FIELD_VALUES.get(key, "text")
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# the fields whose value is a list, each item beneath the field's key, an Algorithm's Inputs and Output taking none
# on the key's line; a Default Output is one where its table has several outcome columns
LIST_FIELDS = ("Inputs", "Output", "Reads", "Input Values", "Output Values", "Held In")
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# DMN's hit policies; Unique is the default value, reported where it is written
POLICIES = ("Any", "Priority", "First", "Rule order", "Output order",
            "Collect", "Collect sum", "Collect count", "Collect min", "Collect max")

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# a States table's headers
STATES = ["State", "Description", "Initial", "Terminal"]
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# each construct's tables, by their headers; None where a Decision Table's columns are its own
FORMS = {
    "State Machine": [STATES, ["From", "To", "Trigger"]],
    "DAG": [["Task", "Work", "Depends On"]],
    "Algorithm": [["Step", "Action"]],
    "Constraint": [["Constraint", "Applies To", "Enforced By"]],
    "Decision Table": [None],
}
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# a table of fields' columns, and a record type's tables: a table of its section fields, where it declares any, then its
# table of record fields
SECTION_FIELDS = ["Field", "Required", "Default Value", "Values", "Holds"]
RECORD_FIELDS = ["Field", "Unique", "Required", "Default Value", "Values", "Holds"]
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# the columns whose form gives `none`; no form here gives `-`, a Decision Table's `-` being its cells' own
NONE_COLUMNS = {("State Machine", "Trigger"), ("State Machine", "Guard"), ("State Machine", "Effect"),
                ("DAG", "Work"), ("DAG", "Depends On"), ("DAG", "Guard"), ("DAG", "Timeout"), ("Algorithm", "Terminates")}
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# a transition's trigger or guard of none, as a row writes it: the one copy
NONE_CELL = "none"
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# the columns a construct's table, by its place among the construct's tables, may add after its form's own: any of
# them, in this order
OPTIONAL_COLUMNS = {("State Machine", 1): ["Guard", "Effect"], ("Algorithm", 0): ["Terminates"], ("DAG", 0): ["Guard", "Timeout", "Tolerated"]}
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct § Part Identifier
# the tables a Name column may open: a Transitions table, a Decision Table, a Constraint table
NAMEABLE = {"State Machine": {1}, "Decision Table": {0}, "Constraint": {0}}
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# the column that may close a tabular construct's table, its cells blank where no why is owed. A Decision Table's is
# one of its annotations. A State Machine's Trigger Classes table takes none
WHY_COLUMN = "Why"

# @canon-spec specs/methodology/modeling-constructs.md § Fields
# a field: a line opening with its key in bold, the colon inside the bold, then a space and its value or nothing;
# a list marker and indentation before the key are no part of it, nor are the space and the backslash ending its
# line, a field's end; the one copy, which the spec checks and the record types read too
FIELD = re.compile(r'^(?P<indent>\s*)(?P<marker>-\s+)?\*\*(?P<key>[^*`]+?):\*\*(?: (?P<value>.*?))?(?P<end> \\)?$')
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# a jump as the form writes it, and the parser reading every jump: the phrase in any letters and the step number
# after it, ending at a space, a punctuation mark or the text's end
JUMP_WORDS = "Go to step"
JUMP = re.compile(r'(?i)\b' + re.escape(JUMP_WORDS) + r'\b(?:\s+(\d+)(?=$|[^\w.]|\.(?!\d)))?')
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# the opening of a comparison, and the separator of its two branches, as the form writes them
COMPARISON_OPENING = "If "
SEPARATOR_OF_BRANCHES = "; otherwise, "
# the separator as it stands in any wording, and the words a comparison is written with, which a step that is no
# comparison may fold one by
SEPARATOR_MARK = SEPARATOR_OF_BRANCHES.strip(" ")
COMPARISON_WORDS = re.compile(r"(?i)\b(?:" + SEPARATOR_MARK.strip("; ,") + "|" + COMPARISON_OPENING.strip() + r")\b")
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# an End that ends a step or a branch: the whole of it, or after a comma or a sentence's end, with punctuation or
# nothing after it, so a step opening with the verb, End the run, or a word, End-of-day, is no End; and an End
# ending a text, after its closing punctuation is trimmed
END_WORD = "End"
END = re.compile(r'(?:^|[,.] )' + END_WORD + r'(?=[.,;]|\s*$)')
END_AT_TAIL = re.compile(r'(?:^|[,.] )' + END_WORD + r'$')


def _a(name):
    return ("an " if name[0] in "AEIOU" else "a ") + name


def block_faults(given, order, required=(), noun="field", owner="its type"):
    """-> the faults of a block given against the one its type or form gives, each named on its own, as the Record Form
    lists them: each one given that `order` does not hold, one given again among them; each of `required`
    not given; and, where the ones held stand out of `order`, the order it gives them. Empty where the block holds none."""
    order, seen, extra = list(order), set(), []
    for g in given:
        extra += [g] if g not in order else [g + " again"] if g in seen else []
        seen.add(g)
    missing = [f for f in required if f not in seen]
    held = list(dict.fromkeys(g for g in given if g in order))
    want = [f for f in order if f in held]

    def some(xs):
        return ("a " + noun) if len(xs) == 1 else (noun + "s")
    faults = []
    if extra:
        faults.append(f"gives {', '.join(extra)}, {some(extra)} {owner} does not take")
    if missing:
        faults.append(f"leaves out {', '.join(missing)}, {some(missing)} {owner} requires")
    if held != want:
        faults.append(f"gives its {noun}s out of order: {owner} gives them as {', '.join(want)}")
    return faults


def block_refusal(subject, given, order, required=(), noun="field", owner="its type"):
    """-> a refusal of a block of fields, or of sections, headings, parts or columns, naming each fault block_faults finds,
    after its subject; the block given and the one wanted, where it finds none, which no caller refusing on these faults
    reaches."""
    faults = block_faults(given, order, required, noun, owner)
    if faults:
        return f"{subject} " + "; ".join(faults)
    return f"{subject} gives {', '.join(given) or 'none'}, where {owner} gives {', '.join(order)}"


def _cells(row):
    cells = re.split(r"(?<!\\)\|", row.strip())
    if cells and cells[0] == "":
        cells.pop(0)
    if cells and cells[-1] == "":
        cells.pop()
    return [cell.strip().replace(r"\|", "|") for cell in cells]


# each construct's columns renamed as its definition spells them, read in their old spelling until the application's
# tables are migrated, and reported in their old spelling anywhere else
OLD_KEYS = {"State Machine": {"state": "State", "description": "Description", "initial": "Initial", "terminal": "Terminal"},
            "DAG": {"task": "Task", "work": "Work", "depends_on": "Depends On", "guard": "Guard", "timeout": "Timeout",
                    "tolerated": "Tolerated"},
            "Constraint": {"Applies to": "Applies To", "Enforced by": "Enforced By"}}
ANY_OLD_KEY = {old: key for keys in OLD_KEYS.values() for old, key in keys.items()}


def _keyed(cells, name=None):
    """A header's cells as the definition of `name` spells them, or of any construct where it names none."""
    keys = OLD_KEYS.get(name, {}) if name else ANY_OLD_KEY
    return [keys.get(c, c) for c in cells]


# @canon-spec specs/methodology/glossary/glossary.md
# a word of a field label: opening with a capital and made of letters or digits, a hyphen joining two parts of one
# word; or, after a label's first word, made of digits alone
LABEL = r"(?:[A-Z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*|[0-9]+)"
LABEL_WORD = re.compile(f"^{LABEL}$")


# @canon-spec specs/methodology/spec-style/markdown.md § Literal Text
# literal text: a code span, one backtick to the next, literal text holding no backtick; the one reading of a
# span, which the spec checks read too
CODE_SPAN = re.compile(r'`(?P<text>[^`]+)`')


def _margin_field(line):
    """A field at the left margin, as a construct's own fields stand, opening a paragraph of their own; a field in a
    list item or indented is none."""
    m = FIELD.match(line)
    return m if m and not m["indent"] and not m["marker"] else None


def _form_of(text):
    """A text with the contents of each code span, as CODE_SPAN reads one, blanked to spaces, its backticks kept,
    so a form check never reads a jump, a separator or an End quoted as literal text as the text's own, and a span
    still stands between the words around it; places in the text are kept."""
    return CODE_SPAN.sub(lambda m: "`" + " " * len(m["text"]) + "`", text)


def jumps(text):
    """Each jump in a text: (its phrase as written, its step number or None, where it starts, where it ends)."""
    return [(m.group(0), m.group(1), m.start(), m.end()) for m in JUMP.finditer(text)]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _jump_form(rule, r, ln, text, raw, found):
    """A jump whose letters are not those of `Go to step`, or that names no step by its number, as `Go to step nine`;
    a jump naming no step has no place to end at, and is reported for its form alone. `text` is the form read, `raw`
    the cell as written, of the same length, from which a finding quotes."""
    for phrase, target, start, end in jumps(text):
        if not phrase.startswith(JUMP_WORDS):
            found.append((rule, r, ln, f"a jump not written `{JUMP_WORDS}`: {raw[start:end]}"))
        if target is None:
            shown = " ".join(raw[start:].split()[:4]).rstrip(".,;:)!?")
            found.append((rule, r, ln, f"a jump naming no step by its number: {shown}"))


def _ends_in_jump(text):
    """Whether a text's last words are its one jump naming a step, its closing punctuation aside."""
    tail = text.rstrip(" .,;:)!?")
    named = [j for j in jumps(tail) if j[1]]
    return len(named) == 1 and named[0][3] == len(tail)


def _rule_row(row):
    return set(row.replace("|", "").strip()) <= set("-: ")


def feel(text):
    """A cell -> (negated, tests), each test as `_test` sorts it into the forms the checks read, or set aside for
    the parser to judge with the names in scope, as a Decision Table's cell is judged. A cell
    written plain is one value, commas and all."""
    v = text.strip()
    if v == "-":
        return (False, [("any",)])
    m = re.fullmatch(r'not\((.*)\)', v)
    # the parenthesis `not` opens closes the cell; `not(a) and not(b)` is one expression, its own first test closing sooner
    neg, body = (True, m.group(1).strip()) if m and _balanced(m.group(1)) else (False, v)
    return neg, _tests(body)


def _balanced(text):
    """Whether each closing bracket of a text, outside its strings, closes one the text opens."""
    depth = 0
    for ch in re.sub(r'"[^"]*"', "", text):
        depth += (ch in "[({") - (ch in "])}")
        if depth < 0:
            return False
    return True


NUMBER = re.compile(r'-?(?:\d+(?:\.\d+)?|\.\d+)')
# a date, a date and time, a time of day and a duration of either kind, the expression module's copy
DATE, DATE_TIME, TIME = (expressions.LITERAL[k] for k in ("date", "date and time", "time"))
YM_DURATION, DT_DURATION = (expressions.LITERAL[k] for k in ("years and months duration", "days and time duration"))
# a fact's name, as a comparison's or a range's end names one, and a question's, the expression module's copies
FACT_NAME, QUESTION = expressions.NAME, expressions.QUESTION


def _is_name(text):
    """Whether a text is a fact's name or a question's."""
    return bool(FACT_NAME.fullmatch(text) or QUESTION.fullmatch(text))


def _feel(text):
    """Whether a text is in a form FEEL has, its names left to the judgment of their scope."""
    return not any("no form FEEL has" in p for p in expressions.check(text, {}, lambda n: True)[1])
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a list of values: each in double quotes, separated by commas; the one copy, which a quoted list and a list or a
# range are built from
QUOTED = r'"[^"]*"(?:\s*,\s*"[^"]*")*'
QUOTED_LIST = re.compile(r'\s*' + QUOTED + r'\s*')
# an absent value: `null` matches it, `-` where its column's values hold it, and `not(…)` around values
NULL = None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct § Values
def quoted_values(cell):
    """The values a Values cell lists, where it is a quoted list, or None."""
    return re.findall(r'"([^"]*)"', cell) if QUOTED_LIST.fullmatch(cell) else None


def _value(s):
    """A number, or a FEEL date, date and time to the second, time of day or duration -> (its place on one line of its
    kind, its kind), a time written with no offset placed as UTC; None for anything else, a date or a time that does not
    exist among it, and one in a named time zone, whose offset it does not write."""
    s = s.strip()
    at = re.fullmatch(r'@"([^"]*)"', s)
    if at:
        # an `@` value, read as the date, the date and time, the time or the duration it writes
        return next((v for v in (_value(f'{k}("{at.group(1)}")') for k in ("date", "date and time", "time", "duration"))
                     if v), None)
    try:
        m = DATE.fullmatch(s)
        if m:
            return datetime(*map(int, m.groups()), tzinfo=timezone.utc).timestamp(), "date"
        m = DATE_TIME.fullmatch(s)
        if m:
            *parts, frac, off = m.groups()
            tz = timezone.utc if off in (None, "Z") else timezone(
                (1 if off[0] == "+" else -1) * timedelta(hours=int(off[1:3]), minutes=int(off[4:6])))
            return datetime(*map(int, parts), tzinfo=tz).timestamp() + float(frac or 0), "date and time"
        m = TIME.fullmatch(s)
        if m:
            h, mi, sec, frac, off = m.groups()
            if int(h) > 23 or int(mi) > 59 or int(sec) > 59:
                return None
            shift = 0 if off in (None, "Z") else (1 if off[0] == "+" else -1) * (int(off[1:3]) * 3600 + int(off[4:6]) * 60)
            return int(h) * 3600 + int(mi) * 60 + int(sec) + float(frac or 0) - shift, "time"
    except ValueError:
        return None
    m = YM_DURATION.fullmatch(s)
    if m:
        sign = -1 if m.group(1) else 1
        return sign * float(int(m.group(2) or 0) * 12 + int(m.group(3) or 0)), "years and months duration"
    m = DT_DURATION.fullmatch(s)
    if m:
        sign = -1 if m.group(1) else 1
        d, h, mi, sec = (float(x or 0) for x in m.groups()[1:])
        return sign * (d * 86400 + h * 3600 + mi * 60 + sec), "days and time duration"
    return (float(s), "number") if NUMBER.fullmatch(s) else None


def _num(s):
    v = _value(s)
    return None if v is None else v[0]


def _split(body):
    """A cell's tests, split at each comma outside quotes, brackets and parentheses."""
    parts, depth, quoted, cur = [], 0, False, ""
    for ch in body:
        if ch == '"':
            quoted = not quoted
        elif not quoted and ch in "[({":
            depth += 1
        elif not quoted and ch in "])}":
            depth -= 1
        if ch == "," and not quoted and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    return parts + [cur.strip()]


def _end(s):
    """A comparison's or a range's end: a value -> (value, kind), a fact's name -> ("name", name), else None."""
    v = _value(s)
    if v:
        return v
    s = s.strip()
    if _is_name(s) and s not in ("null", "true", "false"):
        return ("name", s)
    return None


def _test(part):
    """One test: ("null",), ("is", value, kind), ("iv", low, low included, high, high included, kind), or
    ("sym", its text, the facts it names) for one whose end is a fact, or ("sym", its text, ()) for any other, which the
    checks set aside and the parser judges with the names in scope; ("eqv", its text) for a value after `=`."""
    if part == "null":
        return ("null",)
    if part in ("true", "false"):
        return ("is", part, "boolean")
    # a value tested after `=`, which a cell writes alone: FEEL, and the canon's one writing of it kept
    m = re.fullmatch(r'=\s*(.+)', part)
    if m and (_value(m.group(1)) or re.fullmatch(r'"[^"]*"', m.group(1).strip()) or m.group(1).strip() in ("true", "false", "null")):
        return ("eqv", part)
    if re.fullmatch(r'"[^"]*"', part):
        return ("is", part[1:-1], "word")
    v = _value(part)
    if v:
        return ("is", v[0], v[1])  # a number, a date, a date and time, a time or a duration alone
    m = re.fullmatch(r'([\[\(])\s*(.+?)\s*\.\.\s*(.+?)\s*([\]\)])', part)
    if m:
        lo, hi = _end(m.group(2)), _end(m.group(3))
        if lo and hi and "name" in (lo[0], hi[0]):
            return ("sym", part, tuple(e[1] for e in (lo, hi) if e[0] == "name"))
        if lo and hi and lo[1] == hi[1]:
            return ("iv", lo[0], m.group(1) == "[", hi[0], m.group(4) == "]", lo[1])
    m = re.fullmatch(r'(<=|>=|<|>|=)\s*(.+)', part)
    if m:
        e = _end(m.group(2))
        if e and e[0] == "name":
            return ("sym", part, (e[1],))
        if e:
            x, kind = e
            inf = float("inf")
            return {"<": ("iv", -inf, False, x, False, kind), "<=": ("iv", -inf, False, x, True, kind),
                    ">": ("iv", x, False, inf, False, kind), ">=": ("iv", x, True, inf, False, kind)}[m.group(1)]
    # any other text: set aside, the parser, given the names in scope, judging whether it is FEEL
    return ("sym", part, ())


def _tests(body):
    """Each test of a cell, any of which matches; a quoted value is a word however it reads, and a cell written
    plain, opening as no form does and holding no `?`, is one word, commas and all, an expression a cell tests
    equality with written after `=`."""
    if QUOTED_LIST.fullmatch(body):
        return [("is", q, "word") for q in re.findall(r'"([^"]*)"', body)]
    if not (FORM_OPENING.match(body) or body in ("null", "true", "false") or re.match(r'(?:null|true|false)\s*,', body)
            or _value(body) or "?" in body):
        return [("is", body, "word")]
    return [_test(p) for p in _split(body)]


def symbolic(cell):
    """Whether a cell tests against a fact, or in a form the checks do not read, so what it matches is read."""
    return any(t[0] in ("sym", "eqv") for t in cell[1])


# @canon-spec specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
def matches(cell, x, absent=False):
    """-> whether a value, or an absent one, meets a cell. `absent` says whether the column's values hold an absent one,
    which `-` then meets. A test against a fact whose value is not given is no hit, so a check reading what a cell
    matches sets such a cell aside first. A test of a word against a number, or of a number against a word, gives null,
    and `not` of null is null, so a negated cell holding one is never met."""
    neg, tests = cell
    if neg and ("unknown",) in tests:
        return False
    if x is NULL:
        if not neg:
            return any(t[0] == "null" for t in tests) or absent and any(t[0] == "any" for t in tests)
        return all(t[0] == "is" or t[0] == "sym" and t[1].startswith("=") for t in tests)
    hit = False
    for test in tests:
        if neg and test[0] in ("is", "iv") and isinstance(x, str) != isinstance(test[1], str):
            return False
        if test[0] == "any":
            hit = True
        elif test[0] == "is":
            hit = hit or x == test[1]  # a word never equals a number
        elif test[0] == "iv" and isinstance(x, float):
            lo, lo_in, hi, hi_in = test[1:5]
            hit = hit or ((x > lo or lo_in and x == lo) and (x < hi or hi_in and x == hi))
    return hit != neg


def _points(*cells):
    """Every boundary the cells name, a point between and beyond each, and, where they test words,
    a word none names: enough that two cells agree on these points only where they agree everywhere;
    an absent value among them where a cell tests one. A date is a whole day, so the point beside a
    date's boundary is the day before or after it."""
    words, nums, kinds, absent = set(), set(), set(), False
    for neg, tests in cells:
        for test in tests:
            if test[0] == "null":
                absent = True
            elif test[0] == "is" and isinstance(test[1], str):
                words.add(test[1])
            elif test[0] == "is":
                nums.add(test[1])
                kinds.add(test[2])
            elif test[0] == "iv":
                nums |= {x for x in (test[1], test[3]) if abs(x) != float("inf")}
                kinds.add(test[5])
    tail = [NULL] if absent else []
    if kinds == {"date"}:
        return sorted(set(nums) | {n + d for n in nums for d in (-86400.0, 86400.0)}) + tail
    if kinds:
        ns = sorted(nums) or [0.0]
        return sorted(set(ns) | {ns[0] - 1, ns[-1] + 1} | {(a + b) / 2 for a, b in zip(ns, ns[1:])}) + tail
    return sorted(words) + ["\x00a value no cell names"] + tail


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def overlap(a, b):
    """Whether one case can match both cells; a cell testing against a fact is set aside, never overlapping."""
    if symbolic(a) or symbolic(b):
        return False
    return any(matches(a, x) and matches(b, x) for x in _points(a, b))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
FORM_OPENING = re.compile(r'not\(|[<>=!\[\]\("@{]|-$|(?:date and time|date|time|duration)\(')


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
def outside(cell, dom):
    """Whether a cell names a value its column's Input Values do not hold, one of another kind among them, or matches none
    they hold."""
    if symbolic(cell):
        return False
    if _kind(dom) and not _kind(cell) <= _kind(dom):
        return True
    if any(not matches(dom, t[1]) for t in cell[1] if t[0] == "is"):
        return True
    if any(t[0] == "null" for t in cell[1]) and not matches(dom, NULL):
        return True
    return not any(matches(cell, x) and matches(dom, x) for x in _points(cell, dom))


def _kind(cell):
    """The kinds of value a cell tests: words, numbers, dates, dates and times, times or durations; none for
    `-`, `null` or a test against a fact."""
    return {t[-1] for t in cell[1] if t[0] in ("is", "iv")}


def _escape(pools, rows, absent=None):
    """A case, one value from each condition's pool, that no row matches, or None. Each pool's
    values are grouped by the rows still matching, so each group is searched once; `absent` says, for each
    condition, whether its values hold an absent one, which `-` then matches."""
    if not all(pools):
        return None
    seen = set()

    def walk(k, alive, case):
        if not alive:
            return tuple(case) + tuple(p[0] for p in pools[k:])
        if k == len(pools) or (k, alive) in seen:
            return None
        seen.add((k, alive))
        for x in pools[k]:
            hit = walk(k + 1, frozenset(i for i in alive if matches(rows[i][k], x, bool(absent and absent[k]))),
                       case + [x])
            if hit is not None:
                return hit
        return None

    return walk(0, frozenset(range(len(rows))), [])


def _ranked(value):
    """An Output Values field -> {header: [values, highest priority first]}, or None where an item
    is not a header, a colon and a quoted list."""
    out = {}
    for item in value.split("\n"):
        h, _, v = item.partition(":")
        if not QUOTED_LIST.fullmatch(v):
            return None
        out[h.strip()] = re.findall(r'"([^"]*)"', v)
    return out


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def in_application_specs(r):
    """-> whether a file lies in the application specs' folder, as the tree of scopes names it."""
    from spec_text import APPLICATION_SPECS, scope_folder
    return r.startswith(scope_folder(APPLICATION_SPECS))


def construct_named(value):
    """The definition a Construct field names, read from its citation -> (name, path), the path None where the citation leaves it out and "" where the field is a bare name, kept as written
    and read so in the application specs alone."""
    m = CITATION.fullmatch(value.strip())
    c = reading.parse_citation(m.group(1)) if m else None
    if not c or c.selector or len(c.lineage) != 2 or c.lineage[0] != "Constructs":
        return value.strip(), ""
    return c.lineage[1], c.file or None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# the fields opening a table, in their order: its name, its key, its required columns and the root's Why last among
# them, so a Why line keeps what the lines before it opened
TABLE_OPENERS = ("Table Name", "Reference Key", "Required", "Why")


# The checks read the same declarations under one set of definitions. Their tables are read-only
# to the checks. Keep diagnostics with them even when the first caller did not request them.
_declarations = ContextVar("declarations", default=None)


@contextlib.contextmanager
def _reuse_declarations():
    token = _declarations.set({})
    try:
        yield
    finally:
        _declarations.reset(token)


# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
def declarations(body, sections, problems=None):
    """-> [(line, construct, fields, tables, lineage)] for each **Construct:** field in live text, at the margin or
    opening a construct nested beneath a field, the declaration, the fields it sets and the Table Name opening each of
    its tables read as one block of fields through the one reader of a block of fields, a list a field holds given as
    its items one to a line. A field the construct sets standing beneath a Table Name, where only a Table Name opens a
    table, is appended to `problems` as (0-based line, message) where a list is given."""
    if "Construct" not in body:
        return []
    readings = _declarations.get()
    if readings is None:
        return _read_declarations(body, sections, problems)
    key = body, tuple(sections.items())
    if key not in readings:
        errors = []
        readings[key] = _read_declarations(body, sections, errors), errors
    result, errors = readings[key]
    if problems is not None:
        problems.extend(errors)
    return result


# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
def _read_declarations(body, sections, problems):
    import record_types
    body_lines = body.split("\n")
    secs = sorted(sections.items(), key=lambda x: x[1][0])
    out = []
    for i, line in enumerate(body_lines):
        m = FIELD.match(line)
        if not m or m["marker"] or m["key"] != "Construct":
            continue
        lines, at = body_lines, len(m["indent"].expandtabs(4))
        if at:
            # a construct nested beneath a field's text, after one blank line, read as its block stands dedented to the margin, to its first line indented less
            if i == 0 or body_lines[i - 1].strip():
                continue
            stop = next((n for n in range(i, len(body_lines)) if body_lines[n].strip() and record_types._indent(body_lines[n]) < at), len(body_lines))
            lines = body_lines[:i] + [l[at:] for l in body_lines[i:stop]] + body_lines[stop:]
        name = construct_named(m["value"] or "")[0]
        owner = [lin for lin, (h, end) in secs if h < i < end]
        lineage = owner[-1] if owner else ""
        fields, tables, named, j = [], [], None, i
        while j < len(lines):
            # the block's fields, a Table Name among them, read to the next table or the block's end
            read, j = record_types.read_block(lines, j, 0, len(lines))
            for f in read:
                value = record_types.value_of(f)
                if f["line"] == i:
                    continue  # the Construct field itself
                if f["key"] == "Table Name":
                    # a tabular construct: a table's name opens it, before its first table or between its tables
                    named = value.strip()
                elif not tables and named is None:
                    fields.append((f["line"] + 1, f["key"], value.strip()))
                elif problems is not None:
                    problems.append((f["line"], f"a {f['key']} field standing beneath a Table Name, where only a Table Name opens a table"))
            k = j
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k >= len(lines) or not lines[k].startswith("|"):
                break
            table = {"header": _keyed(_cells(lines[k]), name), "written": _cells(lines[k]), "rows": [], "line": k + 1, "name": named}
            named = None
            tables.append(table)
            k += 1
            while k < len(lines) and lines[k].startswith("|"):
                if not _rule_row(lines[k]):
                    table["rows"].append((k + 1, _cells(lines[k])))
                k += 1
            j = k
            # the block ends with the last table its form gives; a table beside it is no part of it
            if name in FORMS and len(tables) == len(FORMS[name]):
                break
            # a record type's block ends with its table of record fields
            if name == "Record Form" and tables[-1]["header"] == RECORD_FIELDS:
                break
            k = j
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k >= len(lines) or not (_margin_field(lines[k]) and _margin_field(lines[k])["key"] == "Table Name"):
                break
            j = k
        # a State Machine: a machine's Trigger Classes table, wherever its section holds one after its
        # Transitions table, held as that table's, so the machine's tables stay the two its form gives
        if name == "State Machine" and len(tables) == 2:
            stop = next((end for lin, (h, end) in secs if lin == lineage), len(lines))
            classes = _classes_table(lines, j, stop)
            if classes:
                tables[1]["classes"] = classes
        out.append((i + 1, name, fields, tables, lineage))
    return out


def paths(name, fields, tables):
    """-> the paths a Decision Table or a State Machine allows, each named by its cells separated by commas: a Decision
    Table's rows by their condition cells, which tell its rows apart, and the rows of a State Machine's Transitions
    table by all their cells; none for another construct. `fields` and `tables` are a declaration's, as declarations
    gives them."""
    if name == "Decision Table" and tables:
        conds = [c.strip() for _, key, value in fields if key == "Conditions" for c in value.split(",") if c.strip()]
        at = [i for i, h in enumerate(tables[0]["written"]) if h in conds] or range(len(tables[0]["written"]))
        return [", ".join(cells[i] for i in at if i < len(cells)) for _, cells in tables[0]["rows"]]
    if name == "State Machine" and len(tables) > 1:
        return [", ".join(cells) for _, cells in tables[1]["rows"]]
    return []


def placed_declarations(body, sections):
    """declarations, for a caller keeping each construct by its section: one nested beneath a field, which is the
    field's own and no citation of the section names, is given a place of its own."""
    lines = body.split("\n")
    return [(line, name, fields, tables, lineage if _margin_field(lines[line - 1]) else f"{lineage} § line {line}")
            for line, name, fields, tables, lineage in declarations(body, sections)]


# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def nested_places(text_of, sections, strip_fences):
    """Each construct nested beneath a field, by the place placed_declarations gives it -> {(path, place): (its section,
    its line, the (key, value) pairs of the record holding it, none where no record does)}."""
    import record_types
    out = {}
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        homes = {line: lineage for line, _, _, _, lineage in declarations(live, secs)}
        for line, _, _, _, place in placed_declarations(live, secs):
            home = homes[line]
            if place == home:
                continue
            records = record_types.parse_records(live, home)[0] if home in secs else []
            above = [rec for rec in records if rec[0][2] < line]
            pairs = {(k, v) for k, v, _ in above[-1] if isinstance(v, str)} if above else set()
            out[(r, place)] = (home, line, pairs)
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def cited_records_constructs(cite, place, nested):
    """-> the place of each construct nested beneath the record a reference names, `place` the file and the section it
    resolves to and `nested` as nested_places gives it; none where it names no such record."""
    written = reading.parse_citation(cite.strip("`"))
    part = written.part if written else ()
    return {k for k, (home, _, pairs) in nested.items()
            if part and (k[0], home) == place and all((names[-1], v) in pairs for names, v in part)}


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# what a step or a transition runs
RUN_KINDS = ("Algorithm", "Decision Table")
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# what does a task's work
WORK_KINDS = (*RUN_KINDS, "DAG")


# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def named_whole(cite, r, kinds, decls, nested, resolve):
    """-> the place a reference in the file `r` names whole: the section it refers to, or the construct nested beneath the
    record it refers to, one of `kinds` before another; None where it names another part, which runs nothing."""
    place = resolve(cite.strip("`"), r)
    if "[" not in cite:
        return place
    held = sorted(cited_records_constructs(cite, place, nested), key=lambda k: (decls[k][1] not in kinds, nested[k][1]))
    return held[0] if held else None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
def runs_when_findings(key, line, value, runners, decls, nested, citation, resolve, unread=()):
    """A Runs When names each construct that runs its construct, `runners`, whole, and no other, one nested beneath a
    record's field referred to by its record -> [(line, message)]. A reference naming no construct is the reference
    check's to report, and one an unread table may run is not reported, its own table's finding standing."""
    cited, parts = set(), []
    for c in citation.findall(value):
        place = resolve(c, key[0])
        held = cited_records_constructs(c, place, nested) if "[" in c else set()
        if "[" in c and not held and place in runners:
            parts.append(c)
        cited |= (held & runners or held) or {place}

    def shown(k):
        return f"{nested[k][0]}, line {nested[k][1]}" if k in nested else k[1]

    return ([(line, f"a Runs When referring to a part of a construct, which does not run it: {c}") for c in parts] +
            [(line, f"a Runs When referring to a construct that does not run it: § {shown(k)}")
             for k in sorted(k for k in cited - runners if k in decls and k not in unread)] +
            [(line, f"a Runs When leaving out a construct that runs it: {k[0]} § {shown(k)}")
             for k in sorted(runners - cited)])


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct § Part Identifier
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § References and Names
def construct_findings(r, body, found, sections):
    """Each declared construct checked for what its form lets a script decide. `body` is the file's live text, its fences stripped."""
    beneath = []
    decls = declarations(body, sections, beneath)
    for ln, msg in beneath:
        found.append((DECLARING, r, ln + 1, msg))
    records = fact_records(body, sections)
    facts, table_facts = facts_of(records), checked_facts(records)
    for ln, msg in fact_record_findings(records):
        found.append((f"{DECLARING} § Fact", r, ln, msg))
    lines = body.split(chr(10))
    for line, name, fields, tables, lineage in decls:
        _paragraphs(r, lines, line, fields, found)
    # a field a construct sets, outside the block a Construct field opens; but a Reference Key a construct's definition
    # declares, or a Table Name, a Reference Key or a Required opening a Basic Table, the others between it and the table
    owned = {ln for _, _, fields, _, _ in decls for ln, _, _ in fields}
    own_keys = {k for keys in OWN_FIELDS.values() for k in keys}
    definitions = [(h, end) for lin, (h, end) in sections.items() if r == HOME
                   and lin.startswith("Constructs § ") and lin.count(" § ") == 1 and lin.split(" § ")[1] in DEFINITIONS]
    for i, l in enumerate(lines, 1):
        f = _margin_field(l)
        in_definition = any(h < i - 1 < end for h, end in definitions)
        # a record type's declaration gives a Modifier of its own, read with its block's fields
        if f and f["key"] in DEFINITION_FIELDS and not in_definition and not (f["key"] == "Modifier" and i in owned):
            found.append((DEFINING, r, i, f"a {f['key']} field outside a construct's definition"))
            continue
        if f and f["key"] in ("Extends",) + DEFINITION_FIELDS and in_definition:
            continue
        if f and f["key"] in TABLE_OPENERS:
            after = [n for n in lines[i:] if n.strip()]
            while after and _margin_field(after[0]) and _margin_field(after[0])["key"] in TABLE_OPENERS:
                after = after[1:]
            if (after and after[0].startswith("|")) or (in_definition and f["key"] == "Reference Key"):
                continue
        if f and f["key"] in own_keys and i not in owned:
            found.append((DECLARING, r, i, f"a {f['key']} field outside a construct's block"))
    seen = {}
    for line, name, fields, tables, lineage in decls:
        # a Construct field cites its definition, locally qualified; a bare name is read so in the application specs
        # alone, until they are migrated
        opening = FIELD.match(lines[line - 1])
        _, path = construct_named(opening["value"] or "")
        if path == "" and not in_application_specs(r) or path is None and r != HOME or path not in ("", None, HOME):
            found.append((REFERENCES, r, line, f"a Construct field that is no citation of its construct's definition, locally qualified: {name}"))
        if DEFINITIONS.get(name, (None,))[0]:
            what = "an interface" if DEFINITIONS[name][0] == "Interface" else "an abstract definition"
            found.append((MODIFIERS, r, line, f"a Construct field naming {what}, which no instance declares: {name}"))
            continue
        if name not in NAMES:
            found.append((DECLARING, r, line, f"a Construct field naming no construct: {name}"))
            continue
        # a construct nested beneath a field is the field's own, none of its section's, and the field's text introduces it
        nested = bool(opening["indent"])
        if lineage in seen and not nested:
            found.append((DECLARING, r, line, f"a second construct in one section: § {lineage}"))
        if not nested:
            seen[lineage] = line
        # a declared construct: its section opens with prose describing it, before its Construct field
        h = sections[lineage][0] if lineage in sections else -1
        if not nested and not any(l.strip() and reading.starts(l) is None and not FIELD.match(l) for l in lines[h + 1:line - 1]):
            found.append((DECLARED_RULE, r, line, f"{_a(name)} whose section opens with no description before its Construct field"))
        _fields(r, line, name, fields, found)
        # a State Machine: each of its tables opens with the Table Name its definition gives it
        if name == "State Machine" and [t.get("name") for t in tables[:2]] != ["States", "Transitions"]:
            found.append((f"{RULE} § State Machine", r, line,
                          f"a State Machine's tables named {[t.get('name') for t in tables[:2]]}, not their Table Names, States and Transitions"))
        # a Record Form: a type extending another may leave out its table of record fields, and so hold none
        if not tables and not (name == "Record Form" and extends(fields)):
            found.append((DECLARING, r, line, f"{_a(name)} declared with no table"))
            continue
        if name == "Record Form":
            _record_type(r, line, fields, tables, found)
            continue
        forms = FORMS[name]
        if len(tables) != len(forms):
            found.append((DECLARING, r, line, f"{_a(name)} with {len(tables)} tables where its form gives {len(forms)}"))
            continue
        ok = True
        # a Decision Table's annotations may be left empty, describing no row
        notes = [c.strip() for _, k, v in fields if k == "Annotations" for c in v.split(",")]
        for k, (table, form) in enumerate(zip(tables, forms)):
            header, extra = table["header"], OPTIONAL_COLUMNS.get((name, k), [])
            if table["written"] != header and not in_application_specs(r):
                found.append((TABULAR, r, table["line"], f"{_a(name)} table headed {table['written']}, not {form}"
                              + (f" and then any of {extra}, in order" if extra else "")))
            named = header[:1] == ["Name"] and k in NAMEABLE.get(name, set())
            cols = header[1:] if named else header
            # a configured instance's Why column passes here too: held_in_findings reports any column its data's
            # context does not hold
            why = name != "Decision Table" and cols[-1:] == [WHY_COLUMN]
            cols = cols[:-1] if why else cols
            # a Decision Table's annotation headed Why is the column the Tabular Construct has close a table
            if name == "Decision Table" and WHY_COLUMN in notes and header[-1:] != [WHY_COLUMN]:
                found.append((TABULAR, r, table["line"], "a Decision Table's Why annotation that does not close its table"))
            if form is not None and cols not in [form + [x for i, x in enumerate(extra) if n >> i & 1] for n in range(2 ** len(extra))]:
                found.append((TABULAR, r, table["line"], block_refusal(f"{_a(name)}'s table", cols, form + extra, form,
                                                                       noun="column", owner="its form")))
                ok = False
            formed = form is not None and cols[:len(form)] == form
            for ln, row in table["rows"]:
                ident = [row[0]] if named or (name == "State Machine" and k == 0) or name == "DAG" else []
                for v in ident:
                    if re.search(r'[§;\]]', v):
                        found.append((KEYED, r, ln, f"a part's identifier holding a section sign, a semicolon or a bracket: {v}"))
            if named:
                names = [row[1][0] for row in table["rows"]]
                if any(not n for n in names) or len(set(names)) != len(names):
                    found.append((PART_IDENTIFIER, r, table["line"], "a Name column with a row unnamed, or two rows sharing a Name"))
            elif "Name" in header:
                found.append((PART_IDENTIFIER, r, table["line"], "a column headed Name that does not open a table it may open"))
            for ln, row in table["rows"]:
                empty = [header[c] for c, v in enumerate(row) if not v and c < len(header) and header[c] not in notes
                         and not (why and c == len(header) - 1)]
                if empty:
                    found.append((TABULAR, r, ln, f"a cell holding no value: {empty}"))
                for c, v in enumerate(row[:len(header)]):
                    if formed and (v == "none" and (name, header[c]) not in NONE_COLUMNS or v == "-"):
                        found.append((TABULAR, r, ln, f"a cell holding {v} where its form does not give it: {header[c]}"))
                if len(row) != len(header):
                    found.append((TABULAR, r, ln, f"a row of {len(row)} cells under a header of {len(header)}"))
                    ok = False
        if not ok:
            continue
        if name in ("Algorithm", "Constraint"):
            # its whole check runs across files, in algorithm_findings or constraint_findings
            continue
        # each per-file check takes its file's facts, read where its cells hold FEEL
        # a construct extending another holds a part of one: its tables are checked for their form alone
        if extends(fields):
            continue
        # a DAG's guards and timeouts also read the facts its Reads cites, typed by their records
        read = construct_reads(r, dict((k, v) for _, k, v in fields))[0] if name == "DAG" else {}
        own = with_reads(facts, {n: d for n, d in read.items() if d})
        {"State Machine": _machine, "Decision Table": _decision_table,
         "DAG": _dag}[name](r, line, name, fields, tables, found, table_facts if name == "Decision Table" else own)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
def _record_type(r, line, fields, tables, found):
    """A record type's tables, a table of its section fields where it declares any, then
    its table of record fields, each row a field named once, its Default Value empty where it is required,
    its Values in one of its forms, its Unique true or false, and a Reference Key, its own or its base's, naming fields it
    gives and requires, a one-field key's field marked Unique, an extending type declaring none of its own; its table
    of record fields left out only by a type extending another, its records holding its base's fields alone."""
    rule = f"{RULE} § Record Form"
    heads = [t["header"] for t in tables]
    allowed = ([RECORD_FIELDS], [SECTION_FIELDS, RECORD_FIELDS]) + (([], [SECTION_FIELDS]) if extends(fields) else ())
    if heads not in allowed:
        # one table or two: each table at fault named by its columns; a table of section fields alone, or any other
        # count, by the tables the form gives
        if len(heads) == 2:
            forms = [("section fields", SECTION_FIELDS), ("record fields", RECORD_FIELDS)]
        elif len(heads) == 1 and heads[0] != SECTION_FIELDS:
            single = SECTION_FIELDS if extends(fields) and "Unique" not in heads[0] else RECORD_FIELDS
            forms = [("section fields" if single is SECTION_FIELDS else "record fields", single)]
        else:
            forms = []
        for head, (what, form) in zip(heads, forms):
            if head != form:
                found.append((rule, r, line, block_refusal(f"a record type's table of {what}", head, form, form,
                                                           noun="column", owner="its form")))
        if not forms and heads == [SECTION_FIELDS]:
            found.append((rule, r, line, "a record type with a table of its section fields alone, where its form gives "
                          "a table of its record fields after it"))
        elif not forms:
            found.append((rule, r, line, f"a record type with {len(heads)} tables, where its form gives a table of its "
                          f"record fields after any table of its section fields"))
        return
    for table in tables:
        header, seen = table["header"], set()
        for ln, row in table["rows"]:
            if len(row) != len(header):
                found.append((CONSTRUCT, r, ln, f"a row of {len(row)} cells under a header of {len(header)}"))
                continue
            cell = dict(zip(header, row))
            if not cell["Field"] or cell["Field"] in seen:
                found.append((rule, r, ln, f"a field unnamed, or named twice: {cell['Field']}"))
            seen.add(cell["Field"])
            if "Unique" in cell and cell["Unique"] not in answers("Record.Unique"):
                found.append((rule, r, ln, f"a Unique cell neither {' nor '.join(answers('Record.Unique'))}: {cell['Field']}"))
            if not valid_presence(cell["Required"]):
                found.append((rule, r, ln, presence_error(cell["Required"])))
            elif cell["Required"] != answers("Field.Required")[1] and cell["Default Value"]:
                found.append((rule, r, ln, f"a Default Value given for a required field: {cell['Field']}"))
            elif cell["Required"] == answers("Field.Required")[1] and not cell["Default Value"]:
                found.append((rule, r, ln, f"an empty Default Value for an optional field: {cell['Field']}"))
            elif (cell["Default Value"] and quoted_values(cell["Values"]) in (["true", "false"], ["false", "true"])
                  and cell["Default Value"] not in ("true", "false")):
                found.append((rule, r, ln, f"{cell['Field']} needs a bare true or false default: {cell['Default Value']}"))
            if not values_form(cell["Values"]):
                found.append((CONSTRUCT, r, ln, f"a Values cell in none of its forms: {cell['Values']}"))
            if not cell["Holds"]:
                found.append((CONSTRUCT, r, ln, f"a cell holding no value: ['Holds']"))
    # its Reference Key, of fields its own table gives and requires; a key reaching its base's is the declaring script's
    key = [k.strip() for k in dict((k, v) for _, k, v in fields).get("Reference Key", "").split(",") if k.strip()]
    rec = [row for t in tables if t["header"] == RECORD_FIELDS for _, row in t["rows"] if len(row) == len(RECORD_FIELDS)]
    own = {row[0]: row[2] for row in rec}
    unique = {row[0]: row[1] for row in rec}
    if key and extends(fields):
        found.append((rule, r, line, "a Reference Key on a type extending another, which takes its base's"))
    if len(key) == 1 and unique.get(key[0]) == answers("Record.Unique")[1]:
        found.append((rule, r, line, f"a one-field Reference Key whose field is not marked Unique: {key[0]}"))
    if not key and not extends(fields):
        found.append((rule, r, line, "a record type with no Reference Key"))
    for k in key:
        if k in own and own[k] != answers("Field.Required")[0] or k not in own and not extends(fields):
            found.append((rule, r, line, f"a Reference Key naming a field the type does not give or does not require: {k}"))


def extends(fields):
    """Whether a construct's fields declare an Extends: its tables then hold a part of a construct, which the checks
    of a whole one would report, so they are checked for their form alone."""
    values = fields if isinstance(fields, dict) else dict((k, v) for _, k, v in fields)
    return values.get("Extends", "none") != "none"


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec specs/methodology/modeling-constructs.md § Fields
def _paragraphs(r, lines, line, fields, found):
    """A field whose value is a list holds its key on a line of its own and its items beneath, an Algorithm's Inputs or
    Output alone writing `none` on the key's line; and a Default Output written as a list holds two items or more."""
    for ln, key, value in fields:
        i = ln - 1
        inline = (FIELD.match(lines[i])["value"] or "").strip()
        items = value.count("\n") + 1 if value and not inline else 0
        if key in LIST_FIELDS and inline and not (key in ("Inputs", "Output") and inline == "none"):
            found.append((FIELDS_RULE, r, ln, f"the {key} field's list written on its key's line, not beneath it"))
        elif key == "Default Output" and not inline and items < 2:
            # one outcome column takes a value on the key's line; several, an item for each
            found.append((RULE + " § Decision Table", r, ln, "a Default Output written beneath its key with fewer than two items"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
def _fields(r, line, name, fields, found):
    allowed = OWN_FIELDS.get(name, ())
    keys = [k for _, k, _ in fields]
    for ln, key, value in fields:
        if key not in allowed:
            found.append((CONSTRUCT, r, ln, f"a {key} field {_a(name)} does not set"))
    order = [k for k in allowed if k in keys]
    if [k for k in keys if k in allowed] != order:
        found.append((DECLARING, r, line, block_refusal(_a(name), [k for k in keys if k in allowed], allowed,
                                                        owner="the construct")))
    for key in REQUIRED.get(name, ()):
        if key not in keys:
            found.append((field_rule(name, key), r, line, f"{_a(name)} with no {key} field"))
    for ln, key, value in fields:
        if key in DEFAULTS and value == DEFAULTS[key]:
            found.append((field_rule(name, key), r, ln, f"the {key} field written at its default value, {value}"))
        listed = quoted_values(field_values(name, key))
        if listed is not None and value not in listed:
            found.append((field_rule(name, key), r, ln, f"the {key} field holds a value its definition does not allow: {value}"))
    # a Hit Policy other than Unique: one DMN names owes a Why, and two of them an Output Values; one DMN does not
    # name is reported as that alone
    for ln, key, policy in fields:
        if key != "Hit Policy" or policy == DEFAULTS["Hit Policy"]:
            continue
        if policy not in POLICIES:
            found.append((RULE + " § Decision Table", r, ln, f"a Hit Policy that is none of DMN's: {policy}"))
            continue
        if policy in ("Priority", "Output order") and "Output Values" not in keys:
            found.append((FIELD_RULE["Output Values"], r, line, f"a {policy} table with no Output Values field"))
        if name == "Decision Table" and "Why" not in keys:
            found.append((RULE + " § Decision Table", r, line, f"a {policy} table with no Why field"))


# ---------------------------------------------------------------- State Machine

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def _machine(r, line, name, fields, tables, found, facts=None):
    rule = f"{RULE} § {name}"
    states, transitions = tables
    # where From stands: after a Name column, where the table opens with one
    off = 1 if transitions["header"][:1] == ["Name"] else 0
    # a Guard or an Effect column is written only where some cell of it is not none
    for col in ("Guard", "Effect"):
        if col in transitions["header"]:
            i = transitions["header"].index(col)
            if all(i < len(row) and row[i] == NONE_CELL for _, row in transitions["rows"]):
                found.append((rule, r, transitions["line"], f"a{'n' if col == 'Effect' else ''} {col} column every cell of which is none"))
    # a protocol machine runs no effect and takes no transition with no trigger
    if dict((k, v) for _, k, v in fields).get("Protocol") == answers("State Machine.Protocol")[0]:
        if "Effect" in transitions["header"]:
            found.append((rule, r, transitions["line"], "a protocol machine with an Effect column"))
        for ln, row in transitions["rows"]:
            if row[off + 2] == NONE_CELL:
                found.append((rule, r, ln, "a protocol machine's transition with no trigger"))
    names = [row[0] for _, row in states["rows"]]
    for ln, row in states["rows"]:
        if "," in row[0] or "and" in row[0].split():
            found.append((rule, r, ln, f"a state's name holding a comma or the word and: {row[0]}"))
        if row[2] not in answers("State.Initial") or row[3] not in answers("State.Terminal"):
            pair = answers("State.Initial")
            issue = f"neither {' nor '.join(pair)}" if pair == answers("State.Terminal") else "outside the declared answers"
            found.append((rule, r, ln, f"a state's initial or terminal {issue}: {row[0]}"))
    if len(set(names)) != len(names):
        found.append((rule, r, states["line"], "two states sharing a name"))
    initial = [row[0] for _, row in states["rows"] if row[2] == answers("State.Initial")[0]]
    terminal = {row[0] for _, row in states["rows"] if row[3] == answers("State.Terminal")[0]}
    if len(initial) != 1:
        found.append((rule, r, states["line"], f"{'no initial state' if not initial else 'more than one initial state'}"))
    known = set(names)
    edges, triggers, outgoing = [], {}, set()
    forks, joins = [], []
    for ln, row in transitions["rows"]:
        frm, to, trig = row[off], row[off + 1], row[off + 2]
        if "," in frm:
            found.append((rule, r, ln, f"a From listing states: {frm}"))
            continue
        froms = [s.strip() for s in frm.split(" and ")]
        tos = [s.strip() for s in to.split(" and ")]
        for s in froms + tos:
            if s not in known:
                found.append((rule, r, ln, f"a From or To naming a state the States table does not hold: {s}"))
        if len(froms) > 1:
            joins.append((ln, frozenset(froms)))
        if len(tos) > 1:
            forks.append((ln, frozenset(tos)))
        for f in froms:
            outgoing.add(f)
            for t in tos:
                edges.append((f, t))
    for s in names:
        if s not in terminal and s not in outgoing:
            found.append((rule, r, states["line"], f"a state that is not terminal with no way out: {s}"))
        if s in terminal and s in outgoing:
            found.append((rule, r, states["line"], f"a terminal state with a way out: {s}"))
    if len(initial) == 1:
        reached = _reach(initial[0], edges)
        for s in names:
            if s not in reached:
                found.append((rule, r, states["line"], f"a state the initial state cannot reach: {s}"))
    _forks_and_joins(r, rule, forks, joins, edges, found)
    _choices(r, rule, transitions, off, found)


def _reach(start, edges):
    seen, todo = {start}, [start]
    while todo:
        s = todo.pop()
        for a, b in edges:
            if a == s and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def _forks_and_joins(r, rule, forks, joins, edges, found):
    """Every fork is closed by one join from states its branches reach, and a join closes one fork:
    a pairing of forks and joins sought whole, so an outer fork never takes an inner fork's join."""
    can = []
    for _, branches in forks:
        reach = set()
        for b in branches:
            reach |= _reach(b, edges)
        can.append([j for j, (_, froms) in enumerate(joins) if froms <= reach])
    closer = {}  # join -> fork

    def take(f, tried):
        for j in can[f]:
            if j not in tried:
                tried.add(j)
                if j not in closer or take(closer[j], tried):
                    closer[j] = f
                    return True
        return False

    for f, (ln, _) in enumerate(forks):
        if not take(f, set()):
            found.append((rule, r, ln, "a fork no join closes"))
    for j, (ln, _) in enumerate(joins):
        if j not in closer:
            found.append((rule, r, ln, "a join no fork opens"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# a guard's test of one fact, as a conjunct of its guard: a comparison, `in`, `between`, or a question alone or within
# `not(…)`; a value a literal FEEL writes, which the cell it becomes tests as itself
CONJUNCT = (
    ("cmp", re.compile(r'(?P<f>[^<>=!()"]+?)\s*(?P<op><=|>=|!=|<|>|=)\s*(?P<v>.+)')),
    ("in", re.compile(r'(?P<f>[^<>=!()"]+?) in (?P<v>[\[\]\(][^,]*\.\.[^,]*[\]\)\[])')),
    ("in", re.compile(r'(?P<f>[^<>=!()"]+?) in \((?P<v>.+)\)')),
    ("between", re.compile(r'(?P<f>[^<>=!()"]+?) between (?P<a>.+?) and (?P<b>.+)')),
    ("not", re.compile(r'not\((?P<f>[^<>=!()"]+)\)')),
    ("bare", re.compile(r'(?P<f>[^<>=!()"]+)')),
)
VALUE = re.compile(r'"[^"]*"|true|false|null')
# a guard of another of FEEL's forms, read and never decided: one test the checks set aside
GENERAL = ""


def _conjuncts(text):
    """A guard's conjuncts: split at each `and` outside quotes, brackets and braces, a `between`'s own `and` and the
    one in `date and time(…)` aside."""
    parts, cur, depth, quoted, between, i = [], "", 0, False, 0, 0
    while i < len(text):
        ch = text[i]
        if ch == '"':
            quoted = not quoted
        elif not quoted and ch in "[({":
            depth += 1
        elif not quoted and ch in "])}":
            depth -= 1
        if not quoted and depth == 0 and re.match(r'\bbetween\b', text[i:]) and (i == 0 or not text[i - 1].isalnum()):
            between += 1
        if not quoted and depth == 0 and text.startswith(" and ", i) and not text.startswith(" and time(", i):
            if between:
                between -= 1
            else:
                parts.append(cur.strip())
                cur, i = "", i + 5
                continue
        cur += ch
        i += 1
    return parts + [cur.strip()]


def _conjunct(part):
    """A conjunct -> (fact, its cell, whether it tests the fact as a boolean), or None where it is no test of one fact
    the checks read."""
    for kind, pattern in CONJUNCT:
        m = pattern.fullmatch(part)
        if not m:
            continue
        f = m["f"].strip()
        if not _is_name(f) or kept_words(f):
            return None
        if kind == "cmp":
            v, op = m["v"].strip(), m["op"]
            boolean = v in ("true", "false")
            if op == "=":
                cell = v if VALUE.fullmatch(v) or _value(v) else "= " + v
            elif op == "!=":
                cell = f"not({v})" if VALUE.fullmatch(v) or _value(v) else None
            else:
                cell = f"{op} {v}"
            return (f, cell, boolean) if cell else None
        if kind == "in":
            return f, m["v"].strip(), False
        if kind == "between":
            return f, f"[{m['a'].strip()}..{m['b'].strip()}]", False
        return f, "false" if kind == "not" else "true", True
    return None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def guard(text):
    """An exclusive choice's guard, a FEEL boolean expression -> {fact: cell} where it is a conjunction of tests of
    facts, each fact tested once, {GENERAL: a test set aside} for any other FEEL boolean, or None for one in no form
    FEEL has or giving no yes or no; `none` tests no fact."""
    if text.strip() == NONE_CELL:
        return {}
    kind, problems = expressions.check(text, {}, lambda n: True)
    if any("no form FEEL has" in p for p in problems) or kind not in (None, "boolean"):
        return None
    out = {}
    if _disjunctive(text):
        return {GENERAL: (False, [("sym", text, ())])}
    for part in _conjuncts(text):
        c = _conjunct(part)
        if c is None or c[0] in out:
            return {GENERAL: (False, [("sym", text, ())])}
        out[c[0]] = feel(c[1])
    return out


def kept_words(name):
    """The words FEEL keeps that a name holds, which a fact a guard tests holds none of."""
    return [w for w in name.rstrip("?").split() if w in expressions.KEYWORDS]


def _disjunctive(text):
    """Whether a guard joins anything by `or` outside quotes, brackets and braces, and so is no conjunction."""
    depth, quoted = 0, False
    for i, ch in enumerate(text):
        if ch == '"':
            quoted = not quoted
        elif not quoted and ch in "[({":
            depth += 1
        elif not quoted and ch in "])}":
            depth -= 1
        elif not quoted and depth == 0 and text.startswith(" or ", i):
            return True
    return False


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def kept_word_facts(text):
    """The facts a guard's conjuncts test whose names hold a word FEEL keeps."""
    out = []
    for part in _conjuncts(text) if text.strip() != NONE_CELL and not _disjunctive(text) else []:
        for _, pattern in CONJUNCT:
            m = pattern.fullmatch(part)
            if m and kept_words(m["f"].strip()) and _is_name(m["f"].strip()):
                out.append(m["f"].strip())
                break
    return out


def boolean_facts(text):
    """The facts a guard tests as booleans: alone, within `not(…)`, or against `true` or `false`."""
    if text.strip() == NONE_CELL or _disjunctive(text):
        return []
    return [c[0] for c in (_conjunct(p) for p in _conjuncts(text)) if c and c[2]]


def _choice_groups(transitions, off):
    """A machine's transitions by the state they leave and their trigger -> {(From, Trigger): [(line, guard)]}, a
    table with no Guard column guarding each transition by none."""
    gi = transitions["header"].index("Guard") if "Guard" in transitions["header"] else None
    groups = {}
    for ln, row in transitions["rows"]:
        # two triggers in FEEL are one where their tokens are
        trig = trigger_key(row[off + 2] or NONE_CELL)
        groups.setdefault((row[off], trig), []).append((ln, row[gi] if gi is not None else NONE_CELL))
    return groups


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def _choices(r, rule, transitions, off, found):
    """An exclusive choice: two or more transitions from one state on one trigger, or on none,
    whose guards, read as a Unique Decision Table over their facts where each is a conjunction of tests of facts,
    never both hold; the facts a guard compares a fact with are `guard_fact_findings`' across files."""
    groups = _choice_groups(transitions, off)
    for (frm, trig), rows in groups.items():
        if len(rows) < 2:
            continue
        parsed = []
        for ln, g in rows:
            p = guard(g)
            kept = kept_word_facts(g)
            for f in kept:
                found.append((rule, r, ln, f"a fact a guard tests whose name holds a word FEEL keeps: {f}"))
            for f in boolean_facts(g) if p is not None else ():
                if not QUESTION.fullmatch(f):
                    found.append((rule, r, ln, f"a boolean fact a guard tests whose name asks no question: {f}"))
            if p is None:
                if not kept:
                    found.append((rule, r, ln, f"an exclusive choice's guard in no form FEEL has, or giving no yes or no: {g}"))
            elif any(not symbolic(c) and not any(matches(c, x) for x in _points(c)) for c in p.values()):
                found.append((rule, r, ln, f"a guard no case meets: {g}"))
            parsed.append((ln, p))
        kinds = {}
        for _, p in parsed:
            for fact, c in (p or {}).items():
                kinds.setdefault(fact, set()).update(_kind(c))
        for fact, ks in kinds.items():
            if len(ks) > 1:
                found.append((rule, r, rows[0][0], f"an exclusive choice's fact tested as values of more than one kind: {fact}"))
        for a in range(len(parsed)):
            for b in range(a + 1, len(parsed)):
                (la, ga), (lb, gb) = parsed[a], parsed[b]
                if ga is None or gb is None:
                    continue
                named = set(ga) | set(gb)
                if all(overlap(ga.get(f, feel("-")), gb.get(f, feel("-"))) for f in named):
                    found.append((rule, r, lb, f"two guards from {frm} on {trig} that can both hold"))


SUBMACHINE = "modeling-constructs.md § Constructs § State Machine § A Submachine State"
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine § A Submachine State
# the words naming a state's governing machine, then its citations; and the guard naming the terminal state reached
GOVERNED = re.compile(r"governed by((?: *`[^`]+`(?:,? (?:and )?)?)*)", re.I)
EXIT = re.compile(r'exit = "([^"]+)"')


def _cell(row, i):
    return row[i] if i is not None and i < len(row) else NONE_CELL


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine § A Submachine State
def submachine_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A submachine state: what its form fixes. A state is governed by the State Machine
    its description names after the words `governed by`, which name a machine only, never a part of one, and never
    nothing; a description citing another machine's whole section names it so; one machine at most; no machine
    governing itself; no protocol machine's state governed; no governed state terminal; and a governed state left, of
    its transitions with no trigger, as its machine's exits have it. A transition with a trigger is UML's group
    Transition, which the form leaves free. A machine extending another governs with its base's states and its own, read
    as one machine, and its own states are left unchecked, its tables holding a part of a machine. `citation` and
    `resolve` are the reference check's own."""
    machines, bases, states_of = {}, {}, {}
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in placed_declarations(strip_fences(body), sections(body)):
            if name != "State Machine":
                continue
            values = dict((k, v) for _, k, v in fields)
            if extends(fields):
                bases[(r, lineage)] = [resolve(c, r) for c in citation.findall(values["Extends"])]
            elif len(tables) == 2:
                machines[(r, lineage)] = (values.get("Protocol") == answers("State Machine.Protocol")[0], tables)
            else:
                continue
            states_of[(r, lineage)] = [row for t in tables if t["header"][:1] == ["State"] for _, row in t["rows"]]

    def with_bases(key):
        """The machine `key` with every machine it extends."""
        todo, got = [key], []
        while todo:
            at = todo.pop()
            if at not in got:
                got.append(at)
                todo += bases.get(at, [])
        return got

    governs = {}
    for (r, lineage), (protocol, (states, transitions)) in machines.items():
        header = transitions["header"]
        off = 1 if header[:1] == ["Name"] else 0
        gi = header.index("Guard") if "Guard" in header else None
        rows = [(tl, t) for tl, t in transitions["rows"] if len(t) > off + 2]
        for ln, row in states["rows"]:
            if len(row) < 4:
                continue
            spans = [m.group(1) for m in GOVERNED.finditer(row[1])]
            if any(not citation.findall(s) for s in spans):
                found.append((SUBMACHINE, r, ln, f"the words governed by naming nothing: {row[0]}"))
            named = [c for s in spans for c in citation.findall(s)]
            for c in named:
                if "[" in c:
                    found.append((SUBMACHINE, r, ln, f"a part of a machine cited after the words governed by: {row[0]}"))
            keys = [resolve(c, r) for c in named if "[" not in c]
            for key in keys:
                if key not in states_of:
                    found.append((SUBMACHINE, r, ln, f"the words governed by naming no State Machine: {row[0]}"))
            for c in citation.findall(row[1]):
                key = resolve(c, r)
                if "[" not in c and key in states_of and key != (r, lineage) and c not in named:
                    found.append((SUBMACHINE, r, ln, f"a state citing a machine's whole section without the words governed by: {row[0]}"))
            governing = [key for key in keys if key in states_of]
            if not governing:
                continue
            if protocol:
                found.append((f"{RULE} § State Machine", r, ln, f"a protocol machine's state governed by a machine: {row[0]}"))
            if len(set(governing)) > 1:
                found.append((SUBMACHINE, r, ln, f"a state governed by more than one machine: {row[0]}"))
            gov = governing[0]
            governs.setdefault((r, lineage), set()).add(gov)
            if row[3] == answers("State.Terminal")[0]:
                found.append((SUBMACHINE, r, ln, f"a governed state that is terminal: {row[0]}"))
                continue
            exits = {s[0] for m in with_bases(gov) for s in states_of.get(m, ()) if len(s) > 3 and s[3] == answers("State.Terminal")[0]}
            # its machine's end: the transitions with no trigger; one with a trigger is a group Transition
            ends = [(tl, t) for tl, t in rows if t[off] == row[0] and t[off + 2] == NONE_CELL]
            in_join = any(row[0] in t[off].split(" and ") for _, t in rows if " and " in t[off])
            # a machine with no terminal state is left on its triggers alone; one in a join's From, by the join alone
            if not exits or in_join:
                for tl, _ in ends:
                    why = "whose machine never ends" if not exits else "in a join's From"
                    found.append((SUBMACHINE, r, tl, f"a governed state {why}, left by a transition with no trigger: {row[0]}"))
                continue
            if len(exits) == 1:
                if len(ends) != 1 or _cell(ends[0][1], gi) != NONE_CELL:
                    found.append((SUBMACHINE, r, ln, f"a governed state whose machine has one terminal state, not left by one transition with no trigger and no guard: {row[0]}"))
                continue
            left = []
            for tl, t in ends:
                m = EXIT.fullmatch(_cell(t, gi))
                if not m or m.group(1) not in exits:
                    found.append((SUBMACHINE, r, tl, f"a transition from a governed state guarded by no terminal state of its machine: {_cell(t, gi)}"))
                else:
                    left.append(m.group(1))
            for x in sorted(exits - set(left)):
                found.append((SUBMACHINE, r, ln, f"a governed state left by no transition for its machine's terminal state: {x}"))
            for x in sorted({x for x in left if left.count(x) > 1}):
                found.append((SUBMACHINE, r, ln, f"a governed state left by two transitions for one terminal state: {x}"))
    # a machine extending another holds the governed states of its base
    for key in bases:
        held = {g for m in with_bases(key) for g in governs.get(m, ())}
        if held:
            governs[key] = held
    # no machine governs itself, directly or through the machines it governs
    for start in governs:
        seen, todo = set(), list(governs[start])
        while todo:
            m = todo.pop()
            if m == start:
                found.append((SUBMACHINE, start[0], 1, f"a machine governing itself: § {start[1]}"))
                break
            if m not in seen:
                seen.add(m)
                todo.extend(governs.get(m, ()))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# a State Machine's table of each class's members, in its section after its Transitions table, and its columns
CLASSES = "Trigger Classes"
CLASS_COLUMNS = ["Member", "Class"]
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means
# a trigger written in FEEL, by its opening, UML's notation for each kind of event, and the kinds its expression gives
EXPRESSION_TRIGGERS = {"after ": ("days and time duration", "years and months duration"),
                       "at ": ("date", "date and time"), "when ": ("boolean",)}


def _classes_table(lines, start, stop):
    """The Trigger Classes table between a machine's Transitions table and the end of its section or the next construct
    -> {"header", "rows", "line", "name", "named"} or None; a `Member | Class` table with no Table Name before it is unnamed."""
    named = other = False
    for k in range(start, stop):
        l = lines[k]
        if _margin_field(l) and _margin_field(l)["key"] == "Construct":
            return None
        f = _margin_field(l)
        if f and f["key"] == "Table Name":
            named = (f["value"] or "").strip() == CLASSES
            other = not named
            continue
        if l.startswith("|"):
            header = _cells(l)
            if named or (header == CLASS_COLUMNS and not other):
                rows, h = [], k
                for m in range(k + 1, stop):
                    if not lines[m].startswith("|"):
                        break
                    if not _rule_row(lines[m]):
                        rows.append((m + 1, _cells(lines[m])))
                return {"header": header, "rows": rows, "line": h + 1, "name": CLASSES, "named": named}
            named = other = False
        elif l.strip():
            named = named and l.startswith("**")
            other = other and l.startswith("**")
    return None


def trigger_key(trigger):
    """A trigger as two triggers are compared: one written in FEEL by its opening and its expression's tokens, spaces
    outside a string aside; any other as written."""
    opening = next((o for o in EXPRESSION_TRIGGERS if trigger.startswith(o)), None)
    if opening is None:
        return trigger
    try:
        return opening + " ".join(v for _, v in expressions._tokens(trigger[len(opening):]))
    except expressions.FeelError:
        return trigger


def _fact_scopes(text_of, sections, strip_fences):
    """-> {file: {name: (Type, Values, May Be Absent)}}, the facts each file's own Facts sections declare."""
    return {r: facts_of(fact_records(strip_fences(body), sections(body))) for r, body in text_of.items()}


def _kinds(facts):
    """{name: (Type, …) or None} -> {name: the kind its Type gives, or None where it has none}."""
    return {n: kind_of_type(re.sub(r'\s+', " ", d[0])) if d else None for n, d in facts.items()}


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means
# @canon-spec specs/methodology/modeling-constructs.md § Time
def _trigger_problems(trigger, kinds):
    """A trigger written in FEEL -> [problem]: its expression in no form FEEL has, or giving no value of its kind."""
    opening = next((o for o in EXPRESSION_TRIGGERS if trigger.startswith(o)), None)
    if opening is None:
        return []
    kind, problems = expressions.check(trigger[len(opening):], kinds)
    out = [f"a trigger's expression: {p}: {trigger}" for p in problems]
    # FEEL's built-in today() or now(), as the parser resolves a call, a fact's longer name winning
    if {"today", "now"} & expressions.called(trigger[len(opening):], kinds):
        out.append(f"a trigger reading the wall clock by today() or now(), which `after` and `at` read: {trigger}")
    if kind is not None and _kind_name(kind) not in EXPRESSION_TRIGGERS[opening]:
        out.append(f"a trigger `{opening.strip()}` whose expression gives {_kind_name(kind)}, not "
                   f"{' or '.join(EXPRESSION_TRIGGERS[opening])}: {trigger}")
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means
# @canon-spec specs/methodology/modeling-constructs.md § Time
def occurrence_findings(text_of, found, sections, strip_fences, citation, resolve):
    """Each trigger written in FEEL in its form, judged with the facts in scope,
    its file's and those its Reads cites, each Reads item in its form; no protocol machine taken on time or a condition; and each Trigger Classes table in its form, its rows
    whole, its classes triggers, a member citing another machine's class reaching it, and no state taking a class and
    one of its members. `citation` and `resolve` are the reference check's own."""
    machine = f"{RULE} § State Machine"
    scopes = _fact_scopes(text_of, sections, strip_fences)
    machines = {}
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in placed_declarations(strip_fences(body), sections(body)):
            if name == "State Machine" and len(tables) == 2:
                machines[(r, lineage)] = tables[1].get("classes")
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        claimed = set()
        for line, name, fields, tables, lineage in declarations(live, secs):
            values = dict((k, v) for _, k, v in fields)
            if name != "State Machine" or len(tables) != 2:
                continue
            read, bad = construct_reads(r, values)
            for item in bad:
                found.append((machine, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
            transitions = tables[1]
            if extends(fields):
                # it holds what it adds to its base, so its Trigger Classes table is judged for its form alone
                if transitions.get("classes"):
                    claimed.add(transitions["classes"]["line"])
                    _classes_form(r, transitions["classes"], found)
                continue
            kinds = _kinds(with_reads(scopes.get(r, {}), read))
            off = 1 if transitions["header"][:1] == ["Name"] else 0
            protocol = values.get("Protocol") == answers("State Machine.Protocol")[0]
            taken = {}
            for ln, row in transitions["rows"]:
                if off + 2 >= len(row):
                    continue
                trigger = row[off + 2]
                taken.setdefault(row[off], set()).add(trigger_key(trigger))
                opening = next((o for o in EXPRESSION_TRIGGERS if trigger.startswith(o)), None)
                if protocol and opening:
                    found.append((machine, r, ln, f"a protocol machine's transition taken on time or a condition: {trigger}"))
                for p in _trigger_problems(trigger, kinds):
                    found.append((machine, r, ln, p))
            classes = transitions.get("classes")
            if not classes:
                continue
            claimed.add(classes["line"])
            members = {}
            for ln, (member, cls) in _classes_form(r, classes, found):
                cited = citation.findall(member)
                if cited and member.strip("` ") == cited[0]:
                    # a member citing another machine's Trigger Classes table stands for every member it gives the class
                    given, seen, todo = [], set(), [resolve(cited[0], r)]
                    while todo:
                        key = todo.pop()
                        if key in seen:
                            continue
                        seen.add(key)
                        for _, rw in (machines.get(key) or {}).get("rows", []):
                            if len(rw) == 2 and rw[1] == cls:
                                inner = citation.findall(rw[0])
                                if inner and rw[0].strip("` ") == inner[0]:
                                    todo.append(resolve(inner[0], key[0]))
                                else:
                                    given.append(rw[0])
                    if not given:
                        found.append((machine, r, ln, f"a member citing no machine whose Trigger Classes table holds the class: {member}"))
                    expanded = [member] + given
                else:
                    expanded = [member]
                    for p in _trigger_problems(member, kinds):
                        found.append((machine, r, ln, f"a Trigger Classes member, {p}"))
                for m in expanded:
                    if protocol and any(m.startswith(o) for o in EXPRESSION_TRIGGERS):
                        found.append((machine, r, ln, f"a protocol machine's transition taken on time or a condition, by a member of its class: {m}"))
                    if trigger_key(m) in members:
                        found.append((machine, r, ln, f"a member written twice in a Trigger Classes table, or given twice by its citations: {m}"))
                    members[trigger_key(m)] = cls
            if classes["header"] != CLASS_COLUMNS:
                continue
            triggers = set().union(*taken.values()) if taken else set()
            classes_named = {row[1] for _, row in classes["rows"] if len(row) == 2}
            for cls in sorted(classes_named - triggers):
                found.append((machine, r, classes["line"], f"a class no transition's trigger names: {cls}"))
            for state, ts in sorted(taken.items()):
                for member in sorted(m for m in ts if members.get(m) in ts):
                    found.append((machine, r, transitions["line"], f"a state taking a class's trigger and a member's too: {state}, {member}"))
        # a Trigger Classes table, or a table headed Member and Class, that no machine's section holds before a subsection
        lines = live.split(chr(10))
        for i, l in enumerate(lines):
            f = _margin_field(l)
            if f and f["key"] == "Table Name" and (f["value"] or "").strip() == CLASSES:
                k = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("|")), None)
                if k is not None and k + 1 not in claimed:
                    found.append((machine, r, k + 1, "a Trigger Classes table outside a machine's section, within a subsection of it, or a second in one"))
                    claimed.add(k + 1)
            elif (l.startswith("|") and _cells(l) == CLASS_COLUMNS and (i == 0 or not lines[i - 1].startswith("|")) and i + 1 not in claimed
                  and not _named_otherwise(lines, i)):
                found.append((machine, r, i + 1, "a table headed Member and Class outside a machine's section, or within a subsection of it"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def _classes_form(r, classes, found):
    """A Trigger Classes table's form: its Table Name, its columns and each row a member and its class -> [(line, row)]
    of the rows in that form, none where its columns are not."""
    rule = f"{RULE} § State Machine"
    if not classes["named"]:
        found.append((rule, r, classes["line"], "a Trigger Classes table not opening with its Table Name, Trigger Classes"))
    if classes["header"] != CLASS_COLUMNS:
        found.append((rule, r, classes["line"], block_refusal("a Trigger Classes table", classes["header"], CLASS_COLUMNS,
                                                              CLASS_COLUMNS, noun="column", owner="its form")))
        return []
    whole = []
    for ln, row in classes["rows"]:
        if len(row) != 2 or not all(c.strip() for c in row) or NONE_CELL in row:
            found.append((rule, r, ln, f"a Trigger Classes row that is not a member and its class, each written: {row}"))
        else:
            whole.append((ln, row))
    return whole


def _named_otherwise(lines, i):
    """Whether the table at line `i` opens with a Table Name other than Trigger Classes, among the fields above it."""
    for k in range(i - 1, -1, -1):
        l = lines[k]
        if not l.strip():
            continue
        f = _margin_field(l)
        if not f:
            return False
        if f["key"] == "Table Name":
            return (f["value"] or "").strip() != CLASSES
    return False


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def effect_findings(text_of, found, sections, strip_fences, citation, resolve):
    """An Effect cell cites the Algorithm or the Decision Table its transition runs, or
    is `none`. `citation` and `resolve` are the reference check's own."""
    decls, beneath = {}, nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in placed_declarations(strip_fences(body), sections(body)):
            decls[(r, lineage)] = (line, name)
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in declarations(strip_fences(body), sections(body)):
            if name != "State Machine" or len(tables) != 2 or "Effect" not in tables[1]["header"]:
                continue
            e = tables[1]["header"].index("Effect")
            for ln, row in tables[1]["rows"]:
                cell = row[e].strip() if e < len(row) else ""
                if cell == NONE_CELL:
                    continue
                cites = citation.findall(cell)
                alone = len(cites) == 1 and not citation.sub("", cell).strip()
                run = named_whole(cites[0], r, RUN_KINDS, decls, beneath, resolve) if alone else None
                if decls.get(run, (0, ""))[1] not in RUN_KINDS:
                    found.append((f"{RULE} § State Machine", r, ln, f"an Effect cell citing no Algorithm or Decision Table: {cell}"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def guard_value_findings(text_of, found, sections, strip_fences):
    """A guard testing a fact for a word, by `=`, `!=` or `in`, wherever FEEL's grammar puts
    it, tests one of the fact's Values, a quoted list or a closed set its Values cite; the fact is the one the machine's
    own file declares or the one its Reads cites, never one found in other files by its name alone."""
    for r, body in text_of.items():
        own = facts_of(fact_records(strip_fences(body), sections(body)))
        for line, name, fields, tables, lineage in declarations(strip_fences(body), sections(body)):
            if name != "State Machine" or len(tables) != 2 or "Guard" not in tables[1]["header"]:
                continue
            facts = with_reads(own, construct_reads(r, dict((k, v) for _, k, v in fields))[0])
            g = tables[1]["header"].index("Guard")
            for ln, row in tables[1]["rows"]:
                text = row[g] if g < len(row) else NONE_CELL
                if text.strip() == NONE_CELL:
                    continue
                for fact, word in expressions.compared(text, {f: None for f in facts}) or []:
                    values = quoted_values(facts[fact][1]) if facts.get(fact) else None
                    if values is not None and word not in values:
                        found.append((f"{RULE} § State Machine", r, ln, f"a guard testing {fact} for a value outside its Values: {word}"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def guard_fact_findings(text_of, found, sections, strip_fences):
    """Each fact an exclusive choice's guard names is one its machine's file declares or its Reads cites, or `exit`, and
    two facts it compares, in a test the checks read, are of one kind. A machine extending another names its base's facts
    too, so none of its guards is judged."""
    for r, body in text_of.items():
        own = facts_of(fact_records(strip_fences(body), sections(body)))
        for line, name, fields, tables, lineage in declarations(strip_fences(body), sections(body)):
            if name != "State Machine" or len(tables) != 2 or extends(fields):
                continue
            declared = with_reads(own, construct_reads(r, dict((k, v) for _, k, v in fields))[0])
            kind_of = _kinds(declared)
            off = 1 if tables[1]["header"][:1] == ["Name"] else 0
            for rows in _choice_groups(tables[1], off).values():
                if len(rows) < 2:
                    continue
                parsed = [(ln, guard(g) or {}) for ln, g in rows]
                seen = {}
                for _, p in parsed:
                    for f, c in p.items():
                        seen.setdefault(f, set()).update(_kind(c))
                kinds = dict(kind_of)
                kinds.update({f: next(iter(ks)) for f, ks in seen.items() if f not in kind_of and len(ks) == 1})
                scope = {f: kinds.get(f) for f in set(declared) | {"exit"}}
                for ln, p in parsed:
                    named = {f for f in p if f != GENERAL} | {f for c in p.values() for t in c[1] if t[0] == "sym" for f in t[2]}
                    for f in sorted(named - set(scope)):
                        found.append((f"{RULE} § State Machine", r, ln, f"a guard naming a fact its file does not declare and its Reads does not cite: {f}"))
                    for fact, c in p.items():
                        if fact == GENERAL:
                            for m in expressions.check(c[1][0][1], scope)[1]:
                                found.append((f"{RULE} § State Machine", r, ln, f"{m}, in the guard {c[1][0][1]}"))
                            continue
                        for t in c[1]:
                            if t[0] == "sym" and not t[2]:
                                # a test in another of FEEL's forms: each name it holds in scope
                                for m in expressions.check_tests(t[1], scope):
                                    found.append((f"{RULE} § State Machine", r, ln, f"{m}, in a guard testing {fact}"))
                        for f in {f for t in c[1] if t[0] == "sym" for f in t[2]}:
                            if kinds.get(f) and kinds.get(fact) and kinds[f] != kinds[fact]:
                                found.append((f"{RULE} § State Machine", r, ln, f"a guard comparing a {kinds[fact]} fact with a {kinds[f]} one: {f}"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def recorded_in_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A Recorded In field names the fact the entity records its state in, a fact's name,
    a colon and the citation of the Facts record declaring it, whose Values, a quoted list or a closed set's citation
    read as one, hold each state's name.
    `citation` and `resolve` are the reference check's own."""
    rule = f"{RULE} § State Machine"
    records, cited = {}, {}
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        for lineage, span in secs.items():
            if lineage.rsplit(" § ", 1)[-1] == FACTS_SECTION:
                for _, name, d in fact_records(live, {lineage: span}):
                    records[(r, lineage, name)] = d.get("Values", "none")
                    cited[(r, lineage, name)] = d.get("cited")
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in declarations(strip_fences(body), sections(body)):
            value = dict((k, v) for _, k, v in fields).get("Recorded In")
            if name != "State Machine" or len(tables) != 2 or value in (None, "none") or extends(fields):
                continue
            mm, cites = READS_ITEM.fullmatch(value.strip()), citation.findall(value)
            named = re.search(r'\[Name: ([^\]]+)\]', value)
            if not mm or len(cites) != 1 or not named or named.group(1).strip() != mm.group(1).strip():
                found.append((rule, r, line, f"a Recorded In field that is not a fact's name, a colon and the citation of its Facts record: {value}"))
                continue
            path, section = resolve(cites[0], r)
            values = records.get((path, section, mm.group(1).strip()))
            if values is None:
                found.append((rule, r, line, f"a Recorded In field citing no Facts record: {value}"))
                continue
            listed = quoted_values(values)
            if listed is None:
                found.append((rule, r, line, f"a Recorded In field citing a Facts record whose Values are no quoted list: {value}"))
                continue
            for ln, row in tables[0]["rows"]:
                if row and row[0] not in listed:
                    found.append((rule, r, ln, f"a state not among the Values of the fact its machine is recorded in: {row[0]}"))
            # a state drawn from a closed set opens its description with the citation of its member, its record or its row
            source = cited.get((path, section, mm.group(1).strip()))
            if source:
                home = resolve(citation.findall(source)[0], path)
                for ln, row in tables[0]["rows"]:
                    if len(row) < 2 or row[0] not in listed:
                        continue
                    opening = CITATION.match(row[1])
                    named = re.search(r'\[[^:\]]+: ([^\]]+)\]$', opening.group(1)) if opening else None
                    if not named or resolve(opening.group(1), r) != home or named.group(1).strip() != row[0]:
                        found.append((rule, r, ln, f"a state drawn from a closed set whose description opens with no citation of its member, its record or its row: {row[0]}"))


# ---------------------------------------------------------------- Decision Table

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a cell listing quoted values or giving a range, `null` before it or after it or neither
LIST_OR_RANGE = re.compile(r'(?:null\s*,\s*)?(?:' + QUOTED + r'|[\[\(].+\.\..+[\]\)])(?:\s*,\s*null)?')
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a Reads item: a fact's or an outcome's name, a colon, and the citation of where it is declared or decided
READS_ITEM = re.compile(r'([^:`]+?):\s*`[^`]*§[^`]+`')
# @canon-spec specs/methodology/expressions.md § Expressions § FEEL § Its Values
# each of FEEL's types a Facts record names, and the kind of value a cell tests for it
TYPE_KINDS = {"string": "word", "number": "number", "boolean": "boolean", "date": "date", "time": "time",
              "date and time": "date and time", "days and time duration": "days and time duration",
              "years and months duration": "years and months duration"}


def kind_of_type(name):
    """A Facts record's Type -> the kind its values are, a cell's or an expression's; None where it names none."""
    if name in TYPE_KINDS:
        return TYPE_KINDS[name]
    try:
        return expressions.parse_type(name)
    except expressions.FeelError:
        return None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
def multi_hit(policy):
    """Whether a hit policy takes the outcome of every row a case matches: Rule order, Output order, a Collect."""
    return policy in ("Rule order", "Output order") or policy.startswith("Collect")


def computing(header):
    """Whether a condition's header computes the value its column tests, a question never doing so."""
    return not header.endswith("?") and bool(expressions.COMPUTING.search(header))



# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def table_takes(values, table, facts):
    """-> each fact a Decision Table's run takes, by name: its conditions' facts, the facts its computed headers and
    computed outcomes name, a computed column's Default Output among those outcomes, and its Reads; a function they
    call is the table's own, none of them. `facts` are those its file declares."""
    reads = []
    for item in [] if values.get("Reads", "none") == "none" else values["Reads"].split("\n"):
        mm = READS_ITEM.fullmatch(item.strip())
        reads.append((mm.group(1) if mm else item).strip())
    known, wanted = [*facts, *reads], []
    for c in [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]:
        wanted += _names_in(c, known) if computing(c) else [c]
    computed = computed_columns(values, table)
    for col in computed:
        i = table["header"].index(col)
        for _, row in table["rows"]:
            if i < len(row) and row[i].strip() not in ("-", ""):
                wanted += _names_in(row[i], known)
    if _has_default(values):
        given = _default_items(values, table_gives(values, table))
        for col in computed:
            wanted += _names_in(given[col], known) if given.get(col) else []
    wanted += reads
    return [n for n in dict.fromkeys(wanted) if n not in facts or _kind_name(kind_of_type(facts[n][0])) != "function"]


def table_gives(values, table):
    """-> each fact a Decision Table's run gives, by name: its outcome columns."""
    aside = {c.strip() for key in ("Conditions", "Annotations") for c in values.get(key, "").split(",")} | {"Name"}
    return [h for h in table["header"] if h not in aside]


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
    return [bool(domains.get(header[k]) and matches(domains[header[k]], NULL))
            or header[k] in facts and facts[header[k]][2] == answers("Fact.May Be Absent")[0] for k in idx]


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
    return "null" if x is NULL else repr(x) if isinstance(x, float) else f'"{x}"' if isinstance(x, str) else str(x)


def resolve(cell, given):
    """A cell read by feel -> the same cell, each end of a comparison or a range naming a fact, as `< pause end` or
    `[1..max term]`, given that fact's value from `given`. A comparison or a range ending at an absent fact is
    ("unknown",), a test giving null. A fact the case does not give raises KeyError, a fault of the call, never matched
    as no hit."""
    neg, tests = cell

    def end(text):
        text = text.strip()
        return _given_text(given[text]) if _end(text) and _end(text)[0] == "name" else text

    out = []
    for t in tests:
        if t[0] != "sym" or not t[2]:
            out.append(t)
            continue
        m = re.fullmatch(r'([\[\(])\s*(.+?)\s*\.\.\s*(.+?)\s*([\]\)])', t[1])
        if m:
            low, high = end(m.group(2)), end(m.group(3))
            out.append(("unknown",) if "null" in (low, high) else _test(f"{m.group(1)}{low}..{high}{m.group(4)}"))
            continue
        op, rest = re.fullmatch(r'(<=|>=|<|>|=)\s*(.+)', t[1]).groups()
        value = end(rest)
        out.append(_test(value) if op == "=" else ("unknown",) if value == "null" else _test(f"{op} {value}"))
    return neg, out


def _outputs_ranked(values):
    """The table's Output Values -> {outcome column: [its values, the first highest]}, read as the checks read it."""
    return _ranked(values.get("Output Values", "")) or {}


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
    nums = [_num(o.strip()) for o in outcomes]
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


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
def evaluate(values, rows, conditions, outputs, given, absent=frozenset()):
    """-> the outcome a Decision Table gives a case, by the table as the canon writes it. `given` holds each
    condition's value and each fact a cell names, each read by as_read; each cell is read by feel, given its facts by
    resolve and matched by matches, as the checks read a cell, `-` meeting an absent fact where `absent` names its
    condition, as absent_of works it out. Each hit policy gives the outcome the canon's table of hit policies gives
    it: one row under Unique, Any, Priority and First; every matched row under Rule order, in the table's order, and
    under Output order, in the order of the Output Values; every matched row under Collect, or its aggregate under
    `Collect sum`, `Collect count`, `Collect min` or `Collect max`. A case no row matches takes the Default Output,
    and with none it takes null. Under a hit policy taking a single row the evaluator raises Undecided for that null,
    and Overlapping where rows match that the policy forbids, so a caller can report the table."""
    given = {name: as_read(x) for name, x in given.items()}
    policy = values.get("Hit Policy", "Unique").strip() or "Unique"
    hit = [row for row in rows
           if all(matches(resolve(feel(row[c]), given), given[c], c in absent) for c in conditions)]
    outcome = lambda row: tuple(_outcome(row[o].strip()) for o in outputs)
    if not hit:
        if _has_default(values):
            return default_output(values, outputs)
        if multi_hit(policy):
            return NULL
        raise Undecided(given)
    if policy == "Unique" and len(hit) > 1 or policy == "Any" and len(set(map(outcome, hit))) > 1:
        raise Overlapping(given)
    if policy == "Priority":
        return min(hit, key=lambda row: rank(values, outputs, row))
    if policy == "Output order":
        return sorted(hit, key=lambda row: rank(values, outputs, row))
    if policy.startswith("Collect "):
        return aggregate(policy, [row[outputs[0]] for row in hit])
    if multi_hit(policy):
        return hit
    return hit[0]


def _outcome(v):
    """An outcome cell's value, a word quoted or plain alike; a quoted value that would read as another kind
    plain, `"5"`, stays quoted, a word and not that value."""
    if re.fullmatch(r'"[^"]*"', v) and _value(v[1:-1]) is None and v[1:-1] not in ("null", "-", "true", "false"):
        return v[1:-1]
    return v


def _shown(x, kinds):
    """A case's value as FEEL writes it, not as its place on its line: a date, a date and time, a time or a
    duration; an absent value as `null`."""
    if x is NULL:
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


# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# a Facts record's Values written as one citation, of the section holding a closed set, its record section or its keyed Basic Table; and the resolver
# the record types set, (the file's text, the cell) -> the identifying values of the records it cites, or None
CLOSED_SET = None
# the title of a file's Facts sections, the Fact type's Plural Name, which the record types read from its declaration
FACTS_SECTION = None
# and the resolver of a fact a Decision Table reads from another file, (the table's file, the citation, the fact's
# name) -> (Type, Values, May Be Absent), or None
READ_FACT = None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
def construct_reads(r, values):
    """A DAG's, a State Machine's or a Constraint's Reads, each item a fact's name, a colon and the citation of the
    Facts record declaring it, in the file `r` or another -> ({name: (Type, Values, May Be Absent), or None where the
    citation reaches no record of it}, [each item in no such form])."""
    out, bad = {}, []
    for item in [] if values.get("Reads", "none").strip() == "none" else values["Reads"].split("\n"):
        mm = READS_ITEM.fullmatch(item.strip())
        if not mm or not _is_name(mm.group(1).strip()):
            bad.append(item)
            continue
        cites = CITATION.findall(item)
        out[mm.group(1).strip()] = READ_FACT(r, cites[0], mm.group(1).strip()) if READ_FACT and len(cites) == 1 else None
    return out, bad


def with_reads(own, read):
    """A construct's facts in scope: its file's own `own`, then each its Reads cites that its file does not declare."""
    return dict(own, **{n: d for n, d in read.items() if n not in own})


def fact_records(body, sections):
    """Each record of a file's Facts sections, read through parse_records, the one reader -> [(line, name,
    {field: value})], a Values citing a closed set read as the quoted list of its members."""
    import record_types
    out = []
    for lineage, (h, end) in sections.items():
        if lineage.rsplit(" § ", 1)[-1] != FACTS_SECTION:
            continue
        records, _ = record_types.parse_records(body, lineage)
        for rec in records:
            values = {k: v for k, v, _ in rec if k is not None and isinstance(v, str)}
            out.append((rec[0][2] + 1, values.get("Name", ""), {k: v for k, v in values.items() if k != "Name"}))
    for _, _, d in out:
        members = CLOSED_SET(body, d["Values"]) if CLOSED_SET and CITATION.fullmatch(d.get("Values", "")) else None
        if members is not None:
            # a key written in backticks is a value without them, as a guard or a cell tests it
            d["Values"], d["cited"] = ", ".join('"%s"' % re.sub(r"^`([^`]*)`$", r"\1", m) for m in members), d["Values"]
    return out


def facts_of(records):
    """The facts a file's Facts records declare -> {name: (Type, Values, May Be Absent)}."""
    return {n: (d.get("Type", ""), d.get("Values", "none"), d.get("May Be Absent", answers("Fact.May Be Absent")[1])) for _, n, d in records}


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
def checked_facts(records):
    """The facts a file's Facts records declare, as a Decision Table takes them: a record with no Type, or breaking
    an item of the Fact's Checks, gives its fact no Type and no values,
    `null` not among them, the fact still declared, so the record's own report is the one
    -> {name: (Type, Values, May Be Absent)}."""
    broken = {ln for ln, _ in fact_record_findings(records)} | {ln for ln, _, d in records if not d.get("Type")}
    facts = facts_of(records)
    return {n: ("", "none", answers("Fact.May Be Absent")[1]) if ln in broken else facts[n] for ln, n, _ in records}


# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
def fact_record_findings(records):
    """Each item of the Fact's Checks a record breaks, each breach
    once, its other fields judged against its Type only once its Type is a type FEEL names -> [(line, message)]."""
    out = []
    for line, name, d in records:
        typed = bool(d.get("Type"))
        if typed and d["Type"] not in TYPE_KINDS:
            try:
                expressions.parse_type(d["Type"])
            except expressions.FeelError as e:
                typed = False
                out.append((line, f"a Facts record's Type that is no type FEEL names: {name}: {e}"))
        if not typed:
            if not _is_name(name):
                out.append((line, f"a Facts record's name that is neither a fact's name nor a question: {name}"))
        elif d.get("Type") == "boolean" and not QUESTION.fullmatch(name):
            out.append((line, f"a boolean fact whose name asks no question: {name}"))
        elif d.get("Type") != "boolean" and not FACT_NAME.fullmatch(name):
            out.append((line, f"a Facts record's name that is no fact's name: {name}"))
        places = d.get("Decimal Places", "none")
        if places != "none" and not (re.fullmatch(r'\d+', places) or places in {n for _, n, _ in records}):
            out.append((line, f"a Facts record's Decimal Places that is neither a whole number nor a fact its file declares: {name}"))
        if typed and places != "none" and d.get("Type") != "number" and not re.search(r'->\s*number$', d.get("Type", "")):
            out.append((line, f"a Facts record's Decimal Places on a fact that is neither a number nor a function giving one: {name}"))
        # judged with the file's facts in scope, a Derivation's parameters bound by the function itself
        scope = {n: kind_of_type(dd.get("Type", "")) for _, n, dd in records}
        derivation = d.get("Derivation", "none")
        if derivation != "none" and typed and not d.get("Type", "").startswith("function"):
            out.append((line, f"a Facts record's Derivation on a fact that is no function: {name}"))
        elif derivation != "none":
            kind, problems = expressions.check(derivation, scope)
            if not derivation.startswith("function(") or kind != "function" or any(_formless(p) for p in problems):
                out.append((line, f"a Facts record's Derivation in no form of a FEEL function: {name}"))
            out += [(line, m) for m in _expression_problems(problems, f"the Facts record {name}'s Derivation")]
        initial = d.get("Initial Value", "none")
        if initial != "none":
            kind, problems = expressions.check(initial, scope)
            if any(_formless(p) for p in problems):
                out.append((line, f"a Facts record's Initial Value in no form of a FEEL expression: {name}"))
            out += [(line, m) for m in _expression_problems(problems, f"the Facts record {name}'s Initial Value")]
            if typed and not problems and _differs(kind, kind_of_type(d.get("Type", ""))):
                out.append((line, f"a Facts record's Initial Value of another kind than its Type: {name}"))
        if name.split() and name.split()[0] in expressions.KEYWORDS:
            out.append((line, f"a fact's name opening with a word FEEL keeps: {name}"))

        if CITATION.fullmatch(d.get("Values", "")):
            # a citation fact_records left as written names no section holding a closed set
            out.append((line, f"a Facts record's Values citing no record section of a type identifying its records by one field, nor a Basic Table keyed by one column: {name}"))
        else:
            out += [(line, m) for m in _value_list_problems(d.get("Values", "none"), f"the Facts record {name}'s Values")]
        if typed and d.get("cited") and d.get("Type") != "string":
            out.append((line, f"a Facts record's Values citing a closed set on a fact whose Type is not string: {name}"))
    return out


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
    return _tests(cell.strip()) == [("is", cell.strip(), "word")]


# @canon-spec specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
def _value_list_problems(text, what):
    """A value list, a Facts record's Values or an Input Values item, as FEEL's unary tests read by FEEL's grammar
    alone, its context holding no fact -> [message], each problem once: a form they do not have, a name, or a call,
    an operator or a range's ends given what it does not take."""
    if text == "none":
        return []
    if not text.strip():
        return [f"{what} in no form FEEL's unary tests have: empty"]
    problems = list(dict.fromkeys(expressions.check_tests(text, {})))
    return [f"{what} in no form FEEL's unary tests have: {p}" for p in problems if _formless(p)] \
        + _expression_problems(problems, what)


def _named(value):
    """A list field's items, `Header: cell` each -> {header: cell}."""
    out = {}
    for item in value.split("\n"):
        h, _, c = item.partition(":")
        if h.strip() and c.strip():
            out[h.strip()] = feel(c.strip())
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Condition's Fact
def domains_of(header, idx, values, facts):
    """Each condition's values: its Input Values item, a question's `true` and `false`, or its Facts record's Values,
    `null` among them where its fact may be absent -> {header: cell}."""
    given = values.get("Input Values", "")
    # an item in a form the checks do not read gives its column no values, so its coverage is read
    domains = {h: d for h, d in _named(given).items() if not symbolic(d)}
    for k in idx:
        h = header[k]
        if h.endswith("?"):
            domains[h] = (False, [("is", "true", "boolean"), ("is", "false", "boolean")])
        if h in facts:
            _, fvalues, absent = facts[h]
            dom = domains.get(h) or (feel(fvalues) if fvalues != "none" else None)
            if dom and symbolic(dom):
                dom = None  # Values in a form the checks do not read give the column none
            if dom and absent == answers("Fact.May Be Absent")[0]:
                dom = (dom[0], dom[1] + [("null",)])
            if dom:
                domains[h] = dom
    return domains


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Condition's Fact
def _decision_table(r, line, name, fields, tables, found, facts=None):
    """A Decision Table's Checks, in the groups DMN reads a decision table in, its clauses, its FEEL,
    its entries and its rules, each group judging the table only once it breaks no rule read before it, a rule no item
    names among them."""
    rule = f"{RULE} § Decision Table"
    facts = facts or {}
    table = tables[0]
    header = table["header"]
    off = 1 if header[:1] == ["Name"] else 0
    cols = header[off:]
    values = dict((k, v) for _, k, v in fields)
    policy = values.get("Hit Policy", "Unique")
    notes = [] if values.get("Annotations", "none") == "none" else [c.strip() for c in values["Annotations"].split(",")]
    # its clauses (DMN 8.3.2): the fields and headers declaring its conditions, outcomes, annotations, the facts it
    # reads and the values its columns give
    start = len(found)
    if "Conditions" not in values:
        return  # its missing Conditions field is reported with its fields
    conds = [c.strip() for c in values["Conditions"].split(",")]
    if any(c not in cols for c in notes + conds):
        found.append((rule, r, line, "a Conditions or Annotations field naming no column of its table"))
        return
    for note in notes:
        if not all(LABEL_WORD.match(w) for w in note.split(" ")) or note.split(" ")[0].isdigit():
            found.append((rule, r, line, f"an annotation not headed by a field label: {note}"))
    n, m = len(conds), len(notes)
    # its columns: its conditions first, then one or more outcomes, then its annotations
    if cols[:n] != conds or (m and cols[len(cols) - m:] != notes) or len(cols) - n - m < 1:
        found.append((rule, r, line, "columns not conditions first, then one or more outcomes, then annotations"))
        return
    idx = list(range(off, off + n))
    outs = list(range(off + n, len(header) - m))
    computed = [] if values.get("Computed", "none") == "none" else [c.strip() for c in values["Computed"].split(",")]
    if any(c not in [header[k] for k in outs] for c in computed):
        found.append((rule, r, line, "a Computed field naming a column that is no outcome"))
        return
    # its facts: what a cell, a computed header or a computed outcome may name, each with its kind where known
    reads = []
    for item in [] if values.get("Reads", "none") == "none" else values["Reads"].split("\n"):
        mm = READS_ITEM.fullmatch(item.strip())
        named = mm and re.search(r'\[Name: ([^\]]+)\]', item)
        if not mm or not _is_name(mm.group(1).strip()):
            found.append((rule, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
        elif named and named.group(1).strip() != mm.group(1).strip():
            found.append((rule, r, line, f"a Reads item named otherwise than the Facts record it cites: {item}"))
        else:
            reads.append(mm.group(1).strip())
            # a fact read from another file, typed by its record as a fact its file declares is
            cites = CITATION.findall(item)
            read = READ_FACT(r, cites[0], mm.group(1).strip()) if READ_FACT and len(cites) == 1 else None
            if read and mm.group(1).strip() not in facts:
                facts = dict(facts, **{mm.group(1).strip(): read})
    typed = {f: kind_of_type(t) for f, (t, _, _) in facts.items()}
    known = dict({h: None for h in reads}, **typed)
    for k in idx:
        if not computing(header[k]):
            known.setdefault(header[k], "boolean" if header[k].endswith("?") else None)
    feel_kinds = {k: ("string" if v == "word" else v) for k, v in known.items()}
    for k in idx:
        if not computing(header[k]) and not FACT_NAME.fullmatch(header[k]) and not QUESTION.fullmatch(header[k]):
            found.append((rule, r, table["line"], f"a condition's header neither a fact's name nor a computation: {header[k]}"))
    given = [] if values.get("Input Values", "none") == "none" else values["Input Values"].split("\n")
    for item in given:
        h = item.partition(":")[0].strip()
        if not h:
            found.append((rule, r, line, f"an Input Values item with no header: {item}"))
        elif h in facts:
            found.append((rule, r, line, f"Input Values given for a fact its Facts record declares: {h}"))
        elif h.endswith("?"):
            found.append((rule, r, line, f"Input Values given for a question, whose values are true and false: {h}"))
        elif h not in conds:
            found.append((rule, r, line, f"Input Values for a column that is no condition: {h}"))
    if "Default Output" in values and values["Default Output"] != DEFAULTS["Default Output"]:
        items = values["Default Output"].split("\n")
        named = [i.partition(":")[0].strip() for i in items]
        if len(outs) == 1 and (len(items) != 1 or values["Default Output"].startswith(header[outs[0]] + ":")):
            found.append((rule, r, line, "a Default Output that is not one value, for its one outcome column"))
        elif len(outs) > 1 and (sorted(named) != sorted(header[k] for k in outs)
                                or any(not i.partition(":")[2].strip() for i in items)):
            found.append((rule, r, line, "a Default Output that is not an item for each outcome column, its header, a colon and its value"))
    if len(found) > start:
        return
    # its FEEL (DMN 10.3): each place's form, names, calls and operators, a cell outside a Computed column taking a
    # word written plain; each place's problems reported once, however often the place breaks one rule
    def place(ln, problems, where):
        for p in dict.fromkeys(problems):
            found.append((rule, r, ln, f"{p}, in {where}"))

    for k in idx:
        if computing(header[k]):
            place(table["line"], expressions.check(header[k], feel_kinds)[1], f"the computed header {header[k]}")
    kinds_out = {}
    for ln, row in table["rows"]:
        for k in outs:
            if header[k] in computed:
                kinds_out[(ln, k)], problems = expressions.check(row[k], feel_kinds)
                place(ln, problems, f"the computed outcome {row[k]}")
            elif not _plain(row[k]):
                place(ln, expressions.check(row[k], feel_kinds)[1], f"the outcome cell {row[k]}")
    if _has_default(values):
        for h, v in default_output(values, [header[k] for k in outs]).items():
            if h in computed or not _plain(v):
                place(line, expressions.check(v, feel_kinds)[1], f"the Default Output {v}")
    cells = {}
    for ln, row in table["rows"]:
        for k in idx:
            cells[(ln, k)] = feel(row[k])
            problems = []
            for t in cells[(ln, k)][1]:
                if t[0] == "eqv":
                    problems.append(f"a value tested after `=`, which a cell writes alone: {t[1]}")
                if t[0] == "sym":
                    problems += [f"a name no fact declares: {fact}" for fact in t[2] if fact not in known]
            # the cell parsed whole, since only a whole cell writes `-`, or `not(…)` around its tests
            if not _plain(row[k].strip()[4:-1] if cells[(ln, k)][0] else row[k]):
                problems = expressions.check_tests(row[k], known) + problems
            place(ln, problems, f"the cell {row[k]}")
    for item in given:
        h, _, c = item.partition(":")
        for p in _value_list_problems(c.strip(), f"the Input Values item {h.strip()}"):
            found.append((rule, r, line, p))
    if len(found) > start:
        return
    # its entries (DMN 8.2.8, 8.3.3): each entry against its clause, an input entry within its column's values, for
    # the values its test gives against its column's value, and an outcome cell of its output's type and one value
    domains = {h: d for h, d in domains_of(header, idx, values, facts).items() if not symbolic(d)}
    for k in idx:
        h = header[k]
        ftype, _, absent = facts.get(h, ("", "none", answers("Fact.May Be Absent")[1]))
        want = "boolean" if h.endswith("?") else TYPE_KINDS.get(ftype)
        d = domains.get(h)
        # a column's values, or, where it gives none, its cells, of one kind
        kinds = _kind(d) if d else {want} if want else set().union(*[_kind(cells[(ln, k)]) for ln, _ in table["rows"]])
        if len(kinds) > 1:
            found.append((rule, r, table["line"], f"a condition column testing values of more than one kind: {h}"))
        col = next(iter(kinds)) if len(kinds) == 1 else None
        for ln, _ in table["rows"]:
            c = cells[(ln, k)]
            got = _kind(c)
            ends = [(f, known[f]) for t in c[1] if t[0] == "sym" for f in t[2] if col and known.get(f) and known[f] != col]
            if d and outside(c, d):
                found.append((rule, r, ln, f"a cell outside its column's values: {h}"))
            elif not d and ftype and any(t[0] == "null" for t in c[1]) and absent != answers("Fact.May Be Absent")[0]:
                found.append((rule, r, ln, f"a cell outside its column's values, a null its fact may not hold: {h}"))
            elif not d and want and got and got != {want}:
                found.append((rule, r, ln, f"a cell outside its column's values, testing a {', '.join(sorted(got))} where its fact is a {ftype}: {h}"))
            elif ends:
                found.append((rule, r, ln, f"a cell outside its column's values, testing a {col} column against a {ends[0][1]} fact: {ends[0][0]}"))
    for ln, row in table["rows"]:
        for k in outs:
            if header[k] in computed:
                continue
            if header[k].endswith("?") and row[k] not in ("true", "false", "null"):
                found.append((rule, r, ln, f"a question's outcome cell neither true, false nor null: {row[k][:20]}"))
            elif not header[k].endswith("?") and not (_plain(row[k]) or _value(row[k]) or row[k] in ("true", "false", "null")
                                                      or re.fullmatch(r'"[^"]*"', row[k])):
                found.append((rule, r, ln, f"an outcome cell holding other than one value: {row[k][:20]}"))
    if len(found) > start:
        return
    # its rules (DMN 8.1, 8.2.11, 8.2.12): how its rows match cases and its hit policy takes them
    # its cells: a condition no row tests, or one every row tests by one value where no Default Output and no
    # multiple-hit policy catches the cases it excludes, tells no case from another; a configured instance's
    # columns are its data's
    alike = False
    if len(table["rows"]) > 1 and values.get("Held In", "none") == "none":
        single = not multi_hit(policy) and not _has_default(values)
        for k in idx:
            column = {row[k] for _, row in table["rows"] if len(row) > k}
            if column == {"-"} or (len(column) == 1 and single):
                alike = True
                found.append((rule, r, table["line"], f"a condition column telling no case from another: {header[k]}"))
    # its values: under First, the outcome where no other row matches is a last row testing nothing
    if _has_default(values) and policy == "First":
        found.append((rule, r, line, "a First table's fall-through written as a Default Output, not a last row testing nothing"))
    # an aggregating Collect: one outcome column, of numbers but for a count
    agg_ok = lambda ln, k, v: kinds_out.get((ln, k)) in ("number", None) if header[k] in computed \
        else (_value(v) or (None, None))[1] == "number"
    if policy.startswith("Collect ") and (len(outs) != 1 or policy != "Collect count"
                                          and any(not agg_ok(ln, outs[0], row[outs[0]]) for ln, row in table["rows"])):
        found.append((rule, r, line, f"a {policy} table whose outcome is not one column{'' if policy == 'Collect count' else ' of numbers'}"))
    doms = [domains.get(header[k]) for k in idx]
    absent = absent_of(header, idx, domains, facts)
    rows = [(ln, [cells[(ln, k)] for k in idx], [_outcome(row[k]) for k in outs]) for ln, row in table["rows"]]
    ranked = None
    if "Output Values" in values:
        ranked = _ranked(values["Output Values"])
        if policy not in ("Priority", "Output order"):
            found.append((rule, r, line, "an Output Values field where the hit policy reads none"))
        elif ranked is None or any(h not in [header[k] for k in outs] for h in ranked):
            found.append((rule, r, line, "an Output Values item that is not an outcome column's header and a quoted list"))
            ranked = None
    if ranked:
        for ln, _, ob in rows:
            for h, allowed in ranked.items():
                if ob[outs.index(header.index(h))] not in allowed:
                    found.append((rule, r, ln, f"an outcome missing from its Output Values: {h}"))
                    return

    def rank(ob):
        return tuple(ranked[header[k]].index(o) for k, o in zip(outs, ob) if header[k] in ranked)

    if alike:
        return  # which rows a case matches is judged once every condition column tells one case from another
    for a in range(len(rows)):
        for b in range(a + 1, len(rows)):
            (la, ca, oa), (lb, cb, ob) = rows[a], rows[b]
            if any(symbolic(x) or symbolic(y) for x, y in zip(ca, cb)):
                continue  # what a cell testing against a fact matches waits on that fact, read by the audit
            # a case lies within its columns' Input Values, where they are given
            meet = all(any(matches(x, v, ab) and matches(y, v, ab) and (not d or matches(d, v))
                           for v in _points(x, y, *([d] if d else [])))
                       for x, y, d, ab in zip(ca, cb, doms, absent))
            if policy == "Unique" and meet:
                found.append((rule, r, lb, "a case two rows match, where the hit policy is Unique"))
            if policy == "Any" and meet and oa != ob:
                found.append((rule, r, lb, "two rows a case matches giving different outcomes, where the hit policy is Any"))
    if any(symbolic(c) for c in cells.values()):
        return  # which rows a case reaches, and whether every case is matched, wait on the facts it names

    def pool(k, *cs):
        return [x for x in _points(*cs, *([doms[k]] if doms[k] else [])) if all(matches(c, x, absent[k]) for c in cs[:1])
                and (not doms[k] or matches(doms[k], x))]

    # a row that gives no case its outcome: one matching no case, or, where a row ahead takes a
    # case first, one whose every case a row ahead takes
    for b, (lb, cb, ob) in enumerate(rows):
        ahead = [c for a, (_, c, o) in enumerate(rows)
                 if policy == "First" and a < b or policy == "Priority" and ranked and rank(o) < rank(ob)]
        pools = [pool(k, cb[k], *[c[k] for c in ahead]) for k in range(len(idx))]
        if _escape(pools, ahead, absent) is None:
            found.append((rule, r, lb, "a row that gives no case its outcome"))
    # coverage, decided where every condition gives its values, no Default Output stands in, and the table takes one
    # row's outcome: under a hit policy taking every row it matches, a case matching none means no row applies
    if not _has_default(values) and all(doms) and not multi_hit(policy):
        case = _escape([pool(k, doms[k], *[c[k] for _, c, _ in rows]) for k in range(len(idx))],
                       [c for _, c, _ in rows], absent)
        if case is not None:
            shown = tuple(_shown(x, _kind(doms[k])) for k, x in enumerate(case))
            found.append((rule, r, table["line"], f"a case no row matches: {shown}"))


def _reach_from(graph, start):
    seen, todo = set(), list(graph.get(start, ()))
    while todo:
        s = todo.pop()
        if s not in seen:
            seen.add(s)
            todo.extend(graph.get(s, ()))
    return seen


# ---------------------------------------------------------------- DAG

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# a dependency waited for however it ended, `{task} ended`; the one copy of the form, which a task's name never ends in
ENDED = " ended"
# work done outside the specs that leaves facts the tasks after it read, `none, leaving {fact}, {fact}`
LEAVING = re.compile(r'none, leaving (.+)')
# a timeout's literal, `@"{duration}"`, whole
TIMEOUT_LITERAL = re.compile(r'@"[^"]*"')
# the kinds a timeout may be: a FEEL duration, or a value the parser cannot type, a `duration(…)` call among them
DURATION_KINDS = (None, "days and time duration", "years and months duration")


def _dep(text):
    """A Depends On item -> the task it names, its ` ended` set aside."""
    text = text.strip()
    return text[:-len(ENDED)] if text.endswith(ENDED) else text


def _leaves(work):
    """A work cell -> the facts a `none` leaves, or None where the work is not written so."""
    m = LEAVING.fullmatch(work)
    return {f.strip() for f in m.group(1).split(",") if f.strip()} if m else None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
def _dag(r, line, name, fields, tables, found, facts=None):
    """A DAG, what one file decides: the names, the dependencies, the cycles, the guards, the timeouts and
    the tolerated cells; the works, what the tasks give and read, and the Runs When are dag_findings', across files."""
    rule = f"{RULE} § DAG"
    table = tables[0]
    header, rows = table["header"], table["rows"]
    names = [row[0] for _, row in rows]
    if len(set(names)) != len(names):
        found.append((rule, r, table["line"], "two tasks sharing a name"))
    di = header.index("Depends On")
    known = {f: kind_of_type(t) for f, (t, _, _) in (facts or {}).items()}
    # each of these columns is written only where some cell of it holds something other than its blank
    for col, blank in (("Guard", "none"), ("Timeout", "none"), ("Tolerated", answers("Task.Tolerated")[1])):
        if col in header:
            i = header.index(col)
            if all(row[i] == blank for _, row in rows if i < len(row)):
                found.append((rule, r, table["line"], f"a {col} column every cell of which is {blank}"))
    graph = {}
    for ln, row in rows:
        if "," in row[0]:
            found.append((rule, r, ln, f"a task's name holding a comma: {row[0]}"))
        if "and" in row[0].split():
            found.append((rule, r, ln, f"a task's name holding the word and: {row[0]}"))
        if row[0].endswith(ENDED):
            found.append((rule, r, ln, f"a task's name ending in the word ended: {row[0]}"))
        deps = [] if row[di] == "none" else [_dep(d) for d in row[di].split(",")]
        for d in deps:
            if d not in names:
                found.append((rule, r, ln, f"a dependency naming a task the table does not hold: {d}"))
        graph[row[0]] = set(deps)
        if "Guard" in header and header.index("Guard") < len(row) and row[header.index("Guard")] != "none":
            cell = row[header.index("Guard")]
            kind, problems = expressions.check(cell, known)
            for problem in problems:
                found.append((rule, r, ln, f"a guard: {problem}"))
            if kind not in (None, "boolean") and not problems:
                found.append((rule, r, ln, f"a guard giving no yes or no, a {_kind_name(kind)}: {cell}"))
        if "Timeout" in header and header.index("Timeout") < len(row) and row[header.index("Timeout")] != "none":
            cell = row[header.index("Timeout")]
            # the two writings the canon gives: the literal, or a declared fact of a duration type
            if TIMEOUT_LITERAL.fullmatch(cell):
                kind, problems = expressions.check(cell, known)
                for problem in problems:
                    found.append((rule, r, ln, f"a timeout: {problem}"))
                if kind not in DURATION_KINDS and not problems:
                    found.append((rule, r, ln, f"a timeout that is no duration, a {_kind_name(kind)}: {cell}"))
            elif known.get(cell) not in DURATION_KINDS[1:]:
                found.append((rule, r, ln, f"a timeout that is neither a FEEL duration literal nor a declared fact of a duration type: {cell}"))
        if "Tolerated" in header and header.index("Tolerated") < len(row) and row[header.index("Tolerated")] not in answers("Task.Tolerated"):
            found.append((rule, r, ln, f"a tolerated that is neither {' nor '.join(answers('Task.Tolerated'))}: {row[header.index('Tolerated')]}"))
    for t in names:
        if t in _reach_from(graph, t):
            found.append((rule, r, table["line"], f"a task that depends on itself, directly or through others: {t}"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG § A Sure Giver
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG § A Task's End
def dag_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A DAG, across files: each task's work `none`, `none, leaving` facts the file declares or the DAG's
    Reads cites, or the citation of an Algorithm, a Decision Table or a DAG, whole, a table's outcome columns facts of
    either; each Reads item in its form; no
    DAG holding itself through the DAGs its tasks cite; `ended` waited for only of a task that can end other than done, and `true`
    tolerated only of one that can fail; no two tasks free at once giving one fact or one reading, by its work or its guard, what
    the other gives, no task reading what a task after it gives, and a fact read that no task before the reader gives
    surely declared May Be Absent; and a Runs When naming each DAG and State Machine that runs the DAG, and no other.
    `citation` and `resolve` are the reference check's own."""
    rule = f"{RULE} § DAG"
    decls, facts_in, places, beneath = {}, {}, set(), nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        places.update((r, lineage) for lineage in secs)
        facts_in[r] = facts_of(fact_records(live, secs))
        for line, name, fields, tables, lineage in placed_declarations(live, secs):
            decls[(r, lineage)] = (line, name, dict((k, v) for _, k, v in fields), tables)

    def outcomes_of(key):
        """The facts a Decision Table gives, its outcome columns."""
        _, _, values, tables = decls[key]
        return set(table_gives(values, tables[0])) if tables else set()

    def reads_of(key):
        """The facts a Decision Table reads, those its run takes."""
        _, _, values, tables = decls[key]
        return set(table_takes(values, tables[0], facts_in[key[0]])) if tables else set()

    # each DAG's tasks, their works resolved; a nested DAG's gives are its tasks' gives, resolved after all are read
    dags, nested, dag_facts = {}, {}, {}
    for (r, lineage), (line, name, values, tables) in sorted(decls.items()):
        if name != "DAG" or not tables or extends(values):
            continue
        header = tables[0]["header"]
        if header[:3] != FORMS["DAG"][0]:
            continue  # its form is the declaring check's to report
        wi, di = header.index("Work"), header.index("Depends On")
        col = {c: header.index(c) for c in ("Guard", "Timeout", "Tolerated") if c in header}
        read, bad = construct_reads(r, values)
        for item in bad:
            found.append((rule, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
        facts = dag_facts[(r, lineage)] = with_reads(facts_in[r], read)
        known = _kinds(facts)
        tasks = {}
        for ln, row in tables[0]["rows"]:
            if len(row) != len(header):
                continue
            items = [] if row[di] == "none" else [d.strip() for d in row[di].split(",")]
            deps = {_dep(d) for d in items}
            ended = {_dep(d) for d in items if d.endswith(ENDED)}
            work, leaves = row[wi], _leaves(row[wi])
            key = target = None
            if leaves is not None:
                for f in sorted(leaves - set(facts)):
                    found.append((rule, r, ln, f"a `none` leaving a fact nothing declares: {f}"))
            elif work != "none":
                c = citation.fullmatch(work)
                key = named_whole(c.group(1), r, WORK_KINDS, decls, beneath, resolve) if c else None
                target = decls.get(key)
                if c and not key:
                    found.append((rule, r, ln, f"a work citing a part of a construct, which runs nothing: {work}"))
                elif not c or ((target or key in places) and (not target or target[1] not in WORK_KINDS)):
                    found.append((rule, r, ln, f"a work that is neither `none` nor the citation of an Algorithm, a Decision Table or a DAG: {work}"))
                elif target and target[1] == "DAG":
                    nested.setdefault((r, lineage), set()).add(key)
                elif target and target[1] == "Decision Table":
                    for h in sorted(outcomes_of(key) - set(facts)):
                        found.append((rule, r, ln, f"a Decision Table a task runs whose outcome column no fact declares: {h}"))
            cell = lambda c, blank: row[col[c]] if c in col else blank
            guard_reads = []  # the names the guard uses, which the expression check collects
            if cell("Guard", "none") != "none":
                expressions.check(cell("Guard", "none"), known, used=guard_reads)
            tasks[row[0]] = {
                "line": ln, "deps": deps, "ended": ended, "leaves": leaves or set(),
                "work": key if target else None,
                "kind": target[1] if target else None,
                "guarded": cell("Guard", "none") != "none", "timed": cell("Timeout", "none") != "none",
                "tolerated": cell("Tolerated", answers("Task.Tolerated")[1]) == answers("Task.Tolerated")[0], "guard_reads": set(guard_reads),
            }
        dags[(r, lineage)] = (line, tables[0]["line"], tasks)

    # an extending DAG's tasks run the DAGs they cite, though its tables are checked for their form alone
    for (r, lineage), (line, name, values, tables) in sorted(decls.items()):
        if name == "DAG" and tables and extends(values) and "Work" in tables[0]["header"]:
            wi = tables[0]["header"].index("Work")
            for _, row in tables[0]["rows"]:
                c = citation.fullmatch(row[wi]) if wi < len(row) else None
                key = named_whole(c.group(1), r, ("DAG",), decls, beneath, resolve) if c else None
                if key and decls.get(key, (0, ""))[1] == "DAG":
                    nested.setdefault((r, lineage), set()).add(key)
    # a DAG holding itself through the DAGs its tasks' work cites
    for key in sorted(nested):
        if key in _reach_from(nested, key):
            found.append((rule, key[0], decls[key][0], f"a DAG holding itself through the tasks it cites: § {key[1]}"))

    def gives_of(key, seen=()):
        """What a construct's run gives: an Algorithm's Output, a table's outcomes, a nested DAG's tasks' gives."""
        kind = decls[key][1]
        if kind == "Algorithm":
            return {n for _, n in io_items(decls[key][2], "Output")}
        if kind == "Decision Table":
            return outcomes_of(key)
        if kind == "DAG" and key in dags and key not in seen:
            return set().union(*(task_gives(t, seen + (key,)) for t in dags[key][2].values()), set())
        return set()

    def task_gives(t, seen=()):
        return gives_of(t["work"], seen) if t["work"] else t["leaves"]

    shadow_of = {}

    def shadowed(dkey):
        """The tasks of a DAG that are tolerated or wait to be done, directly or through others, for one that is: within
        a nested DAG their failure or unreaching lets the run complete, so what they give may be absent for a parent."""
        if dkey not in shadow_of:
            tasks = dags[dkey][2]
            out = {t for t, d in tasks.items() if d["tolerated"]}
            changed = True
            while changed:
                changed = False
                for t, d in tasks.items():
                    if t not in out and any(u in out for u in d["deps"] - d["ended"]):
                        out.add(t)
                        changed = True
            shadow_of[dkey] = out
        return shadow_of[dkey]

    def inout_of(key, seen=()):
        """An Algorithm's Outputs its Inputs also name, facts holding their earlier value where its run is not done; a
        nested DAG's are its tasks' works', through any depth."""
        if not key:
            return set()
        if decls[key][1] == "Algorithm":
            return {n for _, n in io_items(decls[key][2], "Output")} & {n for _, n in io_items(decls[key][2], "Inputs")}
        if decls[key][1] == "DAG" and key in dags and key not in seen:
            return set().union(*(inout_of(d["work"], seen + (key,)) for d in dags[key][2].values() if d["work"]), set())
        return set()

    def sure_gives(name, t, dkey, seen=()):
        """What a task gives on every run its done-waiters run: nothing where guarded; within a nested DAG, nothing
        where tolerated or waiting to be done for a tolerated task, a tolerated task in the reader's own DAG leaving its
        done-waiters unreached when it fails; a nested DAG's through its own tasks."""
        if t["guarded"] or (seen and name in shadowed(dkey)):
            return inout_of(t["work"])
        if not t["work"]:
            return t["leaves"]
        key = t["work"]
        if decls[key][1] == "DAG":
            if key not in dags or key in seen:
                return set()
            return set().union(*(sure_gives(u, d, key, seen + (key,)) for u, d in dags[key][2].items()), set())
        return gives_of(key)

    def reads_of_work(key, seen=()):
        """What a task's work reads: an Algorithm's Inputs, what a table's run takes, a nested DAG's tasks' reads,
        by work or guard, less what its tasks give."""
        kind = decls[key][1]
        if kind == "Algorithm":
            return {n for _, n in io_items(decls[key][2], "Inputs")}
        if kind == "Decision Table":
            return reads_of(key)
        if kind == "DAG" and key in dags and key not in seen:
            inner = dags[key][2].values()
            reads = set().union(*((reads_of_work(d["work"], seen + (key,)) if d["work"] else set()) | d["guard_reads"] for d in inner), set())
            return reads - set().union(*(task_gives(d, seen + (key,)) for d in inner), set())
        return set()

    for key, (line, tline, tasks) in sorted(dags.items()):
        graph = {t: d["deps"] for t, d in tasks.items()}
        # a task can fail where its work is an Algorithm or a DAG or it has a timeout; it can be unreached where a
        # task it waits for to be done can fail or be unreached, a guard alone only skipping and an `ended` wait never
        # leaving its waiter unreached; and it can end other than done where it can fail, be skipped or be unreached
        fail = {t: d["kind"] in ("Algorithm", "DAG") or d["timed"] for t, d in tasks.items()}
        unreached = {t: False for t in tasks}
        changed = True
        while changed:
            changed = False
            for t, d in tasks.items():
                if not unreached[t] and any(fail.get(u) or unreached.get(u) for u in d["deps"] - d["ended"]):
                    unreached[t] = changed = True
        other = {t: fail[t] or d["guarded"] or unreached[t] for t, d in tasks.items()}
        for t, d in sorted(tasks.items()):
            for y in sorted(d["ended"]):
                if y in tasks and not other[y]:
                    found.append((rule, key[0], d["line"], f"a dependency `ended` on a task that can only end done: {y}"))
            if d["tolerated"] and not fail[t]:
                found.append((rule, key[0], d["line"], f"a tolerated true on a task that cannot fail: {t}"))
        gives = {t: task_gives(d) for t, d in tasks.items()}
        sure = {t: sure_gives(t, d, key) for t, d in tasks.items()}
        reads = {t: (reads_of_work(d["work"]) if d["work"] else set()) | d["guard_reads"] for t, d in tasks.items()}

        def through_ended(start):
            """The tasks `start` reaches through a path crossing a dependency `ended`."""
            out, seen, todo = set(), set(), [(d, d in tasks[start]["ended"]) for d in tasks[start]["deps"]]
            while todo:
                t, crossed = todo.pop()
                if (t, crossed) in seen or t not in tasks:
                    continue
                seen.add((t, crossed))
                if crossed:
                    out.add(t)
                todo.extend((d, crossed or d in tasks[t]["ended"]) for d in tasks[t]["deps"])
            return out

        for a in sorted(tasks):
            before = _reach_from(graph, a)
            crossed = through_ended(a)
            for b in sorted(tasks):
                if a == b:
                    continue
                if a < b and b not in before and a not in _reach_from(graph, b):
                    shared = gives[a] & gives[b]
                    if shared:
                        found.append((rule, key[0], tline, f"two tasks free at once whose work gives one fact: {a} and {b}, {', '.join(sorted(shared))}"))
                    for x, y in ((a, b), (b, a)):
                        race = reads[x] & gives[y]
                        if race:
                            found.append((rule, key[0], tline, f"a task reading a fact a task free at once gives: {x} reads {', '.join(sorted(race))}, which {y} gives"))
                elif a in _reach_from(graph, b):
                    # a fact the later task reads too, by work or guard, it rewrites, which the earlier read is of before
                    late = reads[a] & (gives[b] - reads[b])
                    if late:
                        found.append((rule, key[0], tline, f"a task reading a fact a task after it gives: {a} reads {', '.join(sorted(late))}, which {b} gives"))
            for f in sorted(reads[a]):
                givers = [b for b in before if f in gives[b]]
                if givers and not any((f in sure[b] and b not in crossed) or f in inout_of(tasks[b]["work"]) for b in givers):
                    # the fact's record, in the DAG's file or the file of the work reading it
                    record = dag_facts.get(key, facts_in[key[0]]).get(f) or (facts_in.get(tasks[a]["work"][0], {}).get(f) if tasks[a]["work"] else None)
                    if record and record[2] != answers("Fact.May Be Absent")[0]:
                        found.append((rule, key[0], tline, f"a task reading a fact no task before it gives surely, whose record does not say it may be absent: {a} reads {f}, which {', '.join(sorted(givers))} gives"))

    # what runs a DAG: a DAG whose task's work cites it, and a State Machine whose state's description cites it
    runners = {}
    for parent, children in nested.items():
        for child in children:
            runners.setdefault(child, set()).add(parent)
    for key, (line, name, values, tables) in decls.items():
        if name == "State Machine" and tables and "Description" in tables[0]["header"]:
            d = tables[0]["header"].index("Description")
            for _, row in tables[0]["rows"]:
                for c in citation.findall(row[d] if d < len(row) else ""):
                    target = named_whole(c, key[0], ("DAG",), decls, beneath, resolve)
                    if decls.get(target, (0, ""))[1] == "DAG":
                        runners.setdefault(target, set()).add(key)
    for key, (line, tline, tasks) in sorted(dags.items()):
        values = decls[key][2]
        if "Runs When" not in values:
            continue  # its absence is the fields check's to report
        found += [(rule, key[0], ln, message) for ln, message in runs_when_findings(
            key, line, values["Runs When"], runners.get(key, set()), decls, beneath, citation, resolve)]


# ---------------------------------------------------------------- Algorithm

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# a step's forms, as the section writes them: a run's head, a loop over a list and its orders, and an End followed by
# words, a result named in the End rather than set
RUN_HEAD = re.compile(r'Run (?P<cite>`[^`]+`)(?P<rest>.*)')
FOR_EACH = re.compile(r'For each (?P<rest>.+): steps (?P<n>\d+) to (?P<m>\d+)')
GATHERING = re.compile(r'(?P<rest>.+), gathering (?P<fact>.+?) into (?P<into>.+)')
ORDER_KEY = re.compile(r'by (?P<expr>.+?) (?P<way>ascending|descending)')
ANY_ORDER, LEFT_OPEN, AT_ONCE = "in any order", "in an order the system leaves open", "at once"
END_WITH = re.compile(r'(?:^|[,.;] )' + END_WORD + r'\s+\w')
CONTINUE_WORD = "continue"
PART = re.compile(r'(?P<fact>[^.]+?)(?:\.(?P<path>.+))?')
# @canon-spec specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
# the rounding modes, as DMN's rounding functions name them
ROUNDING_MODES = ("half even", "half up", "half down", "up", "down", "ceiling", "floor")


def _names_in(text, declared=()):
    """The names a FEEL expression reads, its functions and the names it binds aside: each declared fact it holds,
    and each other name, read with the declared facts in scope, so a declared name holding a word FEEL keeps reads
    whole."""
    seen = []
    expressions.check(text, {n: None for n in declared}, lambda n: seen.append(n) or True, seen)
    return list(dict.fromkeys(seen))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _set(body, names=None):
    """A computation -> (its fact, the part's path or None, its expression), split at the ` to ` whose sides read as
    a fact or its part and a FEEL expression; None for no computation in its form."""
    if not body.startswith("Set "):
        return None
    text = body[4:]
    found = []
    for m in re.finditer(r'(?= to )', text):
        lhs, rhs = text[:m.start()].strip(), text[m.start() + 4:].strip()
        part = PART.fullmatch(lhs)
        name = part["fact"].strip() if part else ""
        if _is_name(name) and rhs and _feel(rhs):
            found.append((name, part["path"], rhs))
    if names is not None:
        found.sort(key=lambda s: any("no fact declares" in p for p in expressions.check(s[2], dict(names))[1]))
    return found[0] if found else None


def _run(raw):
    """A run as written, its citation kept -> (citation, [each `with` item], [each item it gives]), the items as
    written, bound to the construct run's own names by `_bind`; None for no run in its form."""
    m = RUN_HEAD.fullmatch(raw.strip())
    if not m:
        return None
    rest, gives = m["rest"], []
    g = rest.rfind(", giving ")
    if g >= 0:
        gives = [x.strip() for x in rest[g + len(", giving "):].split(",")]
        rest = rest[:g]
    withs = []
    if rest.strip():
        if not rest.startswith(" with "):
            return None
        withs = [x.strip() for x in rest[len(" with "):].split(", with ")]
    return m["cite"], withs, gives


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _bind(item, names, argument):
    """A run's `with` item, `{input} as {expression}`, or what it gives, `{output}` or `{output} as {fact}` ->
    (the construct's name, the expression or the fact), split at the ` as ` whose left side is a name the construct
    run has, else at the first whose left side is a name and whose right side is FEEL or a name; None where none
    is."""
    if not argument and item in names:
        return item, item
    cuts = [(item[:m.start()].strip(), item[m.start() + 4:].strip()) for m in re.finditer(r'(?= as )', item)]
    fits = [(a, b) for a, b in cuts if _is_name(a) and b and (_feel(b) if argument else _is_name(b))]
    for a, b in fits:
        if a in names:
            return a, b
    if fits:
        return fits[0]
    return None if argument or not _is_name(item) else (item, item)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _for_each(text, names=None):
    """A loop over a list -> {item, list, order, fact, into, n, m}, split at the ` of ` whose left side is a name and
    whose list is FEEL, preferring, where the names known are given, the cut whose list reads with no name unknown;
    None for no loop in its form."""
    m = FOR_EACH.fullmatch(text)
    if not m:
        return None
    whole = m["rest"]
    cuts = list(reversed([k.start() for k in re.finditer(r' of ', whole)]))
    if names is not None:
        def resolves(cut):
            lst = whole[cut + 4:].split(", by ")[0].split(", gathering ")[0].split(", in ")[0].split(", at once")[0]
            return not any("no fact declares" in p for p in expressions.check(lst, dict(names))[1])
        cuts = [c for c in cuts if resolves(c)] + [c for c in cuts if not resolves(c)]
    for cut in cuts:
        item, rest, fact, into = whole[:cut].strip(), whole[cut + 4:], None, None
        g = GATHERING.fullmatch(rest)
        if g:
            rest, fact, into = g["rest"], g["fact"].strip(), g["into"].strip()
        order = next((o for o in (ANY_ORDER, LEFT_OPEN, AT_ONCE) if rest.endswith(", " + o)), None)
        if order:
            lst = rest[:-len(order) - 2].strip()
        else:
            k = rest.find(", by ")
            lst, order = (rest.strip(), None) if k < 0 else (rest[:k].strip(), rest[k + 2:].strip())
        if _is_name(item) and _feel(lst):
            return dict(item=item, list=lst, order=order, fact=fact, into=into, n=int(m["n"]), m=int(m["m"]))
    return None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _expression(rule, r, ln, text, known, found, bound=None):
    """A FEEL expression a step writes, judged with the facts the step may name in scope -> its kind."""
    names = dict(known)
    names.update(bound or {})
    kind, problems = expressions.check(text, names)
    for p in problems:
        found.append((rule, r, ln, f"{p}: {text}"))
    return kind


def _kind_name(kind):
    """A kind's name, a Facts record's `word` being FEEL's `string`."""
    name = kind if isinstance(kind, str) else kind[0] if isinstance(kind, tuple) else None
    return "string" if name == "word" else name


def _differs(a, b):
    """Whether two kinds, each known, differ: a list from a context, a number from a string, and so on."""
    x, y = _kind_name(a), _kind_name(b)
    return x is not None and y is not None and x not in ("function", "fn") and y not in ("function", "fn") and x != y


def _parts(text):
    """A step's text, its code spans blanked -> (its condition or None, [(each branch, where it starts)]). A
    comparison's condition is the longest text before a comma that FEEL reads as an expression."""
    if not text.startswith(COMPARISON_OPENING) or text.count(SEPARATOR_OF_BRANCHES) != 1:
        return None, [(text, 0)]
    head, second = text[len(COMPARISON_OPENING):].split(SEPARATOR_OF_BRANCHES)
    start = len(COMPARISON_OPENING)
    second_at = start + len(head) + len(SEPARATOR_OF_BRANCHES)
    cuts = [i for i in range(len(head)) if head.startswith(", ", i)]
    for i in reversed(cuts):
        if _feel(head[:i]):
            return head[:i], [(head[i + 2:], start + i + 2), (second, second_at)]
    if cuts:
        return head[:cuts[0]], [(head[cuts[0] + 2:], start + cuts[0] + 2), (second, second_at)]
    return head, [("", start + len(head)), (second, second_at)]


def _clause(branch, at):
    """A branch and where it starts -> (what it does, where that starts, how it ends: ('jump', n), ('end',) or
    ('next',))."""
    lead = len(branch) - len(branch.lstrip())
    text = branch.strip().rstrip(".")
    js = [j for j in jumps(text) if j[1]]
    if js and _ends_in_jump(text):
        body, end = text[:js[-1][2]], ("jump", js[-1][1])
    elif END_AT_TAIL.search(text):
        body, end = text[:len(text) - len(END_WORD)], ("end",)
    else:
        body, end = text, ("next",)
    body = body.strip().rstrip(",.").strip()
    body = re.sub(r'(?:,| and)\s*' + CONTINUE_WORD + r'$', "", body).strip()
    return ("" if body == CONTINUE_WORD else body), at + lead, end


def table_ready(table):
    """Whether an Algorithm's table is one its steps can be read from: headed Step and Action, each row as wide as its
    header; any other is reported by the checks of its form, each file's own."""
    header = table["header"]
    form = FORMS["Algorithm"][0]
    return header[:len(form)] == form and all(len(row) == len(header) for _, row in table["rows"])


def steps_of(table):
    """An Algorithm's table, numbered from 1 in order -> [(line, step, its text with code spans blanked, as written,
    condition, [(branch, body, body as written, end)])]."""
    out = []
    for k, (ln, row) in enumerate(table["rows"], 1):
        form, raw = _form_of(row[1]), row[1]
        cond, branches = _parts(form)
        done = []
        for b, at in branches:
            body, start, end = _clause(b, at)
            done.append((b, body, raw[start:start + len(body)], end))
        out.append((ln, k, form, raw, cond, done))
    return out


def io_items(values, key):
    """An Algorithm's Inputs or Output -> [(the item as written, the fact's name)], an Inputs item naming the record
    of another file read for its name."""
    out = []
    for item in [] if values.get(key, "none") == "none" else values[key].split("\n"):
        mm = READS_ITEM.fullmatch(item.strip())
        out.append((item.strip(), (mm.group(1) if mm and key == "Inputs" else item).strip()))
    return out


def _step_sets(form, done, bind, names=None):
    """What one step sets -> [(fact, kind, how)], the one reading of setting the checks share. `how` is "computed" for
    a computation setting a whole fact, "part" for one setting a part of it, "given" for a fact a run gives and
    "gathered" for the list a loop gathers. The kind is known for a given fact alone, and None for any other."""
    out = []
    loop = _for_each(form.strip().rstrip("."), names)
    if loop and loop["into"]:
        out.append((loop["into"], None, "gathered"))
    for _, body, raw, _ in done:
        s, b = _set(body, names), bind(raw)
        if s:
            out.append((s[0], None, "computed" if s[1] is None else "part"))
        if b:
            out += [(fact, kind, "given") for _, fact, kind in b["gives"]]
    return out


def _known_names(values, steps, facts, bind):
    """The facts an Algorithm knows outside its loops -> {name: kind}: its Inputs and its Output, its file's facts,
    and each fact a step sets whole, a run gives or a loop gathers."""
    base = {f: kind_of_type(t) for f, (t, _, _) in (facts or {}).items()}
    for key in ("Inputs", "Output"):
        for _, n in io_items(values, key):
            base.setdefault(n, None)
    # each split read again with the names the last reading found, until the names hold, so a fact whose name holds
    # ` to ` is known by the cut whose names resolve
    names = None
    for _ in range(len(steps) + 2):
        known = dict(base)
        for _, _, form, _, _, done in steps:
            for fact, kind, how in _step_sets(form, done, bind, names):
                if how != "part":
                    known.setdefault(fact, kind)
        if names is not None and set(known) == set(names):
            break
        names = known
    return known


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _unset_at_ends(steps, loops, wanted, bind, known):
    """-> [(line, step, the facts of `wanted` a path to an End of that step sets nowhere)]. What each step is surely
    reached with is what every way to it sets; a loop's body may take no pass, so what only it sets is never sure
    after the loop, but the list the loop gathers is. A computation setting a part replaces that part of the value a
    fact already holds, so it sets no fact whole."""
    reached, left, waiting = {1: set()}, {}, [1]

    def go(target, held):
        if not 1 <= target <= len(steps):
            return
        was = reached.get(target)
        now = held if was is None else was & held
        if now != was:
            reached[target] = now
            waiting.append(target)
    bodies = dict(loops)
    while waiting:
        step = waiting.pop()
        ln, _, form, _, _, done = steps[step - 1]
        left.pop(step, None)
        held = reached[step]
        within = max((lp["n"] for lp in bodies.values() if lp["n"] <= step <= lp["m"]), default=0)
        last = next((lp["m"] for lp in bodies.values() if lp["n"] == within), len(steps))
        if step in bodies:
            after = held | ({bodies[step]["into"]} if bodies[step]["into"] else set())
            go(step + 1, held)
            if bodies[step]["m"] < last or not within:
                go(bodies[step]["m"] + 1, after)
            continue
        for branch in done:
            after = held | {fact for fact, _, how in _step_sets(form, [branch], bind, known) if how != "part"}
            end = branch[3]
            if end[0] == "end":
                if wanted - after:
                    left[step] = (ln, step, left.get(step, (0, 0, set()))[2] | wanted - after)
            elif end[0] == "jump":
                go(int(end[1]) if end[1].isdigit() else 0, after)
            elif step < last:  # a body's last step takes the next pass, which reaches nothing with more than its first
                go(step + 1, after)
    return [left[step] for step in sorted(left)]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _algorithm(rule, r, line, values, table, steps, facts, bind, found):
    """An Algorithm's own checks, its runs bound by `bind` (a run as written -> its target and bindings, or None)
    -> ({step: whether it goes back}, the unit giving a step the names in scope there with their kinds)."""
    rows = table["rows"]
    for key in ("Inputs", "Output"):
        for item, n in io_items(values, key):
            if not _is_name(n):
                found.append((rule, r, line, f"an Inputs item that is neither a fact's name nor a name, a colon and a citation: {item}"
                              if key == "Inputs" else f"an Output item that is not a fact's name: {item}"))
    known = _known_names(values, steps, facts, bind)
    # each Output fact set on its paths, one its Inputs also name holding, where none sets it, what it was given
    made = {fact for _, _, form, _, _, done in steps for fact, _, _ in _step_sets(form, done, bind, known)}
    inputs = {n for _, n in io_items(values, "Inputs")}
    for item, n in io_items(values, "Output"):
        if n not in made and n not in inputs:
            found.append((rule, r, line, f"an Output fact nothing sets: {item}"))
    loops = [(step, _for_each(form.strip().rstrip("."), known)) for _, step, form, _, _, _ in steps]
    loops = [(step, lp) for step, lp in loops if lp]
    wanted = {n for _, n in io_items(values, "Output")} & made - inputs
    for ln, step, facts_left in _unset_at_ends(steps, loops, wanted, bind, known):
        found += [(rule, r, ln, f"an End reached with an Output fact unset: {fact}, step {step}") for fact in sorted(facts_left)]
    # each loop's body: the steps after it, to its last, inside any loop holding it, never the table's last step
    for step, lp in loops:
        if lp["n"] != step + 1 or lp["m"] < lp["n"] or lp["m"] >= len(rows):
            found.append((rule, r, steps[step - 1][0], f"a loop's body not the steps after it, ending before the last step: step {step}"))
    for a, la in loops:
        for b, lb in loops:
            if a < b <= la["m"] < lb["m"]:
                found.append((rule, r, steps[b - 1][0], f"a loop's body reaching past the body holding it: step {b}"))
    # each loop's item, judged outermost first with the items of the loops holding it in scope
    items = {}

    def scope_at(step):
        s = dict(known)
        for lstep, lp in loops:
            if lp["n"] <= step <= lp["m"] and lstep in items:
                s[items[lstep][0]] = items[lstep][1]
        return s
    for step, lp in loops:
        ln = steps[step - 1][0]
        kind = _expression(rule, r, ln, lp["list"], scope_at(step), found)
        if kind is not None and not (isinstance(kind, tuple) and kind[0] == "list"):
            found.append((rule, r, ln, f"a loop over what is no list: {lp['list']}"))
        items[step] = (lp["item"], kind[1] if isinstance(kind, tuple) and kind[0] == "list" else None)
        if lp["into"] and known.get(lp["into"]) is not None and _kind_name(known[lp["into"]]) != "list":
            found.append((rule, r, ln, f"a loop gathering into a fact that holds no list: {lp['into']}"))
        if lp["order"] is None or lp["order"] not in (ANY_ORDER, LEFT_OPEN, AT_ONCE) and not all(
                ORDER_KEY.fullmatch(k.strip()) for k in lp["order"].split(", then ")):
            found.append((rule, r, ln, f"a loop's order not written `by` an expression and `ascending` or `descending`, `{ANY_ORDER}`, `{LEFT_OPEN}` or `{AT_ONCE}`: step {step}"))
        elif lp["order"] not in (ANY_ORDER, LEFT_OPEN, AT_ONCE):
            for k in lp["order"].split(", then "):
                _expression(rule, r, ln, ORDER_KEY.fullmatch(k.strip())["expr"], scope_at(step), found, {lp["item"]: items[step][1]})
        # a pass at once sets only its item and what it gathers: by a computation, a run or a loop it holds
        if lp["order"] == AT_ONCE:
            for ln2, s2, form2, _, _, done in steps[lp["n"] - 1:lp["m"]]:
                for f in [fact for fact, _, _ in _step_sets(form2, done, bind, known)]:
                    if f not in (lp["item"], lp["fact"]):
                        found.append((rule, r, ln2, f"a pass at once setting a fact other than its item and what it gathers: {f}"))
    back_at = {}
    for ln, step, form, raw, cond, done in steps:
        scope = scope_at(step)
        comparison = form.startswith(COMPARISON_OPENING)
        if comparison and form.count(SEPARATOR_OF_BRANCHES) != 1:
            found.append((rule, r, ln, f"a comparison not written in its form: step {step}"))
            back_at[step] = False
            continue
        _jump_form(rule, r, ln, form, raw, found)
        if not comparison and SEPARATOR_MARK in form:
            found.append((rule, r, ln, f"a comparison's `{SEPARATOR_MARK}` in a step that is no comparison: step {step}"))
        loop = _for_each(form.strip().rstrip("."), known)
        if not loop and form.startswith("For each"):
            found.append((rule, r, ln, f"a loop over a list not written in its form: step {step}"))
            back_at[step] = False
            continue
        if comparison:
            kind = _expression(rule, r, ln, cond, scope, found)
            if kind is not None and kind != "boolean":
                found.append((rule, r, ln, f"a comparison's condition giving no yes or no: {cond}"))
        for b, body, braw, end in done:
            tail = b.rstrip(". ")
            if any(j[1] for j in jumps(b)) and not _ends_in_jump(b) or END.search(b) and not END_AT_TAIL.search(tail):
                found.append((rule, r, ln, f"a jump or an End that does not end its branch: step {step}"))
            # an End with words after it, outside a computation's or a run's own FEEL
            if not body.startswith(("Set ", "Run ")) and END_WITH.search(b):
                found.append((rule, r, ln, f"an End with words after it, a result set before it instead: step {step}"))
            if comparison and body.startswith("For each"):
                found.append((rule, r, ln, f"a loop folded into a comparison's branch: step {step}"))
            elif not loop:
                _action(rule, r, ln, step, body, braw, scope, bind, found)
        # a value a condition chooses: one computation, FEEL's if then else
        if comparison:
            sets = [_set(body, known) for _, body, _, _ in done]
            bodies = [body for _, body, _, _ in done]
            ends = [end for _, _, _, end in done]
            facts_set = {s[0] for s in sets if s}
            only_set = all(s or not body for s, body in zip(sets, bodies)) and len(facts_set) == 1
            if only_set and ends[0] == ends[1]:
                found.append((rule, r, ln, f"a comparison whose only work is setting one fact, an if then else: step {step}"))
        for target in [j[1] for j in jumps(form) if j[1]]:
            if not target.isdigit() or not 1 <= int(target) <= len(rows):
                found.append((rule, r, ln, f"a jump to a step the table does not hold: {target}"))
                continue
            t = int(target)
            if t <= step and not comparison:
                found.append((rule, r, ln, f"a step that is no comparison going back: step {step}"))
            for _, lp in loops:
                if lp["n"] <= step <= lp["m"] and not lp["n"] <= t <= lp["m"]:
                    found.append((rule, r, ln, f"a jump out of a loop's body: step {step} to step {t}"))
                elif lp["n"] <= t <= lp["m"] and not lp["n"] <= step <= lp["m"]:
                    found.append((rule, r, ln, f"a jump into a loop's body from outside it: step {step} to step {t}"))
        back = [b for b, _, _, _ in done if any(j[1] and j[1].isdigit() and int(j[1]) <= step for j in jumps(b))]
        if comparison and back and len(back) == len(done):
            found.append((rule, r, ln, f"a comparison going back on every branch, with none going forward: step {step}"))
        back_at[step] = bool(back)
        if step == len(rows):
            for b, _, _, _ in done:
                if not (b.rstrip(". ").endswith(END_WORD) or jumps(b)):
                    found.append((rule, r, ln, "a last step, or a branch of it, that neither ends nor jumps"))
    return back_at, scope_at


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _action(rule, r, ln, step, body, raw, known, bind, found):
    """A branch's or a step's action: a computation, a run, work in words, or nothing; a value written to a fact, a
    part or an Input of the kind it holds."""
    if not body:
        return
    if body.startswith("Set "):
        s = _set(body, known)
        if not s:
            found.append((rule, r, ln, f"a computation not written `Set` a fact or its part `to` a FEEL expression: step {step}"))
            return
        target_kind = known.get(s[0])
        if s[1]:
            # a part set by FEEL's context put: each step of its path a name, none of them reaching through a list
            steps_of_path = s[1].split(".")
            if not all(_is_name(p.strip()) for p in steps_of_path):
                found.append((rule, r, ln, f"a part set by a path that is not names joined by `.`: {s[0]}.{s[1]}"))
                target_kind = None
            elif any(_kind_name(expressions.check(".".join([s[0]] + steps_of_path[:k]), known)[0]) == "list"
                     for k in range(len(steps_of_path))):
                found.append((rule, r, ln, f"a part set through a list, which FEEL's context put does not reach: {s[0]}.{s[1]}"))
                target_kind = None
            else:
                target_kind = _expression(rule, r, ln, f"{s[0]}.{s[1]}", known, found)
        kind = _expression(rule, r, ln, s[2], known, found)
        if _differs(kind, target_kind):
            found.append((rule, r, ln, f"a value of another kind than the fact or part it is written to: step {step}"))
    elif re.match(r'(?i)set\b', body):
        found.append((rule, r, ln, f"a computation not written `Set` a fact or its part `to` a FEEL expression: step {step}"))
    elif body.startswith("Run "):
        b = bind(raw)
        if not b:
            found.append((rule, r, ln, f"a run not written `Run`, a citation, its arguments and the facts it gives: step {step}"))
            return
        for name, expr, kind_wanted in b["withs"]:
            kind = _expression(rule, r, ln, expr, known, found)
            if _differs(kind, kind_wanted):
                found.append((rule, r, ln, f"an argument of another kind than the Input it gives: {name}"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
def algorithm_findings(text_of, found, sections, strip_fences, citation, resolve):
    """Each Algorithm checked whole, once, across files: its own forms, by `_algorithm`; a
    Runs When referring to each construct that runs it, and no other; work running no construct; a run citing an Algorithm
    or a Decision Table, its arguments naming what that construct takes, each one it takes given or known, and giving
    only what it gives; and a Terminates cell where a step goes back or a run recurs, and only there, judged on one
    graph of what runs what. `citation` and `resolve` are the reference check's own."""
    rule = f"{RULE} § Algorithm"
    decls, facts_in, places, beneath = {}, {}, set(), nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        places.update((r, lineage) for lineage in secs)
        facts_in[r] = facts_of(fact_records(live, secs))
        for line, name, fields, tables, lineage in placed_declarations(live, secs):
            decls[(r, lineage)] = (line, name, dict((k, v) for _, k, v in fields), tables)

    def kinds_in(r, names):
        return {n: kind_of_type(facts_in.get(r, {})[n][0]) if n in facts_in.get(r, {}) else None for n in names}

    def takes(key):
        """The facts a construct run takes and those it gives -> ({name: kind}, {name: kind}): an Algorithm's Inputs
        and Output; a Decision Table's as table_takes and table_gives have them."""
        r = key[0]
        _, name, values, tables = decls[key]
        if name == "Algorithm":
            return (kinds_in(r, [n for _, n in io_items(values, "Inputs")]),
                    kinds_in(r, [n for _, n in io_items(values, "Output")]))
        if not tables:
            return {}, {}
        return kinds_in(r, table_takes(values, tables[0], facts_in.get(r, {}))), kinds_in(r, table_gives(values, tables[0]))

    def bind_in(r):
        def bind(raw):
            run = _run(raw)
            if not run:
                return None
            key = named_whole(run[0], r, RUN_KINDS, decls, beneath, resolve)
            target = decls.get(key)
            out = dict(cite=run[0], key=key, kind=target[1] if target else None, withs=[], gives=[], unbound=[])
            if not target or target[1] not in RUN_KINDS:
                out["gives"] = [(g, g, None) for g in run[2]]
                return out
            ins, outs = takes(key)
            for item in run[1]:
                b = _bind(item, ins, True)
                if b:
                    out["withs"].append((b[0], b[1], ins.get(b[0])))
                else:
                    out["unbound"].append(item)
            for item in run[2]:
                b = _bind(item, outs, False) or (item, item)
                out["gives"].append((b[0], b[1], outs.get(b[0])))
            return out
        return bind

    # every Algorithm's steps, read once
    algos, unread = {}, set()
    for key, (line, name, values, tables) in decls.items():
        if name != "Algorithm":
            continue
        if not tables or not table_ready(tables[0]):
            unread.add(key)
            continue
        rows = tables[0]["rows"]
        if not extends(values) and [row[0] for _, row in rows] != [str(n) for n in range(1, len(rows) + 1)]:
            found.append((rule, key[0], tables[0]["line"], "steps not numbered from 1 in order"))
            unread.add(key)
            continue
        algos[key] = steps_of(tables[0])

    # what runs what: an Algorithm's run of a construct, a Decision Table's computed cell citing one; and the
    # constructs running an Algorithm: those, a State Machine's Effect and a state's work
    edges, runners = {}, {}
    for key, steps in algos.items():
        bind = bind_in(key[0])
        for _, step, _, _, _, done in steps:
            for _, body, braw, _ in done:
                b = bind(braw) if body.startswith("Run ") else None
                if b and b["kind"] in RUN_KINDS:
                    edges.setdefault(key, set()).add(b["key"])
                    if b["key"] != key:
                        runners.setdefault(b["key"], set()).add(key)
    for key, (line, name, values, tables) in decls.items():
        cells = []
        if name == "State Machine" and len(tables) == 2:
            if "Description" in tables[0]["header"]:
                d = tables[0]["header"].index("Description")
                cells += [row[d] for _, row in tables[0]["rows"] if d < len(row)]
            if "Effect" in tables[1]["header"]:
                e = tables[1]["header"].index("Effect")
                cells += [row[e] for _, row in tables[1]["rows"] if e < len(row)]
        elif name == "Decision Table" and tables:
            for col in computed_columns(values, tables[0]):
                i = tables[0]["header"].index(col)
                cells += [row[i] for _, row in tables[0]["rows"] if i < len(row)]
        elif name == "DAG" and tables and "Work" in tables[0]["header"]:
            w = tables[0]["header"].index("Work")
            cells += [row[w] for _, row in tables[0]["rows"] if w < len(row)]
        for cell in cells:
            for c in citation.findall(cell):
                target = named_whole(c, key[0], RUN_KINDS, decls, beneath, resolve)
                if target != key and decls.get(target, (0, ""))[1] in RUN_KINDS:
                    if decls[target][1] == "Algorithm":
                        runners.setdefault(target, set()).add(key)
                    if name == "Decision Table":
                        edges.setdefault(key, set()).add(target)

    def reaches(a, goal, seen):
        for b in sorted(edges.get(a, ())):
            if b == goal or b not in seen and (seen.add(b) or reaches(b, goal, seen)):
                return True
        return False

    for key, steps in algos.items():
        r = key[0]
        line, _, values, tables = decls[key]
        if extends(values):
            continue
        table = tables[0]
        bind = bind_in(r)
        # a fact its Inputs cite from another file, typed by its record as a fact its file declares is
        cited = {n: READ_FACT(r, CITATION.findall(item)[0], n) for item, n in io_items(values, "Inputs")
                 if READ_FACT and READS_ITEM.fullmatch(item) and len(CITATION.findall(item)) == 1}
        own = with_reads(facts_in.get(r, {}), {n: d for n, d in cited.items() if d})
        back_at, scope_at = _algorithm(rule, r, line, values, table, steps, own, bind, found)
        # a Precision: the significant digits each operation keeps, a whole number above zero
        if "Precision" in values and not (re.fullmatch(r'[1-9]\d*', values["Precision"]) and int(values["Precision"]) < 34):
            found.append((rule, r, line, f"a Precision that is no whole number above zero and below FEEL's 34: {values['Precision']}"))
        # a Rounding Mode: one DMN's rounding functions round as, or a fact the Algorithm knows whose Values lie among them
        mode = values.get("Rounding Mode")
        if mode is not None and mode not in ROUNDING_MODES:
            named = [n for _, n in io_items(values, "Inputs")] + list(facts_in.get(r, {}))
            record = own.get(mode)
            if mode not in named:
                found.append((rule, r, line, f"a Rounding Mode that is neither a mode nor a fact the Algorithm knows: {mode}"))
            elif record and (record[1] == "none" or not set(re.findall(r'"([^"]*)"', record[1])) <= set(ROUNDING_MODES)):
                found.append((rule, r, line, f"a Rounding Mode naming a fact whose Values hold no mode: {mode}"))
        if "Runs When" in values:
            found += [(rule, r, ln, message) for ln, message in runs_when_findings(
                key, line, values["Runs When"], runners.get(key, set()), decls, beneath, citation, resolve, unread)]
        ti = table["header"].index("Terminates") if "Terminates" in table["header"] else None
        for ln, step, form, raw, cond, done in steps:
            recurs = False
            for _, body, braw, _ in done:
                b = bind(braw) if body.startswith("Run ") else None
                if not b:
                    # work naming an Algorithm or a Decision Table whole runs it, in no run's form; a part's
                    # reference names a step or a row, and runs nothing
                    if body and not body.startswith(("Set ", "Run ", "For each")):
                        for c in citation.findall(braw):
                            if decls.get(named_whole(c, r, RUN_KINDS, decls, beneath, resolve), (0, ""))[1] in RUN_KINDS:
                                found.append((rule, r, ln, f"work running a construct, a run not written in its form: {c}"))
                    continue
                if b["kind"] not in RUN_KINDS:
                    if b["kind"] or not b["key"] or b["key"] in places:
                        found.append((rule, r, ln, f"a run citing no Algorithm or Decision Table: {b['cite']}"))
                    continue
                recurs = recurs or b["key"] == key or reaches(b["key"], key, set())
                ins, outs = takes(b["key"])
                named = {n for n, _, _ in b["withs"]}
                for item in b["unbound"]:
                    found.append((rule, r, ln, f"a run naming as an argument no Input the construct run takes: {item}"))
                for n in sorted(n for n in named if n not in ins):
                    found.append((rule, r, ln, f"a run naming as an argument no Input the construct run takes: {n}"))
                for n in sorted(n for n in ins if n not in named and n not in scope_at(step)):
                    found.append((rule, r, ln, f"a run leaving an Input the construct run takes neither given nor known: {n}"))
                for out, fact, kind in b["gives"]:
                    if out not in outs:
                        found.append((rule, r, ln, f"a run giving a fact the construct run does not give: {out}"))
                    elif _differs(kind, scope_at(step).get(fact)):
                        found.append((rule, r, ln, f"a run giving a value of another kind than the fact it is written to: {fact}"))
            # a Terminates cell where a step goes back or a run recurs, and only there
            cell = table["rows"][step - 1][1][ti].strip() if ti is not None else NONE_CELL
            if cell == NONE_CELL:
                if back_at.get(step):
                    found.append((rule, r, ln, f"a step going back with no Terminates cell saying why it ends: step {step}"))
                elif recurs:
                    found.append((rule, r, ln, f"a run recurring with no Terminates cell saying why it ends: step {step}"))
            elif not (back_at.get(step) or recurs):
                found.append((rule, r, ln, f"a Terminates cell on a step that neither goes back nor recurs: step {step}"))
            elif CITATION.fullmatch(cell):
                # the Constraint its end rests on, one some construct enforces
                target = decls.get(resolve(CITATION.fullmatch(cell).group(1), r))
                if not target or target[1] != "Constraint" or not target[3]:
                    found.append((rule, r, ln, f"a Terminates cell citing no Constraint: {cell}"))
                    continue
                sel = re.search(r'\[Name: ([^\]]+)\]', cell)
                off = 1 if target[3][0]["header"][:1] == ["Name"] else 0
                for _, crow in target[3][0]["rows"]:
                    if (not sel or off and crow[0] == sel.group(1).strip()) and len(crow) > off + 2 \
                            and NOTHING_ENFORCES.match(_form_of(crow[off + 2])):
                        found.append((rule, r, ln, f"a Terminates cell citing a Constraint nothing enforces: {cell}"))
                        break
            else:
                # the number that shrinks with each pass, as FEEL computes it
                kind = _expression(rule, r, ln, cell, scope_at(step), found)
                if kind is not None and kind != "number":
                    found.append((rule, r, ln, f"a Terminates cell giving no number: step {step}"))
        if ti is not None and all(row[ti] == NONE_CELL for _, row in table["rows"]):
            found.append((rule, r, table["line"], "a Terminates column every cell of which is none"))


# ---------------------------------------------------------------- Constraint

# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form
# a Spec of Record address of a section, for the checks to search a text by, its span and its form read by the one reading
class _Citations:
    """A Spec of Record address of a section in its code span, the span and the address's form each as the one reading reads
    them; read as a pattern is, its text group 1."""

    class _Match:
        def __init__(self, m):
            self._m = m

        def group(self, n=0):
            return self._m.group(0) if n == 0 else self._m.group(2)

        def start(self, n=0):
            return self._m.start(0 if n == 0 else 2)

        def end(self, n=0):
            return self._m.end(0 if n == 0 else 2)

        def span(self, n=0):
            return (self.start(n), self.end(n))

    @staticmethod
    def _cites(m):
        """Whether a code span holds a Spec of Record address of a section of a Markdown file, the same file's among them: a whole
        file's address is no section's, and a place in a file of code is no section of a spec."""
        c = reading.parse_citation(m.group(2)) if m else None
        return c is not None and bool(c.lineage) and (not c.file or c.file.endswith(".md"))

    def finditer(self, text):
        return (self._Match(m) for m in reading.SPAN.finditer(text) if self._cites(m))

    def findall(self, text):
        return [m.group(1) for m in self.finditer(text)]

    def search(self, text):
        return next(self.finditer(text), None)

    def fullmatch(self, text):
        m = reading.SPAN.fullmatch(text)
        return self._Match(m) if self._cites(m) else None

    def sub(self, repl, text):
        return reading.SPAN.sub(lambda m: (repl(self._Match(m)) if callable(repl) else repl) if self._cites(m) else m.group(0), text)

    def match(self, text):
        m = reading.SPAN.match(text)
        return self._Match(m) if self._cites(m) else None


CITATION = _Citations()
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
# an Enforced By whose value is that nothing keeps the rule, `nothing:` and words; the one copy of the form
NOTHING_ENFORCES = re.compile(r'nothing: \S')


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
# when a rule holds, as its Applies To writes it: `always`, or `after` or `before` a reference to an operation; the
# one copy of the form
APPLIES_TO = re.compile(r'always|(?P<when>after|before) (?P<cite>`[^`]+`)')
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# a record section, which states no operation: its records under **Records:**
RECORDS_FIELD = "**Records:**"


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
def constraint_findings(text_of, found, warned, sections, strip_fences, citation, resolve):
    """Each Constraint checked once, across files, its references resolved: each Reads item in its form; each rule a
    FEEL boolean judged with the facts in scope; an Applies To in one of its forms, referring to an operation whole; and an
    Enforced By that is references joined by `and`, or `nothing:` and words, the latter appended to `warned`, never to
    `found`. The facts in scope are the file's own, those its Reads cites and those of what the rule holds after or
    before: an Algorithm, the one a transition's effect runs, or a DAG. `citation` and `resolve` are the citation
    check's own."""
    rule = f"{RULE} § Constraint"
    decls, facts_in, record_secs, beneath = {}, {}, set(), nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        lines = live.split(chr(10))
        record_secs.update((r, lineage) for lineage, (h, end) in secs.items()
                           if any(l.strip() == RECORDS_FIELD for l in lines[h:end]))
        facts_in[r] = facts_of(fact_records(live, secs))
        for line, name, fields, tables, lineage in placed_declarations(live, secs):
            decls[(r, lineage)] = (line, name, dict((k, v) for _, k, v in fields), tables)

    def kinds_in(r, names):
        return {n: kind_of_type(facts_in.get(r, {})[n][0]) if n in facts_in.get(r, {}) else None for n in names}

    def io_of(key, when, names):
        """The facts the Algorithm at `key` takes, and gives where `when` is after, added to `names`."""
        target = decls.get(key)
        if not target or target[1] != "Algorithm":
            return
        for k in ["Inputs"] + (["Output"] if when == "after" else []):
            for _, n in io_items(target[2], k):
                names.setdefault(n, kinds_in(key[0], [n])[n])

    def dag_io(dkey, when, names, seen=()):
        """What a rule `before` the DAG at `dkey` reads, what its first tasks' work takes, and `after` it, what its
        tasks' work takes and gives, an Algorithm's, a Decision Table's or a nested DAG's, added to `names`."""
        target = decls.get(dkey)
        if not target or target[1] != "DAG" or not target[3] or dkey in seen:
            return
        header = target[3][0]["header"]
        if "Work" not in header or "Depends On" not in header:
            return
        w, di = header.index("Work"), header.index("Depends On")
        for _, row in target[3][0]["rows"]:
            if max(w, di) >= len(row) or (when == "before" and row[di] != "none"):
                continue
            c = citation.search(row[w])
            k = named_whole(c.group(1), dkey[0], WORK_KINDS, decls, beneath, resolve) if c else None
            t = decls.get(k)
            if not t:
                # work done outside the specs gives what it leaves, `none, leaving {fact}, {fact}`
                for n in (_leaves(row[w]) or set()) if when == "after" else set():
                    names.setdefault(n, kinds_in(dkey[0], [n])[n])
                continue
            if t[1] == "Algorithm":
                io_of(k, when, names)
            elif t[1] == "Decision Table" and t[3]:
                given = table_gives(t[2], t[3][0]) if when == "after" else []
                for n in table_takes(t[2], t[3][0], facts_in[k[0]]) + given:
                    names.setdefault(n, kinds_in(dkey[0], [n])[n] or kinds_in(k[0], [n])[n])
            elif t[1] == "DAG":
                dag_io(k, when, names, seen + (dkey,))

    def effect_of(key, cite):
        """The citation a transition's Effect cell holds, the transition named by `[Transitions.Name: …]` in `cite`, or by
        `[Name: …]`, which the reference check reports outside the application specs, or None."""
        _, _, _, tables = decls[key]
        m = re.search(r'\[(?:Transitions\.)?Name: ([^\]]+)\]', cite)
        if not m or len(tables) < 2 or "Effect" not in tables[1]["header"]:
            return None
        header = tables[1]["header"]
        for _, row in tables[1]["rows"]:
            if row[0].strip() == m.group(1).strip() and len(row) == len(header):
                c = citation.search(row[header.index("Effect")])
                return c.group(0) if c else None
        return None

    for (r, lineage), (line, name, values, tables) in sorted(decls.items()):
        if name != "Constraint" or not tables or extends(values):
            continue
        table = tables[0]
        header = table["header"]
        off = 1 if header[:1] == ["Name"] else 0
        # a closing Why column is the table's form, as construct_findings admits it, so the rules beside it are read;
        # each row's rule, Applies To and Enforced By stand where they stood, read by position from off
        form = header[off:-1] if header[-1:] == [WHY_COLUMN] else header[off:]
        if form != FORMS["Constraint"][0]:
            continue  # its form is the declaring check's to report
        read, bad = construct_reads(r, values)
        for item in bad:
            found.append((rule, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
        scope = _kinds(with_reads(facts_in.get(r, {}), read))
        for ln, row in table["rows"]:
            if len(row) != len(header):
                continue
            text, applies, enforced = row[off], row[off + 1], row[off + 2]
            names = dict(scope)
            m = APPLIES_TO.fullmatch(applies.strip())
            if not m:
                found.append((rule, r, ln, f"an Applies To that is neither `always` nor `after` or `before` a reference: {applies}"))
            elif m["cite"] and not citation.fullmatch(m["cite"]):
                found.append((rule, r, ln, f"an Applies To referring to a whole file, no operation: {m['cite']}"))
            elif m["cite"]:
                whole = named_whole(m["cite"], r, ("Algorithm", "DAG"), decls, beneath, resolve)
                key = whole or resolve(m["cite"].strip("`"), r)
                target = decls.get(key)
                # a reference resolving to no section is the reference checks' to report; a section declaring no
                # construct is an operation its own text states, read with the file's facts alone
                if key in record_secs:
                    found.append((rule, r, ln, f"an Applies To referring to a record section, which states no operation: {m['cite']}"))
                elif target and target[1] == "Algorithm" and not whole:
                    found.append((rule, r, ln, f"an Applies To referring to a step of an Algorithm, not the Algorithm: {m['cite']}"))
                elif target and target[1] == "DAG" and not whole:
                    found.append((rule, r, ln, f"an Applies To referring to a task of a DAG, not the DAG: {m['cite']}"))
                elif target and target[1] == "DAG":
                    dag_io(key, m["when"], names)
                elif target and target[1] not in ("Algorithm", "State Machine"):
                    found.append((rule, r, ln, f"an Applies To referring to what is no operation, {_a(target[1])}: {m['cite']}"))
                elif target and target[1] == "State Machine" and not re.search(r"\[(?:Transitions\.)?Name:", m["cite"]):
                    found.append((rule, r, ln, f"an Applies To referring to a State Machine and no transition of it: {m['cite']}"))
                elif target and target[1] == "State Machine":
                    effect = effect_of(key, m["cite"])
                    if effect:
                        io_of(named_whole(effect, key[0], RUN_KINDS, decls, beneath, resolve), m["when"], names)
                elif target:
                    io_of(key, m["when"], names)
            kind, problems = expressions.check(text, names)
            for problem in problems:
                found.append((rule, r, ln, f"a rule: {problem}"))
            if kind not in (None, "boolean") and not problems:
                found.append((rule, r, ln, f"a rule giving no yes or no, a {_kind_name(kind)}: {text}"))
            form = _form_of(enforced)
            if NOTHING_ENFORCES.match(form):
                warned.append((rule, r, ln, f"a rule nothing keeps, its Enforced By opening `nothing:`: {text}"))
            elif re.match(r'(?i)\s*nothing\b', form):
                found.append((rule, r, ln, f"an Enforced By opening `nothing` in other than `nothing:` and words: {enforced}"))
            elif not citation.search(enforced):
                found.append((rule, r, ln, "a rule stated but enforced nowhere: its Enforced By refers to nothing"))
            elif citation.sub(" ", enforced).replace("`", "").split() != ["and"] * (len(citation.findall(enforced)) - 1):
                found.append((rule, r, ln, f"an Enforced By that is neither references joined by `and` nor `nothing:` and words: {enforced}"))


# ---------------------------------------------------------------- a Name column, present where it is referred to

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Declared Construct
def held_in_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A Held In, a list, gives an item for each table its construct's form
    gives, in that order, each a fact's name, a colon and the citation of the Facts record declaring it, whose Type
    is a list of a context whose entries are named as that table's columns; an Extends cites a construct of the
    same kind. `citation` and `resolve` are the reference check's own."""
    records, kinds = {}, {}
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        for lineage, span in secs.items():
            if lineage.rsplit(" § ", 1)[-1] == FACTS_SECTION:
                for _, name, d in fact_records(live, {lineage: span}):
                    records[(r, lineage, name)] = d.get("Type", "")
        for _, name, _, _, lineage in placed_declarations(live, secs):
            kinds[(r, lineage)] = name
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in declarations(strip_fences(body), sections(body)):
            values = dict((k, v) for _, k, v in fields)
            held, ext = values.get("Held In"), values.get("Extends")
            if held not in (None, "none") and "Configured Construct" in DEFINITIONS.get(name, (None, (), ()))[2]:
                items = [i.strip() for i in held.split("\n") if i.strip()]
                if name in FORMS and len(items) != len(FORMS[name]):
                    found.append((CONFIGURED, r, line, f"a Held In giving {len(items)} items for a construct of {len(FORMS[name])} tables"))
                for item, table in zip(items, tables):
                    mm, cites = READS_ITEM.fullmatch(item), citation.findall(item)
                    named = re.search(r'\[Name: ([^\]]+)\]', item)
                    if not mm or len(cites) != 1 or not named or named.group(1).strip() != mm.group(1).strip():
                        found.append((CONFIGURED, r, line, f"a Held In item that is not a fact's name, a colon and the citation of its Facts record: {item}"))
                        continue
                    path, section = resolve(cites[0], r)
                    typ = records.get((path, section, mm.group(1).strip()))
                    if typ is None:
                        found.append((CONFIGURED, r, line, f"a Held In item citing no Facts record: {item}"))
                        continue
                    m = re.fullmatch(r'list<context<(.*)>>', typ.strip())
                    if not m:
                        found.append((CONFIGURED, r, line, f"a Held In fact whose Type is no list of a context: {mm.group(1).strip()}"))
                        continue
                    entries = [e.split(":")[0].strip() for e in _split_entries(m.group(1))]
                    if entries != table["header"]:
                        found.append((CONFIGURED, r, line, f"a Held In fact whose context's entries are not the table's columns: {entries} against {table['header']}"))
            if ext not in (None, "none"):
                cites = citation.findall(ext)
                if len(cites) != 1 or "[" in cites[0] or citation.sub("", ext).strip():
                    found.append((DECLARED_RULE, r, line, f"an Extends that is not one citation of a construct's section: {ext}"))
                    continue
                kind = kinds.get(resolve(cites[0], r))
                if kind is None:
                    found.append((DECLARED_RULE, r, line, f"an Extends citing no construct: {ext}"))
                elif kind != name:
                    found.append((DECLARED_RULE, r, line, f"an Extends citing {_a(kind)}, not {_a(name)}: {ext}"))


def _split_entries(text):
    """A context type's entries, split on the commas at its top level."""
    out, depth, cur = [], 0, ""
    for ch in text:
        if ch in "<([{":
            depth += 1
        elif ch in ">)]}":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct § Part Identifier
def name_column_findings(text_of, cited, found, sections, strip_fences):
    """A table opens with a Name column exactly where a part
    of it is referred to from outside its construct's section. `cited` holds the (path, lineage) pairs a
    part's reference by Name resolved to."""
    for r, body in text_of.items():
        live = strip_fences(body)
        for line, name, fields, tables, lineage in declarations(live, sections(body)):
            named = any(t["header"][:1] == ["Name"] for t in tables)
            if named and (r, lineage) not in cited:
                found.append((PART_IDENTIFIER, r, line, f"a Name column no reference from outside its section names a part by: § {lineage}"))


# ---------------------------------------------------------------- candidates for the reading audit

# @canon-spec specs/methodology/modeling-constructs.md § Constructs
# a construct's tables known by their leading columns, so one written in an earlier form is found too
LEADS = (("State", "Description"), ("From", "To"), ("Task", "Work"), ("Step", "Action"), ("Constraint", "Applies To"))


def construct_candidates(files, sections, strip_fences):
    import search
    return search.construct_candidates(files, sections, strip_fences)


def _choice_against_a_fact(transitions):
    """Whether an exclusive choice's guard compares a fact with another or is in another of FEEL's forms, which the
    script sets aside."""
    off = 1 if transitions["header"][:1] == ["Name"] else 0
    return any(symbolic(c) for rows in _choice_groups(transitions, off).values() if len(rows) > 1
               for _, text in rows for c in (guard(text) or {}).values())


def _against_a_fact(fields, table):
    """Whether a Decision Table holds a cell testing against a fact, or in another of FEEL's forms, which the script
    sets aside."""
    header = table["header"]
    values = dict((k, v) for _, k, v in fields)
    conds = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
    idx = [header.index(c) for c in conds if c in header]
    return any(symbolic(feel(row[k])) for _, row in table["rows"] for k in idx)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
def _kinds_named_only_here(fields, table, facts):
    """Each condition whose values are words named only in its table, in its Input Values item or, with none, in its
    cells alone: no question, no fact a Facts record declares, no closed set cited, no number, date or range. Whether
    its values hold every kind of case no check can tell, however the table's completeness is settled."""
    header = table["header"]
    values = dict((k, v) for _, k, v in fields)
    conds = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
    given = values.get("Input Values", "")
    items = {k.strip(): v for k, _, v in (item.lstrip("- ").partition(":") for item in given.split("\n")) if v}
    named = _named(given)
    out = []
    for h in conds:
        if h.endswith("?") or h in facts or h not in header:
            continue
        if h in items:
            if CITATION.search(items[h]):
                continue
            tests = (named.get(h) or (False, []))[1]
        else:
            k = header.index(h)
            tests = [t for _, row in table["rows"] if len(row) > k for t in feel(row[k])[1] if t != ("any",)]
        if tests and all(t[0] == "is" and t[-1] == "word" for t in tests):
            out.append(h)
    return out


def _settled(fields, table, facts=None):
    """Whether a Decision Table's coverage is decided or settled: its values for every condition, an Input
    Values item, a question's true and false or a Facts record's Values, a Default Output, a hit policy taking every row
    a case matches, a row testing no condition, or, with one condition, a not(…) row whose excluded values the other
    rows match."""
    header = table["header"]
    off = 1 if header[:1] == ["Name"] else 0
    values = dict((k, v) for _, k, v in fields)
    if "Conditions" not in values:
        return True  # its missing Conditions field is reported, and there is nothing to read
    conds = [c.strip() for c in values["Conditions"].split(",")]
    if any(c not in header for c in conds):
        return False
    # a condition's values decide coverage, and a Default Output or a hit policy taking every row settles it
    domains = domains_of(header, [header.index(c) for c in conds], values, facts or {})
    if _has_default(values) or multi_hit(values.get("Hit Policy", "Unique")) or all(c in domains for c in conds):
        return True
    idx = [header.index(c) for c in conds]
    rows = [[feel(row[k]) for k in idx] for _, row in table["rows"]]
    if any(all(c == (False, [("any",)]) for c in row) for row in rows):
        return True
    # with one condition and a not(…) row, every value the cells name, and one none names, is matched
    if len(idx) == 1 and any(row[0][0] for row in rows):
        return all(any(matches(row[0], x) for row in rows) for x in _points(*[row[0] for row in rows]))
    return False


# ---------------------------------------------------------------- the fields table, held to its home

# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# a Values cell holding a list of records of a cited type: `a list of` and the citation of the type's definition
LIST_OF_CITATION = re.compile(r"^a list of (`[^`]+`)$")


def values_form(cell):
    """Whether a Values cell takes one of its forms: a quoted list, a citation of the section listing the values or of
    a record type's definition, `a list of` and that citation, or text."""
    m = LIST_OF_CITATION.fullmatch(cell)
    return cell == "text" or bool(QUOTED_LIST.fullmatch(cell)) or bool(CITATION.fullmatch(cell)) or bool(m and CITATION.fullmatch(m.group(1)))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# each construct whose columns this script holds a copy of, by the section defining it, the Tabular Construct's own
# Why column among them, as the Tabular Construct declares it in a Column | Holds table of its own
TABULAR = "modeling-constructs.md § Constructs § Tabular Construct"
COLUMN_SECTIONS = {name: f"Constructs § {name}" for name in [*FORMS, "Construct", "Record Form", "Tabular Construct"]}


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
def column_table_findings(text, sections):
    """Each tabular construct's Column | Holds tables, in its own section's text, against this script's copy of its
    columns, the form, the optional columns and a Name column where it may open one, each column's header in backticks,
    a kind's row named in words read as no column; a table of fields' columns, Construct's, and the one more a record
    type's table of record fields takes, the Record Form's; and the Why column the Tabular Construct declares, closing a
    table of every construct extending it. -> [(rule, line, message)]"""
    lines, out = text.split("\n"), []
    stands = reading.lines(text)  # where each line stands, the one reading's
    for name, lineage in COLUMN_SECTIONS.items():
        rule = TABULAR if name in FORMS else f"{RULE} § {name}"
        if lineage not in sections:
            out.append((rule, 0, f"no section {lineage}"))
            continue
        start, tables = sections[lineage][0], []
        for i in range(start + 1, len(lines)):
            l = lines[i]
            if stands[i].fenced:
                continue
            elif stands[i].kind == reading.HEADING:
                break
            elif _cells(l) == ["Column", "Holds"] and not lines[i - 1].startswith("|"):
                tables.append((i + 1, _column_rows(lines, i)))
        if name == "Construct":
            want = [SECTION_FIELDS]
        elif name == "Record Form":
            want = [[col for col in RECORD_FIELDS if col not in SECTION_FIELDS]]
        elif name == "Tabular Construct":
            want = [[WHY_COLUMN]]  # the column it declares, every tabular construct holding it from its base
        else:
            want = [(["Name"] if k in NAMEABLE.get(name, set()) else []) + (form or []) + OPTIONAL_COLUMNS.get((name, k), [])
                    for k, form in enumerate(FORMS[name])]
            # a State Machine's Trigger Classes table, held as its Transitions table's, has its columns too
            if name == "State Machine":
                want.append(CLASS_COLUMNS)
        if len(tables) != len(want):
            out.append((rule, sections[lineage][0] + 1, f"{_a(name)} defined with {len(tables)} Column | Holds tables, where the script's copy gives {len(want)}"))
            continue
        for (line, got), cols in zip(tables, want):
            if got != cols:
                out.append((rule, line, f"{_a(name)} Column | Holds table giving {got}, where the script's copy gives {cols}"))
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Inheritance
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
def definition_findings(text, sections):
    """Each construct's definition, its Modifier, Extends and Implements read from its own
    section, against DEFINITIONS, this script's copy of them; each Extends citing a definition before it, one alone but an
    interface's, an interface extending interfaces and no other definition an interface, every definition but Construct and
    an interface giving one; each Implements citing an interface before it; no definition giving a field or a column a
    definition it extends gives, an interface's members among them; each member a definition sets or bounds one of an interface it implements, its bases'
    and the interfaces they extend among them, and set by no definition it extends; and every concrete definition
    implementing an interface giving each member Specified By Definition, and none giving one Specified By Instance; every
    interface after Construct. -> [(rule, line, message)]"""
    import record_types
    lines, out, defs, order = text.split("\n"), [], {}, {}
    stands = reading.lines(text)  # where each line stands, the one reading's
    cite = re.compile(r"^`§ Constructs § ([^`§]+)`$")
    members = {m for ms in MEMBERS.values() for m in ms}
    for lineage, (h, end) in sorted(sections.items(), key=lambda x: x[1][0]):
        parts = lineage.split(" § ")
        if len(parts) != 2 or parts[0] != "Constructs":
            continue
        order[parts[1]] = h
        d = {"line": h + 1, "Modifier": None, "Extends": [], "Implements": [], "sets": set(), "lists": set(), "columns": set()}
        key, table = None, None
        for k in range(h + 1, end):
            l = lines[k]
            if stands[k].kind == reading.HEADING:
                break
            if stands[k].fenced:
                continue
            f = _margin_field(l)
            if f:
                key = f["key"]
                value = (f["value"] or "").strip()
                if key == "Modifier":
                    d["Modifier"] = value
                elif key in ("Extends", "Implements"):
                    # the field's value, or the list beneath its key, read through the one reader of a block of fields
                    read, _ = record_types.read_block(lines, k, 0, end)
                    held = record_types.value_of(read[0]) if read else value
                    d[key] += [v.strip() for v in str(held).split("\n") if v.strip()]
                elif key in members:
                    d["sets"].add(key)
                continue
            if key in ("Extends", "Implements") and l.lstrip().startswith("- "):
                continue
            if l.strip():
                key = None
            if l.startswith(("| Field | Required |", "| Field | Specified By |")):
                table = "lists"
            elif l.startswith("| Column | Holds |"):
                table = "columns"
            elif table and l.startswith("|") and not l.startswith("|---"):
                cell = _cells(l)[0]
                if table == "lists":
                    d["lists"].add(cell)
                elif cell.startswith("`") and cell.endswith("`"):
                    d["columns"].add(cell[1:-1])
            elif not l.startswith("|"):
                table = None
        if d["Modifier"] or d["Extends"] or d["Implements"] or parts[1] in DEFINITIONS:
            for field in ("Extends", "Implements"):
                named = []
                for c in d[field]:
                    m = cite.match(c)
                    if not m or "Constructs § " + m.group(1) not in sections:
                        out.append((INHERITANCE if field == "Extends" else INTERFACES, d["line"], f"an {field} citing no definition: {c}"))
                    else:
                        named.append(m.group(1))
                d[field] = named
            defs[parts[1]] = d
    for name, d in defs.items():
        copy = DEFINITIONS.get(name)
        read = (d["Modifier"], tuple(d["Extends"]), tuple(d["Implements"]))
        if copy != read:
            out.append((DEFINING, d["line"], f"the definition of § Constructs § {name} reads {read}, the script's copy {copy}"))
        if d["Modifier"] not in (None, "Abstract", "Interface"):
            out.append((MODIFIERS, d["line"], f"a Modifier neither Abstract nor Interface: {d['Modifier']}"))
        interface = d["Modifier"] == "Interface"
        if len(d["Extends"]) > 1 and not interface:
            out.append((INHERITANCE, d["line"], f"a definition extending more than one: {name}"))
        if not d["Extends"] and not interface and name != "Construct":
            out.append((INHERITANCE, d["line"], f"a definition but Construct and an interface extending none: {name}"))
        for base in d["Extends"]:
            if order.get(base, -1) > order[name]:
                out.append((INHERITANCE, d["line"], f"a definition extending one whose section comes after its own: {base}"))
            if (defs.get(base, {}).get("Modifier") == "Interface") != interface:
                out.append((INTERFACES, d["line"], f"{'an interface extending what is no interface' if interface else 'a definition extending an interface'}: {base}"))
        for i in d["Implements"]:
            if defs.get(i, {}).get("Modifier") != "Interface":
                out.append((INTERFACES, d["line"], f"an Implements citing what is no interface: {i}"))
            elif order.get(i, -1) > order[name]:
                out.append((INTERFACES, d["line"], f"an Implements citing an interface whose section comes after its own: {i}"))
        if interface and order[name] < order.get("Construct", -1):
            out.append((INTERFACES, d["line"], f"an interface whose section comes before § Constructs § Construct's: {name}"))

    def chain_of(name):
        """The definitions `name` extends, its base first, stopping where a chain comes round."""
        chain, seen, at = [], {name}, name
        while defs.get(at, {}).get("Extends"):
            at = defs[at]["Extends"][0]
            if at in seen:
                break
            seen.add(at)
            chain.append(at)
        return chain

    def interfaces_of(names):
        """The interfaces `names` cite, with every interface each extends."""
        todo, got = list(names), set()
        while todo:
            i = todo.pop()
            if i not in got:
                got.add(i)
                todo += defs.get(i, {}).get("Extends", [])
        return got

    for name, d in defs.items():
        if d["Modifier"] == "Interface":
            for base in sorted(interfaces_of(d["Extends"]) - {name}):
                for x in sorted(d["lists"] & defs.get(base, {}).get("lists", set())):
                    out.append((INHERITANCE, d["line"], f"a field § Constructs § {base} gives, given again by {name}: {x}"))
            continue
        chain = chain_of(name)
        implemented = interfaces_of([i for n in [name, *chain] for i in defs.get(n, {}).get("Implements", [])])
        asked = {m for i in implemented for m in MEMBERS.get(i, ())}
        # who gives each member: one Specified By Definition given by every concrete implementer, its bases' giving counting,
        # and one Specified By Instance given by no definition
        given = d["sets"] | {m for b in chain for m in defs.get(b, {}).get("sets", ())}
        for i in sorted(implemented):
            for m, who in SPECIFIED.get(i, {}).items():
                if who == "Definition" and d["Modifier"] is None and m not in given:
                    out.append((INTERFACES, d["line"], f"a member of {i} Specified By Definition {name} does not set: {m}"))
                if who == "Instance" and m in d["sets"] and m not in OWN_DEFINITION_FIELDS:
                    out.append((INTERFACES, d["line"], f"a member of {i} Specified By Instance {name} sets: {m}"))
        for m in sorted((d["sets"] | d["lists"]) & members - asked):
            out.append((INTERFACES, d["line"], f"a definition setting or bounding {m}, a member of no interface it implements: {name}"))
        for base in chain:
            for kind, what in (("lists", "field"), ("columns", "column")):
                for x in sorted(d[kind] & defs.get(base, {}).get(kind, set())):
                    out.append((INHERITANCE, d["line"], f"a {what} § Constructs § {base} gives, given again by {name}: {x}"))
        for m in sorted(d["sets"]):
            if any(m in defs.get(b, {}).get("sets", ()) for b in chain):
                out.append((INTERFACES, d["line"], f"a member set again where a definition it extends sets it: {m}"))
    return out


# @canon-spec specs/methodology/diagrams.md § Diagrams
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members
def field_table_findings(text, sections, path=HOME):
    """FIELD_TABLES, this script's copy of each table of the fields a construct or a diagram declares, for each
    table the canon's file at `path` holds, against that table in `text`, the file as it stands, whose sections are
    `sections`: each row's Field, Required, Default Value and Values, in its order, an interface's members' Specified
    By, and each Values cell in one of the forms the Construct definition gives it. -> [(rule, line, message)]."""
    lines, found = text.split("\n"), []
    for title, copy in FIELD_TABLES.items():
        if table_home(title) != path:
            continue
        # "#2" names a section's second table of fields
        section, _, nth = title.partition(" #")
        start, end = sections.get(section, (0, 0))
        own = lines[start:end]
        heads = _field_table_heads(own)
        h = heads[int(nth or 1) - 1] if len(heads) >= int(nth or 1) else None
        if h is None:
            found.append((table_rule(title), start + 1, f"no table of the fields § {title} defines"))
            continue
        members = own[h].startswith("| Field | Specified By |")
        read, who = _field_rows(own, h)
        rows = [(start + i + 1, row) for i, row in read]
        found += [(table_rule(title), ln, f"the fields table's row {row} differs from the script's copy {c}")
                  for (ln, row), c in zip(rows, copy) if row != c]
        if members and tuple(who) != SPECIFIED_BY.get(title):
            found.append((INTERFACES, start + h + 1, f"the members of § {title} Specified By {tuple(who)}, the script's copy {SPECIFIED_BY.get(title)}"))
        found += [(CONSTRUCT, ln, f"a Values cell in none of its forms: {row[3]}")
                  for ln, row in rows if len(row) > 3 and not values_form(row[3])]
        if len(rows) != len(copy):
            found.append((table_rule(title), start + h + 1,
                          f"the fields table of § {title} holds {len(rows)} fields, the script's copy {len(copy)}"))
    return found


def _field_table_heads(lines):
    """-> the index of each line of `lines` heading a table of fields or of members, in order."""
    return [i for i, l in enumerate(lines) if l.startswith(("| Field | Required | Default Value | Values |",
                                                            "| Field | Specified By | Required | Default Value | Values |"))]


def _field_rows(lines, h):
    """-> ([(index, (Field, Required, Default Value, Values))], [Specified By]) of the table of fields or of members
    `lines[h]` heads, each row as FIELD_TABLES holds one, a member's Specified By apart."""
    members = lines[h].startswith("| Field | Specified By |")
    rows, who = [], []
    for i in range(h + 2, len(lines)):
        if not lines[i].startswith("|"):
            break
        cells = _cells(lines[i])
        if members:
            who.append(cells[1])
            cells = cells[:1] + cells[2:]
        rows.append((i, tuple(cells[:4])))
    return rows, who


def _column_rows(lines, i):
    """-> the columns the Column | Holds table `lines[i]` heads gives, each header in backticks, a kind's row named in
    words read as no column."""
    rows = []
    for nxt in lines[i + 2:]:
        if not nxt.startswith("|"):
            break
        cell = _cells(nxt)[0]
        if cell.startswith("`") and cell.endswith("`"):
            rows.append(cell[1:-1])
    return rows


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def field_table_of(text):
    """The rows of the first table of fields a definition's text holds, each as (Field, Required, Default Value,
    Values), as FIELD_TABLES holds a definition's rows, read as field_table_findings reads a definition as the specs
    stand; () where it holds none."""
    lines = text.split("\n")
    heads = _field_table_heads(lines)
    return tuple(row for _, row in _field_rows(lines, heads[0])[0]) if heads else ()


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def column_tables_of(text):
    """The columns of each Column | Holds table a definition's text holds, in order, read as column_table_findings
    reads a definition's tables as the specs stand."""
    lines = text.split("\n")
    return [_column_rows(lines, i) for i, l in enumerate(lines)
            if l.startswith("|") and _cells(l) == ["Column", "Holds"] and not (i and lines[i - 1].startswith("|"))]


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@contextlib.contextmanager
def drafted_copy(drafted, conventions=None):
    """The script's copy of the definitions as a design's Drafts leave them, restored on leaving.

    `drafted` is {a definition's key in FIELD_TABLES: {"fields", "columns"}}. Its fields take the place of that
    definition's in FIELD_TABLES, and every constant derived from it is worked out again, record_types' FIELD_KEYS and
    FORM_FIELD_KEYS among them. Its columns take the place of the form in FORMS they stand for, without a Name column
    and without the columns OPTIONAL_COLUMNS holds.

    `conventions` is {a role: (its word for yes, its word for no)}, read by every check through `answers`. A role it
    leaves out takes INSTALLED's words. With neither parameter given the copy stands as the script holds it."""
    import record_types
    global _conventions
    previous = _conventions
    if not drafted and not conventions and not previous:
        yield
        return
    tables, forms = dict(FIELD_TABLES), {k: list(v) for k, v in FORMS.items()}
    keys, form_keys = dict(record_types.FIELD_KEYS), dict(record_types.FORM_FIELD_KEYS)
    try:
        _conventions = conventions or {}
        for lineage, d in drafted.items():
            if d.get("fields"):
                FIELD_TABLES[lineage] = tuple(d["fields"])
            name = lineage.split(" § ")[-1]
            for k, cols in enumerate(d.get("columns") or []):
                if name in FORMS and k < len(FORMS[name]) and FORMS[name][k] is not None:
                    cols = cols[1:] if cols[:1] == ["Name"] and k in NAMEABLE.get(name, set()) else cols
                    FORMS[name][k] = [c for c in cols if c not in OPTIONAL_COLUMNS.get((name, k), [])]
        _derive()
        record_types.FORM_FIELD_KEYS.clear()
        record_types.FORM_FIELD_KEYS.update(record_types.form_field_keys())
        record_types.FIELD_KEYS.clear()
        record_types.FIELD_KEYS.update(record_types.FORM_FIELD_KEYS)
        yield
    finally:
        _conventions = previous
        FIELD_TABLES.clear()
        FIELD_TABLES.update(tables)
        FORMS.clear()
        FORMS.update(forms)
        _derive()
        record_types.FIELD_KEYS.clear()
        record_types.FIELD_KEYS.update(keys)
        record_types.FORM_FIELD_KEYS.clear()
        record_types.FORM_FIELD_KEYS.update(form_keys)


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
DRAFT_CHECK = "working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Drafts]"


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def draft_conventions(home):
    """Read only the Role table owned by Fields in the projected definitions."""
    import record_types
    from spec_text import sections, strip_fences
    bindings, errors = {}, []
    start, end = sections(home).get("Fields", (0, 0))
    lines = strip_fences(home).split("\n")
    tables = {t["line"]: t for t in record_types.basic_tables(home).get("Fields", [])}
    seen = False
    for index in range(start + 1, end):
        if not lines[index].startswith("|") or lines[index - 1].startswith("|"):
            continue
        table = tables.get(index + 1, {})
        if "Role" not in _cells(lines[index]) and table.get("key") != ["Role"]:
            continue
        if (seen or not table.get("order") or table.get("key") != ["Role"] or table.get("header") != ["Role", "True", "False"]
                or table.get("required") != ["True", "False"] or not table.get("rows")):
            errors.append((DRAFT_CHECK, HOME, index + 1, "expected one Role table requiring True and False"))
        seen = True
        for line, cells in table.get("rows", []):
            if (len(cells) != 3 or cells[0] not in INSTALLED or cells[0] in bindings
                    or cells[1] == cells[2] or not all(word.isalpha() for word in cells[1:])):
                errors.append((DRAFT_CHECK, HOME, line, f"invalid or repeated decision declaration: {cells}"))
            else:
                bindings[cells[0]] = tuple(cells[1:])
    return bindings, errors


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec specs/methodology/modeling-constructs.md § Fields
def field_role(path, owner, field):
    """Only these two declarations give a binary decision its Values and default."""
    if path == HOME:
        if owner == "Constructs § State Machine" and field == "Protocol":
            return "State Machine.Protocol"
        if owner == "Defining Constructs § Declaring a Construct § Fact" and field == "May Be Absent":
            return "Fact.May Be Absent"
    return None


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention § Words That Open a Condition for Presence
OPENING_WORDS_HOME = ("specs/methodology/working-files/design-document/design-documents-checks.md",
                      "A Design Document's Checks § A Changed Decision Convention § Words That Open a Condition for Presence")


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention § Words That Open a Condition for Presence
def opening_words():
    """The words that open a condition for presence under a changed convention, the canon's own table read once; none
    where its section holds no such table, which run_checks reports."""
    if not opening_words.held:
        from record_types import basic_tables
        from spec_text import canon_texts
        home, owner = OPENING_WORDS_HOME
        for table in basic_tables(canon_texts().get(home, "")).get(owner, []):
            opening_words.held.update(cells[0] for _, cells in table["rows"])
    return opening_words.held


opening_words.held = set()


# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def valid_presence(marker):
    """Ordinary conditions use prose. Only a changed presence convention limits their openings, to the words the canon's
    table gives."""
    pair = answers("Field.Required")
    if marker in pair:
        return True
    if pair != INSTALLED["Field.Required"]:
        word, _, rest = marker.partition(" ")
        words = opening_words()
        return (not words or word in words) and bool(rest.strip())
    return len(marker.split()) > 1 and not re.fullmatch(r'''(["'`]).*\1''', marker)


def presence_error(marker):
    pair = " or ".join(answers("Field.Required"))
    return f"invalid Required marker: {marker}, expected {pair} or a condition"


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def check_decisions(path, body, found):
    """Check the presence column of declarations, distinct from a table's Required list."""
    from spec_text import sections, strip_fences
    live = strip_fences(body)
    owners = sections(body)
    lines = live.split("\n")
    for h, heading in enumerate(lines):
        if not heading.startswith(("| Field |", "| Part |")) or " Required |" not in heading:
            continue
        header = _cells(heading)
        if "Default Value" not in header and header[0] != "Part":
            continue
        owner = next((title for title, (start, end) in owners.items() if start < h < end), None)
        for i in range(h + 2, len(lines)):
            if not lines[i].startswith("|"):
                break
            cell = dict(zip(header, _cells(lines[i])))
            marker = cell.get("Required", "")
            if not valid_presence(marker):
                found.append((DRAFT_CHECK, path, i + 1, presence_error(marker)))
            default = cell.get("Default Value")
            if default is None:
                continue
            if "Field.Required" in _conventions and (default != "") != (marker == answers("Field.Required")[1]):
                found.append((DRAFT_CHECK, path, i + 1, "Default Value conflicts with Required"))
            values = cell.get("Values", "")
            role = field_role(path, owner, cell.get("Field"))
            if role:
                if quoted_values(values) != list(answers(role)) or default != answers(role)[1]:
                    found.append((DRAFT_CHECK, path, i + 1, f"definition conflicts with {role}"))
    if "Fact.May Be Absent" not in _conventions:
        return
    for line, name, fields in fact_records(live, owners):
        if "May Be Absent" in fields and fields["May Be Absent"] not in answers("Fact.May Be Absent"):
            found.append((DRAFT_CHECK, path, line, f"invalid May Be Absent for {name}"))


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def run_checks(text_of, definitions=None, citations=False, draft=False, decisions=None):
    """The construct checks whole, over the specs' texts by their paths, references' links stripped ->
    (findings, warnings, candidates). The setup they read runs fresh first: the record types, facts and closed sets
    the specs declare, each construct's Reference Key, and the parts a reference names; no state of an earlier call is
    read. Then each declared construct's structure, file by file, and the checks that read across files. The setup
    stays in place after the call, for a caller reading the specs further by it. `definitions`, where given, takes
    the place of the script's copy of each definition's table of fields and of its tables of columns it names, for
    this call alone, as a design's Drafts leave them, and the copy stands again after it. `citations`, where true, keeps
    the findings of the audit-specs script's check that a reference to a part matches exactly one part."""
    conventions, errors = draft_conventions(text_of.get(HOME, "")) if draft else ({}, [])
    if draft and decisions:
        conventions = decisions
    with drafted_copy(definitions or {}, conventions), _reuse_declarations():
        found, warnings, candidates = _run_checks(text_of, citations, draft)
        if draft:
            if answers("Field.Required") != INSTALLED["Field.Required"] and not opening_words():
                home, owner = OPENING_WORDS_HOME
                errors = errors + [(DRAFT_CHECK, home, 1, f"no table of the words that open a condition for presence under § {owner}")]
            from spec_checks import record_findings
            from record_types import is_form_template
            for path, body in text_of.items():
                if is_form_template(path):
                    continue
                if conventions or "| Required |" in body:
                    check_decisions(path, body, found)
                if conventions and "**Records:**" in body:
                    record_findings(path, body, found)
        return errors + found, warnings, candidates


def _run_checks(text_of, citations=False, draft=False):
    """The construct checks whole, as run_checks has them, over the script's copy of the definitions as it stands."""
    import record_types
    from spec_text import canon_texts, parse_citation, sections, strip_fences, resolve

    # Every cross-file check visits the same bodies. Keep only these projections for this run.
    sections = cache(sections)
    strip_fences = cache(strip_fences)

    # no form template is authored with the constructs, a skill's or the core canon's
    text_of = {r: body for r, body in text_of.items() if not record_types.is_form_template(r)}
    # Draft files replace the whole source, including declarations inside worked examples.
    # For ordinary partial inputs without declarations the installed canon supplies the setup.
    canon = {r: body for r, body in canon_texts().items() if not record_types.is_form_template(r)}
    setup = dict(canon, **text_of)
    declared = dict(canon, **{r: body for r, body in text_of.items() if draft or r not in canon or declarations(strip_fences(body), sections(body))})
    for state in (record_types.TYPES, record_types.BLOCK_TYPES, record_types._TEXT_OF,
                  record_types.CONSTRUCT_KEYS, record_types.NAME_CITED):
        state.clear()
    found, warned = [], []
    found += record_types.declared_types(declared)
    record_types._TEXT_OF.update(text_of)
    found += record_types.closed_set_findings(declared)
    found += record_types.construct_keys(declared)
    found = [f for f in found if f[1] in text_of]
    # the parts a reference names, read for the Name column's check; the reference's own findings, the audit-specs
    # script's check that a reference to a part matches exactly one part, kept where they are asked for
    lineage = {path: sections(body) for path, body in setup.items()}
    for r, body in text_of.items():
        for i, line in enumerate(strip_fences(body).split("\n"), 1):
            for m in CITATION.finditer(line):
                cite = m.group(1).strip()
                if " § " not in cite and not cite.startswith("§"):
                    continue
                path, target, sel = parse_citation(cite, r)
                if sel is not None and path in lineage and target in lineage[path]:
                    record_types.record_citation(sel, path, target, setup, r, i, found if citations else [])
    for r, body in text_of.items():
        construct_findings(r, strip_fences(body), found, sections(body))
    # a Name column, present exactly where a part of its table is referred to from outside its section
    name_column_findings(text_of, record_types.NAME_CITED, found, sections, strip_fences)
    # a submachine state, governed by one machine and left by its exits
    submachine_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # an effect, the Algorithm or the Decision Table a transition runs
    effect_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # the facts an exclusive choice's guard compares a fact with, declared in any file
    guard_fact_findings(text_of, found, sections, strip_fences)
    # the word a guard tests a fact for, one of the fact's Values
    guard_value_findings(text_of, found, sections, strip_fences)
    # the fact a machine's state is recorded in, its Values holding each state
    recorded_in_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # a configured instance's Held In, and the construct an Extends extends
    held_in_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # what runs an Algorithm, and the facts a run gives
    algorithm_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # each Constraint's rule, when it holds and what keeps it, a rule nothing keeps a warning
    constraint_findings(text_of, found, warned, sections, strip_fences, CITATION, resolve)
    # each DAG's tasks' work and what runs it, and two tasks free at once giving one fact or reading what the other gives
    dag_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # each trigger written in FEEL in its form, and a machine's Trigger Classes
    occurrence_findings(text_of, found, sections, strip_fences, CITATION, resolve)
    # each copy the checks hold of a table in the specs, held to its home: the constructs' fields, columns and
    # definitions, and FEEL's functions, its kept words and the canon's functions
    for path in (HOME, DIAGRAMS_HOME):
        if path in text_of:
            text = text_of[path]
            found += [(rule, path, line or 1, msg) for rule, line, msg in field_table_findings(text, sections(text), path)]
    if HOME in text_of:
        text = text_of[HOME]
        for check in (column_table_findings, definition_findings):
            found += [(rule, HOME, line or 1, msg) for rule, line, msg in check(text, sections(text))]
    path = "specs/methodology/expressions.md"
    if path in text_of:
        text = text_of[path]
        for check, rule in ((expressions.function_table_findings, "expressions.md § Expressions § FEEL § Its Functions"),
                            (expressions.keyword_findings, "expressions.md § Expressions § FEEL § Names"),
                            (expressions.library_table_findings, "expressions.md § Expressions § FEEL § The Canon's Functions")):
            found += [(rule, path, line or 1, msg) for line, msg in check(text)]
    candidates = construct_candidates(list(text_of.items()), sections, strip_fences)
    return found, warned, candidates

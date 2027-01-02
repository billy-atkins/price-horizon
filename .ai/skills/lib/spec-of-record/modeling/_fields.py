"""Fields for constructs."""

import reading
import feel
from . import _declarations as constructs_declarations
from datetime import datetime
from datetime import timedelta
from datetime import timezone
import re


def field_values(name, key):
    """The Values cell of a construct's field: the construct's own where it declares the field, as a record type's Modifier, else the shared."""
    for title, rows in constructs_declarations.FIELD_TABLES.items():
        if reading.nested(title) and reading.leaf(title) == name:
            for f, _, _, v in rows:
                if f == key:
                    return v
    return constructs_declarations.FIELD_VALUES.get(key, "text")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# the fields whose value is a list, each item beneath the field's key, an Algorithm's Inputs and Output taking none
# on the key's line; a Default Output is one where its table has several outcome columns
LIST_FIELDS = ("Inputs", "Output", "Reads", "Input Values", "Output Values", "Held In")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# DMN's hit policies; Unique is the default value, reported where it is written
POLICIES = ("Any", "Priority", "First", "Rule order", "Output order",
            "Collect", "Collect sum", "Collect count", "Collect min", "Collect max")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# a States table's headers
STATES = ["State", "Description", "Initial", "Terminal"]

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# each construct's tables, by their headers; None where a Decision Table's columns are its own
FORMS = {
    "State Machine": [STATES, ["From", "To", "Trigger"]],
    "DAG": [["Task", "Work", "Depends On"]],
    "Algorithm": [["Step", "Action"]],
    "Constraint": [["Constraint", "Applies To", "Enforced By"]],
    "Decision Table": [None],
}

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# a table of fields' columns, and a record type's tables: a table of its section fields, where it declares any, then its
# table of record fields
SECTION_FIELDS = ["Field", "Required", "Default Value", "Values", "Holds"]
RECORD_FIELDS = ["Field", "Unique", "Required", "Default Value", "Values", "Holds"]

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# the columns whose form gives `none`; no form here gives `-`, a Decision Table's `-` being its cells' own
NONE_COLUMNS = {("State Machine", "Trigger"), ("State Machine", "Guard"), ("State Machine", "Effect"),
                ("DAG", "Work"), ("DAG", "Depends On"), ("DAG", "Guard"), ("DAG", "Timeout"), ("Algorithm", "Terminates")}

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# a transition's trigger or guard of none, as a row writes it: the one copy
NONE_CELL = "none"

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# the columns a construct's table, by its place among the construct's tables, may add after its form's own: any of
# them, in this order
OPTIONAL_COLUMNS = {("State Machine", 1): ["Guard", "Effect"], ("Algorithm", 0): ["Terminates"], ("DAG", 0): ["Guard", "Timeout", "Tolerated"]}

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct § Part Identifier
# the tables a Name column may open: a Transitions table, a Decision Table, a Constraint table
NAMEABLE = {"State Machine": {1}, "Decision Table": {0}, "Constraint": {0}}

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# the column that may close a tabular construct's table, its cells blank where no why is owed. A Decision Table's is
# one of its annotations. A State Machine's Trigger Classes table takes none
WHY_COLUMN = "Why"

# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# a field: a line opening with its key in bold, the colon inside the bold, then a space and its value or nothing;
# a list marker and indentation before the key are no part of it, nor are the space and the backslash ending its
# line, a field's end; the one copy, which the spec checks and the record types read too
FIELD = re.compile(r'^(?P<indent>\s*)(?P<marker>-\s+)?\*\*(?P<key>[^*`]+?):\*\*(?: (?P<value>.*?))?(?P<end> \\)?$')

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# a jump as the form writes it, and the parser reading every jump: the phrase in any letters and the step number
# after it, ending at a space, a punctuation mark or the text's end
JUMP_WORDS = "Go to step"
JUMP = re.compile(r'(?i)\b' + re.escape(JUMP_WORDS) + r'\b(?:\s+(\d+)(?=$|[^\w.]|\.(?!\d)))?')

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# the opening of a comparison, and the separator of its two branches, as the form writes them
COMPARISON_OPENING = "If "
SEPARATOR_OF_BRANCHES = "; otherwise, "

# the separator as it stands in any wording, and the words a comparison is written with, which a step that is no
# comparison may fold one by
SEPARATOR_MARK = SEPARATOR_OF_BRANCHES.strip(" ")
COMPARISON_WORDS = re.compile(r"(?i)\b(?:" + SEPARATOR_MARK.strip("; ,") + "|" + COMPARISON_OPENING.strip() + r")\b")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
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

# @canon-spec: specs/methodology/glossary/glossary.md
# a word of a field label: opening with a capital and made of letters or digits, a hyphen joining two parts of one
# word; or, after a label's first word, made of digits alone
LABEL = r"(?:[A-Z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*|[0-9]+)"
LABEL_WORD = re.compile(f"^{LABEL}$")

# @canon-spec: specs/methodology/spec-style/markdown.md § Literal Text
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


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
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
DATE, DATE_TIME, TIME = (feel.LITERAL[k] for k in ("date", "date and time", "time"))
YM_DURATION, DT_DURATION = (feel.LITERAL[k] for k in ("years and months duration", "days and time duration"))

# a fact's name, as a comparison's or a range's end names one, and a question's, the expression module's copies
FACT_NAME, QUESTION = feel.NAME, feel.QUESTION


def _is_name(text):
    """Whether a text is a fact's name or a question's."""
    return bool(FACT_NAME.fullmatch(text) or QUESTION.fullmatch(text))


def _feel(text):
    """Whether a text is in a form FEEL has, its names left to the judgment of their scope."""
    return not any("no form FEEL has" in p for p in feel.check(text, {}, lambda n: True)[1])

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a list of values: each in double quotes, separated by commas; the one copy, which a quoted list and a list or a
# range are built from
QUOTED = r'"[^"]*"(?:\s*,\s*"[^"]*")*'
QUOTED_LIST = re.compile(r'\s*' + QUOTED + r'\s*')

# an absent value: `null` matches it, `-` where its column's values hold it, and `not(…)` around values
NULL = None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct § Values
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

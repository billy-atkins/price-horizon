"""Table takes for constructs."""

import reading
import feel
from . import _action as constructs_action
from . import _classes_table as constructs_classes_table
from . import _declarations as constructs_declarations
from . import _fields as constructs_fields
from . import _resolve as constructs_resolve
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def _classes_form(r, classes, found):
    """A Trigger Classes table's form: its Table Name, its columns and each row a member and its class -> [(line, row)]
    of the rows in that form, none where its columns are not."""
    rule = f"{constructs_declarations.RULE} § State Machine"
    if not classes["named"]:
        found.append((rule, r, classes["line"], "a Trigger Classes table not opening with its Table Name, Trigger Classes"))
    if classes["header"] != constructs_classes_table.CLASS_COLUMNS:
        found.append((rule, r, classes["line"], constructs_fields.block_refusal("a Trigger Classes table", classes["header"], constructs_classes_table.CLASS_COLUMNS,
                                                              constructs_classes_table.CLASS_COLUMNS, noun="column", owner="its form")))
        return []
    whole = []
    for ln, row in classes["rows"]:
        if len(row) != 2 or not all(c.strip() for c in row) or constructs_fields.NONE_CELL in row:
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
        f = constructs_fields._margin_field(l)
        if not f:
            return False
        if f["key"] == "Table Name":
            return (f["value"] or "").strip() != constructs_classes_table.CLASSES
    return False

# ---------------------------------------------------------------- Decision Table

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a cell listing quoted values or giving a range, `null` before it or after it or neither
LIST_OR_RANGE = re.compile(r'(?:null\s*,\s*)?(?:' + constructs_fields.QUOTED + r'|[\[\(].+\.\..+[\]\)])(?:\s*,\s*null)?')

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a Reads item: a fact's or an outcome's name, a colon, and the citation of where it is declared or decided
READS_ITEM = re.compile(r"([^:`]+?):\s*" + reading.CITING_SPAN)

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
# each of FEEL's types a Facts record names, and the kind of value a cell tests for it
TYPE_KINDS = {"string": "word", "number": "number", "boolean": "boolean", "date": "date", "time": "time",
              "date and time": "date and time", "days and time duration": "days and time duration",
              "years and months duration": "years and months duration"}


def kind_of_type(name):
    """A Facts record's Type -> the kind its values are, a cell's or an expression's; None where it names none."""
    if name in TYPE_KINDS:
        return TYPE_KINDS[name]
    try:
        return feel.parse_type(name)
    except feel.FeelError:
        return None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
def multi_hit(policy):
    """Whether a hit policy takes the outcome of every row a case matches: Rule order, Output order, a Collect."""
    return policy in ("Rule order", "Output order") or policy.startswith("Collect")


def computing(header):
    """Whether a condition's header computes the value its column tests, a question never doing so."""
    return not header.endswith("?") and bool(feel.COMPUTING.search(header))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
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
        wanted += constructs_action._names_in(c, known) if computing(c) else [c]
    computed = constructs_resolve.computed_columns(values, table)
    for col in computed:
        i = table["header"].index(col)
        for _, row in table["rows"]:
            if i < len(row) and row[i].strip() not in ("-", ""):
                wanted += constructs_action._names_in(row[i], known)
    if constructs_resolve._has_default(values):
        given = constructs_resolve._default_items(values, table_gives(values, table))
        for col in computed:
            wanted += constructs_action._names_in(given[col], known) if given.get(col) else []
    wanted += reads
    return [n for n in dict.fromkeys(wanted) if n not in facts or constructs_action._kind_name(kind_of_type(facts[n][0])) != "function"]


def table_gives(values, table):
    """-> each fact a Decision Table's run gives, by name: its outcome columns."""
    aside = {c.strip() for key in ("Conditions", "Annotations") for c in values.get(key, "").split(",")} | {"Name"}
    return [h for h in table["header"] if h not in aside]

"""Declarations for constructs."""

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

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs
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

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs
# each table of the fields a definition, a construct or an interface's members declare, by the section defining it, copied here as this script reads it,
# in its order: each field's Required, Default Value and Values cells, and an interface's member's Specified By in SPECIFIED_BY;
# field_table_findings holds each copy to its table
DECLARED = "Constructs § Declared Construct"
FIELD_TABLES = {
    # @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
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
    # @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
    "Constructs § DAG": (
        ("Runs When", "true", "", "text"),
        ("Reads", "false", "none", "text"),
    ),
    "Constructs § State Machine": (
        ("Protocol", "false", "false", '"true", "false"'),
        ("Recorded In", "false", "none", "text"),
        ("Reads", "false", "none", "text"),
    ),
    # @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
    "Constructs § Constraint": (
        ("Reads", "false", "none", "text"),
    ),
    # @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
    "Constructs § Record Form": (
        ("Plural Name", "true", "", "text"),
        ("Modifier", "false", "none", '"Abstract"'),
        ("Reference Key", "where it extends no type", "", "text"),
    ),
    # @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
    "Constructs § Tabular Construct": (
        ("Table Name", "where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table", "", "text"),
    ),
    # @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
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
    # @canon-spec: specs/methodology/diagrams.md § Diagrams
    "Diagrams": (
        ("Caption", "true", "", "text"),
        ("Sources", "true", "", "text"),
    ),
}

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
# who gives each interface's members, in its table's order: Definition, Instance, or Definition Or Instance
SPECIFIED_BY = {
    "Constructs § Declared Construct": ("Instance", "Instance"),
    "Constructs § Ordered Construct": ("Instance",),
    "Constructs § Configured Construct": ("Instance",),
    "Constructs § Keyed Construct": ("Definition Or Instance", "Definition"),
}

# @canon-spec: specs/methodology/modeling-constructs.md § Fields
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
    return table_home(title).rpartition("/")[2] + reading.MARK + title


def _derive():
    """Each constant worked out from FIELD_TABLES and SPECIFIED_BY, set as the module's own: run once as the module
    loads, and again by drafted_copy as a design's Drafts leave the copy and as it is restored."""
    global MEMBERS, SPECIFIED, OWN_DEFINITION_FIELDS, DEFINITION_FIELDS, FIELD_TABLE, ROOT_FIELDS, OWN_FIELDS, REQUIRED
    global FIELD_RULE, FIELD_VALUES, DEFAULTS
    # the members each interface asks for, its table of members' fields
    MEMBERS = {reading.leaf(t): tuple(f for f, _, _, _ in rows) for t, rows in FIELD_TABLES.items()
               if DEFINITIONS.get(reading.leaf(t), (None,))[0] == "Interface"}
    # each interface's members with who gives them
    SPECIFIED = {reading.leaf(t): dict(zip(MEMBERS[reading.leaf(t)], who)) for t, who in SPECIFIED_BY.items()}
    # a definition's own fields, never an interface's members though a member share a key
    OWN_DEFINITION_FIELDS = tuple(f for f, _, _, _ in FIELD_TABLES["Defining Constructs"])
    # the fields a definition, never an instance, gives: its own, and each member Specified By Definition
    DEFINITION_FIELDS = tuple(f for f, _, _, _ in FIELD_TABLES["Defining Constructs"] if f != "Extends") \
        + tuple(m for ms in SPECIFIED.values() for m, who in ms.items() if who == "Definition")
    # each field with the section giving it; and the fields each declared construct's instances declare beyond its
    # Construct field, in order: each member Specified By Instance of the interfaces it implements, in its Implements'
    # order, then its own, a member Specified By Definition Or Instance it leaves to its instances among them
    FIELD_TABLE = tuple((f, reading.leaf(title), r, d) for title, rows in FIELD_TABLES.items() for f, r, d, _ in rows)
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
        if reading.nested(title) and reading.leaf(title) == name and any(f == key for f, _, _, _ in rows):
            return table_rule(title)
    return FIELD_RULE[key]

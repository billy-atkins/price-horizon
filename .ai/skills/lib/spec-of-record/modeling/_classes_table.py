"""Classes table for constructs."""

import feel
from . import _fields as constructs_fields


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# a State Machine's table of each class's members, in its section after its Transitions table, and its columns
CLASSES = "Trigger Classes"
CLASS_COLUMNS = ["Member", "Class"]

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means
# a trigger written in FEEL, by its opening, UML's notation for each kind of event, and the kinds its expression gives
EXPRESSION_TRIGGERS = {"after ": ("days and time duration", "years and months duration"),
                       "at ": ("date", "date and time"), "when ": ("boolean",)}


def _classes_table(lines, start, stop):
    """The Trigger Classes table between a machine's Transitions table and the end of its section or the next construct
    -> {"header", "rows", "line", "name", "named"} or None; a `Member | Class` table with no Table Name before it is unnamed."""
    named = other = False
    for k in range(start, stop):
        l = lines[k]
        if constructs_fields._margin_field(l) and constructs_fields._margin_field(l)["key"] == "Construct":
            return None
        f = constructs_fields._margin_field(l)
        if f and f["key"] == "Table Name":
            named = (f["value"] or "").strip() == CLASSES
            other = not named
            continue
        if l.startswith("|"):
            header = constructs_fields._cells(l)
            if named or (header == CLASS_COLUMNS and not other):
                rows, h = [], k
                for m in range(k + 1, stop):
                    if not lines[m].startswith("|"):
                        break
                    if not constructs_fields._rule_row(lines[m]):
                        rows.append((m + 1, constructs_fields._cells(lines[m])))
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
        return opening + " ".join(v for _, v in feel.tokens(trigger[len(opening):]))
    except feel.FeelError:
        return trigger

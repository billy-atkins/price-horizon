"""Conventions for constructs."""

import modeling
import project_files
import source_text
import re


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
DRAFT_CHECK = "working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Drafts]"


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def draft_conventions(home):
    """Read only the Role table owned by Fields in the projected definitions."""
    bindings, errors = {}, []
    start, end = source_text.sections(home).get("Fields", (0, 0))
    lines = source_text.strip_fences(home).split("\n")
    tables = {t["line"]: t for t in modeling.basic_tables(home).get("Fields", [])}
    seen = False
    for index in range(start + 1, end):
        if not lines[index].startswith("|") or lines[index - 1].startswith("|"):
            continue
        table = tables.get(index + 1, {})
        if "Role" not in modeling.cells(lines[index]) and table.get("key") != ["Role"]:
            continue
        if (seen or not table.get("order") or table.get("key") != ["Role"] or table.get("header") != ["Role", "True", "False"]
                or table.get("required") != ["True", "False"] or not table.get("rows")):
            errors.append((DRAFT_CHECK, modeling.HOME, index + 1, "expected one Role table requiring True and False"))
        seen = True
        for line, cells in table.get("rows", []):
            if (len(cells) != 3 or cells[0] not in modeling.INSTALLED or cells[0] in bindings
                    or cells[1] == cells[2] or not all(word.isalpha() for word in cells[1:])):
                errors.append((DRAFT_CHECK, modeling.HOME, line, f"invalid or repeated decision declaration: {cells}"))
            else:
                bindings[cells[0]] = tuple(cells[1:])
    return bindings, errors


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec: specs/methodology/modeling-constructs.md § Fields
def field_role(path, owner, field):
    """Only these two declarations give a binary decision its Values and default."""
    if path == modeling.HOME:
        if owner == "Constructs § State Machine" and field == "Protocol":
            return "State Machine.Protocol"
        if owner == "Defining Constructs § Declaring a Construct § Fact" and field == "May Be Absent":
            return "Fact.May Be Absent"
    return None

# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention § Words That Open a Condition for Presence
OPENING_WORDS_HOME = ("specs/methodology/working-files/design-document/design-documents-checks.md",
                      "A Design Document's Checks § A Changed Decision Convention § Words That Open a Condition for Presence")


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention § Words That Open a Condition for Presence
def opening_words():
    """The words that open a condition for presence under a changed convention, the canon's own table read once; none
    where its section holds no such table, which run_checks reports."""
    if not opening_words.held:
        home, owner = OPENING_WORDS_HOME
        for table in modeling.basic_tables(project_files.canon_texts().get(home, "")).get(owner, []):
            opening_words.held.update(cells[0] for _, cells in table["rows"])
    return opening_words.held
opening_words.held = set()


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def opening_word_findings():
    """Report a missing table at the same location used to read it."""
    if modeling.answers("Field.Required") == modeling.INSTALLED["Field.Required"] or opening_words():
        return []
    home, owner = OPENING_WORDS_HOME
    message = f"no table of the words that open a condition for presence under § {owner}"
    return [(DRAFT_CHECK, home, 1, message)]


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def valid_presence(marker):
    """Ordinary conditions use prose. Only a changed presence convention limits their openings, to the words the canon's
    table gives."""
    pair = modeling.answers("Field.Required")
    if marker in pair:
        return True
    if pair != modeling.INSTALLED["Field.Required"]:
        word, _, rest = marker.partition(" ")
        words = opening_words()
        return (not words or word in words) and bool(rest.strip())
    return len(marker.split()) > 1 and not re.fullmatch(r'''(["'`]).*\1''', marker)


def presence_error(marker):
    pair = " or ".join(modeling.answers("Field.Required"))
    return f"invalid Required marker: {marker}, expected {pair} or a condition"


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention
def check_decisions(path, body, found):
    """Check the presence column of declarations, distinct from a table's Required list."""
    live = source_text.strip_fences(body)
    owners = source_text.sections(body)
    lines = live.split("\n")
    for h, heading in enumerate(lines):
        if not heading.startswith(("| Field |", "| Part |")) or " Required |" not in heading:
            continue
        header = modeling.cells(heading)
        if "Default Value" not in header and header[0] != "Part":
            continue
        owner = next((title for title, (start, end) in owners.items() if start < h < end), None)
        for i in range(h + 2, len(lines)):
            if not lines[i].startswith("|"):
                break
            cell = dict(zip(header, modeling.cells(lines[i])))
            marker = cell.get("Required", "")
            if not valid_presence(marker):
                found.append((DRAFT_CHECK, path, i + 1, presence_error(marker)))
            default = cell.get("Default Value")
            if default is None:
                continue
            if "Field.Required" in modeling.conventions and (default != "") != (marker == modeling.answers("Field.Required")[1]):
                found.append((DRAFT_CHECK, path, i + 1, "Default Value conflicts with Required"))
            values = cell.get("Values", "")
            role = field_role(path, owner, cell.get("Field"))
            if role:
                if modeling.quoted_values(values) != list(modeling.answers(role)) or default != modeling.answers(role)[1]:
                    found.append((DRAFT_CHECK, path, i + 1, f"definition conflicts with {role}"))
    if "Fact.May Be Absent" not in modeling.conventions:
        return
    for line, name, fields in modeling.fact_records(live, owners):
        if "May Be Absent" in fields and fields["May Be Absent"] not in modeling.answers("Fact.May Be Absent"):
            found.append((DRAFT_CHECK, path, line, f"invalid May Be Absent for {name}"))

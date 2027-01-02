"""Tables for expressions."""

import reading
import feel
import modeling
import source_text
import difflib
import re


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
def declared_tables(text, owner, columns, key):
    """-> (rows, findings) of the one table the section `owner` declares under these columns and this key, the rows
    left out where the table is missing, empty or incomplete, and a finding saying which."""

    spans = source_text.sections(text)
    tables = modeling.basic_tables(text).get(owner, [])
    matches = [table for table in tables
               if table["header"] == columns and table["key"] == key]
    line = spans.get(owner, (0, 0))[0] + 1
    if len(matches) != 1:
        return [], [(line, f"expected one declaration of {', '.join(columns)} in {owner}")]
    rows = matches[0]["rows"]
    if not rows:
        return [], [(matches[0]["line"], f"empty declaration in {owner}")]
    if any(len(cells) != len(columns) for _, cells in rows):
        return [], [(line, f"incomplete declaration in {owner}")]
    return rows, []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
def keyword_findings(text):

    owner = "Expressions § FEEL § Names"
    spans = source_text.sections(text)
    rows, problems = declared_tables(text, owner, ["Kept Word"], ["Kept Word"])
    if problems:
        return problems
    listed = {cells[0]: line for line, cells in rows}
    anchor = spans[owner][0] + 1
    found = ([(line, f"a word FEEL keeps the script's copy does not hold: {word}")
              for word, line in listed.items() if word not in feel.KEYWORDS] +
             [(anchor, f"a word the script keeps the file does not list: {word}")
              for word in feel.KEYWORDS if word not in listed])
    # the words both hold, each in its own order, the first out of its place alone reported
    pairs = zip((w for w in listed if w in feel.KEYWORDS), (w for w in feel.KEYWORDS if w in listed))
    moved = next((word for word, kept in pairs if word != kept), None)
    return found + ([(listed[moved], f"a word FEEL keeps out of the order of the script's copy: {moved}")] if moved else [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
def function_table_findings(text):
    columns = ["Function", "Takes", "Gives", "Accepts Items", "Does"]
    owner = "Expressions § FEEL § Its Functions"
    rows, problems = declared_tables(text, owner, columns, ["Function", "Takes"])
    if problems:
        return problems
    out = []
    copy, table = list(feel.FUNCTION_TABLE), [tuple(cells[:3]) for _, cells in rows]
    # the two compared as a diff, so a row added or left out is reported once, not as every row after it
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, table, copy, autojunk=False).get_opcodes():
        for k in range(i1, i2) if tag in ("replace", "delete") else ():
            out.append((rows[k][0], f"a function row the script's copy does not hold: {list(table[k])}"))
        for k in range(j1, j2) if tag in ("replace", "insert") else ():
            at = rows[min(i1, len(rows) - 1)][0]
            out.append((at, f"a function row the table does not hold, of the script's copy: {list(copy[k])}"))
    for ln, cells in rows:
        items = cells[3]
        if items != ("true" if cells[0] in feel.ITEMS_AS_ARGUMENTS else "false"):
            out.append((ln, f"a function the script's copy gives its items as arguments otherwise: {cells[0]}"))
    return out


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
def library_table_findings(text):

    home = "Expressions § FEEL § The Canon's Functions"
    prefix = home + reading.MARK
    spans = source_text.sections(text)
    columns = ["Function", "Takes", "Gives", "Values", "Does", "Body"]
    rows, out = [], []
    for owner in spans:
        if owner.startswith(prefix) and not reading.nested(owner[len(prefix):]):
            group, problems = declared_tables(text, owner, columns, ["Function"])
            rows.extend(group)
            out.extend(problems)
    if not rows:
        return out or [(spans.get(home, (0, 0))[0] + 1, "no canon function declarations")]
    copy, table = list(feel.LIBRARY), [tuple(cells[:4]) for _, cells in rows]
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, table, copy, autojunk=False).get_opcodes():
        for k in range(i1, i2) if tag in ("replace", "delete") else ():
            out.append((rows[k][0], f"a function row the script's copy does not hold: {list(table[k])}"))
        for k in range(j1, j2) if tag in ("replace", "insert") else ():
            out.append((rows[min(i1, len(rows) - 1)][0], f"a function row the table does not hold, of the script's copy: {list(copy[k])}"))
    names = [cells[0] for _, cells in rows]
    for at, (ln, cells) in enumerate(rows):
        body = cells[5].strip("`") if len(cells) > 5 else ""
        try:
            scope = {p: feel.parse_type(t) for p, t in feel.parameters(cells[1])}
        except feel.FeelError as e:
            out.append((ln, f"a parameter of no type FEEL names: {e}"))
            continue
        used = []
        kind, problems = feel.check(body, scope, used=used)
        out += [(ln, f"{p}: {cells[0]}") for p in problems]
        if kind is not None and kind != cells[2]:
            out.append((ln, f"a body giving {kind}, where its row gives {cells[2]}: {cells[0]}"))
        # Match calls in executable tokens, including calls to names the parser cannot yet resolve.
        code = feel.TOKEN.sub(lambda m: " " if m.lastgroup in ("comment", "at") else
                         " 0 " if m.lastgroup == "str" else m.group(), body)
        spans = [(m.start(), m.end(), n) for n in names for m in re.finditer(r"(?<![\w?])" + r"\s+".join(map(re.escape, n.split())) + r"\s*\(", code)]
        called = {n for s, e, n in spans if not any(s2 <= s and e <= e2 and (s2, e2) != (s, e) for s2, e2, _ in spans)}
        for later in names[at:]:
            if later in called:
                out.append((ln, f"a body calling itself or a function after it: {cells[0]} calls {later}"))
    return out

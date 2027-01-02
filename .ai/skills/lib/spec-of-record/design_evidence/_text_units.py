"""Text units for design documents."""

import reading
import constructs
from . import _canon_table_error as design_canon_table_error
import languages
from pathlib import PurePosixPath
import spec_text
import functools
import hashlib
import re
import subprocess


# @canon-spec: specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs
def logic_constructs():
    """-> the names of the logic constructs, read from the canon's Logic Constructs table, so a touched part of one
    stands for its whole construct."""
    import spec_checks
    home = spec_text.own_files() / "specs/methodology/modeling-constructs.md"
    table = spec_checks.first_table(spec_text.read(home), "Logic Constructs", "Construct", level=3) if home.is_file() else None
    names = {reading.MARK.join(c.lineage[1:]) for cells in (table[1] if table else [])
             for c in [c for c in reading.citations(cells[0]) if c.lineage[:1] == ("Constructs",) and len(c.lineage) > 1][:1]}
    if not names:
        raise design_canon_table_error.CanonTableError("specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs holds no table naming the logic constructs")
    return names
UNIT_HOME = "specs/methodology/design-workflow/design-refactor-refine.md"

# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
# where a change lies, as the table's input values name it, and the unit text_units gives it
UNITS_CARRIED_OUT = {"a part of a collection of entries": "that part alone",
                     "a part of a logic construct": "the whole construct",
                     "a section's own text outside its parts": "that text",
                     "a file's text before its first heading": "that text",
                     "a unit of code the search reads": "that unit of code",
                     "any other file": "the whole file"}


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
@functools.lru_cache(maxsize=None)
def unit_table_held(body=None):
    """A Unit's table, read in place from the canon or from the section text given, run for each place a change can
    lie; raises CanonTableError where the table names a place text_units does not carry out, leaves out one it does,
    or gives a place a unit other than the one text_units carries out, so the code holds no reading of the table of
    its own."""
    if body is None:
        body = spec_text.section_at_level(spec_text.read(spec_text.own_files() / UNIT_HOME), "A Unit", 5) or ""
    for _, kind, fields, tables, _ in constructs.declarations(body, {}):
        if kind == "Decision Table" and tables:
            values = {key: value for _, key, value in fields}
            conditions = [key.strip() for key in values["Conditions"].split(",")]
            places = re.findall(r'"([^"]*)"', values.get("Input Values", ""))
            if sorted(places) != sorted(UNITS_CARRIED_OUT):
                raise design_canon_table_error.CanonTableError(f"{UNIT_HOME} § A Unit names the places {', '.join(places)}, where the script carries "
                                      f"out {', '.join(UNITS_CARRIED_OUT)}")
            header = tables[0]["header"]
            rows = [dict(zip(header, cells)) for _, cells in tables[0]["rows"]]
            for where, unit in UNITS_CARRIED_OUT.items():
                given = constructs.evaluate(values, rows, conditions, [header[-1]], {conditions[0]: where})[header[-1]].strip()
                if given != unit:
                    raise design_canon_table_error.CanonTableError(f"{UNIT_HOME} § A Unit gives {where} {given}, where the script carries out {unit}")
            return True
    raise design_canon_table_error.CanonTableError(f"{UNIT_HOME} § A Unit: missing Decision Table")


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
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
    elif language := (search.LANGUAGES.get(PurePosixPath(path).suffix.lower()) or languages.variant(path)):
        found, _, gap, _ = parsed if parsed is not None else search.read_units("\n".join(lines), PurePosixPath(path).stem, language)
        # TAG_LIMIT speaks of the language and not of the file: a file it names no definition in is one unit, whole
        if gap and gap != search.TAG_LIMIT:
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
        shown = subprocess.run(["git", "show", "%s:%s" % (commit, path)], capture_output=True, cwd=root, **spec_text.NO_WINDOW)
        if shown.returncode != 0:
            return {}
        text = shown.stdout.decode("utf-8", errors="replace")
    return text_units(path, text)


def unit_file(unit):
    """-> the path of the file a unit lies in."""
    return reading.titles(unit)[0].split("::")[0].split(" [")[0]

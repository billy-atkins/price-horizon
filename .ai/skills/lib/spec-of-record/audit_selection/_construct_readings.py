"""Determine construct declarations and whole-table coverage for each reader."""

from . import _inputs as audit_inputs
import modeling
import hashlib
import json
import re
import reading
import spec_checks


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check § Reading an Existing Construct
def construct_blocks(lines):
    """Index whole declarations by the lines they own. None leaves the complete method in force."""
    import record_types
    import spec_text

    body = "\n".join(lines)
    # A plain text template can state a rule. An example containing a declaration needs its own reading.
    if re.search(r"(?im)^\s*\*\*(?:Extends|Nested|Configured By):|^[ \t]+\*\*Construct\b", body):
        return None
    for block in reading.blocks(body):
        if (not block.closed or block.info != "text" or block.quoted
                or "|" in block.content or "**" in block.content):
            return None
    errors = []
    blocks = {}
    sections = spec_text.sections(body)
    # A record's declaration may be external. Keep its own section conservative without widening siblings.
    for n, line in enumerate(lines):
        if line.startswith("**Records:**"):
            bounds = [span for span in sections.values() if span[0] <= n < span[1]]
            if not bounds:
                return None
            first, end = max(bounds)
            blocks.update(dict.fromkeys(range(first + 1, end + 1)))
    with modeling.reuse_declarations():
        declarations = modeling.declarations(body, sections, errors)
        if errors or len(declarations) != len(re.findall(r"(?im)^[ \t]*\*\*Construct\b", body)):
            return None
        basic = record_types.basic_tables(body)
    tables = [(n, kind, items) for n, kind, _, items, _ in declarations]
    for group in basic.values():
        for table in group:
            header = table["header"]
            if (not table["key"] or not set(table["key"]) <= set(header) or len(set(header)) != len(header)
                    or re.search(r"(?i)\b(?:trigger|from state|to state|guard|terminates|predecessors?|successors?)\s*\|",
                                 lines[table["line"] - 1])):
                return None
            tables.append((table["field"], "Basic Table", [table]))
    for start, kind, items in tables:
        if kind not in ("Basic Table", "Decision Table", "Algorithm", "Constraint", "DAG") or len(items) != 1:
            return None
        table = items[0]
        header = table.get("written", table["header"])
        if (not table["rows"] or len(set(header)) != len(header)
                or any(len(cells) != len(header) for _, cells in table["rows"])):
            return None
        end = table["rows"][-1][0]
        identity = hashlib.sha256("\n".join(lines[start-1:end]).encode()).hexdigest()
        for n in range(start, end + 1):
            if n in blocks:
                return None
            blocks[n] = (start, end, kind, identity)
    if any(n not in blocks and (line.lstrip().startswith("|") or
                                re.match(r"^\s*\*\*(?:Reference Key|Table Name|States|Transitions|Steps|Fields):", line))
           for n, line in enumerate(lines, 1)):
        return None
    return blocks


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check
class ConstructReadings:
    """Resolve the canon once per snapshot. Selection applies to prose as well as written constructs."""

    def __init__(self, texts, body):
        self.texts = texts
        self.files = {}
        self.units = {}
        self.packages = {}

        def rows(title, key, depth):
            table = spec_checks.first_table(body, title, key, depth)
            if not table:
                raise ValueError("Missing reading table " + title)
            columns, records = table
            found = {}
            for cells in records:
                row = dict(zip(columns, cells, strict=True))
                if not row[key] or row[key] in found:
                    raise ValueError("Missing or duplicate key in " + title)
                found[row[key]] = row
            return found

        def refs(row, *columns):
            result = []
            for column in columns:
                value = row.get(column, "")
                citations = [m.group(1) for m in spec_checks.CITATION.finditer(value)]
                if not citations or len(citations) != value.count("]("):
                    raise ValueError("Invalid construct reading in " + column)
                for name in citations:
                    if not texts.place(name, "rule")[1]:
                        raise ValueError("Missing construct reading " + name)
                result.extend(citations)
            return result

        check = rows("Classification of Reading Checks", "Check ID", 3).get("construct-selection", {})
        reading = rows("Reading a Check", "Check ID", 3).get("construct-selection", {})
        self.selection = refs(check, "Rule") + refs(reading, "Instructions", "Additional Rules")
        self.forms = {name: refs(row, "Instructions", "Rules") for name, row in
                      rows("Reading an Existing Construct", "Form", 4).items()}
        self.identity = hashlib.sha256(json.dumps([self.selection, self.forms], sort_keys=True).encode()).hexdigest()

    def blocks(self, unit):
        if unit not in self.units:
            path, numbers = self.texts.place(unit, "alone")
            if not path or not numbers or not path.endswith(".md"):
                return None
            if path not in self.files:
                self.files[path] = construct_blocks(self.texts.lines(path))
            blocks = self.files[path]
            found = {blocks[n] for n in numbers if n in blocks} if blocks is not None else {None}
            self.units[unit] = None if None in found else sorted(found)
        return self.units[unit]

    def bases(self, name):
        path, numbers = self.texts.place(name, "rule")
        if " § Constructs § " not in name:
            return
        interfaces = False
        for n in sorted(numbers):
            line = self.texts.lines(path)[n-1]
            if line.startswith("**Implements:**"):
                interfaces = True
            elif line.startswith("**Extends:**") or (interfaces and line.startswith("  - ")):
                inherited = [c.written for c in reading.citations(line) if not c.file and c.lineage[:1] == ("Constructs",) and len(c.lineage) > 1]
                if len(inherited) != 1 or not self.texts.place(path + " " + inherited[0], "rule")[1]:
                    raise ValueError("Missing base of " + name)
                yield path + " " + inherited[0]
            else:
                interfaces = False

    def package(self, forms):
        if forms not in self.packages:
            needed = set(forms)
            if forms:
                needed.add("Every construct")
            # Computed values and clocks can be implicit in a condition, step or referenced fact.
            if forms - {"Basic Table"}:
                needed.update(("Expression", "Time", "Other clock"))
            names = set(self.selection)
            for kind in needed:
                if kind not in self.forms:
                    raise ValueError("Missing construct reading for " + kind)
                names.update(self.forms[kind])
            pending = list(names)
            while pending:
                for base in self.bases(pending.pop()):
                    if base not in names:
                        names.add(base)
                        pending.append(base)
            self.packages[forms] = sorted(names)
        return self.packages[forms]


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check
def construct_readings(texts):
    if not hasattr(texts, "construct_readings"):
        body = "\n".join(texts.lines(audit_inputs.READING_UNITS) or ())
        texts.construct_readings = (ConstructReadings(texts, body)
                                    if "#### Reading an Existing Construct" in body else None)
    return texts.construct_readings


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check § Reading an Existing Construct
def whole_table_owners(texts, data, keys):
    """Assign each Basic Table to the first outstanding part in source order, before trying share boundaries."""
    first = {}
    for key in keys:
        check, unit, place = data["judgments"][key]
        if check != audit_inputs.CONSTRUCT_READING or place:
            continue
        readings = construct_readings(texts)
        if not readings:
            break
        for start, end, kind, _ in readings.blocks(unit) or ():
            if kind == "Basic Table":
                path, lines = texts.place(unit, "alone")
                owner = (min(lines), key)
                first[path, start] = min(first.get((path, start), owner), owner)
    owners = {}
    for (_, start), (_, key) in first.items():
        owners.setdefault(key, []).append(start)
    return owners

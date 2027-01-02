"""Texts for audit run."""

from . import _construct_readings as audit_construct_readings
import audit_evidence

import design_evidence
from . import _inputs as audit_inputs
from . import _revisions as audit_revisions
import constructs
import languages
import project_scope
from pathlib import Path
import search
import spec_checks
import spec_text
import hashlib
import json
import re
import reading
import record_checks
import subprocess


class Texts:
    """The files' texts read once, LF endings, and the lines a place names."""

    def __init__(self, root, run=None):
        self.root, self.held, self.units, self.heads, self.places, self.before = Path(root), {}, {}, {}, {}, {}
        self.tables, self.said, self.code, self.snapshots = {}, {}, {}, {}
        self.parsed, self.alignments, self.speakers = {}, {}, {}
        self.annotations = {}
        data = run or {}
        self.readers = data.get("fixture readers", {})
        self.stack = data.get("stack context", {})
        self.callers = data.get("script callers", {})
        self.predecessors = data.get("predecessors", {})
        self.dependents = {rows[0][1]: [row[2] for row in rows]
                           for rows in data.get("comparisons", {}).values() if rows}
        self.changes = {}
        self.script_readings, self.script_statements = {}, {}
        self.logic = None

    def lines(self, path):
        if path not in self.held:
            full = self.root / path
            self.held[path] = (spec_text.audit_read(full.read_text, encoding="utf-8", errors="replace").split("\n")
                               if full.is_file() else None)
        return self.held[path]

    # @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
    def reached(self, path):
        """-> the 1-based lines of a file an audit reads: of the project's root instructions, those Spec of Record adds."""
        return spec_text.lines_reached(path, "\n".join(self.lines(path) or []))

    def parse(self, path):
        """Share the search's reading of a script between unit selection, references and annotations."""
        import search
        if path not in self.parsed:
            language = search.LANGUAGES.get(Path(path).suffix.lower()) or languages.variant(path)
            self.parsed[path] = (search.read_units("\n".join(self.lines(path)), Path(path).stem, language)
                                 if language else ([], [], "", None))
        return self.parsed[path]

    # @canon-spec: specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs
    def units_of(self, path):
        if path not in self.units:
            lines = self.lines(path)
            parsed = self.parse(path) if lines is not None and path.endswith(".py") else None
            if lines is not None and path.endswith(".md") and self.logic is None:
                self.logic = frozenset(design_evidence.logic_constructs())
            self.units[path] = design_evidence.text_units(path, "\n".join(lines), logic=self.logic, parsed=parsed) if lines is not None else {}
        return self.units[path]

    def table_lines(self, path):
        """-> {the 1-based number of each line of a file's tables: its text}."""
        if path not in self.tables:
            self.tables[path] = {line.number: line.text for line in reading.lines("\n".join(self.lines(path) or []))
                                 if line.kind == reading.TABLE}
        return self.tables[path]

    def annotation_lines(self, path):
        """Read comments in the whole source before selecting a unit's lines."""
        if path not in self.annotations:
            text = "\n".join(self.lines(path) or ())
            self.annotations[path] = dict(project_scope.annotation_lines(text, path, parsed=self.parsed.get(path)))
        return self.annotations[path]

    # @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
    def annotated(self, passage):
        """-> what is read with a section a line of code cites, `path:line`: the unit of code the spec annotation there
        covers, `path:first-last`, from the first comment line above it. The unit is the function, method or class
        starting under the annotation, or else the one the annotation stands in. It is the module where nothing but
        comments stands above, and otherwise just the covered statement. A passage of a Markdown file is itself."""
        path, _, line = passage.rpartition(":")
        if path.endswith(".md") or self.lines(path) is None:
            return passage
        lines, line = self.lines(path), int(line)
        if path not in self.code:
            units, _, _, comments = self.parse(path)
            self.code[path] = ([u for u in units if u[1] not in ("module", "file")],
                               (comments or set()).union(self.annotation_lines(path)))
        units, comments = self.code[path]
        first = last = under = line
        while first - 1 in comments:
            first -= 1
        while under <= len(lines) and (under == line or under in comments or not lines[under - 1].strip()):
            under += 1
        marks = under  # the decorators or attributes of a unit, which a language's reading may leave out of it
        if under <= len(lines) and lines[under - 1].lstrip()[:1] in ("@", "["):
            while marks < len(lines) and lines[marks - 1].strip() and all(u[2] != marks for u in units):
                marks += 1
        starting = [u for u in units if u[1] != "constant" and u[2] in (under, marks)]
        around = [u for u in units if u[1] != "constant" and u[2] < line <= u[3]]
        if starting or around:
            _, _, start, last = min(starting or around, key=lambda u: u[3] - u[2])
            first = first if starting else start
        elif all(n in comments or not lines[n - 1].strip() for n in range(1, first)):
            first, last = 1, max(n for n, text in enumerate(lines, 1) if text.strip())
        else:
            last = max([u[3] for u in units if u[2] == under] or [under])
            if path.endswith(".py"):
                import ast
                try:
                    tree = ast.parse("\n".join(lines))
                except SyntaxError:
                    pass
                else:
                    last = next((node.end_lineno for node in ast.walk(tree)
                                 if isinstance(node, ast.stmt) and node.lineno == under), last)
        return "%s:%d-%d" % (path, first, last)

    def row(self, index, label):
        """-> the lines of a directory's index that are the row describing a name, the name linked or not."""
        at = re.compile(r"^\|\s*\[?`" + re.escape(label) + "`")
        return {n for n, line in self.table_lines(index).items() if at.match(line)}

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def script_reading(self, check, unit, place):
        if check == audit_inputs.HOME_HOLDS and unit.endswith(".py"):
            return audit_evidence.script_reading(self, unit, place)
        return None

    def place(self, name, role="pair"):
        """-> (path, the 1-based lines a place names) or (None, None) for a place no file holds. A unit judged alone is
        the unit text_units names, its own text and no section beneath it, a file's name its text before its first
        heading, and a keyed part that is no unit the section holding it. In a pair a file's name is the file whole and
        a section is its unit, with its records where its own text is only their label. A rule a check
        enforces, named by its section, is taken with the sections beneath it. Lines of a file are those lines, and a
        directory its index."""
        if (name, role) not in self.places:
            self.places[name, role] = self.find(name.strip(), role)
        return self.places[name, role]

    def find(self, name, role):
        found = audit_inputs.LINES.match(name)
        if found and self.lines(design_evidence.unit_file(found.group(1))) is not None:
            runs = [run.split("-") for run in found.group(2).split(",")]
            return design_evidence.unit_file(found.group(1)), {n for run in runs for n in range(int(run[0]), int(run[-1]) + 1)}
        row = audit_inputs.ROW.match(name)
        if row and self.lines(row.group(1)) is not None:
            return row.group(1), self.row(row.group(1), row.group(2))
        name = name.strip("`")
        path = design_evidence.unit_file(name)
        keyed = reading.KEYED.match(name)
        if keyed and self.lines(path) is not None and name not in self.units_of(path):
            name = keyed.group(1)  # a keyed part that is no unit of its own is read as the section holding it
        if name.endswith("/") and self.lines(name + "index.md") is not None:
            return name + "index.md", set(range(1, len(self.lines(name + "index.md")) + 1))
        lines = self.lines(path)
        if lines is None:
            return None, None
        units = self.units_of(path)
        if name == path and not (role == "alone" and name in units):
            return path, set(range(1, len(lines) + 1))
        if role == "rule" and keyed and path.startswith(record_checks.CHECK_DIRECTORY):
            if name != keyed.string or name not in units:
                return None, None
            # A named check needs its group heading and return citation, never the other records.
            section = keyed.group(1)
            group = reading.parted_last(section)[0]
            return path, set().union(*(units[key][1] for key in (group, section, name) if key in units))
        if role != "rule" and name in units:
            numbers = set(units[name][1])
            if path.endswith(".py") and "::" in name and numbers:
                first = min(numbers)
                start = first
                while start > 1 and lines[start - 2].lstrip().startswith("#"):
                    start -= 1
                if any(n in self.annotation_lines(path) for n in range(start, first)):
                    numbers.update(range(start, first))
            if role == "pair" and self.records_alone(name):
                numbers.update(*(set(value[1]) for unit, value in units.items() if unit.startswith(name + " [")))
            return path, numbers
        if path not in self.heads:
            self.heads[path] = reading.sections("\n".join(lines))
        cited = reading.parse_citation(name)
        span = self.heads[path].get(cited.lineage) if cited else None
        if span is None:
            return (path, set(units[name][1])) if name in units else (None, None)
        return path, set(range(span.line, span.subtree_ends))

    def text(self, name, role="pair"):
        """-> the text a place names, or the name itself where no file holds it."""
        path, numbers = self.place(name, role)
        if path is None:
            return name
        lines = self.lines(path)
        return "\n".join(lines[n - 1] for n in sorted(numbers) if 0 < n <= len(lines))

    def saying(self, path, numbers):
        """-> (the unit of a file saying a passage, given by its lines; the unit's lines): the first unit holding any of
        them, the label of a section's records left out, since the record under the label is what a passage opening on it
        says; the file and the passage's own lines where no unit holds one."""
        lines = self.lines(path)
        said = {n for n in numbers if 0 < n <= len(lines) and lines[n - 1].strip() != audit_inputs.RECORDS_LABEL} or numbers
        # Index the first unit in name order per line once, including overlapping units.
        if path not in self.speakers:
            owners = {}
            for unit, (_, occupied) in sorted(self.units_of(path).items()):
                for number in occupied:
                    owners.setdefault(number, unit)
            self.speakers[path] = owners
        owners = self.speakers[path]
        unit = min((owners[n] for n in said if n in owners), default=None)
        return (unit, set(self.units_of(path)[unit][1])) if unit is not None else (path, numbers)

    def records_alone(self, name):
        """Return whether only the records label follows the heading."""
        lines = [line.strip() for line in self.text(name, "alone").split("\n") if line.strip()]
        return reading.nested(name) and self.place(name, "alone")[0] is not None and lines[1:] == [audit_inputs.RECORDS_LABEL]

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § The Text Read With a Unit
    def earlier(self, base, unit, role):
        """Return precisely the source lines that delivery supplies for this comparison."""
        _, lines = self.earlier_lines(base, unit, role)
        return "\n".join(lines.values())

    def prior_definition(self, base, path, unit, prior):
        """Find what a newly named definition inherited or replaced. An insertion has no earlier lines.
        Equal lines can come from a function from which this one was extracted. A deletion with no current
        side cannot supply a predecessor merely because it stands next to the insertion."""
        import difflib
        key = base, path
        if key not in self.alignments:
            self.alignments[key] = difflib.SequenceMatcher(
                None, prior.lines(path), self.lines(path), autojunk=False).get_opcodes()
        current = self.units_of(path)[unit][1]
        first, last = min(current), max(current)
        earlier = set()
        for op, i, end, j, stop in self.alignments[key]:
            if op in ("insert", "delete") or stop < first or j >= last:
                continue
            overlap = current.intersection(range(j + 1, stop + 1))
            if op == "equal":
                earlier.update(n + i - j for n in overlap if prior.lines(path)[n + i - j - 1].strip())
            elif overlap:
                replaced = set(range(i + 1, end + 1))
                if len(overlap) < stop - j:
                    # A single diff block can insert a helper and change its neighbor's signature.
                    # The lines of that surviving neighbor already have their own comparison.
                    for name, (_, old) in prior.units_of(path).items():
                        if name == path or replaced.isdisjoint(old):
                            continue
                        pair = self.units_of(path).get(name)
                        if pair and not pair[1].isdisjoint(range(j + 1, stop + 1)):
                            replaced.difference_update(old)
                earlier.update(replaced)
        return earlier

    def earlier_lines(self, base, unit, role):
        """Supply the earlier unit, or the lines a newly named definition actually replaced. A section
        missing from an earlier document still needs the document. Line addresses for the rest of a
        module or document are resolved by its own name at the base."""
        path = self.place(unit, role)[0] or design_evidence.unit_file(unit)
        moved = self.predecessors.get(unit)
        if moved:
            path = moved[0]
        if (base, path) not in self.before:
            if base not in self.snapshots:
                self.snapshots[base] = design_evidence.kept_copy(self.root, base)
            kept, old = self.snapshots[base], None
            if kept is not None and not isinstance(kept, spec_text.CommitTree):
                source = kept / path
                try:
                    old = design_evidence.text_of_bytes(spec_text.audit_read(source.read_bytes))
                except FileNotFoundError:
                    pass
            else:
                # Only a successful tree listing can establish that the file was absent.
                try:
                    if kept is None:
                        kept = self.snapshots[base] = spec_text.CommitTree(self.root, base)
                    if path in kept.store["files"]:
                        oid = kept.store["files"][path]
                        old = design_evidence.text_of_bytes(spec_text.audit_read(kept.run_git, ["git", "cat-file", "blob", oid], self.root))
                except subprocess.CalledProcessError as error:
                    raise ValueError(f"cannot read {path} at {base}: {error.stderr or error}") from error
            self.before[base, path] = Texts(self.root)
            self.before[base, path].held[path] = old.split("\n") if old is not None else None
        there = self.before[base, path]
        lines = there.lines(path)
        if lines is None:
            return path, {}
        if moved:
            return path, {n: lines[n - 1] for n in moved[1]}
        found, numbers = there.place(path, "alone") if audit_inputs.LINES.match(unit) else there.place(unit, role)
        if not found and unit.startswith(path + "::") and unit in self.units_of(path):
            numbers = self.prior_definition(base, path, unit, there)
        elif not found:
            numbers = range(1, len(lines) + 1)
        return path, {n: lines[n - 1] for n in sorted(numbers) if 0 < n <= len(lines)}


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists
# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
def check_sources(texts, cited):
    """Include each enforced section's check sources in its evidence, including those of descendants."""
    sources = set()
    for section in cited:
        path = reading.parted(section)[0]
        body = "\n".join(texts.lines(path) or ())
        for owner, group, _ in record_checks.check_references(path, body):
            if owner == section or reading.beneath(owner, section):
                if not group or not group.startswith(record_checks.CHECK_DIRECTORY):
                    raise ValueError(f"invalid check reference for {owner}")
                file = reading.parted(group)[0]
                if record_checks.group_rule(file, "\n".join(texts.lines(file) or ())) != (group, owner):
                    raise ValueError(f"unresolved or inconsistent check reference for {owner}")
                sources.add(group)
    return sorted(sources)


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def methods(root, texts):
    """-> {check: (where its method is found, the method's text, the text of the sections its row cites in Enforces)}:
    a check's method its row of the reading checks' table, its subsection there and the file that subsection names;
    none where the project holds no table of reading checks."""
    if not (Path(root) / audit_inputs.READING_CHECKS).is_file():
        return {}
    table = spec_checks.first_table(spec_text.read(Path(root) / audit_inputs.READING_CHECKS), "Specification Reading Checks", "Audit")
    held = texts.place(audit_inputs.READING_CHECKS + " § Specification Reading Checks", "rule")[1] or ()
    rows = [line for n, line in texts.table_lines(audit_inputs.READING_CHECKS).items() if n in held]
    out = {}
    for row in (table[1] if table else []):
        check = row[0]
        slug = audit_inputs.METHODS + re.sub(r"[^a-z0-9]+", "-", check.lower()).strip("-") + ".md"
        cited = [m.group(1) for m in spec_checks.CITATION.finditer(row[table[0].index("Enforces")])]
        line = next((l for l in rows if check in constructs.cells(l)), "")
        own = texts.text("%s § Specification Reading Checks § %s" % (audit_inputs.READING_CHECKS, check), "rule")
        method = "\n".join((line, own, texts.text(slug)))
        where = ["%s § Specification Reading Checks § %s" % (audit_inputs.READING_CHECKS, check), slug] + cited
        groups = check_sources(texts, cited)
        # Track all sources for freshness. The package selects its own named tests for delivery.
        out[check] = (where, method, [texts.text(c, "rule") for c in cited + groups])
    return out


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
def fingerprint(texts, held, check, unit, place):
    """Identify a reading by its role, locations, evidence and governing rules. Frame each list separately."""
    _, method, enforced = held[check]
    digest = hashlib.sha256()
    kind = audit_revisions.companion_kind(place)
    role = place or ""
    if kind == search.STACK_TERMS:
        # Read in file order, including across a shift from a one-digit to a two-digit line.
        def position(name):
            path, _, lines = name.rpartition(":")
            return path, int(lines.partition("-")[0])

        stack = texts.stack
        current = [(stable_place(name), texts.text(name)) for name in sorted(stack["passages"], key=position)]
        lost = [(stable_place(name), stack["lost"][name]) for name in sorted(stack["lost"], key=position)]
        evidence = [json.dumps([stack["missing"], current, lost], ensure_ascii=False)]
    elif kind == audit_revisions.READERS:
        evidence = [texts.text(test) for test in texts.readers.get(unit, ())]
    elif kind in (audit_revisions.EARLIER, audit_revisions.REPLACED):
        role = kind
        evidence = [texts.earlier(place[len(kind):].partition(",")[0], unit, audit_revisions.role_of(place))]
        if place.endswith(audit_revisions.DEPENDING):
            evidence.insert(0, audit_revisions.DEPENDING)
            for passage in texts.dependents.get(unit, ()):
                evidence.extend((stable_place(passage), texts.text(passage)))
    else:
        evidence = [texts.text(place)] if kind == "source" else []
    location = [stable_place(unit), stable_place(role)]
    if check == "Finished style" and not place:
        path = design_evidence.unit_file(unit)
        if not hasattr(texts, "scope"):
            texts.scope = spec_text.scope_tree(texts.root)
        location = [json.dumps(sorted(texts.scope.read_by(path))), Path(path).suffix,
                    reading.parted(unit)[2]]
    if place == audit_revisions.READERS:
        location.extend(stable_place(t) for t in texts.readers.get(unit, ()))
    def scalar(part):
        data = part.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)

    def sequence(items):
        digest.update(len(items).to_bytes(8, "big"))
        for item in items:
            scalar(item)
    for part in ("audit-answer-5", check, audit_revisions.role_of(place)):
        scalar(part)
    sequence(location)
    scalar(texts.text(unit, audit_revisions.role_of(place)))
    script_read = texts.script_reading(check, unit, place)
    if script_read:
        sequence(["script citation", audit_evidence.runs_of(script_read.current), audit_evidence.runs_of(script_read.prior)])
        for entry in script_read.entries:
            sequence([entry, texts.text(entry)])
    if check == audit_inputs.CONSTRUCT_READING and not place:
        readings = audit_construct_readings.construct_readings(texts)
        if readings:
            evidence.append(readings.identity)
            evidence.extend(block[3] for block in readings.blocks(unit) or ())
    sequence(evidence)
    scalar(method)
    if check == audit_inputs.SKILL_FORM and reading.nested(unit) and not unit.endswith("]"):
        for group in check_sources(texts, [unit]):
            scalar(group)
            scalar(texts.text(group, "rule"))
    sequence(enforced)
    return digest.hexdigest()


def stable_place(name):
    """A line address identifies its file, not its incidental offset in that file."""
    match = audit_inputs.LINES.match(name)
    return match.group(1) if match else name


def key_of(check, unit, place):
    return "%s | %s" % (check, unit) + (" -> " + place if place else "")

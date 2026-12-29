"""An audit of the specs run by readers, its answers kept: the judgments a run lists, the fingerprint of the text an
answer was given on, the answers kept by that text, the shares the owed judgments are packed into, the taking in of
the readers' answers, and the report written from them. Standard library and the code the skills share only. The
list of an audit's units and pairs is derived from the independent readings in design_documents."""

from contextvars import ContextVar
from functools import lru_cache, wraps
import hashlib
import itertools
import json
import os
import re
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

import constructs
import design_documents as designs
import reading
import search
import spec_checks
import spec_text

READING_CHECKS = spec_text.READING_CHECKS
METHODS = "specs/methodology/semantic-check-methods/"
READING_UNITS = METHODS + "reading-units.md"
LIMITS_HOME = "specs/methodology/design-workflow/audit-assignment.md"
# @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share
# the files the entry cost counts for every reader, before its brief, its share and its checks' methods
ENTRY = ("specs/AGENTS.md", "specs/methodology/glossary/glossary.md")
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# the checks whose pairs the script finds by a search, a file's directory or the tests, by their names in the table's
# Audit column
INDEX_DESCRIPTIONS = "Index descriptions"
RULE_LIVES, HOME_HOLDS, SUMMARIES = "Where a rule lives", "Whether the home holds the fact", "Directory summary currency"
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
SKILL_FORM = "Skill form"
RUN = ".assignment.json"  # the run's file beside its report, where the design script reads a run's revisions
FORM = 4  # the form of a run's file, so a run packed in another form is refused and never misread
BRIEF_TOKENS = 600
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
RECORDS_LABEL = "**Records:**"  # the line a section's records stand under
PIECE = 24000  # the characters of a printed piece, fewer than an agent's tool was seen to cut a command's output at
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
ANNOTATION = re.compile(r"^\W*@(?:app|canon)-spec ")  # a spec annotation's line, a comment in any language
ROW = re.compile(r"^(.+/index\.md) row `([^`]+)`$")  # a directory's index and the row it gives one name
LINES = re.compile(r"^`?(.+?)`?(?::| lines? )(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)$")  # a file's lines, one run or several


_timing = ContextVar("audit_timing", default=None)
PROGRESS_SECONDS = 15


def write_timing(path, event):
    try:
        with open(path, "a", encoding="utf-8") as stream:
            stream.write(json.dumps(event) + "\n")
    except (OSError, ValueError) as error:
        print(f"Cannot write audit timings: {error}", file=sys.stderr)


def watch_operation(stop, record, destination, began):
    """Report even a single blocking search while the calling thread waits for it."""
    while not stop.wait(PROGRESS_SECONDS):
        chain = record.get("active", [])[:]
        if not chain:
            continue
        now = time.perf_counter_ns()
        progress = dict(pid=record["pid"], operation=record["operation"], started_ns=record["started_ns"],
                        elapsed_ns=now - began, phase_ns=now - chain[-1][1],
                        stack=[name for name, _ in chain], counts=record["counts"].copy())
        if destination:
            write_timing(destination + ".progress.jsonl", progress)
        print("Audit %.1fs | %s (%.1fs) | %s" % (
            progress["elapsed_ns"] / 1e9, " > ".join(progress["stack"]), progress["phase_ns"] / 1e9,
            " ".join(f"{k}={v}" for k, v in progress["counts"].items())), file=sys.stderr, flush=True)


def measured(function, label=None):
    """Collect inclusive timings and publish progress for long preparation and join operations."""
    name = label or getattr(function, "__qualname__", type(function).__name__)
    @wraps(function)
    def timed(*args, **kwargs):
        record = _timing.get()
        owner = record is None
        if owner:
            destination = os.environ.get("SPEC_OF_RECORD_AUDIT_TIMINGS")
            watch = name in ("start", "Run.join")
            if not destination and not watch:
                return function(*args, **kwargs)
            record = dict(operation=name, pid=os.getpid(), started_ns=time.time_ns(), phases={}, counts={},
                          active=[], ok=False)
            token = _timing.set(record)
        phase = record["phases"].setdefault(name, dict(calls=0, wall_ns=0, cpu_ns=0))
        phase["calls"] += 1
        wall, cpu = time.perf_counter_ns(), time.process_time_ns()
        record["active"].append((name, wall))
        if owner and watch:
            stop = threading.Event()
            worker = threading.Thread(target=watch_operation, args=(stop, record, destination, wall), daemon=True)
            try:
                worker.start()
            except RuntimeError:
                watch = False
        try:
            result = function(*args, **kwargs)
            if owner:
                record["ok"] = True
            return result
        finally:
            record["active"].pop()
            phase["wall_ns"] += time.perf_counter_ns() - wall
            phase["cpu_ns"] += time.process_time_ns() - cpu
            if owner:
                _timing.reset(token)
                if watch:
                    stop.set()
                    worker.join(timeout=0.1)
                record.pop("active", None)
                if destination:
                    write_timing(destination, record)
    return timed


def count_work(name, number):
    record = _timing.get()
    if record is not None:
        counts = record["counts"]
        counts[name] = counts.get(name, 0) + number


def tokens(text):
    """-> an estimate of the tokens a text costs a reader, four characters to a token."""
    return len(text) // 4


class Texts:
    """The files' texts read once, LF endings, and the lines a place names."""

    def __init__(self, root, run=None):
        self.root, self.held, self.units, self.heads, self.places, self.before = Path(root), {}, {}, {}, {}, {}
        self.tables, self.said, self.code, self.snapshots = {}, {}, {}, {}
        self.parsed, self.alignments, self.speakers = {}, {}, {}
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
            self.held[path] = (designs.audit_read(full.read_text, encoding="utf-8", errors="replace").split("\n")
                               if full.is_file() else None)
        return self.held[path]

    # @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
    def reached(self, path):
        """-> the 1-based lines of a file an audit reads: of the project's root instructions, those Spec of Record adds."""
        return spec_text.lines_reached(path, "\n".join(self.lines(path) or []))

    def parse(self, path):
        """Share the search's reading of a script between unit selection, references and annotations."""
        import search
        if path not in self.parsed:
            language = search.LANGUAGES.get(Path(path).suffix.lower()) or search.languages.variant(path)
            self.parsed[path] = (search.read_units("\n".join(self.lines(path)), Path(path).stem, language)
                                 if language else ([], [], "", set()))
        return self.parsed[path]

    # @canon-spec specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs
    def units_of(self, path):
        if path not in self.units:
            lines = self.lines(path)
            parsed = self.parse(path) if lines is not None and path.endswith(".py") else None
            if lines is not None and path.endswith(".md") and self.logic is None:
                self.logic = frozenset(designs.logic_constructs())
            self.units[path] = designs.text_units(path, "\n".join(lines), logic=self.logic, parsed=parsed) if lines is not None else {}
        return self.units[path]

    def table_lines(self, path):
        """-> {the 1-based number of each line of a file's tables: its text}."""
        if path not in self.tables:
            self.tables[path] = {line.number: line.text for line in reading.lines("\n".join(self.lines(path) or []))
                                 if line.kind == reading.TABLE}
        return self.tables[path]

    # @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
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
            self.code[path] = [u for u in units if u[1] not in ("module", "file")], (comments or set()) | {
                n for n, text in enumerate(lines, 1) if ANNOTATION.match(text)}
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

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def script_reading(self, check, unit, place):
        if check == HOME_HOLDS and unit.endswith(".py"):
            import audit_evidence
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
        found = LINES.match(name)
        if found and self.lines(designs.unit_file(found.group(1))) is not None:
            runs = [run.split("-") for run in found.group(2).split(",")]
            return designs.unit_file(found.group(1)), {n for run in runs for n in range(int(run[0]), int(run[-1]) + 1)}
        row = ROW.match(name)
        if row and self.lines(row.group(1)) is not None:
            return row.group(1), self.row(row.group(1), row.group(2))
        name = name.strip("`")
        path = designs.unit_file(name)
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
        if role != "rule" and name in units:
            numbers = set(units[name][1])
            if path.endswith(".py") and "::" in name and numbers:
                first = min(numbers)
                start = first
                while start > 1 and lines[start - 2].lstrip().startswith("#"):
                    start -= 1
                if any(ANNOTATION.match(line) for line in lines[start - 1:first - 1]):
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
        said = {n for n in numbers if 0 < n <= len(lines) and lines[n - 1].strip() != RECORDS_LABEL} or numbers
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
        return " § " in name and self.place(name, "alone")[0] is not None and lines[1:] == [RECORDS_LABEL]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § The Text Read With a Unit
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
        path = self.place(unit, role)[0] or designs.unit_file(unit)
        moved = self.predecessors.get(unit)
        if moved:
            path = moved[0]
        if (base, path) not in self.before:
            if base not in self.snapshots:
                self.snapshots[base] = designs.kept_copy(self.root, base)
            kept, old = self.snapshots[base], None
            if kept is not None and not isinstance(kept, spec_text.CommitTree):
                source = kept / path
                try:
                    old = designs.text_of_bytes(designs.audit_read(source.read_bytes))
                except FileNotFoundError:
                    pass
            else:
                # Only a successful tree listing can establish that the file was absent.
                try:
                    if kept is None:
                        kept = self.snapshots[base] = spec_text.CommitTree(self.root, base)
                    if path in kept.store["files"]:
                        oid = kept.store["files"][path]
                        old = designs.text_of_bytes(designs.audit_read(kept.run_git, ["git", "cat-file", "blob", oid], self.root))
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
        found, numbers = there.place(path, "alone") if LINES.match(unit) else there.place(unit, role)
        if not found and unit.startswith(path + "::") and unit in self.units_of(path):
            numbers = self.prior_definition(base, path, unit, there)
        elif not found:
            numbers = range(1, len(lines) + 1)
        return path, {n: lines[n - 1] for n in sorted(numbers) if 0 < n <= len(lines)}


CONSTRUCT_READING = "Construct choice and form"


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check § Reading an Existing Construct
def construct_blocks(lines):
    """Index whole declarations by the lines they own. None leaves the complete method in force."""
    import record_types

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
    sections = record_types.sections(body)
    # A record's declaration may be external. Keep its own section conservative without widening siblings.
    for n, line in enumerate(lines):
        if line.startswith("**Records:**"):
            bounds = [span for span in sections.values() if span[0] <= n < span[1]]
            if not bounds:
                return None
            first, end = max(bounds)
            blocks.update(dict.fromkeys(range(first + 1, end + 1)))
    with constructs._reuse_declarations():
        declarations = constructs.declarations(body, sections, errors)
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


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check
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
                inherited = re.findall(r"`(§ Constructs § [^`]+)`", line)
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


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check
def construct_readings(texts):
    if not hasattr(texts, "construct_readings"):
        body = "\n".join(texts.lines(READING_UNITS) or ())
        texts.construct_readings = (ConstructReadings(texts, body)
                                    if "#### Reading an Existing Construct" in body else None)
    return texts.construct_readings


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check § Reading an Existing Construct
def whole_table_owners(texts, data, keys):
    """Assign each Basic Table to the first outstanding part in source order, before trying share boundaries."""
    first = {}
    for key in keys:
        check, unit, place = data["judgments"][key]
        if check != CONSTRUCT_READING or place:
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


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def methods(root, texts):
    """-> {check: (where its method is found, the method's text, the text of the sections its row cites in Enforces)}:
    a check's method its row of the reading checks' table, its subsection there and the file that subsection names;
    none where the project holds no table of reading checks."""
    if not (Path(root) / READING_CHECKS).is_file():
        return {}
    table = spec_checks.first_table(spec_text.read(Path(root) / READING_CHECKS), "Specification Reading Checks", "Audit")
    held = texts.place(READING_CHECKS + " § Specification Reading Checks", "rule")[1] or ()
    rows = [line for n, line in texts.table_lines(READING_CHECKS).items() if n in held]
    out = {}
    for row in (table[1] if table else []):
        check = row[0]
        slug = METHODS + re.sub(r"[^a-z0-9]+", "-", check.lower()).strip("-") + ".md"
        cited = [m.group(1) for m in spec_checks.CITATION.finditer(row[table[0].index("Enforces")])]
        line = next((l for l in rows if check in constructs._cells(l)), "")
        own = texts.text("%s § Specification Reading Checks § %s" % (READING_CHECKS, check), "rule")
        method = "\n".join((line, own, texts.text(slug)))
        where = ["%s § Specification Reading Checks § %s" % (READING_CHECKS, check), slug] + cited
        out[check] = (where, method, [texts.text(c, "rule") for c in cited])
    return out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
def fingerprint(texts, held, check, unit, place):
    """Identify a reading by its role, locations, evidence and governing rules. Frame each list separately."""
    _, method, enforced = held[check]
    digest = hashlib.sha256()
    kind = companion_kind(place)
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
    elif kind == READERS:
        evidence = [texts.text(test) for test in texts.readers.get(unit, ())]
    elif kind in (EARLIER, REPLACED):
        role = kind
        evidence = [texts.earlier(place[len(kind):].partition(",")[0], unit, role_of(place))]
        if place.endswith(DEPENDING):
            evidence.insert(0, DEPENDING)
            for passage in texts.dependents.get(unit, ()):
                evidence.extend((stable_place(passage), texts.text(passage)))
    else:
        evidence = [texts.text(place)] if kind == "source" else []
    location = [stable_place(unit), stable_place(role)]
    if check == "Finished style" and not place:
        path = designs.unit_file(unit)
        if not hasattr(texts, "scope"):
            texts.scope = spec_text.scope_tree(texts.root)
        location = [json.dumps(sorted(texts.scope.read_by(path))), Path(path).suffix,
                    unit.partition(" § ")[2]]
    if place == READERS:
        location.extend(stable_place(t) for t in texts.readers.get(unit, ()))
    def scalar(part):
        data = part.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)

    def sequence(items):
        digest.update(len(items).to_bytes(8, "big"))
        for item in items:
            scalar(item)
    for part in ("audit-answer-5", check, role_of(place)):
        scalar(part)
    sequence(location)
    scalar(texts.text(unit, role_of(place)))
    reading = texts.script_reading(check, unit, place)
    if reading:
        sequence(["script citation", runs_of(reading.current), runs_of(reading.prior)])
        for entry in reading.entries:
            sequence([entry, texts.text(entry)])
    if check == CONSTRUCT_READING and not place:
        readings = construct_readings(texts)
        if readings:
            evidence.append(readings.identity)
            evidence.extend(block[3] for block in readings.blocks(unit) or ())
    sequence(evidence)
    scalar(method)
    sequence(enforced)
    return digest.hexdigest()


def stable_place(name):
    """A line address identifies its file, not its incidental offset in that file."""
    match = LINES.match(name)
    return match.group(1) if match else name


def key_of(check, unit, place):
    return "%s | %s" % (check, unit) + (" -> " + place if place else "")


def asked_of(texts, passage):
    """-> what the search by meaning is asked for a passage, `path:first-last`: the passage in its own words, a reference's
    link and a comment's marks left out. The search takes no question, so a passage closing on one is put as a
    statement of the rule answering it."""
    import search
    path, numbers = texts.place(passage)
    if path not in texts.said:
        text = spec_text.read(texts.root / path) if path else ""
        texts.said[path] = dict(enumerate(text.split("\n"), 1)) if not path or path.endswith(".md") else {
            n: said for run in search.code_prose(text, search.LANGUAGES.get(Path(path).suffix.lower())) for n, said in run}
    said = " ".join(texts.said[path].get(n, "").strip() for n in sorted(numbers or ()))
    return 'The rule determines the answer to “%s”.' % said if search.is_question(said) else said


# @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share § Reuse of a Pair Search
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
class RuleComparisons:
    """An audit's completed comparison endpoints, including a passage that gave no pair.
    The search keeps no ranking. No comparison counts as a reader answer. A different
    target, scope or reading has to establish the endpoints again."""

    def __init__(self, root, texts, engine):
        import search
        self.db = None
        scope = getattr(texts, "comparison_scope", None)
        if scope is None or not hasattr(engine, "snapshot_code"):
            return
        try:
            snapshot = engine.snapshot_code()
            if not isinstance(snapshot, str) or not snapshot:
                return
            self.source = evidence_digest([scope, snapshot, checker_reading()])
            folder = root / designs.SCRATCH_SPACE / "audit-specs"
            folder.mkdir(parents=True, exist_ok=True)
            self.db = sqlite3.connect(folder / "rule-comparisons.sqlite", timeout=0.1)
            self.db.execute("CREATE TABLE IF NOT EXISTS comparisons "
                            "(passage TEXT PRIMARY KEY, evidence TEXT, endpoints TEXT, receipt TEXT)")
            self.pending = []
        except (sqlite3.Error, OSError, search.CannotSearch):
            self.disable()

    def disable(self):
        count_work("comparison_store_errors", 1)
        if self.db is not None:
            self.db.close()
            self.db = None

    def read(self, passage, unit, query):
        if self.db is None:
            return None
        try:
            row = self.db.execute("SELECT evidence, endpoints, receipt FROM comparisons WHERE passage=?",
                                  (passage,)).fetchone()
            if row and row[0] == self.source and row[2] == evidence_digest([self.source, passage, unit, query, row[1]]):
                endpoints = json.loads(row[1])
                if isinstance(endpoints, list) and len(endpoints) <= 5 and all(isinstance(n, str) for n in endpoints):
                    count_work("recovered_passages", 1)
                    return endpoints
        except (ValueError, TypeError, sqlite3.Error):
            self.disable()
        return None

    def keep(self, passage, unit, query, endpoints):
        if self.db is not None:
            encoded = json.dumps(endpoints)
            self.pending.append((passage, self.source, encoded,
                                 evidence_digest([self.source, passage, unit, query, encoded])))
            if len(self.pending) >= 64:
                self.flush()

    def flush(self):
        if self.db is not None and self.pending:
            try:
                with self.db:
                    self.db.executemany("INSERT OR REPLACE INTO comparisons VALUES (?, ?, ?, ?)", self.pending)
                count_work("saved_passages", len(self.pending))
                self.pending.clear()
            except sqlite3.Error:
                self.disable()

    def close(self):
        self.flush()
        if self.db is not None:
            self.db.close()


@lru_cache(maxsize=1)
def checker_reading():
    """Bind derived audit evidence to the runtime, canon and shared code, including search."""
    import search
    lib = Path(__file__).resolve().parent
    entry = lib.parent / search.SKILL / "scripts" / (search.SKILL + ".py")
    files = sorted(lib.glob("*.py")) + ([entry] if entry.is_file() else [])
    scripts = {p.relative_to(lib.parent).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    return evidence_digest([scripts, sys.executable, sys.version, os.environ.get("SPEC_OF_RECORD_GENERATION"),
                            search.SCHEMA, search.MODEL, spec_text.canon_texts()])


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
@measured
def same_saying(root, texts, passages):
    """-> {(unit, place)} for Where a rule lives: each passage, `path:first-last`, asked of the search by meaning by
    its own text, which finds a rule restated where a section asked whole does not, and the first five places the
    search gives outside the unit the passage stands in, a place referring to the unit among them. Each is named by its
    section, or by the record the match lies in where the section's own text is only the label its records stand
    under. A passage opening on that label is the first record's. The pair is the unit's, held once whichever side was
    asked."""
    import search
    count_work("passages", len(passages))
    pairs, engine, ranked = set(), measured(search.search_of, "search.open")(root), {}
    rank = measured(engine.meaning, "search.repeated_rules")
    comparisons = RuleComparisons(root, texts, engine)
    try:
        for n, passage in enumerate(sorted(passages), 1):
            path, numbers = texts.place(passage)
            if path is None:
                continue
            unit, own = texts.saying(path, numbers)
            if n % 200 == 0:
                print("search by meaning %d of %d" % (n, len(passages)), file=sys.stderr)
            query = asked_of(texts, passage)
            if not query:
                continue
            prior = comparisons.read(passage, unit, query)
            if prior is not None:
                for name in prior:
                    if (name, unit) not in pairs:
                        pairs.add((unit, name))
                continue
            found = []

            def candidates():
                limit = 10
                while len(found) < 5:
                    key = (query, limit)
                    if key not in ranked:
                        count_work("ranking_requests", 1)
                        ranked[key] = rank(query, limit=limit).places
                        count_work("rankings_done", 1)
                    places = ranked[key]
                    yield from places
                    if len(places) < limit:
                        break
                    limit *= 2
            for place in candidates():
                if len(found) >= 5:
                    break
                if place.path == path and own & set(range(place.first, place.last + 1)):
                    continue
                if place.first not in texts.reached(place.path) or (getattr(texts, "eligible", None) and not texts.eligible(place.path)):
                    continue
                name = place.path + (" § " + place.lineage if place.lineage else ":%d-%d" % (place.first, place.last))
                if texts.records_alone(name):
                    name = texts.saying(place.path, set(range(place.first, place.last + 1)))[0]
                    if texts.records_alone(name):
                        continue
                if name != unit and name not in found:
                    found.append(name)
            comparisons.keep(passage, unit, query, found[:5])
            for name in found[:5]:
                if (name, unit) not in pairs:
                    pairs.add((unit, name))
    finally:
        comparisons.close()
        engine.close()
    return pairs


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
@measured
def cited_parts(root, texts, pairs):
    """Retain the script address for structural selection. Rank other sources by the claim."""
    import search
    count_work("whole_citations", len(pairs))
    out = sorted((file, passage) for file, passage in pairs if file.endswith(".py"))
    if len(out) == len(pairs):
        return out
    engine, sections = measured(search.search_of, "search.open")(root), {}
    rank = measured(engine.meaning, "search.cited_parts")
    try:
        for file, passage in sorted(set(pairs) - set(out)):
            asked = asked_of(texts, passage)
            key = file, asked
            if key not in sections:
                try:
                    if asked:
                        count_work("citation_requests", 1)
                    places = rank(asked, narrowed=[file], limit=3).places if asked else []
                    if asked:
                        count_work("citations_done", 1)
                except (ValueError, KeyError, IndexError):
                    # Keep the full file for this caller. Do not cache a failed lookup.
                    out.append((file, passage))
                    continue
                hits = {place.first for place in places}
                held = {n for _, lines in texts.units_of(file).values() if hits.intersection(lines) for n in lines}
                runs = ",".join("%d-%d" % span for span in designs.ranges(held))
                sections[key] = "%s:%s" % (file, runs) if runs else file
            out.append((sections[key], passage))
    finally:
        engine.close()
    return out


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
@measured
def fixture_readers(texts, comparisons):
    """-> {a fixture's unit: [the unit of each test reading it, once whatever its cases]}, from the comparisons the
    design script gives of a fixture with a test's case, `FIXTURE-FILE [Fixture: KEY] -> MODULE::TEST[CASE]`."""
    keyed, out = {}, {}
    for item in comparisons:
        fixture, _, test = item.partition(" -> ")
        path, _, key = fixture.partition(" [")
        if path not in keyed:
            keyed[path] = {unit.rpartition(" [")[2]: unit for unit in texts.units_of(path)}
        module, _, name = test.partition("::")
        out.setdefault(keyed[path].get(key, path), set()).add(
            "%s/%s.py::%s" % (designs.TEST_FOLDER, module.replace(".", "/"), name.split("[")[0]))
    return {unit: sorted(tests) for unit, tests in sorted(out.items())}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
@measured
def script_callers(texts, base, edits, touched):
    """Find surviving direct references to changed script definitions in the requested population.
    A deletion in a textual diff marks the next line. The two unit inventories decide whether the
    definition at that line actually changed."""
    scripts = {p for p in texts.subjects if p.endswith(".py")}
    changed = {}
    removed_lines, additions = {}, {}
    for path, ((_, removed), (_, written)) in edits.items():
        if not path.endswith(".py") or path not in scripts and not (
                path.startswith((".ai/skills/", designs.TEST_FOLDER + "/")) and texts.lines(path) is None):
            continue
        prior = texts.before[base, path]
        old, now = prior.units_of(path), texts.units_of(path)
        for unit, (_, lines) in old.items():
            if unit != path:
                for n in lines & removed:
                    value = prior.lines(path)[n - 1].strip()
                    if value:
                        removed_lines.setdefault(value, []).append((path, unit, n))
        for unit in now.keys() - old.keys():
            if unit != path:
                additions[unit] = (path, now[unit][1] & written)
        if path in touched:
            touched[path] = set(written)
            for unit in old.keys() & now.keys():
                if old[unit][0] != now[unit][0] and old[unit][1] & removed and now[unit][1]:
                    if not now[unit][1] & written:
                        touched[path].add(min(now[unit][1]))
        for unit in old.keys() | now.keys():
            if unit == path or unit in old and unit in now and old[unit][0] == now[unit][0]:
                continue
            changed.setdefault(unit.partition("::")[2], set()).add(unit)
    if not changed:
        return {}
    texts.predecessors = moved_definitions(texts, base, removed_lines, additions)
    exports = script_exports(texts, base, scripts, changed)
    callers = {}
    for path in sorted(scripts):
        current = texts.units_of(path)
        sources = [texts]
        if (base, path) in texts.before and texts.before[base, path].lines(path) is not None:
            sources.append(texts.before[base, path])
        for source in sources:
            for line, targets in script_references(source, path, changed, exports):
                caller = next((u for u, (_, lines) in source.units_of(path).items() if line in lines), None)
                if caller in current and targets - {caller}:
                    callers.setdefault(caller, set()).update(targets - {caller})
    return {unit: sorted(names) for unit, names in sorted(callers.items())}


def moved_definitions(texts, base, removed, additions):
    """Match the longest unambiguous run of removed code in another file to a new definition."""
    found = {}
    for unit, (path, lines) in additions.items():
        matches = {}
        for n in sorted(lines):
            value = texts.lines(path)[n - 1].strip()
            for source, earlier, number in removed.get(value, ()):
                if source != path:
                    matches.setdefault((source, earlier, number - n), []).append(number)
        best, candidates = 0, set()
        for (source, earlier, _), numbers in matches.items():
            prior = texts.before[base, source]
            same_name = earlier.partition("::")[2] == unit.partition("::")[2]
            for first, last in designs.ranges(numbers):
                size = last - first + 1
                body = [line.strip() for line in prior.lines(source)[first - 1:last]]
                if not any(line[0].isalnum() or line.startswith("_") for line in body):
                    continue
                if size == 1 and not same_name and (len(removed[body[0]]) != 1 or len(body[0].split()) < 2):
                    continue
                if size > best:
                    best, candidates = size, set()
                if size == best:
                    if same_name and earlier not in texts.units_of(source):
                        candidates.add((source, tuple(sorted(prior.units_of(source)[earlier][1]))))
                    else:
                        candidates.add((source, tuple(range(first, last + 1))))
        if len(candidates) == 1:
            source, numbers = candidates.pop()
            found[unit] = [source, list(numbers)]
    return found


def script_exports(texts, base, scripts, changed):
    """Follow named imports across both inventories, including aliases re-exported by a bridge."""
    import ast
    links, exports = {}, {}
    deleted = {p for revision, p in texts.before if revision == base and p.endswith(".py") and p not in scripts
               and p.startswith((".ai/skills/", designs.TEST_FOLDER + "/")) and texts.lines(p) is None}
    declarations = re.compile(r"^from[ \t]+[.\w]+[ \t]+import[ \t]+(?:\([^)]*\)|(?:[^\n]*\\\n)*[^\n]*)", re.M)
    for path in scripts | deleted:
        for source in (texts, texts.before.get((base, path))):
            if not source or not source.lines(path):
                continue
            for declaration in declarations.findall("\n".join(source.lines(path))):
                try:
                    node = ast.parse(declaration).body[0]
                except SyntaxError:
                    continue
                if isinstance(node, ast.ImportFrom) and node.module:
                    for item in node.names:
                        key = node.module.split(".")[-1], item.name
                        links.setdefault(key, set()).add((Path(path).stem, item.asname or item.name))
    pending = [(Path(designs.unit_file(unit)).stem, name, unit)
               for name, units in changed.items() for unit in units]
    while pending:
        origin, name, unit = pending.pop()
        for module, alias in links.get((origin, name), ()):
            targets = exports.setdefault(alias, {}).setdefault(module, set())
            if unit not in targets:
                targets.add(unit)
                pending.append((module, alias, unit))
    return exports


def library_result(receiver, modules):
    """Recognize literal values and direct results of known library functions."""
    import ast
    if isinstance(receiver, (ast.Constant, ast.JoinedStr, ast.List, ast.Tuple, ast.Dict, ast.Set)):
        return True
    if not isinstance(receiver, ast.Call) or not isinstance(receiver.func, ast.Attribute):
        return False
    function = receiver.func
    if not isinstance(function.value, ast.Name):
        return False
    module = modules.get(function.value.id)
    if module == "hashlib":
        return function.attr == "new" or function.attr in hashlib.algorithms_guaranteed
    return module == "re" and function.attr in {"sub", "subn", "escape", "split", "findall", "compile"}


def script_references(texts, path, changed, exports=None):
    """Resolve imports and aliases before following name matches. A bare call in a script belongs
    to its own module unless imported. Attribute calls through an unresolved receiver remain candidates."""
    import ast
    exports = exports or {}
    lines = texts.lines(path)
    _, structures, _, _ = texts.parse(path)
    refs = [(name, n) for kind, name, _, n in structures if kind == "references"]
    if not any(name in changed or name in exports for name, _ in refs) and not any(" as " in line for line in lines):
        return
    try:
        tree = ast.parse("\n".join(lines))
    except SyntaxError:
        # The search can read a newer Python grammar. Retain its possible references.
        for name, n in refs:
            if name in changed:
                yield n, changed[name]
        return
    modules, imported, stars = {}, {}, set()
    shadowed = set()
    # Only rely on a library binding if it is unambiguous throughout the module.
    libraries = {item.asname or item.name: item.name for stmt in tree.body if isinstance(stmt, ast.Import)
                 for item in stmt.names if item.name in ("re", "hashlib")}
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
            shadowed.add(node.id)
        elif isinstance(node, ast.arg):
            shadowed.add(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.ExceptHandler,
                               ast.MatchAs, ast.MatchStar)):
            shadowed.add(node.name)
        elif isinstance(node, ast.MatchMapping):
            shadowed.add(node.rest)
        elif isinstance(node, ast.Attribute) and not isinstance(node.ctx, ast.Load) and isinstance(node.value, ast.Name):
            libraries.pop(node.value.id, None)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for item in node.names:
                local = item.asname or item.name
                if local == "*":
                    libraries.clear()
                elif isinstance(node, ast.ImportFrom) or libraries.get(local) != item.name:
                    libraries.pop(local, None)
                if isinstance(node, ast.Import):
                    modules.setdefault(local, set()).add(item.name.rsplit(".", 1)[-1])
                else:
                    # Re-exports need not have the same file name as the local binding.
                    modules[local] = set()
                    module = (node.module or "").rsplit(".", 1)[-1]
                    if item.name == "*":
                        stars.add(module)
                    else:
                        imported.setdefault(local, set()).update(changed.get(item.name, ()))
                        imported[local].update(exports.get(item.name, {}).get(module, ()))
    for name in shadowed:
        libraries.pop(name, None)
        modules.pop(name, None)
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            targets = imported.get(node.id, set()) | {
                u for u in changed.get(node.id, ()) if designs.unit_file(u) == path or Path(designs.unit_file(u)).stem in stars}
            for module in stars:
                targets.update(exports.get(node.id, {}).get(module, ()))
        elif isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load):
            if node.attr not in changed and node.attr not in exports or library_result(node.value, libraries):
                continue
            possible = modules.get(node.value.id) if isinstance(node.value, ast.Name) else None
            targets = {u for u in changed.get(node.attr, ()) if not possible or Path(designs.unit_file(u)).stem in possible}
            for module, units in exports.get(node.attr, {}).items():
                if not possible or module in possible:
                    targets.update(units)
        else:
            continue
        if targets:
            yield node.lineno, targets


def earlier_fixtures(edits, texts=None):
    """Find fixture keys that could have lost a reader, without running the earlier tests.
    Resolve shared declarations, including unpacking and slicing. Unresolved keys keep the named
    file in scope. Only a genuinely unknown source can require all surviving fixtures."""
    import ast
    lost, modules, shared = set(), {}, {}
    for path, ((old, removed), _) in edits.items():
        if not removed or not path.startswith(designs.TEST_FOLDER + "/") or not path.endswith(".py"):
            continue
        try:
            module = ast.parse(old)
        except SyntaxError:
            return None
        modules[path] = module, removed
        for node in module.body:
            if isinstance(node, ast.Assign) and not removed.isdisjoint(range(node.lineno, node.end_lineno + 1)):
                for lhs in node.targets:
                    if isinstance(lhs, ast.Name):
                        shared[Path(path).stem, lhs.id] = node.value

    if shared and texts:
        providers = {name for name, _ in shared}
        imports = re.compile(r"(?m)^\s*(?:from|import)\s+([.\w]+)")
        for path in texts.subjects:
            if path in modules or not path.startswith(designs.TEST_FOLDER + "/") or not path.endswith(".py"):
                continue
            body = edits[path][0][0] if path in edits else "\n".join(texts.lines(path))
            if not any(name.split(".")[-1] in providers for name in imports.findall(body)):
                continue
            try:
                modules[path] = ast.parse(body), set()
            except SyntaxError:
                return None

    for path, (module, removed) in modules.items():
        bindings, affected = {}, set()
        for node in module.body:
            if isinstance(node, ast.Assign):
                for lhs in node.targets:
                    if isinstance(lhs, ast.Name):
                        bindings[lhs.id] = node.value
                        if (Path(path).stem, lhs.id) in shared:
                            affected.add(lhs.id)
            elif isinstance(node, ast.ImportFrom) and node.module:
                for item in node.names:
                    value = shared.get((node.module.split(".")[-1], item.name))
                    if value is not None:
                        local = item.asname or item.name
                        bindings[local] = value
                        affected.add(local)
            elif isinstance(node, ast.Import):
                for item in node.names:
                    for (provider, key), value in shared.items():
                        if provider == item.name.split(".")[-1]:
                            local = (item.asname or item.name) + "." + key
                            bindings[local] = value
                            affected.add(local)
        if not removed and not affected:
            continue

        def strings(node, seen=()):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                return [node.value]
            if isinstance(node, (ast.Name, ast.Attribute)):
                name = ast.unparse(node)
                if name in bindings and name not in seen:
                    return strings(bindings[name], (*seen, name))
            if isinstance(node, ast.Starred):
                return strings(node.value, seen)
            if isinstance(node, (ast.List, ast.Tuple)):
                return [s for part in node.elts for s in strings(part, seen)]
            if isinstance(node, ast.Dict):
                return [s for key in node.keys for s in strings(key, seen)]
            if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Slice):
                bounds = [ast.literal_eval(x) if x else None for x in (node.slice.lower, node.slice.upper, node.slice.step)]
                return strings(node.value, seen)[slice(*bounds)]
            raise ValueError("unresolved fixture declaration")

        def changed(node):
            return not removed.isdisjoint(range(node.lineno, node.end_lineno + 1))

        def depends(node):
            return any(isinstance(n, (ast.Name, ast.Attribute)) and ast.unparse(n) in affected for n in ast.walk(node))

        while True:
            more = {key for key, value in bindings.items() if key not in affected and depends(value)}
            if not more:
                break
            affected.update(more)
        removed_marks = {call for fn in ast.walk(module) if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef))
                         and fn.lineno in removed for decorator in fn.decorator_list for call in ast.walk(decorator)
                         if isinstance(call, ast.Call)}
        for node in ast.walk(module):
            if isinstance(node, ast.Subscript) and getattr(node.value, "id", "") == "fixtures":
                if changed(node) or depends(node):
                    lost.update((None, x.value) for x in ast.walk(node.slice) if isinstance(x, ast.Constant))
            if not isinstance(node, ast.Call) or getattr(node.func, "attr", "") != "reads":
                continue
            if node not in removed_marks and not changed(node) and not depends(node):
                continue
            values = []
            try:
                for arg in node.args:
                    values.extend(strings(arg))
            except (ValueError, TypeError):
                if not values:
                    return None
                lost.add((values[0], None))
            else:
                lost.update((values[0], name) for name in values[1:])
    return lost


def readers_named(tests):
    """-> the tests reading a fixture as a share names them: each file of tests, then the names of its tests."""
    files = {}
    for test in tests:
        path, _, name = test.partition("::")
        files.setdefault(path, []).append(name)
    return "; ".join("`%s`: %s" % (path, ", ".join("`%s`" % n for n in names)) for path, names in files.items())


def holds_fixtures(path):
    """-> whether a file holds the tests' fixtures: a file of their folder other than its index."""
    return spec_text.durable_kind(path) == spec_text.FIXTURE and not path.endswith("/" + spec_text.FIXTURES_INDEX)


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
# what a comparison's unit is read with: a changed source's earlier text, and the text a unit's own change replaced
EARLIER, REPLACED = "its text at the revision ", "the text its change replaced, at the revision "
DEPENDING = ", for the passages depending on it"  # closes the place of the comparison of a section referred to, apart from a rule's
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
READERS = "the tests reading it"  # what a fixture is read with: every test reading it, in the one judgment


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def companion_kind(place):
    """Only a source companion names a current passage directly."""
    if not place:
        return None
    if place in (READERS, search.STACK_TERMS):
        return place
    return next((prefix for prefix in (EARLIER, REPLACED) if place.startswith(prefix)), "source")


def role_of(place):
    """-> how a judgment's unit is read: alone where nothing is read with it, or only what its own change replaced or
    the tests reading a fixture are; as the rule a check enforces, with the sections beneath it, where that rule is
    read with its earlier text; and as a pair's side otherwise, a section referred to, read with its earlier text for the
    passages depending on it among them."""
    if not place or place == READERS or place.startswith(REPLACED):
        return "alone"
    return "rule" if place.startswith(EARLIER) and not place.endswith(DEPENDING) else "pair"


def partable(texts, side):
    """-> whether a pair's side is a file whole, named by its path, which a unit of it may stand for."""
    return bool(side) and texts.lines(side) is not None


def part_pairs(texts, check, unit, place):
    """-> for each side of a pair that is a file whole, the pairs holding each unit of the file in its place."""
    if companion_kind(place) != "source":
        return []
    if texts.script_reading(check, unit, place):
        return []
    sides = [[(check, part, place) for part in sorted(part_names(texts, unit))] if partable(texts, unit) else [],
             [(check, unit, part) for part in sorted(part_names(texts, place))] if partable(texts, place) else []]
    return [side for side in sides if side]


def part_names(texts, path):
    """-> {the name of each unit of a file as a pair's side: its lines}. The file's text outside its sections and
    named units is named by its lines, since in a pair the file's own name is the file whole."""
    out = {}
    for unit, value in texts.units_of(path).items():
        numbers = set(value[1])
        if numbers and not texts.records_alone(unit):
            out["%s:%s" % (path, ",".join("%d-%d" % run for run in designs.ranges(numbers))) if unit == path else unit] = numbers
    return out


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def stack_context(root, edits):
    """Keep current stack passages and earlier definitions, including tasks defined by a different choice."""
    current = search.stack_sources(root)
    prior = current.copy()
    for path, ((old, _), _) in edits.items():
        if search.stack_path(path):
            if old:
                prior[path] = old
            else:
                prior.pop(path, None)
    _, passages = search.stack_readings(current)
    _, earlier = search.stack_readings(prior)
    # Match by role, path and text. A new line number alone does not remove a definition.
    lost = {name: rows for name, (kind, path, rows) in earlier.items()
            if (kind, path, rows) not in passages.values()}
    missing = sorted({"parts", "dependencies"} - {kind for kind, _, _ in passages.values()})
    return {"passages": sorted(passages), "missing": missing, "lost": lost}, list(passages.values()) != list(earlier.values())


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
class Selection:
    """Classify by the citing passage for a citation, by the subject for every other judgment."""

    def __init__(self, root, depth=None, include=(), all_options=False, targeted=False):
        # @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
        file = Path(__file__).resolve().parents[3] / READING_UNITS
        body = designs.audit_read(file.read_text, encoding="utf-8")
        tables = [({key: value for _, key, value in fields}, table)
                  for _, kind, fields, declared, _ in constructs.declarations(body, {})
                  if kind == "Decision Table" for table in declared if table["header"][-1:] == ["Reading"]]
        if len(tables) != 1:
            raise ValueError("Reading Units must declare one reading decision table")
        values, table = tables[0]
        conditions = [name.strip() for name in values["Conditions"].split(",")]
        rows = [dict(zip(table["header"], cells)) for _, cells in table["rows"]]
        # @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
        self.table = {}
        for check in (RULE_LIVES, HOME_HOLDS, SKILL_FORM, SUMMARIES, INDEX_DESCRIPTIONS, "another"):
            choices = {}
            for material in ("test material", "script", "other"):
                inputs = {"Check": check, "Cites from tests?": check == HOME_HOLDS and material == "test material",
                          "Cites from script?": check == HOME_HOLDS and material == "script",
                          "Test unit?": check == SKILL_FORM and material == "test material",
                          "Script unit?": check == SKILL_FORM and material == "script"}
                try:
                    facts = {field: inputs[field] for field in conditions}
                    reading_name = constructs.evaluate(values, rows, conditions, ["Reading"], facts)["Reading"]
                except (KeyError, constructs.Undecided, constructs.Overlapping) as error:
                    raise ValueError(f"expected one reading for {check} and {material}") from error
                choices[material] = reading_name.replace(" ", "-")
            if len(set(choices.values())) == 1:
                self.table[check, "-"] = choices["other"]
            else:
                self.table.update(((check, material), name) for material, name in choices.items())
        self.options = sorted(set(self.table.values()) - {"standard"})
        self.catalog = hashlib.sha256(json.dumps(sorted(self.table.items())).encode()).hexdigest()
        self.kind = "targeted" if targeted else depth or "standard"
        if (targeted and depth) or (not targeted and self.kind not in ("standard", "deep")):
            raise ValueError("a change base takes no depth, otherwise choose standard or deep")
        if self.kind == "deep":
            if bool(include) == bool(all_options):
                raise ValueError("Deep requires --include or --all, not both")
        elif include or all_options:
            raise ValueError("only Deep takes additional readings")
        if set(include) - set(self.options):
            raise ValueError("choose additions from " + ", ".join(self.options))
        self.selected = sorted(set(self.options if all_options else include))
        self.all = bool(all_options)
        self.excluded = (sorted(self.table[method, "-"] for method in (SUMMARIES, INDEX_DESCRIPTIONS))
                         if targeted else sorted(set(self.options) - set(self.selected)))

    def label(self, check, unit):
        path = designs.unit_file(unit.split(":", 1)[0])
        material = ("test material" if path.startswith(designs.TEST_FOLDER + "/") else
                    "script" if path.endswith(".py") and path.startswith(".ai/skills/") else "other")
        return self.table.get((check, material), self.table.get((check, "-"), self.table["another", "-"]))

    def includes(self, check, unit):
        return self.label(check, unit) not in self.excluded

    def needs(self, check):
        return any(self.includes(check, p) for p in ("README.md", ".ai/skills/lib/x.py", designs.TEST_FOLDER + "/test.py"))

    def record(self):
        return {"kind": self.kind, "catalog": self.catalog, "include": self.selected, "all": self.all,
                "excluded": self.excluded}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
@measured
def judgments(root, texts, scope, base=None, comparisons=(), selection=None, support=(), repairs=()):
    """-> ({key: (check, unit, place)}, the revision the list is taken over, the scope, {a section's comparison:
    the pairs of that section with the passages depending on it}), from the files alone, over the sub-scopes given.
    A current reading lists its selected judgments. Targeted lists every obligation raised by the change.
    `comparisons` are the design script's of a fixture with a test reading it, none where the sub-scopes hold no tests."""
    root = Path(root)
    full = base is None
    scope = sorted(scope)
    readings = measured(designs.independent_readings)
    if not full and selection is None:
        selection = Selection(root, targeted=True)
    listed = readings(root, scope, selection=selection) if selection is not None else readings(root, scope)
    # Explicit verification keeps a previous finding in play without scheduling an entire release check.
    verifying = {item["key"] for item in repairs if item["subjects"][0] in (SUMMARIES, INDEX_DESCRIPTIONS)}
    if not full and verifying:
        checks = {item["subjects"][0] for item in repairs if item["key"] in verifying}
        only = Selection(root, targeted=True)
        only.needs = lambda method: method in checks
        only.includes = lambda method, unit: method in checks
        extra = readings(root, scope, selection=only)
        for method in checks:
            listed[method] = extra.get(method, set())
    texts.subjects = listed.pop("Scope membership", ())
    touched, edits = {}, {}
    if not full:
        touched, _ = measured(designs.change_since)(root, base, edits)
        for path, ((old, _), _) in edits.items():
            prior = Texts(root)
            prior.held[path] = old.split("\n") if old else None
            texts.before[base, path] = prior
        texts.callers = script_callers(texts, base, edits, touched)
    added = {path for path, (old, _) in edits.items() if not old[0]}
    tree = spec_text.scope_tree(root)

    def inside(name):
        path = texts.place(name)[0]
        return path is None or bool(set(tree.sub_scopes_of(path)) & set(scope))

    def hit(name, role="pair"):
        path, numbers = texts.place(name, role)
        return path in touched and bool(numbers & set(touched[path]))

    # A changed dependency can require the same current question even where
    # neither subject was edited. A missing unit cannot narrow a file comparison.
    # Prior answers identify questions to look for. Only a current relation can authorize one.
    affected = {}
    for answer in itertools.chain(repairs, (item for item in support if item.get("subjects")
                                           and any(not valid_support(texts, s) for s in item.get("support", [])))):
        check, unit, place = answer["subjects"]
        method = check.partition(" [")[0]
        affected[key_of(method, unit, place)] = method, unit, place
    rule_units = {side for check, unit, place in affected.values() if check == RULE_LIVES for side in (unit, place)}
    cited_files = {(texts.place(unit)[0], place) for check, unit, place in affected.values() if check == HOME_HOLDS}
    count_work("prior_questions", len(affected))

    def own_row(path):
        """-> (the index of a file's directory, the lines of the file's own row there), a directory's index
        described by its directory's row of the index above."""
        folder, _, label = path.rpartition("/")
        if label == "index.md":
            folder, _, label = folder.rpartition("/")
            label += "/"
        return folder + "/index.md", texts.row(folder + "/index.md", label)

    def wrote_row(path):
        index, row = own_row(path)
        return bool(row & set(touched.get(index, ())))

    def bears(side, other):
        """-> whether the change bears on a pair through this side."""
        path = texts.place(side)[0]
        if path is None:
            return False
        file = texts.place(other)[0]
        if file and path.endswith("/index.md") and (side == path or side.endswith("/")) and own_row(file)[0] == path:
            return wrote_row(file)
        return hit(side)

    # @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists
    @lru_cache(maxsize=None)
    def file_reading(added_file, complete, whole_effect, companion):
        table = designs.draft_decision_table("What a Targeted Audit of the Specs Lists", designs.UNIT_HOME, 6)
        facts = {"The judgment": "a file whole with another place",
                 "File removed?": False, "File added or moved?": added_file,
                 "Unit rewritten?": True, "Current judgment affected?": True, "Citing passage touched?": False,
                 "Complete unit proof?": complete, "File-wide effect?": whole_effect,
                 "Companion preserved?": companion, "No effect proved?": False}
        return constructs.evaluate(*table, ["Listed"], facts)["Listed"]

    def stands(side, other):
        """Select the current addresses that preserve this comparison."""
        if not partable(texts, side):
            return [side]
        parts = part_names(texts, side)
        written = set(touched.get(side, ()))
        selected = sorted(u for u, lines in parts.items() if lines & written)
        complete = bool(selected) and written.issubset(set().union(*parts.values()))
        if complete and side in edits:
            prior = texts.before[base, side]
            removed = edits[side][0][1]
            current = texts.units_of(side)
            complete = not any(removed & lines and (name not in current or not current[name][1] & written)
                               for name, (_, lines) in prior.units_of(side).items())
        module = texts.units_of(side).get(side)
        whole_effect = bool(side.endswith(".py") and module and written & module[1])
        companion = bool(other and texts.place(other)[0] is not None and not hit(other))
        result = file_reading(side in added, complete, whole_effect, companion)
        if result == "once per affected unit":
            return selected
        if result == "with the file whole":
            return [side]
        raise ValueError(f"unexpected listing for an affected file: {result}")

    out, passages, whole, depending = {}, set(), set(), {}
    revisit = set()
    texts.discovered = out
    texts.expected = set()

    def require(check, unit, place):
        identity = key_of(check, unit, place)
        obligation = (check, unit, place)
        texts.expected.add(identity)
        if out.setdefault(identity, obligation) != obligation:
            raise ValueError("ambiguous judgment identity: " + identity)
    texts.readers = fixture_readers(texts, comparisons) if SKILL_FORM in listed else {}
    prior_fixtures = earlier_fixtures(edits, texts) if SKILL_FORM in listed else set()
    stack_changed = False
    if any(item.endswith(" -> " + search.STACK_TERMS) for item in listed.get("Placement", ())):
        texts.stack, stack_changed = stack_context(root, edits)

    def pair(check, unit, place):
        if full or key_of(check, unit, place) in affected:
            require(check, unit, place)
            return
        found = {(part, place) for part in (stands(unit, place) if bears(unit, place) else ())}
        found |= {(unit, part) for part in (stands(place, unit) if bears(place, unit) else ())}
        for a, b in ({(unit, place)} if (unit, place) in found else found):
            require(check, a, b)
    replaced = REPLACED + str(base)
    reads_a_change = set() if full else designs.change_reading_checks(root, False)
    for check, items in listed.items():
        if full and selection and not selection.needs(check):
            continue
        for item in items:
            if full and selection and not selection.includes(check, item.partition(" -> ")[0]):
                continue
            unit, _, place = item.partition(" -> ")
            if not place:
                names = [unit]
                if texts.lines(unit) is not None:  # a file judged alone is judged unit by unit
                    names = sorted(u for u, v in texts.units_of(unit).items() if v[1]) or [unit]
                    if check == SKILL_FORM and holds_fixtures(unit):  # its units are its fixtures, not what stands around them
                        names = [u for u in names if u.endswith("]")] or names
                for name in names:
                    if texts.records_alone(name):
                        continue
                    tests = texts.readers.get(name, ()) if check == SKILL_FORM else ()
                    own = full or hit(name, "alone")
                    lost = False
                    if check == SKILL_FORM and " [Fixture: " in name:
                        file, key = Path(unit).name, name.rpartition(" [Fixture: ")[2][:-1]
                        lost = prior_fixtures is None or bool(prior_fixtures & {(file, key), (file, None), (None, key)})
                    if (own or lost or name in texts.callers or key_of(check, name, READERS if tests else None) in affected
                            or any(hit(test) for test in tests)):
                        with_ = READERS if tests else None
                        require(check, name, with_)
                        if own and check in reads_a_change:
                            require(check, name, replaced)
            elif place == search.STACK_TERMS:
                if full or stack_changed or key_of(check, unit, place) in affected:
                    require(check, unit, place)
            elif check == RULE_LIVES:
                if full or hit(unit):
                    passages.add(unit)
                elif rule_units:
                    path, numbers = texts.place(unit)
                    if path and texts.saying(path, numbers)[0] in rule_units:
                        revisit.add(unit)
            elif check == HOME_HOLDS:
                if designs.is_working_file(place.split(" § ")[0]):
                    continue  # no audit reads a working file
                unit, place = place, texts.annotated(unit)  # the section referred to is the unit, read once with each passage referring to it
                if unit == spec_text.ROOT_INSTRUCTIONS:  # referred to whole, the file is the part an audit reads
                    unit = "%s:%s" % (unit, ",".join("%d-%d" % run for run in designs.ranges(set(texts.reached(unit)))))
                parts = texts.place(unit)[0] == unit and len(texts.units_of(unit)) > 1  # a file referred to whole
                if parts and (unit, place) in cited_files:
                    whole.add((unit, place))
                elif key_of(check, unit, place) in affected:
                    require(check, unit, place)
                if not full and hit(unit) and not hit(place):
                    # the passage depends on text it did not see change, so the section's comparison decides it
                    for section in (stands(unit, place) if parts else [unit]):
                        depending.setdefault(section, set()).add(place)
                elif key_of(check, unit, place) in affected:
                    continue
                elif parts and (full or hit(place)):
                    whole.add((unit, place))  # judged by the file's parts saying what the passage says
                elif full or hit(place):
                    require(check, unit, place)
            elif check in (SUMMARIES, INDEX_DESCRIPTIONS):
                if check == SUMMARIES:
                    if not unit.endswith("/architecture.md") or not place.endswith((".md", "/")):
                        continue
                    companion = unit
                else:
                    folder = unit.rsplit("/", 1)[0] + "/"
                    label = place[len(folder):].removesuffix("/index.md")
                    if place.endswith("/index.md"):
                        label += "/"
                    companion = f"{unit} row `{label}`"
                if full or key_of(check, place, companion) in verifying:
                    require(check, place, companion)
            else:
                pair(check, unit, place)
    texts.eligible = lambda path: not spec_text.navigation_index(path) and inside(path)
    if getattr(texts, "resume_comparisons", False):
        texts.comparison_scope = scope
    # Check both origins of prior rule pairs, without assigning unrelated neighbors.
    for sides in same_saying(root, texts, revisit) if revisit else ():
        unit, place = sorted(sides)
        if key_of(RULE_LIVES, unit, place) in affected and inside(unit) and inside(place):
            require(RULE_LIVES, unit, place)
    for sides in same_saying(root, texts, passages) if passages else ():
        unit, place = sorted(sides)  # one judgment and one fingerprint, whichever side the search was asked by
        if inside(unit) and inside(place):
            require(RULE_LIVES, unit, place)
    for unit, place in cited_parts(root, texts, whole) if whole else ():
        require(HOME_HOLDS, unit, place)
    texts.dependents = {unit: sorted(places) for unit, places in depending.items()}
    earlier, comparisons = EARLIER + str(base), {}
    for section in sorted(depending):
        cited = earlier + DEPENDING
        key = key_of(HOME_HOLDS, section, cited)
        require(HOME_HOLDS, section, cited)
        comparisons[key] = [[HOME_HOLDS, section, passage] for passage in sorted(depending[section])]
    if not full:
        prescribed = designs.prescribed_readings(root, scope)
        for name in designs.rule_comparisons(root, edits, prescribed, False):
            check, _, source = name.removeprefix("Rule comparison: ").partition(" / ")
            # A change to the rule itself still needs its comparison with the earlier rule.
            if check in prescribed:
                require(check, source, earlier)
    # Count relationships at their original locations, independently of any later grouping into questions.
    if full and HOME_HOLDS in listed:
        linked = {(u, p) for check, u, p in out.values() if check == HOME_HOLDS}
        by_file = {(texts.place(u)[0], p) for u, p in linked}
        missing = []
        for item in listed[HOME_HOLDS]:
            caller, _, target = item.partition(" -> ")
            if not target or designs.is_working_file(target.split(" § ")[0]):
                continue
            if selection is not None and not selection.includes(HOME_HOLDS, caller):
                continue
            whole_file = target == spec_text.ROOT_INSTRUCTIONS or texts.place(target)[0] == target
            if (target, texts.annotated(caller)) not in (by_file if whole_file else linked):
                missing.append(item)
        if missing:
            raise ValueError("missing citation comparisons: " + ", ".join(sorted(missing)))
    return out, measured(designs.evidence_revision)(root), scope, comparisons


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
def store_path(root):
    """-> the file of kept answers of the project at `root`, in the audit skill's scratch space there, or in the main
    project where `root` is a worktree, which every worktree shares. A folder within a repository that is no working
    copy's own top, as a test's project is, keeps its answers to itself."""
    shown = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--show-toplevel", "--git-common-dir"],
                           capture_output=True, text=True, encoding="utf-8", cwd=root)
    top, _, common = shown.stdout.strip().partition("\n")
    main = Path(common).parent if shown.returncode == 0 and common and os.path.samefile(top, root) else Path(root)
    return main / ".ai/tmp/audit-specs/kept-answers.json"


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


# @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def limits(root):
    """-> (W, k, N), each figure taken from the table of the limits of a share."""
    table = spec_checks.first_table(spec_text.read(Path(root) / LIMITS_HOME), "The Limits of a Share", "Name", 3)
    k = table[0].index("Value") if table and "Value" in table[0] else None
    values = {row[0].strip("`"): row[k].replace(",", "") for row in table[1] if k < len(row)} if k is not None else {}
    try:
        return (int(re.match(r"\d+", values["W"]).group()), float(values["k"]), int(values["N"]))
    except (KeyError, AttributeError, ValueError):
        raise ValueError(LIMITS_HOME + " § The Limits of a Share gives no figure for W, k or N")


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
# @canon-spec specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search
def validate_search(asked):
    if not isinstance(asked["query"], str) or not asked["query"].strip():
        raise ValueError("a further search requires a text query")
    kind = str(asked["kind"]).lower()
    if kind not in ("terms", "pattern", "citers", "lines", "meaning", "cited sections", "code structure"):
        raise ValueError("unsupported further search: " + kind)
    if kind == "code structure" and not asked["query"].partition(" ")[2].strip():
        raise ValueError("a code structure search requires a structure and a name")
    if kind == "pattern":
        try:
            re.compile(asked["query"])
        except re.error as error:
            raise ValueError(str(error)) from error
    return kind


def search_result(engine, asked):
    kind, query = validate_search(asked), asked["query"]
    if kind == "cited sections":
        return engine.cited_sections()
    if kind == "code structure":
        structure, _, name = query.partition(" ")
        return engine.code_structure(structure, name.strip())
    if kind == "terms" and asked.get("exact"):
        return engine.terms(query, exact=True)
    return getattr(engine, kind)(query)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
def support_at(texts, name):
    cited = reading.parse_citation(name.strip("`"))
    if not cited:
        raise ValueError("support needs a citation: " + name)
    path, numbers = texts.place(name, "rule")
    if not path or not numbers or min(numbers) < 1 or max(numbers) > len(texts.lines(path)):
        raise ValueError("support names no material in this revision: " + name)
    if cited.selector is not None and name.strip("`") not in texts.units_of(path):
        import search
        lines = texts.lines(path)
        if not search.find_part([(n, lines[n - 1]) for n in sorted(numbers)], cited.key):
            raise ValueError("support names no keyed part in this revision: " + name)
    return [name, hashlib.sha256(texts.text(name, "rule").encode()).hexdigest()]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
def valid_support(texts, item):
    try:
        return support_at(texts, item[0]) == item
    except (ValueError, IndexError, TypeError):
        return False


class Run:
    """One run of an audit of the specs: its list, its answers and its shares, kept beside its report."""

    def __init__(self, root, report):
        self.root, self.report = Path(root).resolve(), Path(report)
        self.file = self.report.with_suffix(RUN)
        self.data = load(self.file)
        self.texts = Texts(self.root, self.data)
        self.held = methods(self.root, self.texts)
        self.store_file = store_path(self.root)
        self.store = load(self.store_file)
        self.boundary_file = self.store_file.with_name("fresh-starts.json")
        self.boundaries = self.read_boundaries()
        self.prints, self.tests = {}, None
        self.given = self.given_prints()
        self.packages = None
        if "routes" in self.data:
            self.prepare_packages()

    def prepare_packages(self, body=None, *, selected=None, references=None):
        """Use the reading inventory when the installed canon supplies one. Small standalone methods stay whole."""
        import audit_packages
        self.packages = None
        if body is None:
            body = "\n".join(self.texts.lines(READING_UNITS) or ())
        if "### Semantic Families" not in body:
            if "routes" in self.data:
                raise ValueError("Missing semantic families for the saved assignments")
            return
        self.packages = audit_packages.Families(self, body, selected, references)
        if "base obligations" not in self.data:
            self.data["base obligations"] = list(self.data["initial"])
            self.packages.distribute(self.data["initial"])
            self.data["initial"] = sorted(self.data["judgments"])

    def read_boundaries(self):
        """Earlier answers must never become available because their exclusion record vanished."""
        limits = load(self.boundary_file)
        witness = self.boundary_file.with_suffix(".receipt")
        if (not isinstance(limits, dict) or any(type(at) is not int or at <= 0 for at in limits.values())
                or self.boundary_file.exists() and not limits and not witness.exists()
                or witness.exists() and (not self.boundary_file.is_file()
                                         or witness.read_text(encoding="ascii") != evidence_digest(limits))):
            raise ValueError("the fresh start record is missing or inconsistent")
        return limits

    def given_prints(self):
        """-> the fingerprints this run's shares hold an answer to."""
        return {print_ for share in self.data.get("shares", []) for _, print_ in share.get("kept", [])}

    @measured
    def script_tests(self):
        """-> what script_tests gives of the run's sub-scopes, the tests collected once as the files stand."""
        if self.tests is None:
            self.tests = script_tests(self.root, self.report, self.data["scope"])
        return self.tests

    def candidate_index(self, check=None, path=None):
        """Index the inventory together. Follow-up answers can introduce a new check or file later."""
        if not hasattr(self, "_candidates") or (check and path and path not in self._subjects.get(check, ())):
            subjects = getattr(self, "_subjects", {})
            for method, unit, place in self.data["judgments"].values():
                source = self.texts.place(unit, role_of(place))[0]
                if source:
                    subjects.setdefault(method, set()).add(source)
            if check and path:
                subjects.setdefault(check, set()).add(path)
            index = {}
            for heading, listed, _ in measured(spec_checks.candidate_groups)(self.root, subjects):
                named = [c for c in self.held if c in heading]
                for file, line, name, context in listed:
                    index.setdefault(file, []).append(
                        (int(line), named, "%s:%s [%s] %s" % (file, line, name, context)))
                count_work("candidate_records", len(listed))
            self._subjects, self._candidates = subjects, index
        return self._candidates

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def fp(self, key, judgment=None, parent=None):
        if key not in self.prints:
            count_work("fingerprints", 1)
            check, unit, place = judgment or self.data["judgments"][key]
            value = fingerprint(self.texts, self.held, check, unit, place) if check in self.held else ""
            if value and self.packages and (parent or key) in self.packages.routes:
                route = self.packages.routes[parent or key]
                binding = [value, self.packages.identity, route]
                for citation in self.packages.annotations(parent or key):
                    binding.append([citation, self.texts.text(citation, "rule")])
                if "candidate-equivalence" in route[2] or route[4]:
                    source = self.packages.parents[key]
                    binding.extend([self.data["revision"], source])
                    if route[4]:
                        binding.append(self.fp(source))
                value = evidence_digest(binding)
            if value and not place and unit in self.texts.callers:
                dependencies = []
                for target in self.texts.callers[unit]:
                    current = self.texts.units_of(designs.unit_file(target)).get(target)
                    dependencies.append([target, current[0] if current else None])
                value = evidence_digest([value, dependencies])
            path, numbers = self.texts.place(unit, role_of(place))
            candidates = [text for n, checks, text in self.candidate_index(check, path).get(path, ())
                          if check in checks and n in (numbers or ())]
            if value and candidates:
                value = evidence_digest([value, candidates])
            if value and (self.store or self.data.get("separate")):
                # A location-specific answer applies only to this key on this evidence.
                individual = evidence_digest([value, key])
                if individual in self.store or key in self.data.get("separate", {}):
                    value = individual
            self.prints[key] = value
        return self.prints[key]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
    def good(self, key, judgment=None):
        """Return whether this judgment has eligible evidence."""
        if self.packages and self.packages.condition(key) != "ask":
            return False
        if self.packages and key in self.packages.routes and "candidate-equivalence" in self.packages.routes[key][2]:
            return self.packages.relation(key) in ("same", "different")
        return bool(self.store) and self.stands(self.fp(key, judgment))

    def stands(self, print_):
        return bool(print_) and bool(self.answers(print_))

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def answers(self, print_):
        boundary = max(self.boundaries.get(print_, 0), self.data.get("since", 0))
        if self.data.get("afresh") and print_:
            self.boundaries[print_] = boundary
        return [a for a in self.all_answers(print_) if self.eligible(a, boundary)]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
    def eligible(self, answer, boundary):
        if "support" not in answer or answer.get("at", 0) < boundary:
            return False
        return all(valid_support(self.texts, item) for item in answer.get("support", []))

    def all_answers(self, print_):
        """-> every answer kept on one text, the one that stands first."""
        held = self.store.get(print_)
        return [{k: v for k, v in held.items() if k != "others"}] + held.get("others", []) if held else []

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def hold(self, print_, answers):
        """Keep the answers given on one text, each whole: a finding stands before a satisfied one, whoever gave it."""
        answers = sorted(answers, key=lambda one: one["result"] != "finding")
        self.store.pop(print_, None)
        if answers:
            self.store[print_] = dict(answers[0], **({"others": answers[1:]} if answers[1:] else {}))

    # @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
    @measured
    def owed(self):
        """Expand coverage into the inventory and return outstanding keys."""
        listed, owed = self.data["judgments"], set()
        for key in sorted(listed):
            if self.packages and self.packages.condition(key) == "inapplicable":
                continue
            if self.good(key):
                continue
            if self.packages and key in self.packages.routes and (
                    self.packages.routes[key][4] or "candidate-equivalence" in self.packages.routes[key][2]):
                owed.add(key)
                continue
            pairs = self.data.get("comparisons", {}).get(key)
            sides = [pairs] if pairs is not None else part_pairs(self.texts, *listed[key])
            for side in sides:
                if self.packages and self.store:
                    # A whole-file answer can cover only parts judged by the same reading.
                    for part in side:
                        if key_of(*part) not in listed:
                            self.fp(key_of(*part), part, parent=key)
                left = [p for p in side if not self.good(key_of(*p), p)]
                if len(left) < len(side) and not (left and pairs is not None):
                    for part in side:
                        child = key_of(*part)
                        listed.setdefault(child, list(part))
                        if self.packages and child not in self.packages.routes:
                            self.packages.routes[child] = self.packages.routes[key]
                            self.packages.parents[child] = self.packages.parents[key]
                    owed.update(key_of(*part) for part in left)
                    break
            else:
                owed.add(key)
        return sorted(owed)

    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
    @measured
    def pack(self, *, publish=True):
        """Pack a pass. The first pass waits for the caller to verify its revision before publication."""
        limit, work, _ = limits(self.root)
        number = self.data.get("pass", 0) + 1
        packed_at = time.time_ns()
        attempts = {}
        for prior in self.data.get("shares", []):
            for j in prior["judgments"]:
                for key in asked_as(prior, j):
                    attempts[key] = attempts.get(key, 0) + 1

        def allowance(key):
            return 0.5 ** attempts.get(key, 0)

        blocked = self.data.get("size blocks", {})
        size_details = {}
        entry = sum(tokens("\n".join(self.texts.lines(p) or [])) for p in ENTRY)
        brief = "\n".join(self.texts.lines(LIMITS_HOME) or ()).partition("### A Reader's Brief")[2]
        template = brief.partition("```text\n")[2].partition("\n```")[0]
        cost = {c: tokens(m) + sum(tokens(e) for e in enforced) for c, (_, m, enforced) in self.held.items()}
        order = self.owed()
        if self.packages:
            order = [k for k in order if self.packages.condition(k) == "ask"]
        if blocked:
            order = [k for k in order if k not in blocked or
                     (self.fp(k), limit, work, allowance(k)) !=
                     (blocked[k]["fingerprint"], blocked[k]["limit"], blocked[k]["work"], blocked[k]["factor"])]
            if not order and self.data.get("pass"):
                return []
        self.data["pass"] = number
        self.data["added"] = 0
        shares, now = [], None  # the shares filled, and the one being filled
        alike = {}  # each judgment packed: the other judgments of its fingerprint, which its one answer closes

        sizes = {}

        def size(reads):
            total = 0
            for path, numbers in reads.items():
                if path in ENTRY:
                    continue
                if path not in sizes:
                    sizes[path] = [0] + [len(line) + len(str(n)) + 3
                                         for n, line in enumerate(self.texts.lines(path), 1)]
                total += sum(sizes[path][n] for n in numbers if n < len(sizes[path]))
            return (total + 3) // 4

        def depending_on(key):
            """-> the passages depending on a changed section, at each place a judgment stands for."""
            held = self.data.get("comparisons", {})
            return list(dict.fromkeys(passage for k in [key] + alike[key] for _, _, passage in held.get(k, ())))

        def also(key, jid="J"):
            """Show local answer names without duplicating the reading."""
            if not alike[key]:
                return ""
            names = ["%s.%d `%s`%s" % (jid, n, self.data["judgments"][k][1],
                     " read with " + beside_it(k) if beside_it(k) else "") for n, k in enumerate(alike[key], 2)]
            return " | first location %s.1 | same reading at %s" % (jid, "; ".join(names))

        def companion(key):
            """Return the share label and the current passages that accompany this unit."""
            _, unit, place = self.data["judgments"][key]
            kind = companion_kind(place)
            if kind == READERS:
                tests = self.texts.readers.get(unit, ())
                return "%s, %s" % (place, readers_named(tests)), tests
            if kind == search.STACK_TERMS:
                stack = self.texts.stack
                missing = " (absent tables: " + ", ".join(stack["missing"]) + ")" if stack["missing"] else ""
                return place + missing, stack["passages"]
            if kind == "source":
                return "`%s`" % place, [place]
            if kind in (EARLIER, REPLACED):
                return "`%s`" % place, depending_on(key) if key in alike else ()
            return "", ()

        def reads_of(key):
            check, unit, place = self.data["judgments"][key]
            got = {}
            reading = self.texts.script_reading(check, unit, place)
            path, numbers = self.texts.place(unit, role_of(place))
            if path:
                got[path] = set(reading.current if reading else numbers)
            for name in (*companion(key)[1], *(reading.entries if reading else ())):
                path, numbers = self.texts.place(name)
                if path:
                    got.setdefault(path, set()).update(numbers)
            return got

        def beside_it(key):
            return companion(key)[0]

        # the checks whose rules are light judge a unit in one reading, file by file; a check whose rules take a
        # tenth of the reader's limit or more is packed with its own check's, so no other share loads them
        def band(key):
            check = self.data["judgments"][key][0]
            return check if cost.get(check, 0) >= limit / 10 else ""

        def beside(key):
            """Group comparisons by the file and unit being judged."""
            unit = self.data["judgments"][key][1]
            return designs.unit_file(unit), unit

        def holding(share, keys):
            """-> the share with the judgments added."""
            reads = dict(share["reads"])
            for key in keys:
                for path, numbers in reads_of(key).items():
                    reads[path] = reads.get(path, set()) | numbers
            lines = sum(tokens(" | ".join(self.data["judgments"][k][:2] + [beside_it(k), also(k)])) for k in keys)
            return {"keys": share["keys"] + keys, "checks": share["checks"] | {self.data["judgments"][k][0] for k in keys},
                    "reads": reads, "lines": share["lines"] + lines}

        def fits(share):
            if len(alike) <= 24:
                return within_limit(render(share, len(shares) + 1)[0])
            taken = entry + max(BRIEF_TOKENS, tokens(template)) + share["lines"] + sum(
                cost.get(c, 0) for c in share["checks"])
            return size(share["reads"]) <= (limit - taken) / (1 + work) * allowance(share["keys"][0])

        def put(keys, levels):
            """Put judgments in the share being filled, or in a fresh one where together they fit only that. A group no
            share holds is parted by the next level, and one judgment no share holds is a share of its own."""
            nonlocal now
            grown, alone = holding(now, keys), holding(nothing, keys)
            if fits(grown):
                now = grown
            elif len(keys) == 1 or within_limit(render(alone, len(shares) + 1)[0]):
                if now["keys"]:
                    shares.append(now)
                now = alone
            else:
                for _, group in itertools.groupby(keys, levels[0] if levels else None):
                    put(list(group), levels[1:])
        nothing = {"keys": [], "checks": set(), "reads": {}, "lines": 0}
        levels = (lambda k: self.data["judgments"][k][0], beside)  # a check's judgments over a file, then a unit's
        order.sort(key=lambda k: (band(k), beside(k)[0] or "", self.data["judgments"][k][0], beside(k), k))
        asked = {}
        for key in order:
            identity = (self.fp(key) or key, allowance(key))
            if self.packages:
                identity = (self.packages.signature(key), identity)
            asked.setdefault(identity, []).append(key)
        candidates = self.candidate_index() if order else {}
        alike.update((group[0], group[1:]) for group in asked.values())
        table_owners = whole_table_owners(self.texts, self.data, alike)
        def partition(keys, family, levels):
            nonlocal now, shares
            shares = []
            for _, banded in itertools.groupby(keys, family):
                now = nothing
                for _, over_file in itertools.groupby(banded, lambda k: beside(k)[0]):
                    for _, group in itertools.groupby(over_file, levels[0]):
                        put(list(group), levels[1:])
                if now["keys"]:
                    shares.append(now)
            return shares

        folder = self.report.with_suffix(".shares")
        folder.mkdir(parents=True, exist_ok=True)

        def render(share, position, *, fixture_keys=False):
            name = "share-%d-%d" % (number, position)
            def candidates_of(keys):
                judged = {}
                for k in keys:
                    check, unit, place = self.data["judgments"][k]
                    path, numbers = self.texts.place(unit, role_of(place))
                    judged.setdefault((check, path), set()).update(numbers or ())
                return [text for f in sorted({path for _, path in judged if path}) for line, named, text in candidates.get(f, [])
                        if any(line in judged.get((check, f), ()) for check in named)]
            own = candidates_of(share["keys"])
            # another place a judgment stands for holds the candidates of the place read, so only one said otherwise is given
            said = {text.partition(" ")[2] for text in own}
            own += [text for text in candidates_of([k for key in share["keys"] for k in alike[key]])
                    if text.partition(" ")[2] not in said]
            given = {"C%d" % (i + 1): text for i, text in enumerate(own)}
            def file_of(k):
                return self.texts.place(self.data["judgments"][k][1])[0] or ""
            ids = {"J%d" % (i + 1): [k, self.fp(k)] for i, k in enumerate(sorted(share["keys"], key=lambda k: (file_of(k), k)))}
            lines = ["# Share %s" % name]
            if not self.packages:
                lines += ["", "## Checks", ""]
            for check in sorted(share["checks"]) if not self.packages else ():
                if check == CONSTRUCT_READING and construct_readings(self.texts):
                    lines.append("- **%s.** Use the method and rule ranges below." % check)
                else:
                    lines.append("- **%s.** %s" % (
                        check, ", ".join("`%s`" % w for w in self.held[check][0]) if check in self.held else "its row"))
            lines += ["", "## Judgments", "", "Use the file heading for `satisfied`. Each J names a separate judgment."]
            changed = [j for j, (key, _) in ids.items() if key in self.data.get("comparisons", {})]
            if changed:
                lines += ["", "Changed source (" + ", ".join(changed) + "): compare revisions only. "
                          "Use `satisfied` for a completed comparison. If a claim could change, add `further` "
                          "with its J, reason and searches covering every affected passage, or \"all\". "
                          "Reserve findings for the resulting pairs. Use `open` if evidence is missing."]
            for file, group in itertools.groupby(ids, lambda j: file_of(ids[j][0])):
                lines += ["", "### %s" % file, ""]
                rows, detail = {}, []
                for jid in group:
                    k = ids[jid][0]
                    check, unit, place = self.data["judgments"][k]
                    rest = role_of(place) == "alone" and self.texts.lines(unit) is not None and len(self.texts.units_of(unit)) > 1
                    citing = depending_on(k)
                    dependencies = self.texts.callers.get(unit, ()) if not place else ()
                    if not (place or rest or citing or dependencies or alike[k]) and unit.startswith(file + " § "):
                        rows.setdefault(unit, {})[check] = jid
                    detail.append("- %s | %s | unit: `%s`%s%s%s%s" % (
                        jid, check, unit, " (its text outside its sections and named units)" if rest else "",
                        " | read with: " + beside_it(k) if place else "",
                        " | the passages depending on it: %s" % ", ".join("`%s`" % p for p in citing) if citing else "",
                        (" | changed or removed definitions: " + ", ".join("`%s`" % p for p in dependencies)
                         if dependencies else "") + also(k, jid)))
                columns = list(next(iter(rows.values()), {}))
                if (len(rows) >= 3 and len(columns) * len(rows) == len(detail)
                        and all(list(row) == columns for row in rows.values())
                        and all("|" not in value for value in [*columns, *rows])):
                    lines.append(" | ".join(["Unit in this file", *columns]))
                    lines.append(" | ".join(["---"] * (1 + len(columns))))
                    lines.extend(" | ".join(["`" + unit[len(file) + 3:] + "`", *row.values()]) for unit, row in rows.items())
                else:
                    lines.extend(detail)
            if given:
                lines += ["", "## Candidates", ""] + ["- %s | %s" % c for c in given.items()]
            manifest = "\n".join(lines) + "\n"
            rel = folder.relative_to(self.root).as_posix() + "/" + name
            record = {"pass": number, "share": rel + ".md", "answers": rel + ".answers.jsonl", "judgments": ids,
                      "alike": {j: alike[k] for j, (k, _) in ids.items() if alike[k]}, "candidates": given, "taken": False}
            if table_owners and CONSTRUCT_READING in share["checks"]:
                record["whole tables"] = {j: table_owners[k] for j, (k, _) in ids.items() if k in table_owners}
            if self.packages:
                record["bundle"] = self.packages.routes[share["keys"][0]][:2]
            if fixture_keys:
                record["fixture line keys"] = True
            pieces, references, opening, subjects = delivery(self.texts, self.data, record, self.held,
                                                            plan=self.packages)
            manifest += "\n" + "\n".join(references) + "\n"
            instructions = template.replace("{share file}", record["share"]).replace("{answers file}", record["answers"])
            fixed = entry + max(BRIEF_TOKENS, tokens(instructions)) + tokens(manifest) + opening
            fixed += sum(tokens("Piece %d of %d of %s\n" % (
                i, len(pieces), record["share"])) + 1 for i in range(1, len(pieces) + 1))
            record.update(input=fixed + subjects, entry=fixed, body=subjects, limit=limit, factor=allowance(share["keys"][0]),
                          assigned=packed_at, work=work, pieces=len(pieces))
            if len(share["keys"]) == 1 and not within_limit(record):
                import audit_evidence
                key = share["keys"][0]
                if not fixture_keys and self.data["judgments"][key][2] == READERS:
                    return render(share, position, fixture_keys=True)
                size_details[key] = audit_evidence.size_issue(record, self.texts, self.data["judgments"][key])
            return record, manifest, pieces

        def within_limit(record):
            return record["entry"] < limit and record["body"] * (1 + work) <= record["factor"] * (limit - record["entry"])

        @measured
        def prepared(plan, *, by_target=False):
            from collections import deque
            waiting = deque(plan)
            ready, large = [], []
            while waiting:
                share = waiting.popleft()
                rendered = render(share, len(ready) + 1)
                if within_limit(rendered[0]):
                    ready.append(rendered)
                    continue
                group = share["keys"]
                if len(group) == 1:
                    large.append(group[0])
                    continue
                # Split on the same boundaries the candidate used to group its work.
                middle = split = len(group) // 2
                boundaries = (beside,) if by_target else (lambda k: (beside(k)[0], levels[0](k)), beside)
                for boundary in boundaries:
                    cuts = [n for n in range(1, len(group)) if boundary(group[n - 1]) != boundary(group[n])]
                    if cuts:
                        split = min(cuts, key=lambda n: abs(n - middle))
                        break
                waiting.extendleft(reversed([holding(nothing, group[:split]), holding(nothing, group[split:])]))
            if sorted([k for r, _, _ in ready for k, _ in r["judgments"].values()] + large) != sorted(alike):
                raise ValueError("each owed question must have exactly one owner or be explicitly open")
            return (len(large), sum(r["input"] for r, _, _ in ready), len(ready)), ready, large

        keys = list(alike)
        if self.packages:
            import audit_packages
            self.packages.allowance = allowance
            rows, large = audit_packages.allocate(self.packages, keys, render, within_limit)
            best = ((len(large), sum(r["input"] for r, _, _ in rows), len(rows)), rows, large)
            self.data.setdefault("packing costs", []).append({"by family": best[0]})
        else:
            best = prepared(partition(keys, lambda k: (band(k), allowance(k)), levels))
            self.data.setdefault("packing costs", []).append({"by check": best[0]})
        if not self.packages and best[0][2] > 1 and len({self.data["judgments"][k][0] for k in keys}) > 1:
            together = sorted(keys, key=lambda k: (allowance(k), beside(k)[0] or "", beside(k)[1], levels[0](k), k))
            combined = prepared(partition(together, allowance, (beside, levels[0])), by_target=True)
            self.data["packing costs"][-1]["by source"] = combined[0]
            best = min((best, combined), key=lambda choice: choice[0])
        _, deliveries, oversized = best
        for key in oversized:
            detail = size_details[key]
            self.data.setdefault("oversized", []).append(key)
            why = ("the complete comparison exceeds the reader limit "
                   "(entry {entry}, current {target}, earlier {earlier}, companions {companions}, "
                   "body {body} of {allowance}, over by {over} source tokens, fixed excess {fixed_excess}, "
                   "limit {limit}, work {work}, factor {factor}). "
                   "Retry only after the evidence, package or budget changes.").format(**detail)
            for k in [key] + alike[key]:
                self.data.setdefault("size blocks", {})[k] = dict(detail, fingerprint=self.fp(k), attempt=number)
                self.data["unanswered"][k] = {"why": why, "fingerprint": self.fp(k)}
        written = []
        count_work("shares", len(deliveries))
        count_work("input_estimate", sum(row["input"] for row, _, _ in deliveries))
        for record, manifest, pieces in deliveries:
            for j in record["judgments"]:
                for key in asked_as(record, j):
                    if key in blocked:
                        blocked.pop(key)
                        self.data["unanswered"].pop(key, None)
            path = self.root / record["share"]
            path.write_text(manifest, encoding="utf-8", newline="\n")
            save_delivery(path, pieces, self.data["revision"], record)
            self.data.setdefault("shares", []).append(record)
            written.append(record)
        if self.data.get("afresh"):
            save(self.boundary_file, self.boundaries)
            self.boundary_file.with_suffix(".receipt").write_text(evidence_digest(self.boundaries), encoding="ascii")
        if publish:
            save(self.file, self.data)
        return written

    def written(self, share):
        """-> what tells one state of a share's answers file from another, None while there is no file."""
        file = self.root / share["answers"]
        return hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers
    def answer_locations(self, share, lines):
        """Expand only groups the reader distinguished."""
        ids = dict(share["judgments"])
        locations = set()
        for _, line in lines:
            if isinstance(line, dict) and line.get("kind") in ("answer", "support", "further", "candidate"):
                name = line.get("judgment")
                if isinstance(name, str) and "." in name:
                    locations.add(name.partition(".")[0])
        for j in share.get("alike", {}):
            keys = asked_as(share, j)
            if j not in locations:
                # A reader may replace an earlier return for this same share.
                for key in keys:
                    if self.data.get("separate", {}).pop(key, None):
                        self.prints.pop(key, None)
                continue
            _, common = ids.pop(j)
            count_work("individual_locations", len(keys))
            for n, key in enumerate(keys, 1):
                self.data.setdefault("separate", {})[key] = True
                self.prints[key] = evidence_digest([common, key])
                ids[f"{j}.{n}"] = [key, self.prints[key]]
        return ids

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
    @measured
    def take(self, share):
        """Reconcile a share's answers with its question index. Return the number of newly answered texts."""
        given = share["candidates"]
        assigned = {j: self.data["judgments"][k] for j, (k, _) in share["judgments"].items()}
        results, declined, answered, refused, asked, observed = {}, [], set(), [], [], []
        before = {print_ for _, print_ in share.get("kept", [])}
        for print_ in before:
            self.hold(print_, [one for one in self.all_answers(print_) if one.get("share") != share["share"]])
        share["read"], share["kept"], left, added = self.written(share), [], 0, set()
        self.given = self.given_prints()
        raw = (self.root / share["answers"]).read_text(encoding="utf-8", errors="replace").split("\n")
        parsed, supports, invalid = [], {}, set()
        lines = []
        for n, text in enumerate(raw, 1):
            if not text.strip():
                continue
            try:
                lines.append((n, json.loads(text)))
            except ValueError as error:
                refused.append("%s line %d: %s" % (share["answers"], n, error))
        ids = self.answer_locations(share, lines)
        info = {j: self.data["judgments"][k] for j, (k, _) in ids.items()}
        pairs = {j for j, (key, _) in ids.items() if self.packages and
                 "candidate-equivalence" in self.packages.routes[key][2]}
        decisions = {}
        misplaced = set()
        for n, line in lines:
            try:
                kind = line["kind"]
                if kind == "relationship":
                    j = line["judgment"]
                    if j not in pairs or j in decisions or line["result"] not in ("same", "different", "open") or (
                            not isinstance(line["basis"], str) or not line["basis"].strip()):
                        raise ValueError("one relationship, its result and basis are required for each assigned pair")
                    decisions[j] = line["result"]
                elif kind == "satisfied":
                    if any(info[j][0] == line["check"] for j in pairs):
                        raise ValueError("a relationship requires an explicit decision")
                    if not isinstance(line["except"], list):
                        raise ValueError("except must be an array of judgments")
                    line["check"], line["file"]
                    if any(j not in assigned or assigned[j][0] != line["check"]
                           or (self.texts.place(assigned[j][1])[0] or "") != (line["file"] or "") for j in line["except"]):
                        raise ValueError("an except names no judgment of the share")
                    if not any(check == line["check"] and (self.texts.place(unit)[0] or "") == (line["file"] or "")
                               for check, unit, _ in assigned.values()):
                        raise ValueError("a satisfied line names a check and a file no judgment of the share holds")
                elif kind == "answer":
                    j = line["judgment"]
                    if j in pairs:
                        raise ValueError("use a relationship line for a passage pair")
                    if j not in ids:
                        raise ValueError("an answer names no judgment of the share")
                    if line["result"] == "finding" and ids[j][0] in self.data.get("comparisons", {}):
                        misplaced.add(j)
                        raise ValueError(f"{j} compares revisions. Use further for affected passages. "
                                         "Only their assigned pairs can receive citation findings.")
                    if line["result"] == "satisfied" and "." in j:
                        line["basis"] = ""
                    elif (line["result"] not in ("finding", "open")
                          or not isinstance(line["basis"], str) or not line["basis"].strip()):
                        raise ValueError("an answer needs a finding or open result and a basis")
                elif kind == "candidate":
                    if line["candidate"] not in given or line["judgment"] not in list(ids) + [None] or (
                            line["judgment"] is None and (
                                not isinstance(line["reason"], str) or not line["reason"].strip())):
                        raise ValueError("a candidate line names no candidate of the share, or declines one with no reason")
                elif kind == "support":
                    j, places = line["judgment"], line["places"]
                    if j not in ids or not isinstance(places, list) or not places:
                        raise ValueError("support requires a judgment and its places")
                    for name in places:
                        if not isinstance(name, str) or not name or Path(name).is_absolute() or ".." in Path(name).parts:
                            raise ValueError("invalid support address")
                        evidence = support_at(self.texts, name)
                        if evidence not in supports.setdefault(j, []):
                            supports[j].append(evidence)
                elif kind == "observation":
                    if any(not isinstance(line.get(field), str) or not line[field].strip() for field in ("place", "text")):
                        raise ValueError("an observation needs a place and text")
                elif kind == "further":
                    line["check"], line["searches"]
                    if not isinstance(line.get("reason"), str) or not line["reason"].strip():
                        raise ValueError("a further line needs a reason")
                    if line["check"] not in {check for check, _, _ in info.values()}:
                        raise ValueError("a further line names no check of the share")
                    if line.get("judgment") is not None and info.get(line["judgment"], [None])[0] != line["check"]:
                        raise ValueError("a further line names no judgment of its check in the share")
                    if line["searches"] != "all":  # each search by the names the canon gives its fields, in either case
                        line["searches"] = [{str(k).lower(): v for k, v in dict(s).items()} for s in line["searches"]]
                        if not line["searches"] or not all(str(s.get("query", "")).strip() and s.get("kind") for s in line["searches"]):
                            raise ValueError("a further line holds a search with no Kind or no Query")
                        for request in line["searches"]:
                            validate_search(request)
                        import search  # an audit reads the files as they stand, so a further search is run with that one target
                        if any(s.get("target", search.CURRENT_OPERATIVE) != search.CURRENT_OPERATIVE for s in line["searches"]):
                            raise ValueError("a further line holds a search of another Target than " + search.CURRENT_OPERATIVE)
                else:
                    raise ValueError("a line of no kind the answers' form gives")
                parsed.append((n, line))
            except (ValueError, KeyError, TypeError) as error:
                if isinstance(line, dict) and line.get("kind") in ("relationship", "answer"):
                    requested = line.get("judgment")
                    if isinstance(requested, str) and requested in pairs:
                        invalid.add(requested)
                if isinstance(line, dict) and line.get("kind") in ("support", "further"):
                    requested = line.get("judgment")
                    if isinstance(requested, str) and requested in ids:
                        invalid.add(requested)
                    elif isinstance(requested, str) and requested.partition(".")[0] in share.get("alike", {}):
                        group = requested.partition(".")[0]
                        invalid.update(j for j in ids if j.partition(".")[0] == group)
                    else:
                        invalid.update(j for j in ids if not line.get("check") or info[j][0] == line["check"])
                refused.append("%s line %d: %s" % (share["answers"], n, error))
        for _, line in parsed:
            if line["kind"] == "satisfied":
                for j, (check, unit, _) in info.items():
                    if j in assigned and check == line["check"] and j not in line["except"] and (
                            self.texts.place(unit)[0] or "") == (line["file"] or ""):
                        results.setdefault(j, ("satisfied", ""))
            elif line["kind"] == "relationship":
                result = "open" if line["result"] == "open" else "satisfied"
                results[line["judgment"]] = (result, line["basis"])
            elif line["kind"] == "answer":
                results[line["judgment"]] = (line["result"], line["basis"])
        for n, line in parsed:
            if line["kind"] == "candidate":
                j = line["judgment"]
                if j is not None and (j in invalid or results.get(j, (None,))[0] != "finding"):
                    refused.append("%s line %d: candidate %s names no accepted finding" % (
                        share["answers"], n, line["candidate"]))
                    continue
                answered.add(line["candidate"])
                if line["judgment"] is None:
                    declined.append("%s: %s" % (given[line["candidate"]], line["reason"]))
            elif line["kind"] == "observation":
                observed.append([line["place"], line["text"]])
            elif line["kind"] == "further":
                named = line.get("judgment")  # the comparison the reading follows from, or each of its check's in the share
                asked.append((line["check"], line["searches"], line["reason"], [
                    j for j in ids if j == named or (named is None and info[j][0] == line["check"])]))
        open_files = {c.split(":", 1)[0] for cid, c in given.items() if cid not in answered}

        def keep(key, print_, result, basis, sources, subjects, relationship=None):
            others = self.all_answers(print_)
            own = next((one for one in others if one.get("share") == share["share"]), None)
            if own and (own["result"] == "finding" or result == "satisfied"):
                return  # one reader's finding on a unit stands before its satisfied answer on the file whole
            if own:
                others.remove(own)
            else:
                share["kept"].append([key, print_])
                if not self.stands(print_) and print_ not in before:
                    added.add(print_)
            answer = {"judgment": key, "result": result, "basis": basis, "share": share["share"],
                      "subjects": list(subjects), "at": share["assigned"], "support": sources}
            if relationship:
                answer["relationship"] = relationship
            self.hold(print_, others + [answer])
            self.given.add(print_)
        for j, (key, print_) in ids.items():
            result, basis = results.get(j, (None, ""))
            every = asked_as(share, j) if j in assigned else [key]
            why = None
            if j in misplaced:
                why = "a citation finding was submitted for a changed source. Return the comparison and its further reading"
            elif j in invalid:
                why = ("missing or conflicting relationship evidence" if j in pairs else
                       "the script's check refused a support or further search declaration")
            elif result is None:
                why = "none was written"
            elif any(self.texts.place(self.data["judgments"][k][1])[0] in open_files for k in every):
                why = "the script's check refused it: a candidate of its file stands unanswered"
            elif result == "open":
                why = "its reader left it open: " + basis
            if why:
                self.data.setdefault("unanswered", {}).update((k, {"fingerprint": print_, "why": why}) for k in every)
                left += len(every)
                continue
            keep(key, print_, result, basis, supports.get(j, []), info[j], decisions.get(j))
            for k in every:
                self.data.setdefault("unanswered", {}).pop(k, None)
            # a satisfied answer on a file whole was given on every unit of the file as its reader was given it, so it is
            # kept for each while the file stands so
            if (result == "satisfied" and j not in pairs and self.fp(key) == print_
                    and not (self.packages and self.packages.routes[key][4])):
                for part in [p for side in part_pairs(self.texts, *info[j]) for p in side]:
                    keep(key_of(*part), self.fp(key_of(*part), part, parent=key), result, basis, supports.get(j, []), part)
        # a further line is kept with the answer of each judgment it follows from, so every later list finds it
        sections = self.data.get("comparisons", {})
        for check, searches, reason, following in asked:
            if any(ids[j][0] in sections for j in following):  # a line a section's comparison is among follows from it
                following = [j for j in following if ids[j][0] in sections]
            for print_ in sorted({ids[j][1] for j in following}):
                answers = self.all_answers(print_)
                for own in (one for one in answers if one.get("share") == share["share"]):
                    if [check, searches] not in own.setdefault("further", []):
                        own["further"].append([check, searches])
                    request = [check, searches, reason]
                    if request not in own.setdefault("further reasons", []):
                        own["further reasons"].append(request)
                self.hold(print_, answers)
        share.update(taken=True, left=left, declined=declined, refused=refused, observations=observed)
        taken = [s for s in self.data["shares"] if s["taken"]]
        for part in ("declined", "refused", "observations"):
            self.data[part] = [line for s in taken for line in s.get(part, [])]
        self.data["readers"] = []
        for s in taken:  # a judgment counts once for each it stands for, so the counts are the list's
            total = len(s["judgments"]) + sum(map(len, s.get("alike", {}).values()))
            self.data["readers"].append([s["share"], total - s["left"], s["left"]])
        return len(added)

    # @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule
    @measured
    def owe_further(self):
        """Expand the inventory from the searches attached to eligible answers, retaining their origins."""
        import search
        pending = [[check.split(" [", 1)[0], searches, [key]] for key in sorted(self.data["judgments"]) if self.good(key)
                   for one in self.answers(self.fp(key)) for check, searches in one.get("further", [])]
        previous = self.data.get("furthered", [])
        if previous == pending:
            return
        if any(line not in pending for line in previous):
            # Drop a chain whose initiating answer ceased to stand, including a cycle.
            self.data["judgments"] = {k: self.data["judgments"][k] for k in self.data["initial"]}
            self.data.pop("furthered", None)
            return self.owe_further()
        self.data["furthered"] = pending
        selection = self.data.get("selection", {})
        if selection.get("kind") == "deep" and selection.get("all") and "base revision" not in self.data:
            # The complete current inventory already includes both ends of every rule pair.
            pending = [line for line in pending if line[0] != RULE_LIVES]
            if not pending:
                return
        listed, sections, reached = {}, self.data.get("comparisons", {}), []
        populations = {}

        def governed(check):
            if check not in populations:
                only = Selection(self.root, targeted=True)
                only.needs = lambda method: method == check
                only.includes = lambda method, unit: method == check
                additional = Texts(self.root)
                additional.resume_comparisons = True
                count_work("followup_inventories", 1)
                every = judgments(self.root, additional, self.data["scope"],
                                  comparisons=self.script_tests()[1], selection=only)[0]
                self.data.setdefault("fixture readers", {}).update(additional.readers)
                self.texts.readers = self.data["fixture readers"]
                populations[check] = {k: list(v) for k, v in every.items() if v[0] == check}
            return populations[check]
        tree, scope = spec_text.scope_tree(self.root), set(self.data["scope"])
        engine = search.search_of(self.root)

        def matches(searches):
            for asked in searches:
                result = measured(search_result, "search.further")(engine, asked)
                if getattr(result, "completeness", None) != "complete" or (
                        asked["kind"] == "code structure" and result.coverage != "verified"):
                    raise ValueError("further search does not bound the affected set")
                yield from result.places
        try:
            for check, searches, keys in pending:
                pairs = [pair for key in keys for pair in sections.get(key, ())]
                if pairs and searches != "all":
                    try:
                        found = [(m.path, set(range(m.first, m.last + 1))) for m in matches(searches)]
                    except (ValueError, OSError, KeyError):
                        pass  # a search without a reliable bound requires every governed pair
                    else:
                        pairs = [pair for pair in pairs if any(
                            path == self.texts.place(pair[2])[0] and numbers & self.texts.place(pair[2])[1] for path, numbers in found)]
                if any(key in sections for key in keys):
                    listed.update((key_of(*pair), list(pair)) for pair in pairs)
                    continue
                if [check, searches] in reached:
                    continue  # one line kept with several answers of its check reaches the same places once
                reached.append([check, searches])
                if searches == "all":
                    listed.update(governed(check))
                    continue
                try:
                    hits = {}
                    for match in matches(searches):
                        if scope & set(tree.sub_scopes_of(match.path)):
                            hits.setdefault(match.path, set()).update(range(match.first, match.last + 1))
                except (ValueError, OSError, KeyError):
                    count_work("unbounded_followups", 1)
                    listed.update(governed(check))
                    continue
                if not hits:
                    count_work("empty_followups", 1)
                    continue
                # A pair can be discovered only from its other side. Preserve that search for a positive hit.
                count_work("followup_files", len(hits))
                for key, judgment in governed(check).items():
                    _, unit, place = judgment
                    if check == RULE_LIVES and place:
                        # A pair's stored order is lexical. A hit on either end reaches it.
                        subjects = [(unit, "pair"), (place, "pair")]
                    elif check == HOME_HOLDS:
                        subjects = [(place, "pair")]
                    else:
                        subjects = [(unit, role_of(place))]
                    for subject, role in subjects:
                        path, lines = self.texts.place(subject, role)
                        if path in hits and hits[path].intersection(lines):
                            listed[key] = judgment
                            break
        finally:
            engine.close()
        for key, value in listed.items():
            self.data["judgments"].setdefault(key, value)
        if self.packages:
            self.packages.distribute(listed)
        self.owe_further()  # a judgment so listed may hold a kept answer with a further line of its own

    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
    @measured
    def join(self):
        """Take in what the readers wrote since the last join, in any pass, then pack the next pass or end the run -> the
        shares still to read, of this pass while one has no answers file and of the next pass after, empty as the run
        ends. An ended run packs no more: joined again it takes in what a reader wrote late, and raises ValueError where
        a judgment its report accounts for is owed again, the files having changed. A run packed in another form raises
        ValueError too, and nothing of it changes."""
        if self.data.get("form") != FORM:
            raise ValueError("another version of this script packed the run, so this one cannot join its answers: %s stands "
                             "as it was written, and --pack-shares starts a run of its own" % self.report.as_posix())
        if self.data.get("incomplete") or not inventory_stands(self.data):
            raise ValueError("the prepared inventory is incomplete or changed")
        if designs.evidence_revision(self.root) != self.data["revision"]:
            raise ValueError("the run has ended, and the files it read have changed since packing" if self.data.get("ended")
                             else "the files changed since packing, start a new audit")
        if self.data.get("since", 0) < designs.requested_boundary(self.root, self.report, self.data.get("afresh", False)):
            raise ValueError("answers predate the fresh attempt")
        self.boundaries.update(self.read_boundaries())
        late = [s for s in self.data.get("shares", []) if self.written(s) not in (None, s.get("read"))]
        for share in late:
            path = self.root / share["share"]
            folder = path.with_suffix(".pieces")
            index = folder / "index.json"
            info = load(index)
            if (not info or hashlib.sha256(index.read_bytes()).hexdigest() != share.get("receipt")
                    or info["revision"] != self.data["revision"] or info["share"] != share["share"]
                    or info["index"] != hashlib.sha256(path.read_bytes()).hexdigest()
                    or any(hashlib.sha256((folder / str(n)).read_bytes()).hexdigest() != digest
                           for n, digest in enumerate(info["pieces"], 1))):
                raise ValueError("delivery changed since assignment")
        if self.data.get("ended"):
            left = {key: value["fingerprint"] for key, value in self.data["unanswered"].items()}
            if any(left.get(key) != self.fp(key) for key in self.owed()):
                raise ValueError("the run has ended, and the files it read have changed since: %s stands as it was "
                                 "written, and --pack-shares starts a run of its own over the files as they stand"
                                 % self.report.as_posix())
            if not late:
                return []
        for share in late:
            self.data["added"] = self.data.get("added", 0) + self.take(share)
        save(self.store_file, self.store)
        # a share whose every judgment another share's late answers have settled leaves nothing to read
        unread = [s for s in self.data.get("shares", []) if not s["taken"]
                  and not all(self.good(key) for key, _ in s["judgments"].values())]
        if unread and not self.data.get("ended"):  # a share no reader has started is still this pass's, at its own size
            save(self.file, self.data)
            return unread
        self.owe_further()
        outstanding = self.owed()
        ready = not self.packages or any(self.packages.condition(k) == "ask" for k in outstanding)
        if outstanding and ready and self.data.get("added") and not self.data.get("ended"):
            more = self.pack()
            if more:
                return more
        self.data["ended"] = True
        for key in outstanding:
            # the text a judgment is left on is the one standing as the run ends, whatever stood as it was packed
            waiting = self.packages and self.packages.condition(key) == "open"
            why = "candidate equivalence is unresolved" if waiting else "none was written"
            self.data.setdefault("unanswered", {}).setdefault(key, {"why": why})["fingerprint"] = self.fp(key)
        owed = set(outstanding)  # one answered or covered since it was left unanswered is no longer owed
        self.data["unanswered"] = {k: v for k, v in self.data.get("unanswered", {}).items() if k in owed}
        save(self.file, self.data)
        self.write_report()
        return []

    def without_cases(self):
        """Report readings without script cases in this assignment."""
        cases = self.data.get("cases", {})
        results, owed = {}, set(self.owed())
        for key, (check, _, _) in sorted(self.data["judgments"].items()):
            given = self.answers(self.fp(key))[0]["result"] if self.good(key) else None if key in owed else "covered by other answers"
            results.setdefault(check.split(" [", 1)[0], []).append(given)
        return designs.checks_without_cases(cases, results)

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
    def finding(self, key):
        """-> what the report says of a finding: each reader's Basis, the judgment a reader was given where this one only
        shares its texts, and that readers differed where another found the texts satisfied."""
        answers = self.answers(self.fp(key))
        found = [one for one in answers if one["result"] == "finding"]
        said = " Another reader's Basis: ".join(dict.fromkeys(one["basis"] for one in found))
        if key not in [one["judgment"] for one in found]:
            said += " The reader was given the same texts as `%s`." % found[0]["judgment"]
        if len(found) < len(answers):
            said += " Readers differed: %d of %d answers on these texts found them satisfied." % (
                len(answers) - len(found), len(answers))
        return said

    def describe_coverage(self, lines, tree, selection):
        """Report file membership separately from readings, without expanding excluded comparisons."""
        data = self.data
        catalog = Selection(self.root, targeted=True)
        closed, gaps, companions = {}, {}, set()
        for key, (check, unit, place) in data["judgments"].items():
            if self.packages:
                check = self.packages.routes[key][3]
            subject, partner = (place, unit) if check == HOME_HOLDS and role_of(place) == "pair" else (unit, place)
            path = self.texts.place(subject)[0] or subject
            label = "change" if data.get("base revision") else catalog.label(check, subject)
            by_file = gaps if key in data["unanswered"] else closed
            by_file.setdefault(path, set()).add(label)
            if companion_kind(partner) == "source":
                companions.add(self.texts.place(partner)[0])
        if selection["excluded"]:
            lines.append("- Excluded comparisons were not counted. Their exact size is unknown.")
        applicable = set().union(*closed.values(), *gaps.values())
        empty = set(selection["include"]) - applicable
        if empty:
            lines.append("- Selected additions with no judgments: " + ", ".join(sorted(empty)))
        for path in data["files"]:
            scopes = sorted(set(tree.sub_scopes_of(path)) & set(data["scope"]))
            reads = ", ".join(sorted(closed.get(path, ()))) or "no completed judgment"
            if path in gaps:
                reads += ". Open: " + ", ".join(sorted(gaps[path]))
            lines.append("- `%s` (%s) — %s" % (path, ", ".join(scopes), reads))
        for other in sorted(companions - set(data["files"]) - {None}):
            lines.append("- Evidence only outside the selected files: `%s`" % other)

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
    def repair_status(self, old):
        """A line number or a missing complaint cannot by itself establish a repair."""
        key = old["key"]
        check, unit, place = old["subjects"]
        if not self.data["prior"]["preserved"]:
            return "undecided (original state unavailable)"
        names = [unit, place] if companion_kind(place) == "source" else [unit]
        for name in names:
            if self.texts.place(name)[0] is None:
                return "undecided (removed or moved subject)"
        if any(LINES.match(name) for name in names) or self.data["judgments"].get(key, old["subjects"]) != old["subjects"]:
            return "undecided (ambiguous correspondence)"
        if key not in self.data["judgments"]:
            return "undecided (reading omitted)"
        if not self.good(key):
            return "undecided (present evidence unavailable)"
        if key in self.data["findings"]:
            if self.data["findings"][key]["basis"] == old["basis"]:
                return "outstanding"
            return "undecided (changed finding)"
        if self.fp(key) == old["fingerprint"]:
            return "undecided (unchanged evidence)"
        return "resolved by current answer " + self.fp(key)

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
    @measured
    def write_report(self):
        """Write the run's one report from the kept answers and the readers' files: each judgment of the list once,
        owed no answer, a finding among its Findings, or among its Unanswered judgments."""
        data = self.data
        findings = [(k, self.finding(k)) for k in sorted(data["judgments"])
                    if self.good(k) and self.answers(self.fp(k))[0]["result"] == "finding"]
        data["findings"] = {k: {"basis": basis, "subjects": data["judgments"][k], "fingerprint": self.fp(k)}
                            for k, basis in findings}
        tree = spec_text.scope_tree(self.root)
        warned = []
        keep = (lambda p: any(s in tree.sub_scopes_of(p) for s in data["scope"])) if data["scope"] else (lambda p: True)
        script = [f for f in report_checks(self.root, warned) if keep(f[1])]
        lines = ["# Audit of the specs", "", "**Revision:** %s \\" % data["revision"],
                 "**Scope:** %s" % ", ".join(data["scope"])]
        if data.get("base revision"):
            lines[-1] += " \\"
            lines.append("**Base Revision:** %s" % data["base revision"])
        selection = data.get("selection", {})
        if selection:
            lines += ["", "## Coverage", "",
                      "- Audit: " + selection["kind"], "- Catalog: " + selection["catalog"],
                      "- Additions: " + (", ".join(selection["include"]) or "none"),
                      "- Excluded: " + (", ".join(selection["excluded"]) or "none"),
                      "- Files in scope: %d" % len(data["files"])]
            self.describe_coverage(lines, tree, selection)
        lines += ["", "## Findings", ""] + (["- **%s.** %s" % f for f in findings] or ["none"])
        prior = data.get("prior")
        if prior:
            repairs = ["", "## Repair Results", "", "Earlier report: `%s` on %s" % (prior["path"], prior["revision"])]
            if prior.get("unanswered"):
                repairs.append("- Earlier unanswered judgments: %d" % len(prior["unanswered"]))
            if prior["missing"]:
                repairs.append("- Undecided: earlier finding evidence unavailable")
            data["repairs"] = {}
            for identity, old in prior["issues"].items():
                key = old["key"]
                status = self.repair_status(old)
                data["repairs"][identity] = status
                repairs.append("- %s: %s. Earlier evidence at %s: %s" % (key, status, old["revision"], old["basis"]))
            for key, item in data["findings"].items():
                if key not in (prior["findings"] or {}) or prior["findings"][key]["basis"] != item["basis"]:
                    repairs.append("- Newly observed: " + key)
        lines += ["", "## Script Checks", ""] + (["- `%s:%s` %s: %s" % (p, n, r, m) for r, p, n, m in sorted(script)] or ["none"])
        lines += ["", "### Warnings", ""] + (["- `%s:%s` %s" % (p, n, m) for _, p, n, m in sorted(w for w in warned if keep(w[1]))] or ["none"])
        lines += ["", "## Candidates Declined", ""] + (["- " + d for d in data.get("declined", [])] or ["none"])
        lines += ["", "## Review Observations", ""] + observation_records(data.get("observations", []))
        lines += ["", "## Unanswered Judgments", ""] + ([
            "- **%s.** %s Fingerprint `%s`." % (k, v["why"].rstrip(".") + ".", v["fingerprint"]) for k, v in sorted(data["unanswered"].items())] or ["none"])
        good = [k for k in data["judgments"] if self.good(k)]
        by_run = sum(self.fp(k) in self.given for k in good)
        covered = set(data["judgments"]) - set(good) - set(data["unanswered"])
        if set(good) & set(data["unanswered"]) or set(self.owed()) != set(data["unanswered"]):
            raise ValueError("audit inventory does not reconcile")
        data["accounted"] = len(good) + len(covered) + len(data["unanswered"])
        data["origins"] = {self.fp(k): [[a["share"], a["at"]] for a in self.answers(self.fp(k))] for k in good}
        data["covered"] = sorted(covered)
        excluded = {k: self.packages.parents[k] for k in covered
                    if self.packages and self.packages.condition(k) == "inapplicable"}
        if self.packages:
            data["inapplicable"] = excluded
        data["answered"] = {k: self.fp(k) for k in good}
        data["boundaries"] = {fp: self.boundaries[fp] for fp in data["origins"] if fp in self.boundaries}
        lines += ["", "## Measurements", "", "- Judgments on the list: %d" % len(data["judgments"]),
                  "  - answered by this run's readers: %d" % by_run,
                  "  - answered by an answer kept before: %d" % (len(good) - by_run),
                  "  - covered by the answers on their parts: %d" % (len(covered) - len(excluded)),
                  *(["  - ownership inapplicable after comparing the rules: %d" % len(excluded)] if excluded else []),
                  "  - unanswered: %d" % len(data["unanswered"]),
                  "- Readers started: %d" % len(data.get("readers", []))]
        lines += ["- `%s`: %d answered, %d left" % tuple(r) for r in data.get("readers", [])]
        lines += ["- Answers the script's check refused: %d" % len(data.get("refused", []))]
        lines += ["  - " + r for r in data.get("refused", [])]
        seen, repeated = {}, {"source": 0, "method": 0, "earlier": 0}
        for share in data["shares"]:
            for kind, files in share.get("ranges", {}).items():
                for path, spans in files.items():
                    prior_lines = seen.setdefault(path, set())
                    for first, last in spans:
                        numbers = range(first, last + 1)
                        repeated[kind] += len(prior_lines.intersection(numbers))
                        prior_lines.update(numbers)
        data["repeated lines"] = repeated
        lines += ["- Repeated %s lines across shares and passes: %d" % item for item in repeated.items()]
        lines += ["- Distinct questions: %d" % len({self.fp(k) or k for k in data["judgments"]}),
                  "- Preparation to first work (seconds): %.3f" % (data.get("prepared", 0) - data.get("started", 0)),
                  "- Elapsed (seconds): %.3f" % (time.time() - data.get("started", time.time())),
                  "- Delivered input (estimated tokens): %d" % sum(s.get("input", 0) for s in data["shares"]),
                  "- Reader opening and index (estimated tokens): %d" % sum(s["entry"] for s in data["shares"]),
                  "- Source body (estimated tokens): %d" % sum(s["body"] for s in data["shares"]),
                  "- Retry shares: %d" % sum(s.get("factor", 1) < 1 for s in data["shares"]),
                  "- Oversized questions: %d" % len(set(data.get("oversized", []))),
                  "- Oversized packing attempts: %d" % len(data.get("oversized", [])),
                  "- Judgments still blocked by size: %d" % len(set(data.get("size blocks", data.get("oversized", [])))
                                                               & set(data["unanswered"])),
                  "- Retrieval time and actual reader usage: unknown",
                  "- Fresh input, cache reads and writes, parent and output tokens: unknown"]
        if prior:
            lines += repairs
        cases = self.report.with_suffix(".cases.json")
        lines += ["", "## Case Results", ""] + (["```json", cases.read_text(encoding="utf-8").strip(), "```"]
                                                if cases.is_file() else ["none recorded"])
        if designs.evidence_revision(self.root) != data["revision"] or not inventory_stands(data):
            raise ValueError("audit inputs changed before the report was completed")
        self.report.write_text("\n".join(lines) + "\n", encoding="utf-8")
        seal_report(self.report, data)
        save(self.file, data)


def asked_as(share, j):
    """-> the judgments one judgment of a share stands for: the one its line names, and each other of its fingerprint."""
    return [share["judgments"][j][0]] + share.get("alike", {}).get(j, [])


def runs_of(numbers):
    """-> line numbers as the runs they make, `3-9, 12-12`."""
    return ", ".join("%d-%d" % run for run in designs.ranges(set(numbers)))


def printed(texts, wanted):
    """-> [(path, a line to print)] for the lines wanted of each file, each after its number, a line naming the file and
    them opening each file's."""
    out = []
    for path, numbers in wanted.items():
        lines = texts.lines(path)
        numbers = sorted(n for n in numbers if 0 < n <= len(lines))
        out.append((path, "== %s, lines %s" % (path, runs_of(numbers))))
        out += [(path, "%d: %s" % (n, lines[n - 1])) for n in numbers]
    return out


# @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
@measured
def share_pieces(root, share):
    """Reconstruct the descriptive index and deduplicated evidence for a share."""
    root, share = Path(root).resolve(), Path(share)
    data = load((root / share.parent).with_suffix(RUN))
    record = next((s for s in data.get("shares", []) if s["share"] == share.as_posix()), None)
    if record is None:
        raise ValueError("no run packed the share " + share.as_posix())
    if "bundle" in record:
        return [read_piece(root, share, i)[1] for i in range(1, record["pieces"] + 1)]
    texts = Texts(root, data)
    pieces, references, _, _ = delivery(texts, data, record, methods(root, texts), descriptive=True)
    index = "\n".join(references)
    return [index[n:n + PIECE] for n in range(0, len(index), PIECE)] + pieces


@measured
def save_delivery(path, pieces, revision, record):
    directory = path.with_suffix(".pieces")
    directory.mkdir(exist_ok=True)
    digests = []
    for n, piece in enumerate(pieces, 1):
        raw = piece.encode("utf-8")
        (directory / str(n)).write_bytes(raw)
        digests.append(hashlib.sha256(raw).hexdigest())
    info = {"revision": revision, "index": hashlib.sha256(path.read_bytes()).hexdigest(),
            "pieces": digests, "share": record["share"], "input": record["input"], "limit": record["limit"]}
    save(directory / "index.json", info)
    record["receipt"] = hashlib.sha256((directory / "index.json").read_bytes()).hexdigest()
    path.with_suffix(".receipt").write_text(record["receipt"], encoding="ascii")


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@measured
def read_piece(root, share, number):
    """Seek directly to one prepared piece. Every part belongs to the same immutable delivery."""
    path = Path(root) / share
    directory = path.with_suffix(".pieces")
    info = load(directory / "index.json")
    if not info or info.get("share") != Path(share).as_posix():
        raise ValueError("no run packed the share " + Path(share).as_posix())
    if hashlib.sha256((directory / "index.json").read_bytes()).hexdigest() != path.with_suffix(".receipt").read_text(encoding="ascii"):
        raise ValueError("the share no longer matches the prepared reading")
    count = len(info["pieces"])
    if not 1 <= number <= count:
        raise ValueError("%s has %d pieces, and no piece %d" % (share, count, number))
    raw = (directory / str(number)).read_bytes()
    if (hashlib.sha256(raw).hexdigest() != info["pieces"][number - 1]
            or hashlib.sha256(path.read_bytes()).hexdigest() != info["index"] or info["input"] > info["limit"]):
        raise ValueError("share or piece does not match the prepared reading")
    return count, raw.decode("utf-8")


# @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
@measured
def delivery(texts, data, record, held, descriptive=False, plan=None):
    share = Path(record["share"])
    rules, judged, before, previous = {}, {}, [], {}
    owners, earlier, earlier_lines = {}, {}, {}
    participants = set()

    def taken(into, name, role, selected=None):
        path, numbers = texts.place(name, role)
        if path is None:
            return "names no file"
        if selected is not None:
            numbers = selected
        into.setdefault(path, set()).update(numbers)
        for n in numbers:
            owners.setdefault((path, n), set()).update(participants)
        spans.append(runs_of(numbers))
        return "`%s` lines %s" % (path, spans[-1])
    index = ["Line ranges in the order named above. Entry files are read separately."]

    def previous_lines(jid, address, old, heading, show_empty=False, numbered=False):
        """Give each earlier source line to all its readers and print it only once."""
        seen = previous.setdefault(address, {})
        for number in old:
            earlier.setdefault((address, number), set()).update(participants)
        reused = sorted({seen[n] for n in old if n in seen})
        fresh = [(n, line) for n, line in old.items() if n not in seen]
        if fresh or not old and show_empty:
            before.append((jid, heading))
            for n, line in fresh:
                seen[n] = jid
                earlier_lines[len(before)] = (address, n)
                before.append((jid, f"{n}: {line}" if numbered else line))
        if not reused:
            return ""
        spans.append("reuse earlier lines from " + ", ".join(reused))
        return "; " + spans[-1]

    spans = []
    asked = {j: data["judgments"][key] for j, (key, _) in
             sorted(record["judgments"].items(), key=lambda one: int(one[0][1:]))}  # J2 before J10, as the share has them
    related = {}
    for check in sorted({check for check, _, _ in asked.values()} & set(held)):
        participants = {int(j[1:]) for j, item in asked.items() if item[0] == check}
        names = held[check][0]
        passages = []
        if check == CONSTRUCT_READING and (readings := construct_readings(texts)):
            forms, complete = set(), False
            for j, (method, unit, place) in asked.items():
                if method != check:
                    continue
                blocks = readings.blocks(unit) if not place else None
                if blocks is None:
                    complete = True
                    continue
                path = texts.place(unit, "alone")[0]
                for start, end, form, _ in blocks:
                    forms.add(form)
                    related.setdefault((path, start, end, form), []).append(j)
            if not complete:
                opening = names[1] + " § Construct Choice and Form"
                if not texts.place(opening, "alone")[1]:
                    raise ValueError("Missing method opening " + opening)
                passages.append(taken(rules, opening, "alone"))
                names = [names[0]] + readings.package(frozenset(forms))
        method = check
        if plan:
            method = check.split(" [", 1)[0]
            plan.passages(record, check, names, taken, rules)
        else:
            passages.extend(taken(rules, name, "rule") for name in names)
            index.append("%s, its method and rules: %s" % (check, "; ".join(passages)))
        rows = {n for n, line in texts.table_lines(READING_CHECKS).items() if method in constructs._cells(line)}
        rules.setdefault(READING_CHECKS, set()).update(rows)
        for n in rows:
            owners.setdefault((READING_CHECKS, n), set()).update(participants)
    shared_ranges = {}
    for j, (check, unit, place) in asked.items():
        participants = {int(j[1:])}
        citing = dict.fromkeys(p for k in asked_as(record, j) for _, _, p in data.get("comparisons", {}).get(k, ()))
        spans.clear()
        kind = companion_kind(place)
        reading = texts.script_reading(check, unit, place)
        change = None
        if kind in (EARLIER, REPLACED) and (plan or reading):
            import audit_evidence
            revision = place[len(kind):].partition(",")[0]
            change = audit_evidence.comparison(texts, check, unit, place, revision, role_of(place))
        said = "%s, %s, unit `%s`: %s" % (
            j, check, unit, taken(judged, unit, role_of(place), reading.current if reading else None))
        if plan:
            for citation in plan.annotations(record["judgments"][j][0]):
                address = taken(judged, citation, "rule")
                spans[-1] = "annotation " + address
                said += "; annotation " + address
        if reading:
            spans.append("Script reference. Check the claim's scope. Name additional support or leave it open")
            for entry in reading.entries:
                taken(judged, entry, "pair")
                spans[-1] = f"entry `{entry}` lines {spans[-1]}"
        if kind == READERS:
            said += "; read with " + "; ".join("`%s`: %s" % (t, taken(judged, t, "pair")) for t in texts.readers.get(unit, ()))
        elif kind in (EARLIER, REPLACED):
            said += "; read with %s, printed last" % place
            revision = place[len(kind):].partition(",")[0]
            if change:
                source, old, mapping, note = change
                record.setdefault("revision maps", {})[j] = mapping
                spans.append(note)
            else:
                source, old = texts.earlier_lines(revision, unit, role_of(place))
            heading = "== %s, %s" % (j, place)
            if source != designs.unit_file(unit):
                spans.append("earlier file `%s`" % source)
                said += "; " + spans[-1]
                heading += ", " + spans[-1]
            definition = unit.startswith(source + "::")
            said += previous_lines(j, revision + ":" + source, old, heading, show_empty=not definition and not change, numbered=bool(change))
            if old:
                spans.append("earlier " + runs_of(old))
            elif definition and not change:
                spans.append("no earlier lines replaced by this definition")
            if citing:
                said += "; the passages depending on it " + "; ".join("`%s`: %s" % (p, taken(judged, p, "pair")) for p in citing)
        elif kind == search.STACK_TERMS:
            said += "; stack context: " + "; ".join(taken(judged, name, "pair") for name in texts.stack["passages"])
            if texts.stack["missing"]:
                spans.append("absent tables: " + ", ".join(texts.stack["missing"]))
                said += "; " + spans[-1]
            for name, rows in texts.stack["lost"].items():
                source, _, lines = name.rpartition(":")
                first = int(lines.partition("-")[0])
                spans.append("earlier stack definition " + name)
                said += "; " + spans[-1]
                said += previous_lines(j, data["base revision"] + ":" + source, dict(enumerate(rows, first)),
                                       "== earlier stack definition removed, moved or changed: " + name)
        elif kind == "source":
            said += "; read with `%s`: %s" % (place, taken(judged, place, "pair"))
        if descriptive:
            index.append(said)
        elif not place:
            shared_ranges.setdefault((unit, tuple(spans)), []).append(j)
        else:
            index.append("%s: %s" % (j, "; ".join(spans)))
    for (_, ranges), names in shared_ranges.items():
        index.append("%s: %s" % (", ".join(names), "; ".join(ranges)))
    for (path, start, end, form), jobs in related.items():
        if form == "Basic Table" and "whole tables" in record:
            owner = next((j for j in jobs if start in record["whole tables"].get(j, ())), None)
            if owner:
                index.append("%s covers the whole table in `%s` lines %d-%d." % (owner, path, start, end))
            else:
                # The owner has all rows. Other readers still need the declaration and the column names.
                end = next(n for n in range(start, end + 1) if texts.lines(path)[n-1].startswith("|")) + 1
                index.append("Only judge the assigned parts of the table in `%s` starting at line %d." % (path, start))
        missing = set(range(start, end + 1)) - judged.get(path, set())
        if missing:
            participants = {int(j[1:]) for j in jobs}
            judged.setdefault(path, set()).update(missing)
            for n in missing:
                owners.setdefault((path, n), set()).update(participants)
            index.append("Read `%s` lines %d-%d with judgments %s." % (path, start, end, runs_of(participants)))
    for path in ENTRY:
        rules.pop(path, None)
        judged.pop(path, None)
    for path, numbers in rules.items():
        if path in judged:
            judged[path].difference_update(numbers)
            if not judged[path]:
                del judged[path]
    if not descriptive:
        record["ranges"] = {kind: {p: list(designs.ranges(set(numbers))) for p, numbers in ranges.items()}
                            for kind, ranges in (("method", rules), ("source", judged), ("earlier", previous))}
    methods_lines = [(None, "=== The methods and the rules they enforce")] + printed(texts, rules)
    prefix = []
    if plan:
        opening = "\n".join(plan.instructions(record) + [line for _, line in methods_lines]) + "\n"
        block = ""
        for line in opening.splitlines(keepends=True):
            if block and len(block) + len(line) > PIECE:
                prefix.append(block)
                block = ""
            while len(line) > PIECE:
                prefix.append(line[:PIECE])
                line = line[PIECE:]
            block += line
        if block:
            prefix.append(block)
        record["package pieces"] = len(prefix)
        record["prefix"] = hashlib.sha256(opening.encode()).hexdigest()
        methods_lines = []
    source = []
    if plan and asked and all(check == SUMMARIES for check, _, _ in asked.values()):
        import audit_evidence
        for path, numbers in judged.items():
            rows = printed(texts, {path: numbers})
            key, compact = audit_evidence.citation_key([line for _, line in rows[1:]])
            source.append(rows[0])
            start = len(source)
            if key:
                source.append((path, audit_evidence.KEY_TITLE))
                source.extend((path, short + " = " + original) for short, original in key.items())
            source.extend((path, line) for line in compact)
            if key:
                record.setdefault("citation savings", {})[path] = (
                    sum(len(line) + 1 for _, line in rows[1:]) - sum(len(line) + 1 for _, line in source[start:]))
    elif record.get("fixture line keys"):
        import audit_evidence
        source = audit_evidence.fixture_lines(printed(texts, judged))
        index.append("Repeated test lines use a share-wide key. After the line number, ⟦n⟧ followed by a space "
                     "defines the exact text after that space. ⟦n⟧ alone repeats that line, including indentation.")
    else:
        source.extend(printed(texts, judged))
    lines = methods_lines + [(None, "=== The units and the places read with them")] + source + before
    pieces, now, length = [], [], 0
    support, prior_numbers = {}, {}
    for pos, (of, line) in enumerate(lines):
        old_address = earlier_lines.get(pos - len(lines) + len(before))
        if old_address:
            relevant = earlier[old_address]
        else:
            number = line.partition(": ")[0]
            relevant = owners.get((of, int(number)), ()) if number.isdigit() else ()
        for part in [line[n:n + PIECE] for n in range(0, len(line), PIECE)] or [""]:
            if now and length + len(part) + 1 > PIECE:
                pieces.append("\n".join(now))
                now = ["== %s, continued" % of] if of else []
                length = sum(len(l) + 1 for l in now)
            piece = len(pieces) + 1
            support.setdefault(piece, set()).update(relevant)
            if old_address:
                prior_numbers.setdefault((piece, of), set()).add(old_address[1])
            now.append(part)
            length += len(part) + 1
    pieces.append("\n".join(now))
    index[0] = ("Piece 1 supports every judgment below. Read entry files separately." if len(pieces) == 1 else
                "Line ranges by judgment. Entry files are separate.")
    if len(pieces) > 1:
        index.append("Piece numbers and the judgments they support (J numbers):")
    for piece, numbers in support.items():
        names = "all" if len(numbers) == len(asked) else runs_of(numbers) or "delivery heading"
        if len(pieces) > 1:
            index.append(f"Piece {piece + len(prefix)}: {names}")
        for (part, owner), previous_lines in prior_numbers.items():
            if part == piece:
                index.append(f"  {owner} earlier lines in delivery order: {runs_of(previous_lines)}")
    # The labels and continuation controls occupy input, but require no source judgments.
    body = sum(len(line) + 1 for _, line in lines[len(methods_lines) + 1:len(lines) - len(before)]
               if not line.startswith("== "))
    body += sum(len(line) + 1 for j, line in before if not line.startswith("== %s, " % j))
    subjects = (body + 3) // 4
    if prefix:
        if len(pieces) == 1:
            index[0] = "The final piece supports every judgment. Entry files are separate."
        index.insert(0, "Read the first %d pieces as the common package." % len(prefix))
        pieces = prefix + pieces
    return pieces, index, sum(tokens(s) + 1 for s in pieces) - subjects, subjects


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage

@measured
def script_tests(root, report, scope):
    """-> ({check: [the script cases a run of these sub-scopes owes it]}, the comparisons of a fixture with a test
    reading it), both empty where they do not cover the tests. The run's record holds the cases, and the design
    script's `--check-tests` runs them for the run."""
    cases, comparisons = {}, set()
    if designs.covers_the_tests(root, scope):
        report.parent.mkdir(parents=True, exist_ok=True)
        scripts, comparisons, issue = measured(designs.scoped_script_cases)(root, report, scope)
        count_work("test_cases", len(scripts))
        count_work("fixture_links", len(comparisons))
        if issue:
            raise SystemExit(issue)
        for case, checks in sorted(scripts.items()):
            for check in checks:
                cases.setdefault(check, []).append(case)
    return cases, comparisons


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@measured
def listed_run(run, scope, base, afresh=False, selection=None, since=0, repairs=()):
    """Give a run its list: the judgments the files give over the sub-scopes, and the further judgments the good
    kept answers of that list call for."""
    run.data = {"scope": sorted(scope)}
    support = [a for fp in run.store for a in run.all_answers(fp) if a.get("support")] if base else []
    run.texts.resume_comparisons = True
    listed, revision, scope, comparisons = judgments(run.root, run.texts, scope, base, run.script_tests()[1],
                                                   selection=selection, support=support, repairs=repairs)
    count_work("initial_judgments", len(listed))
    if run.texts.expected != set(listed):
        raise ValueError("the initial inventory lost discovered obligations")
    run.data = {"revision": revision, "scope": scope, "judgments": {k: list(v) for k, v in listed.items()},
                "comparisons": comparisons, "afresh": bool(afresh), "form": FORM, "shares": [], "unanswered": {},
                "fixture readers": run.texts.readers, "since": since,
                "script callers": run.texts.callers,
                "predecessors": run.texts.predecessors,
                "files": sorted(run.texts.subjects), "initial": sorted(listed)}
    if run.texts.stack:
        run.data["stack context"] = run.texts.stack
    if selection:
        run.data["selection"] = selection.record()
    if base is not None:
        run.data["base revision"] = base
    run.prepare_packages()
    run.owe_further()


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
def check_evidence(tree):
    """Include every file the checks can read, even outside the audit's selected sub-scopes."""
    files = tree.store["blobs"]
    return evidence_digest([checker_reading(), sorted(tree.tracked()),
                            [(p, hashlib.sha256(files[p]).hexdigest()) for p in sorted(files)]])


def prepass_path(root):
    return Path(root) / designs.SCRATCH_SPACE / "audit-specs" / "prepass.json"


def prepass(root, warned):
    """Run the pre-pass afresh and keep its file checks before filtering for display."""
    tree = spec_text.FileTree.of_folder(root)
    warnings = []
    findings = spec_checks.check(tree, warnings, check_ignore=False)
    current = spec_checks.ignore_rules(tree)
    warned.extend(warnings)
    try:
        record = {"source": check_evidence(tree), "findings": findings, "warnings": warnings}
        record["receipt"] = evidence_digest(record)
        designs.save_attempt(prepass_path(root), record)
    except OSError:
        count_work("prepass_write_failures", 1)
    return findings + current


def checked_prepass(root, tree):
    """An unavailable, damaged or outdated record establishes nothing."""
    record = load(prepass_path(root))
    if not isinstance(record, dict) or not record:
        return None
    receipt = record.pop("receipt", None)
    try:
        if receipt != evidence_digest(record) or record.get("source") != measured(check_evidence)(tree):
            return None
    except (OSError, UnicodeError):
        return None
    for field in ("findings", "warnings"):
        rows = record.get(field)
        if not isinstance(rows, list) or any(not isinstance(row, list) or len(row) != 4 for row in rows):
            return None
    return record


@measured
def report_checks(root, warned):
    """Read current inputs even on reuse. The Git ignore check always runs on those inputs."""
    tree = measured(spec_text.FileTree.of_folder, "check_inventory")(root)
    record = checked_prepass(root, tree)
    if record is None:
        count_work("prepass_misses", 1)
        return measured(spec_checks.check)(tree, warned)
    count_work("prepass_hits", 1)
    warned.extend(tuple(row) for row in record["warnings"])
    return [tuple(row) for row in record["findings"]] + measured(spec_checks.ignore_rules)(tree)


def evidence_digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def discovery_proof(data):
    """Freeze the requested subjects, every original relationship and its companions before packing."""
    keys = sorted(data["initial"])
    fields = ["scope", "files", "revision", "selection", "base revision", "destination", "since",
              "afresh", "fixture readers", "comparisons", "cases"]
    if "stack context" in data:
        fields.append("stack context")
    if "script callers" in data:  # preserved inventories before caller tracking retain their own proof
        fields.append("script callers")
    if "predecessors" in data:
        fields.append("predecessors")
    if "routes" in data:
        fields.append("base obligations")
        routed = [[key, data["routes"][key], data["parent questions"][key]] for key in keys]
        return evidence_digest([data.get(name) for name in fields] + [routed, [[k, data["judgments"][k]] for k in keys]])
    return evidence_digest([data.get(name) for name in fields] + [[key, data["judgments"][key]] for key in keys])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
def inventory_stands(data):
    try:
        return (bool(data.get("discovery")) and data.get("complete inventory") and not data.get("incomplete")
                and len(set(data["initial"])) == len(data["initial"])
                and all(key_of(*data["judgments"][k]) == k for k in data["initial"])
                and data["discovery"] == discovery_proof(data))
    except (KeyError, TypeError, ValueError):
        return False


def seal_report(report, data):
    """Bind the prepared inventory, completed judgments and their origins to this specific report."""
    data["report digest"] = hashlib.sha256(report.read_bytes()).hexdigest()
    data.pop("receipt", None)
    data["receipt"] = evidence_digest(data)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
def reconciled(report, data):
    """Check disjoint coverage by location and the answer boundary of every credited question."""
    if not report.is_file() or data.get("report digest") != hashlib.sha256(report.read_bytes()).hexdigest():
        return False
    if evidence_digest({k: v for k, v in data.items() if k != "receipt"}) != data.get("receipt"):
        return False
    if not inventory_stands(data):
        return False
    answered, covered, left = data["answered"], data["covered"], data["unanswered"]
    all_keys = list(answered) + covered + list(left)
    if sorted(all_keys) != sorted(data["judgments"]) or not set(data["initial"]).issubset(all_keys):
        return False
    for fp in set(answered.values()):
        origins = data["origins"].get(fp)
        since = max(data.get("since", 0), data["boundaries"].get(fp, 0))
        if not origins or any(not share or not at or at < since for share, at in origins):
            return False
    return True


@measured
def report_reference(root, verify, base):
    if not verify:
        return base, None
    path = (root / verify).resolve()
    relative = path.relative_to(root).as_posix()
    old = load(path.with_suffix(RUN))
    if not path.is_file() or not old.get("revision") or not old.get("ended"):
        raise ValueError("verification requires a completed audit report and its saved run")
    ancestor = old.get("prior") or {}
    original = ancestor.get("revision", old["revision"])
    if old.get("destination", relative) != relative or old.get("receipt") and not reconciled(path, old):
        raise ValueError("the earlier report or its saved run changed")
    snapshot = designs.kept_copy(root, original)
    available = snapshot is not None and designs.snapshot_revision(snapshot) == original
    if not base and not available:
        raise ValueError("no preserved snapshot for this report, supply a known --base or request a current reading")
    issues = dict(ancestor.get("issues", {}))
    findings = old.get("findings") if old.get("receipt") else None
    for key, item in (findings or {}).items():
        identity = evidence_digest([key, item["basis"], item["fingerprint"]])
        issues.setdefault(identity, dict(item, key=key, revision=old["revision"]))
    return base or original, {"path": relative, "revision": original, "preserved": available,
                              "identity": hashlib.sha256(path.read_bytes()).hexdigest(),
                              "findings": findings, "issues": issues,
                              "missing": findings is None or ancestor.get("missing", False),
                              "scope": old["scope"], "unanswered": old.get("unanswered", {})}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@measured
def start(root, report, scope, base=None, afresh=False, *, depth=None, include=(), all_options=False,
          verify=None, since=0):
    """--pack-shares: list the run's judgments and pack those owed an answer -> (the run, its shares)."""
    root = Path(root).resolve()
    began = time.time()
    relative = (root / report).relative_to(root).as_posix()
    report = designs.audit_destination(root, designs.AUDIT_SKILLS["specs"], relative, fresh=True)
    run = selection = None
    phase = "opening the request"
    try:
        report.parent.mkdir(parents=True, exist_ok=True)
        base, prior = report_reference(root, verify, base)
        selection = Selection(root, depth, include, all_options, base is not None)
        scope = scope or (prior["scope"] if prior else spec_text.run_sub_scopes())
        minimum = designs.requested_boundary(root, report, bool(afresh))
        if since and since < minimum:
            raise ValueError("the retry predates the requested fresh start")
        phase = "reading the revision"
        revision_before = measured(designs.evidence_revision)(root)
        phase = "discovering judgments"
        run = measured(Run, "load_run")(root, report)
        repairs = prior["issues"].values() if prior and prior["preserved"] else ()
        listed_run(run, scope, base, afresh, selection, time.time_ns() if afresh else max(since, minimum), repairs)
        population, _ = measured(designs.scoped_evidence_sources)(root, scope, set())
        if set(run.data["files"]) != population or revision_before != run.data["revision"]:
            raise ValueError("the requested file population changed during discovery")
        revision = run.data["revision"]
        phase = "preserving the revision"
        snapshot = designs.kept_copy(root, revision)
        if snapshot is None:
            snapshot = root / designs.SCRATCH_SPACE / "audit-specs" / "snapshots" / revision
            measured(designs.keep_files)(root, snapshot, revision)
        if measured(designs.snapshot_revision)(snapshot) != revision:
            raise ValueError("the preserved audit inputs do not match the requested revision")
        run.data.update(cases=run.script_tests()[0], started=began, prior=prior,
                        destination=report.relative_to(root).as_posix(), **{"complete inventory": True})
        run.data["discovery"] = discovery_proof(run.data)
        if not inventory_stands(run.data):
            raise ValueError("the prepared obligations do not match their identities")
        phase = "packing shares"
        shares = run.pack(publish=False)
        phase = "verifying the packed revision"
        if measured(designs.evidence_revision)(root) != revision:
            raise ValueError("the files changed during packing")
        run.data["prepared"] = time.time()
        phase = "writing the assignment"
        measured(save, "publish_assignment")(run.file, run.data)
        return run, shares
    except (OSError, ValueError, RuntimeError, SystemExit) as error:
        if run is None and not isinstance(error, OSError):
            raise  # an invalid request does not claim a report path
        data = run.data if run else {}
        texts = run.texts if run else None
        data.update(incomplete=str(error), phase=phase, destination=relative, scope=sorted(scope or ()),
                    files=sorted(getattr(texts, "subjects", ())), discovered=sorted(getattr(texts, "discovered", ())),
                    **{"complete inventory": False, "base revision": base})
        if selection:
            data["selection"] = selection.record()
        data.pop("prepared", None)
        message = f"preparation incomplete while {phase}: {error}"
        try:
            save(report.with_suffix(RUN), data)
        except OSError as failed:
            raise ValueError(f"{message}\nCould not save the incomplete assignment: {failed}") from error
        if isinstance(error, OSError):
            raise ValueError(f"{message}\nKeep the files in place. Restore access and retry with a fresh report path.") from error
        raise


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def owed_for_change(root, folder, scope, base, accepted=()):
    """-> each judgment a targeted audit lists for the change since `base`, over the sub-scopes, that is not
    accounted for as the files stand: one owed an answer that does not stand, its text unchanged, among the
    unanswered judgments of a report the user accepted, which is found by its fingerprint wherever a later change
    moved its lines.

    The list is kept in `folder` and built again only for another revision, scope or base: building it makes every
    search that pairs a unit with another place, minutes over a large project, at a gate checked many times in an
    apply. While the revision stands the list changes only where a kept answer comes to hold a further line, so
    answers arriving change what is owed."""
    root = Path(root).resolve()
    run = Run(root, Path(folder) / "commit-list.md")
    stands = (measured(designs.evidence_revision)(root), sorted(scope), base)
    if run.data.get("form") != FORM or (run.data.get("revision"), run.data.get("scope"), run.data.get("base revision")) != stands:
        listed_run(run, scope, base)
    else:
        run.data["judgments"] = {k: run.data["judgments"][k] for k in run.data["initial"]}
        run.data.pop("furthered", None)
        run.owe_further()
    left = set()
    for report in accepted:
        left.update(v.get("fingerprint") for v in load(Path(root / report).with_suffix(RUN)).get("unanswered", {}).values())
    out = []
    for key in run.owed():
        check, unit, _ = run.data["judgments"][key]
        if check not in run.held or run.texts.place(unit)[0] is None:
            out.append("unresolved judgment as the files stand: " + key)
        elif not run.fp(key) or run.fp(key) not in left:
            out.append("no good answer as the files stand: " + key)
    save(run.file, run.data)
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def unended(report):
    """-> why a run cannot stand for its audit yet: its readers' answers are not all joined."""
    return [] if load(Path(report).with_suffix(RUN)).get("ended") else ["the audit's run has not ended: " + Path(report).as_posix()]


def unanswered(report):
    """-> the count of judgments a run's report names as unanswered, or None where the run has not ended."""
    data = load(Path(report).with_suffix(RUN))
    return len(data.get("unanswered", {})) if data.get("ended") else None


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report
def observation_records(observations):
    """-> the lines of a report's Review Observations part: each observation a record in a Finding's form, keyed by its
    place in the run, or `none`."""
    if not observations:
        return ["none"]
    lines = ["**Records:**"]
    for n, (place, text) in enumerate(observations, 1):
        said = " ".join(str(text).split())
        lines += ["  - **Finding:** observation-%d \\" % n, "    **Verdict:** review observation \\",
                  "    **Description:** %s \\" % said,
                  "    **Rationale:** A reader met it at `%s`, outside the judgments of its share." % " ".join(str(place).split())]
    return lines


SKILL = ".ai/skills/audit-specs/SKILL.md"
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# @canon-spec specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views
VIEW = ("Check", "Reads", "Unit", "Read With", "Found By", "Method")
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
VIEW_FORM = ("**Reference Key:** Check \\", "**Required:** Reads, Unit, Method")  # the view's key and the columns every row fills
VIEW_RULE = "sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]"


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views
def checks_view(root):
    """-> the rows of the audit skill's view of its checks, one to a reading check in the table's order: what it reads,
    its unit, what is read with it and how that is found, each from the checks' and the reading units' tables, and
    where its method stands."""
    text = spec_text.read(Path(root) / READING_CHECKS)
    checks = spec_checks.first_table(text, "Specification Reading Checks", "Audit")
    home = Path(root) / READING_UNITS
    units = spec_checks.first_table(spec_text.read(home), "Reading Units", "Audit") if home.is_file() else None
    by = {row[0]: [dict(zip(units[0], row)).get(c, "") for c in ("Unit", "Read With", "Found By")] for row in (units[1] if units else [])}
    rows = []
    for row in (checks[1] if checks else []):
        unit, read_with, found_by = by.get(row[0], ["", "", ""])[:3]
        slug = METHODS + re.sub(r"[^a-z0-9]+", "-", row[0].lower()).strip("-") + ".md"
        rows.append([row[0], row[checks[0].index("Reads")], unit, read_with, found_by, "`%s`" % slug])
    return rows


# @canon-spec specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]
def view_findings(root):
    """-> a finding where the view the audit skill holds differs from the one its sources give, none where the
    project holds no audit skill."""
    if not (Path(root) / SKILL).is_file():
        return []
    text = spec_text.read(Path(root) / SKILL)
    held = spec_checks.first_table(text, "The audits", "Check", 2)
    if held and list(held[0]) == list(VIEW) and held[1] == checks_view(root) and "\n".join(VIEW_FORM) in text:
        return []
    return [(VIEW_RULE, SKILL, 0, "the skill's view of its checks differs from its sources: run --write-checks-view")]


# @canon-spec specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views
def write_view(root):
    """Write the view into the audit skill, in place of the table its section on the audits holds, under the lines
    declaring the table's key and its required columns. It writes no other file. -> whether the skill holds that
    section, nothing written where it does not."""
    path = Path(root) / SKILL
    text = path.read_text(encoding="utf-8")
    section, read = reading.sections(text).get(("The audits",)), reading.lines(text)
    if section is None:
        return False
    first, last = section.line - 1, section.subtree_ends - 1
    body = [l.text for l in read[first + 1:last] if l.kind != reading.TABLE and l.text not in VIEW_FORM]
    lines = text.split("\n")
    while body and not body[-1].strip():
        body.pop()
    body += [""] + list(VIEW_FORM)
    table = ["| " + " | ".join(VIEW) + " |", "|" + "---|" * len(VIEW)] + ["| " + " | ".join(c.replace("|", r"\|") for c in r) + " |" for r in checks_view(root)]
    path.write_text("\n".join(lines[:first + 1] + body + [""] + table + [""] + lines[last:]), encoding="utf-8")
    return True

"""An audit of the specs run by readers, its answers kept: the judgments a run lists, the fingerprint of the text an
answer was given on, the answers kept by that text, the shares the owed judgments are packed into, the taking in of
the readers' answers, and the report written from them. Standard library and the code the skills share only. The
list of a full audit's units and pairs is the one design_documents gives every audit; nothing here lists a second."""

import hashlib
import itertools
import json
import os
import re
import subprocess
from pathlib import Path

import constructs
import design_documents as designs
import reading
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
RULE_LIVES, HOME_HOLDS, SUMMARIES = "Where a rule lives", "Whether the home holds the fact", "Directory summary currency"
SKILL_FORM = "Skill form"
RUN = ".assignment.json"  # the run's file beside its report, where the design script reads a run's revisions
FORM = 2  # the form of a run's file, so a run packed in another form is refused and never misread
BRIEF_TOKENS = 600
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
RECORDS_LABEL = "**Records:**"  # the line a section's records stand under
PIECE = 24000  # the characters of a printed piece, fewer than an agent's tool was seen to cut a command's output at
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
ANNOTATION = re.compile(r"^\W*@(?:app|canon)-spec ")  # a spec annotation's line, a comment in any language
ROW = re.compile(r"^(.+/index\.md) row `([^`]+)`$")  # a directory's index and the row it gives one name
LINES = re.compile(r"^`?(.+?)`?(?::| lines? )(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)$")  # a file's lines, one run or several


def tokens(text):
    """-> an estimate of the tokens a text costs a reader, four characters to a token."""
    return len(text) // 4


class Texts:
    """The files' texts read once, LF endings, and the lines a place names."""

    def __init__(self, root):
        self.root, self.held, self.units, self.heads, self.places, self.before = Path(root), {}, {}, {}, {}, {}
        self.tables, self.said, self.code = {}, {}, {}
        self.readers = {}  # each fixture's unit with the units of the tests reading it, set as a run's list is made

    def lines(self, path):
        if path not in self.held:
            full = self.root / path
            self.held[path] = (full.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").split("\n")
                               if full.is_file() else None)
        return self.held[path]

    # @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
    def reached(self, path):
        """-> the 1-based lines of a file an audit reads: of the project's root instructions, those Spec of Record adds."""
        return spec_text.lines_reached(path, "\n".join(self.lines(path) or []))

    def units_of(self, path):
        if path not in self.units:
            lines = self.lines(path)
            self.units[path] = designs.text_units(path, "\n".join(lines)) if lines is not None else {}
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
        comments stands above, and any other statement up to the next blank line. A passage of a Markdown file is itself."""
        path, _, line = passage.rpartition(":")
        if path.endswith(".md") or self.lines(path) is None:
            return passage
        import search
        lines, line = self.lines(path), int(line)
        if path not in self.code:
            language = search.LANGUAGES.get(Path(path).suffix.lower()) or search.languages.variant(path)
            units, _, _, comments = search.read_units("\n".join(lines), Path(path).stem, language) if language else ([], 0, 0, None)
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
            while last < len(lines) and lines[last].strip():
                last += 1
        return "%s:%d-%d" % (path, first, last)

    def row(self, index, label):
        """-> the lines of a directory's index that are the row describing a name, the name linked or not."""
        at = re.compile(r"^\|\s*\[?`" + re.escape(label) + "`")
        return {n for n, line in self.table_lines(index).items() if at.match(line)}

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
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
        return next(((unit, set(value[1])) for unit, value in sorted(self.units_of(path).items()) if said & set(value[1])),
                    (path, numbers))

    def records_alone(self, name):
        """-> whether a section's own text is only the label its records stand under, so it says nothing to judge: each
        record is a unit of its own."""
        lines = [line.strip() for line in self.text(name, "alone").split("\n") if line.strip()]
        return " § " in name and self.place(name, "alone")[0] is not None and lines[1:] == [RECORDS_LABEL]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § The Text Read With a Unit
    def earlier(self, base, unit, role):
        """-> the text of a unit as the revision `base` held it, the copy kept of that revision read before its commit;
        the text of its file there where the file held no unit of that name, and empty where the revision held no such
        file. The text of a file outside its sections is named by its lines today, and is read there by the file's own
        name, since those lines held something else then."""
        path = self.place(unit, role)[0] or designs.unit_file(unit)
        if (base, path) not in self.before:
            kept, old = designs.kept_copy(self.root, base), None
            if kept is not None:
                old = designs.text_of_bytes((kept / path).read_bytes()) if (kept / path).is_file() else None
            else:
                shown = subprocess.run(["git", "show", "%s:%s" % (base, path)], capture_output=True, cwd=self.root)
                old = designs.text_of_bytes(shown.stdout) if shown.returncode == 0 else None
            self.before[base, path] = Texts(self.root)
            self.before[base, path].held[path] = old.split("\n") if old is not None else None
        there = self.before[base, path]
        if there.lines(path) is None:
            return ""
        if LINES.match(unit):
            return there.text(path, "alone")
        return there.text(unit, role) if there.place(unit, role)[0] else "\n".join(there.lines(path))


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
    """-> the hexadecimal SHA-256 of the unit's text, the text of the place read with it, empty for no pair, the
    check's method's and each section its row cites in Enforces, each preceded by its eight-byte big-endian length.
    A unit read with its earlier text, or with what its change replaced, takes that text as the revision held it and
    never the revision's name, so the answer stands while both texts do, whichever revision the change runs from. A
    cited section compared for the passages depending on it takes those words before its earlier text. The same
    section can be a rule the check enforces, compared by the same texts, and an answer to the one is none to the other."""
    _, method, enforced = held[check]
    digest = hashlib.sha256()
    with_ = texts.text(place) if place else ""
    if place == READERS:
        with_ = "\n".join(texts.text(test) for test in texts.readers.get(unit, ()))
    for opening in (EARLIER, REPLACED):
        if place and place.startswith(opening):
            with_ = texts.earlier(place[len(opening):].partition(",")[0], unit, role_of(place))
            if place.endswith(DEPENDING):
                with_ = DEPENDING + "\n" + with_
    for part in [texts.text(unit, role_of(place)), with_, method] + enforced:
        data = part.encode("utf-8")
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)
    return digest.hexdigest()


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


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def same_saying(root, texts, passages):
    """-> {(unit, place)} for Where a rule lives: each passage, `path:first-last`, asked of the search by meaning by
    its own text, which finds a rule restated where a section asked whole does not, and the first five places the
    search gives outside the unit the passage stands in, a place referring to the unit among them. Each is named by its
    section, or by the record the match lies in where the section's own text is only the label its records stand
    under. A passage opening on that label is the first record's. The pair is the unit's, held once whichever side was
    asked."""
    import search
    import sys
    pairs, engine = set(), search.search_of(root)
    try:
        for n, passage in enumerate(sorted(passages), 1):
            path, numbers = texts.place(passage)
            if path is None:
                continue
            unit, own = texts.saying(path, numbers)
            if n % 200 == 0:
                print("search by meaning %d of %d" % (n, len(passages)), file=sys.stderr)
            try:
                places = engine.meaning(asked_of(texts, passage), limit=10).places
            except (ValueError, KeyError, IndexError):
                continue
            found = []
            for place in places:
                if place.path == path and own & set(range(place.first, place.last + 1)):
                    continue
                if place.first not in texts.reached(place.path):
                    continue
                name = place.path + (" § " + place.lineage if place.lineage else ":%d-%d" % (place.first, place.last))
                if texts.records_alone(name):
                    name = texts.saying(place.path, set(range(place.first, place.last + 1)))[0]
                    if texts.records_alone(name):
                        continue
                if name != unit and name not in found:
                    found.append(name)
            for name in found[:5]:
                if (name, unit) not in pairs:
                    pairs.add((unit, name))
    finally:
        engine.close()
    return pairs


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def cited_parts(root, texts, pairs):
    """-> [(unit, passage)] for each file referred to whole and passage referring to it: the unit is the lines of the units of
    the file holding the first three places the search by meaning, asked by the passage in its own words and narrowed
    to the file, finds there; the file whole where the search finds none, as it does in a file it does not read."""
    import search
    out, engine = [], search.search_of(root)
    try:
        for file, passage in sorted(pairs):
            asked = asked_of(texts, passage)
            try:
                places = engine.meaning(asked, narrowed=[file], limit=3).places if asked else []
            except (ValueError, KeyError, IndexError):
                places = []
            held = sorted({n for p in places for v in texts.units_of(file).values() if p.first in v[1] for n in v[1]})
            starts = [n for n in held if n - 1 not in held]
            runs = ",".join("%d-%d" % (n, next(m for m in held[held.index(n):] if m + 1 not in held)) for n in starts)
            out.append(("%s:%s" % (file, runs) if runs else file, passage))
    finally:
        engine.close()
    return out


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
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
    if role_of(place) == "alone" or place.startswith(EARLIER):
        return []
    sides = [[(check, part, place) for part in sorted(part_names(texts, unit))] if partable(texts, unit) else [],
             [(check, unit, part) for part in sorted(part_names(texts, place))] if partable(texts, place) else []]
    return [side for side in sides if side]


def part_names(texts, path):
    """-> {the name of each unit of a file as a pair's side: its lines}. The file's text outside its sections and
    named units is named by its lines, since in a pair the file's own name is the file whole. A section holding only the
    label of its records is left out, since it says nothing to judge."""
    out = {}
    for unit, value in texts.units_of(path).items():
        numbers = set(value[1])
        if numbers and not texts.records_alone(unit):
            out["%s:%s" % (path, ",".join("%d-%d" % run for run in designs.ranges(numbers))) if unit == path else unit] = numbers
    return out


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def judgments(root, texts, scope, base=None, comparisons=()):
    """-> ({key: (check, unit, place)}, the revision the list is taken over, the scope, {a section's comparison:
    the pairs of that section with the passages depending on it}), from the files alone, over the sub-scopes given.
    A full audit lists every judgment of them. A targeted audit lists those the change since `base` bears on.
    `comparisons` are the design script's of a fixture with a test reading it, none where the sub-scopes hold no tests."""
    root = Path(root)
    full = base is None
    scope = sorted(scope)
    listed = designs.independent_readings(root, scope)
    listed.pop("Scope membership", None)
    touched, edits = {}, {}
    if not full:
        touched, _ = designs.change_since(root, base, edits)
    added = {path for path, (old, _) in edits.items() if not old[0]}
    tree = spec_text.scope_tree(root)

    def inside(name):
        path = texts.place(name)[0]
        return path is None or bool(set(tree.sub_scopes_of(path)) & set(scope))

    def hit(name, role="pair"):
        path, numbers = texts.place(name, role)
        return path in touched and bool(numbers & set(touched[path]))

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

    def stands(side, other):
        """-> what stands for a side the change bears on: each unit the change touched of a file it wrote inside,
        and the side itself otherwise: a file the change added or moved, and a file read with its own row of its
        directory's index where the change wrote that row, the one judgment a new row holds to the whole file."""
        row = ROW.match(other or "")
        own = bool(row) and row.group(1) == own_row(side)[0] and bool((texts.place(other)[1] or set()) & own_row(side)[1])
        if not partable(texts, side) or side in added or (own and wrote_row(side)):
            return [side]
        return sorted(u for u, numbers in part_names(texts, side).items() if numbers & set(touched.get(side, ()))) or [side]
    out, passages, overviews, whole, depending = {}, set(), set(), set(), {}
    texts.readers = fixture_readers(texts, comparisons) if SKILL_FORM in listed else {}

    def pair(check, unit, place, overview=False):
        if full:
            out[key_of(check, unit, place)] = (check, unit, place)
            return
        found = {(part, place) for part in (stands(unit, place) if bears(unit, place) else ())}
        if not overview:
            found |= {(unit, part) for part in (stands(place, unit) if bears(place, unit) else ())}
        for a, b in ({(unit, place)} if (unit, place) in found else found):
            out[key_of(check, a, b)] = (check, a, b)
    replaced = REPLACED + str(base)
    reads_a_change = set() if full else designs.change_reading_checks(root, False)
    for check, items in listed.items():
        for item in items:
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
                    if own or any(hit(test) for test in tests):
                        with_ = READERS if tests else None
                        out[key_of(check, name, with_)] = (check, name, with_)
                        if own and check in reads_a_change:
                            out[key_of(check, name, replaced)] = (check, name, replaced)
            elif check == RULE_LIVES:
                if full or hit(unit):
                    passages.add(unit)  # its pairs are the search's, asked by each passage
            elif check == HOME_HOLDS:
                if designs.is_working_file(place.split(" § ")[0]):
                    continue  # no audit reads a working file
                unit, place = place, texts.annotated(unit)  # the section referred to is the unit, read once with each passage referring to it
                if unit == spec_text.ROOT_INSTRUCTIONS:  # referred to whole, the file is the part an audit reads
                    unit = "%s:%s" % (unit, ",".join("%d-%d" % run for run in designs.ranges(set(texts.reached(unit)))))
                parts = texts.place(unit)[0] == unit and len(texts.units_of(unit)) > 1  # a file referred to whole
                if not full and hit(unit) and not hit(place):
                    # the passage depends on text it did not see change, so the section's comparison decides it
                    for section in (stands(unit, place) if parts else [unit]):
                        depending.setdefault(section, set()).add(place)
                elif parts and (full or hit(place)):
                    whole.add((unit, place))  # judged by the file's parts saying what the passage says
                elif full or hit(place):
                    out[key_of(check, unit, place)] = (check, unit, place)
            elif check == SUMMARIES:
                if not place.endswith((".md", "/")):
                    continue  # code aside: a summary is judged against the files written to be read
                if unit.endswith("/architecture.md"):
                    overviews.add(unit)  # its own change is judged passage by passage, below
                    pair(check, place, unit, True)
                    continue
                folder = unit.rsplit("/", 1)[0] + "/"
                label = place[len(folder):]
                pair(check, place, "%s row `%s`" % (unit, label[:-len("index.md")] if label.endswith("/index.md") else label))
            else:
                pair(check, unit, place)
    changed = {"%s:%d-%d" % (o, n, n) for o in overviews for n in touched.get(o, ())
               if n <= len(texts.lines(o)) and texts.lines(o)[n - 1].strip()}
    for unit, place in same_saying(root, texts, changed) if changed else ():
        if inside(place):
            out[key_of(SUMMARIES, unit, place)] = (SUMMARIES, unit, place)
    for sides in same_saying(root, texts, passages) if passages else ():
        unit, place = sorted(sides)  # one judgment and one fingerprint, whichever side the search was asked by
        if inside(unit) and inside(place):
            out[key_of(RULE_LIVES, unit, place)] = (RULE_LIVES, unit, place)
    for unit, place in cited_parts(root, texts, whole) if whole else ():
        out[key_of(HOME_HOLDS, unit, place)] = (HOME_HOLDS, unit, place)
    earlier, comparisons = EARLIER + str(base), {}
    for section in sorted(depending):
        cited = earlier + DEPENDING
        key = key_of(HOME_HOLDS, section, cited)
        out[key] = (HOME_HOLDS, section, cited)
        comparisons[key] = [[HOME_HOLDS, section, passage] for passage in sorted(depending[section])]
    if not full:
        prescribed = designs.prescribed_readings(root, scope)
        for name in designs.rule_comparisons(root, edits, prescribed, False):
            check, _, source = name.removeprefix("Rule comparison: ").partition(" / ")
            if check in prescribed:
                out[key_of(check, source, earlier)] = (check, source, earlier)
    return out, designs.evidence_revision(root), scope, comparisons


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


class Run:
    """One run of an audit of the specs: its list, its answers and its shares, kept beside its report."""

    def __init__(self, root, report):
        self.root, self.report = Path(root).resolve(), Path(report)
        self.file = self.report.with_suffix(RUN)
        self.data = load(self.file)
        self.texts = Texts(self.root)
        self.texts.readers = self.data.get("fixture readers", {})
        self.held = methods(self.root, self.texts)
        self.store_file = store_path(self.root)
        self.store = load(self.store_file)
        self.prints, self.tests = {}, None
        self.given = self.given_prints()

    def given_prints(self):
        """-> the fingerprints this run's shares hold an answer to."""
        return {print_ for share in self.data.get("shares", []) for _, print_ in share.get("kept", [])}

    def script_tests(self):
        """-> what script_tests gives of the run's sub-scopes, the tests collected once as the files stand."""
        if self.tests is None:
            self.tests = script_tests(self.root, self.report, self.data["scope"])
        return self.tests

    def fp(self, key, judgment=None):
        if key not in self.prints:
            check, unit, place = judgment or self.data["judgments"][key]
            self.prints[key] = fingerprint(self.texts, self.held, check, unit, place) if check in self.held else ""
        return self.prints[key]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
    def good(self, key, judgment=None):
        """Whether a judgment holds a good kept answer: one whose fingerprint is the judgment's as the files stand,
        and, in a run started afresh, one this run was given."""
        return self.stands(self.fp(key, judgment))

    def stands(self, print_):
        return bool(print_) and print_ in self.store and (not self.data.get("afresh") or print_ in self.given)

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def answers(self, print_):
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
    def owed(self):
        """-> the judgments owed an answer: each on the list holding no good kept answer that good answers do not
        cover. A section's comparison is covered where each pair it could call for holds a good answer. A pair
        holding a file whole is covered where each unit of the file holds one with the other side; where only some
        do, the pair gives way to the units that do not. The judgments covering one join the list, so the report
        holds their answers."""
        listed, owed = self.data["judgments"], set()
        for key in sorted(listed):
            if self.good(key):
                continue
            pairs = self.data.get("comparisons", {}).get(key)
            sides = [pairs] if pairs is not None else part_pairs(self.texts, *listed[key])
            for side in sides:
                left = [p for p in side if not self.good(key_of(*p), p)]
                if len(left) < len(side) and not (left and pairs is not None):
                    for part in side:
                        listed.setdefault(key_of(*part), list(part))
                    owed.update(key_of(*part) for part in left)
                    break
            else:
                owed.add(key)
        return sorted(owed)

    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    def pack(self):
        """Pack the owed judgments into the shares of the next pass -> the shares written."""
        limit, work, _ = limits(self.root)
        self.data["pass"] = number = self.data.get("pass", 0) + 1
        self.data["added"] = 0  # the answers the joins of this pass add
        factor = 0.5 ** (number - 1)
        entry = sum(tokens("\n".join(self.texts.lines(p) or [])) for p in ENTRY) + BRIEF_TOKENS
        cost = {c: tokens(m) + sum(tokens(e) for e in enforced) for c, (_, m, enforced) in self.held.items()}
        groups = spec_checks.candidate_groups(self.root)
        candidates = {}  # a candidate is its checks: a share is given it only where it judges that line by one
        for heading, listed, _ in groups:
            named = [c for c in self.held if c in heading]  # none where the project holds no such check
            for path, line, name, context in listed:
                candidates.setdefault(path, []).append((int(line), named, "%s:%s [%s] %s" % (path, line, name, context)))
        shares, now = [], None  # the shares filled, and the one being filled
        alike = {}  # each judgment packed: the other judgments of its fingerprint, which its one answer closes

        def size(reads):
            return sum(tokens("\n".join(self.texts.lines(p)[n - 1] for n in sorted(ns) if n <= len(self.texts.lines(p))))
                       for p, ns in reads.items())

        def depending_on(key):
            """-> the passages depending on a changed section, at each place a judgment stands for."""
            held = self.data.get("comparisons", {})
            return list(dict.fromkeys(passage for k in [key] + alike[key] for _, _, passage in held.get(k, ())))

        def also(key):
            """-> what a judgment's line in its share says of the other places its one answer is for."""
            named = ["`%s`%s" % (self.data["judgments"][k][1], " read with " + beside_it(k) if beside_it(k) else "")
                     for k in alike[key]]
            return " | the same texts stand at, and its answer is for: " + "; ".join(named) if named else ""

        def reads_of(key):
            _, unit, place = self.data["judgments"][key]
            got = {}
            for name in (unit, place):
                path, numbers = self.texts.place(name, role_of(place)) if name else (None, None)
                if path:
                    got.setdefault(path, set()).update(numbers)
            beside = self.texts.readers.get(unit, ()) if place == READERS else depending_on(key)
            for name in beside:
                path, numbers = self.texts.place(name)
                if path:
                    got.setdefault(path, set()).update(numbers)
            return got

        def beside_it(key):
            """-> what a judgment's line in its share names as read with its unit, a fixture's tests by their names."""
            _, unit, place = self.data["judgments"][key]
            if place == READERS:
                return "%s, %s" % (place, readers_named(self.texts.readers.get(unit, ())))
            return "`%s`" % place if place else ""
        # the checks whose rules are light judge a unit in one reading, file by file; a check whose rules take a
        # tenth of the reader's limit or more is packed with its own check's, so no other share loads them
        def band(key):
            check = self.data["judgments"][key][0]
            return check if cost.get(check, 0) >= limit / 10 else ""

        def beside(key):
            """-> the larger side of a judgment, which it is packed beside, so a text many pairs share is read once."""
            _, unit, place = self.data["judgments"][key]
            if place and len(self.texts.place(place)[1] or ()) > len(self.texts.place(unit)[1] or ()):
                return self.texts.place(place)[0], place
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
            taken = entry + share["lines"] + sum(cost.get(c, 0) for c in share["checks"])
            return size(share["reads"]) <= (limit - taken) / (1 + work) * factor

        def put(keys, levels):
            """Put judgments in the share being filled, or in a fresh one where together they fit only that. A group no
            share holds is parted by the next level, and one judgment no share holds is a share of its own."""
            nonlocal now
            grown, alone = holding(now, keys), holding(nothing, keys)
            if fits(grown):
                now = grown
            elif fits(alone) or len(keys) == 1:
                if now["keys"]:
                    shares.append(now)
                now = alone
            else:
                for _, group in itertools.groupby(keys, levels[0] if levels else None):
                    put(list(group), levels[1:])
        nothing = {"keys": [], "checks": set(), "reads": {}, "lines": 0}
        levels = (lambda k: self.data["judgments"][k][0], beside)  # a check's judgments over a file, then a unit's
        order = sorted(self.owed(), key=lambda k: (band(k), beside(k)[0] or "", self.data["judgments"][k][0], beside(k), k))
        asked = {}
        for key in order:
            asked.setdefault(self.fp(key) or key, []).append(key)
        alike.update((group[0], group[1:]) for group in asked.values())
        for _, banded in itertools.groupby([key for key in order if key in alike], band):
            now = nothing
            for _, over_file in itertools.groupby(banded, lambda k: beside(k)[0]):
                for _, group in itertools.groupby(over_file, levels[0]):
                    put(list(group), levels[1:])
            shares.append(now)
        folder = self.report.with_suffix(".shares")
        folder.mkdir(parents=True, exist_ok=True)
        written = []
        for n, share in enumerate(shares, 1):
            name = "share-%d-%d" % (number, n)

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
            lines = ["# Share %s" % name, "", "## Checks", ""]
            for check in sorted(share["checks"]):
                lines.append("- **%s.** Its method and the rules it enforces: %s" % (
                    check, ", ".join("`%s`" % w for w in self.held[check][0]) if check in self.held else "its row"))
            lines += ["", "## Judgments", "", "Each judgment stands under the file of its unit, the file a `satisfied` line names."]
            under = None
            for jid, (k, _) in ids.items():
                check, unit, place = self.data["judgments"][k]
                if file_of(k) != under:
                    under = file_of(k)
                    lines += ["", "### %s" % under, ""]
                rest = role_of(place) == "alone" and self.texts.lines(unit) is not None and len(self.texts.units_of(unit)) > 1
                citing = depending_on(k)
                lines.append("- %s | %s | unit: `%s`%s%s%s%s" % (
                    jid, check, unit, " (its text outside its sections and named units)" if rest else "",
                    " | read with: " + beside_it(k) if place else "",
                    " | the passages depending on it: %s" % ", ".join("`%s`" % p for p in citing) if citing else "", also(k)))
            lines += ["", "## Candidates", ""] + (["- %s | %s" % c for c in given.items()] or ["none"])
            (folder / (name + ".md")).write_text("\n".join(lines) + "\n", encoding="utf-8")
            rel = folder.relative_to(self.root).as_posix() + "/" + name
            record = {"pass": number, "share": rel + ".md", "answers": rel + ".answers.jsonl", "judgments": ids,
                      "alike": {j: alike[k] for j, (k, _) in ids.items() if alike[k]}, "candidates": given, "taken": False}
            self.data.setdefault("shares", []).append(record)
            written.append(record)
        save(self.file, self.data)
        return written

    def written(self, share):
        """-> what tells one state of a share's answers file from another, None while there is no file."""
        file = self.root / share["answers"]
        return hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
    def take(self, share):
        """Take in one share's answers file as it stands -> the count of texts it gives their first answer. A file taken
        in before, its reader having written more since, is read whole again in place of what it gave then, and what any
        other share gave is kept beside it. An answer is for every judgment of its text. A line is kept only where it is one JSON
        object of a kind the answers' form gives, holding that kind's keys and naming what its own share holds; an
        answer needs its Basis; and no line answering a judgment over a file is kept while a candidate of that file
        stands unanswered. Each line refused is recorded with why."""
        ids, given = share["judgments"], share["candidates"]
        info = {j: self.data["judgments"][k] for j, (k, _) in ids.items()}
        results, declined, answered, refused, asked, observed = {}, [], set(), [], [], []
        before = {print_ for _, print_ in share.get("kept", [])}
        for print_ in before:
            self.hold(print_, [one for one in self.answers(print_) if one.get("share") != share["share"]])
        share["read"], share["kept"], left, added = self.written(share), [], 0, set()
        self.given = self.given_prints()
        raw = (self.root / share["answers"]).read_text(encoding="utf-8", errors="replace").split("\n")
        parsed = []
        for n, text in enumerate(raw, 1):
            if not text.strip():
                continue
            try:
                line = json.loads(text)
                kind = line["kind"]
                if kind == "satisfied":
                    line["check"], line["file"], list(line["except"])
                    if any(j not in ids for j in line["except"]):
                        raise ValueError("an except names no judgment of the share")
                    if not any(check == line["check"] and (self.texts.place(unit)[0] or "") == (line["file"] or "")
                               for check, unit, _ in info.values()):
                        raise ValueError("a satisfied line names a check and a file no judgment of the share holds")
                elif kind == "answer":
                    if line["judgment"] not in ids or line["result"] not in ("finding", "open") or not str(line["basis"]).strip():
                        raise ValueError("an answer names no judgment of the share, a result other than finding or open, or no basis")
                elif kind == "candidate":
                    if line["candidate"] not in given or line["judgment"] not in list(ids) + [None] or (
                            line["judgment"] is None and not str(line["reason"]).strip()):
                        raise ValueError("a candidate line names no candidate of the share, or declines one with no reason")
                elif kind == "observation":
                    line["place"], line["text"]
                elif kind == "further":
                    line["check"], line["searches"], line["reason"]
                    if line["check"] not in {check for check, _, _ in info.values()}:
                        raise ValueError("a further line names no check of the share")
                    if line.get("judgment") is not None and info.get(line["judgment"], [None])[0] != line["check"]:
                        raise ValueError("a further line names no judgment of its check in the share")
                    if line["searches"] != "all":  # each search by the names the canon gives its fields, in either case
                        line["searches"] = [{str(k).lower(): v for k, v in dict(s).items()} for s in line["searches"]]
                        if not all(str(s.get("query", "")).strip() and s.get("kind") for s in line["searches"]):
                            raise ValueError("a further line holds a search with no Kind or no Query")
                        import search  # an audit reads the files as they stand, so a further search is run with that one target
                        if any(s.get("target", search.CURRENT_OPERATIVE) != search.CURRENT_OPERATIVE for s in line["searches"]):
                            raise ValueError("a further line holds a search of another Target than " + search.CURRENT_OPERATIVE)
                else:
                    raise ValueError("a line of no kind the answers' form gives")
                parsed.append(line)
            except (ValueError, KeyError, TypeError) as error:
                refused.append("%s line %d: %s" % (share["answers"], n, error))
        for line in parsed:
            if line["kind"] == "candidate":
                answered.add(line["candidate"])
                if line["judgment"] is None:
                    declined.append("%s: %s" % (given[line["candidate"]], line["reason"]))
            elif line["kind"] == "observation":
                observed.append([line["place"], line["text"]])
            elif line["kind"] == "further":
                named = line.get("judgment")  # the comparison the reading follows from, or each of its check's in the share
                asked.append((line["check"], line["searches"], [
                    j for j in ids if j == named or (named is None and info[j][0] == line["check"])]))
        open_files = {c.split(":", 1)[0] for cid, c in given.items() if cid not in answered}
        for line in parsed:
            if line["kind"] == "satisfied":
                for j, (check, unit, _) in info.items():
                    if check == line["check"] and (self.texts.place(unit)[0] or "") == (line["file"] or "") and j not in line["except"]:
                        results.setdefault(j, ("satisfied", ""))
            elif line["kind"] == "answer":
                results[line["judgment"]] = (line["result"], str(line["basis"]))

        def keep(key, print_, result, basis):
            others = self.answers(print_)
            own = next((one for one in others if one.get("share") == share["share"]), None)
            if own and (own["result"] == "finding" or result == "satisfied"):
                return  # one reader's finding on a unit stands before its satisfied answer on the file whole
            if own:
                others.remove(own)
            else:
                share["kept"].append([key, print_])
                if not self.stands(print_) and print_ not in before:
                    added.add(print_)
            self.hold(print_, others + [{"judgment": key, "result": result, "basis": basis, "share": share["share"]}])
            self.given.add(print_)
        for j, (key, print_) in ids.items():
            result, basis = results.get(j, (None, ""))
            every = asked_as(share, j)
            why = None
            if result is None:
                why = "none was written"
            elif any(self.texts.place(self.data["judgments"][k][1])[0] in open_files for k in every):
                why = "the script's check refused it: a candidate of its file stands unanswered"
            elif result == "open":
                why = "its reader left it open: " + basis
            if why:
                self.data.setdefault("unanswered", {}).update((k, {"fingerprint": print_, "why": why}) for k in every)
                left += len(every)
                continue
            keep(key, print_, result, basis)
            for k in every:
                self.data.setdefault("unanswered", {}).pop(k, None)
            # a satisfied answer on a file whole was given on every unit of the file as its reader was given it, so it is
            # kept for each while the file stands so
            if result == "satisfied" and self.fp(key) == print_:
                for part in [p for side in part_pairs(self.texts, *info[j]) for p in side]:
                    keep(key_of(*part), self.fp(key_of(*part), part), result, basis)
        # a further line is kept with the answer of each judgment it follows from, so every later list finds it
        sections = self.data.get("comparisons", {})
        for check, searches, following in asked:
            if any(ids[j][0] in sections for j in following):  # a line a section's comparison is among follows from it
                following = [j for j in following if ids[j][0] in sections]
            for print_ in sorted({ids[j][1] for j in following}):
                answers = self.answers(print_)
                for own in (one for one in answers if one.get("share") == share["share"]):
                    if [check, searches] not in own.setdefault("further", []):
                        own["further"].append([check, searches])
                self.hold(print_, answers)
        share.update(taken=True, left=left, declined=declined, refused=refused, observations=observed)
        taken = [s for s in self.data["shares"] if s["taken"]]
        for part in ("declined", "refused", "observations"):
            self.data[part] = [line for s in taken for line in s.get(part, [])]
        self.data["readers"] = []
        for s in taken:  # a judgment counts once for each it stands for, so the counts are the list's
            kept = {print_ for _, print_ in s.get("kept", [])}
            self.data["readers"].append([s["share"], sum(len(asked_as(s, j)) for j, (_, print_) in s["judgments"].items()
                                                         if print_ in kept), s.get("left", 0)])
        return len(added)

    # @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule
    def owe_further(self):
        """List the judgments the `further` lines name that the good kept answers of the run's list hold, each once,
        and owe them. A line following from a section's comparison reaches that section's pairs alone: all of them,
        or those whose passage a search's match lies in. Any other line reaches the places its check governs within
        the run's sub-scopes: every judgment of the check there, or the places its searches match. The lines stand
        with the kept answers and are read against the files each time, so any run and the commit list the same
        further judgments while those answers are good, wherever a later change moved a passage."""
        import search
        pending = [[check, searches, [key]] for key in sorted(self.data["judgments"]) if self.good(key)
                   for one in self.answers(self.fp(key)) for check, searches in one.get("further", [])]
        if not pending or self.data.get("furthered") == pending:
            return  # nothing new is asked since the lines were last read against these files
        self.data["furthered"] = pending
        listed, sections, reached = {}, self.data.get("comparisons", {}), []
        tree, scope = spec_text.scope_tree(self.root), set(self.data["scope"])
        engine = search.search_of(self.root)

        def matches(searches):
            for asked in searches:
                kind = str(asked.get("kind", "")).lower()
                yield from (engine.citers(asked["query"]) if kind == "citers" else
                            engine.meaning(asked["query"]) if kind == "meaning" else
                            engine.pattern(asked["query"]) if kind == "pattern" else engine.terms(asked["query"])).places
        try:
            for check, searches, keys in pending:
                pairs = [pair for key in keys for pair in sections.get(key, ())]
                if pairs and searches != "all":
                    found = [(m.path, set(range(m.first, m.last + 1))) for m in matches(searches)]
                    pairs = [pair for pair in pairs if any(
                        path == self.texts.place(pair[2])[0] and numbers & self.texts.place(pair[2])[1] for path, numbers in found)]
                if any(key in sections for key in keys):
                    listed.update((key_of(*pair), list(pair)) for pair in pairs)
                    continue
                if [check, searches] in reached:
                    continue  # one line kept with several answers of its check reaches the same places once
                reached.append([check, searches])
                if searches == "all":
                    every = judgments(self.root, self.texts, self.data["scope"], comparisons=self.script_tests()[1])[0]
                    self.data["fixture readers"] = self.texts.readers
                    listed.update((key, list(value)) for key, value in every.items() if value[0] == check)
                else:
                    for place in matches(searches):
                        name = reading.SPAN.match(str(place))
                        if name and scope & set(tree.sub_scopes_of(place.path)) and place.first in self.texts.reached(place.path):
                            with_ = READERS if check == SKILL_FORM and self.texts.readers.get(name.group(2)) else None
                            listed[key_of(check, name.group(2), with_)] = [check, name.group(2), with_]
        finally:
            engine.close()
        for key, value in listed.items():
            self.data["judgments"].setdefault(key, value)
        self.owe_further()  # a judgment so listed may hold a kept answer with a further line of its own

    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    def join(self):
        """Take in what the readers wrote since the last join, in any pass, then pack the next pass or end the run -> the
        shares still to read, of this pass while one has no answers file and of the next pass after, empty as the run
        ends. An ended run packs no more: joined again it takes in what a reader wrote late, and raises ValueError where
        a judgment its report accounts for is owed again, the files having changed. A run packed in another form raises
        ValueError too, and nothing of it changes."""
        if self.data.get("form") != FORM:
            raise ValueError("another version of this script packed the run, so this one cannot join its answers: %s stands "
                             "as it was written, and --pack-shares starts a run of its own" % self.report.as_posix())
        late = [s for s in self.data.get("shares", []) if self.written(s) not in (None, s.get("read"))]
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
        if self.owed() and self.data.get("added") and not self.data.get("ended"):  # added by any join of the pass
            return self.pack()
        self.data["ended"] = True
        for key in self.owed():
            # the text a judgment is left on is the one standing as the run ends, whatever stood as it was packed
            self.data.setdefault("unanswered", {}).setdefault(key, {"why": "none was written"})["fingerprint"] = self.fp(key)
        owed = set(self.owed())  # one answered or covered since it was left unanswered is no longer owed
        self.data["unanswered"] = {k: v for k, v in self.data.get("unanswered", {}).items() if k in owed}
        save(self.file, self.data)
        self.write_report()
        return []

    def without_cases(self):
        """-> (a line for each check of the run holding no test case, a line for each offline eval case whose
        declaration is invalid)."""
        evals, invalid = designs.eval_case_checks(self.root, self.data["scope"])
        cases = {check: list(ids) for check, ids in self.data.get("cases", {}).items()}
        for case, checks in evals.items():
            for check in checks:
                cases.setdefault(check, []).append(case)
        results, owed = {}, set(self.owed())
        for key, (check, _, _) in sorted(self.data["judgments"].items()):
            given = self.store[self.fp(key)]["result"] if self.good(key) else None if key in owed else "covered by other answers"
            results.setdefault(check, []).append(given)
        return designs.checks_without_cases(cases, results), invalid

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

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
    def write_report(self):
        """Write the run's one report from the kept answers and the readers' files: each judgment of the list once,
        owed no answer, a finding among its Findings, or among its Unanswered judgments."""
        data = self.data
        findings = [(k, self.finding(k)) for k in sorted(data["judgments"])
                    if self.good(k) and self.store[self.fp(k)]["result"] == "finding"]
        tree = spec_text.scope_tree(self.root)
        warned = []
        keep = (lambda p: any(s in tree.sub_scopes_of(p) for s in data["scope"])) if data["scope"] else (lambda p: True)
        script = [f for f in spec_checks.check(self.root, warned) if keep(f[1])]
        lines = ["# Audit of the specs", "", "**Revision:** %s \\" % data["revision"],
                 "**Scope:** %s" % ", ".join(data["scope"])]
        if data.get("base revision"):
            lines[-1] += " \\"
            lines.append("**Base Revision:** %s" % data["base revision"])
        lines += ["", "## Findings", ""] + (["- **%s.** %s" % f for f in findings] or ["none"])
        lines += ["", "## Script Checks", ""] + (["- `%s:%s` %s: %s" % (p, n, r, m) for r, p, n, m in sorted(script)] or ["none"])
        lines += ["", "### Warnings", ""] + (["- `%s:%s` %s" % (p, n, m) for _, p, n, m in sorted(w for w in warned if keep(w[1]))] or ["none"])
        lines += ["", "## Candidates Declined", ""] + (["- " + d for d in data.get("declined", [])] or ["none"])
        lines += ["", "## Review Observations", ""] + observation_records(data.get("observations", []))
        lines += ["", "## Unanswered Judgments", ""] + ([
            "- **%s.** %s Fingerprint `%s`." % (k, v["why"].rstrip(".") + ".", v["fingerprint"]) for k, v in sorted(data["unanswered"].items())] or ["none"])
        good = [k for k in data["judgments"] if self.good(k)]
        by_run = sum(self.fp(k) in self.given for k in good)
        lines += ["", "## Measurements", "", "- Judgments on the list: %d" % len(data["judgments"]),
                  "  - answered by this run's readers: %d" % by_run,
                  "  - answered by an answer kept before: %d" % (len(good) - by_run),
                  "  - covered by the answers on their parts: %d" % (len(data["judgments"]) - len(good) - len(data["unanswered"])),
                  "  - unanswered: %d" % len(data["unanswered"]),
                  "- Readers started: %d" % len(data.get("readers", []))]
        lines += ["- `%s`: %d answered, %d left" % tuple(r) for r in data.get("readers", [])]
        lines += ["- Answers the script's check refused: %d" % len(data.get("refused", []))]
        lines += ["  - " + r for r in data.get("refused", [])]
        cases = self.report.with_suffix(".cases.json")
        lines += ["", "## Case Results", ""] + (["```json", cases.read_text(encoding="utf-8").strip(), "```"]
                                                if cases.is_file() else ["none recorded"])
        self.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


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
def share_pieces(root, share):
    """-> [the text of each piece of a share, whole and in order], from the run's own file and the files as they stand,
    never the kept answers: where each check's method and the rules it enforces stand, and each judgment's unit and
    place, by file and lines; then those lines, a line many of them name printed once for the methods and once for the
    judgments; then each earlier text a unit is read with. A line longer than a piece is parted over pieces."""
    root, share = Path(root).resolve(), Path(share)
    data = load((root / share.parent).with_suffix(RUN))
    record = next((s for s in data.get("shares", []) if s["share"] == share.as_posix()), None)
    if record is None:
        raise ValueError("no run packed the share " + share.as_posix())
    texts = Texts(root)
    texts.readers = data.get("fixture readers", {})
    held, rules, judged, before = methods(root, texts), {}, {}, []

    def taken(into, name, role):
        path, numbers = texts.place(name, role)
        if path is None:
            return "names no file"
        into.setdefault(path, set()).update(numbers)
        return "`%s` lines %s" % (path, runs_of(numbers))
    index = ["The share %s. Each line of a file is printed after its number." % share.as_posix()]
    asked = {j: data["judgments"][key] for j, (key, _) in
             sorted(record["judgments"].items(), key=lambda one: int(one[0][1:]))}  # J2 before J10, as the share has them
    for check in sorted({check for check, _, _ in asked.values()} & set(held)):
        index.append("%s, its method and rules: %s" % (check, "; ".join(taken(rules, name, "rule") for name in held[check][0])))
        rows = {n for n, line in texts.table_lines(READING_CHECKS).items() if check in constructs._cells(line)}
        rules.setdefault(READING_CHECKS, set()).update(rows)
    for j, (check, unit, place) in asked.items():
        citing = dict.fromkeys(p for k in asked_as(record, j) for _, _, p in data.get("comparisons", {}).get(k, ()))
        said = "%s, %s, unit `%s`: %s" % (j, check, unit, taken(judged, unit, role_of(place)))
        opening = next((o for o in (EARLIER, REPLACED) if place and place.startswith(o)), None)
        if place == READERS:
            said += "; read with " + "; ".join("`%s`: %s" % (t, taken(judged, t, "pair")) for t in texts.readers.get(unit, ()))
        elif opening:
            said += "; read with %s, printed last" % place
            old = texts.earlier(place[len(opening):].partition(",")[0], unit, role_of(place))
            before += [(j, "== %s, %s" % (j, place))] + [(j, line) for line in old.split("\n")]
            if citing:
                said += "; the passages depending on it " + "; ".join("`%s`: %s" % (p, taken(judged, p, "pair")) for p in citing)
        elif place:
            said += "; read with `%s`: %s" % (place, taken(judged, place, "pair"))
        index.append(said)
    lines = ([(None, line) for line in index] + [(None, "=== The methods and the rules they enforce")] + printed(texts, rules)
             + [(None, "=== The units and the places read with them")] + printed(texts, judged) + before)
    pieces, now, length = [], [], 0
    for of, line in lines:
        for part in [line[n:n + PIECE] for n in range(0, len(line), PIECE)] or [""]:
            if now and length + len(part) + 1 > PIECE:
                pieces.append("\n".join(now))
                now = ["== %s, continued" % of] if of else []
                length = sum(len(l) + 1 for l in now)
            now.append(part)
            length += len(part) + 1
    return pieces + ["\n".join(now)]


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage
def script_tests(root, report, scope):
    """-> ({check: [the script cases a run of these sub-scopes owes it]}, the comparisons of a fixture with a test
    reading it), both empty where they do not cover the tests. The run's record holds the cases, and the design
    script's `--check-tests` runs them for the run."""
    cases, comparisons = {}, set()
    if designs.covers_the_tests(root, scope):
        report.parent.mkdir(parents=True, exist_ok=True)
        scripts, comparisons, issue = designs.scoped_script_cases(root, report, scope)
        if issue:
            raise SystemExit(issue)
        for case, checks in sorted(scripts.items()):
            for check in checks:
                cases.setdefault(check, []).append(case)
    return cases, comparisons


def listed_run(run, scope, base, afresh=False):
    """Give a run its list: the judgments the files give over the sub-scopes, and the further judgments the good
    kept answers of that list call for."""
    run.data = {"scope": sorted(scope)}
    listed, revision, scope, comparisons = judgments(run.root, run.texts, scope, base, run.script_tests()[1])
    run.data = {"revision": revision, "scope": scope, "judgments": {k: list(v) for k, v in listed.items()},
                "comparisons": comparisons, "afresh": bool(afresh), "form": FORM, "shares": [], "unanswered": {},
                "fixture readers": run.texts.readers}
    if base is not None:
        run.data["base revision"] = base
    run.owe_further()


def start(root, report, scope, base=None, afresh=False):
    """--pack-shares: list the run's judgments and pack those owed an answer -> (the run, its shares)."""
    root = Path(root).resolve()
    report = designs.audit_destination(root, designs.AUDIT_SKILLS["specs"], (root / report).relative_to(root).as_posix(), fresh=True)
    report.parent.mkdir(parents=True, exist_ok=True)
    run = Run(root, report)
    listed_run(run, scope, base, afresh)
    run.data.update(cases=run.script_tests()[0])
    return run, run.pack()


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
    stands = (designs.evidence_revision(root), sorted(scope), base)
    if (run.data.get("revision"), run.data.get("scope"), run.data.get("base revision")) != stands:
        listed_run(run, scope, base)
    else:
        run.owe_further()
    left = set()
    for report in accepted:
        left.update(v.get("fingerprint") for v in load(Path(root / report).with_suffix(RUN)).get("unanswered", {}).values())
    out = []
    for key in run.owed():
        check, unit, _ = run.data["judgments"][key]
        if check in run.held and run.texts.place(unit)[0] is not None and run.fp(key) not in left:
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
VIEW = ("Check", "Reads", "Unit", "Read With", "Found By", "Method")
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

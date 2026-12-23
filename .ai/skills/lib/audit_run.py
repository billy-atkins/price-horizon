"""An audit of the specs run by readers, its answers kept: the judgments a run lists, the fingerprint of the text an
answer was given on, the answers kept by that text, the shares the owed judgments are packed into, the taking in of
the readers' answers, and the report written from them. Standard library and the code the skills share only. The
list of a full audit's units and pairs is the one design_documents gives every audit; nothing here lists a second."""

import hashlib
import json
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
# the checks whose pairs the script finds by a search or a file's directory, by their names in the table's Audit column
RULE_LIVES, HOME_HOLDS, SUMMARIES = "Where a rule lives", "Whether the home holds the fact", "Directory summary currency"
RUN = ".assignment.json"  # the run's file beside its report, where the design script reads a run's revisions
BRIEF_TOKENS = 400
ROW = re.compile(r"^(.+/index\.md) row `([^`]+)`$")  # a directory's index and the row it gives one name
KEYED = re.compile(r"^(.*\S) \[[^\[\]]+\]$")  # a section and the keyed part of it a name ends on
LINES = re.compile(r"^`?(.+?)`?(?::| lines? )(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)$")  # a file's lines, one run or several


def tokens(text):
    """-> an estimate of the tokens a text costs a reader, four characters to a token."""
    return len(text) // 4


class Texts:
    """The files' texts read once, LF endings, and the lines a place names."""

    def __init__(self, root):
        self.root, self.held, self.units, self.heads, self.places = Path(root), {}, {}, {}, {}

    def lines(self, path):
        if path not in self.held:
            full = self.root / path
            self.held[path] = (full.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").split("\n")
                               if full.is_file() else None)
        return self.held[path]

    def units_of(self, path):
        if path not in self.units:
            lines = self.lines(path)
            self.units[path] = designs.text_units(path, "\n".join(lines)) if lines is not None else {}
        return self.units[path]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def place(self, name, role="pair"):
        """-> (path, the 1-based lines a place names) or (None, None) for a place no file holds. A unit judged alone is
        the unit text_units names, its own text and no section beneath it, a file's name its text before its first
        heading, and a keyed part that is no unit the section holding it. In a pair a file's name is the file whole and
        a section is its unit. A rule a check enforces, named by its section, is taken with the sections beneath it.
        Lines of a file are those lines, and a directory its index."""
        if (name, role) not in self.places:
            self.places[name, role] = self.find(name.strip(), role)
        return self.places[name, role]

    def find(self, name, role):
        found = LINES.match(name)
        if found and self.lines(found.group(1).split(" § ")[0]) is not None:
            runs = [run.split("-") for run in found.group(2).split(",")]
            return found.group(1).split(" § ")[0], {n for run in runs for n in range(int(run[0]), int(run[-1]) + 1)}
        row = ROW.match(name)
        if row and self.lines(row.group(1)) is not None:
            at = re.compile(r"^\|\s*\[?`" + re.escape(row.group(2)) + "`")
            return row.group(1), {n for n, line in enumerate(self.lines(row.group(1)), 1) if at.match(line)}
        name = name.strip("`")
        path = designs.unit_file(name)
        keyed = KEYED.match(name)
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
            return path, set(units[name][1])
        if path not in self.heads:
            self.heads[path] = reading.sections("\n".join(lines))
        span = self.heads[path].get(tuple(name.split(" § ")[1:]))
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


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def methods(root, texts):
    """-> {check: (where its method is found, the method's text, the text of the sections its row cites in Enforces)}:
    a check's method its row of the reading checks' table, its subsection there and the file that subsection names;
    none where the project holds no table of reading checks."""
    if not (Path(root) / READING_CHECKS).is_file():
        return {}
    body = "\n".join(texts.lines(READING_CHECKS) or [])
    table = spec_checks.first_table(spec_text.read(Path(root) / READING_CHECKS), "Specification Reading Checks", "Audit")
    out = {}
    for row in (table[1] if table else []):
        check = row[0]
        slug = METHODS + re.sub(r"[^a-z0-9]+", "-", check.lower()).strip("-") + ".md"
        cited = [m.group(1) for m in spec_checks.CITATION.finditer(row[table[0].index("Enforces")])]
        line = next((l for l in body.split("\n") if l.startswith("|") and check in constructs._cells(l)), "")
        own = texts.text("%s § Specification Reading Checks § %s" % (READING_CHECKS, check), "rule")
        method = "\n".join((line, own, texts.text(slug)))
        where = ["%s § Specification Reading Checks § %s" % (READING_CHECKS, check), slug] + cited
        out[check] = (where, method, [texts.text(c, "rule") for c in cited])
    return out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
def fingerprint(texts, held, check, unit, place):
    """-> the hexadecimal SHA-256 of the unit's text, the text of the place read with it, empty for no pair, the
    check's method's and each section its row cites in Enforces, each preceded by its eight-byte big-endian length."""
    _, method, enforced = held[check]
    digest = hashlib.sha256()
    for part in [texts.text(unit, "pair" if place else "alone"), texts.text(place) if place else "", method] + enforced:
        data = part.encode("utf-8")
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)
    return digest.hexdigest()


def key_of(check, unit, place):
    return "%s | %s" % (check, unit) + (" -> " + place if place else "")


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def same_saying(root, texts, passages):
    """-> {(unit, place)} for Where a rule lives: each passage, `path:first-last`, asked of the search by meaning by
    its own text, which finds a rule restated where a section asked whole does not, and the first five places the
    search gives outside the unit the passage stands in, a place citing the unit among them, each named by its
    section; the pair is the unit's, held once whichever side was asked. The search keeps its own answers while
    the files stand."""
    import search
    import sys
    pairs, engine, clean = set(), search.search_of(root), {}
    try:
        for n, passage in enumerate(sorted(passages), 1):
            path, numbers = texts.place(passage)
            if path is None:
                continue
            if path not in clean:
                clean[path] = spec_text.read(Path(root) / path).split("\n")
            unit, own = next(((u, set(v[1])) for u, v in sorted(texts.units_of(path).items()) if numbers & set(v[1])),
                             (path, numbers))
            if n % 200 == 0:
                print("search by meaning %d of %d" % (n, len(passages)), file=sys.stderr)
            try:
                places = engine.meaning(" ".join(clean[path][i - 1].strip() for i in sorted(numbers)), limit=10).places
            except (ValueError, KeyError, IndexError):
                continue
            found = []
            for place in places:
                if place.path == path and own & set(range(place.first, place.last + 1)):
                    continue
                name = place.path + (" § " + place.lineage if place.lineage else ":%d-%d" % (place.first, place.last))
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
    """-> [(unit, passage)] for each file cited whole and passage citing it: the unit is the lines of the units of
    the file holding the first three places the search by meaning, asked by the passage in its own words and narrowed
    to the file, finds there; the file whole where the search finds none, as it does in a file it does not read."""
    import search
    out, engine = [], search.search_of(root)
    try:
        for file, passage in sorted(pairs):
            path, numbers = texts.place(passage)
            asked = " ".join(spec_text.read(Path(root) / path).split("\n")[n - 1].strip() for n in sorted(numbers)) if path else ""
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


def enforces_cell(texts, passage):
    """-> whether a citing passage, `path:line`, is a row of a table holding an Enforces column."""
    path, numbers = texts.place(passage)
    lines = texts.lines(path) if path else None
    if not lines or len(numbers) != 1:
        return False
    n = min(numbers) - 1
    if not lines[n].startswith("|"):
        return False
    while n > 0 and lines[n - 1].startswith("|"):
        n -= 1
    return "Enforces" in [c.strip() for c in lines[n].strip("|").split("|")]


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def judgments(root, texts, scope, base=None):
    """-> ({key: (check, unit, place)}, the revision the list is taken over, the scope). A full audit lists every
    judgment of its sub-scopes: each unit by itself and each pair. A targeted audit lists each judgment of the full
    list one of whose sides holds or lies within text the change since `base` touched, and a comparison for each
    check whose row, method or enforced rule the change touched."""
    root = Path(root)
    full = base is None
    scope = sorted(scope if full else spec_text.run_sub_scopes())
    listed = designs.independent_readings(root, scope)
    listed.pop("Scope membership", None)
    touched, edits = {}, {}
    if not full:
        touched, _ = designs.change_since(root, base, edits)

    def hit(name, role="pair"):
        path, numbers = texts.place(name, role)
        return path in touched and bool(numbers & set(touched[path]))
    out, passages, overviews, whole = {}, set(), set(), set()
    for check, items in listed.items():
        for item in items:
            unit, _, place = item.partition(" -> ")
            if check == SUMMARIES and place:
                if not place.endswith((".md", "/")):
                    continue  # code aside: a summary is judged against the files written to be read
                if unit.endswith("/architecture.md"):
                    overviews.add(unit)  # its own change is judged passage by passage, below
                    if full or hit(place):
                        out[key_of(check, place, unit)] = (check, place, unit)
                    continue
                folder = unit.rsplit("/", 1)[0] + "/"
                label = place[len(folder):]
                unit, place = place, "%s row `%s`" % (unit, label[:-len("index.md")] if label.endswith("/index.md") else label)
            if check == HOME_HOLDS and place:
                if enforces_cell(texts, unit) or designs.is_working_file(place.split(" § ")[0]):
                    continue  # the cell says where a check runs from, not what the section states; no audit reads a working file
                unit, place = place, unit  # the cited section is the unit, read once with each passage citing it
                if texts.place(unit)[0] == unit and len(texts.units_of(unit)) > 1:
                    if full or hit(unit) or hit(place):
                        whole.add((unit, place))  # a file cited whole is judged by its parts saying what the passage says
                    continue
            if check == RULE_LIVES and place:
                if full or hit(unit):
                    passages.add(unit)  # its pairs are the search's, asked by each passage
                continue
            names = [unit]
            if not place and texts.lines(unit) is not None:  # a file judged alone is judged unit by unit
                names = sorted(u for u, v in texts.units_of(unit).items() if v[1]) or [unit]
            for name in names:
                if full or hit(name, "pair" if place else "alone") or (place and hit(place)):
                    out[key_of(check, name, place)] = (check, name, place or None)
    changed = {"%s:%d-%d" % (o, n, n) for o in overviews for n in touched.get(o, ())
               if n <= len(texts.lines(o)) and texts.lines(o)[n - 1].strip()}
    for unit, place in same_saying(root, texts, changed) if changed else ():
        out[key_of(SUMMARIES, unit, place)] = (SUMMARIES, unit, place)
    for unit, place in same_saying(root, texts, passages) if passages else ():
        out[key_of(RULE_LIVES, unit, place)] = (RULE_LIVES, unit, place)
    for unit, place in cited_parts(root, texts, whole) if whole else ():
        out[key_of(HOME_HOLDS, unit, place)] = (HOME_HOLDS, unit, place)
    if not full:
        prescribed = designs.prescribed_readings(root, scope)
        for name, spans in designs.rule_comparisons(root, edits, prescribed, False).items():
            check, _, source = name.removeprefix("Rule comparison: ").partition(" / ")
            if check in prescribed:
                earlier = "its text at the revision %s, %s" % (base, sorted(spans)[0])
                out[key_of(check, source, earlier)] = (check, source, earlier)
    return out, designs.evidence_revision(root), scope


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
def store_path(root):
    """-> the file of kept answers, in the audit skill's scratch space in the main project, which worktrees share."""
    shown = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], capture_output=True,
                           text=True, cwd=root)
    main = Path(shown.stdout.strip()).parent if shown.returncode == 0 and shown.stdout.strip() else Path(root)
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
        self.held = methods(self.root, self.texts)
        self.store_file = store_path(self.root)
        self.store = load(self.store_file)
        self.prints = {}

    def fp(self, key):
        if key not in self.prints:
            check, unit, place = self.data["judgments"][key]
            self.prints[key] = fingerprint(self.texts, self.held, check, unit, place) if check in self.held else ""
        return self.prints[key]

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
    def good(self, key):
        """Whether a judgment holds a good kept answer: one whose fingerprint is the judgment's as the files stand,
        and, in a run started afresh, one this run was given."""
        return self.fp(key) in self.store and (not self.data.get("afresh") or key in self.data["answered"])

    def owed(self):
        return sorted(k for k in self.data["judgments"] if not self.good(k))

    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share
    def pack(self):
        """Pack the owed judgments into the shares of the next pass -> the shares written."""
        limit, work, _ = limits(self.root)
        self.data["pass"] = number = self.data.get("pass", 0) + 1
        factor = 0.5 ** (number - 1)
        entry = sum(tokens("\n".join(self.texts.lines(p) or [])) for p in ENTRY) + BRIEF_TOKENS
        cost = {c: tokens(m) + sum(tokens(e) for e in enforced) for c, (_, m, enforced) in self.held.items()}
        groups = spec_checks.candidate_groups(self.root)
        candidates = {}  # a candidate is its checks: a share is given it only where it judges that line by one
        for heading, listed, _ in groups:
            named = [c for c in self.held if c in heading]  # none where the project holds no such check
            for path, line, name, context in listed:
                candidates.setdefault(path, []).append((int(line), named, "%s:%s [%s] %s" % (path, line, name, context)))
        shares, now = [], None

        def size(reads):
            return sum(tokens("\n".join(self.texts.lines(p)[n - 1] for n in sorted(ns) if n <= len(self.texts.lines(p))))
                       for p, ns in reads.items())

        def reads_of(key):
            _, unit, place = self.data["judgments"][key]
            got = {}
            for name in (unit, place):
                path, numbers = self.texts.place(name, "pair" if place else "alone") if name else (None, None)
                if path:
                    got.setdefault(path, set()).update(numbers)
            return got
        # the checks whose rules are light judge a unit in one reading, file by file; a check whose rules take a
        # tenth of the reader's limit or more is packed with its own check's, so no other share loads them
        def band(key):
            check, _, place = self.data["judgments"][key]
            return check if cost.get(check, 0) >= limit / 10 else ""

        def beside(key):
            """-> the larger side of a judgment, which it is packed beside, so a text many pairs share is read once."""
            _, unit, place = self.data["judgments"][key]
            if place and len(self.texts.place(place)[1] or ()) > len(self.texts.place(unit)[1] or ()):
                return self.texts.place(place)[0], place
            return designs.unit_file(unit), unit
        order = sorted(self.owed(), key=lambda k: (band(k), beside(k), k))
        for key in order:
            check = self.data["judgments"][key][0]
            extra = reads_of(key)
            if now is not None and band(key) != now["band"]:
                shares.append(now)
                now = None
            if now is not None:
                merged = {p: now["reads"].get(p, set()) | ns for p, ns in extra.items()}
                merged = {**now["reads"], **merged}
                own = sum(tokens(" | ".join(filter(None, self.data["judgments"][k]))) for k in now["keys"] + [key])  # the share's own lines
                room = (limit - entry - own - sum(cost.get(c, 0) for c in now["checks"] | {check})) / (1 + work) * factor
                if size(merged) > room:
                    shares.append(now)
                    now = None
            if now is None:
                now, merged = {"checks": set(), "reads": {}, "keys": [], "band": band(key)}, extra
            now["checks"].add(check)
            now["reads"] = merged
            now["keys"].append(key)
        if now:
            shares.append(now)
        folder = self.report.with_suffix(".shares")
        folder.mkdir(parents=True, exist_ok=True)
        written = []
        for n, share in enumerate(shares, 1):
            name = "share-%d-%d" % (number, n)
            judged = {}
            for k in share["keys"]:
                check, unit, place = self.data["judgments"][k]
                path, numbers = self.texts.place(unit, "pair" if place else "alone")
                judged.setdefault((check, path), set()).update(numbers or ())
            files = sorted({path for _, path in judged if path})
            given = {"C%d" % (i + 1): c for i, c in enumerate(
                text for f in files for line, named, text in candidates.get(f, [])
                if any(line in judged.get((check, f), ()) for check in named))}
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
                rest = not place and self.texts.lines(unit) is not None and len(self.texts.units_of(unit)) > 1
                lines.append("- %s | %s | unit: `%s`%s%s" % (
                    jid, check, unit, " (its text outside its sections and named units)" if rest else "",
                    " | read with: `%s`" % place if place else ""))
            lines += ["", "## Candidates", ""] + (["- %s | %s" % c for c in given.items()] or ["none"])
            (folder / (name + ".md")).write_text("\n".join(lines) + "\n", encoding="utf-8")
            rel = folder.relative_to(self.root).as_posix() + "/" + name
            record = {"pass": number, "share": rel + ".md", "answers": rel + ".answers.jsonl", "judgments": ids,
                      "candidates": given, "taken": False}
            self.data.setdefault("shares", []).append(record)
            written.append(record)
        save(self.file, self.data)
        return written

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
    def take(self, share):
        """Take in one share's answers file -> the count of answers kept. A line is kept only where it is one JSON
        object of a kind the answers' form gives, holding that kind's keys and naming what its own share holds; an
        answer needs its Basis; and no line answering a judgment over a file is kept while a candidate of that file
        stands unanswered. Each line refused is recorded with why."""
        ids, given = share["judgments"], share["candidates"]
        info = {j: self.data["judgments"][k] for j, (k, _) in ids.items()}
        results, declined, answered, refused = {}, [], set(), []
        try:
            raw = Path(self.root / share["answers"]).read_text(encoding="utf-8").split("\n")
        except OSError:
            raw = []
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
                self.data.setdefault("observations", []).append([line["place"], line["text"]])
            elif line["kind"] == "further":
                self.data.setdefault("further", []).append([line["check"], line["searches"], line["reason"]])
        open_files = {c.split(":", 1)[0] for cid, c in given.items() if cid not in answered}
        for line in parsed:
            if line["kind"] == "satisfied":
                for j, (check, unit, _) in info.items():
                    if check == line["check"] and (self.texts.place(unit)[0] or "") == (line["file"] or "") and j not in line["except"]:
                        results.setdefault(j, ("satisfied", ""))
            elif line["kind"] == "answer":
                results[line["judgment"]] = (line["result"], str(line["basis"]))
        kept = 0
        for j, (key, print_) in ids.items():
            result, basis = results.get(j, (None, ""))
            file = self.texts.place(info[j][1])[0]
            why = None
            if result is None:
                why = "none was written"
            elif file in open_files:
                why = "the script's check refused it: a candidate of its file stands unanswered"
            elif result == "open":
                why = "its reader left it open: " + basis
            if why:
                self.data.setdefault("unanswered", {})[key] = {"fingerprint": print_, "why": why}
                continue
            self.store[print_] = {"judgment": key, "result": result, "basis": basis}
            self.data.setdefault("unanswered", {}).pop(key, None)
            self.data["answered"].append(key)
            kept += 1
        self.data.setdefault("declined", []).extend(declined)
        self.data.setdefault("refused", []).extend(refused)
        self.data.setdefault("readers", []).append([share["share"], kept, len(ids) - kept])
        share["taken"] = True
        return kept

    def owe_further(self):
        """List the judgments the readers' `further` lines name, each once, and owe them."""
        import search
        pending, self.data["further"] = self.data.get("further", []), []
        if not pending:
            return
        engine = search.search_of(self.root)
        try:
            for check, searches, _ in pending:
                if searches == "all":
                    for key, value in judgments(self.root, self.texts, spec_text.run_sub_scopes())[0].items():
                        if value[0] == check:
                            self.data["judgments"].setdefault(key, list(value))
                    continue
                for asked in searches:
                    kind = str(asked.get("kind", "")).lower()
                    answer = (engine.citers(asked["query"]) if kind == "citers" else
                              engine.meaning(asked["query"]) if kind == "meaning" else
                              engine.pattern(asked["query"]) if kind == "pattern" else engine.terms(asked["query"]))
                    for place in answer.places:
                        found = reading.SPAN.match(str(place))
                        if found:
                            self.data["judgments"].setdefault(key_of(check, found.group(2), None), [check, found.group(2), None])
        finally:
            engine.close()

    # @canon-spec specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    def join(self):
        """Take in the answers of the pass's shares, then pack the next pass or end the run -> the shares still to
        read, of this pass while one has no answers file and of the next pass after, empty as the run ends. The passes go on until no judgment lacks a good answer or a pass adds none."""
        waiting = [s for s in self.data.get("shares", []) if not s["taken"]]
        unread = [s for s in waiting if not (self.root / s["answers"]).exists()]
        added = sum(self.take(s) for s in waiting if s not in unread)
        save(self.store_file, self.store)
        if unread:  # a share no reader has started is still this pass's, at its own size
            save(self.file, self.data)
            return unread
        self.owe_further()
        if self.owed() and added:
            return self.pack()
        self.data["ended"] = True
        for key in self.owed():
            self.data.setdefault("unanswered", {}).setdefault(key, {"fingerprint": self.fp(key), "why": "none was written"})
        self.data["unanswered"] = {k: v for k, v in self.data.get("unanswered", {}).items() if not self.good(k)}
        save(self.file, self.data)
        self.write_report()
        return []

    # @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
    def write_report(self):
        """Write the run's one report from the kept answers and the readers' files: each judgment of the list once,
        answered by a good kept answer, a finding among its Findings, or among its Unanswered judgments."""
        data = self.data
        findings = [(k, self.store[self.fp(k)]["basis"]) for k in sorted(data["judgments"])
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
        lines += ["", "## Measurements", "", "- Judgments on the list: %d" % len(data["judgments"]),
                  "- Readers started: %d" % len(data.get("readers", []))]
        lines += ["- `%s`: %d answered, %d left" % tuple(r) for r in data.get("readers", [])]
        lines += ["- Answers the script's check refused: %d" % len(data.get("refused", []))]
        lines += ["  - " + r for r in data.get("refused", [])]
        cases = self.report.with_suffix(".cases.json")
        lines += ["", "## Case Results", ""] + (["```json", cases.read_text(encoding="utf-8").strip(), "```"]
                                                if cases.is_file() else ["none recorded"])
        self.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage
def script_cases(root, report, scope):
    """-> {check: [the script cases a run of these sub-scopes owes it]}, none where they do not cover the tests; the
    run's record holds them, and the design script's `--check-tests` runs them for the run."""
    cases = {}
    if designs.covers_the_tests(root, scope):
        scripts, _, issue = designs.scoped_script_cases(root, report, scope)
        if issue:
            raise SystemExit(issue)
        for case, checks in sorted(scripts.items()):
            for check in checks:
                cases.setdefault(check, []).append(case)
    return cases


def start(root, report, scope, base=None, afresh=False):
    """--pack-shares: list the run's judgments and pack those holding no good answer -> (the run, its shares)."""
    root = Path(root).resolve()
    report = designs.audit_destination(root, designs.AUDIT_SKILLS["specs"], (root / report).relative_to(root).as_posix(), fresh=True)
    report.parent.mkdir(parents=True, exist_ok=True)
    run = Run(root, report)
    listed, revision, scope = judgments(root, run.texts, scope, base)
    run.data = {"revision": revision, "scope": scope, "judgments": {k: list(v) for k, v in listed.items()},
                "afresh": bool(afresh), "answered": [], "shares": [], "unanswered": {},
                "cases": script_cases(root, report, scope)}
    if base is not None:
        run.data["base revision"] = base
        designs.keep_files(root, report.with_suffix(designs.KEPT), revision)
    return run, run.pack()


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit
def gaps(root, report, accepted=False):
    """-> why a run's evidence is not current: each judgment of its list that, as the files stand, neither holds a
    good kept answer nor stands, its text unchanged, among the unanswered judgments of a report the user accepted.

    The list is the one the run saved, trusted for speed: building it again from the files makes every search that
    pairs a unit with another place, minutes over a large project, at a gate checked many times in an apply. Each
    listed judgment is still held to the files as they stand, and the caller holds the record to the scope required
    and the last targeted run to the current revision. The cost is a judgment the files would add to the list while
    that revision stands, which only a change to the pairing itself brings."""
    run = Run(root, report)
    if not run.data.get("ended"):
        return ["the audit's run has not ended: " + Path(report).as_posix()]
    run.data["afresh"] = False
    out = []
    for key, (check, unit, _) in run.data["judgments"].items():
        if check not in run.held or run.texts.place(unit)[0] is None or run.good(key):
            continue
        left = run.data.get("unanswered", {}).get(key)
        if not (accepted and left and left["fingerprint"] == run.fp(key)):
            out.append("no good answer as the files stand: " + key)
    return out


def unanswered(report):
    """-> the count of judgments a run's report names as unanswered, or None where the run has not ended."""
    data = load(Path(report).with_suffix(RUN))
    return len(data.get("unanswered", {})) if data.get("ended") else None


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report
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
VIEW_FORM = ("**Reference Key:** Check \\", "**Required:** Reads, Method")  # the view's key and the columns every row fills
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
    lines = path.read_text(encoding="utf-8").split("\n")
    if "## The audits" not in lines:
        return False
    first = lines.index("## The audits")
    last = next((n for n in range(first + 1, len(lines)) if lines[n].startswith("## ")), len(lines))
    body = [l for l in lines[first + 1:last] if not l.startswith("|") and l not in VIEW_FORM]
    while body and not body[-1].strip():
        body.pop()
    body += [""] + list(VIEW_FORM)
    table = ["| " + " | ".join(VIEW) + " |", "|" + "---|" * len(VIEW)] + ["| " + " | ".join(c.replace("|", r"\|") for c in r) + " |" for r in checks_view(root)]
    path.write_text("\n".join(lines[:first + 1] + body + [""] + table + [""] + lines[last:]), encoding="utf-8")
    return True

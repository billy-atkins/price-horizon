"""Comparison for audit run."""

import reading
import design_evidence
from . import _evidence_digest as audit_evidence_digest
from . import _inputs as audit_inputs
from . import _revisions as audit_revisions
from functools import lru_cache
from pathlib import Path
import spec_text
import hashlib
import json
import os
import sqlite3
import sys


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


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share § Reuse of a Pair Search
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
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
            self.source = audit_evidence_digest.evidence_digest([scope, snapshot, checker_reading()])
            folder = root / spec_text.SCRATCH_SPACE / "audit-specs"
            folder.mkdir(parents=True, exist_ok=True)
            self.db = sqlite3.connect(folder / "rule-comparisons.sqlite", timeout=0.1)
            self.db.execute("CREATE TABLE IF NOT EXISTS comparisons "
                            "(passage TEXT PRIMARY KEY, evidence TEXT, endpoints TEXT, receipt TEXT)")
            self.pending = []
        except (sqlite3.Error, OSError, search.CannotSearch):
            self.disable()

    def disable(self):
        audit_inputs.count_work("comparison_store_errors", 1)
        if self.db is not None:
            self.db.close()
            self.db = None

    def read(self, passage, unit, query):
        if self.db is None:
            return None
        try:
            row = self.db.execute("SELECT evidence, endpoints, receipt FROM comparisons WHERE passage=?",
                                  (passage,)).fetchone()
            if row and row[0] == self.source and row[2] == audit_evidence_digest.evidence_digest([self.source, passage, unit, query, row[1]]):
                endpoints = json.loads(row[1])
                if isinstance(endpoints, list) and len(endpoints) <= 5 and all(isinstance(n, str) for n in endpoints):
                    audit_inputs.count_work("recovered_passages", 1)
                    return endpoints
        except (ValueError, TypeError, sqlite3.Error):
            self.disable()
        return None

    def keep(self, passage, unit, query, endpoints):
        if self.db is not None:
            encoded = json.dumps(endpoints)
            self.pending.append((passage, self.source, encoded,
                                 audit_evidence_digest.evidence_digest([self.source, passage, unit, query, encoded])))
            if len(self.pending) >= 64:
                self.flush()

    def flush(self):
        if self.db is not None and self.pending:
            try:
                with self.db:
                    self.db.executemany("INSERT OR REPLACE INTO comparisons VALUES (?, ?, ?, ?)", self.pending)
                audit_inputs.count_work("saved_passages", len(self.pending))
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
    lib = Path(__file__).resolve().parents[1]
    entry = lib.parents[1] / search.SKILL / "scripts" / (search.SKILL + ".py")
    files = sorted(lib.rglob("*.py")) + ([entry] if entry.is_file() else [])
    scripts = {p.relative_to(lib.parents[1]).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    return audit_evidence_digest.evidence_digest([scripts, sys.executable, sys.version, os.environ.get("SPEC_OF_RECORD_GENERATION"),
                            search.SCHEMA, search.MODEL, spec_text.canon_texts()])


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
@audit_inputs.measured
def same_saying(root, texts, passages):
    """-> {(unit, place)} for Where a rule lives: each passage, `path:first-last`, asked of the search by meaning by
    its own text, which finds a rule restated where a section asked whole does not, and the first five places the
    search gives outside the unit the passage stands in, a place referring to the unit among them. Each is named by its
    section, or by the record the match lies in where the section's own text is only the label its records stand
    under. A passage opening on that label is the first record's. The pair is the unit's, held once whichever side was
    asked."""
    import search
    audit_inputs.count_work("passages", len(passages))
    pairs, engine, ranked = set(), audit_inputs.measured(search.search_of, "search.open")(root), {}
    rank = audit_inputs.measured(engine.meaning, "search.repeated_rules")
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
                        audit_inputs.count_work("ranking_requests", 1)
                        ranked[key] = rank(query, limit=limit).places
                        audit_inputs.count_work("rankings_done", 1)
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
                name = place.path + (reading.MARK + place.lineage if place.lineage else ":%d-%d" % (place.first, place.last))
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


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
@audit_inputs.measured
def cited_parts(root, texts, pairs):
    """Retain the script address for structural selection. Rank other sources by the claim."""
    import search
    audit_inputs.count_work("whole_citations", len(pairs))
    out = sorted((file, passage) for file, passage in pairs if file.endswith(".py"))
    if len(out) == len(pairs):
        return out
    engine, sections = audit_inputs.measured(search.search_of, "search.open")(root), {}
    rank = audit_inputs.measured(engine.meaning, "search.cited_parts")
    try:
        for file, passage in sorted(set(pairs) - set(out)):
            asked = asked_of(texts, passage)
            key = file, asked
            if key not in sections:
                try:
                    if asked:
                        audit_inputs.count_work("citation_requests", 1)
                    places = rank(asked, narrowed=[file], limit=3).places if asked else []
                    if asked:
                        audit_inputs.count_work("citations_done", 1)
                except (ValueError, KeyError, IndexError):
                    # Keep the full file for this caller. Do not cache a failed lookup.
                    out.append((file, passage))
                    continue
                hits = {place.first for place in places}
                held = {n for _, lines in texts.units_of(file).values() if hits.intersection(lines) for n in lines}
                runs = ",".join("%d-%d" % span for span in design_evidence.ranges(held))
                sections[key] = "%s:%s" % (file, runs) if runs else file
            out.append((sections[key], passage))
    finally:
        engine.close()
    return out


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
@audit_inputs.measured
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
            "%s/%s.py::%s" % (spec_text.TESTS, module.replace(".", "/"), name.split("[")[0]))
    return {unit: sorted(tests) for unit, tests in sorted(out.items())}


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
@audit_inputs.measured
def script_callers(texts, base, edits, touched):
    """Find surviving direct references to changed script definitions in the requested population.
    A deletion in a textual diff marks the next line. The two unit inventories decide whether the
    definition at that line actually changed."""
    scripts = {p for p in texts.subjects if p.endswith(".py")}
    changed = {}
    removed_lines, additions = {}, {}
    prefix = audit_revisions.previous_library(texts, base)
    for path, ((_, removed), (_, written)) in edits.items():
        if not path.endswith(".py") or path not in scripts and not (
                audit_revisions.script_path(path, prefix) and texts.lines(path) is None):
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
    texts.predecessors = audit_revisions.moved_definitions(texts, base, removed_lines, additions)
    exports = audit_revisions.script_exports(texts, base, scripts, changed)
    callers = {}
    for path in sorted(scripts):
        current = texts.units_of(path)
        sources = [texts]
        if (base, path) in texts.before and texts.before[base, path].lines(path) is not None:
            sources.append(texts.before[base, path])
        for source in sources:
            for line, targets in audit_revisions.script_references(source, path, changed, exports):
                caller = next((u for u, (_, lines) in source.units_of(path).items() if line in lines), None)
                if caller in current and targets - {caller}:
                    callers.setdefault(caller, set()).update(targets - {caller})
    return {unit: sorted(names) for unit, names in sorted(callers.items())}

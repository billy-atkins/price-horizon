"""Prepare the evidence of a change and account for a comparison that cannot fit."""
import reading
import ast
from collections import Counter
from difflib import SequenceMatcher
import math
from pathlib import Path
import re
from typing import NamedTuple

import design_evidence
import search


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
# what a comparison's unit is read with: a changed source's earlier text, and the text a unit's own change replaced
EARLIER, REPLACED = "its text at the revision ", "the text its change replaced, at the revision "
DEPENDING = ", for the passages depending on it"  # closes the place of the comparison of a section referred to, apart from a rule's

# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
READERS = "the tests reading it"  # what a fixture is read with: every test reading it, in the one judgment


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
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


def runs_of(numbers):
    """-> line numbers as the runs they make, `3-9, 12-12`."""
    return ", ".join("%d-%d" % run for run in design_evidence.ranges(set(numbers)))


def ranges(numbers):
    return [list(span) for span in design_evidence.ranges(set(numbers))]


def span(numbers):
    return runs_of(numbers) if numbers else "none"


def mapped_lines(now, old):
    """Only identical, ordered lines may share a display. Retain physical addresses on both sides."""
    current, earlier = list(now), list(old)
    same, inserted, removed = [], [], []
    for op, a, b, c, d in SequenceMatcher(None, list(now.values()), list(old.values())).get_opcodes():
        if op == "equal":
            same.extend(zip(current[a:b], earlier[c:d]))
        else:
            inserted.extend(current[a:b])
            removed.extend(earlier[c:d])
    return matching_ranges(same), inserted, removed


def matching_ranges(same):
    runs = []
    for n, m in same:
        if runs and n == runs[-1][1] + 1 and m == runs[-1][3] + 1:
            runs[-1][1], runs[-1][3] = n, m
        else:
            runs.append([n, n, m, m])
    return runs


class ScriptReading(NamedTuple):
    current: set
    prior: set
    entries: tuple


def statements(lines):
    """Map each complete top-level statement, including decorators and its specification annotations."""
    for node in ast.parse("\n".join(lines)).body:
        first = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", ())])
        while first > 1 and lines[first - 2].lstrip().startswith("#"):
            first -= 1
        names, references, options = set(), set(), set()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        for child in ast.walk(node):
            if isinstance(child, ast.Name):
                if isinstance(child.ctx, ast.Load):
                    references.add(child.id)
                elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                    names.add(child.id)
            elif isinstance(child, ast.Attribute):
                references.add(child.attr)
            elif isinstance(child, ast.Constant) and isinstance(child.value, str) and child.value.startswith("--"):
                options.add(child.value)
        if "ArgumentParser" in references:
            options.add("--help")
        yield names, references, options, set(range(first, node.end_lineno + 1))


def entry_scripts(texts, unit, passages):
    """Resolve only the skill entry points identified by the passage and its owning skill."""
    entries = {}
    for passage in passages:
        source = texts.place(passage)[0] or ""
        skills = set(re.findall(r"\.ai/skills/([a-zA-Z0-9_-]+)/", texts.text(passage)))
        owner = re.fullmatch(r"\.ai/skills/([a-zA-Z0-9_-]+)/SKILL\.md", source)
        if owner:
            skills.add(owner[1])
        skills.discard("lib")
        for skill in sorted(skills):
            path = f".ai/skills/{skill}/scripts/{skill}.py"
            if path == unit or path in entries:
                continue
            lines = texts.lines(path)
            if not lines:
                return None
            imports = {name.name for node in ast.walk(ast.parse("\n".join(lines)))
                       if isinstance(node, ast.ImportFrom) and node.module == Path(unit).stem
                       for name in node.names}
            if not imports or "*" in imports:
                return None
            entries[path] = imports
    return entries


def select_script(texts, unit, passages, revision):
    """A named interface can be checked without assigning all the unrelated implementations."""
    if not passages or not texts.lines(unit):
        return None
    anchors = []
    for passage in passages:
        claim = texts.text(passage)
        if re.search(r"\b(?:entire|whole|throughout|every|anywhere|nowhere|all|never)\b", claim, re.I):
            return None
        names = set(re.findall(r"`([a-zA-Z_]\w*)(?:\([^()\n]*\))?`", claim))
        flags = set(re.findall(r"(?<![\w-])--[a-zA-Z][\w-]*", claim))
        if not (names or flags):
            return None
        anchors.append((names, flags))
    entries = entry_scripts(texts, unit, passages)
    if entries is None:
        return None
    current = texts.lines(unit)
    old = {}
    if revision:
        source, old = texts.earlier_lines(revision, unit, "pair")
        if source != unit or not old:
            return None
    rows = []
    for source in [texts] + ([texts.before[revision, unit]] if revision else []):
        if unit not in source.script_statements:
            source.script_statements[unit] = list(statements(source.lines(unit)))
        rows.append(source.script_statements[unit])
    defined = set().union(*(names for side in rows for names, _, _, _ in side))
    available = set().union(*(options for side in rows for _, _, options, _ in side))
    named = set().union(*entries.values())
    wanted = set()
    for names, flags in anchors:
        if not flags <= available or not names <= defined:
            return None
        named.update(names)
        wanted.update(flags)
    if not named <= defined:
        return None
    selected = [set(), set()]
    if revision:
        _, added, removed = mapped_lines(dict(enumerate(current, 1)), old)
        selected = [set(added), set(removed)]
    # Use both revisions to catch deleted declarations and references that no longer exist.
    changed = {name for side, numbers in zip(rows, selected) for names, _, _, occupied in side
               if numbers & occupied for name in names}
    # Command tables can be separate from the parser that advertises and dispatches their options.
    options = {name for side in rows for names, _, flags, _ in side if flags & wanted for name in names}
    # A caller can hand parsed arguments to a separate dispatcher. Include the
    # definitions it invokes on either side, even if those definitions are unchanged.
    direct = {ref for side in rows for names, refs, flags, _ in side
              if names & named or flags & wanted or refs & options for ref in refs}
    named.update(direct & defined)
    named.update(options)
    named.update(changed)
    callers_of = changed | options
    for side, numbers in zip(rows, selected):
        for names, refs, flags, occupied in side:
            if occupied & numbers or names & named or flags & wanted or refs & callers_of:
                numbers.update(occupied)
    if not selected[0]:
        return None
    return ScriptReading(*selected, tuple(sorted(entries)))


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share § Dividing the Targets
def fixture_lines(rows):
    """Keep each source address and give repeated lines a key at their first occurrence."""
    if any("⟦" in line for _, line in rows):
        return rows
    counts = Counter(line.partition(": ")[2] for _, line in rows if line[:1].isdigit())
    keys = {}
    result = []
    for path, line in rows:
        number, _, text = line.partition(": ")
        if number.isdigit() and counts[text] > 1:
            if text in keys:
                line = f"{number}: {keys[text]}"
            else:
                key = f"⟦{len(keys) + 1}⟧"
                if (len(text) - len(key)) * (counts[text] - 1) > len(key) + 1:
                    keys[text] = key
                    line = f"{number}: {key} {text}"
        result.append((path, line))
    return result


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Script References
def script_reading(texts, unit, place):
    if not place or place == READERS:
        return None
    revision = None
    passages = [place]
    if place.startswith((EARLIER, REPLACED)):
        if not place.startswith(EARLIER) or not place.endswith(DEPENDING):
            return None
        revision = place[len(EARLIER):].partition(",")[0]
        passages = texts.dependents.get(unit, ())
    key = unit, revision, tuple(passages)
    if key not in texts.script_readings:
        try:
            texts.script_readings[key] = select_script(texts, unit, passages, revision)
        except (SyntaxError, RecursionError):
            texts.script_readings[key] = None
    return texts.script_readings[key]


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share § Dividing the Targets
def comparison(texts, check, unit, place, revision, role):
    """Select change evidence once per comparison, independently of its placement in a share."""
    identity = check, unit, place
    if identity in texts.changes:
        return texts.changes[identity]
    path, ns = texts.place(unit, role)
    source, old = texts.earlier_lines(revision, unit, role)
    result = None
    if path and ns and old:
        reading = texts.script_reading(check, unit, place)
        if reading:
            ns = reading.current
            old = {n: old[n] for n in sorted(reading.prior)}
        lines = texts.lines(path)
        now = {n: lines[n-1] for n in sorted(ns)}
        matches, added, lost = mapped_lines(now, old)
        shared = ", ".join(f"{a}-{b} = {c}-{d}" for a, b, c, d in matches)
        note = (f"Current = earlier lines: {shared or 'none'}. New or revised here: {span(added)}. "
                f"Removed or replaced earlier: {span(lost)}.")
        saved = sum(len(old[i]) + 1 for _, _, c, d in matches for i in range(c, d + 1))
        if reading or saved > len(note):
            mapped = {"current": ranges(now), "prior": ranges(old), "same": matches,
                      "new": ranges(added), "removed": ranges(lost)}
            result = (source, {i: old[i] for i in lost}, mapped, note)
    texts.changes[identity] = result
    return result


KEY_TITLE = "Repeated citations in this file, with their exact wording and destinations"
CITATION = re.compile(r"\[`([^`\n]+)`\]\([^()\n]+\)")


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share § Dividing the Targets
def citation_key(lines):
    """Keep the heading in place and give each repeated full citation once in its source file."""
    if any("⟦" in line or "⟧" in line for line in lines):
        return {}, lines
    counts = Counter(match[0] for line in lines for match in CITATION.finditer(line))
    key, replacements = {}, {}
    saving = 0
    for original, count in counts.items():
        if count < 2:
            continue
        heading = reading.leaf(CITATION.fullmatch(original)[1]).split("/")[-1]
        short = f"⟦{len(key) + 1} {heading}⟧"
        saved = count * (len(original) - len(short)) - len(original) - len(short) - 4
        if saved > 0:
            key[short] = original
            replacements[original] = short
            saving += saved
    if saving <= len(KEY_TITLE) + 1:
        return {}, lines
    return key, [CITATION.sub(lambda m: replacements.get(m[0], m[0]), line) for line in lines]


def size_issue(record, texts, judgment):
    _, unit, place = judgment
    path, ns = texts.place(unit, role_of(place))
    total = before = 0
    for file, segments in record["ranges"]["source"].items():
        if path == file:
            lines = texts.lines(file)
            total += sum(len(lines[n - 1]) + len(str(n)) + 3 for a, b in segments for n in range(a, b + 1) if n in ns)
            total -= record.get("citation savings", {}).get(path, 0)
    if place and place.startswith((EARLIER, REPLACED)):
        revision = place.rsplit("revision ", 1)[-1].split(",")[0]
        source, old = texts.earlier_lines(revision, unit, role_of(place))
        spans = record["ranges"]["earlier"].get(revision + ":" + source, ())
        before = sum(len(old[n]) + (len(str(n)) + 3 if "revision maps" in record else 1)
                     for a, b in spans for n in range(a, b + 1))
    target = (total + 3) // 4
    previous = (total + before + 3) // 4 - target
    limit, fixed, factor = record["limit"], record["entry"], record["factor"]
    capacity = max(0, math.floor(factor * (limit - fixed) / (1 + record["work"])))
    return dict(entry=fixed, target=target, earlier=previous, companions=record["body"] - target - previous,
                body=record["body"], allowance=capacity, limit=limit, factor=factor, work=record["work"],
                over=max(0, record["body"] - capacity), fixed_excess=max(0, fixed - limit + 1))

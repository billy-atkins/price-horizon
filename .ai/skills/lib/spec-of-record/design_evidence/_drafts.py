"""Drafts for design documents."""

import constructs
from . import _values_of as design_values_of
from . import _what_paths as design_what_paths
import record_types
import spec_text
import functools
import layout
import reading


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def projected_definitions(home):
    """Read complete tables after standing the step, including individual row changes."""
    lines = spec_text.strip_fences(home).split("\n")
    drafted = {}
    for title, (h, end) in spec_text.sections(home).items():
        if title not in constructs.FIELD_TABLES:
            continue
        own = lines[h + 1:end]
        drafted[title] = {"columns": constructs.column_tables_of("\n".join(own))}
        for index, head in enumerate(constructs.field_table_heads(own), 1):
            key = title if index == 1 else f"{title} #{index}"
            rows, _ = constructs.field_rows(own, head)
            if key in constructs.FIELD_TABLES and all(len(row) == 4 for _, row in rows):
                drafted.setdefault(key, {})["fields"] = tuple(row for _, row in rows)
    return drafted


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def draft_place_problems(step, what, drafts, source, root):
    """-> {id(draft): problem} for each Draft of a step whose Place lies within no place its step's What names: within
    one is that place or a section beneath it, or, under a directory the What names, a file not yet standing at that
    path or a section of such a file. Such a Draft stands nowhere and is checked no further, its spec annotations among
    it. `source` holds the files the Drafts are read against, and `root` is the project's."""
    named, dirs = design_what_paths.named_places(what, root), [d for d in design_what_paths.what_paths(what, root) if d.endswith("/")]

    def within(path, lineage, selector):
        if any(p.lstrip("/") == path and (lin is None or lineage == lin or reading.beneath(lineage or "", lin))
               and (not key or (lin == lineage and key == selector)) for p, lin, key in named):
            return True
        return not (source / path).is_file() and any(d == "./" or path.startswith(d) for d in dirs)

    return {id(d): "design plan step %s's Draft, line %d: its Place %s lies within no place its "
                   "step's What names" % (step, d["place_line"] + 1, d["place"])
            for d in drafts if not within(d["path"], d["lineage"], d.get("selector"))}


def snippet_lines(text):
    """-> (a Snippet's lines, its blank lines before and after taken off, the count of blank lines taken off before)."""
    lines = text.split("\n")
    lead = 0
    while lead < len(lines) and not lines[lead].strip():
        lead += 1
    end = len(lines)
    while end > lead and not lines[end - 1].strip():
        end -= 1
    return lines[lead:end], lead


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
def own_text_alone(lines):
    """Whether a Snippet standing for a section holds its own text alone: one heading, its first line, and no other."""
    return [h.line for h in reading.headings("\n".join(lines))] == [1]


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations
def keyed_edit(files, draft, bounds, tables):
    """Locate one source interval and verify the complete replacement against the declared key."""
    path, section = draft["path"], draft["lineage"]
    body = files[path]
    lines = body.split("\n")
    citation = reading.parse_citation(draft["place"])
    if not citation or not citation.part:
        raise ValueError("its Place has no valid key")
    columns = [".".join(parts) for parts, value in citation.part]
    wanted = tuple(value for parts, value in citation.part)
    operation = draft["operation"]
    if operation not in ("add", "replace", "remove"):
        raise ValueError("its keyed Place needs an Operation")
    supplied, _ = snippet_lines(draft["text"] or "")
    snippet = "absent" if draft["text"] is None else "invalid"
    markdown_item = supplied and draft.get("info", layout.MARKDOWN_INFO) == layout.MARKDOWN_INFO
    pairs = reading.pairs(draft["selector"])
    if (len(pairs) != len(citation.part)
            or any(not record_types.KEY_VALUE.fullmatch(pair) or ";" in pair for pair in pairs)
            or any(not value for value in wanted)):
        raise ValueError("its Place must supply every key value")
    table_matches = []
    for table in tables.get(section, []):
        prefix = table["name"] + "." if table["name"] else ""
        if [prefix + column for column in table["key"]] == columns:
            table_matches.append(table)
    record_type = record_types.type_of(reading.leaf(section), path)
    is_record = bool(record_type and record_type["identifying"] == columns)
    if len(table_matches) + int(is_record) != 1:
        raise ValueError("its key must identify one record section or keyed Basic Table")
    matches = []
    if is_record:
        start, end = bounds
        records_at = next((n for n in range(start + 1, end) if lines[n] == "**Records:**"), None)
        if records_at is None:
            raise ValueError("its owning section has no Records field")
        insert_at = records_at + 1
        def item_key(item):
            fields = design_values_of.values_of(item)
            return tuple(record_types.value_of(fields[k]) if k in fields else None for k in columns)
        n = insert_at
        while n < end:
            if not lines[n].strip():
                n += 1
                continue
            if not lines[n].startswith("  - "):
                break
            item, following = record_types.read_item(lines, n, end)
            last = following
            while last > n and not lines[last - 1].strip():
                last -= 1
            if item["fields"] and item_key(item) == wanted:
                matches.append((n, last))
            insert_at = last
            n = following
        if markdown_item and supplied[0].startswith("  - "):
            errors = []
            item, stop = record_types.read_item(supplied, 0, len(supplied), errors)
            if not errors and stop == len(supplied) and item["fields"] and item_key(item) == wanted:
                snippet = "complete"
    else:
        table = table_matches[0]
        indexes = [table["header"].index(k) for k in table["key"] if k in table["header"]]
        def row_key(cells):
            if len(cells) == len(table["header"]):
                return tuple(cells[i].strip() for i in indexes)
        insert_at = table["line"] + 1
        for line, cells in table["rows"]:
            if row_key(cells) == wanted:
                matches.append((line - 1, line))
            insert_at = line
        if markdown_item and len(supplied) == 1 and supplied[0].startswith("|"):
            if row_key(constructs.cells(supplied[0])) == wanted:
                snippet = "complete"
    values, rows, conditions = draft_decision_table("Keyed Item Operations")
    facts = {"Operation": operation, "Match count": ("zero", "one", "many")[min(len(matches), 2)], "Snippet": snippet}
    try:
        result = constructs.evaluate(values, rows, conditions, ["Result"], facts)["Result"]
    except (KeyError, constructs.Undecided, constructs.Overlapping) as exc:
        raise ValueError(f"Keyed Item Operations does not decide {facts}") from exc
    if result == "addition":
        return insert_at, insert_at, supplied, is_record
    if result in ("replacement", "removal") and len(matches) == 1:
        start, end = matches[0]
        return start, end, supplied if result == "replacement" else [], is_record
    if result == "invalid":
        raise ValueError(f"its {operation} operation matches {len(matches)} existing items with a {snippet} Snippet")
    raise ValueError(f"unsupported Keyed Item Operations result: {result}")


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
def require_fixture_file(body):
    """Reject edits through a malformed container or to an incomplete result."""
    records, errors = spec_text.fixtures_of(body)
    if errors or not records:
        line, reason = errors[0] if errors else (1, "expected a fixture")
        raise ValueError("line %d: %s" % (line, reason))


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
def stand_whole_places(files, drafts):
    """-> (files with a step's Drafts of text standing in them, {id(draft): (path, first, last, lead) 0-based in those
    files, or a reason it stands nowhere}): each Draft's place found in `files`, the files as the earlier steps' Drafts
    leave them, and answered by the canon's table of where a Draft stands."""
    files, where = dict(files), {}
    table = draft_decision_table("Where a Draft Stands", level=4)

    def placement(section, own, exists, parent):
        # Only text already admitted within the step reaches this projection.
        return constructs.evaluate(*table, ["Stands"], {
            "Within its What?": True, "Text?": True, "A section?": section, "Its own text alone?": own,
            "Held by the files?": exists, "Its parent stands?": parent})["Stands"]

    for d in drafts:
        if d["lineage"] is None:
            result = placement(False, True, d["path"] in files, True)
            if result not in ("in place of that file, whole", "as a new file at that path"):
                where[id(d)] = result
                continue
            lines, lead = snippet_lines(d["text"])
            files[d["path"]] = "\n".join(lines) + "\n"
            where[id(d)] = (d["path"], 0, len(lines) - 1, lead)
    secs = {p: spec_text.sections(files[p]) for p in {d["path"] for d in drafts} if p in files}
    placed = {(d["path"], d["lineage"]): d for d in drafts if d["lineage"] is not None}
    # Project routine ancestors only for a named parent. They supply structure,
    # never content or a second Draft for the builder to maintain.
    headings = {}
    for draft in drafts:
        path, lineage = draft["path"], draft["lineage"]
        if not lineage or not draft.get("context"):
            continue
        titles = reading.titles(lineage)[:-1]
        if (path, reading.MARK.join(titles) or None) not in draft["context"]:
            continue
        files.setdefault(path, "")
        for depth, title in enumerate(titles, 1):
            parent = reading.MARK.join(titles[:depth])
            key = path, parent
            if parent not in secs.get(path, {}) and key not in placed:
                headings[key] = {"path": path, "lineage": parent, "text": "#" * (depth + 1) + " " + title}
    placed.update(headings)
    edits, children = {}, {}
    for d in [*headings.values(), *drafts]:
        if d["lineage"] is None:
            continue
        if "projected_lines" in d:
            lines, lead = d["projected_lines"], 0
        else:
            lines, lead = snippet_lines(d["text"])
        held = secs.get(d["path"], {})
        parent = reading.parted_last(d["lineage"])[0] if reading.nested(d["lineage"]) else None
        new_parent = parent is not None and parent not in held and (d["path"], parent) in placed
        stands = new_parent or (d["path"] in files and (parent is None or parent in held))
        own = own_text_alone(lines)
        result = placement(True, own, d["lineage"] in held, stands)
        if result.startswith("nowhere"):
            where[id(d)] = ("its Place's parent neither stands in the files nor is drafted by its step" if own
                            else "its Snippet holds more than the own text of the section its Place names")
            continue
        if result.startswith("in place"):
            h, end = held[d["lineage"]]
            edits.setdefault(d["path"], []).append((h, end, 1, d, lines, lead))
            continue
        if not result.startswith("after the last section"):
            raise ValueError("unexpected section placement: " + result)
        if new_parent:
            children.setdefault((d["path"], parent), []).append((d, lines, lead))
            continue
        body = files[d["path"]].split("\n")
        at = len(body) - (1 if body and body[-1] == "" else 0)
        if parent is not None:
            at = max(e for lin, (_, e) in held.items() if lin == parent or reading.beneath(lin, parent))
        edits.setdefault(d["path"], []).append((at, at, 0, d, lines, lead))

    def descend(path, d, lines, lead, out):
        out.append((d, lines, lead))
        for c in children.pop((path, d["lineage"]), []):
            descend(path, *c, out)

    for path, eds in edits.items():
        body = files[path].split("\n")
        out = []
        pos = 0
        for start, end, kind, d, lines, lead in sorted(eds, key=lambda e: (e[0], e[2], -reading.depth(e[3]["lineage"]))):
            out += body[pos:start]
            run = []
            descend(path, d, lines, lead, run)
            for k, (dd, ls, ld) in enumerate(run):
                if out and out[-1].strip() and (kind == 0 or k):
                    out.append("")
                where[id(dd)] = (path, len(out), len(out) + len(ls) - 1, ld)
                out += ls
            if end < len(body) and body[end].strip() and "projected_lines" not in d:
                out.append("")
            pos = end
        out += body[pos:]
        files[path] = "\n".join(out)
    for (path, _), left in children.items():
        for d, _, _ in left:
            where[id(d)] = "its Place's parent neither stands in the files nor is drafted by its step"
    return files, where


def held_text(path, files):
    """-> the text of a file as the Drafts leave it: the files' where they hold it, else the canon's beside the script,
    as the construct checks read the canon, else None."""
    return files[path] if path in files else spec_text.canon_texts().get(path)


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands
@functools.lru_cache(maxsize=None)  # one entry to each table the script runs, each read from the canon beside it
def draft_decision_table(title, home="specs/methodology/working-files/design-plan-step.md", level=5):
    text = spec_text.canon_texts()[home]
    headings = [h for h in reading.headings(text) if h.level == level and h.title == title]
    if len(headings) != 1:
        raise ValueError(f"{home} § {title}: expected one section")
    heading = headings[0]
    body = "\n".join(text.split("\n")[heading.line:heading.ends - 1])
    for _, kind, fields, tables, _ in constructs.declarations(body, {}):
        if kind == "Decision Table" and tables:
            values = {key: value for _, key, value in fields}
            conditions = [key.strip() for key in values["Conditions"].split(",")]
            table = tables[0]
            rows = [dict(zip(table["header"], cells)) for _, cells in table["rows"]]
            return values, rows, conditions
    raise ValueError(f"{home} § {title}: missing Decision Table")

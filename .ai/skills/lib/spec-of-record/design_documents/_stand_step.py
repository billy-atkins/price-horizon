"""Stand step for design documents."""

import design_evidence
import constructs
from . import _entries as design_entries
from pathlib import Path
import record_types
import spec_text
import collections
import layout
import reading
import reference_text


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations
def stand_step(files, drafts):
    """Project each keyed group as one section edit, alongside ordinary file and section Drafts."""
    keyed = [d for d in drafts if d.get("selector")]
    if not keyed:
        return design_evidence.stand_whole_places(files, drafts)
    record_types.TYPES.clear()
    home = files.get(constructs.HOME, "")
    with constructs.drafted_copy(design_entries.definitions_in(files), constructs.draft_conventions(home)[0]):
        record_types.declared_types({**spec_text.canon_texts(), **files})
    whole = [d for d in drafts if not d.get("selector")]
    groups = collections.defaultdict(list)
    for d in keyed:
        groups[d["path"], d["lineage"]].append(d)
    fixture_paths = set()
    proxies, errors = [], {}
    for (path, section), members in groups.items():
        try:
            body = files.get(path, "")
            if spec_text.durable_kind(path) == spec_text.FIXTURE and path != spec_text.FIXTURES + "/" + spec_text.FIXTURES_INDEX:
                design_evidence.require_fixture_file(body)
                fixture_paths.add(path)
            bounds = spec_text.sections(body).get(section)
            if not bounds:
                raise ValueError("its keyed collection does not exist before the step")
            conflicts = [d for d in whole if d["path"] == path and d["lineage"] in (None, section)]
            if conflicts:
                raise ValueError("its keyed Draft overlaps a whole file or section Draft")
            tables = record_types.basic_tables(body)
            edits = []
            seen = set()
            for d in members:
                key = reading.parse_citation(d["place"]).part
                if key in seen:
                    raise ValueError("multiple Drafts identify the same item")
                seen.add(key)
                start, end, replacement, record = design_evidence.keyed_edit(files, d, bounds, tables)
                edits.append((start, end, key, replacement, record, d))
            first, last = bounds
            lines = body.split("\n")[first:last]
            result, spans = [], []
            cursor = first
            for start, end, key, replacement, record, d in sorted(edits, key=lambda e: e[:3]):
                result.extend(lines[cursor-first:start-first])
                if record and start == end and result and result[-1].strip() not in ("", "**Records:**"):
                    result.append("")
                spans.append((d, len(result), len(replacement)))
                result.extend(replacement)
                cursor = end
            lines = result + lines[cursor-first:]
            proxy = dict(members[0], selector=None, text="\n".join(lines), projected_lines=lines)
            proxies.append((proxy, spans))
        except (ValueError, TypeError) as exc:
            errors.update((id(d), str(exc)) for d in members)
    if errors:
        return files, {id(d): errors.get(id(d), "its step contains an invalid keyed change") for d in drafts}
    after, where = design_evidence.stand_whole_places(files, whole + [proxy for proxy, _ in proxies])
    for path in sorted(fixture_paths):
        try:
            design_evidence.require_fixture_file(after[path])
        except ValueError as exc:
            return files, {id(d): str(exc) if d["path"] == path else "its step contains an invalid keyed change"
                           for d in drafts}
    for proxy, spans in proxies:
        path, at, _, _ = where.pop(id(proxy))
        # each keyed Draft stands on its own item's lines, a removal on none
        where.update((id(d), (path, at + first, at + first + count - 1, design_evidence.snippet_lines(d["text"] or "")[1]))
                     for d, first, count in spans)
    return after, where


def stood_steps(text, root, source=None):
    """-> [(step, the files before its Drafts, the files after them, its Drafts within its bound, each of text with
    where it stands as stand_step gives it, {id(draft): problem} of its Drafts outside its bound as
    draft_place_problems gives it)] in the steps' order: the files as the specs
    stand, read from `source` where given, each step's Drafts of text standing in them as the earlier steps' leave
    them, a reference's link set aside in each Snippet as spec_texts sets it aside; a file a Draft stands for that the
    specs' texts hold none of read from the project where it stands there, else from the canon beside the script, as
    held_text reads it."""
    steps = design_evidence.read_steps(text) or []
    if not any(s["drafts"] for s in steps):
        return []
    source = Path(root) if source is None else source
    files = dict(spec_text.spec_texts(source))
    for fixture in (source / spec_text.FIXTURES).glob("*.md"):
        files[spec_text.FIXTURES + "/" + fixture.name] = spec_text.read(fixture)
    out = []
    for s in steps:
        what = str(record_types.value_of(s["fields"]["What"])) if "What" in s["fields"] else ""
        drafts = [d for d in s["drafts"] if d["info"] is not None or d.get("selector")]
        outside = design_evidence.draft_place_problems(s["name"], what, drafts, source, root)
        inside = [d for d in drafts if id(d) not in outside]
        texts = [dict(d, text=reference_text.strip(d["text"]) if d["text"] is not None else None)
                 for d in inside if d["info"] == layout.MARKDOWN_INFO or d.get("selector")]
        for d in texts:
            if d["path"] not in files:
                place = source / d["path"]
                body = spec_text.read(place) if place.is_file() else design_evidence.held_text(d["path"], files)
                if body is not None:
                    files[d["path"]] = body
        named = {(path.lstrip("/"), lineage) for path, lineage, _ in design_evidence.named_places(what, root)}
        for d in texts:
            if d["lineage"] and not d.get("selector"):
                d["context"] = named
        before = files
        files, where = stand_step(files, texts) if texts else (files, {})
        out.append((s, before, files, [(d, where.get(id(d))) for d in texts] +
                    [(d, None) for d in inside if d["info"] != layout.MARKDOWN_INFO and not d.get("selector")], outside))
    return out

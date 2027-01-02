"""Author complete units against a named reading, preserving everything outside them."""

from hashlib import sha256
import json
from pathlib import Path
import re

import design_evidence as evidence
import reading
import record_types
from . import _actions
from . import _publication
from . import _report_inputs


def request(path):
    data = json.loads(Path(path).read_bytes(), object_pairs_hook=evidence.unique_evidence_fields)
    if not isinstance(data, dict):
        raise ValueError("expected one JSON object")
    return data


def slug(value):
    if not isinstance(value, str) or not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", value):
        raise ValueError("expected a name in lowercase words")
    return value


def scalar(value):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1 or value.endswith("\\"):
        raise ValueError("expected a single field value")
    return value


def fields(values, indent=0, first=""):
    """Render ordered fields and nested lists. Leave judgments to the caller."""
    if not isinstance(values, dict) or not values:
        raise ValueError("expected fields")
    lines = []
    for i, (name, value) in enumerate(values.items()):
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 ?'()-]*", name):
            raise ValueError("invalid field name")
        lead = (" " * indent + (first if i == 0 else " " * len(first))) + "**" + name + ":**"
        depth = indent + len(first) + 2
        if isinstance(value, list):
            if not value:
                raise ValueError("expected at least one item in " + name)
            lines.append(lead)
            for index, item in enumerate(value):
                if isinstance(item, dict):
                    if index:
                        lines.append("")
                    lines.append(fields(item, depth, "- "))
                else:
                    lines.append(" " * depth + "- " + scalar(item))
            if i + 1 < len(values):
                lines.append("")
        elif name == "Snippet" and isinstance(value, str) and "\n" in value:
            lines.append(lead)
            lines.extend(" " * depth + line if line else "" for line in value.splitlines())
        else:
            lines.append(lead + " " + scalar(value) + (" \\" if i + 1 < len(values) else ""))
    return "\n".join(lines)


def body(value):
    if isinstance(value, list):
        if not value:
            raise ValueError("no records supplied")
        return "**Records:**\n" + "\n\n".join(fields(item, 2, "- ") for item in value)
    if isinstance(value, dict):
        return fields(value)
    if not isinstance(value, str) or not value.strip():
        raise ValueError("missing content")
    return value.strip("\n")


def design_at(value):
    path = Path(value)
    if not path.suffix:
        path = Path(evidence.PLANS) / (slug(value) + ".md")
    expected = Path(evidence.PLANS).resolve() / (slug(path.stem) + ".md")
    if path.resolve() != expected or path.absolute() != expected or not evidence.is_plans_folder(expected.parent):
        raise ValueError("expected this skill's active design path")
    return expected


# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def initial(design, data):
    if set(data) - {"Source", "Scope", "Purpose", "Spawned By", "Depends On Designs", evidence.IMPACT}:
        raise ValueError("only source, scope, purpose, lineage and application impact belong in a new design")
    scope = data["Scope"]
    if scope not in (("code",) if design.parent.name == evidence.CODE_PLANS else ("canon-specs", "application-specs")):
        raise ValueError("scope does not belong to this skill")
    header = fields({"Name": design.stem, "Status": "not-started", "Source": data["Source"], "Scope": scope,
                     "Spawned By": data.get("Spawned By", "none"), "Depends On Designs": data.get("Depends On Designs", "none"),
                     "Validated": "none"})
    purpose = body(data["Purpose"])
    if any(h.level <= 2 for h in reading.headings(purpose)):
        raise ValueError("unexpected heading in purpose")
    parts = {"Purpose": purpose, "Design Goals": evidence.NOT_YET_STATED,
             "The Design Frame": "\n\n".join("### " + title + "\n\n" + evidence.NOT_YET_STATED for title in evidence.FRAME),
             "Design Plan Steps": evidence.NOT_YET_DRAFTED}
    if scope == "canon-specs":
        parts[evidence.IMPACT] = scalar(data[evidence.IMPACT])
    parts["Out of Scope"] = "None yet."
    return "# Design Document\n\n" + header + "".join("\n\n## " + key + "\n\n" + val for key, val in parts.items()) + "\n"


def target_of(design, data):
    target = Path(data["file"]) if "file" in data else design
    if target.resolve() != target.absolute() or not target.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError("expected a direct path in this project")
    if target.resolve() == design:
        return design, "plan"
    report = _actions.report_of(str(target))
    if report:
        if report[2] < 1 or not evidence.report_fields(evidence.log_type()[2].get(report[1], ())):
            raise ValueError("expected a numbered report of a known kind")
        if report[0] != design or target.resolve() != evidence.report_file(*report).resolve():
            raise ValueError("report belongs to another design")
        return target, "report"
    text = design.read_text(encoding="utf-8")
    relative = target.resolve().relative_to(Path.cwd().resolve()).as_posix()
    if (not evidence.is_applying(text) or not evidence.over_applied(evidence.log_entries(text))
            or relative not in evidence.step_files(evidence.step_places(text), evidence.created_paths())
            or target.suffix != ".md" or not target.is_file()):
        raise ValueError("expected a standing Markdown file within this apply")
    return target, "governed"


def replace_unit(text, lineage, content, order=()):
    """Replace a whole section or add an optional part at its declared position."""
    headings = list(reading.headings(text))
    selected = [h for h in headings if reading.MARK.join(h.lineage) == lineage]
    lines = text.split("\n")
    if len(selected) == 1:
        h = selected[0]
        start, end, level = h.line, h.subtree_ends - 1, h.level
        inserted = []
    elif not selected and lineage in order:
        start = end = next((h.line - 1 for h in headings if h.level == 2 and h.title in order
                            and order.index(h.title) > order.index(lineage)), len(lines) - int(text.endswith("\n")))
        level, inserted = 2, ["## " + lineage]
    else:
        raise ValueError("expected one complete section at " + lineage)
    if any(h.level <= level for h in reading.headings(content)):
        raise ValueError("content crosses its section boundary")
    suffix = lines[end:]
    if not suffix or suffix == [""]:
        suffix = []
    prefix = lines[:start]
    if inserted and prefix and prefix[-1]:
        prefix.append("")
    return "\n".join(prefix + inserted + ["", content.rstrip("\n"), ""] + suffix)


def bind_names(design, text, additions):
    """Append the author's binding events, then update every current reference before publishing anything."""
    from . import _validation
    if not isinstance(additions, list) or not additions:
        raise ValueError("give the new bindings in order")
    existing = evidence.section(text, "Name Bindings")
    original = evidence.read_plan(text)
    records = "\n\n".join(fields(row, 2, "- ") for row in additions)
    content = (existing.rstrip() + "\n\n" if existing else "**Records:**\n") + records
    text = replace_unit(text, "Name Bindings", content.strip("\n"), evidence.SECTIONS)
    after = evidence.read_plan(text)
    for owner, events in after["name_history"].items():
        major, kind, record = owner
        before = original["name_history"].get(owner, [])
        if events[:len(before)] != before:
            raise ValueError("cannot rewrite the history of " + record)
        if len(events) <= len(before) or major != original["major"]:
            continue
        old = before[-1][1] if before else events[0][1]
        new = events[-1][1]
        if old and new and old != new:
            if old not in original[kind + "s"] or new in original[kind + "s"]:
                raise ValueError("ambiguous rename of " + old)
            text, _, _ = _validation.renamed_text(design, text, kind, old, new)
    return text


def revise_record(text, title, change):
    """Walk the declared list fields from the owning section to one complete record."""
    if set(change) != {"select", "value"} or not isinstance(change["select"], list) or not change["select"]:
        raise ValueError("expected a selection and one replacement record")
    heads = [h for h in reading.headings(text) if reading.MARK.join(h.lineage) == title]
    if len(heads) != 1:
        raise ValueError("expected one owner for the record")
    lines = text.split("\n")
    start = heads[0].line
    stop = heads[0].subtree_ends - 1
    owner = None
    for selector in change["select"]:
        if not isinstance(selector, list) or len(selector) != 3 or not all(isinstance(s, str) and s for s in selector):
            raise ValueError("expected list field, key field and key")
        group, key, name = selector
        if owner is None:
            section = "\n".join(lines[start:stop])
            collection = evidence.field_of(section, group)
            if not collection or record_types.indent(lines[start + collection["line"]]):
                raise ValueError("expected a top-level list")
        else:
            groups = [f for f in owner["fields"] if f["key"] == group]
            if len(groups) != 1:
                raise ValueError("missing or ambiguous list " + group)
            collection = groups[0]
        matches = [item for item in collection["items"] or [] if item["fields"]
                   and item["fields"][0]["key"] == key and str(record_types.value_of(item["fields"][0])) == name]
        if len(matches) != 1:
            raise ValueError("missing or ambiguous record " + name)
        owner = matches[0]
    value = change["value"]
    if not isinstance(value, dict) or next(iter(value), None) != key or value[key] != name:
        raise ValueError("keep the selected record's key")
    first = start + owner["line"]
    end = start + max(owner["lines"]) + 1
    while end > first and not lines[end - 1].strip():
        end -= 1
    replacement = fields(value, record_types.indent(lines[first]), "- ")
    return "\n".join(lines[:first] + [replacement] + lines[end:])


def plan_unit(text, title, value):
    if title in (evidence.LOG, "The Design Frame", "Name Bindings", evidence.OBSERVATIONS):
        raise ValueError("use the owning action for history, identity, observations or a frame part")
    if title == "Steering Decisions":
        full = evidence.section(text, title) or ""
        if not isinstance(value, dict) or "Name" not in value:
            raise ValueError("give one steering decision")
        record = fields(value, 2, "- ")
        if record in full.split("\n\n"):
            return text
        if any(dict(row).get("Name") == value["Name"] for row in evidence.records(full) or []):
            raise ValueError("this steer is already recorded")
        content = (full.rstrip() + "\n\n" if full.strip() else "**Records:**\n") + record
        return replace_unit(text, title, content.strip("\n"), evidence.SECTIONS)
    allowed = set(evidence.SECTIONS) | {"The Design Frame § " + t for t in evidence.FRAME if t != evidence.AREAS}
    if title not in allowed:
        raise ValueError("unknown or derived part " + title)
    if isinstance(value, dict) and "select" in value:
        return revise_record(text, title, value)
    return replace_unit(text, title, body(value), evidence.SECTIONS)


def report_unit(design, target, text, title, value, source, entries):
    _, kind, number = _actions.report_of(str(target))
    if any((k, n) == (kind, number) for k, n, _ in entries):
        raise ValueError("a logged report is historical")
    report = evidence.read_report(text)
    order = [name for name, *_ in evidence.report_parts()]
    if title not in order or title in ("Title", "Hand-back", "Script Output", "Check Inventory"):
        raise ValueError("part belongs to the script or requires settlement")
    cold = kind in (*evidence.REVIEWS, evidence.JUDGMENT)
    taken = evidence.HAND_BACK in dict(report["parts"])
    append_search = taken and kind in evidence.REVIEWS and title == "Searches"
    if cold and not append_search and (taken == (title in evidence.REVIEWER_PARTS)):
        raise ValueError("part does not belong to this author")
    if evidence.report_stamp(text):
        raise ValueError("report is already settled")
    if title == "Settlement":
        if not isinstance(value, dict) or set(value) & {"Validated", "Earlier Reports"}:
            raise ValueError("the script supplies the settlement facts")
        earlier = _report_inputs.selected(design, target, source, entries)["Earlier Reports"]
        value = {**({"Ending": value["Ending"]} if "Ending" in value else {}),
                 "Earlier Reports": earlier or ["none"], **value}
    elif title == "Traces":
        value = _report_inputs.trace_rows(_report_inputs.selected(design, target, source, entries), value)
    elif title == "Searches":
        folder = evidence.design_folder(design) / "searches"
        owner = folder / kind / str(number) if cold and not taken else folder / "builder"
        value = _report_inputs.searches(value, source, research=evidence.research_report(report), folder=owner)
        if append_search and dict(report["parts"]).get(title):
            previous = evidence.section(text, title).rstrip("\n")
            keys = {row.get("Search") for row in report["records"]["Searches"]}
            if any(row["Search"] in keys for row in value):
                raise ValueError("keep the reviewer's searches and use a new key")
            value = previous.lstrip("\n") + "\n\n" + "\n\n".join(fields(row, 2, "- ") for row in value)
    elif title == "Reading":
        previous = dict(report["parts"]).get(title)
        if previous:
            raise ValueError("keep the original assignment and reading")
        version = _report_inputs.version_of(source, entries, f"{kind}-{number}", report)
        if not isinstance(value, dict) or "Design Version" in value:
            raise ValueError("the reading version is supplied by the script")
        value = {"Design Version": version, **value}
    return replace_unit(text, title, body(value), order)


# @canon-spec: specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Freeing the Design
# @canon-spec: specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work
def revision(value, *, write):
    """Read one revision or apply all its disjoint units in one checked replacement."""
    try:
        design = design_at(value[0])
        data = request(value[1])
        if set(data) - {"file", "start", "revision", "parts"}:
            raise ValueError("unknown request field")
        if "start" in data:
            if set(data) != {"start"}:
                raise ValueError("start takes a new design alone")
            start = dict(data["start"])
            inputs = []
            handoffs = start.pop("handoffs", [])
            if not isinstance(handoffs, list) or (handoffs and start["Scope"] != "application-specs"):
                raise ValueError("expected a list of canon designs handing work to the application")
            for name in handoffs:
                source = design_at(name)
                raw = source.read_bytes()
                text = raw.decode("utf-8").replace("\r\n", "\n")
                handoff = evidence.section(text, evidence.IMPACT)
                if (dict(evidence.opening_fields(evidence.header_text(text))).get("Scope") != "canon-specs"
                        or not handoff or handoff.strip() in ("none", evidence.NOT_YET_STATED)):
                    raise ValueError("no handoff in " + name)
                inputs.append((source, raw))
                start["Purpose"] = body(start["Purpose"]) + "\n\nHanded on by " + source.stem + "\n\n" + handoff.strip()
            new = initial(design, start).encode()
            if write:
                _publication.publish(design, design, None, new, inputs)
            else:
                print(new.decode())
            return 0
        original = design.read_bytes()
        target, kind = target_of(design, data)
        creating = kind == "report" and not target.exists()
        raw = b"" if creating else target.read_bytes()
        key = (_report_inputs.report_revision(target, raw, original.decode("utf-8"))
               if kind == "report" else sha256(raw).hexdigest())
        if not write:
            print(json.dumps({"file": str(target), "revision": key, "parts": [reading.MARK.join(h.lineage)
                               for h in reading.headings(raw.decode("utf-8"))]}, ensure_ascii=False))
            return 0
        parts = data["parts"]
        if data.get("revision") != key or not isinstance(parts, dict) or not parts:
            raise ValueError("expected the current revision and complete named parts")
        if any(a != b and reading.beneath(b, a) for a in parts for b in parts):
            raise ValueError("overlapping sections")
        text = raw.decode("utf-8").replace("\r\n", "\n")
        if kind == "report" and (creating or text.startswith("## Check Inventory")):
            _, report_kind, number = _actions.report_of(str(target))
            if "Reading" not in parts:
                raise ValueError("a new report needs its reading")
            title = parts.pop("Title", {})
            optional = ("Stopped At", "Goal Comparison", "Frame Comparison")
            if not isinstance(title, dict) or set(title) - set(optional):
                raise ValueError("the report path supplies Design and Entry")
            header = {"Design": design.stem, "Entry": f"{report_kind}-{number}"}
            header.update((key, scalar(title[key])) for key in optional if key in title)
            text = "# Check's Report\n\n" + fields(header) + "\n\n" + text
        if kind == "plan":
            status = dict(evidence.opening_fields(evidence.header_text(text))).get("Status")
            if "Design Plan Steps" in parts:
                blocked = evidence.held_back(design, "drafting-finished")
                if blocked:
                    raise ValueError(blocked[0])
            if set(parts) == {"Status"}:
                from . import _dependencies
                outcome = parts.pop("Status")
                if not (outcome == "complete" and status == "applying" or
                        outcome == "abandoned" and status in ("not-started", "in-progress", "approved", "applying")):
                    raise ValueError("invalid terminal transition")
                text = _dependencies.with_status(text, outcome)
            elif status not in ("in-progress", "not-started") and not (
                    status in ("approved", "applying") and set(parts) == {"Steering Decisions"}):
                raise ValueError("the plan is frozen")
        if kind == "plan" and evidence.directed_at(design):
            raise ValueError("the plan is frozen")
        identity = kind == "plan" and "Name Bindings" in parts
        if identity:
            text = bind_names(design, evidence.expanded(text), parts["Name Bindings"])
        if kind == "report":
            # Research is identified by the reading and assessments. Read those
            # before deciding which request fields belong in the search records.
            source = evidence.effective_text(design)
            entries = evidence.log_entries(source)
            parts = dict(sorted(parts.items(), key=lambda pair: pair[0] == "Searches"))
        for title, content in parts.items():
            if identity and title == "Name Bindings":
                continue
            if kind == "plan":
                text = plan_unit(text, title, content)
            elif kind == "report":
                text = report_unit(design, target, text, title, content, source, entries)
            else:
                text = replace_unit(text, title, body(content))
        if kind == "plan" and parts.keys() - {"Steering Decisions"}:
            revised = evidence.expanded(text)
            problems = evidence.reference_problems(revised, evidence.read_plan(revised))
            if problems:
                raise ValueError(str(problems[0]))
        rendered = _publication.original_lines(raw.decode("utf-8"), text)
        if creating:
            _publication.publish(design, target, None, rendered, [(design, original)])
        elif rendered != raw:
            backup = evidence.design_folder(design) / "backups" / (target.name + "." + key)
            if not backup.exists():
                _publication.publish(design, backup, None, raw, [(target, raw)])
            if identity and evidence.record_of(raw.decode("utf-8").replace("\r\n", "\n")):
                from . import _with_entry
                _with_entry.write_research(design, raw.decode("utf-8"), text, inputs=[(backup, raw)])
                return 0
            _publication.publish(design, target, raw, rendered, [(design, original), (backup, raw)])
        print(target, _report_inputs.report_revision(target, rendered, original.decode("utf-8"))
              if kind == "report" else sha256(rendered).hexdigest())
        return 0
    except (ValueError, KeyError, OSError, TypeError) as error:
        print("Cannot prepare revision:", error)
        return 1


def show_revision(value):
    return revision(value, write=False)


def write_revision(value):
    return revision(value, write=True)

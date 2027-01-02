"""Step form for design documents."""

import constructs
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _part_span as design_part_span
from . import _sections as design_sections
from . import _values_of as design_values_of
from . import _vocabulary as design_vocabulary
import record_types
import spec_text
import collections
import layout
import re
import reading


# @canon-spec specs/methodology/working-files/design-goal.md § Design Goal
def check_goals(body):
    """-> problems with a Design Goals section: `Not yet stated.`, or a Records field and each record its type's
    fields in order, its Name a slug, no two sharing a Name."""
    if body.strip() == design_vocabulary.NOT_YET_STATED:
        return []
    items = design_field_of.records_read(body)
    if items is None:
        return ["Design Goals has no Records field"]
    if not items:
        return ["Design Goals holds no record"]
    fields, declared = design_forms.goal_type()
    if not fields:
        return [p for _, p in declared] or ["the Design Goal type declares no fields"]
    problems, seen = [], set()
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        if keys != list(fields):
            problems.append(constructs.block_refusal("a design goal", keys, fields, fields))
            continue
        name = str(record_types.value_of(it["fields"][0])).strip()
        # a Name in kebab-case, as a design document's Name is
        if design_sections.kebab(name) != name:
            problems.append("a design goal's Name is not in kebab-case: " + name)
        if name in seen:
            problems.append("two design goals share the Name " + name)
        seen.add(name)
    return problems


def names_of(field):
    """-> the Names a field naming parts of the design holds, a list, one Name to an item, or `none`; None where it
    holds text on its key's line other than `none`, or nothing, so it is no such list."""
    if field["items"] is None:
        return [] if field["value"].strip().strip("`") == "none" else None
    if field["value"] or any(it["fields"] is not None for it in field["items"]):
        return None
    return [it["text"].strip().strip("`").strip() for it in field["items"]]


def typed(it, fields, required):
    """Whether a record holds its type's fields in their order, each it requires among them."""
    keys = [f["key"] for f in record_types.record_fields(it)]
    return [k for k in fields if k in keys] == keys and set(required) <= set(keys)


def read_steps(text):
    """-> the design's steps as its Design Plan Steps section holds them, read through the one reader, each {"name",
    "fields" {key: field}, "line", "lines", "item", "objectives", "drafts"}, its lines 0-based in the design's text and its
    Objectives' lines apart, each Objective {"name", "fields", "line", "lines", "state", "item"}, its lines any block
    nested beneath its State among them, as a construct nests within a field, which objective_constructs
    reports, and "state" the State's line followed by that block's, and "drafts" the records its Drafts field holds,
    each as step_drafts gives it; or None where the section holds no Records field."""
    lines = text.split("\n")
    twos = design_part_span.level_two(text)
    start = next((n for title, n in twos if title == "Design Plan Steps"), None)
    if start is None:
        return None
    end = next((n for _, n in twos if n > start), len(lines))
    at = start + 1
    items = design_field_of.records_read("\n".join(lines[at:end]))
    if items is None:
        return None
    steps = []
    for it in items:
        values = design_values_of.values_of(it)
        objectives = []
        for ob in (values["Objectives"]["items"] if "Objectives" in values else None) or []:
            state = next((f for f in ob["fields"] or [] if f["key"] == "State"), None)
            own = [at + n for n in ob["lines"]]
            under = [at + n for n in state["nested"]["lines"]] if state is not None and state["nested"] else []
            objectives.append({"name": str(record_types.value_of(ob["fields"][0])).strip() if ob["fields"] else None,
                               "fields": design_values_of.values_of(ob), "line": at + ob["line"], "lines": own, "item": ob,
                               "state": [at + state["line"]] + under if state is not None else own})
        held = {n for ob in objectives for n in ob["lines"]}
        steps.append({"name": str(record_types.value_of(it["fields"][0])).strip() if it["fields"] else "",
                      "fields": values, "line": at + it["line"], "item": it, "objectives": objectives,
                      "lines": [at + n for n in it["lines"] if at + n not in held],
                      "drafts": step_drafts(values, at)})
    return steps


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def step_drafts(values, at):
    """-> each record a step's Drafts field holds, read through the one reader, {"place", "path", "lineage", "selector",
    "operation", "info", "text", "line", "lines", "place_line"}: its Place's one Spec of Record address, the file it names, the
    section's lineage, or None where it names a file, and the keyed item's selector, or None where it names none; its
    Operation, or None; its Snippet's fenced block as record_types._read_fenced gives it, "info" and "text" None
    where it holds none; its lines, the Snippet's fence line "line" among them, and its Place's, 0-based in the
    design's text."""
    out = []
    for it in (values["Drafts"]["items"] if "Drafts" in values else None) or []:
        fv = design_values_of.values_of(it) if it["fields"] else {}
        cited = str(record_types.value_of(fv["Place"])).strip().strip("`").strip() if "Place" in fv else ""
        path, lineage, selector = spec_text.parse_citation(cited, None)
        blocks = (fv["Snippet"]["blocks"] if "Snippet" in fv else None) or []
        b = blocks[0] if blocks else None
        operation = record_types.value_of(fv["Operation"]) if "Operation" in fv else None
        out.append({"place": cited, "path": (path or "").strip().lstrip("/"), "lineage": lineage or None,
                    "selector": selector, "operation": operation,
                    "info": b["info"] if b else None, "text": b["text"] if b else None,
                    "line": at + (b["line"] if b else it["line"]), "lines": [at + n for n in b["lines"]] if b else [],
                    "place_line": at + (fv["Place"]["line"] if "Place" in fv else it["line"])})
    return out


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective
def objective_constructs(objective, text):
    """-> the 1-based lines of the design opening each construct or table a step Objective holds, which it holds none
    of: a **Construct:** field, or a table's first line."""
    lines = reading.lines(text)
    own = sorted(set(objective["lines"]) | set(objective["state"]))
    table = lambda n: lines[n].kind == reading.TABLE
    key = lambda n: None if lines[n].fenced else record_types.opens_key(lines[n].text)
    return [n + 1 for k, n in enumerate(own)
            if (key(n) and key(n)["key"] == "Construct") or (table(n) and (k == 0 or not table(own[k - 1])))]


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def check_steps(body, text=None):
    """-> problems with a Design Plan Steps section: `Not yet drafted.`, or a Records field and each record its type's
    fields in order, each it requires among them, Objectives a list of Step Objective records and the last field, its
    Drafts, where they stand, a list of Design Plan Step Draft records, each Place one Spec of Record address used once among its
    step's and each Snippet one fenced block beneath its key, Depends On Steps `none` or a list of Names, its Name a slug, no two
    sharing a Name, each Objective its type's fields in order, its Goals and its Upholds Frame Outcomes each a list of
    Names, its Name a slug, and no construct and no table in it; and each step a step refers to one the section holds.
    check_form holds the Names to the parts the design holds, and a Draft's constructs to their forms."""
    if body.strip() == design_vocabulary.NOT_YET_DRAFTED:
        return []
    steps = read_steps(text) if text is not None else None
    if steps is None:
        items = design_field_of.records_read(body)
        if items is None:
            return ["Design Plan Steps has no Records field"]
        steps = [{"name": "", "fields": design_values_of.values_of(it), "item": it, "objectives": []} for it in items]
    if not steps:
        return ["Design Plan Steps holds no record"]
    fields, required, declared = design_forms.plan_type("Design Plan Steps")
    if not fields:
        return [p for _, p in declared] or ["the Design Plan Step type declares no fields"]
    ob_fields, ob_required, ob_declared = design_forms.plan_type("Step Objectives")
    problems, seen = [], set()
    for step in steps:
        it = step["item"]
        keys = [f["key"] for f in record_types.record_fields(it)]
        if not typed(it, fields, required):
            problems.append(constructs.block_refusal("a design plan step", keys, fields, required))
            continue
        name = step["name"]
        # a Name in kebab-case, as a design document's Name is
        if design_sections.kebab(name) != name:
            problems.append("a design plan step's Name is not in kebab-case: " + name)
        if name in seen:
            problems.append("two design plan steps share the Name " + name)
        seen.add(name)
        # the last field, Objectives, a list: its key on a line of its own and its items beneath
        last = it["fields"][-1]
        if last["inline"] or not last["items"]:
            problems.append("design plan step %s's %s is not a list" % (name, fields[-1]))
        if "Drafts" in step["fields"]:
            problems += draft_record_problems(name, step["fields"]["Drafts"])
        if "Depends On Steps" in step["fields"] and names_of(step["fields"]["Depends On Steps"]) is None:
            problems.append("design plan step %s's Depends On Steps is neither none nor a list of steps' Names, one to an item" % name)
        if text is None:
            continue
        if not ob_fields:
            problems += [p for _, p in ob_declared] or ["the Step Objective type declares no fields"]
            break
        plain = [ob for ob in step["objectives"] if ob["item"]["fields"] is None]
        if plain:
            problems.append("design plan step %s's Objectives hold %d item%s that %s no Step Objective record"
                            % (name, len(plain), "" if len(plain) == 1 else "s", "is" if len(plain) == 1 else "are"))
        for ob in step["objectives"]:
            label = "design plan step %s's Objective %s" % (name, ob["name"] or "at line %d" % (ob["line"] + 1))
            for line in objective_constructs(ob, text):
                problems.append("%s holds a construct or a table at line %d, where an Objective states an outcome alone" % (label, line))
            if ob["item"]["fields"] is None:
                continue
            keys = [f["key"] for f in record_types.record_fields(ob["item"])]
            if not typed(ob["item"], ob_fields, ob_required) or keys != list(ob_fields):
                problems.append(constructs.block_refusal(label, keys, ob_fields,
                                                       ob_fields))
                continue
            if design_sections.kebab(ob["name"]) != ob["name"]:
                problems.append("a step objective's Name is not in kebab-case: " + ob["name"])
            for key in ("Goals", "Upholds Frame Outcomes"):
                if not names_of(ob["fields"][key]):
                    problems.append("%s's %s is not a list of Names, one to an item" % (label, key))
    from ._review_evidence import cited_names
    for step in sorted(set(cited_names(spec_text.strip_fences(body), "Design Plan Steps")) - seen - {"\u2026"}):
        problems.append("a reference to a step the design does not hold: " + step)
    return problems


# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def draft_record_problems(name, field):
    """-> problems with a step's Drafts field: a list of Design Plan Step Draft records, each its type's fields in
    order, each it requires among them, its Place one Spec of Record address used once among its step's Drafts, and one fenced Snippet
    for each operation except removal, which omits it."""
    if field["inline"] or field["value"] or not field["items"]:
        return ["design plan step %s's Drafts is not a list of Design Plan Step Draft records" % name]
    fields, required, declared = design_forms.plan_type("Design Plan Step Drafts")
    if not fields:
        return [p for _, p in declared] or ["the Design Plan Step Draft type declares no fields"]
    out, seen = [], set()
    for it in field["items"]:
        keys = [f["key"] for f in record_types.record_fields(it)] if it["fields"] else []
        if it["fields"] is None or not typed(it, fields, required):
            out.append(constructs.block_refusal("design plan step %s's Draft" % name, keys, fields, required))
            continue
        fv = design_values_of.values_of(it)
        place = str(record_types.value_of(fv["Place"])).strip()
        span = reading.SPAN.match(place)
        if not span or span.end() != len(place) or len(span[1]) != 1 + max(
                (len(run) for run in re.findall(r"`+", span[2])), default=0):
            out.append("design plan step %s's Draft's Place is not one Spec of Record address: %s" % (name, place))
        if place in seen:
            out.append("two Drafts of design plan step %s share the Place %s" % (name, place))
        seen.add(place)
        snippet = fv.get("Snippet")
        target = reading.parse_citation(place.strip("`"))
        path = spec_text.parse_citation(place.strip("`"), None)[0] or ""
        if path.rsplit("/", 1)[-1].casefold() in {"index.md", "architecture.md"}:
            out.append("design plan step %s: list %s in What and prepare its summary during application" % (name, path))
        keyed = target is not None and target.selector is not None
        operation = record_types.value_of(fv["Operation"]) if "Operation" in fv else None
        if keyed and operation not in ("add", "replace", "remove"):
            out.append("design plan step %s's keyed Draft %s needs an Operation of add, replace or remove" % (name, place))
        if not keyed and operation is not None:
            out.append("design plan step %s's Draft %s gives an Operation for a whole place" % (name, place))
        if (snippet is None) != (operation == "remove"):
            out.append("design plan step %s's Draft %s must omit its Snippet exactly for removal" % (name, place))
        if snippet and any(not (b.get("info") or "").strip() for b in snippet["blocks"] or []):
            out.append("design plan step %s's Draft %s requires a language on its fenced block" % (name, place))
        if keyed and snippet and any(b["info"] != layout.MARKDOWN_INFO for b in snippet["blocks"] or []):
            out.append("design plan step %s's keyed Draft %s requires Markdown" % (name, place))
        if snippet is not None and (snippet["value"] or snippet["items"] is not None or len(snippet["blocks"] or []) != 1):
            out.append("design plan step %s's Draft %s holds in its Snippet other than one fenced block beneath its key"
                       % (name, place))
    return out


def binding_type():
    """The Name Binding type as its declaration gives it -> (its fields in order, those every binding holds, the kinds
    of record it binds, problems with the declaration)."""
    rows, problems = design_vocabulary.declared_type(design_vocabulary.BINDING_HOME, "Name Bindings", key="Record, Kind, From")
    kinds = next((re.findall(r'"([^"]+)"', row[4]) for row in rows if len(row) > 4 and row[0] == "Kind"), [])
    return tuple(row[0] for row in rows), tuple(row[0] for row in rows if len(row) > 2 and row[2] == "true"), kinds, problems


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding
def name_history(text, plan):
    """Read each record's succession of names. Check ownership at every change of name."""
    history = collections.defaultdict(list)
    problems = []
    events = design_field_of.records(design_part_span.section(text, "Name Bindings"))
    if events is None and design_part_span.section(text, "Name Bindings") is not None:
        problems.append("Name Bindings needs a Records field")
    declared, required, kinds, _ = binding_type() if events else ((), (), (), [])
    for row in events or []:
        event = dict(row)
        kind, record = (event.get(k, "") for k in ("Kind", "Record"))
        version = design_vocabulary.parse_version(event.get("From"))
        name = event.get("Name")
        fields = [k for k in declared if k in required or k in event]
        if ([k for k, _ in row] != fields or not version or kind not in kinds
                or not record or design_sections.kebab(record) != record
                or name is not None and (not name or design_sections.kebab(name) != name)):
            problems.append("malformed Name Binding of " + record)
            continue
        history[version[0], kind, record].append((version, name))
    entries = design_over_applied.log_entries(text)
    current = design_vocabulary.design_version(entries, design_vocabulary.steer_changes(text))
    plan["major"] = current[0]
    owners = collections.defaultdict(dict)
    for (major, kind, record), events in history.items():
        events.sort(key=lambda event: event[0])
        for i, (since, name) in enumerate(events):
            if since > current or i and (events[i-1][0] == since or events[i-1][1] is None):
                problems.append("conflicting, future or post-retirement binding for " + record)
            if name is None:
                if not i:
                    problems.append("no original spelling for " + record)
                continue
            end = events[i+1][0] if i + 1 < len(events) else (major + 1, 0, 0)
            intervals = owners[major, kind].setdefault(name, [])
            if any(start < end and since < stop for start, stop in intervals):
                problems.append("overlapping ownership of %s name %s" % (kind, name))
            intervals.append((since, end))
        if major == current[0]:
            active = events[-1][1]
            if active and active not in plan[kind + "s"]:
                problems.append("the current %s name %s is absent from the design" % (kind, active))
    for (major, kind), names in owners.items():
        if major == current[0]:
            for name, intervals in names.items():
                if name in plan[kind + "s"] and not any(start <= current < end for start, end in intervals):
                    problems.append("reused %s name %s needs its own binding" % (kind, name))
    return history, problems


def resolve_report_name(plan, kind, name, version):
    """Return (stable identity, current spelling or None if retired), or None for an unresolved reference."""
    history = plan["name_history"]
    candidates = []
    known = False
    for (major, record_kind, record), events in history.items():
        if record_kind != kind or version and major != version[0]:
            continue
        known |= any(spelling == name for _, spelling in events)
        at_read = [spelling for start, spelling in events if version and start <= version]
        if at_read and at_read[-1] == name:
            candidates.append((record, events[-1][1]))
    if known:
        return candidates[0] if len(candidates) == 1 else None
    if version and version[0] != plan["major"]:
        return None
    return (name, name) if name in plan[kind + "s"] else None

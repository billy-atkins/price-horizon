"""Decision support for an active design, independent of settlement and approval."""

import json
from pathlib import Path

import design_evidence as evidence
import reading
import record_types

from . import _revisions


def places_of(text, *, steps=None):
    if steps is None:
        steps = evidence.read_steps(text) or []
    for step in steps:
        if "What" in step["fields"]:
            value = str(record_types.value_of(step["fields"]["What"]))
            paths = evidence.what_paths(value)
            yield from ((p, None, None) for p in paths if p.endswith("/"))
            yield from (p for p in evidence.named_places(value) if p[0] + "/" not in paths and not p[0].endswith("/"))


def overlaps(a, b):
    if a[0].endswith("/") or b[0].endswith("/"):
        return a[0] == "./" or b[0] == "./" or (b[0].endswith("/") and a[0].startswith(b[0])) or (a[0].endswith("/") and b[0].startswith(a[0]))
    return evidence.covers(a, b) or evidence.covers(b, a)


def history(design, entries, problems):
    """Read every report in this major, including separately settled judgments and superseded phases."""
    kinds = evidence.log_type()[2]
    seen = set()
    for kind, n, fields in entries[evidence.major_start(entries):]:
        keys = [fields["Entry"]] if kind in kinds and evidence.report_fields(kinds[kind]) else []
        keys.extend(v.strip() for v in fields.get("Settled Judgments", "").split(";") if v.strip() not in ("none", ""))
        for key in keys:
            if key in seen:
                continue
            seen.add(key)
            label, _, count = key.rpartition("-")
            if not count.isdecimal() or label not in kinds:
                problems.append("unresolved report " + key)
                continue
            path = evidence.report_file(design, label, int(count))
            if path.resolve() != path.absolute() or not path.is_file():
                problems.append("missing report " + key)
                continue
            rep = evidence.read_report(path.read_text(encoding="utf-8"))
            if rep["problems"] or not rep["in_form"]:
                problems.append("unreadable records in " + key)
            yield path.relative_to(Path.cwd()).as_posix(), rep, fields


def candidates(reports, focus):
    matches = []
    for source, rep, fields in reports:
        for cause in rep["records"]["Causes"]:
            for i, change in enumerate(cause.get("Proposed Change") or [], 1):
                if isinstance(change, dict):
                    for place in evidence.change_places(change):
                        if overlaps(place, focus):
                            matches.append([source, "Cause", cause.get("Cause"), i, evidence.cite(place)])
        for s in rep["settlements"]:
            for place in evidence.change_places(s):
                if overlaps(place, focus):
                    matches.append([source, "Settlement", s.get("Settlement") or s.get("Finding"), evidence.cite(place)])
    return matches


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown
def show_decision_evidence(value):
    try:
        if len(value) not in (1, 2):
            raise ValueError("expected DESIGN and optionally one PLACE")
        design = _revisions.design_at(value[0])
        text = design.read_text(encoding="utf-8")
        entries = evidence.log_entries(text)
        issues = []
        reports = list(history(design, entries, issues))
        if len(value) == 2:
            place = evidence.place_of(reading.code_span(value[1].strip(reading.SECTION + " ").strip(chr(96))))
            if not place:
                raise ValueError("expected the finding's place")
            result = {"place": evidence.cite(place), "candidates": candidates(reports, place)}
        else:
            fields = evidence.opening_fields(evidence.header_text(text))
            steps = evidence.read_steps(text) or []
            lines = text.split("\n")
            objectives = {}
            for step in steps:
                items = []
                for objective in step["objectives"]:
                    state = None
                    if "State" in objective["fields"]:
                        first, *rest = objective["state"]
                        state = lines[first].partition("**State:**")[2].strip()
                        if rest:
                            state = "\n".join([state, *(lines[n] for n in rest)]).strip()
                    else:
                        issues.append("missing State in " + str(objective["name"]))
                    items.append({"name": objective["name"], "state": state})
                objectives[step["name"]] = items
            # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
            # without a last commit, the changes are told from the copy
            earlier = evidence.before(evidence.repo_root(), design.resolve())
            changes = earlier.changes() if earlier else None
            if changes is None:
                issues.append("nothing kept the files before the design's changes, neither a last commit nor a copy")
            result = {"design": design.stem, "status": dict(fields).get("Status"), "version": dict(fields).get("Version"),
                      "validation": evidence.validation(text, fields)[0],
                      "history": [fields for _, _, fields in entries[evidence.major_start(entries):]],
                      "unresolved": evidence.section(text, evidence.OBSERVATIONS),
                      "exclusions": evidence.section(text, "Out of Scope"),
                      "targets": [evidence.cite(p) for p in places_of(text, steps=steps)],
                      "changes": changes, "goals": evidence.section(text, "Design Goals"),
                      "reasons": [str(record_types.value_of(s["fields"]["Why"])) for s in steps if "Why" in s["fields"]],
                      "objectives": objectives,
                      "reports": []}
            for source, rep, fields in reports:
                records = rep["records"]
                result["reports"].append({"source": source, "version": fields.get("Design Version"),
                                          "entry": fields.get("Entry"), "title": rep["title"],
                                          "comparisons": records.get("Change Comparisons"),
                                          "findings": records.get("Findings"), "changes": records.get("Causes"),
                                          "settlements": rep["settlements"], "checks": records.get("Builder Checks"),
                                          "delivery": records.get("Delivery Records")})
        result["unavailable"] = issues
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return int(bool(issues))
    except (ValueError, KeyError, OSError, TypeError) as error:
        print("Cannot read decision evidence:", error)
        return 1

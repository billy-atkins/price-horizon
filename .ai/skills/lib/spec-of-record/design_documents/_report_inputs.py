"""Report facts from a single reading. A selection never speaks for its author."""

from hashlib import sha256
import json
import record_types
import search
from pathlib import Path

import design_evidence as evidence
from . import _actions
from . import _settlement
from . import _verification


def report_revision(path, data, design_text):
    """Even an empty target belongs to one assignment and design reading."""
    digest = sha256(data)
    for part in (path.resolve().as_posix(), design_text.replace("\r\n", "\n")):
        digest.update(sha256(part.encode("utf-8")).digest())
    return digest.hexdigest()


def open_review(entries):
    for kind, _, fields in reversed(entries):
        if kind in (*evidence.REVIEWS, "review-stopped"):
            break
        if kind == "review-started":
            return evidence.activity_data(fields)["subject"], fields["Design Version"]
    return None, None


def version_of(text, entries, entry, report):
    saved = next((record_types.value_of(field) for field in report["blocks"].get("Reading", [])
                  if field["key"] == "Design Version"), None)
    subject, version = open_review(entries)
    if saved:
        return saved
    current = dict(evidence.opening_fields(evidence.header_text(text))).get("Version", "0.1.0")
    if subject == entry and current != version:
        raise ValueError("the assigned design version is no longer current")
    return current


def selected(design, path, text, entries):
    found = _actions.report_of(str(path))
    if not found or found[0] != design.resolve() or evidence.report_file(*found).resolve() != path.resolve():
        raise ValueError("expected this design's exact report path")
    _, kind, n = found
    if n < 1 or any(k == kind and at == n for k, at, _ in entries):
        raise ValueError("expected an unlogged report")
    data = path.read_bytes() if path.exists() else b""
    rep = evidence.read_report(data.decode("utf-8").replace("\r\n", "\n"))
    cold = kind in (*evidence.REVIEWS, evidence.JUDGMENT) and evidence.HAND_BACK not in dict(rep["parts"])
    inputs = {"Design": design.stem, "Entry": f"{kind}-{n}",
              "Design Version": version_of(text, entries, f"{kind}-{n}", rep),
              "revision": report_revision(path, data, text)}
    if cold:
        return inputs
    ctx = _settlement.report_context(evidence.repo_root(), design, text, kind, n, entries)
    inputs["Earlier Reports"] = [evidence.cite((p, None, None)) for p, _ in ctx["record"]]
    if kind == evidence.JUDGMENT and evidence.research_report(rep):
        subject, _ = open_review(entries)
        if subject:
            label, _, number = subject.rpartition("-")
            current = evidence.report_file(design, label, int(number))
            if current.is_file() and evidence.HAND_BACK in dict(evidence.read_report(current.read_text(encoding="utf-8"))["parts"]):
                inputs["Earlier Reports"].append(evidence.cite((current.relative_to(evidence.repo_root()).as_posix(), None, None)))
    if kind == "self-review":
        required = _verification.current_trace_requirements(rep, ctx)
        inputs["selection"] = ("partial" if ctx["applied"] and not ctx["trace_baseline"]
                               or ctx["proving"] and not _verification.own_reads(rep)
                               else "complete" if required else "empty")
        traces = []
        for places, name, paths in required:
            place = evidence.cite(places[-1])
            row = {"Mechanism": place, "Construct": name}
            if ctx["trace_outcome"]:
                row["Outcome"] = None
            if ctx["applied"]:
                row["Paths"] = [{"Path": p, "Result": None} for p in paths]
            traces.append(row)
        inputs["Traces"] = traces
        changes = ctx["changes"] if ctx["applied"] else {}
        sources = {}
        for source in changes:
            file = Path(ctx["root"]) / source
            sources[str(source)] = sha256(file.read_bytes()).hexdigest() if file.is_file() else None
        inputs["reading"] = sha256(json.dumps([text, traces, changes, sources, ctx["trace_baseline"]],
                                                  sort_keys=True, default=lambda x: sorted(x)).encode()).hexdigest()
    return inputs


# @canon-spec: specs/methodology/working-files/checks-report/trace.md § Trace
def show_report_inputs(value):
    path = Path(value)
    found = _actions.report_of(value)
    if not found or found[0].parent != Path(evidence.PLANS).resolve():
        print("Expected a report of this skill")
        return 2
    design = found[0]
    try:
        text = design.read_text(encoding="utf-8")
        result = selected(design, path, text, evidence.log_entries(text))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return int(result.get("selection") == "partial")
    except (ValueError, OSError, KeyError) as error:
        print("Cannot establish the reading:", error)
        return 1


def trace_rows(selection, answers):
    """The author supplies a separate answer under the current reading for every selected path."""
    if selection.get("selection") != "complete" or answers.get("reading") != selection["reading"]:
        raise ValueError("refresh the selection and judge the current reading")
    given = answers["answers"]
    if not isinstance(given, list) or len(given) != len(selection["Traces"]):
        raise ValueError("expected one answer per trace")
    rows = []
    for i, (row, answer) in enumerate(zip(selection["Traces"], given), 1):
        record = {"Trace": "trace-" + str(i), "Mechanism": row["Mechanism"]}
        if "Outcome" in row:
            if not isinstance(answer, str) or not answer.strip():
                raise ValueError("missing outcome")
            record["Outcome"] = answer
        elif "Paths" in row:
            if not isinstance(answer, dict) or set(answer) != {p["Path"] for p in row["Paths"]}:
                raise ValueError("answer each path exactly once")
            if any(not isinstance(item, str) or not item.strip() for item in answer.values()):
                raise ValueError("missing path result")
            record["Paths"] = [{"Path": p["Path"], "Result": answer[p["Path"]]} for p in row["Paths"]]
        rows.append(record)
    return rows


# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search
def searches(rows, text, *, research, folder):
    """Collect the search's exact request and returned places before writing any report text."""
    output = []
    root = evidence.repo_root()
    kept = [] if evidence.is_applying(text) else evidence.kept_changes(root, text)
    keys = ("Search", "For", "Navigation", "Goals", "Kind", "Query",
            "Exact", "Target", "Commit", "Narrowed To", "Requested Window")
    for row in rows:
        if not isinstance(row, dict) or set(row).difference(keys):
            raise ValueError("supply search requests and purpose only")
        if not all(row.get(k) for k in ("Search", "For", "Goals", "Kind", "Query")):
            raise ValueError("incomplete search request")
        requested = {k: "\n".join(v) if isinstance(v, list) else v for k, v in row.items()}
        ctx = {"root": root, "kept": kept, "complete": True, "capture": []}
        places, _, error, _ = evidence.run_search(requested, ctx)
        if error or places is None or not ctx["capture"]:
            raise ValueError(error or "search did not return")
        result = ctx["capture"][0]
        if not result.snapshot:
            raise ValueError("search lacks its snapshot")
        item = {k: row[k] for k in keys if k in row}
        # Keep the exact request for the run. The report omits explicit false
        # defaults and only research records the window in addition to its result.
        for name in ("Navigation", "Exact"):
            if item.get(name) == "false":
                del item[name]
        if not research:
            item.pop("Requested Window", None)
        if row["Kind"] == "meaning":
            item["Ranking Part"] = result.ranking_part()
        item["Snapshot"] = result.snapshot
        item["Places"] = [evidence.cite(p) for p in places] or "none"
        path = folder / (result.key() + ".md")
        if path.resolve() != path.absolute():
            raise ValueError("indirect search destination")
        try:
            result.write(path)
        except search.CannotSearch as error:
            raise ValueError(str(error)) from error
        output.append(item)
    return output

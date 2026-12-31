"""Verification for design documents."""

import design_evidence
import constructs
import record_types
import spec_text
import collections
import json
import re

RoundJudgments = collections.namedtuple("RoundJudgments", "reports settlements problems")


def recorded_judgments(entry):
    """The keys recorded on one review entry, empty also for an entry in the earlier form."""
    value = entry.get(design_evidence.SETTLED_JUDGMENTS, "none")
    return [] if value == "none" else [key.strip() for key in value.split(";")]
JUDGMENT_KEY = re.compile(design_evidence.JUDGMENT + r"-[1-9][0-9]*")


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
def judgment_key_problems(keys):
    """Validate canonical positive judgment numbers without converting unbounded input to integers."""
    problems, seen, previous = [], set(), ""
    for key in keys:
        if not JUDGMENT_KEY.fullmatch(key) or key in seen:
            problems.append(f"invalid or repeated judgment reference: {key!r}")
            continue
        if (len(key), key) < (len(previous), previous):
            problems.append(f"judgment reference {key} follows {previous} out of numeric order")
        seen.add(key)
        previous = key
    return problems


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: recorded-judgments-name-eligible-reports]
def round_judgments(design, entries, recorded=None):
    """Select once at settlement; on recheck resolve only the round's recorded keys. Keep the exact report
    bytes whose Settlements were read so the stamp and the log writer can use the same evidence."""
    used = {f"{design_evidence.JUDGMENT}-{n}" for kind, n, _ in entries if kind == design_evidence.JUDGMENT}
    used.update(key for kind, _, fields in entries if kind in design_evidence.REVIEWS for key in recorded_judgments(fields))
    folder = design_evidence.report_file(design, design_evidence.JUDGMENT, 1).parent
    if recorded is None:
        keys = {f"{design_evidence.JUDGMENT}-{p.stem}" for p in folder.glob("*.md") if re.fullmatch(r"[1-9][0-9]*", p.stem)}
        keys = sorted(keys - used, key=lambda k: (len(k), k))
    else:
        keys = recorded_judgments(recorded)
    reports, settlements = {}, []
    problems = judgment_key_problems(keys) if recorded is not None else []
    for key in dict.fromkeys(keys):
        if not JUDGMENT_KEY.fullmatch(key):
            continue
        if key in used:
            problems.append(f"already settled judgment reference: {key}")
            continue
        path = folder / (key[len(design_evidence.JUDGMENT) + 1:] + ".md")
        try:
            data = path.read_bytes()
            rep = design_evidence.read_report(data.decode("utf-8"))
        except (OSError, UnicodeError) as exc:
            problems.append(f"cannot read judgment reference {key}: {exc}")
            continue
        if design_evidence.research_report(rep):
            if recorded is not None:
                problems.append(f"judgment reference {key} names research settled on its own")
            continue
        title = rep["title"]
        if title.get("Design", ("",))[0] != design.stem or title.get("Entry", ("",))[0] != key:
            problems.append(f"judgment reference {key} does not identify this design and judgment")
            continue
        reports[path] = data
        settlements.extend(rep["settlements"])
    return RoundJudgments(reports, settlements, problems)


def constructs_in(path, text, lines1=None):
    """-> [(place, construct, its paths)] for each Decision Table and State Machine a file states, or, given 1-based
    lines, each standing in a section those lines change."""
    secs, out = spec_text.sections(text), []
    for _, name, fields, tables, lineage in constructs.declarations(spec_text.strip_fences(text), secs):
        if name not in design_evidence.TRACED_CONSTRUCTS or lineage not in secs:
            continue
        h, end = secs[lineage]
        if lines1 is None or any(h <= n - 1 < end for n in lines1):
            paths = constructs.paths(name, fields, tables)
            if name == "Decision Table" and paths:
                # Collect can give several actions the same condition cells. A judgment
                # of one such row must never stand for a different action.
                counts = collections.Counter(map(path_name, paths))
                paths = [", ".join(cells) if counts[path_name(key)] > 1 else key
                         for key, (_, cells) in zip(paths, tables[0]["rows"], strict=True)]
            out.append(((path, lineage, None), name, paths))
    return out


def traced_constructs(ctx, reads=None):
    """-> [(the places naming it, construct, its paths)] for each Decision Table and State Machine a self-review's phase
    records a Trace of, as the canon has the design script check them: before the apply, each
    standing in a section a step's What names, in the files as they stand, its Trace holding the mechanism test's
    Outcome and no paths; over applied work, each a section the diff changed holds, its paths traced; for a self-review
    proving the fixes, given its Reads, only those its Reads cover, its Reads holding the reach of those fixes."""
    text_of = spec_text.spec_texts(ctx["root"])
    if ctx["applied"]:
        found = [([place], name, paths) for path, lines in sorted(ctx["changes"].items()) if path in text_of
                 for place, name, paths in constructs_in(path, text_of[path], lines)]
        return [f for f in found if reads is None or design_evidence.covered(reads, f[0][0])]
    out, seen = [], set()
    for step in design_evidence.read_plan(design_evidence.review_text(ctx["design_text"]))["steps"]:
        if "What" not in step["fields"]:
            continue
        for path, lineage, _ in design_evidence.named_places(str(record_types.value_of(step["fields"]["What"]))):
            if path not in text_of:
                continue
            for place, name, _ in constructs_in(path, text_of[path]):
                if design_evidence.place_key(place) not in seen and (lineage is None or place[1] == lineage
                                                     or place[1].startswith(lineage + " § ")):
                    seen.add(design_evidence.place_key(place))
                    out.append(([place], name, []))
    return out


def path_name(text):
    return re.sub(r"\s*,\s*", ", ", re.sub(r"\s+", " ", text.replace("`", ""))).strip()
TRACE_HEADER = "Trace obligations: "


def trace_output(ctx, selected):
    """The first line of this self-review's Script Output, covered by its stamp."""
    required = [{"place": design_evidence.cite(places[-1])[1:-1], "kind": kind, "paths": paths}
                for places, kind, paths in selected]
    evidence = {"review": ctx["entry"], "basis": "applied" if ctx["applied"] else "before apply", "required": required}
    if ctx["applied"] and not ctx["trace_baseline"]:
        evidence["complete"] = False
    return TRACE_HEADER + json.dumps(evidence, ensure_ascii=False) + "\n"


def earlier_trace_requirements(rep, ctx):
    """-> [([place], construct, [])]: each mechanism a construct-choice Builder Check over applied work establishes, by the
    Construct it names at each section it names. One naming none, or logged before the field, establishes nothing."""
    if not ctx["applied"]:
        return []
    selected = {}
    for check in rep["records"]["Builder Checks"]:
        if check.get("Kind") != design_evidence.CONSTRUCT_CHOICE:
            continue
        raw = str(check.get("Places Checked", "")).splitlines()
        places = [design_evidence.place_of(line) for line in raw]
        if not places or any(not p or not p[1] or p[2] for p in places) or len(set(places)) != len(places):
            continue
        kind = check.get(design_evidence.CONSTRUCT)
        if kind not in design_evidence.TRACED_CONSTRUCTS:
            continue
        for place in places:
            if not ctx.get("proving") or design_evidence.covered(own_reads(rep), place):
                selected[place] = ([place], kind, [])
    return list(selected.values())


def current_trace_requirements(rep, ctx):
    if not ctx["applied"] or ctx["trace_baseline"]:
        return traced_constructs(ctx, own_reads(rep) if ctx.get("proving") else None)
    # Without a diff, the steps' What identifies files but cannot identify changed sections.
    # A contemporaneous construct choice can identify them. Read their current paths.
    texts = spec_text.spec_texts(ctx["root"])
    scope = design_evidence.declared_design_changes(ctx["design_text"])
    required = []
    for places, kind, _ in earlier_trace_requirements(rep, ctx):
        place = places[0]
        if not any(path == "." or place[0] == path or place[0].startswith(path + "/") for path in scope):
            continue
        paths = next((paths for found, name, paths in constructs_in(place[0], texts.get(place[0], ""))
                      if found == place and name == kind), [])
        required.append((places, kind, paths))
    return required


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
def recorded_trace_requirements(rep, ctx):
    """Read only the leading record in this report's own output, never a quoted command transcript."""
    lines = rep["lines"]
    header = next((n for name, n in rep["parts"] if name == "Script Output"), None)
    pos = header + 1 if header is not None else len(lines)
    while pos < len(lines) and not lines[pos].strip():
        pos += 1
    if (pos + 1 >= len(lines) or not re.fullmatch(r"`{3,}text", lines[pos])
            or not lines[pos + 1].startswith(TRACE_HEADER.rstrip())):
        return earlier_trace_requirements(rep, ctx), []
    problem = (ctx["rule"]("Traces"), "invalid review-time trace obligations in Script Output")
    try:
        data = json.loads(lines[pos + 1][len(TRACE_HEADER):])
    except (ValueError, RecursionError):
        return [], [problem]
    basis = "applied" if ctx["applied"] else "before apply"
    if (not isinstance(data, dict) or data.get("review") != ctx["entry"] or data.get("basis") != basis
            or not isinstance(data.get("complete", True), bool) or not isinstance(data.get("required"), list)):
        return [], [problem]
    selected, errors = [], []
    for item in data["required"]:
        if not isinstance(item, dict):
            errors.append(problem)
            continue
        raw, kind, paths = item.get("place"), item.get("kind"), item.get("paths")
        place = design_evidence.place_of("`" + raw + "`") if isinstance(raw, str) else None
        if (not place or not place[1] or place[2] or kind not in design_evidence.TRACED_CONSTRUCTS
                or not isinstance(paths, list) or not all(isinstance(p, str) and p.strip() for p in paths)
                or (not ctx["applied"] and paths)):
            errors.append(problem)
            continue
        selected.append(([place], kind, paths))
    return selected, errors[:1]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
def trace_problems(rep, ctx):
    """-> [(rule, message)]: a construct a self-review's phase traces with no Trace, or a Trace leaving out a path."""
    out, rule = [], ctx["rule"]
    if ctx.get("logged"):
        selected, out = recorded_trace_requirements(rep, ctx)
    elif "trace_selection" in ctx:
        selected = ctx["trace_selection"]
    else:
        selected = current_trace_requirements(rep, ctx)
    for mechanisms, name, paths in selected:
        traced = [t for t in rep["records"]["Traces"] if set(design_evidence.cited_places(t.get("Mechanism", ""))) & set(mechanisms)]
        if not traced:
            out.append((rule("Traces"), "no Trace of the %s at %s" % (name, design_evidence.cite(mechanisms[-1]))))
            continue
        done = {path_name(p.get("Path", "")) for t in traced for p in t.get("Paths") or [] if isinstance(p, dict)}
        if not ctx.get("logged"):
            for trace in traced:
                if ctx.get("trace_outcome") and not str(trace.get("Outcome") or "").strip():
                    out.append((rule("Traces"), "missing outcome for " + design_evidence.cite(mechanisms[-1])))
                for answer in trace.get("Paths") or []:
                    if isinstance(answer, dict) and not str(answer.get("Result") or "").strip():
                        out.append((rule("Traces"), "missing judgment for " + str(answer.get("Path"))))
        out += [(rule("Traces"), "the Trace of the %s at %s leaves out a path: %s" % (name, design_evidence.cite(mechanisms[-1]), p))
                for p in paths if path_name(p) not in done]
    return out


def own_reads(rep):
    """-> the places a report's own Reads hold."""
    return design_evidence.place_list(next((record_types.value_of(f) for f in rep["blocks"].get("Reading", []) if f["key"] == design_evidence.OWN_READING), ""))

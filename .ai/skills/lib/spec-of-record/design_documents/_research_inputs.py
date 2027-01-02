"""Research inputs for design documents."""

import re

import design_evidence
from . import _cold_parts_problems as design_cold_parts_problems
from . import _with_entry as design_with_entry
from pathlib import Path
import spec_text
import project_scope
import reading


def research_entry(rep):
    return rep["title"].get("Entry", ("",))[0].strip("`")


def research_request(search):
    return {k: v for k, v in search.items() if k not in ("Places", "_line", "For", "Search", "Goals")}


def research_requests(reports):
    requests = {}
    for path, rep in reports:
        for s in rep["records"]["Searches"]:
            if design_evidence.navigation(s) or design_evidence.logged_form(s):
                continue
            if design_evidence.unquoted(s.get("Kind", "")) == design_evidence.MEANING and not design_evidence.requested_window(s):
                continue
            request = research_request(s)
            requests[design_evidence.input_key(request)] = (request, s)
    return requests


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
def research_findings(design, text, root, entries, named=None):
    """Index current checks and the protected return of a review still being settled."""
    sources = {}
    kinds = design_evidence.log_type()[2]
    for i in design_evidence.of_current_major(entries):
        kind, n, _ = entries[i]
        if not design_evidence.report_fields(kinds.get(kind, ())):
            continue
        path = design_evidence.report_file(design, kind, n)
        if path.is_file():
            rel = design_evidence.rel_to(path, root)
            sources[rel] = kind, named[rel] if named is not None and rel in named else design_evidence.load_report(design, kind, n)
    kind = design_evidence.REVIEWS[int(design_evidence.over_applied(entries))]
    number = design_with_entry.next_count(text, kind)
    path = design_evidence.report_file(design, kind, number)
    if path.is_file():
        report = design_evidence.read_report(spec_text.read(path))
        version = design_evidence.report_version(report)
        if (version and version[0] == design_evidence.current_major(entries)
                and research_entry(report) == "%s-%d" % (kind, number)
                and report["title"].get("Design", ("",))[0] == design.stem
                and design_evidence.HAND_BACK in design_evidence.part_texts(report["text"]) and not design_cold_parts_problems.cold_parts_problems(report, kind)):
            sources[design_evidence.rel_to(path, root)] = kind, report
    return {(path, row["Finding"]): row
            for path, (kind, report) in sources.items()
            for row in report["records"]["Findings"] if row.get("Finding") and
            (row.get("Verdict") == "design flaw" or kind in design_evidence.REVIEWS and row.get("Verdict") in design_evidence.MARKS)}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def research_design_text(text):
    """Keep the author's decisions wherever they stand. Recording research must not change its own inputs."""
    text = design_evidence.expanded(text)
    lines = text.split("\n")
    headings = list(reading.headings(text))
    header_end = next((h.line - 1 for h in headings if h.level == 2), len(lines))
    for heading in reversed(headings):
        end = heading.subtree_ends - 1
        if tuple(heading.lineage) == (design_evidence.LOG,):
            del lines[heading.line - 1:end]
        elif tuple(heading.lineage) == ("The Design Frame", design_evidence.AREAS):
            before, after = design_evidence.beside_records(lines[heading.line:end])
            lines[heading.line:end] = [""] + before + after
    lines[:header_end] = [line for line in lines[:header_end]
                          if not line.startswith(("**Version:**", "**Validated:**", "**Status:**"))]
    return "\n".join(lines)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def research_inputs(design, text, reports, ctx):
    """One inventory and set of file bodies shared by all the questions in this reading.

    Identify a search by the request, independently of the share giving it a name.
    An additional route in a later share does not alter the original request.
    """
    import search as searching
    root, kept = ctx["root"], ctx.get("kept_paths", ())
    include = design_evidence.sweep_includes(root, text)
    files, blobs, searches = {}, {}, {}
    targets = {(design_evidence.CURRENT_FILES, None), (design_evidence.CURRENT_FIXTURES, None)}
    working = set()
    # a report being handed back owes searches that run. One taken up ran them then, and keeps what they gave
    returning = {id(s) for path, rep in reports if path == ctx.get("returning") for s in rep["records"]["Searches"]}
    for key, (request, s) in research_requests(reports).items():
        target, commit, paths = design_evidence.search_target(s)
        if target == design_evidence.WORKING_FILES_TARGET:
            working.update(paths)
        else:
            targets.add((target, commit))
        places, nothing, why, _ = design_evidence.run_search(s, ctx)
        if why or nothing or places is None:
            if id(s) in returning:
                raise ValueError("unavailable research search %s: %s: ask it so that it runs" % (s["Search"], why or nothing))
            places = design_evidence.place_list(s.get("Places", ""))
        searches[key] = {"request": request, "places": [design_evidence.cite(p) for p in places]}
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # one reading of the earlier files, whether a last commit or, in a project without one, the copy holds them
    trees, earlier = {}, design_evidence.before(root)

    def add(target, path, body):
        if body is None:
            raise ValueError("missing current input " + path)
        key = design_evidence.input_key(body)
        files.setdefault(target, {})[path] = key
        blobs[key] = body

    for target, commit in sorted(targets, key=str):
        committed = target in (design_evidence.COMMITTED_FILES, design_evidence.COMMITTED_FIXTURES)
        if commit and commit not in trees:
            trees[commit] = spec_text.CommitTree(root, commit)
        if committed and not commit and earlier is None:
            raise ValueError("no last commit and no kept copy hold the files a search of %s read" % target)
        tree = trees[commit] if commit else earlier.tree if earlier and (committed or kept) else root
        kind = spec_text.FIXTURE if target in (design_evidence.CURRENT_FIXTURES, design_evidence.COMMITTED_FIXTURES) else spec_text.OPERATIVE
        label = target + ("@" + (commit or "HEAD") if committed else "")
        files[label] = {}
        for path in searching.listed(tree, root, kind):
            if include(path):
                body = design_evidence.text_at(tree, path, ())
                # a file standing there that cannot be read as text is no input: nothing can judge it
                if body is None and (tree / path).is_file():
                    continue
                add(label, path, body)
    active = design_evidence.rel_to(design, root)

    def local_body(path, kept_paths):
        return research_design_text(text) if path == active else design_evidence.text_at(root, path, kept_paths)

    for path in sorted(working):
        if Path(path).is_absolute() or ".." in Path(path).parts or not path:
            raise ValueError("invalid working input " + path)
        add(design_evidence.WORKING_FILES_TARGET, path, local_body(path, ()))
    # Explicit supporting passages can be outside the ordinary inventory.
    known = {p for name in (design_evidence.CURRENT_FILES, design_evidence.CURRENT_FIXTURES, design_evidence.WORKING_FILES_TARGET) for p in files.get(name, {})}
    for _, rep in reports:
        for assessment in rep["records"]["Read Assessments"]:
            places = design_evidence.place_list(assessment.get("Area"))
            for verdict in design_evidence.assessment_verdicts(assessment):
                places.extend(design_evidence.place_list(verdict.get("Context")))
            for path, _, _ in places:
                if path in known or Path(path).is_absolute() or ".." in Path(path).parts:
                    continue
                body = local_body(path, kept)
                if body is not None:
                    add("support", path, body)
                    known.add(path)
    frame = design_evidence.frame_parts(text)
    perspectives = {path + ", " + key: finding for (path, key), finding in
                    research_findings(design, text, root, design_evidence.log_entries(text)).items()}
    basis = {"goals": design_evidence.section(text, "Design Goals"), "scope": frame.get("Scope"), "findings": perspectives,
             "bound": design_evidence.sweep_bound(text), "links": design_evidence.carried_forward(frame),
             "steers": design_evidence.section(text, "Steering Decisions"), "files": files, "searches": searches}
    return basis, blobs


def prior_scope(basis, other):
    """Use exactly the earlier requests. Each new search supplies its own coverage duties."""
    files = {name: basis["files"].get(name, {}) for name in other["files"]}
    for name in ("support", design_evidence.WORKING_FILES_TARGET):
        if name in files:
            files[name] = {p: files[name].get(p) for p in other["files"][name]}
    return dict(basis, files=files, searches={k: basis["searches"].get(k) for k in other["searches"]})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec: specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Search Facts
def search_facts_hold(answer, basis):
    """Verify the answer's own observations, even when the saved and current requests are identical."""
    searches = {row["Search"]: row for row in answer.rep["records"]["Searches"]}
    try:
        _, facts = design_evidence.answer_inputs(answer.verdict, searches)
    except ValueError:
        return False
    for name, operation, expected in facts:
        if not name:
            return False
        request = research_request(searches[name])
        observation = basis["searches"].get(design_evidence.input_key(request))
        if not observation or "places" not in observation:
            return False
        start = (design_evidence.requested_window(searches[name]) or (1,))[0]
        observed = design_evidence.search_fact(operation, [design_evidence.place_of(p) for p in observation["places"]], start)
        if observed is None or observed != expected:
            return False
    return True


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec: specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Search Facts
def only_route_changed(answer, before, after):
    """Prove independence of the changed routes from the text and the observations used."""
    return (dict(before, searches={}) == dict(after, searches={})
            and search_facts_hold(answer, before) and search_facts_hold(answer, after))


def changes_in_inputs(before, after, read_blob):
    """Collect the complete edits once per pair of states, including removals and new files."""
    import difflib
    changes = []
    for target in sorted(set(before["files"]) | set(after["files"])):
        a, b = before["files"].get(target, {}), after["files"].get(target, {})
        for path in sorted(set(a) | set(b)):
            if a.get(path) == b.get(path):
                continue
            old = read_blob(a[path]) if path in a else ""
            new = read_blob(b[path]) if path in b else ""
            diff = difflib.unified_diff((old or "").splitlines(), (new or "").splitlines(), path, path,
                                        n=6, lineterm="")
            changes.append({"target": target, "path": path, "before": a.get(path), "after": b.get(path),
                            "edits": list(diff), "available": old is not None and new is not None})
    for field in sorted((before.keys() | after.keys()) - {"files"}):
        if before.get(field) != after.get(field):
            changes.append({"field": field, "before": before.get(field), "after": after.get(field)})
    return changes


def refers(text, place, area):
    """Whether a file's text, at a place, refers to an area by its Spec of Record address."""
    held = design_evidence.words_at(text, place[1], place[2]) if place[0].endswith(".md") else text
    if held is None:
        return False
    named = [p if p[0] else (place[0],) + p[1:] for p in design_evidence.cited_places(held) + annotated_places(held, place[0])]
    return any(design_evidence.covers(area, p) for p in named)


def annotated_places(text, path):
    """-> each place an annotation of a code file names, which stands in no code span."""
    if path.endswith(".md"):
        return []
    matches = (CODE_ANNOTATION.match(line) for _, line in project_scope.annotation_lines(text, path))
    return [place for m in matches if m and (place := design_evidence.place_of(reading.code_span(m[2])))]


CODE_ANNOTATION = reading.ANNOTATION

def referring_places(text, path):
    """-> [(place, [each place it names])] of a file's text: each section by what stands in it before the next heading,
    an example in a fence aside, or a code file whole."""
    if not path.endswith(".md"):
        return [((path, None, None), design_evidence.cited_places(text) + annotated_places(text, path))]
    text = spec_text.strip_fences(text)
    lines = text.split("\n")
    rows = []
    for lineage, (start, end) in spec_text.sections(text).items():
        named = [p if p[0] else (path,) + p[1:] for p in design_evidence.cited_places("\n".join(lines[start:end]))]
        if named:
            rows.append(((path, lineage, None), named))
    return rows


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments
BUILDERS_CHOICE = "builder's choice"

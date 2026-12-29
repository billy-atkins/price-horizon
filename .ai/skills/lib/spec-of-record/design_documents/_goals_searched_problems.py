"""Goals searched problems for design documents."""

import design_evidence
from . import _causes as design_causes
from . import _coverage as design_coverage


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
def goals_searched_problems(root, design, design_text, entries, among=None, files=None):
    """-> [(rule, message)]: each goal of the design whose research was not searched for over the whole of the sweep's
    bound, both by terms and by meaning, naming the goal, the kind of search and the files left out.

    The Searches read are those of the research binding the design, read together, and the renewed ones the frame
    carries forward from earlier research. Each names the goals it was made for. A goal breaks the rule where no Search
    of one of the two kinds names it, or where those naming it were narrowed to paths that together leave a file of
    the bound out. A Search narrowed to no path is asked over every file. A Search of the working files, one of a
    commit by name, one of any other Kind and one logged before a Search held a Kind count for nothing.

    The bound is the one sweep_bound gives, a bound leaving the application out leaving out the files the tree places in
    the application's specs or code. The check runs no search: it reads the paths against the operative files the last
    commit holds, so a file an apply has written and not committed is not asked for. Nor is a file added after a
    Search was made, where the report saved the files it searched. A Search by terms gives every
    place, while one by meaning gives a part of a ranking, so of the latter this asks only that every file was ranked.

    among, where given, the indexes of the research entries read, else every binding research report; files, given by a
    test, the operative files asked of."""
    idx = design_evidence.research_indexes(design, entries, design_evidence.binding(entries, design)) if among is None else among
    reports = [design_evidence.load_report(design, entries[i][0], entries[i][1]) for i in idx]
    plan = design_evidence.read_plan(design_text)
    _, renewed, _ = design_coverage.admitted_research(design, design_text, plan)
    if not reports and not renewed and (not design_evidence.major_starts(entries) or not design_evidence.agreed_before(entries, len(entries))):
        return []
    asked, stood, folder = {}, {}, design_evidence.input_folder(design)
    for rep, searches in [(r, r["records"]["Searches"]) for r in reports] + [(None, [s]) for _, s in renewed]:
        state = design_evidence.recovered(folder, (design_evidence.recovered(folder, design_evidence.input_mark(rep)) or {}).get("basis")) if rep and design_evidence.input_mark(rep) else None
        for s in searches:
            kind = design_evidence.unquoted(s.get("Kind", ""))
            target, commit, narrowed = design_evidence.search_target(s)
            if design_evidence.navigation(s) or design_evidence.logged_form(s) or kind not in dict(design_causes.COVERING_KINDS) or target not in (design_evidence.CURRENT_FILES, design_evidence.COMMITTED_FILES) or commit:
                continue
            for goal in design_evidence.names_of_text(s.get("Goals", "")):
                identified = design_evidence.resolve_report_name(plan, "goal", goal, design_evidence.report_version(rep)) if rep else (goal, goal)
                if identified and identified[1]:
                    asked.setdefault((identified[1], kind), []).append([n.rstrip("/") for n in narrowed])
                    if state:
                        stood.setdefault((identified[1], kind), []).append(set(state["files"].get(design_evidence.CURRENT_FILES, {})))
    out, held = [], None
    for goal in plan["goals"]:
        for kind, how in design_causes.COVERING_KINDS:
            narrowings = asked.get((goal, kind))
            if not narrowings:
                out.append((design_evidence.GOALS_SEARCHED_RULE, "the goal %s is named by no Search %s of the operative files naming no commit, among "
                            "the research binding the design" % (goal, how)))
                continue
            if any(not n for n in narrowings):
                continue
            if held is None:
                try:
                    held = design_evidence.covering_files(root) if files is None else list(files)
                except Exception as exc:  # the search's own account of why the committed files cannot be listed
                    return out + [(design_evidence.GOALS_SEARCHED_RULE, "the operative files the last commit holds cannot be listed: %s" % exc)]
                includes = design_evidence.sweep_includes(root, design_text)
                held = [f for f in held if includes(f)]
            paths = [n for narrowed in narrowings for n in narrowed]
            then = stood.get((goal, kind), [])
            left = [f for f in held if not any(f == n or f.startswith(n + "/") for n in paths)
                    and all(f in files_then for files_then in then)]
            if left:
                out.append((design_evidence.GOALS_SEARCHED_RULE, "the Searches %s naming the goal %s were narrowed to paths that together leave out %s%s"
                            % (how, goal, ", ".join("`%s`" % f for f in left[:5]),
                               ", and %d more operative file%s" % (len(left) - 5, "" if len(left) == 6 else "s") if len(left) > 5 else "")))
    return out

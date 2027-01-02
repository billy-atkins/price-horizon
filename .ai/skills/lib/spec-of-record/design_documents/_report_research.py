"""Report research for design documents."""

import design_evidence
import constructs
import record_types
import bisect
import re


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
def search_problems(rep, ctx):
    """-> [(rule, message)]: each Search of a report, held to what the search gives. A Search is run as it was asked. Where
    its Kind gives every place, each place it gives must stand among its Places, each place counting as its reference
    alone. A research's ranking needs its Requested Window, and its Places and its Ranking Part must be what the run
    gives over that window. One the search refuses refuses the report, and so does a Search by terms asked other than
    the canon's table has its kind of search ask, by its Exact or its default. A Search in a report of research refuses
    its report too where its term or passage reduces to no word, its Spec of Record address names no place, a path it is narrowed to
    holds no file, or its Places hold one its run does not give. A Search a cold agent recorded is run as its report is
    handed back and as it is taken up, and by no check after: it stands at a line ctx["taken_up"] gives, and
    cold_parts_problems holds the part to its fingerprint. The builder's own is run as the settled report is checked. A
    Search logged holding a Pattern, before the record held a Kind, has its Pattern run over its ground and its matches
    held to its Places, a research's held here to nothing."""
    out, research = [], design_evidence.research_report(rep)
    for s in rep["records"]["Searches"]:
        key = s.get("Search", "")
        if s["_line"] in ctx["taken_up"]:
            continue
        if not design_evidence.logged_form(s) and design_evidence.unquoted(s.get("Kind", "")) == "terms":
            whose, owed = design_evidence.exact_owed(s, rep)
            exact = design_evidence.asked_exact(s, historical=ctx.get("logged", False))
            if exact != owed:
                out.append("Search %s, %s, is a search by terms the canon has ask %s, and it was asked %s"
                           % (key, whose, "for exact" if owed else "by default", "for exact" if exact else "by default"))
        if design_evidence.logged_form(s):
            if research:
                continue
            matched = search_matches(s, ctx)
            if isinstance(matched, re.error):
                out.append("Search %s's Pattern is no regular expression Python's re reads: %s" % (key, matched))
                continue
            listed = design_evidence.place_list(s.get("Places", ""))
            out += ["Search %s's Pattern matches in %s, which its Places do not cover" % (key, design_evidence.cite(p))
                    for p in matched if not design_evidence.covered(listed, p)]
            continue
        ranked = design_evidence.unquoted(s.get("Kind", "")) == design_evidence.MEANING
        if ranked and not research:
            continue
        if ranked and not design_evidence.requested_window(s):
            out.append("Search %s requires its original Requested Window" % key)
            continue
        places, nothing, why, _ = design_evidence.run_search(s, ctx)
        if why:
            out.append("Search %s cannot be run as it was asked: %s" % (key, why))
        else:
            if research and design_evidence.NAMES_NO_WORD in nothing:
                out.append("Search %s asks nothing: its term or passage reduces to no word" % key)
            if research and design_evidence.NAMES_NO_PLACE in nothing:
                out.append("Search %s asks nothing: its Spec of Record address names no place among the files its Target asks of" % key)
            if research and design_evidence.NAMES_NO_FILE in nothing:
                out.append("Search %s asks nothing under a path it is narrowed to, where no file of its Target stands" % key)
            listed = design_evidence.place_list(s.get("Places", ""))
            if ranked:
                start = design_evidence.requested_window(s)[0]
                part = "%d to %d" % (start, start + len(places) - 1) if places else "none"
                if places != listed or design_evidence.unquoted(s.get("Ranking Part", "")) != part:
                    out.append("Search %s has different ranked Places or Ranking Part" % key)
            else:
                out += ["Search %s gives %s, which its Places do not cover" % (key, design_evidence.cite(p)) for p in places if not design_evidence.covered(listed, p)]
                if research and set(listed) - set(places):
                    out.append("Search %s lists places outside its result" % key)
    return [(ctx["rule"]("Searches"), p) for p in out]


def search_matches(s, ctx, *, research=False):
    """-> the places the Pattern of a Search logged before its record held a Kind matches in, run again over its ground
    by the design script's own reading of a regular expression, `^` and `$` matching where a file's text starts and
    ends, each once in the order found, or the error where Python's re reads no regular expression in it; run once for
    each such Search a report holds."""
    pattern = s.get("Pattern", "")
    pattern = pattern[1:-1] if len(pattern) > 1 and pattern[0] == pattern[-1] == "`" else pattern
    held = ctx.setdefault("matches", {})
    if (research, pattern) in held:
        return held[research, pattern]
    try:
        compiled = re.compile(pattern)
    except re.error as exc:
        held[research, pattern] = exc
        return exc
    found = []
    for path, text in ctx["ground"]().items():
        if research and path == ctx["design_rel"]:
            continue
        place_at = design_evidence.line_places(path, text, ctx["steps"] if path == ctx["design_rel"] else None)
        starts = [0] + [m.end() for m in re.finditer("\n", text)]
        for m in compiled.finditer(text):
            if m.end() == m.start():
                continue
            place = place_at(bisect.bisect_right(starts, m.start()) - 1)
            if place not in found:
                found.append(place)
    held[research, pattern] = found
    return found


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
# @canon-spec specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § Research Assignment
def reads_assessed_problems(rep, ctx):
    """Check the returned assessments and comparisons against the assigned places and goals."""
    assessed = [a for a in rep["records"]["Read Assessments"] if a["_line"] not in ctx["taken_up"]]
    fields = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}
    if ctx["taken_up"] or not assessed and "Assignments" not in fields:
        return []
    reads = design_evidence.place_list(fields.get(design_evidence.OWN_READING, ""))
    assignments, compare_only = {}, {}

    def gives(where, p):
        """-> whether an assigned place gives its goals to a place: one its section or its file covers, a keyed part
        giving by the section or the file holding it as a Search's hit does, or one in a file beneath it, a folder."""
        return design_evidence.covers((where[0], where[1], None), p) or design_evidence.beneath(where, p)

    out = []
    rule = ctx["rule"]("Read Assessments")
    direct = fields.get("Assignments", "")
    if not isinstance(direct, list) and str(direct).strip("`") != "none":
        out.append((rule, "research Reading must give the assigned places and goals"))
    order = [field[0] for field in design_evidence.report_types()["Assignments"]["table"]]
    for item in direct if isinstance(direct, list) else []:
        keys = [key for key, _, _ in item]
        if keys != [key for key in order if key in keys]:
            out.append((rule, "unexpected, repeated or misplaced field in a research assignment"))
            continue
        rec = design_evidence.as_record(item)
        place = design_evidence.place_of(rec.get("Place", ""))
        goals = design_evidence.names_of_text(rec.get("Goals", ""))
        if not place or not goals or place in assignments or len(goals) != len(set(goals)):
            out.append((rule, "invalid or duplicate direct research assignment"))
            continue
        assignments[place] = set(goals)
        only = design_evidence.names_of_text(rec.get("Comparison Only", ""))
        if len(only) != len(set(only)) or not set(only) <= set(goals):
            out.append((rule, "comparison goals must belong to their assignment at " + design_evidence.cite(place)))
        compare_only[place] = set(only)
    plan = design_evidence.read_plan(ctx["design_text"])
    named_goals = set(plan["goals"])
    prior = design_evidence.research_indexes(ctx["design_path"], ctx["entries"], design_evidence.binding(ctx["entries"], ctx["design_path"]))
    first_sweep = not prior and not design_evidence.major_starts(ctx["entries"])
    scope = fields.get("Research Scope")
    if scope and scope not in ("initial sweep", "focused research"):
        out.append((rule, "Research Scope must identify the initial sweep or focused research"))
    if first_sweep and scope == "focused research":
        out.append((rule, "Research Scope must identify the first sweep as initial sweep"))
    initial = first_sweep or scope == "initial sweep"
    for p, goals in assignments.items():
        if initial and goals != named_goals:
            out.append((rule, "the initial assignment for %s must cover every agreed goal" % design_evidence.cite(p)))
    matches = {}
    for search in rep["records"]["Searches"]:
        goals = set(design_evidence.names_of_text(search.get("Goals", ""))) - {"none"}
        if initial and goals:
            goals = named_goals
        for p in design_evidence.place_list(search.get("Places", "")):
            matches.setdefault(p, set()).update(goals)
    areas, unassigned, raised = {}, [], {}
    for row in rep["records"][design_evidence.COMPARISONS]:
        for question in row.get("Questions", []) if isinstance(row.get("Questions"), list) else []:
            q = design_evidence.place_of(question.get("Place", ""))
            if q and any(gives(where, q) for where in assignments):
                raised.setdefault(row.get("Goal"), set()).add(q)
    searches = {s.get("Search"): s for s in rep["records"]["Searches"]}
    # the reading the take-up keeps its evidence from, so an Area passing here is one the take-up writes a fingerprint of
    kept = design_evidence.kept_changes(ctx["root"], ctx["design_text"])
    for a in assessed:
        p = design_evidence.place_of(a.get("Area", ""))
        for verdict in design_evidence.assessment_verdicts(a):
            try:
                context, _ = design_evidence.answer_inputs(verdict, searches)
                for place in context:
                    if not design_evidence.evidence_fingerprint(ctx["root"], place, ()):
                        out.append((rule, "cannot verify Context " + design_evidence.cite(place)))
            except ValueError as exc:
                out.append((rule, "%s for %s: %s" % (a.get("Area"), verdict.get("Goal"), exc)))
        if p:
            if p[2]:
                out.append((rule, "a Read Assessment Area must be a file or section: " + design_evidence.cite(p)))
            elif not design_evidence.evidence_fingerprint(ctx["root"], p, kept):
                out.append((rule, "a Read Assessment Area must hold text the take-up can keep as evidence, and this one "
                                  "holds none: it is a folder, or no file or section of that name can be read as text "
                                  "in the files the take-up reads: " + design_evidence.cite(p)))
            goals = [v.get("Goal", "") for v in design_evidence.assessment_verdicts(a)]
            if p in areas or len(set(goals)) != len(goals):
                out.append((rule, "duplicate verdict for %s" % design_evidence.cite(p)))
            areas[p] = set(goals)
            assigned = set().union(*(gs for where, gs in assignments.items() if gives(where, p)))
            for hit, search_goals in matches.items():
                if design_evidence.covers((hit[0], hit[1], None), p):
                    assigned.update(search_goals)
            unassigned += [(p, g) for g in sorted(set(goals) - assigned)]
    comparisons = set()
    for p, g in unassigned:
        if not any(design_evidence.covers(p, q) for q in raised.get(g, ())):
            out.append((rule, "%s has an unassigned verdict for %s: a verdict answers an assignment, a search's match or a "
                              "question a comparison of this report raises at a place of its own share, so take it out: %s"
                              % (design_evidence.cite(p), g, "the goal was not assigned there, so tell the builder, who assigns it"
                                 if any(gives(where, p) for where in assignments) else "the place is another researcher's")))
    for row in rep["records"][design_evidence.COMPARISONS]:
        p, goal = design_evidence.place_of(row.get("Area", "")), row.get("Goal")
        if goal not in assignments.get(p, ()) or goal not in named_goals:
            out.append((rule, "unassigned change comparison %s: take it out, since a report holds only the comparisons it was "
                              "assigned" % row.get("Comparison")))
        else:
            comparisons.add((p, goal))
    for p in reads:
        if p[0] == ctx["design_rel"]:
            continue
        if not design_evidence.covered(areas, p) and not any(area == p for area, _ in comparisons):
            out.append((rule, "%s, a place its Reads hold, lies within no Read Assessment's Area or assigned comparison: "
                              "judge it there, or, where it was read only in support, take it out of the Reads and name it in "
                              "the Context of the verdict it supports" % design_evidence.cite(p)))
        if (p not in assignments and p not in matches and not any(design_evidence.covers(p, hit) for hit in matches)
                and not any(gives(where, p) for where in assignments)):
            out.append((rule, "%s has no assigned goals: take it out of the Reads, since the place is another researcher's or was "
                              "read only in support" % design_evidence.cite(p)))
    for p, assigned in assignments.items():
        if p[0] == ctx["design_rel"]:
            continue
        # a folder, or a place no text can be read at, owes no verdict of its own: left_unread tells of it
        readable = bool(design_evidence.evidence_fingerprint(ctx["root"], (p[0], p[1], None), kept))
        for goal in sorted(assigned):
            if goal in compare_only[p]:
                if initial or (p, goal) not in comparisons:
                    out.append((rule, "%s lacks an eligible focused comparison for %s: this report was assigned it, so its "
                                      "writer gives it" % (design_evidence.cite(p), goal)))
            elif not any(design_evidence.covers(area, p) and goal in goals for area, goals in areas.items()) and readable:
                out.append((rule, "%s lacks a verdict for %s: this report was assigned it, so its writer gives it" % (design_evidence.cite(p), goal)))
    return out


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]
def anchor_problems(rep, ctx):
    """-> [(rule, message)]: a Finding whose Verdict is a mark naming in its Affected Goals, Affected Frame Outcomes and
    Affected Step Objectives no part of the design and citing in its Broken Rules no rule it breaks, or naming a goal, a
    Frame Outcome or step Objective that its reviewed design and permitted goal evidence cannot identify. A cold agent's Finding is read against
    the design as its report is handed back and as it is taken up, and by no check after, where ctx["taken_up"] gives
    its line: a part of the design the builder removes while settling leaves the taken-up Finding naming it standing."""
    plan, out = design_evidence.read_plan(ctx["design_text"]), []
    rule = "specs/methodology/working-files/checks-report/finding.md § Finding"
    for f in rep["records"]["Findings"]:
        if f.get("Verdict") not in design_evidence.MARKS or f["_line"] in ctx["taken_up"]:
            continue
        where = "line %d, Finding %s" % (f["_line"] + 1, f.get("Finding", ""))
        named = {key: [n for n in design_evidence.names_of_text(f.get(key, "")) if n != "none"] for key in design_evidence.ANCHORS}
        if not any(named.values()) and not design_evidence.place_list(f.get(design_evidence.BROKEN_RULES, "")):
            verdict = f.get("Verdict", "")
            out.append((rule, "%s, marked %s %s, names no goal, Frame Outcome or step Objective it bears on and cites no rule "
                              "it breaks" % (where, "an" if verdict[:1] in ("a", "e", "i", "o", "u") else "a", verdict)))
        # The earlier reviewed names can survive only in the reviewer's account.
        comparison = rep["title"].get(design_evidence.GOAL_COMPARISON, ("",))[0]
        recorded = {j.get("Goal") for j in rep["records"][design_evidence.GOAL_JUDGMENTS]
                    if f.get("Finding") in (j.get("Outcome Only"), j.get("Genuine Change"))}
        outcomes = plan["outcomes"]
        if rep["title"].get(design_evidence.FRAME_COMPARISON, ("",))[0] == design_evidence.REVIEWER_ACCOUNT:
            evidence = design_evidence.frame_finding_places(f)
            judgments = rep["records"][design_evidence.FRAME_JUDGMENTS]
            reviewed_names = {j.get("Part") for j in judgments}
            # A current name alone cannot identify a historical outcome. A removed name
            # is anchored by the failed judgment and this finding's keyed outcome evidence.
            outcomes = reviewed_names.intersection(outcomes)
            outcomes.update(j["Part"] for j in judgments
                            if j.get("Direction") == f.get("Finding") and j.get("Part")
                            and (ctx["design_rel"], "The Design Frame § " + design_evidence.OUTCOMES,
                                 "Name: " + j["Part"]) in evidence)
        for key, kind in design_evidence.ANCHORS.items():
            historical = recorded if key == "Affected Goals" and (comparison == design_evidence.REVIEWER_ACCOUNT or ctx.get("logged")) else set()
            for n in named[key]:
                if kind == "outcomes":
                    identified = n in outcomes
                else:
                    identified = design_evidence.resolve_report_name(plan, kind[:-1], n, design_evidence.report_version(rep))
                    if not identified and n in historical:
                        identified = not any(n == spelling for (_, k, _), events in plan["name_history"].items()
                                             if k == kind[:-1] for _, spelling in events)
                if not identified:
                    out.append((rule, "%s's %s names %s, which the design %s does not hold" % (where, key, n, ctx["design"])))
    return out


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record
# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record § Restarting Entries
def phase_start(entries, applied):
    """Return the first entry index in the requested review phase."""
    restarts = design_evidence.draft_decision_table("Restarting Entries", design_evidence.OVER_APPLIED_HOME, level=4)
    restart = 0
    for i in range(len(entries) - 1, -1, -1):
        entry = entries[i]
        kind = entry[0]
        category = "reassessment" if kind in (design_evidence.DESIGN_REASSESSMENT, "reassessment") else "entered" if kind == "entered" else "other"
        facts = {"Entry": category, "Starts a major version?": design_evidence.starts_major(entry) and design_evidence.entry_version(entry)[0] > 0,
                 "Sent back?": entry[2].get("Reason") in design_evidence.SENT_BACK}
        if constructs.evaluate(*restarts, ["Restarts the phase"], facts)["Restarts the phase"] == "yes":
            restart = i + 1
            break
    facts = {"The review": "a post-apply review" if applied else "an independent review", "Restarted?": bool(restart)}
    table = design_evidence.draft_decision_table("A Phase's Record", design_evidence.OVER_APPLIED_HOME, level=3)
    start = constructs.evaluate(*table, ["The phase starts"], facts)["The phase starts"]
    if start == "at the log's start":
        return 0
    if start == "after the last restarting entry":
        return restart
    return max(i for i, e in enumerate(entries) if e[0] == "apply") + 1


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def phase_record(design, entries, applied, root, *, start=None):
    """-> [(path, report)] for each report of the phase's record: every report binding the design whose entry stands in
    the phase, whatever check it is of, each of the current major version and none cut short; no steer unbinds one."""
    kinds = design_evidence.log_type()[2]
    if start is None:
        start = phase_start(entries, applied)
    start, held = max(start, design_evidence.major_start(entries)), set(design_evidence.binding(entries, design))
    return [(design_evidence.rel_to(design_evidence.report_file(design, k, n), root), design_evidence.load_report(design, k, n))
            for i, (k, n, _) in enumerate(entries) if i >= start and i in held and design_evidence.report_fields(kinds.get(k, ()))]


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record
# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
def carried_reports(entries, design=None):
    """-> [(kind, n)] for each check's entry over an apply the design was sent back from whose report binds the design
    still, one whose apply no later apply under a post-apply review has replaced."""
    return [(entries[i][0], entries[i][1]) for i in design_evidence.binding(entries, design)
            if entries[i][0] in design_evidence.REVIEWS + (design_evidence.JUDGMENT,) + design_evidence.AUDITS and design_evidence.apply_under(entries, i) is not None
            and any(e[0] == "entered" for e in entries[i + 1:])]


# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
def named_reports(design, entries, root):
    """-> {path: report} for each report a check's entry of the design's current major version names, the reports whose
    records a key a report refers to must name."""
    kinds = design_evidence.log_type()[2]
    return {design_evidence.rel_to(design_evidence.report_file(design, k, n), root): design_evidence.load_report(design, k, n)
            for k, n, _ in (entries[i] for i in design_evidence.of_current_major(entries)) if design_evidence.report_fields(kinds.get(k, ()))}


# @canon-spec specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record § A Self-Review That Follows a Round's Change
def follows_a_rounds_change(design, entries, applied):
    """Whether the next self-review follows a change in this phase."""
    phase = entries[phase_start(entries, applied):]
    last = max((i for i, e in enumerate(phase) if e[0] == design_evidence.REVIEWS[int(applied)]), default=None)
    causes = [] if last is None else design_evidence.load_report(design, *phase[last][:2])["records"]["Causes"]
    facts = {"Latest review proposed a change?": any(c.get("Proposed Change") for c in causes),
             "Intervening self-review?": last is not None and any(e[0] == "self-review" for e in phase[last + 1:])}
    table = design_evidence.draft_decision_table("A Self-Review That Follows a Round's Change", design_evidence.OVER_APPLIED_HOME, level=4)
    return constructs.evaluate(*table, ["Follows the change?"], facts)["Follows the change?"] == "true"


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def rounds_since_the_last_reading(design, entries, root):
    """-> [(path, report)] of each review round since the last self-review of the design's major version, in any phase, a
    fix carried across a send-back among them, whose changes the next self-review is the first to cover."""
    last = max((i for i, e in enumerate(entries) if e[0] == "self-review" or design_evidence.starts_major(e)), default=-1)
    return [(design_evidence.rel_to(design_evidence.report_file(design, k, n), root), design_evidence.load_report(design, k, n))
            for k, n, _ in entries[last + 1:] if k in design_evidence.REVIEWS]

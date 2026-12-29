"""Assessments for design documents."""

import design_evidence
from . import _cold_parts_problems as design_cold_parts_problems
from . import _comparisons as design_comparisons
from . import _current_support as design_current_support
from . import _fold_verdicts as design_fold_verdicts
from . import _stamp_problems as design_stamp_problems
import spec_text
import re


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def save_routes(design, text, results):
    if results:
        if design_evidence.SAVED_RESEARCH in results:
            root = design_evidence.repo_root()
            reports = design_evidence.research_reports(design, text)
            history = design_comparisons.research_history(design, text, design_evidence.read_plan(text), reports)
            current = design_comparisons.research_work(design, text, history, design_comparisons.research_context(design, text, root))
            saved = results[design_evidence.SAVED_RESEARCH]
            if (current.gaps or saved["basis"] != design_evidence.input_key(current.basis) or saved["events"] != history.events
                    or spec_text.read(design).replace("\r\n", "\n") != text):
                raise ValueError("research changed during approval")
        path = next(p for p in design_evidence.receipt_paths(text) if p.parent.parent == design_evidence.design_folder(design).resolve())
        design_evidence.save_attempt(path, results)


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def linked_research(design, text, plan, links, *, details=None, ctx=None):
    """Resolve each link from original reports. A derived view is never an input."""
    root, entries = design_evidence.repo_root(), design_evidence.log_entries(text)
    sources, eligible, names = design_current_support.earlier_research(design, text, plan, entries, root)
    major = design_evidence.current_major(entries)
    frozen = dict(design_evidence.read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    kept = [] if frozen else design_evidence.kept_changes(root, text)
    if ctx is None:
        ctx = {"root": root, "kept": bool(kept)}
    ctx["kept_paths"] = kept
    if frozen:
        ctx["approved"] = design_current_support.approval_routes(design, text)
    evidence, searches, issues = {}, [], []
    verified, seen, identifiers = {}, set(), set()
    current, by_major = {}, {}
    for rel, (index, _, report) in sources.items():
        by_major.setdefault(design_evidence.entry_version(entries[index])[0], []).append((rel, report))
    current_reports = by_major.get(major, [])
    design_fold_verdicts.fold_verdicts(plan, current_reports, current)
    protected = any(design_evidence.input_mark(report) for _, report in current_reports)
    linked = set()
    for link in links:
        key, old, goal = (link.get(k, "") for k in ("Link", "Original Goal", "Goal"))
        version = link.get("Earlier Major", "")
        if (not key or key in identifiers or not re.fullmatch("[1-9][0-9]{0,8}", version)
                or int(version) >= major or not old or goal not in plan["goals"] or not link.get("Basis")
                or not design_evidence.agreed_before(entries, len(entries)) or (version, old, goal) in seen):
            issues.append("invalid or duplicate question link " + str(link))
            continue
        identifiers.add(key)
        seen.add((version, old, goal))
        found = False
        for rel, (i, path, rep) in sources.items():
            if design_evidence.entry_version(entries[i])[0] != int(version):
                continue
            original = rep["records"]
            assigned = [s for s in original["Searches"] if design_current_support.carries_search(s, old)]
            answers = [(area, v) for area, v in design_evidence.kept_verdicts(rep) if v.get("Goal") == old]
            if not assigned and not answers:
                continue
            found = True
            if rel not in verified:
                verified[rel] = not (design_stamp_problems.stamp_problems(root, text, design_evidence.JUDGMENT, entries[:i], path)
                                     or design_cold_parts_problems.cold_parts_problems(rep, design_evidence.JUDGMENT))
            if not verified[rel]:
                issues.append("unverified original report " + rel)
                continue
            for search in assigned:
                if design_evidence.unquoted(search.get("Kind", "")) == design_evidence.MEANING and not design_evidence.requested_window(search):
                    issues.append("missing original Requested Window for " + rel + " " + search["Search"])
                    continue
                searches.append((rel, dict(search, Goals=goal)))
            linked.add(rel)
            if design_evidence.input_mark(rep):
                protected = True
                continue
            for area, verdict in answers:
                record = design_evidence.resolve_report_name(plan, "goal", old, design_evidence.report_version(rep))
                identity = (int(version), area, record[0] if record else old)
                if eligible.get(identity) != rel or (area, goal) in current:
                    continue
                why = None
                if any(int(version) < m < major and a == area and spelling in (old, goal)
                       for (m, a, _), spelling in names.items()):
                    why = "later judgment supersedes this answer"
                if details is not None:
                    routes = design_current_support.discovery_routes(by_major[int(version)], area, old, ctx, frozen)
                    routes += design_current_support.discovery_routes(current_reports, area, goal, ctx, frozen)
                    details.append(design_current_support.answer_detail(rel, area, goal, verdict, routes, why, link["Basis"],
                                                 design_evidence.check_answer(rep, area, verdict, ctx, frozen)))
                if why:
                    issues.append("%s for %s from %s at %s: %s" % (old, goal, rel, design_evidence.cite(area), why))
                    continue
                design_current_support.combine_answer(evidence, (area, goal), design_evidence.names_of_text(verdict["Impact"]), rel)
        if not found:
            issues.append("missing original research for " + old + " in major " + version)
    if protected:
        try:
            work = design_comparisons.checked_work(design, text, plan, current_reports, ctx, frozen=frozen)
            for answer in work.history.effective():
                if answer.path in linked and not answer.basis:
                    continue
                design_current_support.combine_answer(evidence, (answer.area, answer.goal), design_evidence.names_of_text(answer.verdict["Impact"]), answer.path)
                if details is not None:
                    details.append(design_current_support.answer_detail(answer.path, answer.area, answer.goal, answer.verdict,
                                                 [answer.source()], None, answer.basis))
            issues += work.gaps
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
    return evidence, searches, issues

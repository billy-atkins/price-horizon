"""Show replacements for design documents."""

from . import _research_inputs as design_research_inputs
import record_types

import design_evidence
import constructs
from . import _actions as design_actions
from . import _causes as design_causes
from . import _check_work as design_check_work
from . import _comparisons as design_comparisons
from . import _coverage as design_coverage
from . import _current_support as design_current_support
from . import _fold_verdicts as design_fold_verdicts
from . import _history as design_history
from . import _history_fields as design_history_fields
from . import _with_entry as design_with_entry
from . import _questions as design_questions
from . import _report_research as design_report_research
from . import _settlement as design_settlement
from pathlib import Path
import spec_text
import contextlib
import io
import sys


def self_review_output(root, design, design_text):
    """-> the output of the design script's checks the self-review runs for its phase, under a Review Basis line while the
    proposal or the steps are reviewed. Before the apply they are --check-cited-headings, --check-scope and, once the
    steps are drafted and the design records Retired Phrases, --show-reach. At the apply they are --check-constructs on
    each changed file holding a construct, --check-work, --check-retired-wording and, where version control lists the
    files changed, --check-changed-files, a line saying so where none does. Stamping an applied self-review adds the
    output of tests_run."""
    unlisted = False
    value = str(design)
    entries = design_evidence.log_entries(design_text)
    if not design_evidence.over_applied(entries):
        # Preview the same history boundary that logging the reading will publish.
        if not any(kind == design_evidence.HISTORY for kind, _, _ in entries):
            fields = design_history_fields.history_fields(design.resolve(), design_text)
            design_text, _ = design_with_entry.with_entry(design_text, design_evidence.HISTORY, fields)
        runs = [("--check-cited-headings", design_questions.check_cited_headings, value), ("--check-scope", design_questions.check_scope_of_steps, value)]
        if design_evidence.review_stage(design_text) != "proposal" and design_evidence.retired_phrases(design_text):
            runs.append(("--show-reach", design_evidence.show_reach, value))
    else:
        commit = design_evidence.last_commit(root)
        changes = design_evidence.work_changes(root, commit)[0] if commit else {}
        text_of = spec_text.spec_texts(root)
        runs = [("--check-constructs", design_evidence.check_constructs, str(root / p)) for p in sorted(changes)
                if p in text_of and any(constructs.declarations(spec_text.strip_fences(text_of[p]), spec_text.sections(text_of[p])))]
        runs += [("--check-work", design_check_work.check_work, value), ("--check-retired-wording", design_evidence.check_retired_wording, value)]
        unlisted = design_evidence.git_changes() is None
        if not unlisted:
            runs.append(("--check-changed-files", design_evidence.check_changed_files, value))
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        stage = design_evidence.review_stage(design_text, self_review=True)
        if stage in ("proposal", "steps"):
            print("Review Basis: " + design_evidence.review_basis(design_text, stage))
        for flag, run, arg in runs:
            print("$ %s %s" % (flag, design_evidence.rel_to(arg, root)))
            print("exit %d\n" % run(arg))
        if unlisted:
            print("--check-changed-files not run: no version control lists the files changed\n")
    return out.getvalue()


def check_handed_back(value):
    """Check the cold part of a review or research report before settlement. Replay searches,
    validate findings and assignment coverage, and display changes to earlier contributions.
    Tell a research report what it was pointed at and did not read. Write no file. Return 0 on success, 1 for problems or 2 for an invalid invocation."""
    root = design_evidence.repo_root()
    found = design_actions.report_of(value) if Path(value).is_file() else None
    if found is None or found[1] not in design_evidence.REVIEWS + (design_evidence.JUDGMENT,):
        sys.stderr.write("--check-handed-back takes a review's or a handed-off judgment's report at its path in a design's "
                         "folder, .ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    design_text = spec_text.read(design).replace("\r\n", "\n")
    rep = design_evidence.read_report(spec_text.read(Path(value)))
    issues = handed_back_problems(root, design, kind, n, value)
    if not issues and (rep["records"]["Read Assessments"] or rep["records"][design_evidence.COMPARISONS]):
        show_replacements(design, design_text, rep, design_evidence.rel_to(value, root))
    if kind == design_evidence.JUDGMENT:
        for line in open_questions_raised(rep) + design_actions.left_unread(root, rep, design_evidence.rel_to(design, root), design_evidence.kept_changes(root, design_text)):
            print(line)
    return design_evidence.report("check-handed-back " + design_evidence.rel_to(value, root), issues)


def show_replacements(design, text, candidate, path):
    """Describe every change to a contribution, including a retirement or a split completed later."""
    plan = design_evidence.read_plan(text)
    evidence, _, _ = design_coverage.admitted_research(design, text, plan)
    entries = design_evidence.log_entries(text)
    reports = [(design_evidence.rel_to(design_evidence.report_file(design, entries[i][0], entries[i][1]), design_evidence.repo_root()),
                design_evidence.load_report(design, entries[i][0], entries[i][1])) for i in design_evidence.binding(entries, design)
               if entries[i][0] == design_evidence.JUDGMENT]

    def collect(answers):
        result = {}
        for answer in answers:
            design_current_support.combine_answer(result, (answer.area, answer.goal), design_evidence.names_of_text(answer.verdict["Impact"]), answer.path)
        return result

    def describe(item):
        if item is None:
            return "no contribution"
        impacts, sources = item
        return ", ".join(sorted(impacts)) + " in " + ", ".join(sorted(design_current_support.report_set(sources)))

    if design_comparisons.has_research_inputs(reports, design, text):
        history = design_comparisons.research_history(design, text, plan, reports)
        previous = collect(history.answers.values()) or evidence.copy()
        if design_evidence.input_mark(candidate):
            design_history.replay_research(plan, [(path, candidate)], design_evidence.input_folder(design), history)
        else:
            ctx = design_comparisons.research_context(design, text, design_evidence.repo_root())
            work = design_comparisons.research_work(design, text, history, ctx, candidate=(path, candidate))
            work.assign(path, candidate)
        evidence = collect(history.effective())
        for task in sorted(history.open.values(), key=lambda t: t.key()):
            for ref in sorted(task.missing()):
                # the candidate's own are told by open_questions_raised, whatever else it lacks
                if not ref.startswith(design_research_inputs.research_entry(candidate) + ", "):
                    print("still due for %s at %s: %s" % (task.goal, design_evidence.cite(task.area), ref))
    else:
        design_fold_verdicts.fold_verdicts(plan, reports, evidence)
        previous = evidence.copy()
        design_fold_verdicts.fold_verdicts(plan, [(path, candidate)], evidence)
    pairs = previous.keys() | evidence.keys()
    for area, goal in sorted(pairs, key=lambda pair: (design_evidence.cite(pair[0]), pair[1])):
        before, after = previous.get((area, goal)), evidence.get((area, goal))
        if before and before != after:
            print("%s for %s: %s -> %s" % (design_evidence.cite(area), goal, describe(before), describe(after)))
    for area in sorted({a for a, _ in pairs}, key=design_evidence.cite):
        old = set().union(*(v[0] for v in design_evidence.at_place(previous, area).values())) - {"none"}
        new = set().union(*(v[0] for v in design_evidence.at_place(evidence, area).values())) - {"none"}
        if old - new:
            print("%s loses %s" % (design_evidence.cite(area), ", ".join(sorted(old - new))))


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def handed_back_problems(root, design, kind, n, value):
    """-> [(rule, message)]: a review's or a handed-off judgment's report as its cold agent hands it back or the
    builder takes it up, its parts held to their form, its Searches run, and no part held that the builder or the
    design script writes. The two readings of a cold agent's parts read alike, and no check after the take-up makes
    this one again."""
    design_text = spec_text.read(design).replace("\r\n", "\n")
    rep = design_evidence.read_report(spec_text.read(Path(value)))
    ctx = design_settlement.report_context(root, design, design_text, kind, n, design_evidence.log_entries(design_text), reviewer=True)
    problems = design_evidence.form_problems(rep, ctx, design_evidence.report_types(), design_evidence.report_parts())
    if rep["in_form"]:
        problems += design_evidence.layout_problems(rep, root) + design_evidence.places_problems(rep, design_evidence.report_types()) + design_report_research.search_problems(rep, ctx)
        if design_evidence.report_ending(rep) != design_evidence.CUT_SHORT:
            problems += [(design_evidence.PLACES_RULE, p) for p in design_evidence.unresolved_places(root, design_text, design_evidence.report_places(rep), design_evidence.search_commits(rep))]
            problems += design_evidence.quoted_problems(root, design_text, rep)
        named = design_report_research.named_reports(design, ctx["entries"], root)
        problems += design_report_research.reads_assessed_problems(rep, ctx) + design_report_research.anchor_problems(rep, ctx)
        problems += design_evidence.key_problems(rep, ctx, named, handed_back=True)
        problems += design_causes.cause_problems(rep, ctx, design, ctx["entries"], named)
        if rep["records"][design_evidence.COMPARISONS] and (kind != design_evidence.JUDGMENT or not design_evidence.modern_research(rep)):
            problems.append((design_evidence.CAUSE_RULE, "a comparison requires a research assignment"))
        elif kind == design_evidence.JUDGMENT and design_evidence.modern_research(rep):
            # told beside whatever else the report lacks, so that its writer finishes it in one pass
            sound = not problems
            try:
                design_comparisons.check_research_return(design, design_evidence.rel_to(value, root), rep)
            except (OSError, ValueError) as exc:
                problems += [(design_evidence.CAUSE_RULE, line) for line in str(exc).split("\n")]
            except (KeyError, TypeError, IndexError, AttributeError):
                if sound:
                    raise
        problems += [(design_evidence.COLD_PARTS_KEPT, "a part its cold agent does not write, the builder's or the design script's: " + p)
                     for p, _ in rep["parts"] if p in design_evidence.BUILDER_PARTS]
    return problems


def open_questions_raised(rep):
    """-> [line]: each question a report raises and leaves unanswered, told whatever else the report lacks, with whose
    it is to answer: the writer's own at a place of the report's Assignments, another researcher's elsewhere."""
    direct = {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Reading", [])}.get("Assignments")
    own = [p for p in (design_evidence.place_of(design_evidence.as_record(item).get("Place", "")) for item in direct) if p] if isinstance(direct, list) else []
    answered = {ref for a in rep["records"]["Read Assessments"] for v in design_evidence.assessment_verdicts(a) for ref in design_evidence.names_of_text(v.get("Answers", ""))}
    out = []
    for row in rep["records"][design_evidence.COMPARISONS]:
        for question in row["Questions"] if isinstance(row.get("Questions"), list) else []:
            ref = "%s, %s, %s" % (design_research_inputs.research_entry(rep), row.get("Comparison"), question.get("Question"))
            place = design_evidence.place_of(question.get("Place", ""))
            if ref in answered or not place:
                continue
            yours = any(design_evidence.covers((p[0], p[1], None), place) or design_evidence.beneath(p, place) for p in own)
            out.append("still due for %s at %s: %s: %s" % (row.get("Goal"), design_evidence.cite(place), ref, "yours to answer in this report" if yours
                                                          else "left to the researcher of that place"))
    return out

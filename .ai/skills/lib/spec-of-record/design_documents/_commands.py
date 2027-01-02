"""The design document tooling the skills writing design documents share: the validation review, which holds a design
document to its form, its references within, the lineage from research to its steps and each step's Drafts, each Place
against its step's What, each Draft of text by the construct checks of the constructs module and the references it makes,
and each Draft of code by its spec annotations, before the apply, drawing only on the document, the reports of the
handed-off judgments its log names that read_entries gives, the canon's declarations of its form and, for a Draft, the
specs as they stand, and stamps a design that passes; and the builder's tools, which append a design's log entries,
check a design's own names and free it of each finished or gone design it names, check the headings a proposal refers to,
the places its steps' What names against its Scope and the constructs a file in scope states, through the same checks,
for its self-review at the apply, show and check the wording a design retires, list the files changed outside the steps'
bound, check the work against the specs' and the code's script checks in spec_checks and code_checks, check the
workstack, show a design's header and goals, show a design's audit choice and refuse a settled one leaving out a
required sub-scope, show a validation, list the parts of a design naming one of its parts, write references' links, run
the tests of each script a set of changed files holds a file of, and show what a Refactor and Refine cycle changed. A
check's entry is appended only once its report, in the design's folder, holds the form the canon gives a check's report
and its records cover what the canon has the design script check of them, its counts taken from it; a reviewer's part of
a review's report, and a handed-off judgment's report, is checked by the same units before it is taken in.

The workstack the designs' lineage draws must hold together too. The actions are flags, as a skill's script takes them.

Standard library only, and git where the project has a last commit, which a design's changes are then read against. A
project without one is read against the copy the script keeps. No
agent runs it directly: each skill writing design documents calls main from its own entry script with its own plans
folder, as a skill's shared code is called.
"""

import design_evidence
from . import _actions as design_actions
from . import _decisions
from . import _prospective
from . import _revisions
from . import _report_inputs
from . import _archive as design_archive
from . import _briefs as design_briefs
from . import _check_audits as design_check_audits
from . import _check_tests as design_check_tests
from . import _check_work as design_check_work
from . import _coverage as design_coverage
from . import _dependencies as design_dependencies
from . import _log as design_log
from . import _questions as design_questions
from . import _refresh_links as design_refresh_links
from . import _restore_files as design_restore_files
from . import _show_audit_choice as design_show_audit_choice
from . import _show_replacements as design_show_replacements
from . import _stamp_design as design_stamp_design
from . import _stamps as design_stamps
from . import _take_up_report as design_take_up_report
from . import _traces as design_traces
from . import _validation as design_validation
from pathlib import Path
import argparse
import sys


FLAGS = (
    ("--direct-apply", "DESIGN INSTRUCTION", design_dependencies.direct_apply,
     "freeze a standing plan on explicit user direction and start or resume writing when safe"),
    ("--show-authoring-skills", "ROOT", design_evidence.show_authoring_skills,
     "list the work each independent project skill covers and check its identity, from the current root by default"),
    ("--check-cited-headings", "PROPOSAL", design_questions.check_cited_headings,
     "confirm every cross-file reference in the proposal points to a heading that exists"),
    ("--check-design-form", "DESIGN", design_questions.check_design_form,
     "confirm a design document holds the form working-files/design-document/parts-of-a-design-document.md sets"),
    ("--check-scope", "DESIGN", design_questions.check_scope_of_steps,
     "confirm every file and directory a design document's steps' What names lies within the bound of the Scope its header declares, and that none is a working file"),
    ("--check-activities", "DESIGN", design_validation.check_activities,
     "show frame agreement and drafting, and report missing activity evidence and an earlier validation with no entry of its outcome, which --check-design or --stamp-design records before it validates; writes no file"),
    ("--check-design", "DESIGN", design_validation.check_design,
     "check the design for review. With history, first recover pending attempts including matching approval stamps, then log this attempt. A new review never earns an approval stamp"),
    ("--check-workstack", "PLANS_DIR", design_dependencies.check_workstack,
     "report what is out of sync in the workstack, each name in a Depends On Designs read from the plans folders as they stand: a field of a design's header its form does not take, an approved or applying design naming an unfinished design, and a loop in Depends On Designs or Spawned By; a name of a finished or gone design is no problem of the workstack, and a complete or an abandoned design's names are its history; the builder runs it before each validation; reads the skill's plans folder, and those beside it, unless given another plans folder, and no design standing outside the plans folders"),
    ("--save-question-baseline", "DESIGN SLICE", design_dependencies.save_question_baseline,
     "save this slice's starting inventory once in the design folder. A retry identifies the saved baseline"),
    ("--save-question-comparison", "DESIGN SLICE", design_dependencies.save_question_comparison,
     "save the current questions and additions against this slice's saved baseline. Refuse a missing or mismatched baseline"),
    ("--check-question-slice", "DESIGN SLICE", design_dependencies.check_question_slice,
     "verify the saved pair and print the review offer only if still current. No writes"),
    ("--show-open-questions", "BASELINE", design_dependencies.show_open_questions,
     "list and count application Open Questions by owner and name, with additions since an optional earlier JSON inventory"),
    ("--check-open-question-report", "BASELINE REPORT", design_dependencies.check_open_question_report,
     "check the saved JSON comparison against the baseline and current Open Questions and print the verified review offer"),
    ("--show-workstack", "PLANS_DIR", design_dependencies.show_workstack,
     "draw the workstack and list what to work next, each name in a Depends On Designs read from the plans folders as they stand: a design blocked by each unfinished design it names, a design waiting to be freed of each finished or gone design it names, the blocked designs apart, each design whose Status is no state apart with its Status, never listed to work next, and each finished design, each to archive by --archive-design; beside each design holding kept observations whose triage is open, how many it holds, and nothing beside one holding none; writes no file; reads the skill's plans folder, and those beside it, unless given another plans folder, and no design standing outside the plans folders"),
    ("--show-design", "DESIGN", design_dependencies.show_design,
     "show the header and the goals of a design standing in a plans folder, given by its file or by its name as a Depends On Designs names it, including authority, original digest, history and blocks when frozen, so a builder learns what a design it links to decides without opening it; of a design whose header or goals do not hold the form working-files/design-document/parts-of-a-design-document.md sets, show each field it can read and name each that is missing or not valid; of a design standing in no plans folder, show nothing and say so; writes no file and brings no design to its form"),
    ("--check-design-names", "DESIGN", design_dependencies.check_design_names,
     "report a design's own Status where it is no state of a design, and each design its own Depends On Designs names that is finished or gone, and which of the two, read from the plans folders as they stand, listing beside them each unfinished design it names, which blocks it, a named design whose Status is no state said so; reports a design standing in no plans folder, and nothing of a complete or an abandoned design, whose names are its history; writes no file; the builder runs it before any other act on a design, so a misspelled name is seen before --free-design writes anything"),
    ("--free-design", "DESIGN [wait=NAME ...] [kept=PATH ...]", design_dependencies.free_design,
     "on directed work record new dependencies and verified builder changes or resume the same application. Otherwise free a design of each finished or gone design its Depends On Designs names, writing that design alone: remove each such name and, where its goals are agreed in its current major version, append its design-reassessment entry, its Cause a changed foundation naming each design it was freed from, and, where it stood approved or applying, move its Status to in-progress and append its entered entry; writes nothing to a complete or an abandoned design, to one naming no such design, or to one standing in no plans folder, and refuses a design whose own Status is no state until the user names its state; the builder runs it after --check-design-names, before any other act on the design"),
    ("--find-brief", "NAME", design_evidence.find_brief, "find a brief by ./NAME in the active and archived briefs together"),
    ("--archive-brief", "NAME SELECTION", design_evidence.archive_brief, "archive a user-selected ./NAME identified by --find-brief"),
    ("--archive-design", "DESIGN", design_archive.archive_design,
     "archive a finished design, complete or abandoned: move its design document to the archive/ beneath its plans folder and delete its folder under .ai/tmp/ whole, refusing a design not yet finished, one standing in no plans folder and one whose name an archived design already holds"),
    ("--rename-part", "DESIGN OLD NEW", design_validation.rename_part,
     "once a design's Name Bindings hold the rename of a goal or a step Objective from OLD to NEW, write NEW in the record's Name and in each of the plan's references to it, and list the lines of the plan still naming OLD; refuses a rename the bindings do not hold; leaves the Purpose, the steers, the bindings, the log and the Drafts as they stand"),
    ("--show-flaw-set", "DESIGN", design_archive.show_flaw_set,
     "list the design's flaw set, each finding a Settlement of its checks keeps as a design flaw or an implementation flaw, across every kind of check and every major version, as the reference a diagnosis's Flaw is keyed by, with its verdict; writes no file; the builder runs it as it diagnoses the design at the step back"),
    ("--show-part-references", "DESIGN NAME", design_dependencies.show_part_references,
     "list each part of a design naming or referring to one of its goals, cases, principles, Frame Outcomes, steps or step Objectives by its Name, in the order specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts gives a change; writes no file and decides nothing; the builder runs it as a steer, a settlement or a pass changes a part"),
    ("--show-validation", "DESIGN", design_archive.show_validation,
     "print a design document's stamped hash, its hash now, and whether it is validated, stale or never stamped"),
    ("--show-index-rows", "DESIGN", design_archive.show_index_rows,
     "list affected index rows through the specs root, including the complete directory for a missing index and both ends of moves. Check each directory's overview too. Writes no file"),
    ("--show-phase", "DESIGN", design_archive.show_phase,
     "list the reports of the current phase's record, with the number of Misses each holds and of all, and, over applied work, how many passes in a row over the current fixes each found a flaw; writes no file"),
    ("--stamp-design", "DESIGN", design_stamp_design.stamp_design,
     "validate for approval. With history, recover pending attempts before any new validation and record the result. Stamp only a passing design. Without history a current stamp with no reused research may stand"),
    ("--show-audit-choice", "DESIGN [SUB-SCOPE ...]", design_show_audit_choice.show_audit_choice,
     "show recommended targeted audits with their bases and any settled full code audit, then Standard and Deep. Show changed and required sub-scopes and the options for all specifications runs. Given sub-scopes, report each missing requirement. Writes no file. Returns 0 for success, 1 for an incomplete choice or 2 for a usage error"),
    ("--log-entry", "DESIGN KIND [FIELD=VALUE ...]", design_log.log_entry,
     "append a design log entry with its sequence number, UTC time and version. Checks take counts and version from their stamped reports at reports/<kind>/{n}.md. For audit-requested supply Audit, Audit Kind and an unused Audit Report. Every specs run (targeted, standard or deep) requires Settled Sub-scopes. For deep also supply Requested Readings. For code the choices are full and targeted. For audit-completed, audit-failed, audit-interrupted and audit-triaged supply Request=audit-requested-N. The script takes Audit and Audit Report from that request. A triage also takes Model, Effort and Led To. For audit-bypass supply Audit. Refuses invalid fields, out-of-order audit events, stale report stamps, malformed observations and work blocked by the design's state or dependencies. Runs no tests"),
    ("--check-handed-back", "REPORT", design_show_replacements.check_handed_back,
     "check a returned review or research report without writing it. Check the cold agent's parts, searches, findings and references. Check full readings and comparison-only assignments separately and show changed contributions before take-up. Tell a research report what it was pointed at and did not read"),
    ("--take-up-report", "REPORT", design_take_up_report.take_up_report,
     "take up a review's or a handed-off judgment's report its cold agent handed back, as working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow has it: the hand-back check run again, a report of research told what it was pointed at and did not read and, where the check passes, the report's Hand-back part written, a fingerprint of each part the cold agent wrote; where it reports, nothing is written and the report goes back to its cold agent"),
    ("--check-settled-report", "REPORT", design_take_up_report.check_settled_report,
     "check a check's report at its path in a design's folder once it is settled, by every check --stamp-settled-report makes of it as it validates the report: its form, its layout, its values holding places in their form, each finding settled once, each key naming a record, each Search's matches covered, each marked Finding anchored in the design, and its records covering what working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks has the script check of them; of a report a cold agent wrote it reads the builder's parts alone, holding each part that agent wrote to the fingerprint the take-up wrote of it and to nothing the design or the files have come to hold since; writes no file and runs no test, a self-review's report read with the Script Output --stamp-settled-report would write into it but for the tests' run; the builder runs it as often as it likes while settling, before it validates the report"),
    ("--stamp-settled-report", "REPORT", design_stamps.stamp_settled_report,
     "validate a check's settled report at its path in a design's folder: every check --check-settled-report makes of it, and, for a self-review over applied work, --check-tests run over the design's changes, its output written into the report's Script Output with the script checks'; where nothing is reported, write the report's stamp into its Settlement's Validated field, taking in, for such a self-review, the text of each file the design's changes hold; where anything is, write no stamp and clear one the report held; takes no report whose entry the log holds; the builder runs it once a check's settling ends, before it appends the entry through --log-entry"),
    ("--draft-admissions", "DESIGN OLD=NEW=BASIS ...", design_coverage.draft_admissions,
     "record a comparison for each new link. Use MAJOR:OLD for a repeated name. A retry with OLD=NEW preserves the existing grounds. List gaps for research"),
    ("--move-research", "DESIGN", design_coverage.move_research,
     "move this active design's inline assessments and reuse decisions into its folder, retaining their exact reading. Refuse conflicting evidence or another owner"),
    ("--write-assessed-areas", "DESIGN", design_coverage.write_assessed_areas,
     "write the Assessed Areas of a design's frame from the reports of its research and the earlier research it carries forward, in place of those the frame holds, the prose beside them kept: each area with a contributing verdict of its own, its combined Impact, and each contributing goal with its reports; leave out an area holding changes that an item of the Out of Scope or of the Impact on the Application Specs names; write `Not yet stated.` where no area is left; list each carried question still wanting research; refuses a design that is not in-progress; the builder runs it at framing, once its research is taken up"),
    ("--show-proposed-reach", "DESIGN REQUEST", _prospective.show_proposed_reach,
     "list assignment candidates, overlap with open work and unresolved references for proposed places. No writes. Limits return 1"),
    ("--show-decision-evidence", "DESIGN [PLACE]", _decisions.show_decision_evidence,
     "list approval evidence or earlier changes overlapping PLACE. No writes or judgments. Missing evidence returns 1"),
    ("--show-revision", "DESIGN REQUEST", _revisions.show_revision,
     "read the current revision and section names for a JSON request, or preview a new design. No writes"),
    ("--write-revision", "DESIGN REQUEST", _revisions.write_revision,
     "start a design or write complete authored parts from JSON. Save the prior bytes. Reject stale, overlapping or unauthorized parts before replacing the file"),
    ("--show-report-inputs", "REPORT", _report_inputs.show_report_inputs,
     "show the entry, version, settlement inputs and any trace questions. Answer fields are empty. Partial coverage returns 1. No writes"),
    ("--show-research", "DESIGN GOAL PLACE", design_briefs.show_research,
     "display evidence for one judgment, or use DESIGN @brief SELECTION to print a research brief for a JSON selection"),
    ("--show-fix-candidates", "DESIGN WORDING", design_evidence.show_fix_candidates,
     "list exact wording candidates across the steps and operative files for judgment. No writes. Unreadable files return 2"),
    ("--show-retired-wording", "DESIGN", design_evidence.show_retired_wording,
     "list each line in the operative files and every other file within the steps and required work holding a phrase the design's Retired Phrases record in whatever form it takes, outside its Stays Right, marking those outside the steps' bound, found by the search the skills share, over the files before a design's uncommitted changes while those are kept, the last commit's or, in a project without one, the copy's, and as they stand otherwise; the builder runs it at drafting"),
    ("--check-retired-wording", "DESIGN", design_evidence.check_retired_wording,
     "report each line of all files within the steps and required work holding a retired phrase in whatever form it takes outside its Stays Right, with its replacement, found by the search the skills share; the builder runs it at its self-review before the post-apply review"),
    ("--check-changes-outside-steps", "DESIGN", design_evidence.check_changes_outside_steps,
     "list each file changed against the files before the design's changes, those of the last commit or of the copy kept as the design first applied, outside the working files and the steps' bound, marking required work, the user's edits and the direct edits the log names; the builder runs it at its self-review before the post-apply review"),
    ("--restore-files", "DESIGN FILE ...", design_restore_files.restore_files,
     "in a project with no last commit, revert each file named from the design's copy: put it back as the copy holds it, or remove it where the copy lacks it, printing what became of each; refuses, writing nothing, where the project has a last commit, where the design keeps no copy, and where a file has not changed or a user-edit entry names it; the builder runs it where a rule has the design's changes reverted"),
    ("--check-audits", "DESIGN", design_check_audits.check_audits,
     "refuse a design until each audit owed since its last apply has its credit or an explicit user bypass: the audit of the specs where each judgment a targeted audit lists for the design's whole change, over its required sub-scopes, holds a good kept answer, whichever run gave it, at every depth, or stands unanswered in a report the user accepted; the code audit where each targeted run's evidence is complete for the Revision it read, the last run's current, and the runs' changes joined from where the design's change starts to the revision committed, with no gap or overlap between them, a run leaving judgments to a full code audit settled in this apply counted with that audit; the specs audit owed where it changed a file of a sub-scope an audit of the specs is given and the code audit where it changed code, its changes read as working-files/design-document/applying-and-committing.md § Applying and Committing has them read; keeps the list of the specs' judgments in the design's folder and writes no other file; the builder runs it before it brings the user the commit, or, with no version control, before the design becomes applied"),
    ("--prepare-assignment", "DESIGN-OR-REPORT", design_traces.prepare_assignment,
     "select the next unlogged self-review from DESIGN or resume REPORT. Write its independent assignment beside its report from the units it owes: those "
     "the apply touched for the first self-review, and for each pass the units whose digest differs from the one the "
     "last self-review's stamp keeps, those no reading has read as they stand"),
    ("--check-self-review", "DESIGN", design_traces.check_self_review,
     "refuse to let a post-apply review start, or the commit be offered or made, where the design's log, after its last apply entry, holds no self-review entry, or where the applied work holds a unit no reading has read as it stands, naming each, as rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review] and [Name: commit-offered-after-the-last-reading] have it; writes no file; the builder runs it before each post-apply review starts, as awaiting the commit is entered and as it acts on the user's approval of the commit"),
    ("--check-work", "DESIGN", design_check_work.check_work,
     "run the specs' and the code's script checks over the design's work, the files changed against the files before the design's changes, those of the last commit or of the copy kept as the design first applied, whatever they touch: each finding the scope holds now that it did not hold then, each tree by the checks as they stood in it, matched by its rule, its file and its message, its repeats counted, a matched finding on a line the change added reported too; then, apart, each candidate in the reach the builder zooms out to from what the change wrote, the places referring to it found by the search the skills share; where nothing kept those files, every finding the scope holds; writes no file; the builder runs it at its self-review, and the post-apply review runs it"),
    ("--check-tests", "[FILE ...]", design_check_tests.check_tests,
     "select and run script tests and check their placement and coverage. Verify eligible passes against their original JUnit output. A fresh run or a later attempt can require a rerun. Combine selected results in report.xml and list the scripts and changes they cover. With no files, use the audit assignment when SPEC_OF_RECORD_AUDIT_REPORT is set, otherwise changes since the last commit, or the saved apply copy without a commit, or all files without either. Exclude working files and include deletions. Refuse an explicit working file or unknown path. Fail on a failed case, unavailable suite or check problem. Applied self-review stamping runs this check over the design's changes"),
    ("--show-test-coverage", "", design_actions.show_test_coverage,
     "show, for every script of the skills, each action it states and each Script Check it carries out that no test holds where it passes, or none where it reports, a script holding no tests among them, and say of a script stating no actions in the form the tests' rule gives that its actions cannot be read; runs no test and fails nothing for what it shows"),
    ("--show-test-times", "", design_actions.show_test_times,
     "show each test of the last run of the tests with its result and its time, the slowest first, read from the run's report; refuses where no report in the registered schema stands"),
    ("--refresh-links", "ROOT", design_refresh_links.refresh_links,
     "write and refresh the link every reference in a file a person reads on GitHub carries, README.md, the files under docs/ and every spec but specs/AGENTS.md; the apply runs it once the text its steps call for is written; reads the repository holding the current directory unless given a root"),
    ("--check-constructs", "FILE", design_evidence.check_constructs,
     "run the construct checks on a file in scope, the file's constructs as the audit checks them, the specs alone, since a design's Drafts are checked by --check-design; candidates are listed apart; the builder runs it on the applied files at its self-review at the apply"),
    ("--show-cycle-line-changes", "DESIGN [MOVES]", design_evidence.cycle_reading,
     "show what a Refactor and Refine cycle over existing specs changed since the commit recorded in Scope, or since its copy was kept in a project with no last commit, with optional JSON pairs of old and new addresses for sources and references: lines now repeated, lost and new, each with the files holding it; decides nothing; run from the project's root on a tree with the cycle's changes applied"),
)


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § What a Run Exits With
def main(argv, plans=design_evidence.PLANS):

    design_evidence.PLANS = plans
    parser = argparse.ArgumentParser(prog=Path(argv[0]).name, description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    for flag, metavar, _, help_text in FLAGS:
        # a flag given more than once runs once for each value it is given
        if flag in ("--check-workstack", "--show-workstack"):
            parser.add_argument(flag, metavar=metavar, nargs="?", const=design_evidence.PLANS, action="append", help=help_text)
        elif flag == "--show-open-questions":
            parser.add_argument(flag, metavar=metavar, nargs="?", const="", action="append", help=help_text)
        elif flag in ("--refresh-links", "--show-authoring-skills"):
            parser.add_argument(flag, metavar=metavar, nargs="?", const=".", action="append", help=help_text)
        elif flag in ("--show-cycle-line-changes", "--show-decision-evidence", "--free-design", "--log-entry", "--show-audit-choice", "--draft-admissions", "--restore-files"):
            parser.add_argument(flag, metavar="ARG", nargs="+", action="append", help=metavar + ": " + help_text)
        elif flag == "--check-tests":
            parser.add_argument(flag, metavar="FILE", nargs="*", action="append", help=help_text)
        elif " " in metavar:
            labels = tuple(metavar.split())
            parser.add_argument(flag, metavar=labels, nargs=len(labels), action="append", help=help_text)
        elif not metavar:
            # an action taking no value
            parser.add_argument(flag, action="append_const", const="", help=help_text)
        else:
            parser.add_argument(flag, metavar=metavar, action="append", help=help_text)
    args = vars(parser.parse_args(argv[1:]))
    chosen = [(run, value) for flag, _, run, _ in FLAGS for value in args[flag[2:].replace("-", "_")] or []]
    if not chosen:
        parser.print_usage(sys.stderr)
        return 2
    result = 0
    for run, value in chosen:
        try:
            status = run(value)
        except (design_evidence.CanonTableError, design_evidence.UndeclaredScope, design_evidence.ResearchError) as error:
            print(error, file=sys.stderr)
            status = 1
        result = max(result, status)
    return result

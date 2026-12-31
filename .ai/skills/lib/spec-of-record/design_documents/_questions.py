"""Questions for design documents."""

import design_evidence
from . import _causes as design_causes
from . import _check_citations as design_check_citations
from . import _check_form as design_check_form
from . import _entries as design_entries
from . import _goals_searched_problems as design_goals_searched_problems
from . import _launches as design_launches
from . import _lineage as design_lineage
from . import _migrations as design_migrations
from . import _scope_holding_sub_scopes_alone as design_scope_holding_sub_scopes_alone
import follow_ups
from pathlib import Path
from pathlib import PurePosixPath
import spec_text
import json
import re
import sys


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def design_problems(design, approval=None, *, for_review=False, shown=None):
    """Check the document and the research supporting its current validation stage.
    Include earlier reports reached through Question Links. Report unreadable declarations as validation problems.
    shown, where given, takes what the builder is told of the research and nothing waits on."""
    name, fields, _, text = design_evidence.read_design(design)
    text = design_evidence.review_text(text)
    found = design_check_form.check_form(design) + design_entries.steer_table_problems()
    found += [(name, p) for p in design_lineage.lineage_problems(design, text)]
    # over the research reports the validation review reads, of a design not yet approved alone: once the plan is
    # approved the frame is frozen and the files come to hold the apply's writing, so research taken in from then on
    # is held as the entry of the round taking it in is appended
    approved = dict(fields).get("Status") in ("approved", "applying", "complete")
    if not approved:
        entries = design_evidence.log_entries(text)
        read_ = design_evidence.research_indexes(design, entries, design_evidence.read_entries(entries, design_evidence.steer_changes(text), design))
        found += [(name, "%s (%s)" % (msg, rule)) for rule, msg in
                  design_causes.union_coverage_problems(design_evidence.repo_root(), design, text, entries, among=read_, approval=approval, shown=shown)
                  + design_goals_searched_problems.goals_searched_problems(design_evidence.repo_root(), design, text, entries, among=read_)]
    found += [(name, p) for p in item_citation_problems(text) + design_launches.activity_problems(design.resolve(), text, for_review=for_review)]
    if not approved:
        found += [(name, "its design frame's %s is not yet stated" % p) for p in design_evidence.FRAME if design_scope_holding_sub_scopes_alone.not_stated(design_evidence.frame_parts(text).get(p))]
        if (design_evidence.section(text, "Design Goals") or "").strip() == design_evidence.NOT_YET_STATED:
            found.append((name, "its design goals are not yet stated"))
        if design_evidence.review_stage(text) == "drafting":
            found.append((name, "current drafting completion missing or unknown"))
        if design_evidence.review_stage(text) != "proposal" and (design_evidence.section(text, "Design Plan Steps") or "").strip() == design_evidence.NOT_YET_DRAFTED:
            found.append((name, "its steps are not yet drafted"))
    return found


# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back
def standing_sent_back(text):
    """Whether a design stands sent back from its last apply, whose changes the project keeps until it applies again
    or is abandoned."""
    entries = design_evidence.log_entries(text)
    return (any(e[0] == "apply" for e in entries) and not design_evidence.over_applied(entries) and not design_evidence.is_applying(text)
            and dict(design_evidence.opening_fields(design_evidence.header_text(text))).get("Status") != "abandoned")


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read
# @canon-spec specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft
def check_cited_headings(proposal):
    """--check-cited-headings: each heading a proposal refers to resolved against the files as they stood before its
    apply. Those are the files as they stand, or, while the design is applying or a send-back's changes stand kept in
    the project, its own or another design's, the files before the design's changes. A design sent back has each Area its
    current major version's research assessed read among its references; -> 1 where one is broken, 2 where none is
    referred to."""
    root, kept, extra = Path.cwd(), (), ""
    if Path(proposal).is_file() and design_evidence.is_design(Path(proposal)):
        root = design_evidence.repo_root()
        text = spec_text.read(Path(proposal)).replace("\r\n", "\n")
        text = design_evidence.review_text(text)
        entries, rebuilding = design_evidence.log_entries(text), standing_sent_back(text)
        writing = (design_evidence.is_applying(text) or rebuilding
                   or any(standing_sent_back(t) for _, _, _, t in design_evidence.read_designs(Path(proposal).resolve().parent)))
        kept = tuple(design_evidence.uncommitted_changes(root)) if writing else ()
        if kept and rebuilding:
            extra = "\n".join(a.get("Area", "") for i in design_evidence.read_entries(entries, design_evidence.steer_changes(text), Path(proposal))
                              for a in design_evidence.load_report(Path(proposal), entries[i][0], entries[i][1])["records"]["Read Assessments"])
    try:
        results = design_check_citations.check_citations(proposal, root, kept, extra)
        if design_evidence.is_design(Path(proposal)) and any(d.get("selector") for step in design_evidence.read_steps(text) or [] for d in step["drafts"]):
            for problem in design_migrations.draft_problems(proposal, text, root):
                results.append((False, str(proposal), "keyed Draft", problem))
    except OSError as exc:
        sys.stderr.write("cannot read proposal: %s\n" % exc)
        return 2
    if not results:
        sys.stderr.write("no cross-file references found\n")
        return 2
    print("== check-cited-headings")
    width, failed = max(len(p) for _, p, _, _ in results), 0
    for ok, path, target, note in results:
        if not ok:
            failed += 1
        print("%-9s %-*s  § %s" % ("ok" if ok else "BROKEN", width, path, target))
        if note:
            print("%s\\- %s" % (" " * 10, note))
    print("%d reference%s, %d broken\n" % (len(results), "" if len(results) == 1 else "s", failed))
    return 1 if failed else 0


def check_design_form(value):
    design = design_evidence.design_file(value)
    return 2 if design is None else design_evidence.report("check-design-form " + design.stem, design_check_form.check_form(design))


def check_scope_of_steps(value):
    """--check-scope DESIGN: the places the design's steps' What names against the bound of its Scope; -> 1 where one
    lies outside it, 0 where none does, 2 where the design is not found."""
    design = design_evidence.design_file(value)
    return 2 if design is None else design_evidence.report("check-scope " + design.stem, design_evidence.check_scope(design, Path.cwd()))


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def item_citation_problems(text):
    """The Out of Scope check a design's record is held to: each item of the design's Out of Scope, a list item opening
    at the line's start, names a steer of its Steering Decisions whose Changes holds `Out of Scope item`, read of this
    design alone. Of the working files, it names by path the one its work goes to and no other: another design in a
    plans folder, or the list of follow-ups."""
    changes, own = design_evidence.steer_changes(text), dict(design_evidence.opening_fields(design_evidence.header_text(text))).get("Name", "")
    out = []
    for item in re.split(r"(?m)^- ", design_evidence.section(text, "Out of Scope") or "")[1:]:
        lead = item.split("\n")[0].strip()[:80]
        if not any(design_evidence.OUT_OF_SCOPE_ITEM in design_evidence.changes_parts(changes.get(n.strip())) for n in design_evidence.STEER_CITED.findall(item)):
            out.append("its Out of Scope item %s names no steer whose Changes holds `%s`" % (lead, design_evidence.OUT_OF_SCOPE_ITEM))
        # the design's own path, as an item may name its steer by it, names no other file
        named_files = list(dict.fromkeys(p for p in design_evidence.what_paths(item) if design_evidence.is_working_file(p)
                                         and not (design_evidence.a_design(p) and PurePosixPath(p).stem == own)))
        taking = [p for p in named_files if p == follow_ups.PATH.as_posix() or design_evidence.a_design(p)]
        out += ["its Out of Scope item %s names the working file %s, to which no work goes" % (lead, p)
                for p in named_files if p not in taking]
        if len(taking) > 1:
            out.append("its Out of Scope item %s names %s, where its work goes to one" % (lead, " and ".join(taking)))
    return out


def activity_fields(subject, value=None):
    data = {"subject": subject}
    if value is not None:
        data["value"] = value
    return [(design_evidence.ACTIVITY, json.dumps(data, ensure_ascii=False, separators=(",", ":")))]


def launch_stage(entries, assignment):
    """A returning report answers the assignment it received, even after withdrawal."""
    stopped = set()
    for kind, _, fields in reversed(entries):
        if kind == "review-stopped":
            stopped.add(design_evidence.activity_data(fields).get("subject"))
        elif (kind == "review-started" and fields["Entry"] not in stopped
              and design_evidence.activity_data(fields).get("subject") == assignment):
            return fields.get(design_evidence.BASIS, "").partition(":")[0] or None
    return None

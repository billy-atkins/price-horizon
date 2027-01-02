"""Take up report for design documents."""

import design_evidence
from . import _publication
from . import _actions as design_actions
from . import _cold_parts_problems as design_cold_parts_problems
from . import _comparisons as design_comparisons
from . import _settlement as design_settlement
from . import _show_replacements as design_show_replacements
from pathlib import Path
import spec_text
import sys


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def take_up_report(value):
    """--take-up-report REPORT: the builder takes up a review's or a handed-off judgment's report its cold agent handed
    back. The hand-back check is run again and a report of research is told what it was pointed at and did not read.
    Where the check passes, the report's Hand-back part is written, a fingerprint of each part the cold agent wrote.
    A research report already taken up and not yet settled is held to those fingerprints instead, its replacements shown and nothing
    written; -> 0 where the report is taken up, now or before, 1 where it reports, writing nothing, 2 for a usage error."""
    root = design_evidence.repo_root()
    found = design_actions.report_of(value) if Path(value).is_file() else None
    if found is None or found[1] not in design_evidence.REVIEWS + (design_evidence.JUDGMENT,):
        sys.stderr.write("--take-up-report takes a review's or a handed-off judgment's report at its path in a design's "
                         "folder, .ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    original = Path(value).read_bytes()
    design_bytes = design.read_bytes()
    text = original.decode("utf-8").replace("\r\n", "\n").rstrip("\n")
    existing = design_evidence.read_report(text)
    design_text = design_evidence.effective_text(design)
    if kind == design_evidence.JUDGMENT and design_evidence.research_report(existing) and design_evidence.HAND_BACK in dict(existing["parts"]):
        problems = design_cold_parts_problems.cold_parts_problems(existing, kind)
        if not problems and "Settlement" not in dict(existing["parts"]):
            design_show_replacements.show_replacements(design, design_text, existing, design_evidence.rel_to(value, root))
            return design_evidence.report("take-up-report " + design_evidence.rel_to(value, root), [])
    problems = design_show_replacements.handed_back_problems(root, design, kind, n, value, design_text, existing)
    if problems:
        return design_evidence.report("take-up-report, not taken up " + design_evidence.rel_to(value, root), problems)
    candidate = existing
    if candidate["records"]["Read Assessments"] or candidate["records"][design_evidence.COMPARISONS]:
        try:
            design_show_replacements.show_replacements(design, design_text, candidate, design_evidence.rel_to(value, root))
        except (OSError, ValueError) as exc:
            return design_evidence.report("take-up-report, not taken up " + design_evidence.rel_to(value, root), [(design_evidence.CAUSE_RULE, str(exc))])
    kept = design_evidence.kept_changes(root, design_text) if kind == design_evidence.JUDGMENT else []
    if kind == design_evidence.JUDGMENT:
        for line in design_actions.left_unread(root, candidate, design_evidence.rel_to(design, root), kept):
            print(line)
    if spec_text.read(Path(value)).replace("\r\n", "\n").rstrip("\n") != text or design_evidence.effective_text(design) != design_text:
        return design_evidence.report("take-up-report", [(design_evidence.CAUSE_RULE, "inputs changed during take-up")])
    hand_back = design_cold_parts_problems.hand_back_part(text, kind, root, kept)
    if kind == design_evidence.JUDGMENT and design_evidence.modern_research(candidate):
        try:
            key = design_comparisons.check_research_return(design, design_evidence.rel_to(value, root), candidate, publish=True)
        except (OSError, ValueError) as exc:
            return design_evidence.report("take-up-report, not taken up " + design_evidence.rel_to(value, root), [(design_evidence.CAUSE_RULE, str(exc))])
        hand_back.append("- Research inputs = " + key)
    after = text + "\n\n" + "\n".join(hand_back) + "\n"
    _publication.publish(design, Path(value), original, _publication.original_lines(original.decode("utf-8"), after),
                         [(design, design_bytes)])
    return design_evidence.report("take-up-report " + design_evidence.rel_to(value, root), [])


def check_settled_report(value):
    """--check-settled-report REPORT: a check's report at its path in a design's folder, once settled, held to every
    check --stamp-settled-report holds it to as it validates the report, a self-review's not yet logged read with the
    Script Output it would write into it but for the tests' run; writes no file and runs no test; -> 1 where it
    reports, 0 where it reports nothing, 2 for a usage error."""
    root = design_evidence.repo_root()
    found = design_actions.report_of(value) if Path(value).is_file() else None
    kinds = design_evidence.log_type()[2]
    if found is None or not design_evidence.report_fields(kinds.get(found[1], ())):
        sys.stderr.write("--check-settled-report takes a check's report at its path in a design's folder, "
                         ".ai/tmp/<skill-name>/<design>/reports/<kind>/{n}.md: %s\n" % value)
        return 2
    design, kind, n = found
    text = design_evidence.read_design(design)[3]
    # a self-review's report read with the Script Output its validation would write into it, unless the log holds its
    # entry
    logged = any(k == kind and m == n for k, m, _ in design_evidence.log_entries(text))
    output = design_show_replacements.self_review_output(root, design, text) if kind == "self-review" and not logged else None
    problems, _ = design_settlement.entry_report_problems(root, design, text, kind, n, script_output=output)
    if problems:
        problems = design_evidence.returned_report(root, design, kind, n, Path(value)) or problems
    return design_evidence.report("check-settled-report " + design_evidence.rel_to(value, root), problems)

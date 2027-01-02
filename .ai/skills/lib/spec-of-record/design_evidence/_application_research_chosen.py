"""Application research chosen for design documents."""

from . import _content_hash as design_content_hash
from . import _forms as design_forms
from . import _handback as design_handback
from . import _over_applied as design_over_applied
from . import _part_span as design_part_span
from . import _report_fields as design_report_fields
from . import _research_view as design_research_view
from . import _review_evidence as design_review_evidence
from . import _vocabulary as design_vocabulary
from . import _what_paths as design_what_paths
from . import _workstack as design_workstack
import record_types
import spec_text
import reading


# the script checks of research the design script carries out, by the rules naming them
CAUSE_RULE = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]"
RESEARCH_COVERS_RULE = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]"

# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict
# the field a Goal Verdict names the cause of assessing an area again in
ASSESSED_AGAIN_FOR = "Assessed Again For"


def earlier_paths(rep):
    """-> the paths of the reports a report's Settlement lists in its Earlier Reports."""
    value = next((record_types.value_of(f) for f in rep["blocks"].get("Settlement", []) if f["key"] == "Earlier Reports"), "")
    return {p[0] for p in design_report_fields.place_list(value)}


def research_report(rep):
    return bool(rep["records"].get("Read Assessments") or rep["records"].get(design_what_paths.COMPARISONS) or
                any(f["key"] == "Assignments" for f in rep["blocks"].get("Reading", [])))


def research_indexes(design, entries, among):
    """-> the indexes among `among` of the `handed-off-judgment` entries whose reports hold Read Assessments, research."""
    indices = []
    for i in among:
        kind, n, _ = entries[i]
        if kind == design_report_fields.JUDGMENT:
            rep = design_over_applied.load_report(design, kind, n)
            if research_report(rep):
                indices.append(i)
    return indices


def assessment_verdicts(assessment):
    """Older joint reasons require explicit attribution before they can supply a goal's verdict."""
    verdicts = assessment.get("Verdicts")
    if isinstance(verdicts, list):
        return [v for v in verdicts if isinstance(v, dict)]
    goals = design_research_view.names_of_text(assessment.get("Goals", ""))
    return [dict(assessment, Goal=goals[0])] if len(goals) == 1 else []


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def kept_verdicts(rep):
    """-> [(area, verdict)] of a report's Read Assessments, in its order, each verdict the research is read with. A
    verdict of a report taken up, its Hand-back holding the fingerprints of its parts, that holds a Context or a Search
    Evidence and whose Area the Hand-back holds no evidence of is passed over: no text was kept to tell whether what it
    judged still stands, so it is no effective verdict and its place is still owed one. A report not yet taken up, and
    a verdict written before the take-up kept evidence, are read as they stand."""
    marks = design_handback.evidence_marks(rep) if design_handback.fingerprinted(design_handback.part_texts(rep["text"])) else None
    out = []
    for assessment in rep["records"]["Read Assessments"]:
        area = design_report_fields.place_of(assessment.get("Area", ""))
        for verdict in assessment_verdicts(assessment):
            if (marks is not None and area and not marks.get(area)
                    and ("Context" in verdict or "Search Evidence" in verdict)):
                continue
            out.append((area, verdict))
    return out


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def researched_areas(design, entries, among):
    """-> the Area of each verdict the research is read with, of the handed-off judgments' reports among the entries
    given by their indexes, in their order. A verdict kept_verdicts passes over gives no Area, so a place only such a
    verdict judged is not counted as assessed where a round is settled."""
    return [area for k, m, _ in (entries[i] for i in among) if k == design_report_fields.JUDGMENT
            for area, _ in kept_verdicts(design_over_applied.load_report(design, k, m)) if area]


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § The Research Read Together
def coverage_due(design, kind, entries):
    """Whether the entry of a check of this kind, appended after these, sits where the binding research is read
    together: the builder's first check after research is taken in, other than a handed-off judgment's, a round whose
    settling took research in after the plan's last approval among them."""
    checks = {k for k, fs in design_forms.log_type()[2].items() if design_forms.report_fields(fs)}
    if kind == design_report_fields.JUDGMENT or kind not in checks:
        return False
    research = research_indexes(design, entries, design_content_hash.binding(entries, design))
    last_other = max((i for i, e in enumerate(entries) if e[0] in checks and e[0] != design_report_fields.JUDGMENT), default=-1)
    return bool(research) and research[-1] > last_other


def modern_research(rep):
    """Assignments identify the research form even in a search-only share with no hits."""
    return any(f["key"] == "Assignments" for f in rep["blocks"].get("Reading", []))
GOALS_SEARCHED_RULE = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]"

# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
APPLICATION_SCOPES = (spec_text.APPLICATION_SPECS, spec_text.CODE)


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def application_research_chosen(design_text):
    """-> (chosen, [message]): whether the user chose to research the application, a canon design's Impact on the
    Application Specs naming a steer it holds whose Changes holds `application research`, and each steer the record's
    checks refuse: one the Impact names that the Steering Decisions do not hold, or whose Changes holds no `application
    research`, and one whose Changes holds that value that the Impact does not name. A design of any Scope but
    canon-specs is read as choosing, its bound the table's for its Scope whatever it chose."""
    if design_workstack.design_scope_of(design_text) != spec_text.CANON_SPECS:
        return True, []
    changes, chosen, refused = design_vocabulary.steer_changes(design_text), False, []
    impact = design_part_span.section(design_text, design_vocabulary.IMPACT) or ""
    name = dict(design_forms.opening_fields(design_forms.header_text(design_text))).get("Name")
    own = f".ai/plans/design-specs/{name}.md"
    cited = []
    for span in reading.SPAN.finditer(impact):
        address = span.group(0).strip("` ")
        match = design_review_evidence.STEER_CITED.search(address)
        if match and address[:match.start()].strip() in ("", own):
            cited.append(match[1].strip())
    for name in sorted(set(n for n, c in changes.items() if design_vocabulary.APPLICATION_RESEARCH in design_vocabulary.changes_parts(c)) - set(cited)):
        refused.append("its Steering Decisions hold the steer %s, whose Changes holds `%s`, which its %s does not name"
                       % (name, design_vocabulary.APPLICATION_RESEARCH, design_vocabulary.IMPACT))
    for name in cited:
        if name not in changes:
            refused.append("its %s names the steer %s, which its Steering Decisions do not hold" % (design_vocabulary.IMPACT, name))
        elif design_vocabulary.APPLICATION_RESEARCH not in design_vocabulary.changes_parts(changes[name]):
            refused.append("its %s names the steer %s, whose Changes holds no `%s`" % (design_vocabulary.IMPACT, name, design_vocabulary.APPLICATION_RESEARCH))
        else:
            chosen = True
    return chosen, refused

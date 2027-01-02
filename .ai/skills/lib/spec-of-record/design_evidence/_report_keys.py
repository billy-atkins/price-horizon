"""Report keys for design documents."""

from . import _application_research_chosen as design_application_research_chosen
from . import _canon_table_error as design_canon_table_error
from . import _assignments as design_assignments
from . import _changes as design_changes_module
from . import _checklist as design_checklist
from . import _forms as design_forms
from . import _vocabulary as design_vocabulary
from . import _findings as design_findings
from . import _judgments as design_judgments
from . import _over_applied as design_over_applied
from . import _read_report as design_read_report
from . import _report_fields as design_report_fields
from . import _step_form as design_step_form
from . import _workspace as design_workspace
from ._with_version import APPLYING_COPY
from . import _workstack as design_workstack
from pathlib import Path
import spec_text
import re
import sys


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
def key_problems(rep, ctx, named, handed_back=False):
    """-> [(rule, message)]: each key the report refers to that names no record.

    Read in this report by its key alone: a Finding a Settlement settles, the Cause it lies in and the Search a Proposed
    Change names. Read in the design: the step a Settlement's Carried By names. Named with its report: each Lands On
    other than `none`, a Finding's or a Settlement's, naming a Cause or a Settlement; the Cause a Cause continues; and
    each record any other reference to a report in the design's folder names. The report so named is this one, one an
    entry of the design's current major version names, or one this report's Earlier Reports names.

    As the report is handed back, before the builder's Settlement names its Earlier Reports, a reference to a report
    standing in the design's folder that no entry names yet, the round being settled, is read from that report;
    settling holds it to the Earlier Reports. A key a cold agent named is held as its report is handed back and as it
    is taken up, and by no check after: each line ctx["taken_up"] gives is passed over."""
    recs, out, taken_up = rep["records"], [], ctx["taken_up"]
    keys = lambda part, field: {r.get(field) for r in recs[part]}
    settling, causing = ctx["rule"]("Settlement"), ctx["rule"]("Causes")
    for s in rep["settlements"]:
        where = "Settlement %s" % s.get("Settlement", "")
        out += [(settling, "%s settles %s, which no Finding of the report is" % (where, k))
                for k in design_judgments.settled_findings(s) if k not in keys("Findings", "Finding")]
        if "Cause" in s and design_report_fields.place_of(s["Cause"]) is None and s["Cause"] not in keys("Causes", "Cause"):
            out.append((settling, "%s names a Cause the report does not hold: %s" % (where, s["Cause"])))
        if s.get("Carried By", "").strip() not in ("", "none") \
                and s["Carried By"].strip() not in set(step_lines(ctx["design_text"]).values()):
            out.append((settling, "%s is carried by a step the design does not hold: %s" % (where, s["Carried By"])))
    # each Lands On, a Finding's as it is handed back and a Settlement's as it is settled, `none` or naming a Cause or a
    # Settlement by its report and its key
    for rule, one, rec in [(ctx["rule"]("Findings"), "Finding %s" % f.get("Finding", ""), f) for f in recs["Findings"]
                           if f["_line"] not in taken_up] \
            + [(settling, "Settlement %s" % s.get("Settlement", ""), s) for s in rep["settlements"]]:
        value = rec.get(design_report_fields.LANDS_ON, "").strip()
        if not value or value.strip("`") == "none":
            continue
        if design_report_fields.place_of(value) is None:
            out.append((rule, "%s lands on an earlier change not named with its report: %s" % (one, value)))
        elif not design_findings.is_change(design_report_fields.place_of(value)):
            out.append((rule, "%s lands on %s, which is neither a Cause nor a Settlement" % (one, value)))
    for c in recs["Causes"]:
        if "Continues" in c and design_report_fields.place_of(c["Continues"]) is None:
            out.append((causing, "Cause %s continues a Cause not named with its report: %s" % (c.get("Cause", ""), c["Continues"])))
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict) and "Search" in change and change["Search"] not in keys("Searches", "Search"):
                out.append((causing, "Cause %s's Proposed Change names a Search the report does not hold: %s" % (c.get("Cause", ""), change["Search"])))
    reports = dict(named, **{ctx["report_rel"]: rep})
    # a report its Earlier Reports names stands in the design's folder, its entry of an earlier major version or, for the
    # round a report of research waits on, not yet made
    for path in design_application_research_chosen.earlier_paths(rep) - set(reports):
        if path.startswith(ctx["folder"]) and (Path(ctx["root"]) / path).is_file():
            reports[path] = design_read_report.read_report(spec_text.read(Path(ctx["root"]) / path))
    cited = [p for i, line in enumerate(spec_text.strip_fences(rep["text"]).split("\n")) if i not in taken_up for p in design_report_fields.cited_places(line)]
    for place in cited:
        path, part, selector = place
        if not path.startswith(ctx["folder"]) or not part or not selector or ": " not in selector:
            continue
        key, value = selector.split(": ", 1)
        held = reports.get(path)
        if held is None and handed_back and (Path(ctx["root"]) / path).is_file():
            # the round being settled, its report handed back while its entry waits on the settling's end; the
            # report's Earlier Reports, the builder's part, does not exist yet to name it
            held = reports[path] = design_read_report.read_report(spec_text.read(Path(ctx["root"]) / path))
        if held is None:
            out.append((design_report_fields.FORM_RULE, "it names %s, in a report no entry of the design's current major version names, nor its Earlier Reports" % design_report_fields.cite(place)))
        elif not any(r.get(key) == value for r in (held["settlements"] if part == "Settlement" else held["records"].get(part, []))):
            out.append((design_report_fields.FORM_RULE, "it names %s, a record that report does not hold" % design_report_fields.cite(place)))
    return out


def step_lines(design_text):
    """-> {0-based line: the Name of the design's step holding it}."""
    out = {}
    for step in design_step_form.read_steps(design_text) or []:
        if step["item"]["fields"]:
            out.update({n: step["name"] for n in step["lines"] + [n for ob in step["objectives"] for n in ob["lines"]]})
    return out


def line_places(path, text, steps=None):
    """-> each 0-based line's place: in a design's step, that step; in a Markdown file, the section holding it; else, or
    before a file's first section, the file."""
    holding = {}
    if path.endswith(".md"):
        for lineage, (h, end) in spec_text.sections(text).items():
            holding.update({n: lineage for n in range(h, end)})
    steps = steps or {}
    return lambda n: (path, "Design Plan Steps", "Name: " + steps[n]) if n in steps else (path, holding.get(n), None)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed
def design_changes(root, design_text, folder=None):
    """-> the paths of a design's changes, read the one way: with version control, the files changed against the last
    commit, a file added, edited or removed, the untracked files among them; with none, changes since any saved comparison together with the files and directories its
    steps' What names, a directory read in place of the files created under it, and the places its required-work, direct-edit and
    user-edit entries log."""
    import constructs
    from ._drafts import draft_decision_table
    changed = design_workspace.git_change_paths(root)
    saved = comparison_marker(root, design_text, folder) if changed is None else None
    table = draft_decision_table("The Files a Design Changed",
                                 "specs/methodology/working-files/design-document/applying-and-committing.md", 3)
    choice = constructs.evaluate(*table, ["Differences", "Declarations"], {
        "Commit?": changed is not None, "Saved copy?": saved is not None, "Read by a script?": True})
    paths = declared_design_changes(design_text, root) if choice["Declarations"] == "directories" else set()
    source = choice["Differences"]
    if source == "commit":
        paths.update(changed)
    elif source == "saved copy":
        paths.update(design_checklist.files_at(root, saved.read_text(encoding="utf8").strip()))
    elif source != "none":
        raise ValueError("unknown file comparison: " + source)
    elif apply_begun(design_text):
        print("No saved comparison or version control. Only the declared places are available.", file=sys.stderr)
    return paths


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
def comparison_marker(root, text, folder=None):
    """Find the first apply's comparison before considering an older design's per-apply copy."""
    if folder is None:
        header = dict(design_forms.opening_fields(design_forms.header_text(text)))
        name = header.get("Name", "").strip("`")
        if not name or Path(name).name != name or name in (".", ".."):
            return None
        skill = design_vocabulary.CODE_PLANS if header.get("Scope", "").strip("`") == spec_text.CODE else "design-specs"
        folder = Path(root) / spec_text.SCRATCH_SPACE / skill / name
    for copy in (folder / "tests" / "evidence" / "before-apply", folder / APPLYING_COPY):
        marker = copy / design_assignments.KEPT_REVISION
        if marker.is_file():
            return marker
    return None


def declared_design_changes(design_text, root):
    """File and directory scope available from the design without a commit: the paths its steps' What names, and the
    places its required-work, direct-edit and user-edit entries log."""
    paths = set(design_changes_module.step_places(design_text))
    entries = design_over_applied.log_entries(design_text)
    required, errors = design_workstack.required_paths(design_text, entries, root)
    if errors:
        raise ValueError("; ".join(errors))
    paths.update(required)
    paths |= {place.split(" § ")[0].strip().strip("`") for kind, _, f in entries
              if kind in ("direct-edit", "user-edit") for place in f.get("Places", "").split(";") if place.strip()}
    return {p.rstrip("/") for p in paths if p}


def apply_begun(design_text):
    """Whether a design's apply has begun: its log holds an `apply` entry, or its Status is applying or complete."""
    status = re.search(r"^\*\*Status:\*\*\s*(\S+)", design_text, re.M)
    return any(k == "apply" for k, _, _ in design_over_applied.log_entries(design_text)) or bool(status and status.group(1) in ("applying", "complete"))


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def design_files(root, design_text):
    """-> the files a design's sub-scopes are read from: each file or directory its steps' What names and, once its
    apply has begun, each file its apply changed, read as design_changes reads them; the working files aside, which no
    design changes."""
    files = {p.rstrip("/") for p in design_changes_module.step_places(design_text) if p.rstrip("/")}
    if apply_begun(design_text):
        files |= design_changes(root, design_text)
    return sorted(p for p in files if not design_workstack.is_working_file(p))


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def design_sub_scopes(root, design_text, tree=None):
    """-> {sub-scope: [file]}: the design's sub-scopes, each with the files of the design's lying in it, as the tree
    of scopes places each file for a design's change under the design's Scope, a served file in the sub-scopes it
    serves alone and a file no scope names in `other`."""
    tree = tree or spec_text.scope_tree(root)
    scope, out = design_workstack.design_scope_of(design_text), {}
    for path in design_files(root, design_text):
        for s in tree.sub_scopes_of(path, scope or spec_text.OTHER):
            out.setdefault(s, []).append(path)
    return {s: out[s] for s in tree.leaves() if s in out}


def settled_list(value):
    """-> the sub-scopes a value settles, its semicolon-separated items, or each given alone."""
    items = value if isinstance(value, (list, tuple, set)) else str(value or "").split(";")
    return [s.strip().strip("`") for s in items if s.strip().strip("`")]


def left_out(required, settled):
    """-> each required sub-scope the settled ones leave out, in the required order."""
    return [s for s in required if s not in set(settled)]

# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
# the home of the table giving the further sub-scopes a design's audit of the specs is offered, and the title of its section
AUDIT_CHOICE_HOME = ("specs/methodology/design-workflow/designs-reviews.md", "The Sub-scopes of a Design's Audit")


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def audit_choice_table():
    """-> (the Decision Table's fields, rows, conditions, outcome column, {condition: the leaf it asks of}) giving the
    further sub-scopes a design's audit of the specs is offered, read from the canon beside the script. A canon holding
    no such table, or a condition whose question names no leaf, stops the action: CanonTableError."""
    import constructs
    body = spec_text.section_at_level(spec_text.canon_texts().get(AUDIT_CHOICE_HOME[0], ""), AUDIT_CHOICE_HOME[1], 4) or ""
    asks = {q.strip(): leaf for q, leaf in re.findall(r"^- \*\*([^*]+?)\*\*\s*Whether (?:one lies in )?`([^`]+)`", body, re.M)}
    for _, name, fields, tables, _ in constructs.declarations(spec_text.strip_fences(body), spec_text.sections(body)):
        if name != "Decision Table" or not tables:
            continue
        values = dict((k, v) for _, k, v in fields)
        conditions = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
        header = tables[0]["header"]
        outcome = next((c for c in header if c not in conditions), None)
        rows = [dict(zip(header, cells)) for _, cells in tables[0]["rows"] if len(cells) == len(header)]
        unread = [c for c in conditions if c not in asks]
        if unread:
            raise design_canon_table_error.CanonTableError("%s § %s: the question of %s names no leaf in the words this script reads: Whether `leaf`, "
                                  "or Whether one lies in `leaf`" % (*AUDIT_CHOICE_HOME[:2], ", ".join(unread)))
        return values, rows, conditions, outcome, asks
    raise design_canon_table_error.CanonTableError("%s § %s holds no Decision Table" % AUDIT_CHOICE_HOME[:2])


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit
def audit_choice(root, design_text):
    """-> ({sub-scope: count of the files in it the design changed}, the required sub-scopes, the sub-scopes offered):
    the design's sub-scopes read once, those offered the required ones with the sub-scopes of each row of the canon's
    table the design's files a leaf names match, with each sub-scope a served file of the design's lies in; `code`, the
    code audit's, aside. Without Git the declared paths count even when unchanged."""
    import constructs
    tree = spec_text.scope_tree(root)
    held = design_sub_scopes(root, design_text, tree)
    given_to_run = spec_text.run_sub_scopes()
    required = [s for s in held if s in given_to_run]
    named, default = set(), set()
    scope = design_workstack.design_scope_of(design_text) or spec_text.OTHER
    for path in set().union(*held.values()):
        leaf = tree.scope_naming(path)
        named.add(leaf)
        if leaf and not tree.is_leaf(leaf):
            default.update(tree.sub_scopes_of(path, scope))
    values, rows, conditions, outcome, asks = audit_choice_table()
    given = {c: asks[c] in named or (asks[c] == spec_text.OTHER and None in named) for c in conditions}
    hits = constructs.evaluate(values, rows, conditions, [outcome], given) or []
    cells = [hit[outcome] if isinstance(hit, dict) else " ".join(map(str, hit)) for hit in hits]
    default |= {s for cell in cells for s in re.findall(r"`([^`]+)`", str(cell))}
    default |= set(required)
    order = tree.leaves()
    changed = design_changes(root, design_text) if apply_begun(design_text) else set()
    counts = {s: sum(p in changed for p in held[s]) for s in order if s in held}
    return ({s: n for s, n in counts.items() if n}, required,
            [s for s in order if s in default and s in given_to_run])


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Options Shown
def choice_options(required, default):
    """-> the lettered options of the sub-scope choice of an audit of the specs, at every depth, each (letter,
    text): A Required only, the default; B every further sub-scope offered, the default's beyond the required ones;
    and, where two or more are offered, each further letter one of them alone."""
    extra = [s for s in default if s not in required]
    if not extra:
        return [("A", "Required only (Default)")]
    options = [("A", "Required only (Default)"), ("B", "Required + " + ", ".join(extra))]
    if len(extra) > 1:
        options += [(chr(ord("C") + i), "Required + " + s) for i, s in enumerate(extra)]
    return options

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the audit an entry's kind runs, and the kind running an audit
AUDIT_KINDS = {"specs": "audit-specs", "code": "verify-spec-implementation"}

# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def required_sub_scopes(root, design_text, tree=None):
    """-> the sub-scopes a design's audit requires: the design's sub-scopes an audit of the specs is given, `code`,
    the code audit's, aside."""
    return [s for s in design_sub_scopes(root, design_text, tree) if s in spec_text.run_sub_scopes()]

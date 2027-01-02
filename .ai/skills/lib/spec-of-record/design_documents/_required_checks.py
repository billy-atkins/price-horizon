"""Required checks for design documents."""

import design_evidence
from . import _applied_history as design_applied_history
from . import _archive as design_archive
from . import _inventory as design_inventory
from . import _issues as design_issues
from . import _report_research as design_report_research
from . import _verification as design_verification
import spec_text
import reading


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def required_checks(ctx, reads=None):
    """-> [(Builder Check kind, the places its Places Checked must cover)] for each Builder Check required of a
    self-review. Each step requires its own check keyed by the capture and step name, so a repeated entry
    reference alone cannot establish coverage. A report holding the construct choice, which none
    requires, is read for the mechanisms it identifies. Beside those every self-review owes, the list holds:
    - a purpose re-evaluation, for each place the design's Purpose names, in the first self-review of a major version;
    - a carried finding, after a send-back and before the plan's next approval, for each Finding a binding report over
      the apply gives Lies In the design plan or a Carried By;
    - a user edit, for the places of each `user-edit` entry since the last self-review;
    - a question check, for each question a Miss of the phase names;
    - a worked case, for each change and each implementation flaw of each round since the last self-review;
    - a diagnosis answered, for each Root Cause and Flaw still due until a complete independent reading of the steps;
    - a step at frame change, for every step in each inventory since the last reading;
    - a differential test, over applied work, of each script the changes cover, or, for a pass proving fixes, each its
      Reads cover."""
    entries, out = ctx["entries"], [(k, []) for k in design_evidence.EVERY_SELF_REVIEW]
    own = next((i for i, (k, m, _) in enumerate(entries) if "%s-%d" % (k, m) == ctx["entry"]), len(entries))
    if not any(e[0] == "self-review" for e in entries[design_evidence.major_start(entries[:own]):own]):
        out.append((design_evidence.PURPOSE_RE_EVALUATION, list(dict.fromkeys(design_evidence.named_places(design_evidence.section(ctx["design_text"], "Purpose") or "")))))
    back = max((i for i, e in enumerate(entries) if e[0] == "entered" and e[2].get("Reason") in design_evidence.SENT_BACK), default=-1)
    if back > max((i for i, e in enumerate(entries) if e[0] == "apply"), default=-1) \
            and not any(e[0] == "plan-approval" for e in entries[back + 1:]):
        carried = [(design_evidence.rel_to(design_evidence.report_file(ctx["design_path"], k, n), ctx["root"]), "Findings", "Finding: " + f)
                   for k, n in design_report_research.carried_reports(entries, ctx["design_path"])
                   for s in design_evidence.load_report(ctx["design_path"], k, n)["settlements"]
                   if (s.get("Lies In") == "the design plan" or s.get("Carried By", "").strip() not in ("", "none"))
                   and s.get("Verdict") in design_evidence.MARKS for f in design_evidence.settled_findings(s)]
        out += [(design_evidence.CARRIED, carried)] if carried else []
    last = max((i for i, e in enumerate(entries) if e[0] == "self-review"), default=-1)
    # an edit's place read as a Spec of Record address, a part a keyed instance holds among them
    out += [(design_evidence.USER_EDIT, [p for p in (design_evidence.place_of(reading.code_span(reading.MARK.join(x for x in ps if x))) for ps in design_evidence.places(f.get("Places", ""))) if p])
            for k, _, f in entries[last + 1:] if k == "user-edit"]
    # one item for each question a Miss of the phase names, in every self-review
    asked = [(p, "Causes", "Cause: " + c.get("Cause", "")) for p, r in ctx["record"] for c in r["records"]["Causes"]
             for m in c.get("Misses") or [] if isinstance(m, dict) and m.get("Kind") == "question not asked"]
    out += [(design_evidence.MISS_QUESTION, asked)] if asked else []
    worked = []
    for path, rep in ctx["rounds"]:
        worked += [(path, "Causes", "Cause: " + c.get("Cause", "")) for c in rep["records"]["Causes"] if c.get("Proposed Change")]
        worked += [(path, "Findings", "Finding: " + k) for k, w in design_evidence.last_words(rep).items() if w == "implementation flaw"]
    out += [(design_evidence.WORKED_CASE, list(dict.fromkeys(worked)))] if worked else []
    # A proposal alone cannot discharge the cases owed by the steps.
    for kind, _, fields in entries[last + 1:own]:
        if kind == "frame-change":
            steps = design_inventory.inventory_steps(fields)
            if steps:
                event = (design_evidence.rel_to(ctx["design_path"], ctx["root"]), "Design Log Entries", "Entry: " + fields["Entry"])
                out.append(("step at frame change", [event]))

    def completed(entry):
        rep = design_evidence.load_report(ctx["design_path"], entry[0], entry[1])
        return design_evidence.STOPPED_AT not in rep["title"] and design_evidence.report_ending(rep) == design_evidence.OWN_SETTLING

    for diagnosis in design_inventory.diagnoses_due(entries, own, completed):
        path = design_archive.diagnosis_file(ctx["design_path"], {"Diagnosis": diagnosis})
        if path is None:
            raise ValueError("cannot verify answers to missing diagnosis " + diagnosis)
        _, flaws, causes, _, _ = design_archive.read_diagnosis(spec_text.read(path))
        rel = design_evidence.rel_to(path, ctx["root"])
        answered = [(rel, "Root Causes", "Root Cause: " + c.get("Root Cause", "")) for c in causes] + \
                   [(rel, "Flaws", "Flaw: " + f.get("Flaw", "").strip("`")) for f in flaws]
        out += [(design_evidence.DIAGNOSIS_ANSWERED, answered)] if answered else []
    if ctx["applied"]:
        tree = spec_text.scope_tree(ctx["root"])
        scripts = [(p, None, None) for p in sorted(ctx["changes"]) if p.endswith(design_evidence.SCRIPTS) and not design_evidence.is_working_file(p)
                   and not p.startswith(spec_text.TESTS + "/") and spec_text.CANON_SPECS in tree.scopes_of(p)
                   and (reads is None or any(r[0] == p for r in reads))]
        out += [(design_evidence.DIFFERENTIAL, scripts)] if scripts else []
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
def builder_check_problems(rep, ctx):
    """-> [(rule, message)]: a Builder Check required of a self-review missing, or not covering its items."""
    out, rule = [], ctx["rule"]
    try:
        obligations = required_checks(ctx, design_verification.own_reads(rep) if ctx.get("proving") else None)
        if ctx.get("applied"):
            entries = ctx["entries"]
            own = next((i for i, (_, _, f) in enumerate(entries) if f["Entry"] == ctx["entry"]), len(entries))
            start = next((i for i in reversed(range(own)) if entries[i][0] in ("applied-reading", "apply", "entered")), None)
            if design_evidence.directed_at(ctx["design_path"]) and (start is None or entries[start][0] != "applied-reading"):
                raise ValueError("directed work requires a current applied-reading")
            if start is not None and entries[start][0] == "applied-reading":
                path = design_evidence.rel_to(ctx["design_path"], ctx["root"])
                choice = design_evidence.activity_data(entries[start][2])["value"]
                accepted = []
                pending, _, _ = design_applied_history.applied_history(ctx["root"], path, choice, ctx["design_text"],
                                                through=start + 1, accepted=accepted)
                checks = rep["records"].get("Builder Checks", [])
                design_issues.issues_after_pass(design_issues.issues_due(set(pair for _, pairs in accepted for pair in pairs), pending),
                                  design_inventory.applied_answers(path, accepted, checks))
    except ValueError as exc:
        return [(rule("Builder Checks"), str(exc))]
    captures = {f["Entry"]: f for k, _, f in ctx["entries"] if k == "frame-change"}
    for check, items in obligations:
        made = [b for b in rep["records"]["Builder Checks"] if b.get("Kind") == check]
        if not made:
            out.append((rule("Builder Checks"), "no Builder Check of %s, which is required of it" % check))
            continue
        if check == "step at frame change":
            path, _, key = items[0]
            name = key.removeprefix("Entry: ")
            try:
                for step in sorted(design_inventory.missing_step_answers(path, captures[name], made)):
                    out.append((rule("Builder Checks"), "missing answer for " + name + " " + step))
            except (ValueError, KeyError) as exc:
                out.append((rule("Builder Checks"), str(exc)))
            continue
        # an item asked more than once, a Cause naming several questions, takes a check for each time
        for p in dict.fromkeys(items):
            n = sum(1 for b in made if design_evidence.covered(design_evidence.place_list(b.get("Places Checked", "")), p))
            if not n:
                out.append((rule("Builder Checks"), "its Builder Checks of %s leave out %s" % (check, design_evidence.cite(p))))
            elif n < items.count(p):
                out.append((rule("Builder Checks"), "%s names %d questions, and only %d of its Builder Checks of %s name it"
                            % (design_evidence.cite(p), items.count(p), n, check)))
    return out

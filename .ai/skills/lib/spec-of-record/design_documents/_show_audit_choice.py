"""Show audit choice for design documents."""

import audit_requests
import design_evidence
import spec_text
import sys


# @canon-spec: specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def show_audit_choice(value, settled=()):
    """Show the audits on offer, the comparison bases and the sub-scope options for every specifications run.
    Given a selection, report any missing required sub-scopes and return 1 if any are missing."""
    import audit_run
    if isinstance(value, (list, tuple)):
        value, settled = value[0], tuple(value[1:])
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    settled = design_evidence.settled_list(list(settled))
    unknown = [s for s in settled if s not in spec_text.run_sub_scopes()]
    if unknown:
        sys.stderr.write("--show-audit-choice takes sub-scopes an audit run of the specs is given, %s: %s\n"
                         % (", ".join(spec_text.run_sub_scopes()), ", ".join(unknown)))
        return 2
    text = spec_text.read(design).replace("\r\n", "\n")
    changed, required, default = design_evidence.audit_choice(design_evidence.repo_root(), text)
    if settled:
        missing = design_evidence.left_out(required, settled)
        return design_evidence.report("show-audit-choice " + design.stem,
                      [(design.stem, "the settled sub-scopes leave out %s, which the design's audit requires" % s) for s in missing])
    print("== show-audit-choice " + design.stem)
    for audit in ("specs",) + (("code",) if spec_text.CODE in design_evidence.design_sub_scopes(design_evidence.repo_root(), text) else ()):
        root, kind = design_evidence.repo_root(), design_evidence.AUDIT_KINDS[audit]
        base, source = audit_requests.targeted_base(root, design, text, kind)
        print("Targeted %s audit (Recommended): the change since %s, %s" % (audit, base or "none", source))
        full = [design_evidence.rel_to(path, root) for _, path, _, _ in audit_requests.settled_runs(root, design, text, kind, False) if path] if audit == "code" else []
        if full:
            print("  the full code audit standing, given as --full-run: " + full[-1])
    print("Standard reads the current specifications. Deep adds: " + ", ".join(audit_run.Selection(root).options))
    print("Choose either alone or alongside Targeted. Current files cannot establish comparisons with replaced text.")
    if spec_text.CODE in design_evidence.design_sub_scopes(root, text):
        print("A full code audit is also available.")
    print("Sub-scopes for every specifications audit:")
    print("Changed:")
    print("\n".join("- %s: %d file%s" % (s, n, "" if n == 1 else "s") for s, n in changed.items()) or "- none")
    print("Required: " + (", ".join(required) or "none"))
    print("Options:")
    print("\n".join("- %s. %s" % option for option in design_evidence.choice_options(required, default)))
    print()
    return 0

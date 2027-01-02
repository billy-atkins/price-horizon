"""Check tests for design documents."""

import design_evidence
from . import _audit_tests as design_audit_tests
from . import _stamped_digests as design_stamped_digests
from . import _tests_run as design_tests_run
from pathlib import Path
import os


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § A Path Given to the Tests
def check_tests(value):
    """--check-tests [FILE ...]: reconcile the cases affected by the given project changes, or by those selection_source
    gives where no path is given. Refuse invalid paths before executing tests.
    A deleted file counts as changed. Return 1 on refusal, a failed check or an unpassed case, else 0."""
    root = design_evidence.repo_root()
    try:
        # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
        # without a last commit, the tests are selected by what changed since the copy
        earlier = design_evidence.before(root)
        source = design_evidence.selection_source(root, value, os.environ.get("SPEC_OF_RECORD_AUDIT_REPORT"),
                                                  copy=earlier and earlier.folder and earlier.folder / design_evidence.KEPT_REVISION)
    except design_evidence.TestDecisionError as error:
        return design_evidence.report("check-tests, not run", [(design_stamped_digests.TEST_RUN_RULE, str(error))])
    if source == "assignment":
        return design_audit_tests.audit_tests(root, Path(os.environ["SPEC_OF_RECORD_AUDIT_REPORT"]).resolve())
    if source == "paths":
        changed = {design_evidence.rel_to(v, root) for v in value}
    elif source == "all":
        changed = set(design_evidence.revision_paths(root))
    else:
        changed = {p for p in design_evidence.uncommitted_changes(root) if not design_evidence.is_working_file(p)}
    # each path given is decided before any test runs, so a run asked about what it cannot test never reads as a pass
    if value:
        changes, top = set(design_evidence.uncommitted_changes(root)), Path(root).resolve()
        # a folder, or a file outside the project's root, names no file of the project
        in_project = lambda p: not Path(p).is_absolute() and (top / p).resolve().is_relative_to(top) and (top / p).is_file()
        refused = []
        reasons = {"refused as a working file": "it is a working file, which holds no script's file",
                   "refused as naming neither a file nor a change":
                       "it names neither a file of the project nor a change of the work"}
        for p in sorted(changed):
            try:
                decision = design_evidence.test_decision("A Path Given to the Tests", "The Path", {
                    "A working file?": design_evidence.is_working_file(p), "A file of the project?": in_project(p),
                    "A change of the work?": p in changes
                }, (*reasons, "taken as a changed file"))
            except design_evidence.TestDecisionError as error:
                return design_evidence.report("check-tests, not run", [(design_stamped_digests.TEST_RUN_RULE, str(error))])
            if decision in reasons:
                refused.append((p, reasons[decision]))
        if refused:
            return design_evidence.report("check-tests, not run", [(p, "refused: %s, so no test is run (%s)" % (why, design_stamped_digests.TEST_RUN_RULE))
                                                         for p, why in refused])
    output, problems = design_tests_run.tests_run(root, changed)
    print("== check-tests, over %d changed file%s\n%s" % (len(changed), "" if len(changed) == 1 else "s", output))
    for rule, problem in problems:
        print("%s\n  %s" % (rule, problem))
    print("%d problem%s\n" % (len(problems), "" if len(problems) == 1 else "s"))
    return 1 if problems else 0

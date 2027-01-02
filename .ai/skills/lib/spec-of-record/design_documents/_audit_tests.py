"""Audit tests for design documents."""

import audit_requests
import design_evidence
from . import _tests_run as design_tests_run
import json


def audit_tests(root, path):
    """Run the script portion of an independent assignment, retaining all case-to-check associations."""
    try:
        owner = audit_requests.audit_owner(root, path)
        assignment = path.with_suffix(".assignment.json")
        raw = assignment.read_bytes()
        manifest = json.loads(raw, object_pairs_hook=design_evidence.unique_evidence_fields)
        scope = manifest["scope"]
        if manifest["revision"] != design_evidence.evidence_revision(root):
            raise ValueError("stale assignment")
        cases = manifest["cases"]
        wanted = {case for group in cases.values() for case in group}
        # Eval identities are file stems. An assigned script identity includes the test selector.
        scripts = {case for case in wanted if "::" in case}
        audit = {"manifest": manifest, "report": path, "assignment": design_evidence.result_digest(raw),
                 "wanted": scripts}
        output, problems = design_tests_run.tests_run(root, [], design=owner, audit=audit)
    except (KeyError, TypeError, OSError, ValueError) as error:
        return design_evidence.report("audit tests", [(design_evidence.TESTS_RULE, "invalid assignment: " + str(error))])
    print(output)
    return design_evidence.report("audit tests", problems)

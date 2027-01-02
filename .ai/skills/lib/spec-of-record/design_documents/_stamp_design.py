"""Stamp a design after validation."""

import design_evidence
from . import _archive as design_archive
from . import _assessments as design_assessments
from . import _questions as design_questions
from . import _validation as design_validation
from . import _with_entry as design_with_entry
import re


# @canon-spec: specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def stamp_design(value):
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    if design_evidence.directed_at(design):
        return design_evidence.report("stamp-design", [(design.stem, "the plan is frozen")])
    raw = design.read_bytes().decode("utf-8")
    # a design in no plans folder is written by no action
    if design_evidence.own_names(design) is None:
        return design_evidence.report("stamp-design, not stamped", [(design.stem, design_evidence.NO_PLANS_FOLDER)])
    name, fields, _, text = design_evidence.read_design(design)
    if text != raw.replace("\r\n", "\n"):
        return design_evidence.report("stamp-design, not stamped", [(design.stem, "design changed during approval")])
    if fault := design_evidence.status_unread(dict(fields).get("Status", "")):
        return design_evidence.report("stamp-design, not stamped", [(design.stem, fault)])
    if any(k == design_evidence.HISTORY for k, _, _ in design_evidence.log_entries(text)):
        return design_validation.run_validation(design.resolve(), "approval")
    if design_evidence.validation(text, fields)[0] == "validated" and design_evidence.carried_forward(design_evidence.frame_parts(text)) is None:
        print("== stamp-design\nalready validated, the stamp current: %s\n" % dict(fields)["Validated"])
        return 0
    # every check but the stamp's own absence, which this is about to write; the design's place in the workstack is
    # --check-workstack's, which runs before each validation
    routes = {}
    problems = [(t, p) for t, p in design_questions.design_problems(design, routes) if not re.search(r"validation review (has )?stamped", p)]
    if problems:
        design_evidence.report("stamp-design, not stamped", problems)
        return 1
    if design.read_bytes() != raw.encode("utf-8"):
        return design_evidence.report("stamp-design, not stamped", [(design.stem, "design changed during approval")])
    design_assessments.save_routes(design, text, routes)
    new, n = re.subn(r"^\*\*Validated:\*\*.*$", lambda m: "**Validated:** " + design_archive.approval_stamp(text, fields) + (" \\" if m.group(0).rstrip().endswith("\\") else ""), text, count=1, flags=re.M)
    if not n:
        print("== stamp-design\nno Validated field to stamp\n")
        return 1
    design_with_entry.write_design(design, raw, new)
    print("== stamp-design\n" + re.search(r"^\*\*Validated:\*\*.*$", new, re.M).group(0) + "\n")
    return 0

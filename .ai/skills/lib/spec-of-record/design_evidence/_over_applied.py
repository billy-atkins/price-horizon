"""Over applied for design documents."""

from . import _field_of as design_field_of
from . import _part_span as design_part_span
from . import _read_report as design_read_report
from . import _report_fields as design_report_fields
from . import _vocabulary as design_vocabulary
import spec_text
import re


def log_entries(text):
    """-> each entry of a design's log as (kind, count, {field: value}), in the order the entries stand."""
    out = []
    for record in design_field_of.records(design_part_span.section(text, design_vocabulary.LOG)) or []:
        f = {k: v.strip() for k, v in record}
        m = re.fullmatch(r"([a-z-]+?)-(\d+)", f.get("Entry", ""))
        if m:
            out.append((m.group(1), int(m.group(2)), f))
    return out


# @canon-spec: specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record
def over_applied(entries):
    """Whether an entry appended after these lies over applied work: after the design's last apply entry, with no
    entered entry after that."""
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    return bool(applies) and not any(e[0] == "entered" for e in entries[applies[-1] + 1:])


def load_report(design, kind, n):
    path = design_report_fields.report_file(design, kind, n)
    return design_read_report.read_report(spec_text.read(path)) if path.is_file() else design_read_report.read_report("")

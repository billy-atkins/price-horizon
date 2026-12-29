"""What paths for design documents."""

from . import _report_fields as design_report_fields
import re


def named_places(text):
    """-> each place a step's What names, a Spec of Record address with a path to a file or a directory, written as the canon
    writes a reference."""
    return [p for p in design_report_fields.cited_places(text) if "/" in p[0] or re.search(r"\.\w+$", p[0])]


def what_paths(text):
    """-> the path of each place a step's What names, as written: a directory it names as created under keeps the
    slash its path ends in, `./` naming the project's root."""
    out = []
    for raw in re.findall(r"`([^`]+)`", text or ""):
        path = re.split(r" § | \[", raw, maxsplit=1)[0].strip()
        path = path if path == "./" else path.lstrip("/")
        if "/" in path or re.search(r"\.\w+$", path):
            out.append(path)
    return out

# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
COMPARISONS = "Change Comparisons"

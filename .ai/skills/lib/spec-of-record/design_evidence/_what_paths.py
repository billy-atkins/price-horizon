"""What paths for design documents."""

from . import _report_fields as design_report_fields
from pathlib import Path
import re
import spec_text
import subprocess


def names_a_file(path, root=None):
    """Whether a name written as a place is a path: by its form, or as a file that stands at the project root, or that
    its history holds there. The root is the one given, else the folder the script runs in."""
    if not path or "/" in path or re.search(r"\.\w+$", path):
        return bool(path)
    if any(held.name == path and held.is_file() for held in Path(root or ".").iterdir()):
        return True
    try:
        # the pattern gives the files directly at the root, and no folder or file within one
        held = subprocess.run(["git", "log", "--format=", "--name-only", "--relative", "-z", "--", ":(glob)*"], cwd=root,
                              capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
    except FileNotFoundError:  # no git on the machine
        return False
    return path in held.stdout.split("\0")


def named_places(text, root=None):
    """-> each place a step's What names, a Spec of Record address with a path to a file or a directory, written as the canon
    writes a reference."""
    return [p for p in design_report_fields.cited_places(text) if names_a_file(p[0], root)]


def what_paths(text, root=None):
    """-> the path of each place a step's What names, as written: a directory it names as created under keeps the
    slash its path ends in, `./` naming the project's root."""
    out = []
    # an address holding a backtick stands between two, as Markdown has a code span written
    for _, raw in re.findall(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", text or ""):
        path = re.split(r" § | \[", raw.strip(), maxsplit=1)[0].strip().lstrip("/")
        if names_a_file(path, root):
            out.append(path)
    return out

# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
COMPARISONS = "Change Comparisons"

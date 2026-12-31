"""Reuse for audit run."""

import reading

from . import _inputs as audit_inputs
from pathlib import Path
import spec_checks
import spec_text
import hashlib
import json
import os
import re
import subprocess


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
def store_path(root):
    """-> the file of kept answers of the project at `root`, in the audit skill's scratch space there, or in the main
    project where `root` is a worktree, which every worktree shares. A folder within a repository that is no working
    copy's own top, as a test's project is, keeps its answers to itself."""
    shown = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--show-toplevel", "--git-common-dir"],
                           capture_output=True, text=True, encoding="utf-8", cwd=root)
    top, _, common = shown.stdout.strip().partition("\n")
    main = Path(common).parent if shown.returncode == 0 and common and os.path.samefile(top, root) else Path(root)
    return main / ".ai/tmp/audit-specs/kept-answers.json"


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def limits(root):
    """-> (W, k, N), each figure taken from the table of the limits of a share."""
    table = spec_checks.first_table(spec_text.read(Path(root) / audit_inputs.LIMITS_HOME), "The Limits of a Share", "Name", 3)
    k = table[0].index("Value") if table and "Value" in table[0] else None
    values = {row[0].strip("`"): row[k].replace(",", "") for row in table[1] if k < len(row)} if k is not None else {}
    try:
        return (int(re.match(r"\d+", values["W"]).group()), float(values["k"]), int(values["N"]))
    except (KeyError, AttributeError, ValueError):
        raise ValueError(audit_inputs.LIMITS_HOME + " § The Limits of a Share gives no figure for W, k or N")


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search
def validate_search(asked):
    if not isinstance(asked["query"], str) or not asked["query"].strip():
        raise ValueError("a further search requires a text query")
    kind = str(asked["kind"]).lower()
    if kind not in ("terms", "pattern", "citers", "lines", "meaning", "cited sections", "code structure"):
        raise ValueError("unsupported further search: " + kind)
    if kind == "code structure" and not asked["query"].partition(" ")[2].strip():
        raise ValueError("a code structure search requires a structure and a name")
    if kind == "pattern":
        try:
            re.compile(asked["query"])
        except re.error as error:
            raise ValueError(str(error)) from error
    return kind


def search_result(engine, asked):
    kind, query = validate_search(asked), asked["query"]
    if kind == "cited sections":
        return engine.cited_sections()
    if kind == "code structure":
        structure, _, name = query.partition(" ")
        return engine.code_structure(structure, name.strip())
    if kind == "terms" and asked.get("exact"):
        return engine.terms(query, exact=True)
    return getattr(engine, kind)(query)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
def support_at(texts, name):
    cited = reading.parse_citation(name.strip("`"))
    if not cited and texts.lines(name.strip("` ")) is None:  # a file at the root is named by its bare name
        raise ValueError("support needs a citation: " + name)
    path, numbers = texts.place(name, "rule")
    if not path or not numbers or min(numbers) < 1 or max(numbers) > len(texts.lines(path)):
        raise ValueError("support names no material in this revision: " + name)
    if cited and cited.selector is not None and name.strip("`") not in texts.units_of(path):
        import search
        lines = texts.lines(path)
        if not search.find_part([(n, lines[n - 1]) for n in sorted(numbers)], cited.key):
            raise ValueError("support names no keyed part in this revision: " + name)
    return [name, hashlib.sha256(texts.text(name, "rule").encode()).hexdigest()]


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
def valid_support(texts, item):
    try:
        return support_at(texts, item[0]) == item
    except (ValueError, IndexError, TypeError):
        return False

"""Canon rule for design documents."""

import reading
from . import _report_fields as design_report_fields
from . import _search_evidence as design_search_evidence
from . import _sections as design_sections
from . import _workstack as design_workstack
from pathlib import Path
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def report_parts():
    """-> [(part, heading, required, the rules its Holds cites)] from the table of parts the canon gives a check's
    report, in order."""
    path = design_report_fields.REPORT_HOME[0]
    header, rows = design_sections.canon_table(design_report_fields.REPORT_HOME, "Part", "Heading", "Required", "Holds")
    out = []
    for row in rows:
        cells = dict(zip(header, row))
        if len(row) < len(header):
            continue
        heading = re.match(r"`([^`]+)`", cells["Heading"])
        rules = [path + " " + c if c.startswith("§") else c for c in re.findall(r"`([^`]+)`", cells["Holds"])]
        out.append((cells["Part"], heading.group(1) if heading else "", cells["Required"], rules))
    return out


# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def canon_rule(rule, root=None):
    """-> a rule the shared readers name by its file's name alone, cited with its path: a document laid out as a folder
    named by its bare file name resolves to the file of its folder holding the section named. The folder is read from the root given, or from the canon of the files the script's own code stands in."""
    if rule.startswith("specs/"):
        return rule
    name, sep, rest = reading.parted(rule)
    import spec_text
    base = Path(root) if root is not None else spec_text.own_files()
    folder = base / "specs/methodology" / name[:-3]
    if not (base / "specs/methodology" / name).is_file() and folder.is_dir():
        found = design_workstack.folder_file(folder, rest)
        if found:
            return f"specs/methodology/{name[:-3]}/{found.name}{sep}{rest}"
    return "specs/methodology/" + rule


def search_commits(rep):
    """-> {a Search's key: the commit it names}, for each Search of a report naming one."""
    return {s.get("Search", "").strip().strip("`"): design_search_evidence.search_target(s)[1] for s in rep["records"]["Searches"]
            if design_search_evidence.search_target(s)[1]}

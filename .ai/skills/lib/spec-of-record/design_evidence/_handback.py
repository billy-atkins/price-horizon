"""Handback for design documents."""

import reading
from . import _content_hash as design_content_hash
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _part_span as design_part_span
from . import _read_report as design_read_report
from . import _report_fields as design_report_fields
from . import _vocabulary as design_vocabulary
from pathlib import Path
import spec_text
import format_directives
import hashlib
import re

PLACES_RULE = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]"
QUOTED_RULE = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]"
COLD_PARTS_KEPT = "specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]"


def part_texts(text):
    """-> {part: [its lines, trailing blank lines dropped]} of a report: its Title, the lines from its title to its first
    part's heading, and each part, its heading among its lines."""
    lines = text.replace("\r\n", "\n").split("\n")
    heads = sorted((h, lineage) for lineage, (h, _) in spec_text.sections(text).items() if not reading.nested(lineage))
    out = {}
    bounds = [(0, "Title")] + [(h, p) for h, p in heads]
    for k, (h, p) in enumerate(bounds):
        end = bounds[k + 1][0] if k + 1 < len(bounds) else len(lines)
        part = [l.rstrip() for l in lines[h:end]]
        while part and not part[-1]:
            part.pop()
        out[p] = part
    return out


def fingerprint(lines):
    """-> the SHA-256 of lines joined by line feeds, as UTF-8."""
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
EVIDENCE_MARK = re.compile(r"^- Evidence for (`.+`): ([0-9a-f]{64})$")


def evidence_marks(rep):
    lines = part_texts(rep["text"]).get(design_report_fields.HAND_BACK, [])
    return {design_report_fields.place_of(match[1]): match[2] for line in lines if (match := EVIDENCE_MARK.fullmatch(line))}


def fingerprinted(texts):
    """-> {part: the count of its lines its fingerprint covers, or None where it covers the part whole} for each part a
    report's Hand-back holds a fingerprint of; texts as part_texts gives a report's parts."""
    found = (design_report_fields.FINGERPRINT.match(line.strip()) for line in texts.get(design_report_fields.HAND_BACK, [])[1:])
    return {m["part"]: int(m["n"]) if m["n"] else None for m in found if m}


# @canon-spec: specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part
def cold_lines(rep, kind):
    """-> the 0-based lines of a review's or a handed-off judgment's report that its cold agent wrote, which each check
    made after the take-up passes over: each part its Hand-back holds a fingerprint of, from its heading to the next
    part's, the Title from the report's first line, and a review's Searches over the lines its fingerprint covers
    alone, so the builder's own Searches after them are held. A report holding no Hand-back, one logged before the
    part or one not yet taken up, which cold_parts_problems refuses, gives each part a cold agent writes. A report the
    builder writes alone gives no line."""
    if kind not in design_report_fields.REVIEWS + (design_report_fields.JUDGMENT,) or not rep["in_form"]:
        return frozenset()
    texts = part_texts(rep["text"])
    counts = fingerprinted(texts) if design_report_fields.HAND_BACK in texts else dict.fromkeys(texts)
    starts = sorted([(0, "Title")] + [(h, p) for p, h in rep["parts"]])
    out = set()
    for k, (h, part) in enumerate(starts):
        if part in design_read_report.REVIEWER_PARTS and part in counts:
            end = starts[k + 1][0] if k + 1 < len(starts) else len(rep["lines"])
            out |= set(range(h, end if counts[part] is None else min(end, h + counts[part])))
    return frozenset(out)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def unmatched_cold_parts(texts):
    """-> [(rule, message)]: each part of a report taken up that no longer matches the fingerprint its Hand-back holds
    of it, changed or removed since the take-up, a review's Searches matched over the lines its fingerprint covers, so
    the builder's own Searches after them aside; texts as part_texts gives a report's parts."""
    out = []
    for line in texts.get(design_report_fields.HAND_BACK, [])[1:]:
        m = design_report_fields.FINGERPRINT.match(line.strip())
        now = texts.get(m["part"]) if m else None
        if m and m["n"] and m["part"] != design_report_fields.SEARCHES_PART:
            out.append((COLD_PARTS_KEPT, "a line count is allowed only for Searches: " + m["part"]))
        elif m and now is None:
            out.append((COLD_PARTS_KEPT, "the %s part its cold agent handed back is removed" % m["part"]))
        elif m and fingerprint(now[:int(m["n"])] if m["n"] else now) != m["sha"]:
            out.append((COLD_PARTS_KEPT, "the %s part no longer holds what its cold agent handed back" % m["part"]))
    return out


# @canon-spec: specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow
def cleared_report(text, kind):
    """-> a report's text holding the parts its cold agent wrote alone, every part the builder and the take-up wrote
    cleared: its Hand-back, its Script Output, its Causes, its Settlement, and the builder's Searches, those after a
    review's and the whole of a Searches part its reviewer handed none of."""
    texts, lines = part_texts(text), []
    counts = fingerprinted(texts)
    for p, held in texts.items():
        # a part the Hand-back holds no fingerprint of is none the cold agent wrote, where a Hand-back stands
        if p in design_read_report.REVIEWER_PARTS and (p in counts or not counts):
            lines += held[:counts.get(p)] + [""]
    return "\n".join(lines).rstrip("\n") + "\n"


# @canon-spec: specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow
def returned_report(root, design, kind, n, path):
    """-> [(rule, message)] where a part the cold agent wrote of a review's or a handed-off judgment's report taken up
    no longer matches the fingerprint the take-up wrote of it, changed or removed since, the report then written back
    cleared of every part the builder and the take-up wrote, so it goes back to its cold agent; [] where each such part
    matches, the report left as it stands, with the builder, whatever a check refuses it for. It reads the report
    alone, and runs no Search and no check of the hand-back again, so nothing the files have come to hold since the
    take-up returns a report. A report whose entry the log holds already is never returned, since the return comes
    before its entry is appended."""
    if kind not in design_report_fields.REVIEWS + (design_report_fields.JUDGMENT,) or not path.is_file():
        return []
    if any(k == kind and m == n for k, m, _ in design_over_applied.log_entries(design_forms.effective_text(design))):
        return []
    text = spec_text.read(path).replace("\r\n", "\n")
    refused = unmatched_cold_parts(part_texts(text))
    if not refused:
        return []
    format_directives.write_revision(path, cleared_report(text, kind))
    return refused + [(REPORT_WORKFLOW, "%s goes back to its cold agent, every part the builder and the take-up wrote "
                                        "cleared: the cold agent puts the refused part right and hands it back" % design_report_fields.rel_to(path, root))]
REPORT_WORKFLOW = "specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow"


def report_hash(root, report_text, files, judgments=None, report_path=None, digest=None):
    """-> the content hash a report's stamp holds: of the report's text, its stamp's own field left out, and of each file
    given, read as it stands. The hash takes in three things more, each where the caller gives what it is read from: the
    assignment beside report_path, where the report holds a Check Inventory or that file stands; the reports of
    `judgments`, the judgments settled with the round; and `digest`, the digest of the plan."""
    if report_path is not None and (design_part_span.section(report_text, "Check Inventory") or report_path.with_suffix(".assignment.json").is_file()):
        files = [*files, design_report_fields.rel_to(report_path.with_suffix(".assignment.json"), root)]
    others = [(p, (Path(root) / p).read_bytes() if (Path(root) / p).is_file() else None) for p in files]
    if judgments is not None:
        others.extend((design_report_fields.rel_to(path, root), data) for path, data in judgments.reports.items())
    if digest:
        others.append(("plan", digest.encode()))
    return design_content_hash.content_hash(report_text, leave_out=design_report_fields.REPORT_STAMPED, leave_out_sections=(), others=others)


def report_stamp(report_text):
    """-> the stamp a report's Settlement holds, or None where it holds none in the stamp's form."""
    m = re.search(r"^\*\*Validated:\*\* (.*?)(?: \\)?$", report_text, re.M)
    return m.group(1).strip() if m and design_vocabulary.valid_stamp(m.group(1).strip()) else None


def with_report_stamp(report_text, value):
    """-> a report's text with its Settlement's Validated field holding value, opening the Settlement's fields, or with
    no Validated field where value is None."""
    lines = report_text.split("\n")
    held = next((n for n, l in enumerate(lines) if l.startswith("**Validated:**")), None)
    if held is not None:
        follows = lines[held].rstrip().endswith("\\")
        if value is not None:
            lines[held] = "**Validated:** " + value + (" \\" if follows else "")
        else:
            del lines[held:held + (1 if follows or held + 1 >= len(lines) or lines[held + 1].strip() else 2)]
        return "\n".join(lines)
    if value is None:
        return "\n".join(lines)
    head = next((n for title, n in design_part_span.level_two("\n".join(lines)) if title == "Settlement"), None)
    if head is None:
        return "\n".join(lines)
    at = next((n for n in range(head + 1, len(lines)) if lines[n].strip()), len(lines))
    opens_field = at < len(lines) and re.match(r"\*\*[^*]+:\*\*", lines[at])
    lines[at:at] = ["**Validated:** " + value + (" \\" if opens_field else "")] + ([] if opens_field else [""])
    return "\n".join(lines)

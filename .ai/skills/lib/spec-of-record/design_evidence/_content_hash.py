"""Content hash for design documents."""

import constructs
from . import _carried_forward as design_carried_forward
from . import _drafts as design_drafts
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _owes_ending as design_owes_ending
from . import _part_span as design_part_span
from . import _read_report as design_read_report
from . import _research_record
from . import _receipt_paths as design_receipt_paths
from . import _report_ending as design_report_ending
from . import _report_fields as design_report_fields
from . import _values_of as design_values_of
from . import _vocabulary as design_vocabulary
from . import _workspace as design_workspace
import record_types
import spec_text
import hashlib
import re


# @canon-spec: specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind
def binding(entries, design=None, replaced=design_forms.later_apply_replaced):
    """-> the indexes of the log entries whose reports bind the design, as the canon's table of which reports bind
    answers. Whether a report's check was cut short is read from the report's Ending where the design is given and the
    report states one, else from an old log's Cuts Short. Without the design only the legacy field is available. `replaced`,
    called with the entries and an index, answers whether a later apply replaced what that entry's report read."""
    cut, current = design_forms.cut_short(entries), set(design_forms.of_current_major(entries))
    values, rows, conditions = design_drafts.draft_decision_table("Which Reports Bind", design_vocabulary.OVER_APPLIED_HOME, level=3)
    answers = {}

    def stopped(i):
        k, n, _ = entries[i]
        if design is not None and design_owes_ending.owes_ending(k):
            path = design_report_fields.report_file(design, k, n)
            ending = design_report_ending.report_ending(design_read_report.read_report(spec_text.read(path))) if path.is_file() else None
            if ending is not None:
                return ending == design_report_fields.CUT_SHORT
        return (k, n) in cut

    def binds(i):
        # a report of an earlier major version is read no further
        facts = (i in current, i in current and stopped(i), design_forms.apply_under(entries, i) is not None, replaced(entries, i))
        if facts not in answers:
            answers[facts] = constructs.evaluate(values, rows, conditions, ["Binds the Design"], dict(zip(
                ("Of the current major version?", "Cut short?", "Over an apply?", "Replaced by a later apply?"), facts)))["Binds the Design"]
        return answers[facts] == "true"
    return [i for i in range(len(entries)) if binds(i)]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § The Research the Validation Reads
def read_entries(entries, changes, design=None, replaced=design_forms.later_apply_replaced):
    """-> the indexes, among a design's log entries as log_entries gives them, of each `handed-off-judgment` entry whose
    report the validation review reads: each binding the design, as binding answers with the `replaced` given. The
    plan's approval freezes that reading until an `entered` entry, or a `steer` entry material by changes as
    steer_changes gives them, follows the log's last `plan-approval` entry. While it is frozen, no research logged after
    the approval is read, and whether a later apply replaced a report is answered from the entries before the
    approval."""
    approvals = [i for i, e in enumerate(entries) if e[0] == "plan-approval" and i >= design_vocabulary.major_start(entries)]
    last = approvals[-1] if approvals else None
    if last is not None and any(e[0] == "entered" or design_vocabulary.material(e, changes) for e in entries[last + 1:]):
        last = None
    read_ = entries if last is None else entries[:last]
    bound = binding(entries, design, lambda _, i: i < len(read_) and replaced(read_, i))
    return [i for i in bound if i < len(read_) and entries[i][0] == design_report_fields.JUDGMENT]


# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
def stamped_entry_lines(lines, design=None):
    """-> the 0-based lines of each log entry naming a report the validation review reads, which a design's stamp takes
    in, though it leaves out the rest of its Design Log Entries. A stamp takes in a report a later apply replaced too, so
    a report's ceasing to bind makes no stamp stale."""
    twos = design_part_span.level_two("\n".join(lines))
    head = next((n for title, n in twos if title == design_vocabulary.LOG), None)
    if head is None:
        return set()
    end = next((n for _, n in twos if n > head), len(lines))
    items = design_field_of.records_read("\n".join(lines[head + 1:end])) or []
    entries, spans = [], []
    for it in items:
        f = {x["key"]: str(record_types.value_of(x)).strip() for x in it["fields"] or []}
        m = re.fullmatch(r"([a-z-]+?)-(\d+)", f.get("Entry", ""))
        if m:
            entries.append((m.group(1), int(m.group(2)), f))
            spans.append(it["lines"])
    stamped = read_entries(entries, design_vocabulary.steer_changes("\n".join(lines)), design, replaced=lambda entries, i: False)
    return {head + 1 + n for i in stamped for n in spans[i]}


# @canon-spec: specs/methodology/working-files/stamp.md § A Stamp
def content_hash(text, leave_out=design_vocabulary.UNSTAMPED, leave_out_sections=design_vocabulary.UNSTAMPED_SECTIONS, others=(), labelled_results=False):
    """SHA-256 of the text as UTF-8, line endings a line feed, the lines holding the left-out fields dropped, and each
    left-out section, its heading through the next heading of its level, but for each log entry naming a report the
    validation review reads. Where the log is left out, as for a design's stamp, the hash takes in, beside others, the
    search results saved at the approval and each original research report the design's Question Links rest on. Each
    other file, (path, bytes or None), follows in its paths' order, its path on a line of its own and its bytes after
    it, line endings a line feed, a file gone its path alone. labelled_results gives the hash as stamps were once made:
    the saved results before every other file, under one label in place of their paths, their bytes as they stand.
    -> its first 16 hexadecimal characters."""
    keys = "|".join(re.escape(k) for k in leave_out)
    raw = text.replace("\r\n", "\n").split("\n")
    design = None
    if design_vocabulary.LOG in leave_out_sections and design_report_fields.JUDGMENT in text:
        try:
            owner = _research_record.owner(text)
            design = design_workspace.repo_root() / ".ai/plans" / owner.parent.name / (owner.name + ".md")
        except _research_record.ResearchError:
            pass  # A fragment without a design header has no report folder.
    kept = stamped_entry_lines(raw, design) if design_vocabulary.LOG in leave_out_sections else set()
    lines, dropping = [], False
    twos = {n: title for title, n in design_part_span.level_two("\n".join(raw))}
    live = spec_text.strip_fences(text.replace("\r\n", "\n")).split("\n")
    for n, l in enumerate(raw):
        if n in twos:
            dropping = twos[n] in leave_out_sections
        if (not dropping or n in kept) and not re.match(r"\*\*(?:%s):\*\*" % keys, live[n]):
            lines.append(l)
    digest = hashlib.sha256("\n".join(lines).encode("utf-8"))
    others = list(others)
    if design_vocabulary.LOG in leave_out_sections:
        # The route receipt is original approval evidence. An inspection view is disposable.
        for path in design_receipt_paths.receipt_paths(text):
            if path.is_file() and labelled_results:
                digest.update(b"\nresearch-routes\n" + path.read_bytes())
            elif path.is_file():
                others.append((path.relative_to(design_workspace.repo_root()).as_posix(), path.read_bytes()))
    record = _research_record.record_of(text) if design_vocabulary.LOG in leave_out_sections else None
    if record:
        text, path, body = record
        others.append((path.as_posix(), body.encode("utf-8")))
        entries = design_over_applied.log_entries(text)
        for index in read_entries(entries, design_vocabulary.steer_changes(text), design):
            kind, number, _ = entries[index]
            source = path.parent.parent / "reports" / kind / (str(number) + ".md")
            if source.resolve() != source.absolute():
                raise _research_record.ResearchError("indirect report path " + str(source))
            others.append((source.as_posix(), source.read_bytes() if source.is_file() else None))
    body = design_carried_forward.carried_forward(design_part_span.frame_parts(text)) if design_vocabulary.LOG in leave_out_sections else None
    if body is not None:
        sources = set()
        if design_field_of.records_read(body, "Links"):
            # Pin original inputs, never derived inspection files, at the approval boundary.
            for kind, number, fields in design_over_applied.log_entries(text):
                if kind == design_report_fields.JUDGMENT and design_vocabulary.entry_version((kind, number, fields))[0] in {
                        int(row["Earlier Major"]) for row in design_receipt_paths.question_links(body)
                        if re.fullmatch("[1-9][0-9]{0,8}", row.get("Earlier Major", ""))}:
                    name = dict(design_forms.opening_fields(design_forms.header_text(text))).get("Name", "")
                    if re.fullmatch("[a-z0-9-]+", name):
                        for skill in ((_research_record.owner(text).parent.name,) if record else ("design-specs", "implement-specs")):
                            rel = ".ai/tmp/%s/%s/reports/handed-off-judgment/%d.md" % (skill, name, number)
                            if (design_workspace.repo_root() / rel).is_file():
                                sources.add(rel)
        for group in ("Verdicts", "Searches"):
            for item in design_field_of.records_read(body, group) or []:
                fields = design_values_of.values_of(item)
                value = record_types.value_of(fields["Report"]) if "Report" in fields else ""
                place = design_report_fields.place_of(str(value))
                if place and re.fullmatch(r"\.ai/tmp/(?:design|implement)-specs/[a-z0-9-]+/reports/handed-off-judgment/[1-9][0-9]*\.md", place[0]):
                    sources.add(place[0])
        root = design_workspace.repo_root()
        others += [(p, (root / p).read_bytes() if (root / p).is_file() else None) for p in sources]
    for path, data in sorted(others, key=lambda o: o[0]):
        digest.update(b"\n" + path.encode("utf-8"))
        if data is not None:
            digest.update(b"\n" + data.replace(b"\r\n", b"\n"))
    return "sha256:" + digest.hexdigest()[:16]

"""Cold parts problems for design documents."""

import design_evidence


def hand_back_part(text, kind, root=None, kept=()):
    """-> the Hand-back part's lines for a report as its cold agent handed it back: a fingerprint of each part it wrote,
    in the report's order, a review's Searches with the count of the lines it covers. For a handed-off judgment given
    the project's root, a line follows for each place it assessed or read as context, holding the fingerprint of that
    place's text, read from the last commit for a path in kept, the changes standing outside an apply."""
    out = ["## " + design_evidence.HAND_BACK, ""]
    for p, lines in design_evidence.part_texts(text).items():
        if p not in design_evidence.REVIEWER_PARTS:
            continue
        if p == "Searches" and kind in design_evidence.REVIEWS:
            out.append("- %s: %s, %d lines" % (p, design_evidence.fingerprint(lines), len(lines)))
        else:
            out.append("- %s: %s" % (p, design_evidence.fingerprint(lines)))
    if kind == design_evidence.JUDGMENT and root is not None:
        places = {}
        for assessment in design_evidence.read_report(text)["records"]["Read Assessments"]:
            places[design_evidence.place_of(assessment.get("Area", ""))] = None
            for verdict in design_evidence.assessment_verdicts(assessment):
                places.update(dict.fromkeys(design_evidence.place_list(verdict.get("Context"))))
        for area in places:
            digest = design_evidence.evidence_fingerprint(root, area, kept) if area else None
            if digest:
                out.append("- Evidence for %s: %s" % (design_evidence.cite(area), digest))
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
def cold_parts_problems(rep, kind):
    """-> [(rule, message)]: a report a cold agent wrote, taken up by the builder: a Hand-back holding a fingerprint of
    each part the cold agent wrote, each part still matching it, as unmatched_cold_parts reads them, and no part the
    cold agent writes added after the take-up. A review's Searches are the one part both hands write: where its
    reviewer handed none back, the Hand-back holds no fingerprint of them, and the part the builder then adds holds the
    builder's Searches alone."""
    texts = design_evidence.part_texts(rep["text"])
    if design_evidence.HAND_BACK not in texts:
        return [(design_evidence.COLD_PARTS_KEPT, "it holds no Hand-back part: a report a cold agent wrote is taken up by "
                                  "--take-up-report before the builder writes its parts")]
    lines = [line.strip() for line in texts[design_evidence.HAND_BACK][1:] if line.strip()]
    held = {m["part"] for m in map(design_evidence.FINGERPRINT.match, lines) if m}
    out = [(design_evidence.COLD_PARTS_KEPT, "a Hand-back line that is no part's fingerprint: " + line) for line in lines
           if not design_evidence.FINGERPRINT.match(line) and not (kind == design_evidence.JUDGMENT and (design_evidence.EVIDENCE_MARK.fullmatch(line) or design_evidence.INPUT_MARK.fullmatch(line)))]
    out += design_evidence.unmatched_cold_parts(texts)
    for p in texts:
        if p in design_evidence.REVIEWER_PARTS and p not in held and not (p == design_evidence.SEARCHES_PART and kind in design_evidence.REVIEWS):
            out.append((design_evidence.COLD_PARTS_KEPT, "a part its cold agent writes, added after the builder took the report up: " + p))
    return out


# @canon-spec specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp
def report_stamp_files(root, design_text, kind, entries, design=None):
    """-> the paths of the project's files a report's stamp takes in beside its text, report_hash adding the working
    files the stamp covers, a settled judgment's report and a reading's saved assignment.

    For a self-review over applied work, they are each file the design changed, read against the last commit; with no
    commit, each differing from the copy kept as the design entered applying; and with neither, every file of the
    project's revision and each the design declares it changes. The working files are left out, the design and its own
    report among them. For any other report, none."""
    if kind != "self-review" or not design_evidence.over_applied(entries):
        return []
    marker = design_evidence.design_folder(design) / design_evidence.APPLYING_COPY / design_evidence.KEPT_REVISION if design else None
    source = design_evidence.selection_source(root, copy=marker)
    if source == "copy":
        files = design_evidence.files_at(root, marker.read_text(encoding="utf8").strip())
    elif source == "all":
        files = set(design_evidence.revision_paths(root)) | design_evidence.declared_design_changes(design_text)
    else:
        files = design_evidence.design_changes(root, design_text)
    return sorted(p for p in files if not design_evidence.is_working_file(p))

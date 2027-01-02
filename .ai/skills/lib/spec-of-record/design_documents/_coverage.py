"""Coverage for design documents."""

import design_evidence
from . import _assessments as design_assessments
from . import _cold_parts_problems as design_cold_parts_problems
from . import _comparisons as design_comparisons
from . import _current_support as design_current_support
from . import _stamp_problems as design_stamp_problems
from . import _with_entry as design_with_entry
import record_types
import re
import reading
import sys


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def admitted_research(design, text, plan):
    """Verify each admission against the original report. Renewed search coverage is independent of verdicts."""
    evidence, searches, problems = {}, [], []
    body = design_evidence.carried_forward(design_evidence.frame_parts(text))
    if body is None:
        return evidence, searches, problems
    if "**Links:**" in body:
        links = design_evidence.question_links(body)
        if not links or "**Verdicts:**" in body or "**Searches:**" in body:
            return {}, [], ["Question Links needs question links alone"]
        return design_assessments.linked_research(design, text, plan, links)
    entries = design_evidence.log_entries(text)
    major = design_evidence.current_major(entries)
    root = design_evidence.repo_root()
    seen = set()
    sources, eligible, judged_names = design_current_support.earlier_research(design, text, plan, entries, root)
    frozen = dict(design_evidence.read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    kept = [] if frozen else design_evidence.kept_changes(root, text)
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # kept changes are set aside alike by a last commit and by the copy
    searched = design_evidence.searches_earlier(root, kept)
    keys = set()
    renewed = {}
    for group, plural in (("Searches", "Search Admissions"), ("Verdicts", "Verdict Admissions")):
        schema = design_evidence.report_types().get(plural, {})
        for item in design_evidence.records_read(body, group) or []:
            row = {key: str(record_types.value_of(v)).strip() for key, v in design_evidence.values_of(item).items()}
            key = row.get("Admission")
            if not schema or not key or key in keys or not design_evidence.typed(item, schema["fields"], schema["required"]):
                problems.append("%s needs a unique admission in its declared form" % group)
                continue
            keys.add(key)
            report = design_evidence.place_of(row.get("Report", ""))
            original = row.get("Original Goal", "")
            current = row.get("Goal", "")
            source = sources.get(report[0]) if report and not any(report[1:]) else None
            if (not source or current not in plan["goals"] or not row.get("Basis") or not original
                    or row.get("For Major") != str(major) or not design_evidence.agreed_before(entries, len(entries))):
                problems.append("research admission needs a logged source, agreed goal, current major and basis: " + str(row))
                continue
            i, path, rep = source
            source_major = design_evidence.entry_version(entries[i])[0]
            if source_major >= major:
                problems.append("an admission needs an original report from an earlier major version")
                continue
            if (row.get("Fingerprint") != design_evidence.fingerprint(rep["text"].splitlines()) or
                    design_stamp_problems.stamp_problems(root, text, design_evidence.JUDGMENT, entries[:i], path) or design_cold_parts_problems.cold_parts_problems(rep, design_evidence.JUDGMENT)):
                problems.append("unverified stamp or hand-back for " + report[0])
                continue
            if group == "Searches":
                key = row.get("Search")
                asked = next((s for s in rep["records"]["Searches"] if s.get("Search") == key), None)
                if not asked or original not in design_evidence.names_of_text(asked.get("Goals")) or not asked.get("Snapshot"):
                    problems.append("no attributable search %s for %s in %s" % (key, original, report[0]))
                    continue
                if "Rerun Report" in row or "Rerun Search" in row:
                    rerun_place = design_evidence.place_of(row.get("Rerun Report", ""))
                    rerun = sources.get(rerun_place[0]) if rerun_place and not any(rerun_place[1:]) else None
                    found = next((s for s in rerun[2]["records"]["Searches"]
                                  if s.get("Search") == row.get("Rerun Search")), None) if rerun else None
                    parameters = ("Kind", "Query", "Exact")
                    old_target, old_commit, old_paths = design_evidence.search_target(asked)
                    expected_targets = design_evidence.rerun_targets(old_target, searched, frozen, design_evidence.search_target(found)[0] if found else None)
                    # Ranking Part records returned positions. A changed result count is expected on new ground.
                    old_part = design_evidence.unquoted(asked.get("Ranking Part", "none"))
                    new_part = design_evidence.unquoted(found.get("Ranking Part", "none")) if found else "none"
                    if (not found or current not in design_evidence.names_of_text(found.get("Goals")) or
                            design_evidence.entry_version(entries[rerun[0]])[0] != major or
                            any(found.get(field) != asked.get(field) for field in parameters) or
                            design_evidence.search_target(found)[0] not in expected_targets or design_evidence.search_target(found)[1:] != (old_commit, old_paths) or
                            ("none" not in (old_part, new_part) and old_part.split()[:1] != new_part.split()[:1]) or
                            design_cold_parts_problems.cold_parts_problems(rerun[2], design_evidence.JUDGMENT) or
                            design_stamp_problems.stamp_problems(root, text, design_evidence.JUDGMENT, entries[:rerun[0]], rerun[1])):
                        problems.append("the rerun must verify the original question and search scope for " + current)
                        continue
                    asked = dict(found, Search=key)
                target, commit, narrowed = design_evidence.search_target(asked)
                if not frozen:
                    try:
                        import search as search_api
                        ground = {design_evidence.CURRENT_FILES: design_evidence.COMMITTED_FILES, design_evidence.CURRENT_FIXTURES: design_evidence.COMMITTED_FIXTURES}.get(target, target) if searched else target
                        snapshot = search_api.snapshot(root, target=ground, commit=commit, paths=narrowed, verify_contents=True)
                    except Exception as exc:
                        problems.append("cannot verify search %s: %s" % (key, exc))
                        continue
                    if design_evidence.unquoted(asked.get("Snapshot", "")) != snapshot:
                        problems.append("rerun search %s on the rebuilt ground and assess newly reached places for %s" % (key, current))
                        continue
                searches.append((report[0], dict(asked, Goals=current)))
                renewed[report[0], original, current, key] = asked
                continue
            area = design_evidence.place_of(row.get("Area", ""))
            assessment = next((a for a in rep["records"]["Read Assessments"] if design_evidence.place_of(a.get("Area", "")) == area), None)
            identified = design_evidence.resolve_report_name(plan, "goal", original, design_evidence.report_version(rep))
            record = identified[0] if identified else original
            spellings = {original, current, identified[1] if identified else original} - {None}
            later = any(source_major < m < major and a == area and spelling in spellings
                        for (m, a, _), spelling in judged_names.items())
            if not area or not assessment or later or eligible.get((source_major, area, record)) != report[0]:
                problems.append("superseded or missing original verdict in " + report[0])
                continue
            key = (area, current)
            verdict = next((v for v in design_evidence.assessment_verdicts(assessment) if v.get("Goal") == original), None)
            impacts = set(design_evidence.names_of_text(row.get("Impact")))
            joint = "Verdicts" not in assessment and len(design_evidence.names_of_text(assessment.get("Goals"))) > 1
            if ("Attribution" in row) != joint:
                problems.append("Attribution belongs only on an older joint verdict")
                continue
            if not verdict and original in design_evidence.names_of_text(assessment.get("Goals")):
                quote = row.get("Attribution", "")
                if quote and quote in assessment.get("Reason", ""):
                    verdict = assessment
            if (not verdict or not impacts or not impacts <= set(design_evidence.names_of_text(verdict.get("Impact"))) or
                    ("Verdicts" in assessment and impacts != set(design_evidence.names_of_text(verdict.get("Impact")))) or key in seen):
                problems.append("unattributed, duplicate or unsupported verdict for %s at %s" % (current, design_evidence.cite(area)))
                continue
            supporting = design_evidence.names_of_text(row.get("Searches"))
            if supporting == ["none"]:
                supported = design_evidence.directly_assigned(rep, area, original)
            else:
                originals = {s["Search"] for s in rep["records"]["Searches"]
                             if original in design_evidence.names_of_text(s.get("Goals")) and design_evidence.search_reaches_area(s, area)}
                supported = bool(originals) and set(supporting) == originals and all(
                    design_evidence.search_reaches_area(renewed.get((report[0], original, current, k), {}), area) for k in originals)
            if not supported:
                problems.append("re-establish the direct assignment or supporting searches for %s at %s" % (current, design_evidence.cite(area)))
                continue
            digest = row.get("Evidence Fingerprint", "")
            original_digest = design_evidence.evidence_marks(rep).get(area)
            legacy_ground = not original_digest and any(
                path == report[0] and search["Goals"] == current and search.get("Snapshot") == original_search.get("Snapshot")
                and design_evidence.search_target(original_search)[0] in (design_evidence.CURRENT_FILES, design_evidence.COMMITTED_FILES)
                and any(design_evidence.covers(p, area) or design_evidence.covers(area, p) for p in design_evidence.place_list(original_search.get("Places", "")))
                for path, search in searches for original_search in rep["records"]["Searches"]
                if search.get("Search") == original_search.get("Search"))
            if (not re.fullmatch(r"[0-9a-f]{64}", digest) or not (original_digest == digest or legacy_ground)
                    or not frozen and design_evidence.evidence_fingerprint(root, area, kept) != digest):
                problems.append("the evidence has changed or cannot be verified for %s at %s" % (current, design_evidence.cite(area)))
                continue
            seen.add(key)
            evidence[key] = impacts, report[0]
    return evidence, searches, problems


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def draft_admissions(value):
    """Draft links for the builder to explain, retaining every earlier question independently."""
    design, pairs = design_evidence.design_file(value[0]), value[1:]
    if design is None:
        return 2
    mapping = [tuple(p.split("=", 2)) for p in pairs]
    if not mapping or any(len(m) < 2 or not all(m[:2]) for m in mapping):
        sys.stderr.write("--draft-admissions takes a design and at least one OLD=NEW pair of goal names\n")
        return 2
    raw = design.read_bytes().decode("utf-8")
    text = design_evidence.expanded(raw.replace("\r\n", "\n"))
    inputs = research_inputs(design, text)
    plan, entries, root = design_evidence.read_plan(text), design_evidence.log_entries(text), design_evidence.repo_root()
    major = design_evidence.current_major(entries)
    mapping = [(m[0], m[1], m[2].strip() if len(m) == 3 else "") for m in mapping]
    unknown = sorted({new for _, new, _ in mapping if new not in plan["goals"]})
    if major < 2 or not design_evidence.agreed_before(entries, len(entries)) or unknown:
        sys.stderr.write("--draft-admissions drafts for a rebuilt design whose goals are agreed in its current major "
                         "version, each NEW one of them%s\n" % (": not " + ", ".join(unknown) if unknown else ""))
        return 2
    if dict(design_evidence.read_design(design)[1]).get("Status") != "in-progress":
        print("Cannot change a frozen design")
        return 2
    sources, _, _ = design_current_support.earlier_research(design, text, plan, entries, root)
    prior = design_evidence.carried_forward(design_evidence.frame_parts(text))
    links = design_evidence.question_links(prior) if prior else []
    if prior and (not links or "**Verdicts:**" in prior or "**Searches:**" in prior):
        print("Keep the existing admissions. An explicit comparison is needed to replace their form.")
        return 1
    lines = ["### " + design_evidence.CARRIED_FORWARD[0], "", prior.rstrip().replace("**Links:**", "**Records:**", 1) if prior else "**Records:**"]
    for old, goal, basis in dict.fromkeys(mapping):
        requested, sep, name = old.partition(":")
        if sep:
            old = name
        versions = [design_evidence.entry_version(entries[i])[0] for i, _, rep in sources.values()
                    if design_evidence.entry_version(entries[i])[0] < major and
                    (any(v.get("Goal") == old for a in rep["records"]["Read Assessments"]
                         for v in design_evidence.assessment_verdicts(a)) or
                     any(old in design_evidence.names_of_text(s.get("Goals")) for s in rep["records"]["Searches"]))]
        versions = {str(v) for v in versions if not sep or str(v) == requested}
        if len(versions) > 1:
            print("Choose the earlier major for " + old + " as MAJOR:OLD=NEW=BASIS")
            return 1
        if not versions:
            print("No earlier question for " + old)
            return 1
        version = versions.pop()
        previous = [r for r in links if (r.get("Earlier Major"), r.get("Original Goal"), r.get("Goal")) == (version, old, goal)]
        if previous:
            if basis and not any(r.get("Basis") == basis for r in previous):
                print("The existing link has a different basis for " + old)
                return 1
            continue
        if not basis or len(basis.splitlines()) != 1:
            print("Supply the comparison for " + old + " as OLD=NEW=BASIS")
            return 1
        key = next("link-%d" % n for n in range(1, len(links) + 2) if not any(r.get("Link") == "link-%d" % n for r in links))
        row = {"Link": key, "Earlier Major": version,
               "Original Goal": old, "Goal": goal,
               "Basis": basis}
        links.append(row)
        lines.extend(("  - " if key == "Link" else "    ") + "**%s:** %s" % (key, field)
                     + (" \\" if key != "Basis" else "") for key, field in row.items())
        lines.append("")
    verdicts, searches, gaps = design_assessments.linked_research(design, text, plan, links)
    if prior and len(lines) == 3:
        print("Kept the original links and their grounds")
        for issue in gaps:
            print(issue)
        return int(bool(gaps))
    new_text = design_evidence.with_admissions(text, "\n".join(lines).rstrip("\n"))
    if new_text is None:
        print("The design's frame holds no Assessed Areas for the links to follow")
        return 2
    design_with_entry.write_research(design, raw, new_text, inputs)
    print("== draft-admissions " + design.stem)
    print("%d verdict%s and %d search%s admitted" % (len(verdicts), "" if len(verdicts) == 1 else "s",
                                                    len(searches), "" if len(searches) == 1 else "es"))
    for why in sorted(gaps):
        print("  for research: " + why)
    print("%d left for research\n" % len(gaps))
    return 1 if gaps else 0


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def write_assessed_areas(value):
    """--write-assessed-areas DESIGN: the frame's Assessed Areas written from the design's research, the prose beside
    them kept. A completed retirement clears the last area. Without research, or with only gaps, keep the
    frame. Return 0 for areas written without gaps, 1 for gaps or no remaining area, 2 for an invalid design."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    raw = design.read_bytes().decode("utf-8")
    text = design_evidence.expanded(raw.replace("\r\n", "\n"))
    inputs = research_inputs(design, text)
    if dict(design_evidence.read_design(design)[1]).get("Status") != "in-progress":
        print("Cannot change a frozen design")
        return 2
    held = next((h for h in reading.headings(text) if tuple(h.lineage) == ("The Design Frame", design_evidence.AREAS)), None)
    if held is None:
        print("The design's frame holds no Assessed Areas to write")
        return 2
    plan = design_evidence.read_plan(text)
    evidence, _, gaps = admitted_research(design, text, plan)
    reports = design_evidence.research_reports(design, text)
    gaps += design_comparisons.fold_supported(design, text, plan, reports, evidence)
    declined, lines, count, left = design_evidence.declined_places(text), ["**Records:**"], 0, 0
    for place in sorted({area for area, _ in evidence}, key=design_evidence.cite):
        given = design_evidence.contributions(evidence, place)
        impact = design_evidence.combined_impact(given)
        if not given:
            continue
        if "changes" in impact and place in declined:
            left += 1
            continue
        count += 1
        lines += ["  - **Area:** %s \\" % design_evidence.cite(place), "    **Impact:**"] + ["      - " + i for i in sorted(impact)]
        lines += ["", "    **Assessments:**"]
        for goal, (_, paths) in sorted(given.items()):
            lines += ["      - **Goal:** %s \\" % goal, "        **Reports:**"]
            lines += ["          - " + design_evidence.cite((path, None, None)) for path in sorted(design_current_support.report_set(paths))] + [""]
    completed = bool(evidence or reports and not gaps)
    if completed:
        whole = text.split("\n")
        before, after = design_evidence.beside_records(whole[held.line:held.subtree_ends - 1])
        body = lines if count else [design_evidence.NOT_YET_STATED, ""]
        design_with_entry.write_research(design, raw, "\n".join(whole[:held.line] + [""] + before + body + after + whole[held.subtree_ends - 1:]), inputs)
    print("== write-assessed-areas " + design.stem)
    for why in sorted(gaps):
        print("  for research: " + why)
    why = ("" if count else ": each area that would change is declined" if left else
           ": no verdict of the design's research contributes" if completed else
           ": the design's research gives no verdict, and its frame stands as it was")
    print("%d assessed area%s written%s\n" % (count, "" if count == 1 else "s", why))
    return 0 if count and not gaps else 1


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def verdict_lineage(design, text, plan, reports):
    evidence, _, problems = admitted_research(design, text, plan)
    problems += design_comparisons.fold_supported(design, text, plan, reports, evidence)
    locations = {area for area, _ in evidence}
    left = design_evidence.declined_places(text)
    frame = {}
    for item in design_evidence.records_read(design_evidence.frame_parts(text).get(design_evidence.AREAS)) or []:
        fields = design_evidence.values_of(item)
        if "Area" not in fields:
            continue
        place = design_evidence.place_of(str(record_types.value_of(fields["Area"])))
        if not place:
            continue
        frame[place] = set(design_evidence.names_of(fields["Impact"]) or []) if "Impact" in fields else set()
        sources = {}
        raw = record_types.value_of(fields["Assessments"]) if "Assessments" in fields else []
        for row in raw if isinstance(raw, list) else []:
            source = design_evidence.as_record(row)
            goal = source.get("Goal")
            paths = design_evidence.place_list(source.get("Reports", source.get("Report", "")))
            if (goal in sources or not paths or any(any(p[1:]) for p in paths)
                    or len(set(paths)) != len(paths) or ("Reports" in source) == ("Report" in source)):
                problems.append("duplicate or invalid Assessment Source for %s in %s" % (goal, design_evidence.cite(place)))
            sources[goal] = {p[0] for p in paths}
        expected = design_evidence.contributions(evidence, place)
        if place in left and "changes" in design_evidence.combined_impact(expected):
            problems.append("declined or handed-on change still in Assessed Areas: " + design_evidence.cite(place))
        if place not in locations or not expected:
            problems.append("no contributing verdict for assessed area " + design_evidence.cite(place))
        if frame[place] != design_evidence.combined_impact(expected):
            problems.append("combined Impact disagrees with the effective verdicts for " + design_evidence.cite(place))
        if sources != {g: design_current_support.report_set(path) for g, (_, path) in expected.items()}:
            problems.append("Assessments must identify every contributing goal and original report for " + design_evidence.cite(place))
    for place in locations:
        impact = design_evidence.combined_impact(design_evidence.own_at(evidence, place))
        if impact and place not in frame and not ("changes" in impact and place in left):
            problems.append("effective verdict for %s needs a frame entry or a supported scope decision" % design_evidence.cite(place))
    reached = set()
    for step in plan["steps"]:
        goals = {g for _, (parent, gs, _) in plan["objectives"].items() if parent == step["name"] for g in gs}
        for place in design_evidence.standing_places(str(record_types.value_of(step["fields"]["What"]))) if "What" in step["fields"] else []:
            supported = set()
            for area, impacts in frame.items():
                if "changes" not in impacts or not design_evidence.covers(area, place):
                    continue
                if any("changes" in impact for g, (impact, _) in design_evidence.at_place(evidence, place).items() if g in goals):
                    supported.add(area)
            if not supported:
                problems.append("step %s has no surviving change verdict for its goals at %s" % (step["name"], design_evidence.cite(place)))
            reached.update(supported)
    if design_evidence.review_stage(text) == "proposal":
        return problems
    problems.extend("no step reaches the change at " + design_evidence.cite(p) for p, impacts in frame.items() if "changes" in impacts and p not in reached)
    return problems


def research_inputs(design, text):
    """Snapshot the original report bytes before a revision uses them."""
    root = design_evidence.design_folder(design).resolve()
    if design_evidence.own_names(design) is None:
        raise design_evidence.ResearchError("expected an active design in its own plans folder")
    inputs = []
    for kind, number, _ in design_evidence.log_entries(text):
        if kind == design_evidence.JUDGMENT:
            path = design_evidence.report_file(design, kind, number)
            if not path.resolve().is_relative_to(root):
                raise design_evidence.ResearchError("research outside the design folder")
            inputs.append((path, path.read_bytes() if path.is_file() else None))
    return inputs


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
def move_research(value):
    """Move the current design's inline evidence without looking up or changing a verdict."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    raw = design.read_bytes().decode("utf-8")
    text = raw.replace("\r\n", "\n")
    status = dict(design_evidence.opening_fields(design_evidence.header_text(text))).get("Status")
    if status not in ("in-progress", "approved", "applying") or design_evidence.own_names(design) is None:
        return design_evidence.report("move-research", [(design.stem, "expected an active design")])
    record = design_evidence.record_of(text)
    if record:
        if record[1].parent.parent.resolve() != design_evidence.design_folder(design).resolve():
            raise design_evidence.ResearchError("wrong design for the research file")
        print("Research already stands in", record[1].as_posix())
        return 0
    inputs = research_inputs(design, text)
    problems = design_evidence.frame_parts(text)
    if design_evidence.AREAS not in problems:
        return design_evidence.report("move-research", [(design.stem, "missing Assessed Areas")])
    print("Research moved to", design_with_entry.write_research(design, raw, text, inputs).as_posix())
    return 0

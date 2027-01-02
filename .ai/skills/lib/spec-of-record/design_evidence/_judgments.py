"""Judgments for design documents."""

from . import _earlier as design_earlier
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _handback as design_handback
import search as search_api
from . import _part_span as design_part_span
from . import _plan as design_plan
from . import _report_fields as design_report_fields
from . import _research_view as design_research_view
from . import _step_form as design_step_form
from . import _values_of as design_values_of
from . import _vocabulary as design_vocabulary
from . import _what_paths as design_what_paths
from . import _workstack as design_workstack
from pathlib import Path
import record_types
import spec_text
import collections
import re
import reading
import subprocess


def a_design(path):
    """-> whether a path is a design document's, a working file in a plans folder. A brief, which stands beside the
    plans folders, is none."""
    return path.endswith(".md") and design_workstack.is_working_file(path) and "/plans/" in "/" + path and "/plans/briefs/" not in "/" + path


# @canon-spec specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def versions_read(root, design_text, search_commits=()):
    """-> a reading, given a path and the key of the Search naming it or None, of the file's text in each version its
    check could read: as it stands at root, as it stood before the design's changes and as the commit search_commits gives that
    Search held it, None standing for a directory, and design_text first for the design it is the text of."""
    root, trees = Path(root), {}
    name = dict(design_forms.opening_fields(design_forms.header_text(design_text))).get("Name")
    folder = design_vocabulary.CODE_PLANS if design_workstack.design_scope_of(design_text) == spec_text.CODE else "design-specs"
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, a place removed by the work is found in the copy
    earlier = design_earlier.before(root)

    def tree(commit):
        if commit not in trees:
            try:
                trees[commit] = spec_text.CommitTree(root, commit)
            except (OSError, subprocess.CalledProcessError, ValueError, UnicodeDecodeError):
                trees[commit] = None
        return trees[commit]

    def texts(path, search=None):
        held = [design_text] if name and path == f".ai/plans/{folder}/{name}.md" else []
        for base in [root] + [t for t in (earlier and earlier.tree, tree(search_commits[search]) if search in search_commits else None) if t]:
            try:
                node = base / path
                if node.is_file():
                    held.append(node.read_text(encoding="utf-8").replace("\r\n", "\n"))
                elif node.is_dir():
                    held.append(None)
            except (OSError, subprocess.CalledProcessError, UnicodeDecodeError):
                continue
        return held

    return texts


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
# @canon-spec specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def unresolved_places(root, design_text, places, search_commits):
    """-> a problem line for each of places, each a (place, Search), that resolves in no version its check could
    read, naming the first of its file, section or part that is missing. A place is looked up in the files as they
    stand at root, as they stood before the design's changes and, for a Search's places, as the commit search_commits gives
    that Search; a place naming a step's Draft is looked up in design_text."""
    texts, out, seen = versions_read(root, design_text, search_commits), [], set()
    for place, search in places:
        if (place, search) in seen:
            continue
        seen.add((place, search))
        path, lineage, selector = place
        held = texts(path, search)
        if not held:
            out.append("%s names a file that stands in no version its check could read: %s" % (design_report_fields.cite(place), path))
            continue
        files = [t for t in held if t is not None]
        if lineage and not any(lineage in spec_text.lineages(t) for t in files):
            out.append("%s names a section that stands in no version its check could read: %s" % (design_report_fields.cite(place), lineage))
            continue
        key = "; ".join(reading.squeeze(p) for p in selector.split(";")) if selector else ""
        if key and not a_design(path) and not any(holds_part(t, lineage, key) for t in files):
            out.append("%s names a part that stands in no version its check could read: %s" % (design_report_fields.cite(place), selector))
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def holds_part(text, lineage, key):
    """-> whether a file's text holds the keyed part a key names within the section a lineage names, or within any
    section where the lineage is empty: a record or a table's row whose key equals the key, read as the search
    lists a file's keyed parts."""
    rows = search_api.markdown_lines(text)
    return any(k == key and (not lineage or title == lineage)
               for title, k, _, _ in search_api.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search_api.markdown_headings(rows)))


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def words_at(text, lineage, key):
    """-> what a file's text holds at a place, each run of its white space one space: the whole of it, the section a
    lineage names with every section within it, or the keyed part a key names, or None for a missing
    part; None where it holds no such section."""
    lines, secs = text.split("\n"), spec_text.sections(text)
    if lineage and lineage not in secs:
        return None
    at = sorted(search_api.whole_section(secs, lineage)) if lineage else range(len(lines))
    if key:
        rows, key = search_api.markdown_lines(text), reading.squeeze(key)
        parts = search_api.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search_api.markdown_headings(rows))
        at = next((range(first - 1, last) for title, k, first, last in parts
                   if k == key and (not lineage or title == lineage)), None)
        if at is None:
            return None
    return " ".join(" ".join(lines[n] for n in at if n < len(lines)).split())


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Finding's Quoted Words
def quoted_problems(root, design_text, rep):
    """-> [(rule, message)]: each item of a Finding's Quoted Words out of its double quotation marks, or standing at
    none of the Places beside it in any version its check could read. Evidence naming a design whose Version, 0.1.0
    where its header leaves it out, is no longer the one the report read is passed over."""
    texts, out = versions_read(root, design_text), []
    version = dict(design_forms.opening_fields(design_forms.header_text(design_text))).get("Version")
    moved_on = (design_vocabulary.FIRST_VERSION if version is None else design_vocabulary.parse_version(version)) != design_report_fields.report_version(rep)
    for finding in rep["records"]["Findings"]:
        for evidence in finding.get("Evidence") or []:
            quoted = evidence.get("Quoted Words", "") if isinstance(evidence, dict) else ""
            places = design_report_fields.place_list(evidence.get("Places", "")) if quoted else []
            if moved_on and any(a_design(p) for p, _, _ in places):
                continue
            read_ = [(place, t) for place in places for t in texts(place[0])]
            held = [words_at(t, place[1], place[2]) for place, t in read_ if t is not None]
            folders = [design_report_fields.cite(place) for place in places if (place, None) in read_]
            for item in filter(None, (line.strip() for line in quoted.split("\n"))):
                words = re.fullmatch(r'"(.+)"', item)
                if not words:
                    said = "holds a Quoted Words item outside double quotation marks"
                elif any(" ".join(words[1].split()) in h for h in held if h):
                    continue
                else:
                    said = "quotes words that stand at none of its Places"
                    if folders:
                        said += ", and %s is a directory, which holds no words, so its Places must name the file" % folders[0]
                out.append((design_handback.QUOTED_RULE, "Finding %s %s: %s" % (finding.get("Finding", ""), said, item)))
    return out


def settled_findings(settlement):
    """-> the keys of the Findings a Settlement settles, one to an item of its Settled Findings."""
    return [k.strip().strip("`").strip() for k in settlement.get("Settled Findings", "").split("\n") if k.strip()]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts
def last_words(rep):
    """-> {a Finding's key: the verdict it is counted by}: the Verdict of the Settlement settling it, else its own while no
    Settlement settles it."""
    out = {f.get("Finding", ""): f.get("Verdict", "") for f in rep["records"]["Findings"]}
    for s in rep["settlements"]:
        for k in settled_findings(s):
            if k in out:
                out[k] = s.get("Verdict", "")
    return out


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
def report_counts(rep):
    """-> each count of a check's entry from its report, each Finding counted once, by the Verdict of the
    Settlement settling it."""
    words = collections.Counter(last_words(rep).values())
    return {field: words[word] for field, word in design_report_fields.COUNTED.items()}


def cause_key(value, report_rel):
    """-> the key of the Cause of the report at report_rel a value names, by its key alone or by a reference; else None."""
    place = design_report_fields.place_of(value)
    if place is None:
        return value.strip() or None
    if place[0] == report_rel and place[1] == "Causes" and (place[2] or "").startswith("Cause: "):
        return place[2][len("Cause: "):]
    return None


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def goal_judgment_problems(rep, ctx):
    """Check the report author's account. Accepted cold parts never reach this check."""
    title = rep["title"]
    part_held = design_report_fields.GOAL_JUDGMENTS in dict(rep["parts"])
    basis = title.get(design_report_fields.GOAL_COMPARISON, ("",))[0]
    stopped = design_report_fields.STOPPED_AT in title
    preapproval = ctx["kind"] == design_report_fields.REVIEWS[0] or ctx["trace_outcome"]
    out = []
    if stopped and (not preapproval or title[design_report_fields.STOPPED_AT][0].strip("`") != design_report_fields.THE_STRUCTURE):
        out.append((design_report_fields.FORM_RULE, "Stopped At is the structure in a pre-approval review"))
    logged = ctx.get("logged", False)
    changes = design_vocabulary.steer_changes(ctx["design_text"])
    entries = ctx["entries"]
    version = design_report_fields.report_version(rep)
    history = design_vocabulary.versions(entries, changes) if preapproval and not logged else []
    if preapproval and not logged and version is not None:
        if version > (history or [design_vocabulary.FIRST_VERSION])[-1]:
            out.append((design_report_fields.FORM_RULE, "the review names a future design version"))
        elif not any(v == version and design_forms.agreed_before(entries, i + 1, version) for i, v in enumerate(history)):
            out.append((design_report_fields.FORM_RULE, "the review needs a version the log held with agreed goals"))
    if stopped and not logged:
        if ctx.get("stage") == "proposal":
            out.append((design_report_fields.FORM_RULE, "a proposal has no steps at which to stop"))
        structural_rules = {
            ("specs/methodology/rule-checks/step-objective.md", "Step Objective § Semantic Checks", "Name: objective-serves-its-goals"),
            ("specs/methodology/rule-checks/step-objective.md", "Step Objective § Semantic Checks", "Name: objective-states-an-outcome"),
            ("specs/methodology/rule-checks/frame-outcome.md", "Frame Outcome § Semantic Checks", "Name: outcome-upheld"),
        }
        failures = [f for f in rep["records"]["Findings"] if f.get("Verdict") in design_report_fields.MARKS]
        affected = {n for f in failures for k in ("Affected Step Objectives", "Affected Frame Outcomes")
                    for n in design_research_view.names_of_text(f.get(k)) if n != "none"}
        cited = {p for f in failures for p in design_what_paths.named_places(f.get(design_report_fields.BROKEN_RULES, ""))}
        if not affected and not structural_rules.intersection(cited):
            out.append((design_report_fields.FORM_RULE, "a structural stop needs a marked finding about the plan's structure"))
    if not preapproval or stopped:
        if part_held or design_report_fields.GOAL_COMPARISON in title or design_report_fields.FRAME_JUDGMENTS in dict(rep["parts"]) or design_report_fields.FRAME_COMPARISON in title:
            out.append((design_report_fields.FORM_RULE, "goal judgments and their comparison belong only to a full pre-approval review"))
        return out
    if design_report_fields.GOAL_JUDGMENTS in ctx.get("written_before", ()):
        return out
    judgments = rep["records"][design_report_fields.GOAL_JUDGMENTS]
    if not judgments:
        out.append((design_report_fields.FORM_RULE, "a full pre-approval review holds no goal judgments"))
    if basis not in (design_report_fields.COMPARED_GOALS, design_report_fields.REVIEWER_ACCOUNT):
        out.append((design_report_fields.FORM_RULE, "a full pre-approval review must state its Goal Comparison"))
    expected = None
    frame_known = False
    if not logged:
        version = version or design_vocabulary.FIRST_VERSION
        current = (history or [design_vocabulary.FIRST_VERSION])[-1]
        later_parts = {part for entry in entries if entry[0] == "steer" and design_vocabulary.entry_version(entry) > version
                       for name in design_vocabulary.set_names(entry) for part in design_vocabulary.changes_parts(changes.get(name))}
        goals_known = version[0] == current[0] and "the goals" not in later_parts
        frame_known = goals_known and later_parts.isdisjoint({"the Scope", "the Approach", "the Frame Outcomes"})
        if goals_known:
            expected = {r.get("Name"): r.get("Description") for r in
                        map(dict, design_field_of.records(design_part_span.section(ctx["design_text"], "Design Goals")) or [])}
        required = design_report_fields.COMPARED_GOALS if expected is not None else design_report_fields.REVIEWER_ACCOUNT
        if basis != required:
            out.append((design_report_fields.FORM_RULE, "Goal Comparison must read %s" % required))
    findings = {f.get("Finding"): f for f in rep["records"]["Findings"]}
    plan = design_plan.read_plan(ctx["design_text"])
    seen = set()
    for judgment in judgments:
        goal = judgment.get("Goal", "")
        if goal in seen:
            out.append((design_report_fields.FORM_RULE, "repeated goal judgment for " + goal))
        seen.add(goal)
        if (not logged and any(spelling == goal for (_, kind, _), events in plan["name_history"].items()
                               if kind == "goal" for _, spelling in events)
                and not design_step_form.resolve_report_name(plan, "goal", goal, version)):
            out.append((design_report_fields.FORM_RULE, "no historical binding for goal judgment " + goal))
        if expected is not None and (goal not in expected or judgment.get("Wording") != expected[goal]):
            out.append((design_report_fields.FORM_RULE, "unrecognized goal or wording for " + goal))
        for question in ("Outcome Only", "Genuine Change"):
            answer = judgment.get(question)
            if answer == "met":
                continue
            finding = findings.get(answer, {})
            if finding.get("Verdict") != "design flaw" or goal not in design_research_view.names_of_text(finding.get("Affected Goals")):
                out.append((design_report_fields.FORM_RULE, "%s for %s needs an upheld design flaw on this goal" % (question, goal)))
    if expected is not None:
        out.extend((design_report_fields.FORM_RULE, "missing goal judgment for " + goal) for goal in sorted(expected.keys() - seen))
    if design_report_fields.FRAME_JUDGMENTS not in ctx.get("written_before", ()):
        for judgment in judgments:
            if not judgment.get("Reason", "").strip():
                out.append((design_report_fields.FORM_RULE, "missing directional reason for goal " + judgment.get("Goal", "")))
        out.extend(frame_judgment_problems(rep, ctx, findings, frame_known))
    return out


def frame_finding_places(finding):
    """The places named by the evidence for a failed frame judgment."""
    return {place for evidence in finding.get("Evidence", []) if isinstance(evidence, dict)
            for place in design_report_fields.place_list(evidence.get("Places", ""))}


# @canon-spec specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def frame_judgment_problems(rep, ctx, findings, frame_known):
    """Compare the frame of the version read when available. Failures name the exact part judged."""
    out = []
    basis = rep["title"].get(design_report_fields.FRAME_COMPARISON, ("",))[0]
    if basis not in (design_report_fields.COMPARED_FRAME, design_report_fields.REVIEWER_ACCOUNT):
        out.append((design_report_fields.FORM_RULE, "a full pre-approval review must state its Frame Comparison"))
    elif not ctx.get("logged") and basis != (design_report_fields.COMPARED_FRAME if frame_known else design_report_fields.REVIEWER_ACCOUNT):
        out.append((design_report_fields.FORM_RULE, "Frame Comparison must read " + (design_report_fields.COMPARED_FRAME if frame_known else design_report_fields.REVIEWER_ACCOUNT)))
    framed = design_part_span.frame_parts(ctx["design_text"]) if frame_known else {}
    parts = [(heading, field) for heading, field, _, _ in design_vocabulary.FRAME_RECORDS] + [(design_vocabulary.OUTCOMES, "Records")]
    expected = {}
    for heading, field in parts:
        for item in design_field_of.records_read(framed.get(heading), field) or []:
            fields = design_values_of.values_of(item)
            if "Name" in fields and "Description" in fields:
                expected[record_types.value_of(fields["Name"])] = (heading, record_types.value_of(fields["Description"]))
    headings = {"The Design Frame § " + heading for heading, _ in parts}
    judgments = rep["records"][design_report_fields.FRAME_JUDGMENTS]
    if not judgments:
        out.append((design_report_fields.FORM_RULE, "a full pre-approval review holds no frame judgments"))
    seen = set()
    for judgment in judgments:
        part = judgment.get("Part", "")
        if part in seen:
            out.append((design_report_fields.FORM_RULE, "repeated frame judgment for " + part))
        seen.add(part)
        item = expected.get(part)
        if frame_known and (item is None or judgment.get("Wording") != item[1]):
            out.append((design_report_fields.FORM_RULE, "unrecognized frame part or wording for " + part))
        if not judgment.get("Reason", "").strip():
            out.append((design_report_fields.FORM_RULE, "missing directional reason for frame part " + part))
        if judgment.get("Direction") == "met":
            continue
        finding = findings.get(judgment.get("Direction"), {})
        places = frame_finding_places(finding)
        possible = {"The Design Frame § " + item[0]} if item else headings
        if finding.get("Verdict") != "design flaw" or not any(
                (ctx["design_rel"], heading, "Name: " + part) in places for heading in possible):
            out.append((design_report_fields.FORM_RULE, "Direction for " + part + " needs an upheld design flaw naming this frame part"))
    if frame_known:
        out.extend((design_report_fields.FORM_RULE, "missing frame judgment for " + part) for part in sorted(expected.keys() - seen))
    return out

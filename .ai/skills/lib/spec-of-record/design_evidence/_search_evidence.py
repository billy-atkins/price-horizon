"""Search evidence for design documents."""

import constructs
from . import _application_research_chosen as design_application_research_chosen
from . import _citation_file as design_citation_file
from . import _drafts as design_drafts
from . import _earlier as design_earlier
from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _handback as design_handback
from . import _judgments as design_judgments
from . import _legacy_places as design_legacy_places
from . import _part_span as design_part_span
from . import _report_fields as design_report_fields
from . import _require as design_require
from . import _research_view as design_research_view
from . import _step_form as design_step_form
from . import _text_at as design_text_at
from . import _vocabulary as design_vocabulary
from . import _workstack as design_workstack
from pathlib import Path
import record_types
import spec_text
import re
import reading


def scope_files(root, tracked):
    """-> the operative files in Spec of Record's scope, tracked or new, the working files aside."""
    scope = spec_text.scope_paths(root)
    if tracked is None:
        paths = [s for s in scope if (root / s).is_file()]
        paths.extend(p.relative_to(root).as_posix() for s in scope if (root / s).is_dir()
                     for p in (root / s).rglob("*") if p.is_file())
    else:
        paths = [p for p in tracked if any(p == s or p.startswith(s.rstrip("/") + "/") for s in scope)]
    walked = {p.relative_to(root).as_posix() for p in spec_text.indexed(root, "specs")}
    return sorted(p for p in paths if p and not design_workstack.is_working_file(p)
                  and spec_text.durable_kind(p) == spec_text.OPERATIVE and (not p.startswith("specs/") or p in walked))


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
# the field a canon design's Scope held before research searched every operative file, naming the sub-scopes its
# research was settled on: read only for the ground of a Search logged before a Search held a Kind
SEARCH_SUB_SCOPES = "Search Sub-scopes"


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § A Logged Report § A Search Holding a Pattern
def search_ground(root, design_rel, design_text, target, kept):
    """-> a function giving a Search's ground as {path: text}, read once: the design document and the files of each
    scope a design may declare that a file its steps' What names lies in, read as a reader naming the scope reads it,
    a canon design's own Scope among them, with, for canon-specs, the files of each sub-scope its frame's Search
    Sub-scopes names, and, for application-specs, the code; the working files aside."""
    held = {}

    def ground():
        if not held:
            tree, declared = spec_text.scope_tree(root), set(design_workstack.declared_scopes())

            def scopes(p):
                # the scopes a design may declare whose readers read a file, a file outside the scope `other`'s
                if design_workstack.is_working_file(p):
                    return set()
                if spec_text.durable_kind(p.rstrip("/")) == spec_text.FIXTURE:
                    return {spec_text.FIXTURE_FILES}
                return (tree.read_by(p) & declared) or ({spec_text.OTHER} if tree.scope_naming(p) is None else set())
            # a canon design's ground holds the canon's sub-scopes before its steps' What names a file
            design_scope = design_workstack.design_scope_of(design_text)
            held_scopes = {s for p in target for s in scopes(p)} - {spec_text.FIXTURE_FILES} | ({spec_text.CANON_SPECS} if design_scope == spec_text.CANON_SPECS else set())
            field = design_field_of.field_of(design_part_span.frame_parts(design_text).get("Scope"), SEARCH_SUB_SCOPES)
            settled = set(design_step_form.names_of(field) or []) if spec_text.CANON_SPECS in held_scopes and field is not None else set()
            tracked = spec_text.tracked(root, others=True)
            scope = set(scope_files(root, tracked)) if settled or tracked is None else set()
            if tracked is None:
                tracked = set(scope)
                if spec_text.APPLICATION_SPECS in held_scopes:
                    for folder in tree.top_paths([spec_text.CODE]):
                        tracked.update(p.relative_to(root).as_posix() for p in (root / folder).rglob("*") if p.is_file())
            for path in sorted(set(tracked) | set(kept or ())):
                k = scopes(path)
                if k & held_scopes or (path in scope and settled.intersection(tree.sub_scopes_of(path))) \
                        or (spec_text.APPLICATION_SPECS in held_scopes and spec_text.CODE in k):
                    text = design_text_at.text_at(root, path, kept)
                    if text is not None:
                        held[path] = text
            held[design_rel] = design_text
        return held
    return ground

# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § A Logged Report § A Search Holding a Pattern
# the fields a Search held before its record held a Kind, under which a report the log holds is still read
LOGGED_SEARCH_FIELDS = ("Search", "For", "Pattern", "Places", "Goals")

# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search
# the kind of search giving a part of a ranking, every other giving every place
# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search
MEANING = "meaning"
# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Search Targets
CURRENT_FILES, COMMITTED_FILES, WORKING_FILES_TARGET = "current-operative-files", "committed-operative-files", "working-files"
# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Search Targets
CURRENT_FIXTURES, COMMITTED_FIXTURES = "current-fixture-files", "committed-fixture-files"


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def earlier_targets(root):
    """-> {a name a target held before: the target it is read as}, read from the table of earlier names standing
    beside the Search record type in the canon the root holds, so no code holds such a name; {} where the canon holds no
    such table."""
    held = earlier_targets.held
    key = str(root)
    if key not in held:
        path = Path(root) / "specs/methodology/working-files/checks-report/search.md"
        table = record_types.table_holding(spec_text.read(path), "Earlier Name") if path.is_file() else None
        at = table[0].index("Read As") if table and "Read As" in table[0] else None
        held[key] = {unquoted(row[0]): unquoted(row[at]) for row in table[1] if at < len(row)} if at is not None else {}
    return held[key]
earlier_targets.held = {}

# where a question names nothing to ask of, as the search tells its caller, by what each refusal of a research's report
# turns on: the Query alone, or what the files worked over hold
NAMES_NO_WORD = "a term or a passage reducing to no word"
NAMES_NO_PLACE = "a Spec of Record address naming no place among the files the search reads"
NAMES_NO_FILE = "a path under which no file of the target stands"
SNAPSHOT_CODE = re.compile(r"[0-9a-f]{16}")


def logged_form(s):
    """Whether a Search is written as one was before its record held a Kind: it holds a Pattern and no Kind."""
    return "Pattern" in s and "Kind" not in s


def unquoted(value):
    """-> a field's value with the one pair of backticks or quotes around the whole of it taken off."""
    value = str(value or "").strip()
    return value[1:-1] if len(value) > 1 and value[0] == value[-1] and value[0] in "`\"" else value


def rerun_targets(old_target, kept, frozen, found_target):
    """-> the targets a rerun of a search asked of old_target may name to stand for it. Where the design's reading is of
    the files before its changes, kept changes standing or the frame frozen, the rerun asks the committed counterpart of
    the files the original asked, which reads the copy in a project with no last commit. While kept changes stand, a
    rerun asked before the changes were written also stands: it read those same files, and the snapshot of its ground, which the caller
    checks against the ground as it stands, shows it read them, the snapshot's code being one whatever the target."""
    committed = {CURRENT_FILES: COMMITTED_FILES, CURRENT_FIXTURES: COMMITTED_FIXTURES}.get(old_target, old_target)
    if kept:
        return {old_target, committed}
    if frozen and found_target in (COMMITTED_FILES, COMMITTED_FIXTURES):
        return {committed}
    return {old_target}


def search_target(s):
    """-> (the target a Search names, the commit it holds or None, the paths it is narrowed to). A target logged under
    a name it held before is given as the canon's table of earlier names reads it, so each reader of a Search runs it
    and measures it over the files that target reads as they stand."""
    commit, target = unquoted(s.get("Commit", "")), unquoted(s.get("Target", "")) or CURRENT_FILES
    return (earlier_targets(spec_text.own_files()).get(target, target), commit if commit and commit != "none" else None,
            [n for n in design_research_view.names_of_text(s.get("Narrowed To", "")) if n != "the whole"])


def reviewer_keys(rep):
    """-> what the key of a reviewer's Search opens with, its Reviewer Reading's key and a hyphen, for each reviewer."""
    return tuple(k for k in (design_report_fields.as_record(r).get("Reviewer", "") + "-" for r in rep["raw"].get(design_report_fields.REVIEW_READING, []) if r and r[0][0] is not None) if k != "-")


def navigation(search):
    return unquoted(search.get("Navigation", "false")) == "true"


def requested_window(search):
    raw = unquoted(search.get("Requested Window", ""))
    match = re.fullmatch(r"start ([1-9][0-9]{0,8}) count ([1-9][0-9]{0,8})", raw)
    return tuple(map(int, match.groups())) if match else None


def search_fact(operation, places, start=1):
    """A failed replay is never an empty search. Rank is absolute within the original request."""
    if places is None:
        return None
    if operation == "empty":
        return not places
    if operation == "count":
        return len(places)
    if operation == "members":
        return frozenset(places)
    if operation.startswith("contains "):
        place = design_report_fields.place_of(reading.code_span(operation[9:].strip("`")))
        return place in places if place else None
    rank = re.fullmatch(r"rank ([1-9][0-9]{0,8})", operation)
    if rank and start <= int(rank[1]) < start + len(places):
        return places[int(rank[1]) - start]
    return None


# @canon-spec: specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict
def answer_inputs(verdict, searches):
    """Return additional places and precisely the observations that support this answer."""
    context, facts = [], []
    for key in ("Context", "Search Evidence"):
        raw = verdict.get(key, "")
        items = design_research_view.names_of_text(raw)
        if items == ["none"]:
            continue
        if not items or "none" in items or len(items) != len(set(items)):
            raise ValueError("missing or ambiguous " + key)
        if key == "Context":
            context = design_report_fields.place_list(raw)
            if len(context) != len(items):
                raise ValueError("invalid Context address")
            continue
        for line in items:
            if line == "unverified":
                facts.append((None, line, None))
                continue
            name, _, operation = line.partition(" ")
            search = searches.get(name)
            if not search or navigation(search) or verdict.get("Goal") not in design_research_view.names_of_text(search.get("Goals")):
                raise ValueError("no evidence search for " + name)
            ranked = unquoted(search.get("Kind", "")) == MEANING
            window = requested_window(search)
            if ranked and not window or operation.startswith("rank ") and not ranked:
                raise ValueError("invalid ranking for " + name)
            observed = search_fact(operation, design_report_fields.place_list(search.get("Places")), window[0] if window else 1)
            if observed is None:
                raise ValueError("unknown search fact or unobserved position: " + line)
            facts.append((name, operation, observed))
    return context, facts


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
def check_answer(rep, area, verdict, ctx, frozen=False):
    """Return why proof is absent or stale. Inputs are taken only from the verified original."""
    searches = {s.get("Search"): s for s in rep["records"]["Searches"]}
    try:
        context, facts = answer_inputs(verdict, searches)
    except ValueError as exc:
        return str(exc)
    marks = design_handback.evidence_marks(rep)
    for place in [area] + context:
        if not marks.get(place):
            return "missing original evidence for " + design_report_fields.cite(place)
        if not frozen and design_citation_file.evidence_fingerprint(ctx["root"], place, ctx.get("kept_paths", ())) != marks[place]:
            return "changed evidence for " + design_report_fields.cite(place)
    for key, operation, expected in facts:
        if not key:
            return "unverified search evidence"
        if not frozen:
            search = searches[key]
            places, nothing, why, _ = run_search(search, ctx)
            start = (requested_window(search) or (1,))[0]
            if why or nothing or search_fact(operation, places, start) != expected:
                return "changed or unavailable search fact: " + key + " " + operation
    return None


def serves_no_goal(s, rep, ctx):
    """Whether a Search may hold `none` in its Goals: a reviewer's, one in the report of an audit's triage, or one a
    tactical fix's Proposed Change names where each Finding its Cause settles names no goal in its Affected Goals. A
    research lookup may omit goals only for navigation."""
    if design_application_research_chosen.research_report(rep):
        return navigation(s)
    key = s.get("Search", "")
    if ctx["kind"] in design_forms.AUDITS or (reviewer_keys(rep) and key.startswith(reviewer_keys(rep))):
        return True
    for c in rep["records"]["Causes"]:
        if any(isinstance(ch, dict) and ch.get("Kind") == "tactical fix" and ch.get("Search") == key for ch in c.get("Proposed Change") or []):
            settled = [f for st in rep["settlements"] if design_judgments.cause_key(st.get("Cause", ""), ctx["report_rel"]) == c.get("Cause") for f in design_legacy_places.findings_of(rep, st)]
            if settled and not any(design_research_view.names_of_text(f.get("Affected Goals", "")) for f in settled):
                return True
    return False


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
def search_form_problems(s, where):
    """-> [message]: a Search written in the form out of what its fields' conditions give: its Snapshot no snapshot
    code, its Narrowed To wanting where its Target is the working files, and, where its Kind is a ranking's, its
    Ranking Part wanting or its Places more than that part spans, or `none` other than where the part is none."""
    out, kind = [], unquoted(s.get("Kind", ""))
    if "Snapshot" in s and not SNAPSHOT_CODE.fullmatch(unquoted(s["Snapshot"])):
        out.append("%s's Snapshot is %s, not a snapshot code, sixteen hexadecimal digits" % (where, s["Snapshot"]))
    design_require.require(out, where, s, "Narrowed To", search_target(s)[0] == WORKING_FILES_TARGET or "Narrowed To" in s, "where its Target is working-files")
    design_require.require(out, where, s, "Ranking Part", kind == MEANING, "where its Kind is meaning")
    if kind == MEANING and "Ranking Part" in s:
        part, held = unquoted(s["Ranking Part"]), len(design_report_fields.place_list(s.get("Places", "")))
        span = re.fullmatch(r"(\d+) to (\d+)", part)
        if not span and part != "none":
            out.append("%s's Ranking Part is %s, neither none nor its first place's number in the ranking and its last's, as 1 to 20" % (where, part))
        elif part == "none" and held:
            out.append("%s's Ranking Part is none, and its Places hold %d" % (where, held))
        elif span and (int(span.group(1)) < 1 or held > int(span.group(2)) - int(span.group(1)) + 1):
            out.append("%s holds %d Places, more than its Ranking Part, %s, spans" % (where, held, part))
        elif span and not held and "".join(design_research_view.names_of_text(s.get("Places", ""))) == "none":
            out.append("%s's Places hold none, which a Search by meaning holds only where its Ranking Part is none" % where)
    return out


def search_place(place):
    """-> a place the search gave as a place a report names, (path, lineage or None, selector or None), or None."""
    m = reading.SPAN.match(str(place))
    return design_report_fields.place_of(m.group(0)) if m else None


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search
def run_search(s, ctx):
    """-> (the places a Search written in the form gives, where its question names nothing, None, False), run through the
    search the skills share exactly as it was asked: its Kind and its Query, a search by terms asking for exact where
    its Exact is "true" and by default where it holds "false" or none, over the files its Target asks of, within the paths
    it was narrowed to; or (None, None, why, whether the search itself refused what was asked) where it
    cannot be run. A Search naming the operative files or the fixture files as they stand reads the files
    before the kept changes where ctx["kept"] holds any, and the files as they stand otherwise. One naming the committed
    files reads the commit it holds, or the files before the changes where it holds none. Those are the last commit's,
    or the copy's in a project without one. The working files it names are
    read as they stand. Each Search is run once for each reading, and the design script keeps nothing of a run: the
    search gives the answer it kept, for a kind of search whose answer it keeps, where what was asked, the files
    and its own reading stand."""
    kind, query = unquoted(s.get("Kind", "")), unquoted(s.get("Query", ""))
    target, commit, narrowed = search_target(s)
    exact = kind == "terms" and asked_exact(s, historical=ctx.get("logged", False))
    window = requested_window(s)
    asked = (kind, query, exact, target, commit, tuple(narrowed), window, bool(ctx.get("kept")))
    held = ctx.setdefault("runs", {})
    if asked in held:
        return held[asked]
    try:
        import search as search_api
    except ImportError as exc:
        held[asked] = (None, None, "the search the skills share cannot be loaded: %s" % exc, False)
        return held[asked]
    try:
        table = design_drafts.draft_decision_table("The Files a Run Reads",
            "specs/methodology/working-files/checks-report/what-the-design-script-checks.md", level=4)
        files = {CURRENT_FILES: "the files as they stand", CURRENT_FIXTURES: "the files as they stand",
                 COMMITTED_FILES: "a commit's files", COMMITTED_FIXTURES: "a commit's files",
                 WORKING_FILES_TARGET: "the working files"}
        outcome = constructs.evaluate(*table, ["The run reads"], {
            "The Target's files": files.get(target, target), "Names a commit?": bool(commit),
            # without a last commit, the copy holds the files before the design's changes
            "Earlier files held?": design_earlier.before(ctx["root"]) is not None,
            "Kept changes in the project?": bool(ctx.get("kept"))})["The run reads"]
        fixture = target in (CURRENT_FIXTURES, COMMITTED_FIXTURES)
        committed = COMMITTED_FIXTURES if fixture else COMMITTED_FILES
        reads = {"the files as they stand": CURRENT_FIXTURES if fixture else CURRENT_FILES,
                 "the files before the design's changes": committed,
                 "the files as that commit holds them": committed,
                 "the working files the Search names, as they stand": WORKING_FILES_TARGET}[outcome]
        if outcome != "the files as that commit holds them":
            commit = None
        # asked through the search's SDK, as every searcher asks: a search of the project's own files is answered by
        # the project's serving process, and one of a copy's files in this process under that folder's search lock
        engine = search_api.search_of(ctx["root"], target=reads, commit=commit, paths=narrowed if reads == WORKING_FILES_TARGET else None)
        if kind == "citers":
            result = engine.citers(query, narrowed)
        elif kind == "cited sections":
            result = engine.cited_sections(narrowed)
        elif kind == "lines":
            result = engine.lines(query, narrowed)
        elif kind == "terms":
            result = engine.terms(query, narrowed, exact=exact)
        elif kind == "code structure":
            structure, _, name = query.partition(" ")
            result = engine.code_structure(structure, name.strip(), narrowed)
        elif kind == MEANING:
            if not window:
                raise ValueError("missing Requested Window")
            start, count = window
            result = engine.meaning(query, narrowed, start=start, limit=count)
            if (result.completeness != "ranked" or len(result.places) > count
                    or result.places and tuple(result.part) != (start, len(result.places))):
                raise ValueError("ranking does not answer Requested Window")
        elif kind == "pattern":
            result = engine.pattern(query, narrowed)
        else:
            raise ValueError("no kind of search giving every place: %s" % (kind or "none named"))
        if kind == "code structure" and result.coverage != "verified" and (ctx.get("complete") or not result.places):
            raise ValueError(f"incomplete structural coverage for {query}: {result.coverage}")
        if kind != MEANING and ctx.get("complete") and result.completeness != "complete":
            raise ValueError("incomplete search or unreadable place")
        places = [p for p in (search_place(x) for x in result.places) if p]
        if len(places) != len(result.places):
            raise ValueError("unreadable result place")
        if "capture" in ctx:
            ctx["capture"].append(result)
        held[asked] = (places if kind == MEANING else list(dict.fromkeys(places)), list(result.names_nothing), None, False)
    except search_api.NotServed as exc:
        held[asked] = (None, None, "the search cannot be run, since no process serving the project could answer it: %s" % exc, False)
    except search_api.MissingRequirements as exc:
        held[asked] = (None, None, "the search cannot be run, since something it requires is missing: %s" % exc, False)
    except search_api.CannotSearch as exc:
        held[asked] = (None, None, str(exc), True)
    except (ValueError, re.error) as exc:
        held[asked] = (None, None, "the search refuses what it asks: %s" % exc, True)
    return held[asked]


# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search
def asked_exact(s, historical=False):
    """Whether a Search by terms was asked for exact: its Exact "true", a Search holding none read as its default."""
    value = s["Exact"] if "Exact" in s else design_report_fields.report_types()["Searches"]["defaults"]["Exact"]
    return value == "true" or (historical and value == "yes")


# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact
def exact_owed(s, rep):
    """-> (the kind of search a Search by terms is, as the canon's table of who asks for exact names it, whether the
    table has that kind ask for exact). It is a round's tactical fix's where a tactical fix's Proposed Change names it,
    or where it asks the same of the fixture files as they stand beside one so named. It is research's where it stands
    in a report of research, and otherwise the builder's, a reviewer's or another cold agent's own."""
    searches = {x.get("Search"): x for x in rep["records"]["Searches"]}
    named = [searches[ch["Search"]] for c in rep["records"]["Causes"] for ch in c.get("Proposed Change") or []
             if isinstance(ch, dict) and ch.get("Kind") == "tactical fix" and ch.get("Search") in searches]
    same = lambda a, b: unquoted(a.get("Kind", "")) == unquoted(b.get("Kind", "")) and unquoted(a.get("Query", "")) == unquoted(b.get("Query", ""))
    if any(n is s for n in named) or (search_target(s)[0] == CURRENT_FIXTURES and any(same(n, s) for n in named)):
        whose = "a round's tactical fix's"
    elif design_application_research_chosen.research_report(rep):
        whose = "research's"
    else:
        whose = "the builder's, a reviewer's or another cold agent's own, for its check"
    table = design_drafts.draft_decision_table("Who Asks for Exact", design_vocabulary.SEARCH_HOME, level=3)
    return whose, constructs.evaluate(*table, ["Asks for exact"], {"Search": whose})["Asks for exact"] == "true"

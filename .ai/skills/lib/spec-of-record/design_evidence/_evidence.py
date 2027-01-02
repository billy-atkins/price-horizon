"""Evidence for design documents."""

import library_inputs
import constructs
from . import _assignments as design_assignments
from . import _earlier as design_earlier
from . import _historical_checks as design_historical_checks
from . import _report_fields as design_report_fields
from . import _text_units as design_text_units
from pathlib import PurePosixPath
import spec_text
import hashlib
import re
import reading


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def evidence_revision(root):
    """Identify the files under review, including the fixture files an audit can select."""
    return revision_digest(root, design_earlier.revision_paths(root))


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def snapshot_revision(folder):
    """-> the Revision taken over a folder of kept files, which shows whether a copy still holds what was kept."""
    return revision_digest(folder, sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")
                                          if p.is_file() and p.name != design_earlier.KEPT_REVISION))


def revision_digest(root, paths):
    """The digest requires every input. After a failure, check the remaining paths for the same report."""
    digest = hashlib.sha256()
    failures = []
    for path in paths:
        try:
            source = root / path
            if failures:
                # The revision has already failed. Find other blocked inputs without another round of waits.
                with source.open("rb") as stream:
                    stream.read(1)
                continue
            data = spec_text.audit_read(source.read_bytes)
        except OSError as error:
            failures.append(f"{path}: {error}")
            continue
        if bytes(1) not in data:
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                pass
            else:
                data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        for part in (path.encode("utf-8"), data):
            digest.update(len(part).to_bytes(8, "big"))
            digest.update(part)
    if failures:
        raise OSError("cannot read the required revision files:\n" + "\n".join(failures))
    return digest.hexdigest()

# @canon-spec: specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
# @canon-spec: specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks
# the column of the reading audits' table naming the scopes each reads
READS = "Reads"


def covered_scopes(tree, scope):
    """-> the scopes a run's sub-scopes or a selection of files covers, as a check's Reads names them: each scope a
    sub-scope given lies in, and `fixture-files` where a fixture file lies in it for a run; and for a path given, each
    scope whose readers read it."""
    out, leaves, fixtures = set(), set(tree.leaves()), None
    for place in scope:
        if place in leaves:
            out.update(tree.above(place))
            if fixtures is None:
                fixtures = {s for f in tree.walk([spec_text.FIXTURES]) for s in tree.sub_scopes_of(f)}
            if place in fixtures:
                out.add(spec_text.FIXTURE_FILES)
        else:
            out |= tree.read_by(place)
    return out


# @canon-spec: specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def prescribed_readings(root, scope, require_catalog=False):
    """The methodology supplies the applicable check names independently of a reader's results: each reading audit
    whose Reads names a scope the run or the selection covers, the code's where it covers code."""
    tree = spec_text.scope_tree(root)
    covered = covered_scopes(tree, [p for p in scope if p != spec_text.CODE])
    required = {}
    import spec_checks
    catalogs = (
        (spec_text.READING_CHECKS, "Specification Reading Checks", 2, "Audit", covered - {spec_text.CODE}),
        (spec_text.CODE_READING_CHECKS, "Code Reading Checks", 2, "Check", covered_scopes(tree, scope) & {spec_text.CODE}),
    )
    for path, title, level, column, selected in catalogs:
        if not selected:
            continue
        home = root / path
        table = spec_checks.first_table(spec_text.read(home), title, column, level) if home.is_file() else None
        if not table or not table[1] or table[0][0] != column or (column == "Audit" and READS not in table[0]):
            if require_catalog:
                raise ValueError(f"{path} has no populated {title} table with its required columns")
            continue
        header, rows = table
        for cells in rows:
            if len(cells) != len(header) or not cells[0]:
                if require_catalog:
                    raise ValueError(f"{path} has an incomplete {title} row")
                continue
            reads = {spec_text.CODE} if column == "Check" else set(re.findall(r"`([^`]+)`", cells[header.index(READS)]))
            if selected.intersection(reads):
                required[cells[0]] = reads
    return required


def resting_on_nothing(text):
    """-> the lines of a Markdown text whose references rest no passage on the section referred to: those an example only
    shows, in a section titled `Specimen` or in a fenced block of an example, a section with its Example
    Introductions beneath it; and the rows of a table holding an Enforces column, whose cell says where a check runs
    from."""
    lines, out, header = reading.lines(text), set(), None
    examples = {line.lineage[:line.lineage.index("Example Introductions")] for line in lines
                if "Example Introductions" in line.lineage}
    for line in lines:
        of_example = any(line.lineage[:n] in examples for n in range(1, len(line.lineage) + 1))
        if "Specimen" in line.lineage or (line.fenced and of_example):
            out.add(line.number)
        if line.kind != reading.TABLE:
            header = None
            continue
        header = header or constructs.cells(line.text)
        if "Enforces" in header:
            out.add(line.number)
    return out


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def scoped_evidence_sources(root, scope, citation_sources=None):
    """The routed file universe and caller comparisons, from the project search over the audited tree."""
    import search
    tree = spec_text.scope_tree(root)
    leaves = set(tree.leaves())
    paths = set(design_earlier.revision_paths(root))
    scope = set(scope)
    def selected(path):
        return path in scope or bool(scope.intersection(tree.sub_scopes_of(path)))
    files = {path for path in paths if selected(path)}
    # A removed or renamed file remains an applied change even though the current tree cannot list it.
    files.update(path for path in scope if path not in leaves)
    edges = set()
    if citation_sources == set() or "Whether the home holds the fact" not in prescribed_readings(root, scope):
        return files, edges
    applied = not scope.intersection(leaves)
    earlier = design_earlier.before(root) if applied else None
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # `earlier` is the copy where the project has no last commit, and the changed lines are the same either way
    diff = design_historical_checks.work_changes(root, earlier)[0] if earlier else {}
    touched = {}
    standing = {}
    unjudged = {}
    for path in files:
        if path not in diff or not path.endswith(".md") or not (root / path).is_file():
            continue
        rows = search.markdown_lines(spec_text.read(root / path))
        headings = search.markdown_headings(rows)
        changed = diff[path]
        affected = {(title, None) for title, _, _, start, end, _ in headings
                    if any(start <= line < end for line in changed)}
        targets = {(title, None) for title, *_ in headings}
        for title, key, start, end in search.markdown_parts([r[0] for r in rows], [r[1] for r in rows], headings):
            targets.add((title, key))
            if any(start <= line <= end for line in changed):
                affected.add((title, key))
        touched[path] = affected
        standing[path] = targets
    instructions = spec_text.ROOT_INSTRUCTIONS
    added = spec_text.lines_reached(instructions, spec_text.read(root / instructions)) if (root / instructions).is_file() else ()
    answer = search.search_of(root).cited_sections()
    if answer.completeness != "complete":
        raise ValueError("the project search did not complete the reference inventory")
    for place in answer.places:
        match = search.PLACE.fullmatch(str(place))
        target = reading.code_span(match["target"]) if match and match["target"] else None
        if not target:
            raise ValueError("unreadable reference search result: " + str(place))
        host = reading.file_of(match["cited"])
        if citation_sources is not None and not citation_sources.includes("Whether the home holds the fact", host):
            continue
        line = int(match["line"] or match["first"])
        destination, title, key = design_report_fields.place_of(target)
        if destination not in paths and destination not in files:
            # A citation can reach another sub-scope. Naming an exclusion cannot put it back in the revision.
            continue
        if host not in unjudged:
            unjudged[host] = resting_on_nothing(spec_text.read(root / host)) if host.endswith(".md") else set()
        if line in unjudged[host]:
            continue
        if host == instructions and line not in added:
            continue
        if destination == instructions and (spec_text.ADDED_SECTION not in reading.titles(title) if title else not added):
            continue
        host_due = host in files and (host not in diff or line in diff[host])
        target_due = destination in files and (destination not in touched or not title
                     or (title, key) not in standing[destination] or (title, key) in touched[destination])
        if host_due or target_due:
            edges.add(f"{host}:{line} -> " + target.strip("`"))
    return files, edges


def unique_evidence_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("repeated evidence key")
    return fields


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def instructions_reached(root, items):
    """-> the units and pairs a check reads, the project's root instructions giving way to each unit of the part Spec of
    Record adds to them, and a passage of theirs kept only where it stands in that part."""
    name = spec_text.ROOT_INSTRUCTIONS
    home = root / name
    text = spec_text.read(home) if home.is_file() else ""
    lines = spec_text.lines_reached(name, text)
    out = set()
    units = {unit: held and min(held) in lines for unit, (_, held) in design_text_units.text_units(name, text).items()} if text else {}
    for item in items:
        unit = item.partition(" -> ")[0]
        passage = re.match(re.escape(name) + r":(\d+)", item)
        if item == name:
            out.update(unit for unit, reached in units.items() if reached)
        elif int(passage.group(1)) in lines if passage else units.get(unit, True):
            out.add(item)
    return out


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def independent_readings(root, scope, owed=None, *, selection=None, previous=None):
    """Scope membership and reference comparisons never come from a submitted report. With `owed` given, for an
    applied self-review or a pass, every reading owes of its audit's obligations those owed_obligations keeps for
    those units, whatever unit its audit takes; without it, for an audit, each reading owes its audit's
    unit."""
    if selection is None:
        files, comparisons = scoped_evidence_sources(root, scope)
    else:
        # A reference outside the subject files still supplies evidence about a selected target.
        citing = selection if selection.needs("Whether the home holds the fact") else set()
        files, comparisons = scoped_evidence_sources(root, scope, citing)
    import code_checks
    import search
    tree = spec_text.scope_tree(root)
    full_run = bool(set(scope).intersection(tree.leaves()))
    # @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
    shared_code = library_inputs.SHARED_CODE
    of_skills = tuple(".ai/skills/%s/" % name for name in spec_text.skill_dirs(root) if name != library_inputs.DIRECTORY)
    is_text = lambda p: p.endswith(".md") and not p.startswith(spec_text.TESTS + "/")
    read_by = {path: tree.read_by(path) for path in files}
    obligations = {"Scope membership": files}
    code_units = None
    for method, reads in prescribed_readings(root, scope).items():
        if selection is not None and not selection.needs(method):
            continue
        sources = {path for path, scopes in read_by.items() if scopes & reads and
                   (selection is None or selection.includes(method, path))}
        # An audit uses indexes as evidence for overviews and judges descriptions only when selected.
        if owed is None and method not in ("Directory summary currency", "Index descriptions"):
            sources = {p for p in sources if not spec_text.navigation_index(p)}
        if method in ("Ordinals and counts", "Markup", "Glossary terms"):
            obligations[method] = {path for path in sources if path.endswith(".md")}
        elif method == "Agent agnostic":
            # the project's `.gitignore` and the opt-in helpers stand in no scope, and are read with the files no scope
            # but `other` holds
            home = root / spec_text.ROOT_INSTRUCTIONS
            lines = spec_text.read(home).split("\n") if home.is_file() else []
            added = spec_text.lines_reached(spec_text.ROOT_INSTRUCTIONS, "\n".join(lines))
            named = [name for n in added for name in re.findall(r"`([^`\n]+)`", lines[n - 1])]
            outside = {p for p in [".gitignore"] + named
                       if (root / p).is_file() and not PurePosixPath(p).is_absolute() and not tree.sub_scopes_of(p)}
            obligations[method] = {p for p in sources if p in ("AGENTS.md", "specs/AGENTS.md") or p.startswith(of_skills)}
            obligations[method] |= outside if spec_text.OTHER in scope else outside & files
        elif method == "Where a rule lives":
            earlier = None if full_run else design_earlier.before(root)
            # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
            # `earlier` is the copy where the project has no last commit, and the changed lines are the same either way
            changed = design_historical_checks.work_changes(root, earlier)[0] if earlier else None
            obligations[method] = search.rule_comparison_units(
                root, {p for p in sources if is_text(p) or p.startswith(of_skills)}, changed)
        elif method == "Feedback received":
            obligations[method] = {p for p in sources if is_text(p)
                                   and (p.startswith(("specs/methodology/", ".ai/skills/")) or p == "specs/AGENTS.md")}
        elif method == "Construct choice and form":
            obligations[method] = {p for p in sources if (is_text(p) or p.startswith(of_skills))
                                   and not p.endswith("-template.md")}
        elif method == "Principles held":
            obligations[method] = {p for p in sources if is_text(p) or p.startswith((*of_skills, shared_code))}
        elif method == "Finished style":
            obligations[method] = {p for p in sources if is_text(p) or p.startswith(of_skills)}
        elif method == "Skill form":
            obligations[method] = search.skill_form_units(root, sources, files, full_run) if sources else set()
        elif method == "Diagram currency":
            obligations[method] = search.diagram_reading_units(root, sources)
        elif method == "Placement":
            obligations[method] = search.placement_reading_units(
                root, sources, application_audit=owed is None and spec_text.APPLICATION_SPECS in scope,
                applied_review=owed is not None)
        elif method == "Directory summary currency":
            obligations[method] = search.summary_reading_units(root, sources, design=owed is not None)
        elif method == "Index descriptions" and owed is None:
            obligations[method] = search.index_reading_units(root, sources)
        elif method == "Whether the home holds the fact":
            obligations[method] = {
                item for item in comparisons if owed is not None or not spec_text.navigation_index(item.partition(":")[0])}
        elif method == "Counterpart currency":
            obligations[method] = search.counterpart_reading_units(root, sources)
        elif method == "Scenario coverage":
            obligations[method] = {p for p in sources if p.startswith("specs/application/product/")}
        elif reads == {"code"}:
            if code_units is None:
                code_units = search.code_reading_units(root, sources, full_run)
            obligations[method] = code_units.get(method, sources)
    obligations = {method: items if method == "Scope membership" else instructions_reached(root, items)
                   for method, items in obligations.items()}
    if owed is None:
        return obligations
    # A reviewed file's presence at the last reading supersedes the earlier files, even after a full restore.
    prior = {design_text_units.unit_file(unit): digest is not None for unit, digest in (previous or {}).items()}
    placed = {p for p in scope if p in prior and prior[p] != (root / p).is_file()}
    unseen = set(scope) - prior.keys()
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, the copy says whether a file is new
    earlier = design_earlier.before(root) if unseen else None
    if earlier:
        placed.update(p for p in unseen if (earlier.tree / p).is_file() != (root / p).is_file())
    else:
        placed.update(unseen)
    # a section owed whole is one whose parts text_units gives no unit of their own, a logic construct
    wholes, spans = set(), {}
    for path in {design_text_units.unit_file(u) for u in owed}:
        units = design_text_units.units_of(root, path)
        wholes |= {u for u in owed if u in units and " [" not in u and design_text_units.unit_file(u) != u
                   and not any(v.startswith(u + " [") for v in units)}
        full = root / path
        lines = full.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").split("\n") if full.is_file() else []
        spans.update({u: (nums, "\n".join(lines[n - 1] for n in sorted(nums) if 0 < n <= len(lines)))
                      for u, (_, nums) in units.items() if u in owed})
    return design_assignments.owed_obligations(obligations, owed, placed, wholes, spans)

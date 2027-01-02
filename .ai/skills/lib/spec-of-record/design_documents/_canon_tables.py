"""Canon tables for design documents."""

import design_evidence
import library_inputs
import constructs
from . import _entries as design_entries
import record_types
import spec_text
import functools
import re
import project_scope
import reading


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Fixture References in a Draft
@functools.lru_cache(maxsize=1)
def fixture_citation_policy():
    """Read the reference classification once from the canon that ships with the checker."""
    home = "specs/methodology/working-files/design-plan-step.md"
    title = "Fixture References in a Draft"
    try:
        values, rows, conditions = design_evidence.draft_decision_table(title)
    except ValueError as error:
        raise FixtureCitationTableError(str(error)) from error
    decisions = {}
    for location in ("fixture Snippet", "fixture index description", "elsewhere"):
        for matched in (False, True):
            facts = {"Reference location": location, "Matches the listed fixture?": matched}
            try:
                result = constructs.evaluate(values, rows, conditions, ["Resolve against the project?"], facts)
                answer = result["Resolve against the project?"]
                if answer not in ("true", "false"):
                    raise ValueError("expected a boolean outcome")
            except (KeyError, ValueError, constructs.Undecided, constructs.Overlapping) as error:
                raise FixtureCitationTableError(f"{home} § {title}: invalid decision for {facts}: {error}") from error
            decisions[location, matched] = answer == "false"
    return decisions


class FixtureCitationTableError(design_evidence.CanonTableError):
    """The canon supplies no usable decision for a draft reference."""


def valid_fixture_records(text):
    """Keep each parsed record whose own declaration and fenced body passed the fixture parser."""
    records, problems = spec_text.fixtures_of(text)
    return [record for record in records if not any(record["line"] <= line <= record["body_lines"][1] + 1
                                                    for line, _ in problems)]


def fixture_examples(path, text, files, source, selected=None):
    """Yield the spans the canon classifies as test input, retaining per-citation decisions in a catalog row."""
    decisions = fixture_citation_policy()
    lines = text.split("\n")
    if spec_text.durable_kind(path) != spec_text.FIXTURE:
        if decisions["elsewhere", False]:
            yield 0, len(lines), None
        return
    if path != f"{spec_text.FIXTURES}/{spec_text.FIXTURES_INDEX}":
        after = 0
        body = text if selected is None else files[path]
        for record in valid_fixture_records(body):
            first, end = record["body_lines"]
            if selected is not None:
                if record["key"] != selected:
                    continue
                # The Draft begins at this item, possibly after blank lines, rather than at the file heading.
                _, lead = design_evidence.snippet_lines(text)
                offset = record["line"] - 1 - lead
                first, end = first - offset, end - offset
            if decisions["elsewhere", False] and after < first:
                yield after, first, None
            if decisions["fixture Snippet", False]:
                yield first, end, None
            after = end
        if decisions["elsewhere", False] and after < len(lines):
            yield after, len(lines), None
        return

    for n, line in enumerate(lines):
        row = re.fullmatch(r"\s*\|\s*`([\w.-]+\.md)`\s*\|(.+?)\|\s*", line)
        if not row:
            if decisions["elsewhere", False]:
                yield n, n + 1, None
            continue
        labels = {held for _, held in reading.spans(row[2])
                  if (citation := reading.parse_citation(held)) and citation.lineage}
        if not labels:
            continue
        rel = f"{spec_text.FIXTURES}/{row[1]}"
        body = files.get(rel)
        if body is None:
            fixture = source / rel
            body = spec_text.read(fixture) if fixture.is_file() else ""
        quoted = {held for record in valid_fixture_records(body) for _, held in reading.spans(record["snippet"])}
        literals = {label for label in labels if decisions["fixture index description", label in quoted]}
        if literals:
            yield n, n + 1, literals


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def specimen_blocks(body):
    """A worked Markdown file owns its own heading tree inside its fence."""
    titles = list(spec_text.sections(body).items())
    cases = [span for (intro, _), (title, span) in zip(titles, titles[1:])
             if intro.endswith(" § Example Introductions")
             and reading.parted_last(intro)[0] == reading.parted_last(title)[0]]
    return [block for block in reading.blocks(body) if block.closed and block.word == "markdown"
            and any(h < block.opens - 1 < end for h, end in cases)]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def heading_findings(files, root):
    """-> a finding (rule, path, 1-based line, message) for each reference in the Markdown files given that names a file or
    a heading they do not hold, and for each keyed reference to a fixture file, or in one or in a worked example, that
    selects no part. A reference naming no file is read in the file it stands in, one in a worked example in the file the
    example depicts. A reference a fixture holds as test input is passed over."""
    out, headings = [], {}
    for path, text in files.items():
        if not path.endswith(".md"):
            continue
        examples = list(fixture_examples(path, text, files, root))
        specimens = specimen_blocks(text)
        for n, line in enumerate(text.split("\n")):
            for _, held in reading.spans(line):
                if any(start <= n < end and (literals is None or held in literals)
                       for start, end, literals in examples):
                    continue
                c = reading.parse_citation(held)
                if c is None or not c.lineage or (c.file and not c.file.endswith(".md")):
                    continue
                specimen = next((b for b in specimens if b.opens <= n < b.closes - 1), None)
                if specimen and not c.file:
                    cited, body = record_types.block_path(path, specimen.opens - 1), specimen.content
                else:
                    cited = (c.file or path).lstrip("/")
                    body = design_evidence.held_text(cited, files)
                if body is None:
                    out.append((DRAFT_RULE, path, n + 1, "a reference naming a file no file holds as its step leaves "
                                "them: " + held))
                    continue
                if body not in headings:
                    headings[body] = spec_text.lineages(body)
                if c.path not in headings[body]:
                    out.append((DRAFT_RULE, path, n + 1, "a reference naming a heading %s does not hold as its step "
                                "leaves it: %s" % (cited, held)))
                elif c.selector and (specimen or spec_text.durable_kind(path) == spec_text.FIXTURE or spec_text.durable_kind(cited) == spec_text.FIXTURE):
                    record_types.record_citation(c.selector, cited, c.path, {**files, cited: body}, path, n + 1, out)
    return out
DRAFT_RULE = "working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft"


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def annotation_findings(code, files, keyed_sections=(), source_path=""):
    """Report missing files and headings cited in a code Draft, and unresolved canon-spec
    selectors in collections affected by this step or an earlier step."""
    out = []
    for number, line in project_scope.annotation_lines(code, source_path):
        n = number - 1
        m = reading.ANNOTATION.match(line)
        path, _, target = reading.parted(reading.spaced_address(m.group(2)) or m.group(2))
        target = re.sub(r"\s*\[[^\]]*\]$", "", target)
        body = design_evidence.held_text(path, files)
        if body is None:
            out.append((n, "names no file that exists: " + path))
        elif target and target not in spec_text.lineages(body):
            out.append((n, "names no section that exists: " + m.group(2)))
        elif m.group(1) == "canon" and (path, target) in keyed_sections:
            citation = reading.parse_citation(m.group(2))
            if citation and citation.selector:
                found = []
                record_types.record_citation(citation.selector, path, target, files, source_path, n + 1, found)
                out.extend((n, message) for _, _, _, message in found)
    return out


def review_collections(path, body, section):
    """For each eligible section, retain its structure and the complete items in source order."""
    lines = body.split("\n")
    tables = record_types.basic_tables(body)
    result = {}
    for owner, (first, last) in spec_text.sections(body).items():
        if section and section != owner:
            continue
        form = record_types.type_of(reading.leaf(owner), path)
        items, hidden = {}, set()
        if form and form["identifying"]:
            columns = form["identifying"]
            n = next((i for i in range(first + 1, last) if lines[i] == "**Records:**"), None)
            if n is not None:
                n += 1
                while n < last:
                    if not lines[n].strip():
                        hidden.add(n)
                        n += 1
                        continue
                    if not lines[n].startswith("  - "):
                        break
                    item, end = record_types.read_item(lines, n, last)
                    if not item["fields"]:
                        break
                    fields = design_evidence.values_of(item)
                    key = tuple((k, record_types.value_of(fields[k])) for k in columns if k in fields)
                    if len(key) != len(columns) or any(not isinstance(v, str) for _, v in key) or key in items:
                        break
                    items[key] = design_evidence.snippet_lines("\n".join(lines[n:end]))[0]
                    hidden.update(range(n, end))
                    n = end
        for table in tables.get(owner, []):
            if not table["key"] or not set(table["key"]) <= set(table["header"]):
                continue
            prefix = table["name"] + "." if table["name"] else ""
            for line, cells in table["rows"]:
                if len(cells) != len(table["header"]):
                    continue
                key = tuple((prefix + k, cells[table["header"].index(k)].strip()) for k in table["key"])
                items[key] = [lines[line - 1]]
                hidden.add(line - 1)
        if items:
            structure = [lines[i] for i in range(first, last) if i not in hidden]
            result[owner] = design_evidence.snippet_lines("\n".join(structure))[0], items
    return result


def draft_targets(path, body, section):
    """Enumerate reference identities even when a structural Draft has no item selector."""
    return {(path, owner, tuple((tuple(column.split(".")), value) for column, value in key))
            for owner, (_, items) in review_collections(path, body, section).items()
            for key in items}


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Wider Draft Review
def unnecessary_draft(draft, before, after):
    """Compare with the input of this step without preventing validation of the projected files."""
    path, section = draft["path"], draft["lineage"]
    if path not in before or path not in after:
        return None
    if draft.get("selector"):
        if draft["operation"] != "replace":
            return None
        body = before[path]
        first, end, supplied, _ = design_evidence.keyed_edit(before, draft, spec_text.sections(body)[section], record_types.basic_tables(body))
        if body.split("\n")[first:end] == supplied:
            return f"{draft['place']} replaces an unchanged item"
        return None
    old = review_collections(path, before[path], section)
    if not old:
        return None
    new = review_collections(path, after[path], section)
    values, rows, conditions = design_evidence.draft_decision_table("Wider Draft Review")
    reports = []
    for owner, (structure, source) in old.items():
        current, result = new.get(owner, (None, {}))
        unchanged = [", ".join(f"{c}: {v}" for c, v in key) for key in source if source[key] == result.get(key)]
        facts = {"Same owner?": owner in new,
                 "Same structure?": structure == current,
                 "Same surviving order?": [k for k in source if k in result] == [k for k in result if k in source],
                 "Repeats unchanged items?": bool(unchanged)}
        decision = constructs.evaluate(values, rows, conditions, ["Result"], facts)["Result"]
        if decision == "context":
            continue
        detail = ". Unchanged items: " + "; ".join(unchanged) if decision == "report place and keys" else ""
        reports.append(f"{owner} needs only keyed item Drafts{detail}")
    return draft["place"] + ": " + " / ".join(reports) if reports else None


# @canon-spec: specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Application Migration
def prior_decisions(source):
    """Use the prior checker's defaults for a role first declared during application."""
    if isinstance(source, spec_text.CommitTree):
        import ast
        prefix = spec_text.library_at(source)
        if prefix is None:
            return constructs.INSTALLED
        path = source / prefix / ("constructs.py" if prefix == library_inputs.LEGACY_CODE else "modeling/_declarations.py")
        if prefix != library_inputs.LEGACY_CODE and not path.is_file():
            path = source / prefix / "constructs/_declarations.py"
        if path.is_file():
            for node in ast.parse(path.read_text(encoding="utf-8")).body:
                if (isinstance(node, ast.Assign) and len(node.targets) == 1
                        and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "INSTALLED"):
                    return ast.literal_eval(node.value)
    return constructs.INSTALLED


def decision_migration(before, files, checked):
    """Recheck previous targets with only the new answer spellings, never the new targets."""
    home = constructs.HOME
    prior = before.get(home, "")
    roles, errors = constructs.draft_conventions(files.get(home, ""))
    old, _ = constructs.draft_conventions(prior)
    if errors or not roles or roles == old:
        return []
    lines = prior.splitlines()
    for owner, (start, end) in spec_text.sections(prior).items():
        for i in range(start + 1, min(len(lines), end)):
            if not lines[i].startswith("|"):
                continue
            cells = lines[i].split("|")
            role = constructs.field_role(home, owner, cells[1].strip())
            if role in roles and len(cells) in (7, 8):
                positive, negative = roles[role]
                cells[-4:-2] = [f" {negative} ", f' "{positive}", "{negative}" ']
                lines[i] = "|".join(cells)
    baseline = {p: before[p] for p in checked if p in before}
    baseline[home] = "\n".join(lines)
    return constructs.run_checks(baseline, definitions=design_entries.definitions_in({**before, **baseline}),
                                 citations=True, draft=True, decisions=roles)[0]

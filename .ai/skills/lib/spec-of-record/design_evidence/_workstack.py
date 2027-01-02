"""Workstack for design documents."""

import constructs
from . import _changes as design_changes_module
from . import _forms as design_forms
from . import _review_evidence as design_review_evidence
from . import _sections as design_sections
from . import _step_form as design_step_form
from . import _vocabulary as design_vocabulary
from pathlib import PurePosixPath
import spec_text
import re
import reading


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def declared_scopes():
    """-> the scopes a design may declare, each Scope the table of its home gives, in its order, read from the canon
    beside the script."""
    return [m.group(1) for row in design_sections.canon_table(design_vocabulary.DECLARED_HOME, "Scope")[1] for m in [re.match(r"`([^`]+)`", row[0])] if m]


def scope_list(scopes):
    return ", ".join(scopes[:-1]) + " or " + scopes[-1] if len(scopes) > 1 else "".join(scopes) or "a scope the canon gives"


class UndeclaredScope(ValueError):
    """A design's Scope holds a value the table of its home does not give, so nothing can be worked out from it."""


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def design_scope_of(design_text):
    """-> the Scope a design's header declares, or None where it declares none; raises UndeclaredScope, naming the
    value, where it is no Scope a design may declare."""
    value = dict(design_forms.opening_fields(design_forms.header_text(design_text))).get(design_vocabulary.DESIGN_SCOPE, "").strip("`")
    if value and value not in declared_scopes():
        raise UndeclaredScope("a design's Scope is not %s: %s" % (scope_list(declared_scopes()), value))
    return value or None


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def within_bound(tree, path, scope):
    """Whether a path a design's step names lies within the bound of the design's Scope, read from the Scope alone: a
    file of the Scope, or one a scope above it names, an overview of `specs` for a design of either kind of specs;
    a file of `documentation` or `other`, or a file outside the scope, which any design may name; or code, whose
    annotation lines alone a design of another Scope may edit."""
    named = tree.scope_naming(path)
    if named is None:
        return True
    lies_in = tree.above(named)
    return scope in lies_in or named in tree.above(scope) or bool(set(lies_in) & set(design_vocabulary.ANY_DESIGN_NAMES + (spec_text.CODE,)))


def is_working_file(path):
    return spec_text.is_working_file(path)


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def check_scope(design, root):
    """-> [(file name, problem)]: a design's Scope where its header gives none or none the canon declares, and each place
    its steps' What names that is a working file or lies outside the bound of that Scope."""
    if not spec_text.registry(root)[0]:
        return [(spec_text.REGISTRY, "no registered skills read, so a skill's files cannot be placed")]
    title, fields, _, text = design_forms.read_design(design)
    tree, declared, value = spec_text.scope_tree(root), declared_scopes(), dict(fields).get(design_vocabulary.DESIGN_SCOPE)
    if not value:
        return [(title, "no Scope field")]
    if value not in declared:
        return [(title, "Scope is not %s: %s" % (scope_list(declared), value))]
    problems = []
    for path in sorted(design_changes_module.step_places(design_review_evidence.review_text(text))):
        if is_working_file(path):
            problems.append((title, "a step's What names a working file, which no design changes: " + path))
        elif not within_bound(tree, path, value):
            problems.append((title, "a step's What names a file of %s, outside the bound of a design whose Scope is %s: %s"
                             % (tree.scope_naming(path), value, path)))
    return problems


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation
def check_stack(folder):
    """-> (report lines, [(file name, problem)]) for the designs of the plans folders.

    Each name a design not yet finished holds in its Depends On Designs is read by read_name from the plans folders as
    they stand. The name of an unfinished design, one whose Status is no state among them, blocks the design naming it.
    The name of a finished or gone design leaves it waiting to be freed. A name a finished design holds is its history,
    and reads as nothing.

    The lines draw each Spawned By tree and the standalone designs, then list in turn: what to work next, a design
    waiting to be freed shown as one to free; each design whose Status is no state, kept out of what to work next; the
    blocked designs; and each finished design, for --archive-design to archive.

    The problems are: a field of a design's header its form does not take, named as check_form names it, since the
    workstack is drawn from the form's fields alone; an approved or applying design naming an unfinished design; and a
    loop in Depends On Designs or in Spawned By."""
    read = design_forms.read_designs(folder)
    designs = {name: dict(fields) for name, fields, _, _ in read}
    # the header's fields are the ones a design document's table of parts gives
    out_of_form = {name: constructs.block_faults([k for k, _ in fields if k not in design_vocabulary.FIELDS], design_vocabulary.FIELDS, owner="its form")
                   for name, fields, _, _ in read}
    checked = {name: design_sections.validation(text, fields)[0] for name, fields, _, text in read}
    # the kept observations of each design whose Triage is open, counted beside it
    open_kept = {name: sum(1 for r in design_sections.observation_records(text) or [] if r.get("Triage", design_sections.OPEN_TRIAGE) == design_sections.OPEN_TRIAGE)
                 for name, _, _, text in read}
    status = lambda n: designs[n].get("Status", "")
    names = lambda n, key: design_forms.named(designs[n].get(key, ""))
    readings = {n: [(d, design_forms.read_name(designs, d)) for d in names(n, design_vocabulary.DEPENDS_ON)] if status(n) not in design_forms.FINISHED else []
                for n in designs}
    blocked_by = lambda n: [d for d, r in readings[n] if r == design_forms.UNFINISHED_NAME]
    # the finished or gone designs a design waits to be freed from, each with which of the two it is
    changed = lambda n: ["%s %s" % (d, r) for d, r in readings[n] if r != design_forms.UNFINISHED_NAME]
    problems = []
    for n in designs:
        problems += [(n, "its header " + fault) for fault in out_of_form[n]]
        if status(n) in ("approved", "applying") and blocked_by(n):
            problems.append((n, "%s, but its Depends On Designs names %s, unfinished: no agent takes a blocked design past "
                                "its framing, so it goes back to in-progress as its builder next works it" % (status(n), "; ".join(blocked_by(n)))))

    def loops(edges):
        found, seen = [], set()
        for n in designs:
            path, cur = [n], edges(n)
            while cur:
                if cur[0] in path:
                    loop = path[path.index(cur[0]):] + [cur[0]]
                    if frozenset(loop) not in seen:
                        seen.add(frozenset(loop))
                        found.append((n, loop))
                    break
                path.append(cur[0])
                cur = edges(cur[0])
        return found

    def dep_cycles(n, path):
        if n in path:
            return path[path.index(n):] + [n]
        for d in blocked_by(n):
            hit = dep_cycles(d, path + [n])
            if hit:
                return hit
        return None
    reported = set()
    for n in designs:
        hit = dep_cycles(n, [])
        if hit and frozenset(hit) not in reported:
            reported.add(frozenset(hit))
            problems.append((n, "Depends On Designs runs in a cycle: " + " -> ".join(hit)))
    parent = lambda n: [p for p in names(n, "Spawned By")[:1] if p in designs]
    for n, loop in loops(parent):
        problems.append((n, "Spawned By runs in a loop: " + " -> ".join(loop)))

    waits_on = {n: set() for n in designs}
    for n in designs:
        for d in blocked_by(n):
            waits_on[d].add(n)

    def behind(n, seen):
        for w in waits_on[n] - seen:
            seen.add(w)
            behind(w, seen)
        return seen

    def label(n):
        notes = [status(n)]
        if blocked_by(n):
            notes.append("blocked by " + "; ".join(blocked_by(n)))
        if changed(n):
            notes.append("waiting to be freed of " + "; ".join(changed(n)))
        if status(n) in ("in-progress", "approved") and checked[n] != "none":
            notes.append("validated" if checked[n] == "validated" else "validation stale")
        if open_kept[n]:
            notes.append("%d open observation%s" % (open_kept[n], "" if open_kept[n] == 1 else "s"))
        return "%s [%s]" % (n, ", ".join(notes))

    children, drawn = {}, set()
    for n in designs:
        children.setdefault((parent(n) or [None])[0], []).append(n)
    lines = []

    def draw(n, depth, up):
        drawn.add(n)
        lines.append("%s%s%s" % ("  " * depth, label(n), ", blocks " + up if up and n in blocked_by(up) else ""))
        for child in sorted(children.get(n, [])):
            if child not in drawn:
                draw(child, depth + 1, n)
    roots = sorted(children.get(None, []))
    for n in roots:
        if n in children:
            lines.append("Workstack: " + n)
            draw(n, 1, None)
    if not lines:
        lines += ["Workstacks:", "  none"]
    standalone = [n for n in roots if n not in children]
    if standalone:
        lines.append("Standalone designs:")
        for n in standalone:
            draw(n, 1, None)
    # A Spawned By loop has no root. Keep its designs visible without inventing one.
    if len(drawn) < len(designs):
        lines.append("Designs with cyclic ancestry:")
        lines.extend("  " + label(n) for n in sorted(designs.keys() - drawn))

    def action(n):
        if changed(n):
            return "free"
        return {"not-started": "start", "in-progress": "design", "approved": "apply", "applying": "finish applying"}[status(n)]
    unfinished = [n for n in designs if status(n) in design_forms.STATES and status(n) not in design_forms.FINISHED]
    ready = [n for n in unfinished if not blocked_by(n)]
    ready.sort(key=lambda n: (-len(behind(n, set())), n))
    lines.append("Work next:")
    lines += ["  %s: %s, %d waiting on it" % (action(n), label(n), len(behind(n, set()))) for n in ready] or ["  none"]
    held = sorted(n for n in unfinished if blocked_by(n))
    # a design whose Status is no state is listed on its own, so no design waits on one nothing shows
    lines.append("Status no state, each one a design whose state the user names before any act on it:")
    lines += ["  %s: %s" % (n, ("`%s`" % status(n)) if status(n) else "no Status")
              for n in sorted(designs) if design_forms.status_unread(status(n))] or ["  none"]
    lines.append("Blocked, worked no further than its agreed goals and frame:")
    lines += ["  %s: %s" % ("free" if changed(n) else "move back" if status(n) in ("approved", "applying") else "frame or wait",
                            label(n)) for n in held] or ["  none"]
    lines.append("Finished, each one a design to archive by --archive-design:")
    lines += ["  " + n for n in sorted(designs) if status(n) in design_forms.FINISHED] or ["  none"]
    return lines, problems


# a cross-file reference is a span holding a Markdown file's path, then the headings of a section in it, each after a
# section sign. A span carrying no path is a same-file reference and is not checked here; the design skill's own file
# says how a proposal is verified. Its span opens with one backtick or more and closes on a run of as many, a run of
# another length inside it literal, as GitHub Flavored Markdown has a code span.
def cross_file_citations(text):
    """-> [(the offset of its span, the path it names, its heading path)] for each reference to a section of another
    Markdown file, the span and the reference's form each as the one reading reads them, a keyed part
    left off."""
    out = []
    for at, held in reading.spans(text):
        c = reading.parse_citation(held)
        if c is not None and c.lineage and c.file.endswith(".md"):
            out.append((at, c.file, c.path))
    return out


def folder_file(folder, target=""):
    """-> the file of a document laid out as a folder holding the section `target` names, else None."""
    files = sorted(p for p in folder.glob("*.md") if p.name != "index.md")
    return next((p for p in files if target and target in spec_text.lineages(spec_text.read(p))), None)


def resolve(path, root, target=""):
    """-> (Path, note). A proposal is prose, so it may name a file in shorthand.

    An exact path wins. Otherwise the path is treated as a suffix, which is how a
    proposal refers back to a file whose full path it gave earlier. A suffix
    matching more than one file is not resolved: in a project with several
    files of one name, a bare name names nothing in particular, and saying so
    is more useful than guessing which was meant. A suffix matching no file may
    name a document laid out as a folder, and resolves to the folder's file
    holding the section target names.
    """
    exact = root / path
    if exact.is_file():
        return exact, ""
    tail = "/" + path.lstrip("./")
    # a shorthand is resolved over the operative files, as the scripts' one listing gives them: the specifications' files
    # as the index walk finds them and each other operative Markdown file, never a fixture file, which may end in a
    # spec's path, and never a file outside the scope. Each is judged by its place within the root, so the root's own
    # place decides nothing, a copy of the project's files kept beneath its working files resolving as the project root does
    hits = sorted(p for p in spec_text.md_files(root) if ("/" + p.relative_to(root).as_posix()).endswith(tail))
    if len(hits) == 1:
        return hits[0], ""
    if hits:
        names = ", ".join(h.relative_to(root).as_posix() for h in hits[:3])
        return None, "ambiguous shorthand, %d files match: %s" % (len(hits), names)
    # a folder's index file is never a document
    if path.endswith(".md") and PurePosixPath(path).name != "index.md":
        index, _ = resolve(path[:-3] + "/index.md", root)
        found = index is not None and folder_file(index.parent, target)
        if found:
            return found, ""
    return None, "no such file"


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
def required_paths(text, entries, root):
    """Validate both kinds of builder edits and return only the files owed by the current apply."""
    current = None
    records = []
    for kind, _, fields in entries:
        if kind in ("entered", "apply"):
            current = fields["Entry"] if kind == "apply" else None
            records.clear()
        elif kind == "required-work" or (kind == "direct-edit" and current and "Activity" in fields):
            records.append(fields)
    paths, problems = set(), []
    if not records:
        return paths, problems
    scope = design_scope_of(text)
    tree = spec_text.scope_tree(root)
    objectives = {ob["name"] for step in design_step_form.read_steps(text) or [] for ob in step["objectives"]}
    for fields in records:
        key = fields["Entry"]
        data = design_review_evidence.activity_data(fields)
        values = data.get("value")
        independent = key.startswith("direct-edit-")
        if not independent and (not current or data.get("subject") != current):
            problems.append(f"{key}: expected current apply {current}")
            continue
        if not independent and (not isinstance(values, list) or len(values) != 2 or values[0] not in objectives
                                or values[1].strip().lower() == "none"):
            problems.append(f"{key}: name an approved Objective and give the reason for the change")
            continue
        named = design_changes_module.places(fields.get("Places", ""))
        if not named:
            problems.append(f"{key}: name the files changed")
        for path, _ in named:
            p = PurePosixPath(path)
            if (not scope or not p.name or p.is_absolute() or ".." in p.parts or p.as_posix() != path
                    or "\\" in path or ":" in path or ".git" in p.parts or is_working_file(path)
                    or not within_bound(tree, path, scope) or (root / path).is_dir()):
                problems.append(f"{key}: invalid file or outside {scope}: {path}")
            elif not independent:
                paths.add(path)
    return paths, problems

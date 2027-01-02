"""Detect changes beyond the steps of a design."""

from . import _changes as design_changes_module
from . import _citation_file as design_citation_file
from . import _earlier as design_earlier
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _workspace as design_workspace
from . import _workstack as design_workstack
import sys


def phrase_scope(root, text):
    """Identify the step files and any required work the applied design must check."""
    places = design_changes_module.step_places(text)
    entries = design_over_applied.log_entries(text)
    applied = design_over_applied.over_applied(entries)
    if applied:
        places |= design_workstack.required_paths(text, entries, root)[0]
    created = design_changes_module.created_paths() if design_earlier.before(root) else set(design_earlier.revision_paths(root))
    held = (lambda path: design_changes_module.within_steps(path, places, created)) if design_changes_module.holds_fixture_file(places) else None
    return places, created, held, applied


# @canon-spec: specs/methodology/working-files/retired-phrase.md § Retired Phrase
def show_retired_wording(value):
    """--show-retired-wording DESIGN: each line of an operative file holding a retired phrase in whatever form it takes, those
    outside the steps and required work marked, and each such line of any other file within that bound, found by the search the skills
    share. While a design's uncommitted changes are kept, the search reads the files before them, the last commit's or
    the copy's in a project without one, and otherwise the files as they stand; -> 0, and 2 where the search cannot be run."""
    return _show_phrases(value, None)


def show_fix_candidates(value):
    design, phrase = value
    if not phrase.strip():
        print("expected the defect's wording", file=sys.stderr)
        return 2
    return _show_phrases(design, phrase)


def _show_phrases(value, query):
    action = "show-fix-candidates" if query else "show-retired-wording"
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    phrases = [(query, "", [])] if query else design_changes_module.retired_phrases(text)
    root = design_workspace.repo_root()
    places, created, held, applied = phrase_scope(root, text)
    kept = [] if applied else design_workspace.kept_changes(root, text)
    try:
        found = design_changes_module.phrase_places(root, phrases, committed=design_earlier.searches_earlier(root, kept), fixtures=held,
                                                    paths=design_changes_module.step_files(places, created)) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        print(action, "incomplete search:", exc, file=sys.stderr)
        return 2
    print("== " + action + " " + design.stem)
    for path, i, line, phrase, _ in found:
        inside = design_changes_module.within_steps(path, places, created)
        print("%s:%d%s  [%s]  %s" % (path, i, "" if inside else "  (outside the steps' bound)", phrase, line[:160]))
    print("%d line%s\n" % (len(found), "" if len(found) == 1 else "s"))
    return 0


# @canon-spec: specs/methodology/working-files/retired-phrase.md § Retired Phrase
def check_retired_wording(value):
    """--check-retired-wording DESIGN: list wording and replacements within the steps and required work, including
    operative files, fixtures and unindexed files, each file under a directory a step names taken as new
    where nothing kept the files before the design's changes. Return 1 for matches, 2 for an incomplete search
    and 0 for a complete search without matches."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    phrases = design_changes_module.retired_phrases(text)
    root = design_workspace.repo_root()
    places, created, held, _ = phrase_scope(root, text)
    read_ = set(design_changes_module.step_files(places, created))
    try:
        found = design_changes_module.phrase_places(root, phrases, fixtures=held, paths=read_) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--check-retired-wording finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    problems = [(path, "line %d holds %s, retired for %s: %s" % (i, phrase, replacement, line[:160]))
                for path, i, line, phrase, replacement in found if path in read_]
    return design_citation_file.report("check-retired-wording " + design.stem, problems)


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed
def check_changes_outside_steps(value):
    """--check-changes-outside-steps DESIGN: each file changed against the files before the design's changes, a new one among
    them, outside the working files and the steps' bound, a file created under a directory a step's What names within
    it, required work, a user's edit or a direct edit the log names marked; -> 1 where one stands that no entry names, and 2 where the
    design is not found or the files changed cannot be listed, nothing having kept the files before them."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    root = design_workspace.repo_root()
    earlier = design_earlier.before(root, design.resolve())
    missing = earlier is None
    changes = earlier.changes() if earlier else []
    places = design_changes_module.step_places(text)
    users = design_changes_module.logged_places(text, "user-edit")
    directs = design_changes_module.logged_places(text, "direct-edit")
    required, errors = design_workstack.required_paths(text, design_over_applied.log_entries(text), root)
    problems, marked = [(design.stem, message) for message in errors], []
    if missing:
        sys.stderr.write("--check-changes-outside-steps %s: nothing kept the files before the design's changes, neither a last commit nor a copy, so the files changed cannot be listed. "
                         "Checking declared places only.\n" % design.stem)
        changes = [("declared", p) for p in places | users | directs | required]
    created = design_changes_module.created_paths(changes)
    paths = {path for _, path in changes if not design_workstack.is_working_file(path)}
    for path in sorted(paths):
        if design_changes_module.within_steps(path, places, created):
            continue
        if path in users:
            marked.append((path, "changed outside the steps' bound, the user's edit"))
        elif path in required:
            marked.append((path, "additional work required by an approved Objective"))
        elif path in directs:
            marked.append((path, "changed outside the steps' bound, a direct edit"))
        else:
            problems.append((path, "changed outside the steps' bound, and no entry of the log names it"))
    for path, note in marked:
        print("%s\n  %s" % (path, note))
    builder = (paths - users) | required | directs
    problems.extend(annotation_problems(root, text, builder, earlier))
    status = design_citation_file.report("check-changes-outside-steps " + design.stem, problems)
    return 2 if missing else status


# @canon-spec: specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def annotation_problems(root, text, paths, earlier):
    """Outside code scope only citation updates can change a standing application source."""
    import reading
    import spec_text
    if design_workstack.design_scope_of(text) == spec_text.CODE:
        return []
    tree = spec_text.scope_tree(root)
    code = [p for p in sorted(paths) if spec_text.CODE in tree.scopes_of(p)]
    if not code:
        return []
    if earlier is None:
        return []
    problems = []
    for path in code:
        old = earlier.text(path)
        def body(source):
            return [line for line in source.splitlines() if not reading.ANNOTATION.fullmatch(line)]
        if old is None or not (root / path).is_file() or body(old) != body((root / path).read_text(encoding="utf8", errors="replace")):
            problems.append((path, "outside code scope only annotation edits to a standing file are allowed"))
    return problems

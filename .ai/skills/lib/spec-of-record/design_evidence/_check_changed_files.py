"""Check changed files for design documents."""

from . import _changes as design_changes_module
from . import _checklist as design_checklist
from . import _citation_file as design_citation_file
from . import _report_keys as design_report_keys
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _workspace as design_workspace
from . import _workstack as design_workstack
import sys


def comparison_changes(text):
    """Return status and path pairs from Git or the original saved comparison."""
    changes = design_changes_module.git_changes()
    if changes is not None:
        return changes
    root = design_workspace.repo_root()
    marker = design_report_keys.comparison_marker(root, text)
    if marker is None:
        return None
    saved = design_checklist.files_at(root, marker.read_text(encoding="utf8").strip())
    return [("??" if before is None else " M", path) for path, before in saved.items()]


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def phrase_scope(text):
    phrases, places = design_changes_module.retired_phrases(text), design_changes_module.step_places(text)
    entries = design_over_applied.log_entries(text)
    applied = design_over_applied.over_applied(entries)
    if applied:
        places |= design_workstack.required_paths(text, entries, design_workspace.repo_root())[0]
    created, root = design_changes_module.created_paths((comparison_changes(text) or []) if applied else None), design_workspace.repo_root()
    held = (lambda path: design_changes_module.within_steps(path, places, created)) if design_changes_module.holds_fixture_file(places) else None
    return phrases, places, created, root, held, applied


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def show_reach(value):
    """--show-reach DESIGN: each line of an operative file holding a retired phrase in whatever form it takes, those
    outside the steps and current required work marked, and each such line of a fixture file within that bound, found by the search the skills
    share over the files as they stand, and as the last commit held them while a design's uncommitted changes are
    kept; -> 0, and 2 where the search cannot be run."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    text = design_forms.read_design(design)[3]
    phrases, places, created, root, held, applied = phrase_scope(text)
    kept = [] if applied else design_workspace.kept_changes(root, text)
    try:
        found = design_changes_module.phrase_places(root, phrases, committed=bool(kept), fixtures=held) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--show-reach finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    print("== show-reach " + design.stem)
    for path, i, line, phrase, _ in found:
        inside = design_changes_module.within_steps(path, places, created)
        print("%s:%d%s  [%s]  %s" % (path, i, "" if inside else "  (outside the steps' bound)", phrase, line[:160]))
    print("%d line%s\n" % (len(found), "" if len(found) == 1 else "s"))
    return 0


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def check_retired_wording(value):
    """--check-retired-wording DESIGN: each line of the operative files within the steps and current required work, the files
    created under a directory a step's What names among them, and of each fixture file within that bound, holding a
    retired phrase in whatever form it takes, with its replacement, found by the search the skills share over those
    files as they stand; any other file within that bound outside Spec of Record's scope is not read; -> 1 where any
    stands, and 2 where the search cannot be run."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    text = design_forms.read_design(design)[3]
    phrases, places, created, root, held, _ = phrase_scope(text)
    read_ = set(design_changes_module.step_files(places, created))
    try:
        found = design_changes_module.phrase_places(root, phrases, fixtures=held) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--check-retired-wording finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    problems = [(path, "line %d holds %s, retired for %s: %s" % (i, phrase, replacement, line[:160]))
                for path, i, line, phrase, replacement in found if path in read_]
    return design_citation_file.report("check-retired-wording " + design.stem, problems)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
def check_changed_files(value):
    """--check-changed-files DESIGN: each file changed against the last commit, a new untracked one among them,
    outside the working files and the steps' bound, a file created under a directory a step's What names within it, a
    user's edit, required work or a direct edit the log names marked; -> 1 where one stands that no entry names, and 2 where the design
    is not found or neither version control nor a saved comparison lists the files changed."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    try:
        changes = comparison_changes(text)
    except (OSError, ValueError) as exc:
        return design_citation_file.report("check-changed-files " + design.stem, [(design.stem, str(exc))])
    missing = changes is None
    root = design_workspace.repo_root()
    places = design_changes_module.step_places(text)
    users = design_changes_module.logged_places(text, "user-edit")
    directs = design_changes_module.logged_places(text, "direct-edit")
    required, errors = design_workstack.required_paths(text, design_over_applied.log_entries(text), root)
    problems, marked = [(design.stem, message) for message in errors], []
    if missing:
        sys.stderr.write("--check-changed-files %s: no version control, so the files changed cannot be listed. "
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
    problems.extend(annotation_problems(root, text, builder))
    status = design_citation_file.report("check-changed-files " + design.stem, problems)
    return 2 if missing else status


# @canon-spec specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares
def annotation_problems(root, text, paths):
    """Outside code scope only citation updates can change a standing application source."""
    import reading
    import spec_text
    import subprocess
    if design_workstack.design_scope_of(text) == spec_text.CODE:
        return []
    tree = spec_text.scope_tree(root)
    code = [p for p in sorted(paths) if spec_text.CODE in tree.scopes_of(p)]
    if not code:
        return []
    marker = design_report_keys.comparison_marker(root, text)
    saved = None
    problems = []
    for path in code:
        try:
            prior = subprocess.run(["git", "show", "HEAD:./" + path], cwd=root,
                                   capture_output=True, **spec_text.NO_WINDOW)
        except FileNotFoundError:
            prior = None
        if prior is not None and not prior.returncode:
            old = prior.stdout.decode("utf8", "replace")
        elif marker and design_workspace.git_change_paths(root) is None:
            if saved is None:
                saved = design_checklist.files_at(root, marker.read_text(encoding="utf8").strip())
            if path not in saved:
                continue
            old = saved[path]
        else:
            old = None
        def body(source):
            return [line for line in source.splitlines() if not reading.ANNOTATION.fullmatch(line)]
        if old is None or not (root / path).is_file() or body(old) != body((root / path).read_text(encoding="utf8", errors="replace")):
            problems.append((path, "outside code scope only annotation edits to a standing file are allowed"))
    return problems

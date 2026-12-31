"""Detect changes beyond the steps of a design."""

from . import _changes as design_changes_module
from . import _citation_file as design_citation_file
from . import _earlier as design_earlier
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _workspace as design_workspace
from . import _workstack as design_workstack
import spec_text
import subprocess
import sys


def scope_files(root):
    """-> the operative files in Spec of Record's scope, tracked or new, the working files aside."""
    scope = spec_text.scope_paths(root)
    found = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--"] + scope,
                           capture_output=True, text=True, encoding="utf-8", cwd=root, **spec_text.NO_WINDOW)
    paths = found.stdout.split("\0") if found.returncode == 0 else \
        [s for s in scope if (root / s).is_file()] + \
        [p.relative_to(root).as_posix() for s in scope if (root / s).is_dir() for p in (root / s).rglob("*") if p.is_file()]
    # the specifications' files as the index walk finds them, so a file no index names is the index check's to report
    walked = {p.relative_to(root).as_posix() for p in spec_text.indexed(root, "specs")}
    return sorted(p for p in paths if p and not design_workstack.is_working_file(p) and spec_text.durable_kind(p) == spec_text.OPERATIVE
                  and (not p.startswith("specs/") or p in walked))


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def show_retired_wording(value):
    """--show-retired-wording DESIGN: each line of an operative file holding a retired phrase in whatever form it takes, those
    outside the steps' bound marked, and each such line of any other file within that bound, found by the search the skills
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
    places = design_changes_module.step_places(text)
    created, root = design_changes_module.created_paths(), design_workspace.repo_root()
    kept = [] if design_over_applied.over_applied(design_over_applied.log_entries(text)) else design_workspace.kept_changes(root, text)
    held = (lambda path: design_changes_module.within_steps(path, places, created)) if design_changes_module.holds_fixture_file(places) else None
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


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def check_retired_wording(value):
    """--check-retired-wording DESIGN: list wording and replacements within the steps, including
    operative files, fixtures and unindexed files, each file under a directory a step names taken as new
    where nothing kept the files before the design's changes. Return 1 for matches, 2 for an incomplete search
    and 0 for a complete search without matches."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    phrases = design_changes_module.retired_phrases(text)
    places = design_changes_module.step_places(text)
    root = design_workspace.repo_root()
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed
    # with neither a last commit nor a copy, a script cannot tell which files are new, so each file is taken as one
    created = design_changes_module.created_paths() if design_earlier.before(root) else set(design_earlier.revision_paths(root))
    read_ = set(design_changes_module.step_files(places, created))
    held = (lambda path: design_changes_module.within_steps(path, places, created)) if design_changes_module.holds_fixture_file(places) else None
    try:
        found = design_changes_module.phrase_places(root, phrases, fixtures=held, paths=read_) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--check-retired-wording finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    problems = [(path, "line %d holds %s, retired for %s: %s" % (i, phrase, replacement, line[:160]))
                for path, i, line, phrase, replacement in found if path in read_]
    return design_citation_file.report("check-retired-wording " + design.stem, problems)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed
def check_changes_outside_steps(value):
    """--check-changes-outside-steps DESIGN: each file changed against the files before the design's changes, a new one among
    them, outside the working files and the steps' bound, a file created under a directory a step's What names within
    it, a user's edit or a direct edit the log names marked; -> 1 where one stands that no entry names, and 2 where the
    design is not found or the files changed cannot be listed, nothing having kept the files before them."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    earlier = design_earlier.before(design_workspace.repo_root(), design.resolve())
    if earlier is None:
        sys.stderr.write("--check-changes-outside-steps %s: nothing kept the files before the design's changes, neither a last commit "
                         "nor a copy, so the files changed cannot be listed\n" % design.stem)
        return 2
    changes = earlier.changes()
    created = design_changes_module.created_paths(changes)
    places = design_changes_module.step_places(text)
    users, directs = design_changes_module.logged_places(text, "user-edit"), design_changes_module.logged_places(text, "direct-edit")
    problems, marked = [], []
    for path in sorted({path for _, path in changes}):
        if design_workstack.is_working_file(path) or design_changes_module.within_steps(path, places, created):
            continue
        if path in users:
            marked.append((path, "changed outside the steps' bound, the user's edit"))
        elif path in directs:
            marked.append((path, "changed outside the steps' bound, a direct edit"))
        else:
            problems.append((path, "changed outside the steps' bound, and no entry of the log names it"))
    for path, note in marked:
        print("%s\n  %s" % (path, note))
    return design_citation_file.report("check-changes-outside-steps " + design.stem, problems)

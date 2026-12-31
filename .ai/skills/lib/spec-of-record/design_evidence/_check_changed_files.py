"""Check changed files for design documents."""

from . import _changes as design_changes_module
from . import _citation_file as design_citation_file
from . import _earlier as design_earlier
from . import _forms as design_forms
from . import _over_applied as design_over_applied
from . import _workspace as design_workspace
from . import _workstack as design_workstack
import project_files
import reading
import reference_text
import spec_text
import re
import subprocess
import sys


def scope_files(root):
    """-> the operative files in Spec of Record's scope, tracked or new, the working files aside."""
    scope = spec_text.scope_paths(root)
    found = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--"] + scope,
                           capture_output=True, text=True, encoding="utf-8", cwd=root, **spec_text.NO_WINDOW)
    paths = found.stdout.split("\n") if found.returncode == 0 else \
        [s for s in scope if (root / s).is_file()] + \
        [p.relative_to(root).as_posix() for s in scope if (root / s).is_dir() for p in (root / s).rglob("*") if p.is_file()]
    # the specifications' files as the index walk finds them, so a file no index names is the index check's to report
    walked = {p.relative_to(root).as_posix() for p in spec_text.indexed(root, "specs")}
    return sorted(p for p in paths if p and not design_workstack.is_working_file(p) and spec_text.durable_kind(p) == spec_text.OPERATIVE
                  and (not p.startswith("specs/") or p in walked))


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def show_reach(value):
    """--show-reach DESIGN: each line of an operative file holding a retired phrase in whatever form it takes, those
    outside the steps' bound marked, and each such line of a fixture file within that bound, found by the search the skills
    share. While a design's uncommitted changes are kept, the search reads the files before them, the last commit's or
    the copy's in a project without one, and otherwise the files as they stand; -> 0, and 2 where the search cannot be run."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    phrases, places = design_changes_module.retired_phrases(text), design_changes_module.step_places(text)
    created, root = design_changes_module.created_paths(), design_workspace.repo_root()
    kept = [] if design_over_applied.over_applied(design_over_applied.log_entries(text)) else design_workspace.kept_changes(root, text)
    held = (lambda path: design_changes_module.within_steps(path, places, created)) if design_changes_module.holds_fixture_file(places) else None
    try:
        found = design_changes_module.phrase_places(root, phrases, committed=design_earlier.searches_earlier(root, kept), fixtures=held) if phrases else []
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
    """--check-retired-wording DESIGN: each line of the operative files within the steps' bound, the operative files
    created under a directory a step's What names among them, or each standing there where nothing kept the files before
    the design's changes, and of each fixture file within that bound, holding a
    retired phrase in whatever form it takes, with its replacement, found by the search the skills share over those
    files as they stand; any other file within that bound outside Spec of Record's scope is not read; -> 1 where any
    stands, and 2 where the search cannot be run."""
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
        found = design_changes_module.phrase_places(root, phrases, fixtures=held) if phrases else []
    except Exception as exc:  # the search's own account of what it requires and lacks
        sys.stderr.write("--check-retired-wording finds a retired phrase by the search the skills share, which cannot be run: %s\n" % exc)
        return 2
    problems = [(path, "line %d holds %s, retired for %s: %s" % (i, phrase, replacement, line[:160]))
                for path, i, line, phrase, replacement in found if path in read_]
    return design_citation_file.report("check-retired-wording " + design.stem, problems)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed
def check_changed_files(value):
    """--check-changed-files DESIGN: each file changed against the files before the design's changes, a new one among
    them, outside the working files and the steps' bound, a file created under a directory a step's What names within
    it, a user's edit or a direct edit the log names marked; -> 1 where one stands that no entry names, and 2 where the
    design is not found or the files changed cannot be listed, nothing having kept the files before them."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    _, fields, _, text = design_forms.read_design(design)
    earlier = design_earlier.before(design_workspace.repo_root(), design.resolve())
    if earlier is None:
        sys.stderr.write("--check-changed-files %s: nothing kept the files before the design's changes, neither a last commit "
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
    return design_citation_file.report("check-changed-files " + design.stem, problems)


REFACTOR_AND_REFINE_PATHS = ("specs", ".ai/skills")  # the canon's specs and skills, and the application's specs


def refactor_and_refine_lines(text):
    """-> the lines of text a Refactor and Refine cycle carries, blank lines and bare markup set
    aside, and a heading read without its level, since a move raises or lowers it."""
    # a table's separator row, a code fence or a front matter fence carries no text of its own
    text = text.replace("\r\n", "\n")
    found = reading.blocks(text)
    fences = {n for b in found for n in ((b.opens, b.closes) if b.closed else (b.opens,))}
    return [re.sub(r"\s*\\$", "", (re.sub(r"^#+ ", "", ln.text.strip()) if ln.kind == reading.HEADING else ln.text).strip()).strip()
            for ln in reading.lines(text)
            if ln.text.strip() and ln.number not in fences and not re.fullmatch(r"[|:\- ]+", ln.text.strip())]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def show_refactor_and_refine_of_existing_specs(value):
    """What the design of a Refactor and Refine cycle changed since the cycle began, against the files before the
    design's changes, for a reader to trace: every line of six words or more now repeated more often than then, every
    line now held fewer times, and every line held more times, each with the files holding it. It decides nothing, since
    whether a repeat is a second home or one made by design, and whether a loss or a gain is a steer, is judgment."""
    design = design_citation_file.design_file(value)
    if design is None:
        return 2
    root = design_workspace.repo_root()
    earlier = design_earlier.before(root, design.resolve())
    if earlier is None:
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: nothing kept the files before the design's changes: "
                         "neither a last commit nor a copy made as the design first applied\n")
        return 2

    def count(texts):
        n, where = {}, {}
        for path, text in texts:
            for t in refactor_and_refine_lines(text):
                n[t] = n.get(t, 0) + 1
                where.setdefault(t, []).append(path)
        return n, where
    def carried(paths):
        return sorted(p for p in paths if p.startswith(tuple(top + "/" for top in REFACTOR_AND_REFINE_PATHS)))
    then_files = carried(f.as_posix() for f in earlier.tree.rglob("*") if f.is_file())
    now_files = carried(project_files.project_paths(root)[1])
    # both sides are read the same way, each reference's link set aside, so a line differs only where its text does
    then, then_where = count((f, reference_text.strip((earlier.tree / f).read_bytes().decode("utf-8", "replace"))) for f in then_files)
    now, where = count((f, reference_text.strip((root / f).read_bytes().decode("utf-8", "replace"))) for f in now_files if (root / f).is_file())
    # a line of six words or more repeats only by being copied or by design; a shorter line,
    # a heading or a table's header, repeats by nature, so a gain in one is listed as new instead
    repeated = sorted(t for t in now if now[t] > 1 and now[t] > then.get(t, 0) and len(t.split()) >= 6)
    lost = sorted(t for t in then if then[t] > now.get(t, 0))
    new = sorted(t for t in now if now[t] > then.get(t, 0) and t not in repeated)
    print("== show-refactor-and-refine-of-existing-specs %s, since %s" % (design.stem, earlier.name))
    for label, lines, held in (("repeated", repeated, where), ("lost", lost, then_where), ("new", new, where)):
        for t in lines:
            print("%-10s %s\n           in %s" % (label, t, ", ".join(sorted(set(held[t])))))
    print("%d repeated, %d lost, %d new; each for a reader to trace to a steer, the move map, or a repeat made by design\n" % (len(repeated), len(lost), len(new)))
    return 0

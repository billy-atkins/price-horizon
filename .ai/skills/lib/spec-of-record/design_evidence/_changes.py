"""Changes for design documents."""

from . import _field_of as design_field_of
from . import _part_span as design_part_span
from . import _plan as design_plan
from . import _vocabulary as design_vocabulary
from . import _what_paths as design_what_paths
from pathlib import Path
import record_types
import spec_text
import subprocess


def retired_phrases(text):
    """-> each of a design's retired phrases as (phrase, replacement, [(path, section or None)] it stays right in)."""
    out = []
    for record in design_field_of.records(design_part_span.section(text, design_vocabulary.RETIRED)) or []:
        f = dict((k, v.strip()) for k, v in record)
        stays = "" if f.get("Stays Right", "none").lower() == "none" else f["Stays Right"]
        out.append((f.get("Phrase", ""), f.get("Replacement", ""), places(stays)))
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def places(value):
    """-> [(path, section or None)] for a Places or a Stays Right value: places separated by semicolons, each a path,
    its section after it, written as the path in backticks then a section sign and the section, as a reference to the
    section, or bare."""
    out = []
    for p in value.split(";"):
        p = p.strip().replace("`", "")
        if p:
            path, _, sect = p.partition("§")
            out.append((path.strip(), sect.strip() or None))
    return out


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def phrase_places(root, phrases, committed=False, fixtures=None):
    """-> [(path, line number, line, phrase, replacement)] for each line of an operative file holding a retired phrase
    in whatever form it takes, a plural and an identifier among them, outside the places it stays right: found by the
    search the skills share as it finds a term asked for exact, its words together, over the operative files as they stand or, committed, as the last
    commit held them. fixtures, where given, says of a fixture file's path whether it lies within a design's steps'
    bound: the fixture files are then searched too, each by a search of its own target, and a line of one within that
    bound is given. A fixture file within no design's steps' bound is read for no design's wording, and a file outside Spec of Record's scope
    is not read."""
    import search
    asked = [(search.COMMITTED_OPERATIVE if committed else search.CURRENT_OPERATIVE, lambda path: True)]
    if fixtures is not None:
        asked.append((search.COMMITTED_FIXTURE if committed else search.CURRENT_FIXTURE, fixtures))
    out, texts, trees = [], {}, {}
    for target, read_of in asked:
        engine = search.search_of(root, target=target)
        try:
            for phrase, replacement, stays in phrases:
                # asked for exact, as the canon's table of who asks has --show-reach and --check-retired-wording ask:
                # each judges a retired phrase's exact wording, and words standing apart are other wording
                found = engine.terms(phrase, exact=True)
                for place in found.places:
                    path, lineage = place.path, place.lineage or ""
                    if not read_of(path) or any(p == path and (s is None or lineage == s or lineage.startswith(s + " § ")) for p, s in stays):
                        continue
                    if path not in texts:
                        try:
                            if committed and found.last_commit not in trees:
                                trees[found.last_commit] = spec_text.CommitTree(root, found.last_commit, run_git=search.asked)
                            data = (trees[found.last_commit] / path).read_bytes() if committed else (Path(root) / path).read_bytes()
                            texts[path] = data.decode("utf-8", "replace").replace("\r\n", "\n").split("\n")
                        except (OSError, ValueError, KeyError):
                            texts[path] = []
                    for n in range(place.first, place.last + 1):
                        line = texts[path][n - 1].strip() if n <= len(texts[path]) else ""
                        if (path, n, phrase) not in {(a, b, c) for a, b, _, c, _ in out}:
                            out.append((path, n, line, phrase, replacement))
        finally:
            engine.close()
    return sorted(out)


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
# @canon-spec specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On
def step_places(design_text):
    """-> the paths a design's steps' What names, read from its text, every reader of where a design may change and
    create taking this one reading: each standing file holding a place a step's What names, and each directory a
    step's What names as created under, a path ending in a slash, `./` naming the project's root; a design whose steps
    are not yet drafted names none."""
    return {p for s in design_plan.read_plan(design_text)["steps"] if "What" in s["fields"]
            for p in design_what_paths.what_paths(str(record_types.value_of(s["fields"]["What"])))}


def holds_fixture_file(places):
    """Whether the paths a design's steps' What names hold a fixture file: one it names, or the fixtures' folder or a
    folder holding it."""
    return any(p in (".", "./") or p.rstrip("/") == spec_text.FIXTURES.rstrip("/")
               or spec_text.durable_kind(p.rstrip("/")) == spec_text.FIXTURE
               or spec_text.FIXTURES.startswith(p.rstrip("/") + "/") for p in places)


def git_changes(root=None):
    """-> [(status, path)] for each file git reports changed against the last commit, a new untracked one among
    them, both ends of a rename and the destination of a copy. Return None without version control."""
    try:
        found = subprocess.run(["git", "status", "--porcelain=v1", "-uall", "-z"], cwd=root,
                               capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
    except FileNotFoundError:
        return None
    if found.returncode:
        return None
    return _status_paths(found.stdout)


def _status_paths(output):
    """Git -z places the destination first, then the source without a status."""
    records = iter(output.split("\0"))
    changes = []
    for entry in records:
        if len(entry) <= 3:
            continue
        status = entry[:2]
        changes.append((status, entry[3:]))
        if "R" in status or "C" in status:
            source = next(records, None)
            if source and "R" in status:
                changes.append(("D " if status[0] == "R" else " D", source))
    return changes


def created_paths(changes=None):
    """Paths new at their destination, whether staged, unstaged or untracked."""
    if changes is None:
        changes = git_changes() or []
    return {path for status, path in changes if status == "??" or any(code in status for code in "ARC")}


# @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing
def within_steps(path, places, created):
    """-> whether path lies within the steps' bound, places the paths step_places reads: a standing file a step's What
    names, or a file created under a directory it names, a path ending in a slash, `./` naming the project's root,
    which every path lies under; a file standing under such a directory before the apply lies outside it."""
    return path in places or (path in created and any(t.endswith("/") and (t == "./" or path.startswith(t)) for t in places))


def step_files(places, created):
    """-> the files the readers of the steps' bound read: each standing file a step's What names, and each file
    created under a directory it names."""
    return sorted({t for t in places if not t.endswith("/")} | {p for p in created if within_steps(p, places, created)})


def logged_places(text, kind):
    """-> the paths a design's log entries of one kind name in their Places."""
    out = set()
    for record in design_field_of.records(design_part_span.section(text, design_vocabulary.LOG)) or []:
        f = dict(record)
        if f.get("Entry", "").startswith(kind + "-"):
            out |= {path for path, _ in places(f.get("Places", ""))}
    return out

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


def additional_files(root, paths, committed=False):
    """Read the rest of the bound at the same revision as the search. Deletions have no current lines."""
    import search
    root = Path(root).resolve()
    indexed = set(search.operative_files(root, committed)) | set(search.fixture_files(root, committed))
    tree = search.committed_tree(root)[1] if committed else root
    deleted = {p for status, p in git_changes(root) or [] if "D" in status}
    for path in sorted(set(paths)):
        if (root / path).resolve() != root / path or not (root / path).resolve().is_relative_to(root):
            raise ValueError("indirect path in steps: " + path)
        source = tree / path
        if not source.is_file() and (path in deleted and not committed or committed and path in created_paths()):
            continue
        data = source.read_bytes().decode("utf-8")
        if "\0" in data:
            raise ValueError("cannot search binary file " + path)
        if path not in indexed:
            yield path, data


def additional_matches(root, paths, phrases, committed=False):
    """Use the search tokenizer for exact occurrences in files omitted from the search targets."""
    import search
    queries = [(search.stems(term), term, replacement, stays) for term, replacement, stays in phrases]
    for path, data in additional_files(root, paths, committed):
        sections = spec_text.sections(data) if path.endswith(".md") else {}
        for n, line in enumerate(data.splitlines()):
            words = search.stems(line)
            for wanted, term, replacement, stays in queries:
                if not wanted or not search.together_in(words, wanted):
                    continue
                lineage = next((s for s, (a, b) in sections.items() if a <= n < b), "")
                if not any(p == path and (s is None or lineage == s or lineage.startswith(s + " § ")) for p, s in stays):
                    yield path, n + 1, line.strip(), term, replacement


# @canon-spec specs/methodology/working-files/retired-phrase.md § Retired Phrase
def phrase_places(root, phrases, committed=False, fixtures=None, paths=()):
    """Return (path, line number, line, phrase, replacement) matches at the requested revision.
    Search operative files, fixtures selected by the caller and unindexed files in paths.
    Match adjacent terms with the shared tokenizer and honor each phrase exemption."""
    import search
    asked = [(search.COMMITTED_OPERATIVE if committed else search.CURRENT_OPERATIVE, lambda path: True)]
    if fixtures is not None:
        asked.append((search.COMMITTED_FIXTURE if committed else search.CURRENT_FIXTURE, fixtures))
    out, texts, trees = list(additional_matches(root, paths, phrases, committed)) if paths else [], {}, {}
    seen = {(p, n, phrase) for p, n, _, phrase, _ in out}
    for target, read_of in asked:
        engine = search.search_of(root, target=target)
        try:
            for phrase, replacement, stays in phrases:
                # asked for exact, as the canon's table of who asks has --show-retired-wording and --check-retired-wording ask:
                # each judges a retired phrase's exact wording, and words standing apart are other wording
                found = engine.terms(phrase, exact=True)
                if found.completeness != "complete":
                    raise ValueError("incomplete search for " + phrase)
                for place in found.places:
                    path, lineage = place.path, place.lineage or ""
                    if not read_of(path) or any(p == path and (s is None or lineage == s or lineage.startswith(s + " § ")) for p, s in stays):
                        continue
                    if path not in texts:
                        if committed and found.last_commit not in trees:
                            trees[found.last_commit] = spec_text.CommitTree(root, found.last_commit, run_git=search.asked)
                        data = (trees[found.last_commit] / path).read_bytes() if committed else (Path(root) / path).read_bytes()
                        texts[path] = data.decode("utf-8").replace("\r\n", "\n").split("\n")
                    for n in range(place.first, place.last + 1):
                        line = texts[path][n - 1].strip() if n <= len(texts[path]) else ""
                        if (path, n, phrase) not in seen:
                            seen.add((path, n, phrase))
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
    fixtures = Path(spec_text.FIXTURES)
    return any(Path(p) == fixtures or Path(p) in fixtures.parents
               or spec_text.durable_kind(p.rstrip("/")) == spec_text.FIXTURE for p in places)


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

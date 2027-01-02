"""Workspace for design documents."""

from . import _earlier as design_earlier
from . import _forms as design_forms
from collections import Counter
from pathlib import Path
import project_files
import reading
import reference_text
import spec_text
import re
import subprocess
import sys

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


def cycle_reading(value):
    """Read a cycle's baseline, the commit its Scope records or its copy in a project with no last commit, and optionally
    list both sides of its move map."""
    from . import _research_record
    import json
    try:
        if len(value) not in (1, 2):
            raise ValueError("expected DESIGN [MOVES]")
        design = Path(value[0])
        if not design.is_file() or not design_forms.is_plans_folder(design.parent):
            raise ValueError("expected a cycle's design file")
        # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
        # with no last commit there is no commit to record, and the copy holds the files the cycle started from
        root = repo_root()
        earlier = design_earlier.before(root, design.resolve())
        if earlier is None:
            raise ValueError("nothing kept the files before the design's changes, neither a last commit nor a copy")
        scope = _research_record.frame_parts(design.read_text(encoding="utf-8")).get("Scope", "")
        commits = re.findall(r"(?im)^Cycle baseline: `?([0-9a-f]{40}|[0-9a-f]{64})`?\s*$", scope)
        if len(commits) != 1 and earlier.commit:
            raise ValueError("expected one full Cycle baseline in the frame's Scope")
        moves = []
        if len(value) == 2:
            moves = json.loads(Path(value[1]).read_bytes())
            if not isinstance(moves, list) or not moves or not all(isinstance(pair, list) and len(pair) == 2
                    and all(isinstance(p, str) and p for p in pair) for pair in moves):
                raise ValueError("expected pairs of source and destination addresses")
        return show_cycle_line_changes(commits[0] if earlier.commit else earlier.name, moves, None if earlier.commit else earlier.tree)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print("Cannot compare the cycle:", error, file=sys.stderr)
        return 2


def working_callers():
    """Include plans and follow-ups even in projects that ignore their working files."""
    import os

    def unreadable(error):
        raise error

    paths = []
    for declared in spec_text.WORKING_FILE_PATHS:
        location = Path(declared)
        if not location.exists() and not location.is_symlink():
            continue
        if not declared.endswith("/"):
            paths.append(location)
            continue
        if not location.is_dir() or location.resolve() != location.absolute():
            raise ValueError("cannot read working folder directly: " + declared)
        for folder, dirs, names in os.walk(location, onerror=unreadable):
            base = Path(folder)
            for name in dirs:
                child = base / name
                if child.resolve() != child.absolute():
                    raise ValueError("indirect working folder " + str(child))
            paths.extend(base / name for name in names if name.lower().endswith(".md"))
    for source in sorted(paths):
        if source.resolve() != source.absolute() or not source.is_file():
            raise ValueError("unreadable working file " + str(source))
        yield source.as_posix(), source.read_text(encoding="utf-8")


def move_references(moves, then, now):
    """Give the source and all callers, including same-file references, to the builder for judgment."""
    from . import _report_fields as addresses
    def passage(files, place):
        path, lineage, _ = place
        source = files.get(path)
        if source is None or not lineage:
            return source
        held = [h for h in reading.headings(source) if reading.MARK.join(h.lineage) == lineage]
        if len(held) == 1:
            return "".join(source.splitlines(keepends=True)[held[0].line - 1:held[0].subtree_ends - 1])
        return None

    callers = []
    for label, files in (("baseline", then), ("current", now)):
        for host, text in sorted(files.items()):
            found = reading.citations(text)
            for n, line in enumerate(text.splitlines(), 1):
                match = reading.ANNOTATION.fullmatch(line)
                if match:
                    citation = reading.parse_citation(match[2])
                    if citation:
                        citation.line = n
                        found.append(citation)
            for c in sorted(found, key=lambda c: c.line):
                callers.append(((c.file or host, c.path or None, c.selector), label, host, c))

    for old, new in moves:
        pair = [addresses.place_of(reading.code_span(raw.strip("`"))) for raw in (old, new)]
        if not all(pair) or pair[0][0] not in then:
            raise ValueError("invalid move or missing baseline source: " + old)
        source, destination = passage(then, pair[0]), passage(now, pair[1])
        if source is None:
            raise ValueError("missing or ambiguous source " + old)
        print("Baseline source", old, "to", new)
        print(source)
        if destination is None:
            print("Missing or ambiguous destination", new)
        else:
            wanted = Counter(refactor_and_refine_lines(reference_text.strip(source)))
            held = Counter(refactor_and_refine_lines(reference_text.strip(destination)))
            for line, count in (wanted - held).items():
                print("Missing at destination", new, count, line)
        for place, label, host, c in callers:
            if any(addresses.covers(p, place) or addresses.covers(place, p) for p in pair):
                print(label, "%s:%d" % (host, c.line), c.written)


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def show_cycle_line_changes(baseline, moves=(), tree=None):
    """What a Refactor and Refine cycle changed since its baseline, for a reader to trace: every line of six words or
    more now repeated more often than at the baseline, every line now held fewer times than at the baseline, and every
    line held more times, each with the files holding it. It decides nothing, since whether a repeat is a second home or
    one made by design, and whether a loss or a gain is a steer, is judgment. baseline names a commit, or the copy where
    tree gives its files."""
    if tree is None:
        def git(*a):
            return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
        try:
            top = git("rev-parse", "--show-toplevel")
        except FileNotFoundError:
            sys.stderr.write("show-cycle-line-changes: git is not installed, and this reads a commit through it\n")
            return 2
        if top.returncode or Path(top.stdout.strip()).resolve() != Path.cwd().resolve():
            sys.stderr.write("show-cycle-line-changes: run it from the repository's root\n")
            return 2
        if git("rev-parse", "--verify", "--quiet", baseline + "^{commit}").returncode:
            sys.stderr.write("show-cycle-line-changes: no such commit: %s\n" % baseline)
            return 2
        tree = spec_text.CommitTree(Path.cwd(), baseline)

    def count(texts):
        n, where = {}, {}
        for path, text in texts:
            for t in refactor_and_refine_lines(text):
                n[t] = n.get(t, 0) + 1
                where.setdefault(t, []).append(path)
        return n, where
    prefix = tuple(p + "/" for p in REFACTOR_AND_REFINE_PATHS)
    then_files = sorted(f for f in tree.tracked() if f.startswith(prefix))
    now_files = sorted(f for f in project_files.project_paths(Path.cwd())[1] if f.startswith(prefix))
    old = {f: (tree / f).read_bytes().decode("utf-8") for f in then_files}
    current = {f: Path(f).read_text(encoding="utf-8") for f in now_files if Path(f).is_file()}
    if moves:
        paths = tuple(spec_text.scope_paths(tree))
        other = {f: (tree / f).read_bytes().decode("utf-8") for f in tree.tracked() if f not in old and
                 ((spec_text.is_working_file(f) and f.endswith(".md")) or
                  ((f in paths or f.startswith(tuple(p + "/" for p in paths))) and spec_text.durable_kind(f) == spec_text.OPERATIVE))}
        root = Path.cwd()
        today = dict(working_callers())
        for f in spec_text.scope_tree(root).walk(spec_text.scope_paths(root)):
            if f not in current and spec_text.durable_kind(f) == spec_text.OPERATIVE:
                if Path(f).resolve() != Path(f).absolute():
                    raise ValueError("indirect caller " + f)
                today[f] = Path(f).read_text(encoding="utf-8")
        move_references(moves, {**old, **other}, {**current, **today})
    then, then_where = count((f, reference_text.strip(body)) for f, body in old.items())
    now, where = count((f, reference_text.strip(body)) for f, body in current.items())
    # a line of six words or more repeats only by being copied or by design; a shorter line,
    # a heading or a table's header, repeats by nature, so a gain in one is listed as new instead
    repeated = sorted(t for t in now if now[t] > 1 and now[t] > then.get(t, 0) and len(t.split()) >= 6)
    lost = sorted(t for t in then if then[t] > now.get(t, 0))
    new = sorted(t for t in now if now[t] > then.get(t, 0) and t not in repeated)
    print("== show-cycle-line-changes since %s" % baseline)
    for label, lines, held in (("repeated", repeated, where), ("lost", lost, then_where), ("new", new, where)):
        for t in lines:
            print("%-10s %s\n           in %s" % (label, t, ", ".join(sorted(set(held[t])))))
    print("%d repeated, %d lost, %d new; each for a reader to trace to a steer, the move map, or a repeat made by design\n" % (len(repeated), len(lost), len(new)))
    return 0


def repo_root():
    try:
        found = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, **spec_text.NO_WINDOW)
    except FileNotFoundError:  # no git on the machine
        return Path.cwd()
    return Path(found.stdout.strip()) if found.returncode == 0 else Path.cwd()


def is_applying(design_text):
    """Whether a design's own Status, its header's, reads applying."""
    return dict(design_forms.opening_fields(design_forms.header_text(design_text))).get("Status") == "applying"


def uncommitted_changes(root):
    """The project's changes against the files before a design's, the last commit or, without one, the copy kept for the
    design whose changes stand: the files added and removed and both ends of a rename among them, a file version control
    ignores left out; none where nothing kept those files."""
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without version control there is no list of changes to ask for, so the files are compared with the copy
    earlier = design_earlier.before(root)
    return sorted({path for _, path in earlier.changes()}) if earlier else []


def kept_changes(root, design_text):
    """-> the paths the project holds changed against the files before a design's changes, where the design is not
    applying, so its reading is of those files, as the canon has a send-back's reading made while kept changes stand;
    else none. While a design is applying, the changes are its apply's own writing: a reading of the files takes them
    as they stand, and a reading of the plan's references alone takes the earlier files, which check_cited_headings
    asks for itself."""
    return [] if is_applying(design_text) else uncommitted_changes(root)

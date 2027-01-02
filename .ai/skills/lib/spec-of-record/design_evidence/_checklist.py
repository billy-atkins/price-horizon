"""Checklist for design documents."""

import constructs
from . import _earlier as design_earlier
from . import _evidence as design_evidence
from . import _text_units as design_text_units
from . import _workstack as design_workstack
import spec_text
import collections
import json
import re
import reading
import record_checks
import subprocess


def kept_copy(root, revision):
    """-> the folder of the copy a code run, or the design script entering applying, kept of the files at
    `revision`, found under the working files' folder of reports; None where none is kept."""
    tmp = root / spec_text.SCRATCH_SPACE
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # a design's copy, kept where the project has no last commit, is found as a code run's is
    for marker in sorted(tmp.rglob(design_earlier.KEPT_REVISION)) if tmp.is_dir() else []:
        try:
            if marker.read_text(encoding="utf-8").strip() == revision:
                return marker.parent
        except OSError:
            continue
    return None


def apply_origin(root, base):
    """-> the revision the apply's change starts from: `base` traced back through the targeted runs that read up to
    it, each run's kept copy standing beside its inventory, which names the base that run read from, to the first
    run's base, which no run's copy holds."""
    seen = {base}
    while True:
        folder = kept_copy(root, base)
        inventory = folder.with_suffix(".assignment.json") if folder else None
        try:
            earlier = json.loads(inventory.read_text(encoding="utf-8")).get("base revision") if inventory else None
        except (OSError, ValueError):
            earlier = None
        if not earlier or earlier in seen:
            return base
        seen.add(earlier)
        base = earlier


def text_of_bytes(data):
    """-> a file's text with its line endings made LF, as a Revision reads it."""
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def changed_audit_files(root, commit, now):
    """Read all comparison blobs through one Git process. A missing blob must never look like a new file."""
    import io
    listing = subprocess.run(["git", "ls-tree", "-rz", commit], cwd=root, capture_output=True,
                             **spec_text.NO_WINDOW)
    if listing.returncode:
        raise ValueError("cannot list the audit base")
    by_id = collections.defaultdict(list)
    tree = spec_text.scope_tree(root)
    for entry in listing.stdout.split(b"\0"):
        if not entry:
            continue
        metadata, path = entry.split(b"\t", 1)
        _, kind, blob = metadata.split()
        name = path.decode("utf-8")
        if kind == b"blob" and (name in now or name.endswith((".md", ".py")) and not design_workstack.is_working_file(name)
                                and not tree.excluded_from_code(name)):
            by_id[blob].append(name)
    read = subprocess.run(["git", "cat-file", "--batch"], input=b"".join(b + b"\n" for b in by_id),
                          cwd=root, capture_output=True, **spec_text.NO_WINDOW)
    if read.returncode:
        raise ValueError("cannot read the audit base")
    stream, old = io.BytesIO(read.stdout), {}
    for expected, paths in by_id.items():
        header = stream.readline().split()
        if len(header) != 3 or header[:2] != [expected, b"blob"]:
            raise ValueError("missing file in the audit base")
        raw = stream.read(int(header[2]))
        if stream.read(1) != b"\n":
            raise ValueError("incomplete file in the audit base")
        old.update(dict.fromkeys(paths, text_of_bytes(raw)))
    return {p: old.get(p) for p in sorted(set(old) | set(now)) if old.get(p) != now.get(p)}


def revision_texts(root):
    """The current side of the comparison contains only material in the current revision."""
    return {p: text_of_bytes(spec_text.audit_read((root / p).read_bytes)) for p in design_earlier.revision_paths(root)}


def files_at(root, base, *, now=None):
    """Compare current texts with a verified saved copy or the blobs listed for a Git commit."""
    if now is None:
        now = revision_texts(root)
    kept = kept_copy(root, base)
    if kept is not None:
        if design_evidence.snapshot_revision(kept) != base:
            raise ValueError("the saved comparison files changed")
        old = {f.relative_to(kept).as_posix(): text_of_bytes(spec_text.audit_read(f.read_bytes)) for f in kept.rglob("*")
               if f.is_file() and f.name != design_earlier.KEPT_REVISION}
        return {p: old.get(p) for p in sorted(set(old) | set(now)) if old.get(p) != now.get(p)}
    try:
        found = subprocess.run(["git", "rev-parse", "--verify", "-q", base + "^{commit}"], capture_output=True, text=True,
                               cwd=root, **spec_text.NO_WINDOW)
    except FileNotFoundError:
        found = None
    if found is None or found.returncode != 0:
        raise ValueError("no copy is kept of the files at %s, and no commit is named by it" % base)
    commit = found.stdout.strip()
    return changed_audit_files(root, commit, now)


def change_since(root, base, edits=None):
    """-> ({path: the 1-based lines the change wrote, a deletion marking the line it stands before}, [the text each
    change to a Markdown file replaced, by its lines]) for each file under review differing from the files at
    `base`."""
    import difflib
    lines, replaced = {}, []
    now = revision_texts(root)
    for path, old in files_at(root, base, now=now).items():
        new = now[path].split("\n") if path in now else []
        before = old.split("\n") if old is not None else []
        wrote, removed, added = set(), set(), set()
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, before, new, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            removed.update(range(a1 + 1, a2 + 1))
            added.update(range(b1 + 1, b2 + 1))
            wrote |= set(range(b1 + 1, b2 + 1)) if b2 > b1 else {min(b1 + 1, max(len(new), 1))}
            gone = "\n".join(l for l in before[a1:a2] if l.strip())
            if gone and path.endswith(".md"):  # wording a passage may still state: prose, not code
                replaced.append(gone)
        if edits is not None:
            edits[path] = ((old or "", removed), ("\n".join(new), added))
        if new and wrote:
            lines[path] = wrote
    return lines, replaced


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
def rewritten_units(root, changes):
    """-> {path: [(first, last) 1-based lines of each run of lines of a unit the change rewrote]}: each unit
    text_units gives that holds a line the change wrote."""
    out = {}
    for path, wrote in changes.items():
        units = design_text_units.text_units(path, text_of_bytes((root / path).read_bytes()))
        got = {run for _, lines in units.values() if not lines.isdisjoint(wrote) for run in ranges(lines)}
        if got:
            out[path] = sorted(got)
    return out


def ranges(numbers):
    """-> the contiguous runs of a set of line numbers, as (first, last)."""
    out = []
    for n in sorted(numbers):
        if out and n == out[-1][1] + 1:
            out[-1] = (out[-1][0], n)
        else:
            out.append((n, n))
    return out


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule
def rule_comparisons(root, edits, prescribed, code):
    """Pair each assigned check with its changed sources on either side of this run's diff."""
    import spec_checks
    path, title, level, key = ((spec_text.CODE_READING_CHECKS, "Code Reading Checks", 2, "Check") if code else
                               (spec_text.READING_CHECKS, "Specification Reading Checks", 2, "Audit"))
    if not prescribed:
        return {}
    current = spec_text.read(root / path) if (root / path).is_file() else ""
    hits = collections.defaultdict(lambda: [set(), set()])
    for side in (0, 1):
        catalog = edits[path][side][0] if path in edits else current
        table = spec_checks.first_table(catalog, title, key, level)
        if not table:
            continue
        header, rows = table
        lines = catalog.split("\n")
        changed = edits[path][side][1] if path in edits else set()
        headings = reading.sections(catalog)
        parent = next(h for h in headings.values() if h.title == title and h.level == level)
        for row in rows:
            method = row[0]
            if method not in prescribed:
                continue
            # A check's own instructions can contain tables and nested sections.
            child = headings.get(parent.lineage + (method,))
            for n in changed:
                if child and child.line <= n < child.subtree_ends:
                    hits[method, path + " [instructions]"][side].add(n)
                elif parent.line <= n < parent.ends:
                    line = lines[n - 1].strip()
                    if line.startswith("|"):
                        if method in constructs.cells(line):
                            hits[method, path + " [row]"][side].add(n)
                    elif code:
                        hits[method, path + " [instructions]"][side].add(n)
            method_file = re.sub(r"[^a-z0-9]+", "-", method.lower()).strip("-")
            if code:
                if method in ("Annotations", "Governed code and wiring", "Tests", "American English in code"):
                    method_file = "code-against-its-specs"
                elif method == "The technical overview's account of the code":
                    method_file = "technical-overview-against-the-code"
            sources = {f"specs/methodology/semantic-check-methods/{method_file}.md"}
            if "Enforces" in header:
                sources.update(m.group(1) for m in spec_checks.CITATION.finditer(row[header.index("Enforces")]))
            # Read each side's ownership, including an old group that moved or disappeared.
            for enforced in tuple(sources):
                enforced_file = reading.parted(enforced)[0]
                if enforced_file in edits:
                    body = edits[enforced_file][side][0]
                elif (root / enforced_file).is_file():
                    body = spec_text.read(root / enforced_file)
                else:
                    continue
                for owner, group, _ in record_checks.check_references(enforced_file, body):
                    if owner == enforced or reading.beneath(owner, enforced):
                        if not group or not group.startswith(record_checks.CHECK_DIRECTORY):
                            raise ValueError(f"invalid check reference for {owner}")
                        sources.add(group)
            for source in sources:
                file, _, heading = reading.parted(source)
                if file not in edits:
                    continue
                body, numbers = edits[file][side]
                if heading:
                    lineage = tuple(reading.titles(heading.split(" [", 1)[0]))
                    span = reading.sections(body).get(lineage)
                    numbers = {n for n in numbers if span and span.line <= n < span.subtree_ends}
                if numbers:
                    hits[method, source][side].update(numbers)

    def spans(numbers):
        return ",".join("%d-%d" % pair for pair in ranges(numbers)) or "absent"

    return {"Rule comparison: %s / %s" % pair: {"before %s -> after %s" % (spans(old), spans(new))}
            for pair, (old, new) in sorted(hits.items())}



# @canon-spec: specs/methodology/code-reading-checks.md § Code Reading Checks
# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def change_reading_checks(root, code):
    """-> the reading checks that read a change against what it replaced: those whose row holds `true` in the Reads
    Changes column, of the code's checks or of the reading units. A commit made before the column is read by what it
    said in its place: the words of a code check's row, or of the file of a specs check's method."""
    import spec_checks
    path, title, key = ((spec_text.CODE_READING_CHECKS, "Code Reading Checks", "Check") if code else
                        ("specs/methodology/semantic-check-methods/reading-units.md", "Reading Units", "Audit"))
    table = spec_checks.first_table(spec_text.read(root / path), title, key, 2) if (root / path).is_file() else None
    header, rows = table or ([], [])
    if "Reads Changes" not in header and type(root) is spec_text.CommitTree:
        said = "against what it replaced"
        method = lambda name: root / ("specs/methodology/semantic-check-methods/%s.md" % re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"))
        return {row[0] for row in rows if (any(said in cell for cell in row[1:]) if code else
                                           method(row[0]).is_file() and said in spec_text.read(method(row[0])))}
    return {row[0] for row in rows if dict(zip(header, row)).get("Reads Changes") == "true"}


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def start_inventory(report_path, assignment):
    """Write a report's starting Check Inventory, the assignment's revision, scope and judgments, where the report does
    not stand yet. A report already standing is left as it is, with whatever its coordinator added -> whether it
    wrote."""
    inventory = {key: assignment[key] for key in ("revision", "scope", "judgments")}
    try:
        with open(report_path, "x", encoding="utf-8", newline="\n") as file:
            file.write("## Check Inventory\n\n~~~json\n%s\n~~~\n" % json.dumps(inventory, ensure_ascii=False, indent=2, sort_keys=True))
    except FileExistsError:
        return False
    return True


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
def targeted_code_readings(root, base, judged=None):
    """Return changed code paths, required sub-scopes and judgments for a targeted code audit.
    Zoom out from changes since `base` except where the apply's full code audit already judged the file.
    Units rewritten since the start of the apply set the boundary for older breaches."""
    import search
    tree = spec_text.scope_tree(root)
    edits = {}
    changes, replaced = change_since(root, base, edits)
    changes = {p: lines for p, lines in changes.items() if spec_text.CODE in tree.read_by(p)}
    rewritten = rewritten_units(root, changes)
    origin = apply_origin(root, base)
    if origin != base:
        whole, _ = change_since(root, origin)
        whole = {p: lines for p, lines in whole.items() if spec_text.CODE in tree.read_by(p)}
        applied = rewritten_units(root, whole)
    else:
        whole, applied = changes, rewritten
    told = ["%s:%d-%d" % unit for unit in sorted((p, a, b) for p, spans in applied.items() for a, b in spans)]
    boundary = " -> findings: a breach the change caused, and an older breach in a unit the apply rewrote: " + ", ".join(told)
    paths = sorted(changes)
    # the required sub-scopes of the design's audit, those the apply's whole change lies in
    required = sorted({s for p in sorted(set(paths) | set(whole)) for s in tree.sub_scopes_of(p)
                       if s in spec_text.run_sub_scopes() or s == spec_text.CODE})
    prescribed = design_evidence.prescribed_readings(root, required) if required else {}
    judged = set(judged or ())
    reach = search.zoom_out_reach(root, {p: l for p, l in changes.items() if p not in judged}, code=True, replaced=replaced)
    compare = (" -> where the check's method compares a unit with other places, its matches by citation, by terms "
               "and by meaning, each read around and up and no further, one judgment to a section its matches fall in")
    alone = " -> its change alone, read against what it replaced: a full code audit judged the unit as it stands"
    reads_a_change = change_reading_checks(root, code=True)
    judgments = {"Scope membership": set(paths)}
    for method, reads in prescribed.items():
        judgments[method] = {"%s:%d-%d%s%s" % (p, a, b, compare, boundary) for p, lines in reach.items()
                             if tree.read_by(p) & reads for a, b in ranges(lines)}
        if method in reads_a_change:
            judgments[method] |= {"%s:%d-%d%s%s" % (p, a, b, alone, boundary) for p, spans in rewritten.items()
                                  if p in judged and tree.read_by(p) & reads for a, b in spans}
    judgments.update(rule_comparisons(root, edits, prescribed, code=True))
    return paths, required, judgments

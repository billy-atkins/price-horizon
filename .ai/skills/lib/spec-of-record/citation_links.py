"""A reference's link: the anchor GitHub gives the heading a reference names, the link a reference in a file a person reads
carries, and the link stripped again for a script reading the reference. Run by no agent directly: the design-specs
skill's entry script writes the links, and the audit-specs skill's checks them.
"""

import modeling
import project_files
import project_scope
import source_text
from pathlib import Path
from reference_text import live_lines, strip
import re
import reading
import reference_text


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
# the files a person reads on GitHub, the only ones carrying links: the files of the scopes of the specifications and
# of the documentation, as the tree of scopes names them, the specifications' as the index walk finds them, but the
# specs' instructions to agents
LINKED_SCOPES = ("specs", "documentation")
UNLINKED_NAMES = ("AGENTS.md",)

# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope
# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
# These containers hold documents. Below them a spec may itself be laid out as a folder.
SPEC_COLLECTIONS = {"specs", "specs/methodology", "specs/application",
                    "specs/application/product", "specs/application/technical"}

# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
# a field whose value declares what a definition or an instance is, rather than sending a reader to text: its key's
# line, its value ending at the space and the backslash that end a field's line; the list beneath its key is read
# through the one reader of a block of fields
UNLINKED_FIELDS = re.compile(r"^\s*\*\*(?:Construct|Extends|Implements):\*\*(?: (?P<value>.*?))?(?: \\)?$")


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def linked_files(root):
    """Return the Markdown specifications and documentation named by the scope tree for readers on GitHub.
    Walk specification directories by their indexes with project_files.indexed and omit agent instructions."""
    tree, out = project_files.scope_tree(root), []
    for top in tree.top_paths(LINKED_SCOPES):
        p = root / top
        if p.is_dir() and source_text.SPECS in tree.scopes_of(top):
            out += [f for f in project_files.indexed(root, top) if f.name not in UNLINKED_NAMES]
        elif p.is_dir():
            out += [f for f in p.rglob("*.md") if f.name not in UNLINKED_NAMES]
        elif p.is_file() and p.suffix == ".md" and p.name not in UNLINKED_NAMES:
            out.append(p)
    return sorted(out)


def slug(title):
    """-> GitHub's anchor for a heading's title: inline code marks and emphasis dropped, lowercase, every character
    but a letter, a digit, a space, a hyphen or an underscore dropped, and each space made a hyphen."""
    text = re.sub(r"[`*]", "", title.strip()).lower()
    text = "".join(c for c in text if c.isalnum() or c in " -_")
    return text.replace(" ", "-")


def anchors(text):
    """-> {lineage: anchor} for each heading below the title, its anchor numbered as GitHub numbers a title met again.
    Of two headings sharing a lineage, the lineage names the first."""
    seen, out = {}, {}
    for h in reading.headings(text):
        base = slug(h.title)
        n = seen.get(base, 0)
        seen[base] = n + 1
        if h.level > 1:
            out.setdefault(" § ".join(h.lineage), base if n == 0 else f"{base}-{n}")
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
class Resolver:
    """Resolves a reference's span, in the file holding it, to the link it carries, reading each file once."""

    def __init__(self, root):
        self.root, self.cache = root, {}
        # a link reaches only a file GitHub serves, one version control tracks; where the files are under none, as in a
        # scratch copy, every file is taken as served but a working file, which would be kept out of version control
        self.tracked = source_text.tracked(root)

    def served(self, rel):
        """-> whether GitHub serves the file: one version control tracks, or with none any but a working file, and never
        a folder's index, which nothing refers to."""
        if Path(rel).name == "index.md" or not (self.root / rel).is_file():
            return False
        return rel in self.tracked if self.tracked is not None else not project_scope.is_working_file(rel)

    def file_anchors(self, rel):
        if rel not in self.cache:
            f = self.root / rel
            self.cache[rel] = anchors(f.read_text(encoding="utf-8").replace("\r\n", "\n")) if f.is_file() else None
        return self.cache[rel]

    def directory_target(self, rel):
        """Resolve a whole directory. Within specs, only known collections can be distinguished
        mechanically from documents laid out as folders."""
        if any(part in ("", ".", "..") for part in rel.split("/")) or not (self.root / rel).is_dir():
            return None
        prefix = rel + "/"
        if rel.startswith("specs/") and rel not in SPEC_COLLECTIONS and not prefix.startswith(project_files.EXAMPLES):
            return None
        if self.tracked is None:
            below = (f.relative_to(self.root).as_posix() for f in (self.root / rel).rglob("*") if f.is_file())
            if all(project_scope.is_working_file(path) for path in below):
                return None
        elif not any(path.startswith(prefix) for path in self.tracked):
            return None
        return f"/{rel}"

    def target(self, span, host):
        """-> the link's target for a reference's span, or None where it is no reference or resolves to nothing."""
        c = reading.parse_citation(span)  # the one reading of a Spec of Record address's form
        if c is None:
            return None
        if c.lineage:
            if c.file and not c.file.endswith(".md"):
                return None  # only a Markdown file holds a heading
            rel = c.file or host
            if not self.served(rel):
                return None
            found = self.file_anchors(rel)
            anchor = found.get(c.path) if found else None
            if anchor is None:
                return None
            return f"#{anchor}" if not c.file else f"/{rel}#{anchor}"
        # a whole file is named by its path from the repository's root; a bare file name, as a row of a folder's index
        # naming a file beside it or words naming a kind of file, is no reference
        return f"/{c.file}" if self.served(c.file) else self.directory_target(c.file)


def refresh_tree(root):
    """-> the files under root whose links refresh changed, each written back with its line endings kept."""
    resolver, changed = Resolver(root), []
    for f in linked_files(root):
        raw = f.read_bytes()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8").replace("\r\n", "\n")
        new = refresh(text, f.relative_to(root).as_posix(), resolver)
        if new != text:
            f.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
            changed.append(f)
    return changed


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def problems(scope):
    """-> (path, line, problem) for each line of a file a person reads whose links refresh would change, and each link in
    a file no person reads on GitHub, a skill or a file of instructions to agents: read from the scope's tree, the
    audit's scope read once or a test's fixtures."""
    root = scope.root
    resolver, out = Resolver(root), []
    linked = set(linked_files(root))
    for f in linked:
        text = f.read_text(encoding="utf-8").replace("\r\n", "\n")
        rel = f.relative_to(root).as_posix()
        for n, (old, new) in enumerate(zip(text.split("\n"), refresh(text, rel, resolver).split("\n")), 1):
            if old != new:
                out.append((rel, n, "a reference's link missing, not reaching what the reference resolves to, or standing where none belongs"))
    others = [f for f in (root / ".ai/skills").rglob("*.md")] if (root / ".ai/skills").is_dir() else []
    others += [f for f in root.rglob("AGENTS.md") if ".ai" not in f.relative_to(root).parts]
    for f in sorted(set(others) - linked):
        for n, line in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
            if reference_text.LINKED.search(line):
                out.append((f.relative_to(root).as_posix(), n, "a reference's link in a file agents read, which carries none"))
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def refresh(text, host, resolver):
    """-> the text with each reference a reader sees carrying the link it resolves to, a link that no longer
    resolves removed, a fenced block, the front matter, a heading and a Construct, an Extends or an Implements
    field's value left alone."""
    lines = strip(text).split("\n")
    live = live_lines("\n".join(lines))
    stands = reading.lines("\n".join(lines))  # where each line stands, the one reading's
    skip = set()  # the lines of a Construct, an Extends or an Implements field's list, each left as written
    for i, line in enumerate(lines):
        if i in skip:
            continue
        m = UNLINKED_FIELDS.match(line)
        if m:
            if not (m["value"] or "").strip():
                fields, after = modeling.read_block(lines, i, modeling.indent(line), len(lines))
                until = fields[1]["line"] if len(fields) > 1 else after
                skip.update(range(i + 1, until))
            continue
        if not live[i] or stands[i].kind == reading.HEADING:
            continue

        def link(m):
            target = resolver.target(m.group(2), host)
            return f"[{m.group(0)}]({target})" if target else m.group(0)
        lines[i] = reference_text.SPAN.sub(link, line)
    return "\n".join(lines)

"""The search of Spec of Record's scope and the code, one copy the skills' scripts share: who refers to a place, which sections are referred to and
from where, which lines a Spec of Record address names, where a term is used, which units of code hold a structure, which places say
the same as a passage, and which places match a pattern. .ai/skills/search-spec-of-record-scope/ runs it for an agent,
and another skill's script calls it through `search_of`, the one way in for every caller.

A search of the project's own files is answered by the one process serving the project (`serve`), reached over HTTP on
the machine's own address: its one queue holds the searches in the order they arrive and its one queue processor runs
them one at a time, keeping the model loaded. The SDK (`search_of`, `Served`, `dispose`) starts that process where none
is up and sends a search again where its process is lost. A search of a copy of the project's files, a worktree among
them, or of a project a test wrote, runs in its asker's own process under that folder's search lock (`Local`).

Every use first checks everything the search requires and stops where any is missing (`check_requirements`). It
answers from an index kept in its skill's scratch space, built whole on first use and brought up to date by reading
only the files that changed. It gives each answer to its caller in memory, and writes one to a file, in the form its
skill states, only where the caller names the file (`Result`).

Where a line stands, under which headings and in which fenced block, and the form a Spec of Record address takes are the one
reading's. Every place a search gives is a Spec of Record address of the narrowest of a keyed part, a section or a file
holding its lines, and says what those lines stand in (`Place`). The search leaves out no place for the section or the
table it stands in: a caller leaves out by their Spec of Record addresses the places it does not want. A search by meaning ranks a
section's prose alone, and sets places apart when asked by a Spec of Record address (`meaning`).

A search answers over one target, the operative files as they stand unless it names another: the operative files as
a commit held them, the fixture files as they stand or as a commit held them, or the working files it is given the
paths of (TARGETS). A search of a commit's files is the one search that asks version control anything, and it stops
where it cannot be answered (`version_control`, `asked`).

The search keeps an index to each kind of durable file, the operative files' and the fixture files', and no index
holds a file of the other kind (`listed`, INDEX). So a search of the operative files reads, counts and ranks within
the operative files alone, whatever kind of search it is, and a search of the fixture files within the fixture files
alone. A search of the working files reads the operative files' index, which holds the working files it was given
beside the operative files their references name.

A search by meaning compares distinct passage and eligible sentence views, including standalone sentences,
and gives the part of that ranking its caller asks for, the first RANKED places where it asks for none. Parts asked
one after another make up the one ranking (`meaning`, TIERS).

Every result carries a snapshot code, and the search gives the present one on request (`snapshot`,
`Search.snapshot_code`). The search keeps each answer it
computes of a kind resting on the files of its target alone, and gives it again while what was asked, the files and
its own reading stand (`Search.kept_answer`, `own_reading`). It tells its caller where a question names nothing to ask
of (`Result.names_nothing`).
"""
import ast
import collections
import functools
import hashlib
import hmac
import http.client
import http.server
import importlib.util
import io
import json
import os
import re
import secrets
import shutil
import socketserver
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import tokenize
from pathlib import Path

import code_checks
import languages
import constructs
import external_references
import reading
import record_types
import spec_text

SKILL = "search-spec-of-record-scope"
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space
SCRATCH = ".ai/tmp/" + SKILL
OLD_RESULTS = "results"  # the folder of the scratch space an earlier version wrote its results to, cleared as stale
MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DIMENSIONS = 384
SCHEMA = "19"
RANKED = 20       # the places a search by meaning gives where its caller asks for no part of its ranking
CANDIDATES = 50   # the first tier of candidate passages from each ranking
EMBED_RUN = 256   # the texts given the model in one run, their vectors written before the next
EMBED_BATCH = 16  # the texts the model takes at once within a run, which sets the memory a run needs
# How far each ranking is read, and the place of the whole ranking that reading fills to. A search's first places are
# fused from each ranking's first CANDIDATES, as cheaply as a search costs with no part asked for, and a part further
# on reads each ranking further. A tier never reorders the places an earlier one gave, so parts asked one after
# another make up one ranking.
TIERS = ((CANDIDATES, 40), (CANDIDATES * 4, 160), (CANDIDATES * 16, 640), (CANDIDATES * 64, None))
DEEPEST = 4096    # the most rows of a ranking read at once
PASSAGE = 1000    # the most characters of a passage, which the model reads whole
SENTENCE = 40     # the fewest characters of a passage or a sentence worth ranking
MAX_NAME = 150    # the longest a result's key grows, the words asked cut to fit

# @canon-spec specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search
KINDS = ("citers", "cited sections", "lines", "terms", "code structure", "meaning", "pattern")
STRUCTURES = ("defines", "calls", "constructs", "extends", "implements", "references", "annotated-with")

# @canon-spec specs/methodology/working-files/checks-report/search.md § Search § Search Targets
# the files a search answers over, one target to a search and to its result, each named for the files it reads
CURRENT_OPERATIVE, COMMITTED_OPERATIVE, CURRENT_FIXTURE, COMMITTED_FIXTURE, WORKING = (
    "current-operative-files", "committed-operative-files", "current-fixture-files", "committed-fixture-files",
    "working-files")
TARGETS = (CURRENT_OPERATIVE, COMMITTED_OPERATIVE, CURRENT_FIXTURE, COMMITTED_FIXTURE, WORKING)
# the leaves of the tree of scopes the candidates and the reading units place a file by
CORE_CANON, SKILLS = spec_text.CORE_CANON, spec_text.SKILLS
# the kind of durable file each target of the durable files reads, and the targets reading them as a commit held them
DURABLE_KIND = {CURRENT_OPERATIVE: spec_text.OPERATIVE, COMMITTED_OPERATIVE: spec_text.OPERATIVE,
                CURRENT_FIXTURE: spec_text.FIXTURE, COMMITTED_FIXTURE: spec_text.FIXTURE}
OF_A_COMMIT = (COMMITTED_OPERATIVE, COMMITTED_FIXTURE)
# the index of each kind of durable file, a file of its own in the scratch space, so neither holds the other's text
INDEX = {spec_text.OPERATIVE: "index.sqlite", spec_text.FIXTURE: "fixture-files-index.sqlite"}
HELD = "working-files-held"   # a working file the index holds and the search in hand was not given, its content kept
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def working_files():
    """-> the paths of the working files, as the tree of scopes reads them, a directory's without its closing slash."""
    return tuple(w.rstrip("/") for w in spec_text.WORKING_FILE_PATHS)
# where a place's lines stand, as a place says it
STANDS = {reading.TABLE: "table", reading.HEADING: "heading", reading.FENCED: "fenced block"}
# the form a snapshot code is written in, sixteen hexadecimal digits
SNAPSHOT = re.compile(r"[0-9a-f]{16}")
# where a question names nothing to ask of, each told apart from the others
NO_PLACE = "a Spec of Record address naming no place among the files the search reads"
NO_WORD = "a term or a passage reducing to no word"
NO_FILE = "a path under which no file of the target stands"
NAMES_NOTHING = (NO_PLACE, NO_WORD, NO_FILE)
# what a search by meaning tells its searcher, in place of ranking, where it is asked a passage closing on a question:
# the places worded as a question is are rarely the rule answering it
QUESTION_TURNED_BACK = ("a search by meaning ranks places by their wording, so a question finds the places worded as the question is "
                        "and may miss the rule answering it: ask again as a statement, in the words a rule answering the question would use")
# the kinds of search whose answer rests on the files of its target alone, so the search keeps it: a search by meaning
# ranks over every content its index holds, and a search of the structure `constructs` reads the classes all of it defines
KEPT_KINDS = ("citers", "cited sections", "lines", "terms", "code structure", "pattern")
NOT_KEPT_STRUCTURES = ("constructs",)


_OWN_READING = None
_IMPORTED = {}   # the hash of a module's text -> the modules of the shared code it imports, read once for each text


def code_reading():
    """-> the code of all the search's reading rests on but the files it searches, read afresh: what its entry script,
    this script and each module of the shared code it imports hold, the constructs' home, the Python running it, the
    form of its index and the name of its model. A serving process compares it, as each search is requested, with the
    reading it started with."""
    lib, seen, todo = Path(__file__).resolve().parent, {}, [Path(__file__).resolve()]
    while todo:
        script = todo.pop()
        if script.name in seen:
            continue
        data = script.read_bytes().replace(b"\r\n", b"\n")
        sha = seen[script.name] = hashlib.sha256(data).hexdigest()
        if sha not in _IMPORTED:
            found = []
            try:
                tree = ast.parse(data.decode("utf-8-sig"))
            except (SyntaxError, UnicodeDecodeError):
                tree = None
            for node in ast.walk(tree) if tree else ():
                names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) and node.module and not node.level else []
                found += [name.split(".")[0] for name in names]
            _IMPORTED[sha] = found
        todo += [lib / (name + ".py") for name in _IMPORTED[sha] if (lib / (name + ".py")).is_file()]
    entry = lib.parent / SKILL / "scripts" / (SKILL + ".py")
    if entry.is_file():
        seen["\0entry"] = hashlib.sha256(entry.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    # the constructs' home declares the keys their parts are listed by, so the index is built anew where it changes
    canon = lib.parents[2] / record_types.CONSTRUCTS_HOME
    if canon.is_file():
        seen["\0constructs"] = hashlib.sha256(canon.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    seen["runtime"] = str((sys.executable, sys.version, os.environ.get("SPEC_OF_RECORD_GENERATION")))
    held = "\n".join(f"{name}\0{sha}" for name, sha in sorted(seen.items())) + "\n" + SCHEMA + "/" + MODEL
    return hashlib.sha256(held.encode()).hexdigest()[:16]


def own_reading():
    """-> the code of the search's own reading: the code of its own code as the files running it had it when it was
    first asked (`code_reading`), or, in a serving process, the reading it started with. An answer the search kept is
    given again only under the reading that computed it."""
    global _OWN_READING
    if _OWN_READING is None:
        _OWN_READING = code_reading()
    return _OWN_READING


# ---------------------------------------------------------------------------------------------------------------------
# The project's version control, which a search of a commit's files alone asks

class CannotSearch(Exception):
    """Raised where a search cannot be answered as it was asked, its words saying why. The search then stops."""


NONE_READ, GIT = "none read", "git"


def version_control(root):
    """Find repository membership from markers up to Git’s configured ceiling."""
    return GIT if languages.under_git(root) else NONE_READ


def asked(command, root, **given):
    """-> git's answer to a command, its output as bytes, or a stop naming what was asked and git's own words where it
    answers with a failure or cannot be run."""
    said = "`" + " ".join(command) + "`"
    try:
        done = subprocess.run(command, cwd=root, capture_output=True, **spec_text.NO_WINDOW, **given)
    except OSError as e:
        if isinstance(e, FileNotFoundError) and Path(root).is_dir():
            raise CannotSearch(f"{SKILL}: the project is under git and git is not installed or not on the path. "
                               f"Install git or select its executable on PATH. The search asked {said}: {e}") from e
        raise CannotSearch(f"{SKILL}: the committed files cannot be searched, since git could not be run. The search asked {said}, and the answer was: {e}")
    if done.returncode:
        words = done.stderr.decode("utf-8", "replace").strip() or f"no words, and the exit code {done.returncode}"
        raise CannotSearch(f"{SKILL}: the committed files cannot be searched, since git answered with a failure. The search asked {said}, and git answered: {words}")
    return done.stdout


def committed_tree(root, commit=None):
    """-> (the commit's full name, its files as spec_text.CommitTree reads them), the last commit unless another is
    named, the search stopping in each case it cannot be answered in."""
    case = version_control(root)
    if case == NONE_READ:
        raise CannotSearch(f"{SKILL}: the committed files cannot be searched, since the project is under no version control the search reads: neither `{Path(root).as_posix()}` nor a folder above it holds a repository. "
                           f"A search of `{CURRENT_OPERATIVE}`, of `{CURRENT_FIXTURE}` or of `{WORKING}` needs none.")
    name = asked(["git", "rev-parse", "--verify", (commit or "HEAD") + "^{commit}"], root).decode("utf-8", "replace").strip()
    tree = spec_text.CommitTree(root, name, run_git=asked)
    for rel in sorted(tree.tracked())[:1]:
        try:
            (tree / rel).read_bytes()
        except (ValueError, KeyError) as error:
            raise CannotSearch(f"{SKILL}: the committed files cannot be searched, since git gave no content for a file the commit lists. "
                               f"The search asked `git cat-file --batch` for the files of {name}, and received this error: {error}.") from error
    return name, tree


# What the search requires

class Requirement:
    def __init__(self, name, why, install=None, present=None):
        self.name, self.why, self._install = name, why, install
        self.module = present if isinstance(present, str) else None
        self.present = self.package_present if self.module else present

    @property
    def install(self):
        if self.module:
            return "update the private runtime through setup-spec-of-record for " + external_references.pip_requirement(self.name)
        return self._install

    def package_present(self, root):
        if importlib.util.find_spec(self.module) is None:
            return False
        try:
            external_references.check_version(self.name)
        except (ImportError, RuntimeError):
            return False
        return True


def project_root_of(folder):
    """-> the project root of the project whose files a folder holds, told from the files alone and asked of no
    version control: where the folder holds a copy version control made as a worktree, its `.git` a file naming its
    own folder in the project's repository, and that folder naming the repository the copy shares, the folder holding
    that repository; else the folder itself, the project root, one under no version control and a submodule among them."""
    folder = Path(folder).resolve()
    named = folder / ".git"
    try:
        words = named.read_text(encoding="utf-8").strip() if named.is_file() else ""
        if words.startswith("gitdir:"):
            own = (folder / words[len("gitdir:"):].strip()).resolve()
            shared = (own / (own / "commondir").read_text(encoding="utf-8").strip()).resolve()
            if shared.name == ".git" and shared.parent.is_dir():
                return shared.parent
    except (OSError, UnicodeDecodeError):
        pass
    return folder


_HOME = None


def home():
    """-> the project that keeps what the search needs beside the files it reads, the model's files: the project root
    of the project the search's own skill stands in. A worktree gives the same one, wherever it stands, so what was set
    up once is found from each. Any other copy of the project's files is a home of its own."""
    global _HOME
    if _HOME is None:
        _HOME = project_root_of(Path(__file__).resolve().parents[3])
    return _HOME


# the most memory a process holding the search's model takes, the model and its working memory with room, which the
# test of scale holds a build of an index under and a run of the tests counts each process at
MODEL_MEMORY = 1 << 30


def model_threads():
    """-> the threads the search's model works on: the number a run of the tests hands the process it starts, or,
    handed none, half the machine's processors, so a search run by hand leaves the rest to whoever is using the
    machine."""
    from spec_text import MODEL_THREADS_NAMED
    handed = os.environ.get(MODEL_THREADS_NAMED, "")
    return int(handed) if handed.isdigit() and int(handed) > 0 else max(1, (os.cpu_count() or 2) // 2)


def model_folder():
    """A verified generation, or the original cache used by existing workspaces."""
    scratch = home() / SCRATCH
    try:
        name = (scratch / "active-model").read_text(encoding="ascii").strip()
    except FileNotFoundError:
        return scratch / "model"
    except UnicodeDecodeError as error:
        raise MissingRequirements(f"{SKILL}: invalid active-model name in {scratch}") from error
    if not re.fullmatch(r"model-[a-zA-Z0-9_-]+", name):
        raise MissingRequirements(f"{SKILL}: invalid active-model name in {scratch}")
    return scratch / name


_EMBEDDERS, _LOADING = {}, threading.Lock()
MODEL_LOADS = 0   # how many times this process has loaded the model


def embedder():
    """-> the model, loaded on the first search needing a vector and kept for the process's life, on the threads
    `model_threads` gives: so no later search the process makes, or serves, loads it again."""
    global MODEL_LOADS
    threads = model_threads()
    with _LOADING:
        if threads not in _EMBEDDERS:
            from fastembed import TextEmbedding
            os.environ.setdefault("HF_HUB_OFFLINE", "1")
            _EMBEDDERS[threads] = TextEmbedding(model_name=MODEL, cache_dir=str(model_folder()), local_files_only=True, threads=threads)
            MODEL_LOADS += 1
        return _EMBEDDERS[threads]


def _model_present(root):
    folder = model_folder()
    return folder.is_dir() and any(f.is_file() and f.suffix == ".onnx" for f in folder.rglob("*"))


ENTRY = "python .ai/skills/" + SKILL + "/scripts/" + SKILL + ".py"
def _sqlite_present(root):
    if not hasattr(sqlite3.Connection, "enable_load_extension"):
        return False
    try:
        sqlite3.connect(":memory:").execute("create virtual table t using fts5(x)")
    except sqlite3.Error:
        return False
    return True


REQUIREMENTS = [
    Requirement("a Python whose SQLite loads extensions and has full-text search", "the index is an SQLite database that searches text itself and loads the extension holding the vectors",
                "install Python from python.org, or another build whose sqlite3 module has enable_load_extension and FTS5", _sqlite_present),
    Requirement("sqlite-vec", "writes each passage's vector in the form the index holds",
                present="sqlite_vec"),
    Requirement("fastembed", "runs the model on this machine that turns a passage into the vector a search by meaning ranks by",
                present="fastembed"),
    Requirement("numpy", "scores the passages searched by meaning, their vectors compared at once",
                present="numpy"),
    Requirement("tree-sitter", "parses code in the stack's languages into units, so code is searched as code",
                present="tree_sitter"),
    Requirement("tree-sitter-language-pack", "identifies source languages and reads selected grammars offline",
                present="tree_sitter_language_pack"),
    Requirement("markdown-it-py", "reads Markdown as CommonMark and its tables as GitHub Flavored Markdown, so a search by terms finds a phrase's words apart only where prose stands",
                present="markdown_it"),
    Requirement("uniseg", "bounds a sentence as Unicode Standard Annex #29 bounds it, so a phrase's words are found apart only within one sentence",
                present="uniseg"),
    Requirement("the model's files", "the model " + MODEL + ", kept on this machine so a search sends no text anywhere and downloads nothing",
                ENTRY + " --install-model", _model_present),
]


def missing_requirements(root):
    return [r for r in REQUIREMENTS if not r.present(root)]


def requirements_report(root):
    """-> (the report's text, the count missing): each thing the search requires, present or missing, with why the
    search needs it and the command installing it."""
    missing = missing_requirements(root)
    out = []
    if missing:
        out.append(f"{SKILL}: the search cannot run. Of the {len(REQUIREMENTS)} things it requires, {len(missing)} {'is' if len(missing) == 1 else 'are'} missing.")
    else:
        out.append(f"{SKILL}: everything the search requires is present.")
    for r in REQUIREMENTS:
        out.append(f"  {'MISSING' if r in missing else 'present'}  {r.name}: {r.why}")
        if r in missing:
            out.append(f"           to install it: {r.install}")
    if missing:
        out.append("Every kind of search checks all of these before it reads or writes, so install each one missing, then run the search again.")
        if any(r.name == "the model's files" for r in missing) and any(r.name == "fastembed" for r in missing):
            out.append("Install fastembed before the model's files, since it downloads them.")
    return "\n".join(out), len(missing)


class MissingRequirements(Exception):
    """Raised by any use of the search where something it requires is missing, before anything is read or written."""


def check_requirements(root):
    text, count = requirements_report(root)
    if count:
        raise MissingRequirements(text)


def remove_old_models(active):
    """Remove each model folder but the active one, a stale output. One a process holds open cannot be renamed on Windows,
    so it stays for a later run. Elsewhere the process keeps reading the files it has open."""
    for folder in [active.parent / "model", *active.parent.glob("model-*")]:
        if folder == active or not folder.is_dir():
            continue
        retired = folder if folder.name.endswith("-retired") else folder.with_name(folder.name + "-retired")
        try:
            folder.rename(retired)
        except OSError:
            continue
        shutil.rmtree(retired, ignore_errors=True)


def install_model(root):
    """Reuse an offline-verified cache, or publish a verified replacement generation, then remove each older one."""
    package = next(r for r in REQUIREMENTS if r.name == "fastembed")
    if not package.present(root):
        raise MissingRequirements(f"{SKILL}: the required fastembed release is missing, and it downloads the model's files.\n  install it with: {package.install}")
    from fastembed import TextEmbedding

    def verify(folder):
        model = TextEmbedding(model_name=MODEL, cache_dir=str(folder), local_files_only=True, threads=model_threads())
        vector, = model.embed(["a passage"])
        if len(vector) != DIMENSIONS:
            raise ValueError("the local model returned the wrong vector dimension")

    scratch = home() / SCRATCH
    scratch.mkdir(parents=True, exist_ok=True)
    try:
        folder = model_folder()
    except MissingRequirements:
        folder = None
    if folder is not None and folder.is_dir():
        try:
            verify(folder)
        except Exception:
            # The downloaded cache may be partial. Keep it in place while verifying the replacement.
            pass
        else:
            remove_old_models(folder)
            return folder
    generation = Path(tempfile.mkdtemp(prefix="model-", dir=scratch))
    try:
        model = TextEmbedding(model_name=MODEL, cache_dir=str(generation), threads=model_threads())
        del model
        verify(generation)
        with tempfile.NamedTemporaryFile(dir=scratch, delete=False) as marker:
            temporary = Path(marker.name)
            try:
                marker.write(generation.name.encode("ascii"))
                marker.close()
                os.replace(temporary, scratch / "active-model")
            finally:
                marker.close()
                temporary.unlink(missing_ok=True)
    except Exception as error:
        shutil.rmtree(generation)
        raise MissingRequirements(f"{SKILL}: could not install and verify {MODEL}: {error}") from error
    remove_old_models(generation)
    return generation


# ---------------------------------------------------------------------------------------------------------------------
# A Markdown file as the index holds it, each part taken from the one reading

LINK = re.compile(r"\[(`[^`\n]+`)\]\((?:/|#)[^)\s]*\)")
BARE = reading.BARE
ANNOTATION = reading.ANNOTATION
squeeze = reading.squeeze


def strip_links(text):
    """-> text with the link each reference carries set aside, the reference left as written."""
    return LINK.sub(r"\1", text)


def written(rows):
    """-> the text the rows were read from, which the one reading keeps once read."""
    return "\n".join(r[0] for r in rows)


def markdown_lines(text):
    """-> [(line, fenced, info)] for each line of a Markdown file, as the one reading reads it: whether it stands in
    a fenced block, its fences among it, and the block's info string. Front matter is read as a block of its own, its
    info `front matter`."""
    found = reading.blocks(text)
    return [(ln.text, ln.kind in (reading.FENCED, reading.FRONT_MATTER),
             "front matter" if ln.kind == reading.FRONT_MATTER else found[ln.block].word if ln.kind == reading.FENCED else "")
            for ln in reading.lines(text)]


def markdown_headings(rows):
    """-> [(lineage, occurrence, level, line, own_end, subtree_end)], lines 1-based, ends exclusive, from the headings
    the one reading gives. A level-1 heading is the file's title and opens no lineage. The whole file is the lineage
    ''. `occurrence` counts the headings sharing a lineage, the first being 1."""
    heads = [h for h in reading.headings(written(rows)) if h.level > 1]
    total = len(rows) + 1
    out, seen = [("", 1, 0, 1, heads[0].line if heads else total, total)], {}
    for h in heads:
        lineage = " § ".join(squeeze(title) for title in h.lineage)
        seen[lineage] = seen.get(lineage, 0) + 1
        out.append((lineage, seen[lineage], h.level, h.line, h.ends, h.subtree_ends))
    return out


def parse_citation(written):
    """-> (path or None for the same file, lineage, key or None) of a Spec of Record address as written, as the one reading reads
    its form, or None where the text is no Spec of Record address. A whole-file address gives the lineage ''."""
    c = reading.parse_citation(written)
    return None if c is None else (c.file or None, c.path, c.key)


# @canon-spec specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
def markdown_citations(rows, headings):
    """-> [(line, host lineage, form, fenced, written, path, lineage, key)] for each reference a Markdown file holds, a
    code span in a Spec of Record address's form, one broken across lines among them, or an annotation's line in a
    fenced block, and for each `technical-specs` entry of the front matter, a label and no reference. A same-file reference in a fenced `markdown` block names a
    section of the file that block holds, so it is no citer of the file around it and is left out."""
    out, text = [], written(rows)

    def host(line):
        best = ""
        for lineage, _, _, start, _, _ in headings[1:]:
            if start <= line:
                best = lineage
        return best

    # a code span is read outside every fenced block and then within each block's own lines, as the one reading gives
    # them, so a fence's backticks never pair with a code span's, and a span never runs across a fence
    spanned = set()
    for offset, held in reading.spans(text):
        parsed = parse_citation(held)
        if not parsed:
            continue
        line = reading.line_at(text, offset).number
        _, fenced, info = rows[line - 1]
        spanned.add(line)
        if fenced and info == "markdown" and parsed[0] is None:
            continue
        out.append((line, host(line), "citation", int(fenced), squeeze(held), parsed[0], parsed[1], parsed[2]))
    front = False
    for i, (line, fenced, info) in enumerate(rows):
        if info == "front matter":
            if line.strip().startswith("technical-specs:"):
                front = True
            elif front and line.strip().startswith("- "):
                path = line.strip()[2:].strip().strip("'\"")
                out.append((i + 1, "", "label", 0, path, path, "", None))
            elif not line.startswith((" ", "\t")):
                front = False
        elif fenced:
            a = ANNOTATION.match(line)
            parsed = parse_citation(a.group(2)) if a else None
            if parsed and parsed[0]:
                out.append((i + 1, host(i + 1), "annotation", 1, squeeze(a.group(2)), parsed[0], parsed[1], parsed[2]))
            elif not reading.FENCE.match(line.lstrip()):
                # a Spec of Record address written bare in a fenced block, as a brief writes one: where it ends is told only by the
                # headings of the file it names, so the rest of its line is kept and read against them as it is asked for
                found = list(BARE.finditer(line))
                for n, b in enumerate(found):
                    rest = squeeze(line[b.end():found[n + 1].start()] if n + 1 < len(found) else line[b.end():])
                    if rest and line[max(0, b.start() - 1):b.start()] != "`":
                        out.append((i + 1, host(i + 1), "bare", 1, squeeze(b.group(1) + " § " + rest), b.group(1), rest, None))
    return sorted(set(out), key=lambda c: tuple("" if v is None else v for v in c))


def markdown_passages(rows, headings):
    """-> [(lineage, line_start, line_end, text)]: each section's own text in passages the model reads whole, split at
    its blank lines and then at its sentences. A fenced block's lines are left out, a diagram's and an example's among
    them, since they state nothing in prose."""
    out = []
    heading = {ln.number for ln in reading.lines(written(rows)) if ln.kind == reading.HEADING}
    for lineage, _, _, start, own_end, _ in headings:
        block, first = [], None
        for n in range(start, own_end + 1):
            row = rows[n - 1] if n < own_end and n - 1 < len(rows) else ("", False, "")
            live = row[0].strip() and not row[1] and n not in heading
            if live:
                block.append(row[0].strip())
                first = first or n
            elif block:
                text = squeeze(strip_markup(" ".join(block)))
                for piece in split_passage(text):
                    out.append((lineage, first, n - 1, piece))
                block, first = [], None
    return out


def strip_markup(text):
    return re.sub(r"[`*|\\]+", " ", text)


def sentences(text):
    """The sentences eligible for ranking, including a standalone rule."""
    out = [s.strip() for s in re.split(r"(?<=[.?!:;]) ", text)]
    out = [s for s in out if len(s) >= SENTENCE]
    return out


def split_passage(text):
    """-> the passages a text is ranked as, none shorter than SENTENCE: a sentence too short to stand alone joins the one
    after it, however long."""
    if len(text) < SENTENCE:
        return []
    if len(text) <= PASSAGE:
        return [text]
    out, cur = [], ""
    for sentence in re.split(r"(?<=[.?!]) ", text):
        if len(cur) >= SENTENCE and len(cur) + len(sentence) + 1 > PASSAGE:
            out.append(cur)
            cur = ""
        cur = (cur + " " + sentence).strip()
        while len(cur) > PASSAGE:
            out.append(cur[:PASSAGE])
            cur = cur[PASSAGE:]
    return out + ([cur] if len(cur) >= SENTENCE else [])


def item_field(text):
    """-> (indentation, key, value) of a line that is a list item opening with a field, or None. The field's form is
    the one copy the construct module holds."""
    m = constructs.FIELD.match(text)
    return (m.group("indent"), m.group("key"), m.group("value")) if m and m.group("marker") and m.group("value") is not None else None


def bare_field(text):
    """-> (key, value) of a line that is a field standing in no list item, or None."""
    m = constructs.FIELD.match(text)
    return (m.group("key"), m.group("value") or "") if m and not m.group("marker") else None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def section_parts(rows):
    """-> (items, table rows) of a section's lines, [(line, text)], read once for every keyed part asked of it: each
    list item opening with a field, as (its place among the rows, its indentation, the field's key, its value), and
    each row of each table, as (its line, the Table Name standing above it, the table's header, the row's cells, the
    columns of the Reference Key standing above it)."""
    items, tabled, named, key, header = [], [], None, [], None
    for i, (n, text) in enumerate(rows):
        m, f = item_field(text), bare_field(text)
        if m:
            items.append((i, len(m[0]), squeeze(m[1]), squeeze(m[2])))
        if f and f[0] == "Table Name" and f[1]:
            named = squeeze(f[1])
        if not text.strip().startswith("|"):
            if header is not None:
                # a Table Name and a Reference Key open one table
                header, named, key = None, squeeze(f[1]) if f and f[0] == "Table Name" and f[1] else None, []
            if f and f[0] == "Reference Key":
                key = key_columns(f[1])
            continue
        cells = [squeeze(c) for c in constructs._cells(text)]
        if header is None:
            header = cells
            continue
        if set(text.strip()) <= set("|-: "):
            continue
        tabled.append((n, named, header, cells, key))
    return items, tabled


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def key_columns(value):
    """-> the columns a Reference Key field names."""
    return [squeeze(c) for c in re.split(r"[;,]", value) if squeeze(c)]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def find_part(rows, key, parts=None):
    """-> (first line, last line) of the keyed part a key names within a section's lines, [(line, text)]: a record, by
    its identifying fields, or a table's row, by the columns its key names, each value matched exactly as written, or
    None where it names none."""
    pairs = [tuple(squeeze(x) for x in p.split(":", 1)) for p in key.split("; ") if ":" in p]
    if not pairs:
        return None
    if rows and rows[0][1] == "## Test Fixtures":
        span = spec_text.fixture_spans("\n".join(text for _, text in rows)).get(key)
        return tuple(rows[i - 1][0] for i in span) if span else None
    items, tabled = parts or section_parts(rows)
    table = None
    if "." in pairs[0][0]:
        table = pairs[0][0].split(".", 1)[0]
        pairs = [(k.split(".", 1)[-1], v) for k, v in pairs]
    for i, indent, name, value in [] if table else items:
        if (name, value) != pairs[0]:
            continue
        n = end = rows[i][0]
        for n2, t2 in rows[i + 1:]:
            if t2.strip() and len(t2) - len(t2.lstrip()) <= indent:
                break
            if t2.strip():
                end = n2
        item = "\n".join(t for nn, t in rows[i:] if nn <= end)
        if all(re.search(r"\*\*" + re.escape(k) + r":\*\* " + re.escape(v) + r"(?: \\)?\s*$", item, re.M) for k, v in pairs[1:]):
            return n, end
    # a table whose Reference Key names the address's columns before one only holding them
    for n, named, header, cells, _ in sorted(tabled, key=lambda row: row[4] != [k for k, _ in pairs]):
        if table and named != table:
            continue
        names = header if all(k in header for k, _ in pairs) else constructs._keyed(header)
        held = [cells[names.index(k)] if k in names and names.index(k) < len(cells) else None for k, _ in pairs]
        if held == [v for _, v in pairs]:
            return n, n
    return None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
@functools.lru_cache(maxsize=1)
def constructs_keys():
    """-> {construct: {key: its table's index, or None for every table}}, the Reference Key each construct's
    definition declares in the canon beside this script."""
    home = Path(__file__).resolve().parents[3] / record_types.CONSTRUCTS_HOME
    held = record_types.declared_construct_keys(spec_text.read(home))[0] if home.is_file() else {}
    missing = [name for name in constructs.FORMS if name not in held]
    if missing:
        raise MissingRequirements(f"{SKILL}: {record_types.CONSTRUCTS_HOME} declares no Reference Key the search can read for {', '.join(missing)}")
    return held


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def construct_tables(texts, fenced):
    """-> {line of a table's header: (the key its construct declares for it, its column's place) or None} for each
    table of each construct a file's live text declares, None where the table holds no column of a declared key."""
    if not any(text.lstrip().startswith("**Construct:**") for text in texts):
        return {}
    body = "\n".join("" if held else text for text, held in zip(texts, fenced))
    out = {}
    for _, name, _, tables, _ in constructs.declarations(body, spec_text.sections(body)):
        for k, table in enumerate(tables):
            out[table["line"]] = next(((key, table["header"].index(column)) for key, at in (constructs_keys()[name] if name in constructs.FORMS else {}).items()
                                       for column in [key.split(".")[-1]] if at in (None, k) and column in table["header"]), None)
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def markdown_parts(texts, fenced, headings):
    """-> [(lineage, key, first line, last line)] for each keyed part a file's sections hold, as a Spec of Record address of the part
    writes its key: a record, by the field its item opens with, a row of a Basic Table declaring a Reference Key, by
    its key's columns, and a row of a construct's table, by the key its definition declares. A value is written as its
    cell holds it, its backticks with it, and one no Spec of Record address may name is left out. A key standing more than once
    under one path, whether in one section or under two headings sharing the path, names its first part alone."""
    if any(h[0] == "Test Fixtures" for h in headings):
        return [("Test Fixtures", key, first, last)
                for key, (first, last) in spec_text.fixture_spans("\n".join(texts)).items()]
    out, listed, declared = [], set(), construct_tables(texts, fenced)
    for lineage, occurrence, _, start, own_end, subtree_end in headings:
        if not lineage:
            continue
        rows = [(n, texts[n - 1]) for n in range(start, min(subtree_end, len(texts) + 1))]
        parts = section_parts(rows)
        keys, fields, table = [], {}, None
        for n in range(start, min(own_end, len(texts) + 1)):
            text = texts[n - 1]
            if fenced[n - 1]:
                continue
            if not text.strip().startswith("|"):
                table = None
                m, f = item_field(text), bare_field(text)
                if m and not re.search(r"[§;\]]", m[2]):
                    keys.append((n, squeeze(m[1]) + ": " + squeeze(m[2])))
                if f:
                    fields[squeeze(f[0])] = squeeze(f[1])
                elif text.strip() and not m:
                    fields = {}
                continue
            cells = [squeeze(c) for c in constructs._cells(text)]
            if table is None:
                named = fields.get("Table Name")
                columns = key_columns(fields.get("Reference Key", ""))
                key = [((named + "." if named else "") + c, cells.index(c)) for c in columns] if all(c in cells for c in columns) else []
                table = (cells, [declared[n]] if declared.get(n) else [] if n in declared else key)
                fields = {}
                continue
            header, key = table
            if (key and not set(text.strip()) <= set("|-: ") and len(cells) == len(header)
                    and all(cells[at] and not re.search(r"[§;\]]", cells[at]) for _, at in key)):
                keys.append((n, "; ".join(name + ": " + cells[at] for name, at in key)))
        for n, key in keys:
            span = find_part(rows, key, parts)
            if span and span[0] == n and (lineage, key) not in listed:
                listed.add((lineage, key))
                out.append((lineage, key, span[0], span[1]))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Code read by a parser for its language

LANGUAGES = {".py": "python", ".ts": "typescript", ".tsx": "tsx", ".cs": "c_sharp"}
# a language with no units: a file of it is one unit, and no structure is searched in it
NO_UNITS = {".yaml": "YAML", ".yml": "YAML", ".json": "JSON", ".toml": "TOML", ".ini": "INI"}
TREE_SITTER = {
    "typescript": {
        "unit": {"class_declaration": "class", "abstract_class_declaration": "class", "interface_declaration": "interface",
                 "function_declaration": "function", "method_definition": "method", "enum_declaration": "enum",
                 "type_alias_declaration": "type"},
        "call": ("call_expression", "function"), "new": ("new_expression", "constructor"),
        "extends": ("extends_clause", "extends_type_clause"), "implements": ("implements_clause",),
        "names": ("identifier", "type_identifier", "property_identifier"), "skip": ("comment", "string", "template_string"),
    },
    "c_sharp": {
        "unit": {"class_declaration": "class", "interface_declaration": "interface", "struct_declaration": "struct",
                 "record_declaration": "record", "enum_declaration": "enum", "method_declaration": "method",
                 "constructor_declaration": "constructor", "local_function_statement": "function"},
        "call": ("invocation_expression", "function"), "new": ("object_creation_expression", "type"),
        "extends": ("base_list",), "implements": ("base_list",),
        "names": ("identifier",), "skip": ("comment", "string_literal", "verbatim_string_literal", "interpolated_string_expression"),
    },
}
TREE_SITTER["tsx"] = TREE_SITTER["typescript"]
TREE_SITTER["javascript"] = dict(TREE_SITTER["typescript"], extends=("class_heritage",))
TREE_SITTER["go"] = dict(TREE_SITTER["typescript"], new=("composite_literal", "type"), unit={"method_declaration": "method",
    "function_declaration": "function", "type_spec": "type"}, names=("identifier", "field_identifier", "type_identifier"))
TREE_SITTER["python"] = dict(TREE_SITTER["typescript"], unit={"function_definition": "function",
    "class_definition": "class"}, call=("call", "function"))

# A compiled tag query does not establish which structural questions it can answer.
# The catalog controls exercise these three operations together on each named grammar.
TAGGED_CALLS = frozenset((
    "abl actionscript ada agda aiken al amber apex applescript arduino asm awk "
    "ballerina bash basic bass bicep bpftrace brightscript bsl c c3 cairo cfml "
    "chatito chuck circom clarity clojure cmake cobol commonlisp cpp crystal cuda "
    "cue cython d dart earthfile elisp elixir elm elvish enforce erlang faust "
    "fennel fish forth fortran freebasic fsharp func gap gcode gdscript gdshader "
    "gleam glsl gn gnuplot gotmpl gren groovy hack hare haskell haxe hlsl hoon "
    "idris ispc jai janet java jq jsonnet julia kcl koka kotlin koto kusto latex "
    "lean leo less llvm lua luau m68k magik make matlab meson metamath mlir mojo "
    "moonbit motoko move nasm netlinx nickel nim nix nqc nushell objc ocaml odin "
    "opencl openscad pascal perl pest php picat pkl pony postgres postscript "
    "powershell prolog promela puppet purescript ql qmljs r racket razor reason "
    "rego rescript robot roc ruby rust sas scala scheme scss slang slint slisp "
    "smalltalk sml snakemake solidity sourcepawn sql sql_bigquery squirrel stan "
    "starlark sway swift systemtap systemverilog t32 tact tcl teal templ tera tql "
    "twig typst unison uxntal v vala vb vhdl vim vrl wast wat wdl wesl wgsl "
    "wgsl_bevy wolfram x86asm xquery yuck yul zig zsh "
).split())
TAGGED_REFERENCES = frozenset((
    "abnf alloy angular astro avro baml batch bitbake blade caddy capnp cedar "
    "cedarschema concerto corn css cylc cypher dbml devicetree dhall dockerfile dot "
    "dotenv dtd ebnf eiffel elsa facility fga fidl firrtl flatbuffers fluent foam "
    "fsharp_signature fusion ghostty glimmer goctl gpr graphql haml "
    "haskell_persistent hcl hdl heex hocon html htmldjango http hurl hyprlang idl "
    "just kconfig kitty lalrpop ld linkerscript liquid llvm_mir menhir nearley nginx "
    "ninja ocaml_interface ocamllex ohm penrose prisma proto proverif prql pug "
    "qmldir query quint rasi rbs re2c regex rpmspec slim smali smithy snl souffle "
    "sparql spicedb ssh_config styled superhtml svelte sxhkdrc sysml systemrdl "
    "tablegen terraform thrift tlaplus tmux tsql typespec typoscript udev ungrammar "
    "varlink verilog vue werk wit xml xresources yang yara ziggy_schema "
).split())
TAG_LIMIT = "operation coverage unverified for this grammar"
EXTRA_CALLS = {"powershell": ("command", "command_name"), "haskell": ("apply", "function"),
                 "erlang": ("call", "expr"), "starlark": ("call", "function")}


# Only claim a relationship when a syntax node distinguishes it from an ordinary
# call or reference. For example, a Java interface list may contain several types.
JAVA_NEW = "(object_creation_expression type: (type_identifier) @constructs)"
JAVA_BASE = "(superclass (type_identifier) @extends)"
RUBY_NEW = '((call receiver: (constant) @constructs method: (identifier) @method) (#eq? @method "new"))'
RELATION_QUERIES = {
    "java": (JAVA_NEW, JAVA_BASE, "(super_interfaces (type_list (type_identifier) @implements))"),
    "apex": (JAVA_NEW, JAVA_BASE, "(interfaces (type_list (type_identifier) @implements))"),
    "php": ("(object_creation_expression (name) @constructs)", "(base_clause (name) @extends)",
            "(class_interface_clause (name) @implements)"),
    "hack": ("(new_expression (qualified_identifier (identifier) @constructs))",
             "(extends_clause (type_specifier (qualified_identifier (identifier) @extends)))",
             "(implements_clause (type_specifier (qualified_identifier (identifier) @implements)))"),
    "dart": ("(new_expression (type_identifier) @constructs)", JAVA_BASE, "(interfaces (type_identifier) @implements)"),
    "haxe": ("(call_expression constructor: (type_name) @constructs)",
             "(class_declaration super_class_name: (type_name) @extends)",
             "(class_declaration interface_name: (type_name) @implements)"),
    "actionscript": ("(new_expression (identifier) @constructs)", "(class_declaration superclass: (identifier) @extends)",
                     "(class_declaration interfaces: (identifier) @implements)"),
    "cpp": ("(new_expression type: (type_identifier) @constructs)", "(base_class_clause (type_identifier) @extends)"),
    "ruby": (RUBY_NEW, "(superclass (constant) @extends)"),
    "crystal": (RUBY_NEW, "(class_def superclass: (constant) @extends)"),
    "scala": ("(instance_expression (type_identifier) @constructs)", "(extends_clause type: (type_identifier) @extends)"),
    "solidity": ("(new_expression name: (type_name (user_defined_type (identifier) @constructs)))",
                 "(inheritance_specifier ancestor: (user_defined_type (identifier) @extends))"),
    "gdscript": ('((attribute . (identifier) @constructs (attribute_call (identifier) @method)) (#eq? @method "new"))',
                 "(extends_statement (type (identifier) @extends))"),
    "rust": ("(struct_expression name: (type_identifier) @constructs)", "(impl_item trait: (type_identifier) @implements)"),
    "d": ("(new_expression (type (identifier) @constructs))",),
    "vala": ("(new_instance (function_call identifier: (identifier) @constructs))",),
    "kotlin": ("(delegation_specifier (constructor_invocation (user_type (type_identifier) @extends)))",),
}
RELATIONS = {lang: {op for op in ("constructs", "extends", "implements")
                    if any("@" + op in pattern for pattern in patterns)}
             for lang, patterns in RELATION_QUERIES.items()}


def operation_gap(language, operation, note):
    if note == TAG_LIMIT and language in TAGGED_REFERENCES and operation in ("defines", "references"):
        return ""
    if note == TAG_LIMIT and operation in RELATIONS.get(language, ()):
        return ""
    if note == TAG_LIMIT and language in TAGGED_CALLS and operation in ("defines", "calls", "references"):
        return ""
    return note


def comment_annotations(lines):
    """-> [(line, written, path, lineage, key)] for each plain comment line holding a spec annotation."""
    out = []
    for i, line in enumerate(lines, 1):
        m = ANNOTATION.match(line)
        parsed = parse_citation(m.group(2)) if m else None
        if parsed and parsed[0]:
            out.append((i, squeeze(m.group(2)), parsed[0], parsed[1], parsed[2]))
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
def unit_covered(units, comments, lines, line):
    """-> the name of the unit an annotation on `line` covers: the function, method or class starting under it, comments,
    blank lines and the unit's own decorators passed over; or else the narrowest one it stands in; or else the file's own
    unit, where nothing but comments stands above it. Any other covers the statement under it, named by the constant the
    statement gives or stands in, and '' where there is none."""
    def passed(n):
        return n in (comments or ()) or not lines[n - 1].strip() or bool(ANNOTATION.match(lines[n - 1]))

    under = next((n for n in range(line + 1, len(lines) + 1) if not passed(n)), len(lines) + 1)
    definitions = [u for u in units if u[1] not in ("module", "file", "constant")]
    marks = under
    if under <= len(lines) and lines[under - 1].lstrip()[:1] in ("@", "["):
        while marks < len(lines) and lines[marks - 1].strip() and all(u[2] != marks for u in definitions):
            marks += 1
    held = ([u for u in definitions if u[2] in (under, marks)] or [u for u in definitions if u[2] <= line <= u[3]]
            or (units[:1] if all(map(passed, range(1, line))) else [])
            or [u for u in units if u[1] == "constant" and u[2] <= under <= u[3]])
    return min(held, key=lambda u: u[3] - u[2])[0] if held else ""


def read_python(text, stem):
    """-> (units, structures, note): [(name, kind, line_start, line_end)] and [(structure, name, unit, line)]."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError) as e:
        return [(stem, "file", 1, text.count("\n") + 1)], [], f"its parser could not read it: {e}"
    units, structures = [(stem, "module", 1, text.count("\n") + 1)], []

    def walk(node, unit, in_class):
        for child in ast.iter_child_nodes(node):
            here, inner = unit, in_class
            if isinstance(child, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                kind = "class" if isinstance(child, ast.ClassDef) else ("method" if in_class else "function")
                name = (unit + "." if unit != stem else "") + child.name
                first = min([child.lineno] + [d.lineno for d in child.decorator_list])
                units.append((name, kind, first, child.end_lineno))
                structures.append(("defines", child.name, name, child.lineno))
                if isinstance(child, ast.ClassDef):
                    for base in child.bases:
                        target = base.id if isinstance(base, ast.Name) else getattr(base, "attr", None)
                        if target:
                            structures.append(("extends", target, name, child.lineno))
                here, inner = name, isinstance(child, ast.ClassDef)
            elif isinstance(child, ast.Call):
                f = child.func
                target = f.id if isinstance(f, ast.Name) else getattr(f, "attr", None)
                if target:
                    structures.append(("calls", target, unit, child.lineno))
            elif isinstance(child, ast.Name):
                structures.append(("references", child.id, unit, child.lineno))
            elif isinstance(child, ast.Attribute):
                structures.append(("references", child.attr, unit, child.lineno))
            elif isinstance(child, ast.Assign) and unit == stem:
                for t in child.targets:
                    if isinstance(t, ast.Name):
                        units.append((t.id, "constant", child.lineno, child.end_lineno))
                        structures.append(("defines", t.id, t.id, child.lineno))
            walk(child, here, inner)

    walk(tree, stem, False)
    return units, sorted(set(structures)), ""


def python_comment_lines(text):
    """-> the set of lines holding only a comment, read by Python's own tokenizer, so a string is never one."""
    out = set()
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT and not tok.line[:tok.start[1]].strip():
                out.add(tok.start[0])
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None
    return out


_PARSERS = {}


def tree_sitter_parser(language):
    from tree_sitter import Parser
    name = languages.canonical(language)
    if name not in _PARSERS:
        _PARSERS[name] = Parser(languages.pack().language_cache_only(name))
    return _PARSERS[name]


# Some grammars describe applications as lists, commands or clauses, without a call tag.
CALL_QUERIES = {
    "caddy": '(directive_reverse_proxy (network_address_optional_port) @name) @reference.host',
    "nginx": '((attribute (keyword) @key (value) (value) @name @reference.variable) '
             '(#eq? @key "set") (#match? @name "^[$]"))',
    "hyprlang": '((declaration value: (string_literal) @name) @reference.variable (#match? @name "^ *[$]"))',
    "bass": '((list . (symbol) @name) @reference.call (#not-any-of? @name "def" "defn" "defop"))',
    "hoon": '(gateCall . (name) @name) @reference.call',
    "ocamllex": '(named_regexp regexp: (regexp_name) @name @reference.regexp)',
    "razor": '(invocation_expression function: (identifier) @name) @reference.call',
    "slisp": '(apply_stmt . (symbol) @name) @reference.call',
    "xresources": '(define_directive value: (expansion) @name @reference.macro)',
    "basic": '(gosub_statement target: (line_number) @name) @reference.call',
    "bitbake": '(variable_expansion (identifier) @name) @reference.variable',
    "koka": '(opexpr (atom (name) @name) call: (arguments)) @reference.call',
    "menhir": '(producer (actual (symbol) @name)) @reference.rule',
    "nickel": '(applicative t1: (applicative) @name) @reference.call',
    "promela": '(expr "run" (aname (uname) @name)) @reference.call',
    "proverif": '(process_final_item (ident) @name) @reference.process',
    "unison": '(block_term . (regular_identifier) @name (regular_identifier)) @reference.call',
    "verilog": '(checker_instantiation (checker_identifier (simple_identifier) @name)) @reference.module',
    "latex": '(generic_command command: (command_name) @name) @reference.call',
    "scss": '(include_statement (identifier) @name) @reference.call',
    "typst": '(let value: (call item: (ident) @name)) @reference.call',
    "clojure": '((list_lit . (sym_lit) @name) @reference.call (#not-any-of? @name "def" "defn" "fn" "let"))',
    "elvish": '(command head: (identifier) @name) @reference.call',
    "fennel": '(list . (symbol) @name) @reference.call',
    "fish": '(command name: (word) @name) @reference.call',
    "fsharp": '(application_expression . (long_identifier_or_op) @name) @reference.call',
    "janet": '(tuple . (symbol) @name) @reference.call',
    "jq": '(query function: (funcname) @name) @reference.call',
    "lean": '(app fn: (identifier) @name) @reference.call',
    "nushell": '(command head: (cmd_identifier) @name) @reference.call',
    "picat": '(predicate_rule goal: (atom) @name) @reference.call',
    "prolog": '(infix_operator right: (atomic (atom) @name)) @reference.call',
    "purescript": '(exp_apply . (exp_name) @name) @reference.call',
    "racket": '((list . (symbol) @name) @reference.call (#not-any-of? @name "define" "let" "lambda" "quote"))',
    "reason": '(call_expression function: (value_identifier) @name) @reference.call',
    "rescript": '(call_expression function: (value_identifier) @name) @reference.call',
    "scheme": '((list . (symbol) @name) @reference.call (#not-any-of? @name "define" "let" "lambda" "quote"))',
    "sml": '(app_exp . (vid_exp) @name) @reference.call',
    "stan": '(function_statement name: (identifier) @name) @reference.call',
    "vhdl": '(procedure_call_statement procedure: (simple_name) @name) @reference.call',
    "xquery": '(function_call local: (identifier) @name) @reference.call',
    "zsh": '(command name: (command_name) @name) @reference.call',
}

# The provider may tag only the header, leaving calls outside their enclosing unit.
UNIT_QUERIES = {
    "glimmer": '(block_statement (block_statement_start (block_params (identifier) @name))) @definition.variable '
               '(path_expression (identifier) @name) @reference.variable',
    "kitty": '(keyboard_shortcut sequence: (key_sequence) @name) @definition.binding '
             '(launch command: (string) @name) @reference.command',
    "ghostty": '(keybind trigger: (keybind_trigger) @name) @definition.binding '
               '(keybind_action action_name: (action_name) @name) @reference.command',
    "tmux": '(environment_assignment name: (variable_name) @name) @definition.variable '
            '((environment_assignment value: (value) @name @reference.variable) (#match? @name "^[$]"))',
    "sparql": '(select_clause bound_variable: (var) @name) @definition.variable '
              '(select_clause . (var) @name @reference.variable)',
    "query": '(program (named_node (capture name: (identifier) @name))) @definition.capture '
             '(parameters (capture name: (identifier) @name)) @reference.capture',
    "regex": '(pattern (term (named_capturing_group (group_name) @name))) @definition.group '
             '(backreference_escape (group_name) @name) @reference.group',
    "alloy": '(attribute name: (identifier) @name) @definition.variable (expression (identifier) @name) @reference.variable',
    "tsql": '(expression_elem (as_column_alias (column_alias (id_) @name))) @definition.column '
            '(full_column_name (id_) @name) @reference.column',
    "foam": '(key_value keyword: (identifier) @name) @definition.variable (macro (identifier) @name) @reference.variable',
    "hocon": '(pair (path) @name) @definition.variable (substitution (path) @name) @reference.variable',
    "hurl": '(variable_definition (variable_name) @name) @definition.variable (expr (variable_name) @name) @reference.variable',
    "llvm_mir": '(basic_block (label (identifier) @name)) @definition.label (bb_ref) @name @reference.label',
    "qmldir": '((module_definition (command (keyword) @key (unit) @name)) @definition.module (#eq? @key "module")) '
              '((command (keyword) @key (unit) @name) @reference.module (#any-of? @key "depends" "import"))',
    "slim": '(element (attr_shortcuts (attr_shortcut_id (css_identifier) @name))) @definition.element '
            '(attr_shortcut_class (css_identifier) @name) @reference.class',
    "haml": '(tag (id) @name) @definition.element (class (class_name) @name) @reference.class',
    "ssh_config": '(host_declaration argument: (pattern) @name) @definition.host (parameter argument: (string) @name) @reference.host',
    "sxhkdrc": '(binding (hotkey) @name) @definition.binding (command) @name @reference.command',
    "corn": '(pair (path) @name) @definition.variable (input) @name @reference.variable',
    "cypher": '(node_pattern (variable) @name) @definition.variable (node_label (label_name) @name) @reference.label',
    "rasi": '(rule_set (selectors (id_selector widget: (identifier) @name))) @definition.class '
            '(reference_value name: (identifier) @name) @reference.variable',
    "tql": '(assignment left: (selector (field_selector (identifier) @name))) @definition.variable '
           '(call_expression (entity (identifier) @name)) @reference.call',
    "werk": '(let . (identifier) @name) @definition.variable (interpolation (exp (identifier) @name)) @reference.variable',
    "xml": '(elementdecl . (Name) @name) @definition.element (children (Name) @name) @reference.element',
    "agda": '(function (lhs . (_) @name)) @definition.function '
            '(rhs (expr . (_) @name (_))) @reference.call',
    "cylc": '(graph_string_content . (graph_task name: (task_name) @name)) @definition.task '
            '(graph_string_content (graph_arrow) . (graph_task name: (task_name) @name) @reference.task)',
    "baml": '(class_declaration name: (identifier) @name) @definition.class '
            '(type_path (identifier) @name) @reference.type',
    "gcode": '(o_word (number) @name) @definition.label '
             '((line (word (m_word (number) @cmd)) (word (parameter_word (parameter_identifier) @p (number) @name))) '
             '@reference.call (#eq? @cmd "98") (#eq? @p "P"))',
    "gotmpl": '(define_action name: (interpreted_string_literal) @name) @definition.template '
              '(template_action name: (interpreted_string_literal) @name) @reference.call',
    "htmldjango": '(paired_statement (tag_name) . (variable (variable_name) @name)) @definition.block '
                  '(paired_statement (variable) (variable (variable_name) @name @reference.variable))',
    "liquid": '(assignment_statement variable_name: (identifier) @name) @definition.variable '
              '(assignment_statement value: (identifier) @name @reference.variable)',
    "smali": '(class_definition (class_directive (class_identifier (identifier) @name))) @definition.class '
             '(super_directive (class_identifier (identifier) @name)) @reference.class',
    "souffle": '(monotonic_rule head: (atom relation: (qualified_name) @name)) @definition.rule '
               '(conjunction (atom relation: (qualified_name) @name)) @reference.rule',
    "typoscript": '(copy_line (identifier) @name) @definition.variable (copy_identifier) @name @reference.variable',
    "uxntal": '(subroutine (label (identifier) @name)) @definition.function '
              '(subroutine (identifier) @name @reference.call)',
    "vrl": '(assignment left: (assign_target (ident) @name)) @definition.variable '
           '(function_call function_name: (ident) @name) @reference.call',
    "abnf": '(rule . (rulename) @name) @definition.rule (element (rulename) @name) @reference.rule',
    "gpr": '(project_declaration name: (name) @name) @definition.project '
           '(project_declaration (string_literal) @name @reference.project)',
    "pug": '(mixin_definition (mixin_name) @name) @definition.function (tag (tag_name) @name) @reference.tag',
    "html": '((element (start_tag (attribute (attribute_name) @key (quoted_attribute_value (attribute_value) @name)))) '
            '@definition.element (#eq? @key "id")) '
            '((attribute (attribute_name) @key (quoted_attribute_value (attribute_value) @name)) '
            '@reference.class (#eq? @key "class"))',
    "css": '(rule_set (selectors (class_selector (class_name (identifier) @name)))) @definition.class '
           '((call_expression (function_name) @fn (arguments (plain_value) @name)) @reference.variable (#eq? @fn "var"))',
    "graphql": '(operation_definition (name) @name) @definition.function (field (name) @name) @reference.field',
    "dockerfile": '(from_instruction as: (image_alias) @name) @definition.stage '
                  '(image_spec name: (image_name) @name) @reference.image',
    "dot": '(source_file id: (id (identifier) @name)) @definition.graph '
           '(node_id (id (identifier) @name)) @reference.node',
    "linkerscript": '(assignment . (symbol) @name) @definition.variable '
                    '(assignment (symbol) (symbol) @name @reference.variable)',
    "tlaplus": '(operator_definition name: (identifier) @name) @definition.operator '
               '(identifier_ref) @name @reference.variable',
    "bpftrace": '(action_block (probes_list (probe function: (wildcard_identifier) @name))) @definition.function '
                '(call_expression function: (identifier) @name) @reference.call',
    "m68k": '(label name: (symbol) @name) @definition.label '
            '((instruction mnemonic: (instruction_mnemonic) @op operands: (operand_list (symbol) @name)) '
            '@reference.call (#match? @op "(?i)^(jsr|bsr)$"))',
    "nasm": '(source_line (label name: (word) @name)) @definition.label '
            '((actual_instruction instruction: (word) @op operands: (operands (operand (word) @name))) '
            '@reference.call (#match? @op "(?i)^call$"))',
    "x86asm": '(label (label_name (identifier) @name)) @definition.label '
              '((ins (mnemonic) @op (operand_args (operand (operand_ident) @name))) '
              '@reference.call (#match? @op "(?i)^callq?$"))',
    "gnuplot": '(def_func . (function name: (identifier) @name)) @definition.function '
               '(def_func (function) (function name: (identifier) @name) @reference.call)',
    "stan": '(function_definition (function_declarator name: (identifier) @name)) @definition.function',
    "cobol": '(program_definition (identification_division (program_name) @name)) @definition.module '
             '(call_statement x: (string) @name) @reference.call',
    "commonlisp": '(defun (defun_header function_name: (sym_lit) @name)) @definition.function '
                  '(list_lit . (sym_lit) @name) @reference.call',
    "r": '(binary_operator lhs: (identifier) @name rhs: (function_definition)) @definition.function '
         '(call function: (identifier) @name) @reference.call',
    "vim": '(function_definition (function_declaration name: (identifier) @name)) @definition.function '
           '(call_expression function: (identifier) @name) @reference.call',
    "fortran": '(subroutine (subroutine_statement name: (name) @name)) @definition.function '
               '(subroutine_call subroutine: (identifier) @name) @reference.call '
               '(function (function_statement name: (name) @name)) @definition.function '
               '(call_expression . (identifier) @name) @reference.call',
    "idris": '(function (lhs (funvar subject: (loname) @name))) @definition.function '
             '(rhs . (exp_name) @name (exp_name)) @reference.call',
    "forth": '(word_definition . (start_definition) . (word) @name) @definition.function '
             '(word_definition (word) (word) @name) @reference.call',
}


SIBLING_BODIES = {
    ("dart", "function_signature"): "function_body",
    ("dart", "method_signature"): "function_body",
    ("postscript", "literal"): "procedure",
    ("gn", "primary_expression"): "primary_expression",
    ("yul", "statement"): "statement",
}
LABEL_LANGUAGES = {"asm", "nasm", "m68k", "t32", "gcode", "batch"}
# the languages whose grammar puts a unit's body beside its header, not beneath it
SIBLING_LANGUAGES = {language for language, _ in SIBLING_BODIES}
TEMPLATES = ("template_string", "template_substitution")
QUOTED = ("interpreted_string_literal", "string", "string_literal")
# what one language's grammar has the walk of read_tree_sitter read otherwise than it reads every other's:
#   substitutes    a string's node and the node of the code within it, which alone is read
#   owner          a node owning the units beneath it, and the field naming what owns them
#   reads          the node types read though every other grammar's walk passes over them
#   unnamed        the node types whose `name` field names nothing
#   tagged_alone   whether a declaration is read by its tag alone, never by its node's type
#   receiver       the field holding what a method belongs to
#   quoted         the node types whose text is a name in quotes
#   named_above    a node, and the parent whose own tag already gives its name
#   bases          a class's node and the field holding what it extends
#   body_holds     the node a body beside its header opens with, no other being a body
DIFFERENCES = {
    "javascript": {"substitutes": TEMPLATES}, "typescript": {"substitutes": TEMPLATES}, "tsx": {"substitutes": TEMPLATES},
    "rust": {"owner": ("impl_item", "type")},
    "bitbake": {"reads": ("string",)}, "werk": {"reads": ("string",)},
    "r": {"unnamed": ("function_definition",)},  # its `name` field holds the keyword `function`, the binding naming it
    "gnuplot": {"tagged_alone": True},
    "go": {"receiver": "receiver"},
    "cobol": {"quoted": QUOTED}, "gotmpl": {"quoted": QUOTED}, "gpr": {"quoted": QUOTED},
    "dart": {"named_above": ("function_signature", "method_signature")},
    "python": {"bases": ("class_definition", "superclasses")},
    "gn": {"body_holds": "block"}, "yul": {"body_holds": "block"},
}


@functools.lru_cache(maxsize=256)
def compiled_queries(language, grammar):
    """Share compiled patterns across files. Each traversal gets its own cursor."""
    from tree_sitter import Query
    from tree_sitter_language_pack import get_tags_query
    query = UNIT_QUERIES.get(language) or get_tags_query(languages.canonical(language))
    if language in ("angular", "astro", "blade", "heex", "superhtml", "svelte", "vue"):
        elements = UNIT_QUERIES["html"].replace("(element ", "(tag ") if language == "heex" else UNIT_QUERIES["html"]
        query = (query or "") + "\n" + elements
    elif language == "styled":
        query = UNIT_QUERIES["css"]
    if language in CALL_QUERIES:
        query = (query or "") + "\n" + CALL_QUERIES[language]
    relations = RELATION_QUERIES.get(language)
    return (Query(grammar, query) if query else None,
            Query(grammar, "\n".join(relations)) if relations else None)


def tag_roles(language, tree):
    """Index captures by node, keeping a role's own name separate from names in its body."""
    from tree_sitter import QueryCursor
    query, relations = compiled_queries(language, tree_sitter_parser(language).language)
    if query is None:
        return {}, "no bundled tag query"
    roles = {}
    for _, match in QueryCursor(query).matches(tree.root_node):
        for key, nodes in match.items():
            if not key.startswith(("definition.", "reference.")):
                continue
            for node in nodes:
                for name in match.get("name", ()):
                    if node.start_byte <= name.start_byte and name.end_byte <= node.end_byte:
                        roles.setdefault(node.id, []).append((key, name))
    if relations is not None:
        for role, nodes in QueryCursor(relations).captures(tree.root_node).items():
            if role in RELATIONS[language]:
                for name in nodes:
                    roles.setdefault(name.id, []).append((role, name))
    # Some queries match both a function signature and a call at the same identifier.
    # Compare source spans so recursive calls elsewhere in the body survive.
    definitions = {(name.start_byte, name.end_byte) for entries in roles.values()
                   for role, name in entries if role.startswith("definition.")}
    for key, entries in roles.items():
        if language == "batch" and any(role == "reference.label" for role, _ in entries):
            entries = [(role, name) for role, name in entries if role != "definition.label"]
        roles[key] = [(role, name) for role, name in sorted(entries, key=lambda entry: entry[0])
                      if role != "reference.call" or (name.start_byte, name.end_byte) not in definitions]
    return roles, ""


def read_units(text, stem, language):
    return indexed_units(text, stem, language)[0]


def indexed_units(text, stem, language):
    """Return the reading and whether reusing it depends on an external parser."""
    if language == "python":
        units, structures, note = read_python(text, stem)
        if not note:
            return (units, structures, "", python_comment_lines(text)), False
    try:
        parsed = read_tree_sitter(text, stem, language)
        if language == "python" and parsed[2]:
            return (parsed[0], parsed[1], f"Python syntax version gap: {note}. {parsed[2]}", parsed[3]), True
        return parsed, True
    except Exception as error:
        why = "syntax version unsupported by native Python, " if language == "python" else ""
        return ([(stem, "file", 1, text.count("\n") + 1)], [],
                why + f"{language} parser unavailable: {squeeze(str(error))}", None), True


def read_tree_sitter(text, stem, language):
    """-> (units, structures, note, comment lines) for a file in a language tree-sitter parses."""
    if language == "csharp":
        language = "c_sharp"
    spec, differs = TREE_SITTER.get(language, TREE_SITTER["typescript"]), DIFFERENCES.get(language, {})
    source = text.encode("utf-8")
    tree = tree_sitter_parser(language).parse(source)
    roles, gap = {}, ""
    if language not in TREE_SITTER:
        try:
            roles, gap = tag_roles(language, tree)
        except Exception as error:
            gap = "tag query failed: " + squeeze(str(error))
        gap = gap or TAG_LIMIT
    units, structures, comments = [(stem, "module", 1, text.count("\n") + 1)], [], set()

    def word(node):
        return source[node.start_byte:node.end_byte].decode("utf-8", "replace").strip()

    def last_name(node):
        """-> the name a callee or a type is written with: its last identifier."""
        if node is None:
            return None
        if node.type in spec["names"]:
            return word(node)
        found = None
        for child in node.children:
            if child.type in spec["skip"] or child.type in ("arguments", "argument_list", "type_arguments", "type_argument_list"):
                continue
            found = last_name(child) or found
        return found

    def walk(node, unit):
        here = unit
        owner, named_by = differs.get("owner", (None, None))
        if node.type == owner:
            here = last_name(node.child_by_field_name(named_by)) or unit
        if node.type == "comment" or node.type.endswith("_comment"):
            for n in range(node.start_point[0] + 1, node.end_point[0] + 2):
                comments.add(n)
            return
        string, code_within = differs.get("substitutes", (None, None))
        if node.type == string:
            for part in node.named_children:
                if part.type == code_within:
                    walk(part, here)
            return
        if node.type in spec["skip"] and node.type not in differs.get("reads", ()):
            return
        declared = spec["unit"].get(node.type)
        if node.type == "variable_declarator":
            value = node.child_by_field_name("value")
            if value and value.type in ("arrow_function", "function_expression", "generator_function"):
                declared = "function"
        name_node = None if node.type in differs.get("unnamed", ()) else node.child_by_field_name("name")
        if not declared and not differs.get("tagged_alone") and node.type in (
                "function_definition", "function_item", "method_declaration", "function_declaration",
                "class_definition", "struct_item", "function"):
            declared = {"class_definition": "class", "method_declaration": "method"}.get(node.type, "function")
        if declared and name_node is not None:
            receiver = node.child_by_field_name(differs["receiver"]) if "receiver" in differs else None
            owner = last_name(receiver) if receiver else unit if unit != stem else None
            here = (owner + "." if owner else "") + word(name_node)
            units.append((here, declared, node.start_point[0] + 1, node.end_point[0] + 1))
            structures.append(("defines", word(name_node), here, name_node.start_point[0] + 1))
        entries = roles.get(node.id, ())
        for role, tag in entries:
            symbol, line = word(tag), tag.start_point[0] + 1
            if tag.type in differs.get("quoted", ()):
                symbol = symbol.strip("\"'")
            if role in RELATIONS.get(language, ()):
                structures.append((role, symbol, here, line))
            elif node.parent is not None and (node.type, node.parent.type) == differs.get("named_above"):
                continue
            elif role.startswith("definition.") and here == unit:
                here = (unit + "." if unit != stem else "") + symbol
                units.append((here, role.split(".")[1], node.start_point[0] + 1, node.end_point[0] + 1))
                structures.append(("defines", symbol, here, line))
            elif role.startswith("reference."):
                structures.append(("references", symbol, here, line))
                if role == "reference.call":
                    structures.append(("calls", symbol, here, line))
        extending, field_of_bases = differs.get("bases", (None, None))
        if node.type == extending:
            bases = node.child_by_field_name(field_of_bases)
            for base in bases.named_children if bases else ():
                if base.type != "keyword_argument" and (target := last_name(base)):
                    structures.append(("extends", target, here, base.start_point[0] + 1))
        call_kind, field = EXTRA_CALLS.get(language, spec["call"])
        if node.type == call_kind:
            callee = node.child_by_field_name(field)
            target = word(callee) if language in EXTRA_CALLS and callee else last_name(callee)
            if target:
                structures.append(("calls", target, unit, node.start_point[0] + 1))
                if language in EXTRA_CALLS:
                    structures.append(("references", target, unit, callee.start_point[0] + 1))
        if node.type == spec["new"][0]:
            target = last_name(node.child_by_field_name(spec["new"][1]))
            if target:
                structures.append(("constructs", target, unit, node.start_point[0] + 1))
        for structure in ("extends", "implements"):
            if node.type in spec[structure]:
                for child in node.named_children:
                    target = last_name(child)
                    if target:
                        structures.append((structure, target, unit, node.start_point[0] + 1))
        if node.type in spec["names"]:
            structures.append(("references", word(node), unit, node.start_point[0] + 1))
        # Where a body stands beside its header, keep ownership local to this
        # sibling list and close it at the next label or the end of the paired body.
        if language not in LABEL_LANGUAGES and language not in SIBLING_LANGUAGES:
            for child in node.children:
                walk(child, here)
            return
        sibling_owner, body, label = None, None, None
        for child in node.children:
            if language in LABEL_LANGUAGES and any(
                    role == "definition.label" for role, _ in roles.get(child.id, ())):
                sibling_owner, label = None, None
            start = len(units)
            walk(child, sibling_owner if sibling_owner and (not body or child.type == body) else here)
            if label is not None and child.is_named and not child.type.endswith("comment"):
                units[label] = (*units[label][:3], child.end_point[0] + 1)
            if child.type == body:
                sibling_owner, body = None, None
            if len(units) > start:
                if language in LABEL_LANGUAGES and units[start][1] == "label":
                    sibling_owner = units[start][0]
                    label = start
                elif (language, child.type) in SIBLING_BODIES:
                    body = SIBLING_BODIES[language, child.type]
                    following = child.next_named_sibling
                    if following and following.type == body and ("body_holds" not in differs or
                            following.named_children and following.named_children[0].type == differs["body_holds"]):
                        sibling_owner = units[start][0]
                        units[start] = (*units[start][:3], following.end_point[0] + 1)

    walk(tree.root_node, stem)
    note = "its parser met text it could not read, and what it read is listed" if tree.root_node.has_error else gap
    return units, sorted(set(structures)), note, comments


# ---------------------------------------------------------------------------------------------------------------------
# Terms

def normalize(text):
    """-> text with an identifier split into its words, at a change of case and between a letter and a digit, so
    `append_entry`, `--append-entry` and `AppendEntry` are each found by `append entry`. The index's tokenizer splits at
    every other character that is no letter or digit, and reduces each word to its stem."""
    text = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", text)
    return re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", text)


def phrase(text):
    """-> the index's query for a phrase: its words in order, or None where it holds no word."""
    words = re.findall(r"[^\W_]+", normalize(text))
    return '"' + " ".join(words) + '"' if words else None


def is_question(asked):
    """Whether what a search by meaning was asked is a passage closing on a question: its last character, past any
    closing quotation mark or bracket, a question mark. A Spec of Record address is never one, nor a passage holding a question
    within it and closing on a statement."""
    parsed = parse_citation(asked)
    return not (parsed and parsed[0]) and asked.rstrip().rstrip("\"'”’)]»").endswith(("?", "？"))


# ---------------------------------------------------------------------------------------------------------------------
# Where prose stands, the one place a phrase's words may stand apart
#
# The search defines neither prose nor a sentence. In Markdown, where a line stands is the one reading's, and CommonMark
# joins a paragraph's lines, GitHub Flavored Markdown parting a table's cells. Code is read by its language's grammar,
# Python's own tokenizer and parser or tree-sitter's. Within each run of prose, a sentence is bounded as Unicode
# Standard Annex #29, Unicode Text Segmentation, bounds it.

# the languages a fenced block may name to hold Markdown, read as Markdown
MARKDOWN_FENCES = ("markdown", "md")
# the names a fenced block may give a language the search parses, each with the language its code is read as
CODE_FENCES = {"python": "python", "py": "python", "typescript": "typescript", "ts": "typescript", "tsx": "tsx",
               "csharp": "c_sharp", "cs": "c_sharp", "c#": "c_sharp"}


def stems(text):
    """-> the stems of a text's words in their order, each reduced by the tokenizer the index reduces its words by, so
    a phrase's words are matched against a sentence as the index matches them."""
    db = getattr(stems.held, "db", None)  # one to a thread: the serving process searches in more than one
    if db is None:
        db = stems.held.db = sqlite3.connect(":memory:")
        db.execute("create virtual table said using fts5(x, tokenize='porter unicode61')")
        db.execute("create virtual table said_terms using fts5vocab(said, instance)")
    db.execute("delete from said")
    db.execute("insert into said(rowid, x) values (1, ?)", (normalize(text),))
    return [term for (term,) in db.execute("select term from said_terms order by offset")]


stems.held = threading.local()


def together_in(got, wanted):
    """Whether the stems wanted stand together, in their order, among the stems got."""
    return any(got[i:i + len(wanted)] == wanted for i in range(len(got) - len(wanted) + 1))


def words_apart(sentence, groups):
    """Whether a sentence holds the groups of stems wanted in their order, each group's stems together, with other
    words between the groups, and holds them nowhere together."""
    got, at = stems(sentence), 0
    for group in groups:
        at = next((i + len(group) for i in range(at, len(got) - len(group) + 1) if got[i:i + len(group)] == group), None)
        if at is None:
            return False
    return not together_in(got, [s for g in groups for s in g])


def prose_sentences(text, kind, language, selected=None, unread=None):
    """-> [(first line, last line, sentence)] of each sentence of prose a file holds, its lines counted from 1: in
    Markdown, the prose `markdown_prose` reads; in code, the prose of its comments and docstrings; in any other file,
    none. `selected`, where given, holds the languages whose grammars the project selected. Why any code's comments could
    not be read is appended to `unread`, where a list is given."""
    if kind == "markdown":
        runs = markdown_prose(text, selected=selected, unread=unread)
    elif kind == "code":
        runs = code_prose(text, language, unread)
    else:
        runs = []
    return [s for run in runs for s in run_sentences(run)]


def code_prose(text, language, unread=None):
    """-> [run] of the prose of code in a language the search parses, as its grammar reads its comments and
    docstrings, or none for any other language."""
    if language == "python":
        return python_prose(text)
    if language in TREE_SITTER:
        return tree_sitter_prose(text, language, unread)
    return []


# what holds no prose in a Markdown text, by where the one reading says its lines stand; a fenced block is read as what
# it holds
NO_PROSE = (reading.FENCED, reading.FRONT_MATTER, reading.HEADING, reading.INDENTED, reading.THEMATIC_BREAK)
# a line only CommonMark's own parser tells the meaning of: one that may open HTML
MAY_OPEN_HTML = re.compile(r"(?m)^\s*<")


def markdown_prose(text, offset=0, selected=None, unread=None):
    """-> [run], each run a list of (line, its text), of the prose a Markdown text holds, in the order it stands: a
    paragraph, its lines one run, a list's item among them; a field's value in a record form, which the hard line break
    ending it bounds; and a table's cell. A fenced block naming Markdown is read as Markdown. One naming a language the
    search parses gives the prose of that language's code, or, where `selected` leaves the language out, its opening
    `//` comments alone, `unread` saying so where the block may hold others. HTML holds no prose. `offset` is the number
    of lines standing above the text in its file."""
    from markdown_it import MarkdownIt
    read, underlined = reading.lines(text), reading.underlined_headings(text)
    held = ["" if ln.kind in NO_PROSE or ln.number in underlined else ln.text for ln in read]
    html = set()  # the 0-based lines HTML holds, a fence among them the HTML's own text
    if MAY_OPEN_HTML.search(text):
        body = "\n".join("" if ln.kind == reading.FRONT_MATTER else ln.text for ln in read)
        for tok in MarkdownIt("commonmark").enable("table").parse(body):
            if tok.map and tok.type == "html_block":
                html.update(range(*tok.map))
                held[tok.map[0]:tok.map[1]] = [""] * len(range(*tok.map))
    prose, runs = "\n".join(held), []
    for tok in MarkdownIt("commonmark").enable("table").parse(prose):
        if tok.type == "inline" and tok.map:
            runs += inline_runs(tok.content, offset + tok.map[0] + 1)
    for block in reading.blocks(text):
        if block.opens - 1 in html:
            continue
        named, above = block.word.lower(), offset + block.opens
        if named in MARKDOWN_FENCES:
            runs += markdown_prose(block.content, above, selected, unread)
        elif named in CODE_FENCES:
            language = CODE_FENCES[named]
            name = languages.canonical(language)
            if selected is None or language == "python" or name in selected:
                found = code_prose(block.content, language, unread)
            else:
                found = opening_comments(block.held)
                rest = block.held[found[-1][0][0] if found else 0:]
                if unread is not None and any(re.search(r"//|/\*", line) for line in rest):
                    unread.append(f"The project does not select {name}, so only the comments opening a block of it were read. "
                                  f"Run setup-spec-of-record.py --add-language {name}")
            runs += [[(line + above, said) for line, said in run] for run in found]
    return sorted(runs, key=lambda run: run[0][0])


def opening_comments(lines):
    """-> [run] of the `//` comments code opens with, each line a run: read with no grammar, since no string can hold
    them."""
    runs = []
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped and not stripped.startswith("//"):
            break
        if stripped:
            runs.append([(i, stripped.lstrip("/").strip())])
    return runs


def inline_runs(content, first):
    """-> [run] of an inline block's text whose first line is the file's line `first`: its lines joined into one run,
    as CommonMark joins a paragraph's, each hard line break, a backslash or two spaces ending a line, ending a run."""
    runs, run = [], []
    for k, line in enumerate(content.split("\n")):
        hard = line.endswith("\\") or line.endswith("  ")
        run.append((first + k, line[:-1] if line.endswith("\\") else line))
        if hard:
            runs.append(run)
            run = []
    return runs + ([run] if run else [])


def python_prose(text):
    """-> [run] of the prose of Python code, as its own tokenizer and parser read it: each comment standing alone on
    its line joined with the comments on the lines below it into one run, an empty comment ending a run; a comment
    after code a run of its own; and each docstring, its paragraphs each a run."""
    runs, run, last = [], [], None
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return []
    for tok in tokens:
        if tok.type != tokenize.COMMENT:
            if tok.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT) and run:
                runs.append(run)
                run = []
            continue
        line, said = tok.start[0], tok.string.lstrip("#").strip()
        alone = not tok.line[:tok.start[1]].strip()
        if run and (not alone or last != line - 1 or not said):
            runs.append(run)
            run = []
        if said:
            run.append((line, said))
        if not alone and run:
            runs.append(run)
            run = []
        last = line
    if run:
        runs.append(run)
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return runs
    lines = text.split("\n")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            head = node.body[0]
            if isinstance(head, ast.Expr) and isinstance(head.value, ast.Constant) and isinstance(head.value.value, str):
                written = lines[head.lineno - 1:head.end_lineno]
                written[-1] = written[-1][:head.end_col_offset]
                written[0] = written[0][head.col_offset:]
                written = [re.sub(r'^[rRbBuU]*("""|\'\'\'|"|\')', "", w) if i == 0 else w for i, w in enumerate(written)]
                written[-1] = re.sub(r'("""|\'\'\'|"|\')$', "", written[-1])
                runs += paragraphs([(head.lineno + i, w.strip()) for i, w in enumerate(written)])
    return runs


def paragraphs(lines):
    """-> [run] of a comment's or a docstring's lines, (line, text), a blank line ending each run."""
    runs, run = [], []
    for line, said in lines:
        if said:
            run.append((line, said))
        elif run:
            runs.append(run)
            run = []
    return runs + ([run] if run else [])


def tree_sitter_prose(text, language, unread=None):
    """-> [run] of the prose of code tree-sitter parses, as its grammar reads the code's comments: each comment
    standing alone on its line joined with the line comments on the lines below it into one run, a block comment's
    paragraphs each a run with the stars opening its lines left out, and a comment after code a run of its own. Where
    its grammar cannot be loaded or cannot read the text, it gives none, and why is appended to `unread`."""
    source = text.encode("utf-8")
    try:
        tree = tree_sitter_parser(language).parse(source)
    except Exception as error:
        if unread is not None:
            unread.append(f"{language} parser unavailable: {squeeze(str(error))}")
        return []
    lines, found, stack = text.split("\n"), [], [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "comment":
            found.append(node)
        stack.extend(reversed(node.children))
    runs, run, last = [], [], None
    for node in sorted(found, key=lambda n: n.start_byte):
        written = source[node.start_byte:node.end_byte].decode("utf-8", "replace")
        line = node.start_point[0] + 1
        alone = not lines[line - 1][:node.start_point[1]].strip()
        if written.startswith("//"):
            said = written.lstrip("/").strip()
            if run and (not alone or last != line - 1 or not said):
                runs.append(run)
                run = []
            if said:
                run.append((line, said))
            if not alone and run:
                runs.append(run)
                run = []
            last = line
            continue
        if run:
            runs.append(run)
            run = []
        body = re.sub(r"^/\*+|\*+/$", "", written).split("\n")
        runs += paragraphs([(line + i, re.sub(r"^\s*\*?\s?", "", b).strip()) for i, b in enumerate(body)])
    return runs + ([run] if run else [])


def run_sentences(run):
    """-> [(first line, last line, sentence)] of a run of prose, its lines joined by a space as CommonMark joins a
    paragraph's, each sentence bounded as Unicode Standard Annex #29 bounds it."""
    from uniseg.sentencebreak import sentences
    joined, at = "", []
    for line, piece in run:
        if joined:
            joined += " "
            at.append(line)
        joined += piece
        at += [line] * len(piece)
    out, pos = [], 0
    for sentence in sentences(joined):
        said = sentence.strip()
        if said:
            start = pos + len(sentence) - len(sentence.lstrip())
            out.append((at[start], at[start + len(said) - 1], said))
        pos += len(sentence)
    return out


# ---------------------------------------------------------------------------------------------------------------------
# A search's result

class Place(str):
    """A place to read, as a result writes it: a Spec of Record address of the narrowest of a keyed part, a section or a file that
    holds every line the place gives, with its lines and, where they all stand in one, `in a table`, `in a heading` or
    `in a fenced block`, and, where it holds a phrase's words with other words between them within one sentence,
    `words apart`. It keeps what it was written from: its file, its section's heading path, its keyed part's key, its
    first and last line, and whether its words stand apart."""

    def __new__(cls, path, lineage, key, first, last, stands="", apart=False):
        cite = path + (" § " + lineage if lineage else "") + (f" [{key}]" if key else "")
        text = (f"{reading.code_span(cite)} " + (f"line {first}" if last in (None, first) else f"lines {first}-{last}") + (f", in a {stands}" if stands else "")
                + (" words apart" if apart else ""))
        place = super().__new__(cls, text)
        place.path, place.lineage, place.key, place.first, place.last, place.stands = path, lineage, key, first, first if last is None else last, stands
        place.apart = apart
        return place

    def marked_apart(self):
        """-> the same place, marked as holding a phrase's words with other words between them."""
        return Place(self.path, self.lineage, self.key, self.first, self.last, self.stands, apart=True)


PLACE = re.compile(r"(?P<ticks>`+)(?!`)(?P<cited>(?:(?!(?<!`)(?P=ticks)(?!`))[^\n])+)(?P=ticks) (?:line (?P<line>[0-9]+)|lines (?P<first>[0-9]+)-(?P<last>[0-9]+))"
                   r"(?:, in a (?:table|heading|fenced block))?(?: words apart)?(?: cites (?P<own>`+)(?!`)(?P<target>(?:(?!(?<!`)(?P=own)(?!`))[^\n])+)(?P=own))?")

def valid_place(text):
    match = PLACE.fullmatch(text)
    if match is None:
        return False
    source, single, first, last = match.group("cited", "line", "first", "last")
    path, *headings = source.split(" § ")
    if (not path.strip() or "§" in path or "\\" in path
            or re.match(r"^[a-zA-Z]:/", path) or any(part in ("", ".", "..") for part in path.split("/"))
            or any(not heading.strip() for heading in headings)):
        return False
    if single is not None:
        return bool(single.lstrip("0"))
    # Compare decimal strings so even a malformed, very long endpoint can be checked.
    first, last = first.lstrip("0"), last.lstrip("0")
    return bool(first) and (len(first), first) < (len(last), last)


class Result:
    """What a search gave, held in memory for its caller, and written whole, in the form the search skill gives a
    search's result, only to the file a caller names. The search keeps none of it."""

    def __init__(self, kind, query, narrowed, run_as, completeness, places, notes=(), target=CURRENT_OPERATIVE, commit=None, part=None, names_nothing=(), exact=False):
        self.kind, self.query, self.narrowed, self.run_as = kind, squeeze(query), list(narrowed), run_as
        # whether a search by terms was asked for exact, giving only where a phrase's words stand together
        self.exact = bool(exact) and kind == "terms"
        self.completeness, self.places, self.notes = completeness, list(places), list(notes)
        self.coverage = "unverified"
        # the commit its asker named to the search, and the last commit where a search of the committed files named
        # none: a result holds the first only where one was asked for, so a record copied from it pins no search
        self.target, self.commit, self.last_commit = target, commit, None
        # the snapshot code of the files of the target as the search answered, and, for a search of the working files,
        # the snapshot code of the operative files as it read against them
        self.snapshot = self.operative = None
        # where the question names nothing to ask of, each one of NAMES_NOTHING, and whether the answer is one the
        # search kept and gave again
        self.names_nothing, self.kept = list(names_nothing), False
        # the part of a ranking the places are: the place of the ranking the first of them is, and how many they are
        self.part = part if part or completeness == "complete" else (1, len(self.places))
        self.name = self.path = None

    def ranking_part(self):
        """-> the part of its ranking a ranked result holds, by its first place's number in the ranking and its
        last's, as `1 to 20`, or `none` where the ranking holds no place there."""
        first, count = self.part
        return f"{first} to {first + count - 1}" if count else "none"

    def body(self):
        def items(values, pad="      "):
            return "".join(f"{pad}- {v}\n" for v in values)

        out = f"    **Kind:** {self.kind} \\\n    **Query:** {self.query} \\\n" + ("    **Exact:** true \\\n" if self.exact else "") + f"    **Target:** {self.target} \\\n"
        if self.commit:
            out += f"    **Commit:** {self.commit} \\\n"
        if self.last_commit:
            out += f"    **Last Commit:** {self.last_commit} \\\n"
        if self.narrowed:
            out += "    **Narrowed To:**\n" + items(f"`{p}`" for p in self.narrowed) + "\n"
        out += f"    **Snapshot:** {self.snapshot} \\\n"
        out += f"    **Run As:** {self.run_as} \\\n    **Completeness:** {self.completeness} \\\n"
        if self.completeness == "ranked":
            out += f"    **Ranking Part:** {self.ranking_part()} \\\n"
        out += "    **Places:**" + ("\n" + items(self.places) if self.places else " none\n")
        if self.coverage != "unverified":
            out += "\n    **Coverage:** " + json.dumps(self.coverage, ensure_ascii=False) + "\n"
        if self.notes:
            out += "\n    **Notes:**\n" + items(self.notes)
        if self.operative:
            out += f"\n    **Operative Snapshot:** {self.operative}\n"
        return out

    def key(self):
        """-> the result's key, built from the kind of search, what was asked and the result's content: the kind, as
        many of the words asked as fit within MAX_NAME, a hash of the question and a hash of the content, so a copy
        whose content was changed no longer gives its key. Another part of the same ranking, or a search by terms
        asked for exact, is another question."""
        part = "\0" + self.run_as if self.completeness == "ranked" else ""
        part += "\0exact" if self.exact else ""
        asked = hashlib.sha256((self.kind + "\0" + self.query + "\0" + "\0".join(self.narrowed) + "\0" + self.target + "\0" + (self.commit or "") + part).encode()).hexdigest()[:6]
        content = hashlib.sha256(self.body().encode()).hexdigest()[:8]
        kind = self.kind.replace(" ", "-")
        suffix = f"-{asked}-{content}"
        slug = re.sub(r"[^a-z0-9]+", "-", self.query.lower()).strip("-")[:max(0, MAX_NAME - len(kind) - len(suffix) - 1)].rstrip("-")
        return kind + ("-" + slug if slug else "") + suffix

    def text(self):
        self.name = self.key()
        return ("# Search Result\n\nThe places are places to read, never findings. They are "
                + ("every place the search found." if self.completeness == "complete" else "a part of a ranking, and never every place.")
                + "\n\n**Records:**\n  - **Result:** " + self.name + " \\\n" + self.body())

    def write(self, path):
        """Write the result whole to the file its caller names, in one operation, so the file holds the whole result
        or, where the writing fails, what it held before. The search writes no result but here."""
        path = Path(path)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".r", delete=False) as stage:
                temporary = Path(stage.name)
                try:
                    stage.write(self.text().encode("utf-8"))
                    stage.close()
                    os.replace(temporary, path)
                finally:
                    stage.close()
                    temporary.unlink(missing_ok=True)
        except OSError as error:
            raise CannotSearch(f"{SKILL}: cannot write the search's result to {path}: {error}") from error
        self.path = path
        return self.path

    # each field a result may hold after its key, in its form's order
    FORM = ("Kind", "Query", "Exact", "Target", "Commit", "Last Commit", "Narrowed To", "Snapshot", "Run As", "Completeness", "Ranking Part", "Places", "Coverage", "Notes", "Operative Snapshot")
    # each of them holding one line's text, or none
    FIELDS = ("Kind", "Query", "Exact", "Target", "Commit", "Last Commit", "Snapshot", "Operative Snapshot", "Run As", "Completeness", "Ranking Part", "Places")

    @staticmethod
    def recorded(text):
        """-> {field: its value} as a result's text holds it: each field of FIELDS it holds; its `Narrowed To`, the list
        of its paths, where it holds one; and its `Coverage`, the gaps it lists, `unverified` where it holds none, or
        None where they cannot be read."""
        held = {}
        for field in Result.FIELDS:
            f = re.search(r"^    \*\*" + field + r":\*\*(?: (.*?))?(?: \\)?$", text, re.M)
            if f:
                held[field] = (f.group(1) or "").strip()
        narrowed = re.search(r"^    \*\*Narrowed To:\*\*\n((?:      - .*\n)*)", text, re.M)
        if narrowed:
            held["Narrowed To"] = [line.strip()[2:].strip().strip("`") for line in narrowed.group(1).splitlines()]
        match = re.search(r"^    \*\*Coverage:\*\* (.+)$", text, re.M)
        if match:
            try:
                held["Coverage"] = json.loads(match.group(1))
            except ValueError:
                held["Coverage"] = None
        else:
            held["Coverage"] = "unverified"
        return held

    @staticmethod
    def check(path):
        """-> [problems] of a result's file against the form its skill states, whatever its caller named the file: the
        hash its Result's key ends with is its content's, so a copy whose content was changed no longer gives it."""
        path = Path(path)
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^  - \*\*Result:\*\* (\S+) \\\n", text, re.M)
        if not m or not text.startswith("# Search Result\n"):
            return [f"{path.name}: it is not a search's result in the form the skill states"]
        problems = []
        held = Result.recorded(text)
        coverage = held["Coverage"]
        if coverage not in ("verified", "unverified") and not (
                isinstance(coverage, list) and coverage and all(
                    isinstance(row, list) and len(row) == 5 and all(isinstance(v, str) and v for v in row)
                    for row in coverage)):
            problems.append(f"{path.name}: invalid Coverage")
        written = re.findall(r"^    \*\*([^*\n]+):\*\*", text[m.end():], re.M)
        if undeclared := [name for name in written if name not in Result.FORM]:
            problems.append(f"{path.name}: it holds a field its form does not give: {', '.join(undeclared)}")
        elif written != sorted(set(written), key=Result.FORM.index):
            problems.append(f"{path.name}: its fields stand out of their form's order, or one stands twice: {', '.join(written)}")
        if "Coverage" in written and coverage == "unverified":
            problems.append(f"{path.name}: leave out Coverage when it has its default value `unverified`")
        if held.get("Completeness") not in ("complete", "ranked", None):
            problems.append(f"{path.name}: its Completeness is `{held['Completeness']}`, neither complete nor ranked")
        for field in Result.FIELDS:
            if field not in held and field not in ("Exact", "Commit", "Last Commit", "Operative Snapshot", "Ranking Part"):
                problems.append(f"{path.name}: it holds no {field}")
        if held.get("Kind") not in KINDS + (None,):
            problems.append(f"{path.name}: its Kind is `{held['Kind']}`, no kind of search")
        # a result holding no Exact was asked by default, its value "false" read where none is written
        if "Exact" in held and held["Exact"] not in ("true", "false"):
            problems.append(f"{path.name}: its Exact is `{held['Exact']}`, neither true nor false")
        elif held.get("Exact") == "false":
            problems.append(f"{path.name}: leave out Exact when it has its default value `false`")
        elif held.get("Exact") == "true" and held.get("Kind") != "terms":
            problems.append(f"{path.name}: it was asked for exact, and only a search by terms is")
        if held.get("Target") not in TARGETS + (None,):
            problems.append(f"{path.name}: its Target is `{held['Target']}`, not one of {', '.join(TARGETS)}")
        if "Target" in held:
            # a Commit is the one its asker named, and a Last Commit the one a search naming none read: a result of
            # the committed files holds exactly one of the two, and a result of another target neither
            commits = [name for name in ("Commit", "Last Commit") if name in held]
            if held["Target"] in OF_A_COMMIT and len(commits) != 1:
                problems.append(f"{path.name}: it answered over the committed files and " + ("holds neither the Commit its asker named nor the Last Commit it read" if not commits else "holds both a Commit and a Last Commit"))
            elif held["Target"] not in OF_A_COMMIT and commits:
                problems.append(f"{path.name}: it names a {commits[0]}, and its Target is not the committed files")
        if "Snapshot" in held and not SNAPSHOT.fullmatch(held["Snapshot"]):
            problems.append(f"{path.name}: its Snapshot is `{held['Snapshot']}`, not a snapshot code, sixteen hexadecimal digits")
        if held.get("Target") == WORKING and "\n    **Narrowed To:**" not in text:
            problems.append(f"{path.name}: it answered over the working files and holds no Narrowed To, the paths it was given")
        # an Operative Snapshot is the code of the operative files a search of the working files read against, which
        # such a result alone holds
        if held.get("Target") == WORKING and "Operative Snapshot" not in held:
            problems.append(f"{path.name}: it answered over the working files and holds no Operative Snapshot, the code of the operative files it read against")
        elif "Operative Snapshot" in held and held.get("Target") != WORKING:
            problems.append(f"{path.name}: it names an Operative Snapshot, and its Target is not the working files")
        elif "Operative Snapshot" in held and not SNAPSHOT.fullmatch(held["Operative Snapshot"]):
            problems.append(f"{path.name}: its Operative Snapshot is `{held['Operative Snapshot']}`, not a snapshot code, sixteen hexadecimal digits")
        listed = re.search(r"^    \*\*Places:\*\*\n((?:      - .*(?:\n|\Z))*)", text, re.M)
        count = len(listed.group(1).splitlines()) if listed else 0
        if (held.get("Completeness") == "ranked") != ("Ranking Part" in held) and "Completeness" in held:
            problems.append(f"{path.name}: " + ("its places are a part of a ranking and it names no Ranking Part" if held["Completeness"] == "ranked" else "it names a Ranking Part, and its places are no part of a ranking"))
        elif "Ranking Part" in held:
            part = re.fullmatch(r"(\d+) to (\d+)", held["Ranking Part"])
            if not part and held["Ranking Part"] != "none":
                problems.append(f"{path.name}: its Ranking Part is `{held['Ranking Part']}`, neither `none` nor its first place's number in the ranking and its last's, as `1 to 20`")
            elif (int(part.group(2)) - int(part.group(1)) + 1 if part else 0) != count or (part and int(part.group(1)) < 1):
                problems.append(f"{path.name}: its Ranking Part is `{held['Ranking Part']}`, and it holds {count} place{'' if count == 1 else 's'}")
        for item in listed.group(1).splitlines() if listed else []:
            if not valid_place(item[8:]):
                problems.append(f"{path.name}: a place not in its form, a Spec of Record address with its lines: {item[8:]}")
            elif (" cites `" in item) != (held.get("Kind") == "cited sections"):
                problems.append(f"{path.name}: " + ("a place of a listing of cited sections that says nothing of what it refers to: " if held.get("Kind") == "cited sections" else "a place saying what it refers to, in a result that is no listing of cited sections: ") + item[8:])
        content = hashlib.sha256(text[m.end():].encode()).hexdigest()[:8]
        if not m.group(1).endswith("-" + content):
            problems.append(f"{path.name}: its content was changed since the search gave it, since its Result's key no longer ends with the hash of its content, {content}")
        return problems

    def summary(self, root):
        """-> what a command-line search prints: where the result was written and how many places it holds, never
        the places themselves, which the caller reads from the file when it chooses."""
        where = self.path if self.path else None
        if where is not None:
            where = where.resolve()
            where = where.relative_to(root).as_posix() if where.is_relative_to(root) else where.as_posix()
        count = len(self.places)
        detail = ["coverage gap: " + " | ".join(row) for row in self.coverage] if isinstance(self.coverage, list) else []
        status = self.completeness
        if self.kind == "code structure":
            status = "coverage verified" if self.coverage == "verified" else "coverage unverified"
            if detail:
                files = len({row[0] for row in self.coverage})
                inspection = "1 file requires" if files == 1 else f"{files} files require"
                status = f"coverage incomplete — {inspection} inspection"
        return "\n".join([f"{where or '(not written)'}", f"{count} place{'' if count == 1 else 's'}, {status}: places to read, never findings", *detail])


# ---------------------------------------------------------------------------------------------------------------------
# The index and the searches

def under(base, root):
    """Searchable paths below a directory of a checkout or commit, leaving out interpreter caches."""
    for _, path in spec_text.files_under(base, root, ("**/__pycache__",)):
        if not path.endswith((".pyc", ".pyo")):
            yield path


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
def listed(tree, root, kind=spec_text.OPERATIVE, *, explore=False):
    """-> [path from the root] of every durable file of a kind a tree holds, the files as they stand or a commit's:
    read from the paths the tree of scopes gives that kind, and, for the operative files, from the stack's code roots
    less the paths it excludes. Where the specs name no code root and `explore` is given, the project's source files are
    listed in their place. Each file is told for its kind by where it stands (`spec_text.durable_kind`), so neither
    listing holds a file of the other."""
    out = set()
    for place in spec_text.scope_paths(tree, kind):
        base = tree / place
        if base.is_file():
            out.add(place)
        elif base.is_dir():
            out.update(under(base, root))
    stack = code_checks.code_roots(tree) if kind == spec_text.OPERATIVE else None
    if stack:
        out.update(rel for _, rel in code_checks.stack_files(tree, *stack) if "__pycache__" not in rel.split("/"))
    elif explore and kind == spec_text.OPERATIVE:
        out.update(languages.project_paths(tree))
    return sorted(rel for rel in out if spec_text.durable_kind(rel) == kind)


# Candidate searches for the reading methods, over the supplied revision.

def candidate_tree(root, paths=None):
    """Read one operative search target for the candidate queries, retaining the caller's revision."""
    return spec_text.FileTree({path: (root / path).read_bytes() for path in listed(root, root)
                               if paths is None or path in paths or path.endswith("/index.md")})


# @canon-spec specs/methodology/semantic-check-methods/where-a-rule-lives.md § Where a Rule Lives
def rule_comparison_units(root, sources, changed=None):
    """Each passage can state a rule whose other home is outside the reader's assigned file: in Markdown, each
    paragraph and each table; in code, each run of its comments and docstrings, an annotation aside."""
    units = set(sources)
    for path in sorted(sources):
        source = root / path
        if not source.is_file():
            continue
        text = spec_text.read(source)
        if path.endswith(".md"):
            passages = paragraphs([(line.number, line.text.strip() if line.stands_in in (reading.TEXT, reading.TABLE) else "")
                                   for line in reading.lines(text)])
        else:
            runs = code_prose(text, LANGUAGES.get(Path(path).suffix.lower()) or languages.variant(path))
            passages = [p for run in runs for p in paragraphs([(n, "" if said.startswith("@") else said) for n, said in run])]
        for passage in passages:
            first, last = passage[0][0], passage[-1][0]
            if changed is None or path not in changed or any(first <= n <= last for n in changed[path]):
                units.add(f"{path}:{first}-{last} -> rule statements across the scope and their governing homes")
    return units


# a language whose files call the units of another's, and that other
CALLS_INTO = {"tsx": "typescript", "javascript": "typescript"}


def code_language(path):
    """-> the language a file's name calls for, or None for a file no parser reads."""
    return LANGUAGES.get(Path(path).suffix.lower()) or languages.variant(path)


def language_family(path):
    """-> the language standing for those whose files call one another's units, or None for a file no parser reads."""
    language = code_language(path)
    return CALLS_INTO.get(language, language)


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
def definitions_and_calls(path, text):
    """-> ([(name, first line, last line)] of the definitions a file holds, [(the name called, its line)]), or None
    where no parser reads the file's units."""
    language = code_language(path)
    if not language:
        return None
    units, structures, gap, _ = read_units(text, Path(path).stem, language)
    held = [(name.rsplit(".", 1)[-1], first, last) for name, kind, first, last in units if kind not in ("module", "file", "constant")]
    if gap and (gap != TAG_LIMIT or not held):
        return None
    return held, [(name, line) for structure, name, _, line in structures if structure in ("calls", "constructs")]


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
def code_reach(changes, texts):
    """-> {path: 1-based lines} of the reach in code from `changes`, {path: the 1-based lines a change wrote}: the unit
    holding each change, the units it calls and the units calling it among `texts`, {path: text}, the files of its
    language; a file whose units no parser reads, whole. A unit is a definition, the narrowest one holding a line, or
    the rest of the file outside every definition. Two units of one name are told apart by their lines."""
    def every(path):
        return set(range(1, len(texts[path].split("\n")) + 1))

    def unit_at(path, line):
        held, _ = read[path]
        around = [u for u in held if u[1] <= line <= u[2]]
        if around:
            name, first, last = min(around, key=lambda u: u[2] - u[1])
            return name, frozenset(range(first, last + 1))
        return None, frozenset(every(path) - {n for _, first, last in held for n in range(first, last + 1)})

    families = {language_family(p) for p in changes} - {None}
    read = {p: definitions_and_calls(p, t) for p, t in texts.items() if language_family(p) in families}
    reach = {}
    for path, lines in changes.items():
        if not read.get(path):
            reach.setdefault(path, set()).update(every(path))
            continue
        for name, own in {unit_at(path, line) for line in lines}:
            reach.setdefault(path, set()).update(own)
            called = {to for to, line in read[path][1] if line in own}
            for other in (p for p in read if read[p] and language_family(p) == language_family(path)):
                for defined, first, last in read[other][0]:
                    if defined in called:
                        reach.setdefault(other, set()).update(range(first, last + 1))
                for to, line in read[other][1]:
                    if name and to == name:
                        reach.setdefault(other, set()).update(unit_at(other, line)[1])
    return reach


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
# @canon-spec specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording
def zoom_out_reach(root, places, code=False, replaced=()):
    """-> {path: 1-based lines} the zoom-out reaches from `places`, {path: the 1-based lines a change wrote}.
    In Markdown it reaches:
      around, the parent of each section, whole;
      up, each ancestor's text before its first child heading;
      across, each place referring to what it reached around, an ancestor or the file whole, and each passage still stating
      what the change replaced. A passage reached across in Markdown is read around and up in turn and no further, and
      one in any other file as it stands.
    `replaced` is the text each change replaced, read from the files at the run's base. Its distinctive phrases, the
    bold terms and the code spans it holds but a Spec of Record address's or a path's, are asked of the search by terms, which finds
    each in whatever form it takes. The text itself is asked of the search by meaning, whose ranking's first part is
    read. A text closing on a question is asked as a statement of the rule answering it.
    In code it reaches the unit holding the change, its callees and its callers, among the code roots' files where
    `code` is true, and among the scope's scripts and the tests otherwise. Any other file is reached whole, one whose
    units no parser reads among it."""
    import design_documents as designs
    root = Path(root)
    reach = {}
    markdown = {p: l for p, l in places.items() if p.endswith(".md") and (root / p).is_file()}
    other = {p: l for p, l in places.items() if p not in markdown and (root / p).is_file()}
    # the files read for callers and callees: those in a changed file's language or one whose files call into it, a name
    # whose ending the search does not list being read only where a changed file ends so
    if code:
        stack = code_checks.code_roots(root)
        near = [f for f, _ in code_checks.code_files(root, *stack)] if other and stack else []
    else:
        tops = set(spec_text.scope_paths(root)) | {spec_text.TESTS} if other else set()
        near = [f for top in tops for f in ([root / top] if (root / top).is_file() else (root / top).rglob("*"))]
    families, endings = {language_family(p) for p in other} - {None}, set(languages.CODE) | {Path(p).suffix.lower() for p in other}
    texts = {}
    for f in near:
        path = f.relative_to(root).as_posix()
        if f.suffix.lower() in endings and f.is_file() and not designs.is_working_file(path) and language_family(path) in families:
            texts[path] = f.read_text(encoding="utf-8", errors="replace")
    texts.update({p: (root / p).read_text(encoding="utf-8", errors="replace") for p in other})
    python = {p: l for p, l in other.items() if p.endswith(".py")}
    for found in (designs.script_reach(root, python, {p: t for p, t in texts.items() if p.endswith(".py")}),
                  code_reach({p: l for p, l in other.items() if p not in python}, texts)):
        for path, lines in found.items():
            reach.setdefault(path, set()).update(lines)
    if code:
        return reach
    text_of = {}

    def text(path):
        if path not in text_of:
            text_of[path] = spec_text.read(root / path) if (root / path).is_file() else ""
        return text_of[path]
    for path in markdown:
        text(path)
    citing = designs.citing_places(root) if markdown else []
    for path in {c[0] for c in citing}:
        if path.endswith(".md"):
            text(path)
    for path, lines in designs.markdown_reach(text_of, markdown, citing).items():
        reach.setdefault(path, set()).update(n + 1 for n in lines)
    asked = [r for r in replaced if len(r.strip()) >= SENTENCE]
    if asked:
        engine = search_of(root)
        try:
            found = []
            for gone in asked:
                # a Spec of Record address or a path is reached by the places referring to it, and asked of no search by terms
                phrases = {p for p in re.findall(r"`([^`\n]{3,})`", gone) if "/" not in p and "§" not in p}
                phrases |= set(re.findall(r"\*\*([^*\n]{3,}?)\.?\*\*", gone))
                for phrase in sorted(phrases):
                    # each form it takes, its words apart among them, as a search by wording for replaced wording asks
                    found.extend(engine.terms(phrase, exact=False).places)
                passage = strip_markup(gone)
                if is_question(passage):
                    passage = 'The rule determines the answer to “%s”.' % passage.strip()
                found.extend(engine.meaning(passage).places)
        finally:
            engine.close()
        for place in found:
            path = getattr(place, "path", None)
            if path and not path.endswith(".md") and (root / path).is_file():
                # a passage in a script or another file, its comment or docstring among them: the passage itself
                reach.setdefault(path, set()).update(range(place.first, place.last + 1))
                continue
            if not path or not text(path):
                continue
            for n in {place.first, place.last}:
                got, _ = designs.around_and_up(text(path), n)
                reach.setdefault(path, set()).update(x + 1 for x in got)
    return reach


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def skill_form_units(root, sources, files, full_run):
    """The registered skills, the shared code and the tests; the two homes of the skills' rules whole; the states a
    design's work goes through, the steps its builder takes and the roles its checks have, each by itself; and each
    section holding a record section of checks."""
    import spec_checks
    tree = spec_text.scope_tree(root)
    governed = {p for p in sources if SKILLS in tree.sub_scopes_of(p)}
    whole = {"specs/methodology/skills/registered-skills.md", "specs/methodology/skills/authoring-a-skill.md"}
    in_parts = {"specs/methodology/design-workflow/order-of-a-designs-work.md",
                "specs/methodology/design-workflow/design-refactor-refine.md"}
    governed.update(p for p in whole if (full_run or p in files) and (root / p).is_file())
    candidates = {p.relative_to(root).as_posix() for p in spec_text.md_files(root)} | in_parts | {
        spec_checks.SHARED_STEPS} if full_run else files
    for path in candidates:
        if not path.endswith(".md") or not (root / path).is_file():
            continue
        text = spec_text.read(root / path)
        for title in spec_text.sections(text):
            owner, _, name = title.rpartition(" § ")
            if name in ("Script Checks", "Semantic Checks"):
                governed.add(path + (" § " + owner if owner else ""))
            elif path == spec_checks.SHARED_STEPS and owner:
                governed.add(path + " § " + title)
        if path in in_parts:
            rows = markdown_lines(text)
            for title, key, _, _ in markdown_parts([r[0] for r in rows], [r[1] for r in rows], markdown_headings(rows)):
                if key.startswith("States.State: ") or (title.endswith("Check Roles") and key.startswith("Check: ")):
                    governed.add(path + " § " + title + " [" + key + "]")
    return governed


# @canon-spec specs/methodology/semantic-check-methods/counterpart-currency.md § Counterpart Currency
def counterpart_reading_units(root, sources):
    """Follow declared product pairings and references back from the technical side, including unpaired files."""
    product, technical = code_checks.SPECS
    selected = {p for p in sources if p.startswith((product, technical)) and p.endswith(".md")}
    units = set(selected)
    for base in (product, technical):
        candidates = set(spec_text.indexed(root, base.rstrip("/")))
        candidates.update(root / path for path in selected if path.startswith(base) and (root / path).is_file())
        for file in candidates:
            path = file.relative_to(root).as_posix()
            rows = markdown_lines(spec_text.read(file))
            for _, _, form, fenced, _, dest, _, _ in markdown_citations(rows, markdown_headings(rows)):
                if not dest or fenced:
                    continue
                if (base == product and form == "label" and dest.startswith(technical)) or (base == technical and dest.startswith(product)):
                    if path in selected or dest in selected:
                        units.add(path + " -> " + dest)
    return units


# @canon-spec specs/methodology/code-reading-checks.md § Code Reading Checks
# @canon-spec specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs
# @canon-spec specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code
def code_reading_units(root, sources, full_run):
    """Associate each annotation and overview with the code to examine, retaining files without annotations."""
    marks = set()
    for path in sources:
        for line, body in code_checks.annotations(root / path):
            match = code_checks.FORM.match(body)
            if match:
                marks.add(f"{path}:{line} -> {match[1]}")
    governed = sources | marks
    if full_run:
        for path, _, reason in list_candidates(root):
            if reason.startswith("a section no annotation cites: "):
                governed.add(path + " " + reason.removeprefix("a section no annotation cites: "))
    overview = "specs/application/technical/architecture.md"
    overview_units = {overview + " -> " + path for path in sources} if (root / overview).is_file() else set()
    return {"Annotations": sources | marks, "Governed code and wiring": governed,
            "Tests": sources | marks, "The technical overview's account of the code": overview_units}


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills
STACK_TERMS = "the stack's terms for the work"


def stack_path(path):
    """The sources of the one application stack, apart from directory summaries."""
    return path == code_checks.STACK or (path.startswith(code_checks.STACK_FOLDER)
                                         and path.endswith(".md") and not path.endswith("/index.md"))


def stack_sources(root):
    file, folder = root / code_checks.STACK, root / code_checks.STACK_FOLDER
    files = [file] if file.is_file() else sorted(folder.rglob("*.md")) if folder.is_dir() else []
    return {f.relative_to(root).as_posix(): f.read_text(encoding="utf-8")
            for f in files if f.is_file() and f.name != "index.md"}


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills
def stack_tables(sources):
    """Yield (role, path, numbered table lines) from either layout. Ignore examples in fences."""
    for path, body in sorted(sources.items()):
        lines = reading.lines(body)
        for heading in reading.headings(body):
            section = lines[heading.line:heading.ends - 1]
            choices = "Authoring Skills" in heading.lineage or heading.title == "Authoring Skills"
            found = False
            for line in section:
                if line.kind != reading.TABLE or not line.opens:
                    continue
                table = []
                for item in lines[line.number - 1:]:
                    if item.kind != reading.TABLE or item.opens and table:
                        break
                    table.append(item)
                names = constructs._cells(line.text)
                if choices:
                    found = True
                    yield "choices", path, table
                elif "Part" in names and "Code Roots" in names:
                    yield "parts", path, table
                elif {"Technology", "Kind", "Purpose"} <= set(names):
                    yield "dependencies", path, table
                else:
                    yield "definitions", path, table
            if choices and not found and any(line.text.strip() and not line.fenced for line in section):
                yield "choices", path, []


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def stack_readings(sources):
    """Use descriptions, tables and live stack prose even when their terms disagree."""
    uses, definitions = [], {}
    for role, path, table in stack_tables(sources):
        if len(table) < 3:
            continue
        address = f"{path}:{table[0].number}-{table[-1].number}"
        definitions[address] = (role, path, [line.text for line in table])
        if role == "choices":
            uses.extend(f"{path}:{row.number}-{row.number}" for row in table[2:])
    # A heading or paragraph can define the work without repeating the vocabulary of a choice.
    for path, body in sorted(sources.items()):
        lines = reading.lines(body)
        start = 0
        while start < len(lines):
            if lines[start].stands_in not in (reading.TEXT, reading.HEADING) or not lines[start].text.strip():
                start += 1
                continue
            end = start + 1
            while end < len(lines) and lines[end].stands_in == reading.TEXT and lines[end].text.strip():
                end += 1
            definitions[f"{path}:{start + 1}-{end}"] = ("prose", path, [line.text for line in lines[start:end]])
            start = end
    return uses, definitions


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
# @canon-spec specs/methodology/semantic-check-methods/placement.md § Placement
def placement_reading_units(root, sources, *, application_audit=False, applied_review=False):
    """Select directory comparisons and the application audit's stack comparisons."""
    paths = {p.relative_to(root).as_posix() for p in spec_text.md_files(root)
             if p.relative_to(root).as_posix().startswith("specs/")}
    # A removal loses its index row. A new or restored file can precede the row that lists it.
    paths.update(p for p in sources if p.startswith("specs/") and p.endswith(".md")
                 and (applied_review or not (root / p).is_file()))
    directories = {Path(path).parent for path in sources if path.startswith("specs/")}
    units = {f"{directory.as_posix()}/ -> {path}" for path in paths
             if (directory := Path(path).parent) in directories and (applied_review or not spec_text.navigation_index(path))}
    if application_audit and any(map(stack_path, sources)):
        uses, _ = stack_readings(stack_sources(root))
        units.update(f"{use} -> {STACK_TERMS}" for use in uses)
    return units


# @canon-spec specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency
def summary_reading_units(root, sources, *, design=False):
    """Pair each affected overview with its sources. Include index entries here during design review."""
    spec_files = {p.relative_to(root).as_posix() for p in spec_text.md_files(root)
                  if p.relative_to(root).as_posix().startswith("specs/")}
    units = set()
    for path in sorted(spec_files):
        folder = Path(path).parent
        if path.endswith("/architecture.md"):
            if path == "specs/methodology/architecture.md":
                for skill in spec_text.skill_dirs(root):
                    directory = root / ".ai/skills" / skill
                    if directory.is_dir():
                        for source in under(directory, root):
                            if spec_text.durable_kind(source) == spec_text.OPERATIVE and (source in sources or path in sources):
                                units.add(path + " -> " + source)
            for source in spec_files:
                if source != path and Path(source).is_relative_to(folder) and (source in sources or path in sources):
                    units.add(path + " -> " + source)
    if design:
        units.update(index_reading_units(root, sources))
    return units


# @canon-spec specs/methodology/semantic-check-methods/index-descriptions.md § Index Descriptions
def index_reading_units(root, sources):
    """Return each selected entry with its immediate source, using a child's index for a directory."""
    indexes = set()
    for path in sources:
        if spec_text.navigation_index(path):
            indexes.add(path)
            if path.endswith("/index.md") and path != "specs/index.md":
                path = Path(path).parent.as_posix()
        if path.startswith(("specs/", spec_text.FIXTURES + "/")):
            indexes.add((Path(path).parent / "index.md").as_posix())
    units = set()
    for path in sorted(indexes):
        if not spec_text.navigation_index(path) or not (root / path).is_file():
            continue
        folder = Path(path).parent
        names, _ = spec_text.index_entries(spec_text.read(root / path))
        for name in names:
            if not re.fullmatch(r"[^/\\]+/?", name) or name.rstrip("/") in (".", "..", "index.md"):
                continue
            source = (folder / name / "index.md" if name.endswith("/") else folder / name).as_posix()
            if (path in sources or source in sources) and (root / source).is_file():
                units.add(path + " -> " + source)
    return units


# @canon-spec specs/methodology/diagrams.md § Diagrams
# @canon-spec specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency
def diagram_reading_units(root, sources):
    """A real diagram with its host and each source reference, excluding fenced examples in fixtures."""
    import record_types
    units = set()
    tree = spec_text.scope_tree(root)
    for file in spec_text.md_files(root):
        path = file.relative_to(root).as_posix()
        # the specifications' files and the skills', the tests' aside
        named = tree.scope_naming(path)
        if named is None or not (spec_text.SPECS in tree.above(named) and tree.is_leaf(named) or named == spec_text.SPECS):
            continue
        text = spec_text.read(file)
        blocks = [block for block in reading.blocks(text) if block.word == "mermaid"]
        if not blocks:
            continue
        sections = spec_text.sections(text)
        lines = text.splitlines()
        for block in blocks:
            owner = max(((start, end, title) for title, (start, end) in sections.items()
                         if start < block.opens - 1 < end), default=None)
            if not owner:
                if path in sources:
                    units.add(f"{path}:{block.opens}")
                continue
            start, end, title = owner
            diagram = path + " § " + title
            captions = next((idx for idx in range(block.closes, min(end, len(lines)))
                             if lines[idx].startswith("**Caption:**")), None) if block.closed else None
            fields = record_types.read_block(lines, captions, 0, min(end, len(lines)))[0] if captions is not None else []
            source_field = next((f for f in fields if f["key"] == "Sources"), None)
            citations = re.findall(r"`([^`]+)`", str(record_types.value_of(source_field))) if source_field else []
            if path in sources or any(c.split(" § ")[0] in sources for c in citations):
                units.add(diagram)
                for citation in citations:
                    destination = path + " " + citation if citation.startswith("§") else citation
                    units.add(diagram + " -> " + destination)
    return units


# @canon-spec specs/methodology/modeling-constructs.md § Constructs
def construct_candidates(files, sections, strip_fences):
    """-> [(path, line, pattern, context)] for the Construct choice and form audit, each a construct's wording a script
    finds and cannot judge, its context saying what is read there: a construct extending another; a State Machine's
    choice, and a Decision Table's coverage, its cells do not settle; a Decision Table's condition whose kinds only it
    names; an Algorithm's or a DAG's occurrence in words; an Algorithm's rounding by a fact its file does not record, a
    loop whose order is open, and a step that may fold a comparison; and a table shaped as a construct's with no
    declaration. `files` holds (path, body) pairs."""
    from constructs import (
        ANY_ORDER, CITATION, COMPARISON_OPENING, COMPARISON_WORDS, LEADS, LEFT_OPEN, ROUNDING_MODES,
        SEPARATOR_MARK, _against_a_fact, _cells, _choice_against_a_fact, _for_each, _form_of, _keyed,
        _kinds_named_only_here, _settled, checked_facts, declarations, fact_records
    )
    out = []

    def cited(r, values):
        # the facts an Algorithm's Inputs cite by a record, in its file or another
        for item, name in constructs.io_items(values, "Inputs"):
            cites = CITATION.findall(item)
            if constructs.READ_FACT and constructs.READS_ITEM.fullmatch(item) and len(cites) == 1 and constructs.READ_FACT(r, cites[0], name):
                yield name
    for r, body in files:
        live = strip_fences(body)
        declared = set()
        secs = sections(body)
        facts = checked_facts(fact_records(live, secs))
        for line, name, fields, tables, lineage in declarations(live, secs):
            declared |= {t["line"] for t in tables}
            if name == "State Machine" and len(tables) == 2 and _choice_against_a_fact(tables[1]):
                out.append((r, line, "an exclusive choice testing against a fact or in another of FEEL's forms",
                            f"§ {lineage}: whether two of its guards can hold at once is read"))
            if dict((k, v) for _, k, v in fields).get("Extends", "none") != "none":
                out.append((r, line, "a construct extending another",
                            f"§ {lineage}: whether its tables hold only what its base lacks, and the two read as one are what its construct's section checks for, is read"))
            if name == "Decision Table" and tables and _against_a_fact(fields, tables[0]):
                out.append((r, line, "cells testing against a fact or in another of FEEL's forms",
                            f"§ {lineage}: which rows a case reaches, and whether every case matches one, is read"))
            elif name == "Decision Table" and tables and not _settled(fields, tables[0], facts):
                out.append((r, line, "coverage the cells do not settle",
                            f"§ {lineage}: whether every case matches a row is read"))
            if name == "Decision Table" and tables:
                for h in _kinds_named_only_here(fields, tables[0], facts):
                    out.append((r, line, "a condition whose kinds only its table names",
                                f"§ {lineage}: whether the values of {h} hold every kind of case is read, or it is written as the questions defining its kinds"))
            # a Runs When holding words beside its citations
            if name in ("Algorithm", "DAG") and tables:
                runs_when = dict((k, v) for _, k, v in fields).get("Runs When", "")
                if re.sub(r'\band\b', "", CITATION.sub("", runs_when)).strip(" ,;."):
                    out.append((r, line, f"{'an Algorithm' if name == 'Algorithm' else 'a DAG'} run on an occurrence in words",
                                f"§ {lineage}: whether something runs it on that occurrence, and for a job's run what a missed and a late run do, is read"))
            if name == "Algorithm" and tables:
                values = dict((k, v) for _, k, v in fields)
                mode = values.get("Rounding Mode")
                if mode and mode not in ROUNDING_MODES and mode not in facts and mode not in cited(r, values):
                    out.append((r, line, "a Rounding Mode naming a fact known by name alone",
                                f"§ {lineage}: whether {mode}'s Values hold only the modes, no record of it being cited, is read"))
                for ln, row in tables[0]["rows"]:
                    loop = _for_each(_form_of(row[1]).strip().rstrip("."))
                    if loop and loop["order"] in (ANY_ORDER, LEFT_OPEN):
                        out.append((r, ln, f"a loop {loop['order']}", f"§ {lineage}: whether its order changes what it gives, and a Constraint recording it where it does, is read"))
                    # a comparison's words in a step that is none, its separator the Algorithm's check to report
                    text = _form_of(row[1])
                    if not text.startswith(COMPARISON_OPENING) and SEPARATOR_MARK not in text \
                            and COMPARISON_WORDS.search(text) and not text.startswith(("Set ", "Run ", "For each ")):
                        out.append((r, ln, "a comparison a step may fold", f"§ {lineage}: {row[1][:100]}"))
        tables = []
        for ln in reading.lines(live):
            if ln.kind == reading.TABLE:
                if ln.opens:
                    tables.append([])
                tables[-1].append(ln)
        for opening, *rows in tables:
            if opening.number in declared:
                continue
            header = _cells(opening.text)
            # a construct's form shows its tables with placeholder rows, and declares none
            template = any("..." in _cells(ln.text) for ln in rows[1:])
            lead = tuple(_keyed(header[1:] if header[:1] == ["Name"] else header))
            if not template and any(lead[:len(k)] == k for k in LEADS):
                out.append((r, opening.number, "a construct's table with no declaration", opening.text.strip()[:120]))
    return out


# @canon-spec specs/methodology/acceptance-scenarios.md § Acceptance Scenarios
def list_candidates(root):
    from code_checks import FORM, SPECS, STACK, annotations, code_files, code_roots, indexed, lineages
    root = candidate_tree(root)
    stack = code_roots(root)
    if stack is None:
        return [("stack.md", 0, "no stack file naming a code root: " + STACK)]
    cited, out = set(), []
    for f, rel in code_files(root, *stack):
        marks = [FORM.match(line) for _, line in annotations(f)]
        marks = [m.group(1) for m in marks if m]
        if not marks:
            out.append((rel, 0, "a file citing no spec: wiring, or governed code missing its annotations"))
        cited.update(marks)
    whole = {c for c in cited if " § " not in c}
    for base in SPECS:
        for spec in sorted(indexed(root, base.rstrip("/"))):
            rel = spec.relative_to(root).as_posix()
            if spec.name == "index.md" or rel in whole:
                continue
            own = [c.split(" § ", 1)[1] for c in cited if c.startswith(rel + " § ")]
            for lin in sorted(lineages(spec.read_text(encoding="utf-8"))):
                # a section is covered by its own citation, or by one of a section it sits under; a Test Scenarios
                # section, which a test cites, only by its own
                if lin in own or not lin.endswith("Test Scenarios") and any(lin.startswith(c + " § ") for c in own):
                    continue
                out.append((rel, 0, "a section no annotation cites: § " + lin))
    return out


def citation_candidates(root):
    """-> (path, line, kind, context) for each sentence carrying more than one Spec of Record address, and each
    Spec of Record address inside its clause, in every Markdown file in scope, the skills among them, where
    the rule of writing a reference reaches."""
    from spec_checks import citation_spans, inside_clause, md_files, prose_sentences, read
    out = []
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, s, _ in prose_sentences(read(f)):
            cited = citation_spans(s)
            if len(cited) > 1:
                out.append((rel, n, "more than one Spec of Record address in a sentence", s.strip()))
            if any(inside_clause(s[:m.start()], s[m.end():]) for m in cited):
                out.append((rel, n, "a Spec of Record address inside its clause", s.strip()))
    return out


def voice_candidates(root):
    """-> list of (path, line, kind, context) for each word and construction Clear Prose has a
    reader test in a sentence of prose, tables and headings aside, each paragraph whose rhythm or
    semicolons a reader tests, each sentence carrying more than one Spec of Record address, and each Spec of Record address inside
    its clause. Places to read, never findings."""
    from spec_checks import (
        CLEAR_PROSE_FILE, LONG_ONLY, LONG_SENTENCE_WORDS, RHYTHM_MEAN, RHYTHM_SENTENCES, RHYTHM_SHORT,
        SENTENCE_PATTERNS, code_masked, paragraphs, prose_sentences, read, voice_files, voice_terms,
        words_of
    )
    out, terms = [], voice_terms(root)
    if terms is None:
        out.append((CLEAR_PROSE_FILE, 0, "missing table", "no Clear Prose tables of words to read the prose against"))
    for f in voice_files(root):
        rel, text = f.relative_to(root).as_posix(), read(f)
        for n, s, masked in prose_sentences(text):
            long = len(words_of(code_masked(s))) > LONG_SENTENCE_WORDS
            for m in terms.finditer(masked) if terms else ():
                out.append((rel, n, f"a word kept only for its value: {m.group(1).lower()}", s.strip()))
            for kind, pattern in SENTENCE_PATTERNS:
                if (long or kind not in LONG_ONLY) and pattern.search(masked):
                    out.append((rel, n, kind, s.strip()))
        for n, lengths, semicolons in paragraphs(text):
            if len(lengths) >= RHYTHM_SENTENCES:
                shape = f"{len(lengths)} sentences, {round(sum(lengths) / len(lengths))} words on average, the shortest {min(lengths)}"
                if sum(lengths) / len(lengths) > RHYTHM_MEAN:
                    out.append((rel, n, "a paragraph whose sentences average long", shape))
                elif min(lengths) >= RHYTHM_SHORT:
                    out.append((rel, n, "a paragraph with no short sentence", shape))
            if semicolons > 1:
                out.append((rel, n, "more than one semicolon in a paragraph", f"{semicolons} semicolons"))
    return out + citation_candidates(root)


def style_and_agent_candidates(root):
    """-> list of (path, line, kind, context), for the Finished style and Agent agnostic audits.
    Places to read, never findings."""
    from spec_checks import (
        FINISHED_STYLE_FILE, SCRIPT_SUFFIXES, SPECS_AGENTS,
        STYLE_RULE_DIR, VENDOR_NAMES, application_paths, long_sentences, md_files, read, skill_dirs,
        strip_fences, style_phrases, test_scripts
    )
    out, style = [], style_phrases(root)
    tree = spec_text.scope_tree(root)
    named = lambda rel: tree.scope_naming(rel)  # noqa: E731
    if style is None:
        out.append((FINISHED_STYLE_FILE, 0, "missing records", "no records of a finished spec's drafting residue to read the specs against"))
    for f in md_files(root) if style else []:
        rel = f.relative_to(root).as_posix()
        if spec_text.SPECS not in tree.scopes_of(rel) or named(rel) == spec_text.CANON_SPECS or rel == SPECS_AGENTS or rel.startswith(STYLE_RULE_DIR):
            continue
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            m = style.search(line)
            if m:
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, "a phrase that may be drafting residue", line[a:b].strip()))
    instructions = [root / "AGENTS.md", root / SPECS_AGENTS]
    for name in skill_dirs(root):
        base = root / ".ai/skills" / name
        if base.is_dir():
            instructions += sorted(p for p in base.rglob("*") if p.suffix in {".md"} | SCRIPT_SUFFIXES)
    instructions += test_scripts(root)
    for f in instructions:
        if not f.exists():
            continue
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(read(f).split("\n"), 1):
            m = VENDOR_NAMES.search(line)
            if m and not line.startswith("VENDOR_NAMES"):
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, "a line naming a vendor, model or tool", line[a:b].strip()))
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        if named(rel) == SKILLS:
            continue
        for n, s in long_sentences(read(f)):
            out.append((rel, n, "a long sentence of chained clauses, which may need a second read", s.strip()))
        if CORE_CANON in tree.sub_scopes_of(rel, spec_text.CANON_SPECS):
            for n, path in application_paths(read(f)):
                out.append((rel, n, "a path into the application specs, which may be an example from inside the house", path))
    return out


def glossary_candidates(root):
    """-> list of (path, line, kind, context), for the Glossary terms audit: a line outside the
    glossary where a term or one of its other names seems to be defined. Places to read."""
    from spec_checks import GLOSSARY, glossary_terms, md_files, read, strip_fences
    got, out = glossary_terms(root), []
    if got is None:
        return out
    names = set()
    for _, term, _, others, _, _, _ in got[1]:
        names.update([term] + others)
    alt = "|".join(sorted((r'\s+'.join(map(re.escape, x.split())) for x in names), key=len, reverse=True))
    name = rf"(?:{alt})s?"
    # A definition equates the term with a kind, "A field is a key-value pair", or glosses it
    # in apposition, "Spec of Record, the methodology"; "is written" or "is missing" states a rule
    # about the term instead, and a term after an article or a comma is an item in a list.
    defining = re.compile(
        rf"(?:(?:^|[.!?:]\s+|\|\s*)|\b(?:a|an|the)\s+){name}\b(?:\s*\([^)]*\)|\s*{constructs.CODE_SPAN.pattern})?"
        rf"\s+(?:(?:is|are)\s+(?:a|an|the|one|what|where|how)\b|means\b|names\s+\w)"
        rf"|(?<!\ba\s)(?<!\ban\s)(?<!\bthe\s)(?<!,\s)\b{name},\s+(?:a|an|the)\b", re.I)
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        if rel == GLOSSARY:
            continue
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            m = defining.search(line)
            if m:
                a, b = max(0, m.start() - 40), min(len(line), m.end() + 60)
                out.append((rel, n, "a glossary term that may be defined here", line[a:b].strip()))
    return out


def candidates(root):
    """-> list of (path, line, pattern, context), for the Ordinals and counts audit."""
    from spec_checks import (
        CANDIDATE, NUMBERED_COMMENT, SCRIPT_SUFFIXES, _NUM, md_files, read, reading, script_lines,
        skill_dirs, strip_fences, test_scripts
    )
    out = []

    def scan(rel, n, line, patterns):
        for name, rx in patterns:
            m = rx.search(line)
            if m:
                s, e = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, name, line[s:e].strip()))

    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        text = read(f)
        md = strip_fences(text).split("\n")
        heads = {h.line for h in reading.headings(text)}
        for n, line in enumerate(md, 1):
            if n < len(md) and md[n].strip() and n not in heads:
                # a count wrapped onto the next line: add that line's opening words
                line = line + " " + " ".join(md[n].split()[:3])
            patterns = CANDIDATE + ([("count in a heading", re.compile(rf"\b{_NUM}\b|\d", re.I))]
                                    if n in heads else [])
            scan(rel, n, line, patterns)
    scripts = [f for n in skill_dirs(root) if (root / ".ai/skills" / n).is_dir()
               for f in sorted((root / ".ai/skills" / n).rglob("*")) if f.suffix in SCRIPT_SUFFIXES] + test_scripts(root)
    for f in scripts:
        rel = f.relative_to(root).as_posix()
        lines = script_lines(f)
        for k, (n, line) in enumerate(lines):
            # a count wrapped onto the next line, "three" then "config.yaml files"
            nxt = " " + lines[k + 1][1].strip() if k + 1 < len(lines) else ""
            scan(rel, n, line + nxt, CANDIDATE + [("numbered comment", NUMBERED_COMMENT)])
    return out


def direction_candidates(root):
    """-> list of (path, line, pattern, context): candidate lines pointing at other text by direction,
    for the Ordinals and counts audit."""
    from spec_checks import (
        DIRECTION, SCRIPT_SUFFIXES, md_files, read, script_lines, skill_dirs, strip_fences,
        test_scripts
    )
    out = []
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            m = DIRECTION.search(line)
            if m:
                s, e = max(0, m.start() - 60), min(len(line), m.end() + 40)
                out.append((rel, n, "pointed at by direction", line[s:e].strip()))
    for base in [root / ".ai/skills" / n for n in skill_dirs(root)] + [None]:
        for f in test_scripts(root) if base is None else sorted(base.rglob("*")) if base.is_dir() else []:
            if f.suffix in SCRIPT_SUFFIXES:
                for n, line in script_lines(f):
                    m = DIRECTION.search(line)
                    if m:
                        s, e = max(0, m.start() - 60), min(len(line), m.end() + 40)
                        out.append((f.relative_to(root).as_posix(), n, "pointed at by direction", line[s:e].strip()))
    return out


def skill_candidates(root):
    """Places to read in registered skills and their shared code: external imports, long sentences
    and application-specific paths. A project's other skills are outside this reading."""
    from spec_checks import SCRIPT_SUFFIXES, application_paths, long_sentences, read, registry
    out, names = [], set(registry(root)[0])
    base = root / ".ai/skills"
    stdlib = set(getattr(sys, "stdlib_module_names", ()))
    if not stdlib:
        out.append(("(this Python)", 0, "imports not checked", "sys.stdlib_module_names needs Python 3.10 or later"))
    # a skill's script may import its own helpers beside it and the code the skills share
    lib = {p.stem for p in (base / "lib").glob("*.py")} if (base / "lib").is_dir() else set()
    for n in sorted(names) + (["lib"] if lib else []):
        for py in sorted((base / n).rglob("*.py")):
            for k, line in enumerate(read(py).split("\n"), 1):
                m = re.match(r'^\s*(?:import\s+([A-Za-z_]\w*)|from\s+([A-Za-z_]\w*)[\w.]*\s+import\b)', line)
                mod = m and (m.group(1) or m.group(2))
                if mod and stdlib and mod not in stdlib and mod not in lib and not (py.parent / f"{mod}.py").exists():
                    out.append((py.relative_to(root).as_posix(), k, "import from outside the standard library", line.strip()))
    for n in sorted(names) + (["lib"] if lib else []):
        for f in sorted((base / n).rglob("*.md")):
            for k, s in long_sentences(read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a long sentence of chained clauses, which may need a second read", s.strip()))
            for k, path in application_paths(read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a path into the application specs, which may be an example from inside the house", path))
        for f in sorted(p for p in (base / n).rglob("*") if p.suffix in SCRIPT_SUFFIXES):
            for k, path in application_paths(read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a path into the application specs, which may be an example from inside the house", path))
    return out


def literal_candidates(root):
    """-> list of (path, line, kind, context), for the Markup audit.

    A backtick span naming no heading, field key, path, Spec of Record address, identifier or markup
    the project holds may be a name; an italic span of more than a few words may be stress
    that needs structure instead. Places to read, never findings.
    """
    from spec_checks import FIELD_KEYS, headings, md_files, read, reading, strip_fences
    known, out, fenced = set(FIELD_KEYS), [], []
    for f in md_files(root):
        text = read(f)
        known.update(title for _, title in headings(text))
        # a span written verbatim in a fenced example, a Gherkin keyword or a Mermaid
        # directive, is literal text the project itself shows
        fenced += [b.content + "\n" for b in reading.blocks(text) if b.closed]
    fenced_words = set(" ".join(fenced).split())
    fenced_text = "\n".join(fenced)
    literal = re.compile(r'[§/._*\[\]:=()<>#;~]|^-|^[a-z0-9-]+$')
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            for m in constructs.CODE_SPAN.finditer(line):
                span = m["text"]
                if span in known or literal.search(span) or span in fenced_words or span in fenced_text:
                    continue
                out.append((rel, n, "backtick span that may be a name", span))
            prose = constructs.CODE_SPAN.sub("", line)
            for m in re.finditer(r'(?<![*\w])\*(?!\*)([^*]+?)\*(?!\*)', prose):
                if len(m.group(1).split()) > 6:
                    out.append((rel, n, "italic span longer than a short phrase", m.group(1)[:80]))
    return out


# @canon-spec specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
def counterpart_candidates(text_of):
    """-> [(path, line, pattern, context)] for the Counterpart currency audit: each entry of a product file's
    technical-specs list naming a technical file that cites no section of that product file; and each product file a
    technical file cites a section of whose list does not name that technical file, at the first such citation."""
    from spec_checks import LAYER, _citations, technical_list
    listed = {path: technical_list(text) for path, text in text_of.items()}
    cites = {path: {} for path in text_of}  # each file it cites a section of: the line first doing so
    for path, text in text_of.items():
        for line, _, cited, _, _, _ in _citations(text, path):
            cites[path].setdefault(cited, line)
    return ([(path, line, "a technical file citing nothing back", named)
             for path, entries in listed.items() for line, named in entries if named in text_of and path not in cites[named]]
            + [(path, line, "a product file not naming this file", cited)
               for path in text_of if path.startswith(LAYER["technical"]) for cited, line in cites[path].items()
               if cited in text_of and cited.startswith(LAYER["product"]) and path not in {named for _, named in listed[cited]}])


def candidate_groups(root, subjects=None):
    """Return the ordered groups of places to read. A share needs only the checks and files it judges.
    Local methods still read their reference tables, scope declarations and the complete index walk.
    Methods comparing files or names across the project retain the whole operative tree."""
    from spec_checks import CLEAR_PROSE_FILE, FINISHED_STYLE_FILE, GLOSSARY, md_files, read
    groups = [
        ("Ordinals and counts audit: numbers", candidates, False, True),
        ("Markup audit", literal_candidates, False, False),
        ("Glossary terms audit", glossary_candidates, False, True),
        ("Finished style and Agent agnostic audits", style_and_agent_candidates, False, True),
        ("Finished style audit's reading of Clear Prose and of where a reference sits", voice_candidates, True, True),
        ("Skill form audit", skill_candidates, False, False),
        ("Ordinals and counts audit: text pointed at by direction", direction_candidates, False, True),
        ("Construct choice and form audit", None, False, False),
        ("Counterpart currency audit", counterpart_candidates, False, False),
    ]
    selected = []
    for title, collect, counted, local in groups:
        heading = "Candidates for the " + title + ("," if ":" in title else ":") + " places to read, not findings"
        if subjects is None or any(check in heading for check in subjects):
            selected.append((heading, collect, counted, local))
    if not selected:
        return []
    paths = None
    if subjects is not None and all(local for _, _, _, local in selected):
        paths = {spec_text.REGISTRY, CLEAR_PROSE_FILE, FINISHED_STYLE_FILE, GLOSSARY, code_checks.STACK}
        for files in subjects.values():
            paths.update(files)
    tree = candidate_tree(root, paths)
    text_of, result = None, []
    for heading, collect, counted, _ in selected:
        if collect in (None, counterpart_candidates):
            if text_of is None:
                text_of = {f.relative_to(tree).as_posix(): read(f) for f in md_files(tree)}
            rows = collect(text_of) if collect else constructs.run_checks(text_of)[2]
        else:
            rows = collect(tree)
        if subjects is not None:
            wanted = {path for check, files in subjects.items() if check in heading for path in files}
            rows = [row for row in rows if row[0] in wanted]
        result.append((heading, spec_text.reached(tree, rows, 0), counted))
    return result


def operative_files(root, committed=False):
    """-> [path from the root] of every operative file, as the files stand or, committed, as the last commit holds
    them, listed with no search run and no index opened: nothing the search requires is asked for, but git for the
    committed files, the search stopping as `committed_tree` has it where they cannot be read."""
    root = Path(root).resolve()
    return listed(committed_tree(root)[1] if committed else root, root, spec_text.OPERATIVE)


def fixture_files(root, committed=False):
    """-> [path from the root] of every fixture file, as the files stand or, committed, as the last commit holds them,
    listed as `operative_files` lists the operative files."""
    root = Path(root).resolve()
    return listed(committed_tree(root)[1] if committed else root, root, spec_text.FIXTURE)


def comparable_counts(text):
    """Explicit cardinals keyed by the counted noun and the action in their sentence."""
    numbers = "zero one two three four five six seven eight nine ten".split()
    counts = collections.defaultdict(set)
    for sentence in re.split(r"[.!?;]", text.lower()):
        for match in re.finditer(r"\b(\d+|" + "|".join(numbers) + r")\s+([a-z]+)\b", sentence):
            value, noun = match.groups()
            others = set(stems(sentence[:match.start()] + " " + sentence[match.end():]))
            counts[noun.rstrip("s")].add((int(value) if value.isdigit() else numbers.index(value), frozenset(others)))
    return counts


def prerequisite_roles(text):
    """Subjects explicitly waived as prerequisites, and existing subjects governed by a rule."""
    waived = re.findall(r"\bno\s+(\w+)\s+(?:is|was|will be)\s+(?:needed|required|necessary)\b", text, re.I)
    governed = re.findall(r"(?:^|[.!?]\s+)(?:a|an|each|every|the)\s+(\w+)\b", text, re.I)
    return {s for word in waived for s in stems(word)}, {s for word in governed for s in stems(word)}


_KEPT_SCORES = {}


class PassageScores:
    """Query evidence for distinct passage and sentence views in the permitted files, and the views standing nearest
    a vector. What the files alone decide, the views, their vectors, the reference links and each view's background,
    is read once and kept by the process while the files stand, since the serving process opens a search for each
    call. Only how near each view stands to what was asked is worked out at each search."""

    def __init__(self, engine, narrowed, units):
        import numpy as np
        self.np = np
        self.engine = engine
        kept = _KEPT_SCORES  # one state at a time: the last index, target, snapshot and narrowing asked
        state = (str(engine.root), str(engine.scratch), engine.target, engine.commit, engine.snapshot_code(), repr(narrowed))
        if kept.get("state") != state:
            self._read(narrowed)
            self._backgrounds()
            self._citation_links()
            kept.clear()  # replaced only once all three are read, so a reading that fails keeps nothing half read
            kept.update(state=state, held={k: v for k, v in vars(self).items() if k not in ("np", "engine")})
        vars(self).update(kept["held"])
        queries = np.stack([np.frombuffer(raw, dtype="<f4") for group in units for _, raw in group])
        self.similarity = np.einsum("vf,qf->vq", self.matrix, queries).max(axis=1)

    def _read(self, narrowed):
        np, engine = self.np, self.engine
        self.texts, self.views, self.sections = {}, {}, collections.defaultdict(list)
        self.locations = {}
        self.edges = collections.defaultdict(set)
        vectors = []
        starts = []
        sentence_views, sentence_starts, self.sentence_pids = [], [], []
        rows = engine.db.execute("""
            select p.id, f.path, p.lineage, p.line_start, p.line_end, p.text, e.vector
            from files f join passages p on p.sha=f.sha join embeddings e on e.text_sha=p.text_sha
            order by p.id, f.path""")
        for pid, path, section, first, last, text, vector in rows:
            if not engine._within(path, narrowed):
                continue
            self.sections[path, section].append((pid, first, last))
            if pid in self.views:
                continue
            starts.append(len(vectors))
            self.texts[pid] = text
            self.locations[pid] = (path, first, last, text)
            views = self.views[pid] = {text: len(vectors)}
            vectors.append(np.frombuffer(vector, dtype="<f4"))
            first_sentence = len(sentence_views)
            for part, raw in engine.db.execute("""
                    select s.text, e.vector from sentences s join embeddings e on e.text_sha=s.text_sha
                    where s.pid=? order by s.id""", (pid,)):
                if part not in views:
                    views[part] = len(vectors)
                    vectors.append(np.frombuffer(raw, dtype="<f4"))
                sentence_views.append(views[part])
            if len(sentence_views) > first_sentence:
                sentence_starts.append(first_sentence)
                self.sentence_pids.append(pid)
        self.starts = np.array(starts, dtype=int)
        self.pids = list(self.views)
        self.sentence_views, self.sentence_starts = np.array(sentence_views, dtype=int), np.array(sentence_starts, dtype=int)
        self.matrix = np.asarray(vectors, dtype=np.float32).reshape(-1, DIMENSIONS)

    def _citation_links(self):
        """Bind explicit applications to individual provisions. Ambiguous or routing references keep their words."""
        stop = set(stems("a an as at be by for from has have in is it of on or that the their this to what which with who"))

        @functools.lru_cache(maxsize=4096)
        def vocabulary(text):
            return set(stems(text)) - stop

        def identified(choices, anchor, context):
            words = vocabulary(anchor)
            ranked = []
            for pid, text in choices:
                shared = len(words & vocabulary(text))
                if shared and text in self.views[pid]:
                    similarity = float(self.matrix[self.views[pid][text]] @ context)
                    ranked.append((shared + similarity, pid, text))
            ranked.sort(reverse=True)
            if ranked and (len(ranked) == 1 or ranked[0][0] > ranked[1][0] + 0.02):
                return ranked[0][1:]
            return None

        @functools.lru_cache(maxsize=4096)
        def provisions(pid):
            # Even an ineligible clause prevents treating a multi-rule paragraph as a unique provision.
            return [(pid, part.strip()) for part in re.split(r"(?<=[.?!;:])\s+", self.texts[pid]) if part.strip()]

        rows = self.engine.db.execute("""
            select f.path, c.host, c.line, c.written, c.path, c.lineage, c.key
            from citations c join files f on c.sha=f.sha where c.form='citation' and c.fenced=0""")
        for path, section, line, written, target, lineage, key in rows:
            local = self.sections.get((path, section), ())
            remote = self.sections.get((target or path, lineage), ())
            if not local or not remote:
                continue
            if key:
                parts = self.engine.db.execute("""
                    select part.line_start, part.line_end from parts part join files f on f.sha=part.sha
                    where f.path=? and part.lineage=? and part.key=?""", (target or path, lineage, key)).fetchall()
                remote = [(p, a, b) for p, a, b in remote if any(lo <= a and b <= hi for lo, hi in parts)]
            for i, (pid, first, last) in enumerate(local):
                if not first <= line <= last:
                    continue
                local_clauses = provisions(pid)
                for index, (_, clause) in enumerate(local_clauses):
                    before, mark, after = clause.partition(written)
                    if not mark:
                        continue
                    inline = re.search(r",?\s+(?:as|under|pursuant to|in accordance with)\s*$", before, re.I)
                    back = re.match(r"^What (.+?) (?:is|are) (?:set out|described|defined|specified) in\s*$", before, re.I)
                    named = re.match(r"^(?:this|that|these|those|the preceding)\s+(.+?)\s+(?:is|are)\s+"
                                     r"(?:set out|described|defined|specified|governed|required)\s+(?:in|by|under)\s*$",
                                     before, re.I)
                    obligation = re.search(r"\b(?:must|shall|is required to|may only)\b", before, re.I)
                    directs = re.search(r"\b(?:see|consult|refer to|look up)\b|\bread\s*$|"
                                        r"\bread\b[^.;!?]*\b(?:manual|procedure|guide|section|rule|policy)\b", before, re.I)
                    if directs:
                        continue
                    context = self.matrix[self.views[pid].get(clause, self.views[pid][self.texts[pid]])]
                    if (back or named) and (index or (i and local[i-1][2] < first)):
                        anchor, gloss = (back or named)[1], None
                        previous_clauses = local_clauses[:index] if index else provisions(local[i-1][0])
                        local_span = None
                        if named:
                            subject = vocabulary(anchor) - vocabulary("rule requirement action provision obligation")
                            antecedents = [(p, s) for p, s in previous_clauses if subject & vocabulary(s)]
                            if len(antecedents) != 1:
                                continue
                            local_span = antecedents[0]
                            anchor = local_span[1]
                    elif inline and not (back or named):
                        anchor = before[:inline.start()]
                        gloss = re.match(r"\s*has (.+?) (?:dealt with|handled|stated|defined)\b", after, re.I)
                        local_span = (pid, clause)
                    elif obligation and not after.strip(" ).,;"):
                        anchor, gloss = before, None
                        local_span = (pid, clause)
                    else:
                        continue
                    choices = [choice for rp, _, _ in remote for choice in provisions(rp)]
                    other = identified(choices, gloss[1] if gloss else anchor, context)
                    if back and other and other[1] in self.views[other[0]]:
                        # The back-reference identifies the provision. Use its meaning to
                        # distinguish the action it explains from neighboring statements.
                        target_vector = self.matrix[self.views[other[0]][other[1]]]
                        matches = sorted(((float(self.matrix[self.views[p][s]] @ (target_vector + context)), p, s)
                                          for p, s in previous_clauses if s in self.views[p]), reverse=True)
                        if matches and (len(matches) == 1 or matches[0][0] > matches[1][0] + 0.02):
                            local_span = matches[0][1:]
                    if local_span and other and local_span[0] != other[0]:
                        for left, right in ((local_span, other), (other, local_span)):
                            if left[1] in self.views[left[0]] and right[1] in self.views[right[0]]:
                                self.edges[left[0]].add((left[1], right[0], right[1]))

    def _backgrounds(self):
        """Each view's background, how near the ten other passages nearest it stand: decided by the files alone, so
        worked out for every view at once, a block of views at a time."""
        np = self.np
        passages = len(self.starts)
        k = min(10, passages - 1)
        self.background = np.zeros(len(self.matrix), dtype=np.float32)
        if not k:
            return
        owner = np.searchsorted(self.starts, np.arange(len(self.matrix)), side="right") - 1
        for first in range(0, len(self.matrix), 512):
            block = slice(first, min(first + 512, len(self.matrix)))
            nearby = np.maximum.reduceat(self.matrix[block] @ self.matrix.T, self.starts, axis=1)
            nearby[np.arange(nearby.shape[0]), owner[block]] = -np.inf
            self.background[block] = np.partition(nearby, -k, axis=1)[:, -k:].mean(axis=1)

    def nearest(self, vector):
        """-> (the passages in the order their own vectors stand nearest a vector, the passages in the order their
        nearest sentences do), read from the vectors kept, which hold every passage and sentence of the files."""
        np = self.np
        near = self.matrix @ np.frombuffer(vector, dtype="<f4")
        by_passage = [self.pids[i] for i in np.argsort(-near[self.starts], kind="stable")]
        if not len(self.sentence_starts):
            return by_passage, []
        best = np.maximum.reduceat(near[self.sentence_views], self.sentence_starts)
        return by_passage, [self.sentence_pids[i] for i in np.argsort(-best, kind="stable")]

    def evidence(self, pid, view):
        at = self.views[pid][view]
        return 2 * self.similarity[at] - self.background[at]

    def order(self, candidates, query):
        eligible = set(candidates)
        eligible.update(other for pid in candidates for _, other, _ in self.edges.get(pid, ()))
        wanted = comparable_counts(query)
        waived, governed = prerequisite_roles(query)

        def key(pid):
            direct, matched = max((self.evidence(pid, view), view) for view in self.views[pid])
            score = 2 * direct
            for local, other, remote in self.edges.get(pid, ()):
                if other in eligible:
                    score = max(score, self.evidence(pid, local) + self.evidence(other, remote))
            held = comparable_counts(matched) if wanted else {}
            conflict = any(v != w and len(a & b) >= 2 and not any(w == n for n, _ in held[noun])
                           for noun in wanted.keys() & held.keys() for w, a in wanted[noun] for v, b in held[noun])
            other_waived, other_governed = prerequisite_roles(matched)
            different_role = (governed & other_waived) | (waived & other_governed)
            return conflict or bool(different_role), -score, self.locations[pid]

        return sorted(eligible, key=key)


class Search:
    """The search over one project and one target. `Search(root)` checks everything the search requires, then brings
    the index up to date for the operative files as they stand. `target` names another: COMMITTED_OPERATIVE, the
    operative files as `commit` held them, the last commit unless one is named; CURRENT_FIXTURE and COMMITTED_FIXTURE,
    the fixture files the same two ways; or WORKING, the working files under `paths`, which that target requires. It
    opens the index of the kind of durable file its target reads, which holds no file of the other kind, so nothing it
    answers rests on one. `cover`, given by a test, names the files to cover in place of the canon's listing, each
    still told for its kind by where it stands. `locked` has it hold the search lock of its scratch space, taken once
    it has passed its checks of what it requires and of the commit it was given, until it is closed (`close`), as a
    search run in its asker's process does (`Local`)."""

    def __init__(self, root, cover=None, scratch=None, quiet=False, target=CURRENT_OPERATIVE, commit=None, paths=None,
                 verify_contents=False, locked=False):
        self.root = Path(root).resolve()
        self.verify_contents, self.db, self._lock = verify_contents, None, None
        check_requirements(self.root)
        if target not in TARGETS:
            raise ValueError(f"no target `{target}`: a target is one of {', '.join(TARGETS)}")
        if commit and target not in OF_A_COMMIT:
            raise ValueError(f"a commit is named for a search of `{COMMITTED_OPERATIVE}` or of `{COMMITTED_FIXTURE}` alone, and this one is of `{target}`")
        self.target, self.commit, self.tree, self.paths = target, None, None, self._narrow(paths)
        # the kind of durable file whose index the search reads: its target's, and the operative files' for a search
        # of the working files, which reads what its places name against them
        self.kind = DURABLE_KIND.get(target, spec_text.OPERATIVE)
        # whether its asker named the commit: a search naming none reads the last commit, and its result says so
        self.named = bool(commit)
        self.computed, self._codes = 0, {}
        if target == WORKING:
            if not self.paths:
                raise ValueError(f"a search of `{WORKING}` answers over the paths it is given and is given none: name them with --paths")
            for p in self.paths:
                if not spec_text.is_working_file(p):
                    raise ValueError(f"`{p}` is no working file: a search of `{WORKING}` covers paths under " + ", ".join(f"`{w}`" for w in working_files()) + " alone")
        if target in OF_A_COMMIT:
            # asked before anything is read or written, so a search that cannot be answered leaves nothing behind
            self.commit, self.tree = committed_tree(self.root, commit)
        self.scratch = Path(scratch) if scratch else self.root / SCRATCH
        self.cover, self.quiet, self.embedder = cover, quiet, None
        self.read_count, self.built, self.seconds, self._lineages, self.repeated = 0, False, 0.0, {}, set()
        self.scratch.mkdir(parents=True, exist_ok=True)
        if locked:
            self._lock = FileLock(self.scratch / SEARCH_LOCK)
            self._lock.take()
        try:
            self.db = self._open()
            self.update()
        except BaseException:
            self.close()
            raise

    def close(self):
        """Close the index, and free the search lock where the search holds it, so the search holds no file of the
        scratch space open."""
        if self.db is not None:
            self.db.close()
        if self._lock is not None:
            self._lock.free()
            self._lock = None

    # -- the files a search covers

    def covered(self, target=None):
        """-> [path from the root] of every file a target holds, the search's own unless another is named. A target of
        the durable files holds the files of its kind alone, the operative files or the fixture files, as `listed`
        gives them: as they stand, read from the folders with no version control asked, or as the commit held them,
        the scope's listing and the stack read from the commit too. The working files are those under the paths the
        search was given. A cache a tool leaves among them is not listed."""
        target = target or self.target
        if target == WORKING:
            return self._working(self.paths)
        tree, kind = self.tree if target in OF_A_COMMIT else self.root, DURABLE_KIND[target]
        if self.cover is not None:
            return sorted(f for f in self.cover if spec_text.durable_kind(f) == kind and (target not in OF_A_COMMIT or (tree / f).is_file()))
        return listed(tree, self.root, kind, explore=True)

    def _working(self, paths):
        """-> [path from the root] of every working file under the paths given, as they stand."""
        found = set()
        for p in paths:
            base = self.root / p
            found.update([p] if base.is_file() else self._under(base) if base.is_dir() else [])
        # the search's own index, and its serving process's folder, are no place a search reads
        own = (SCRATCH + "/", PROCESS + "/")
        return sorted(f for f in found if not f.startswith(own) and (self.cover is None or f in self.cover))

    def _under(self, base):
        return under(base, self.root)

    # -- the index

    def _open(self):
        """-> the index of the kind of durable file the search reads, opened, and made where it is new or its form or
        its model is another's. Every table a search reads, a ranking's words and vectors among them, holds the
        content of that index's files alone."""
        import sqlite_vec
        db = sqlite3.connect(self.scratch / INDEX[self.kind])
        # kept in write-ahead mode, so a process reading the index beside the search writing it, as a comparison's
        # seeding copies it, holds none of its writes back and is held back by none
        db.execute("pragma journal_mode=wal")
        db.enable_load_extension(True)
        sqlite_vec.load(db)
        db.enable_load_extension(False)
        db.execute("create table if not exists meta(key text primary key, value text)")
        row = db.execute("select value from meta where key='schema'").fetchone()
        if not row or row[0] != SCHEMA + "/" + MODEL:
            for (name,) in db.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%' and name != 'meta'").fetchall():
                try:
                    db.execute(f"drop table if exists {name}")
                except sqlite3.OperationalError:
                    pass
            db.executescript(f"""
                create table placed(target text, path text, sha text, size integer, mtime_ns integer, stamp text, primary key(target, path));
                create table contents(sha text primary key, kind text, language text, note text, uses_parser integer);
                create table lines(sha text, n integer, text text, stands text, primary key(sha, n));
                create table parts(sha text, lineage text, key text, line_start integer, line_end integer);
                create index parts_sha on parts(sha, lineage);
                create virtual table terms using fts5(norm, sha unindexed, n unindexed, tokenize='porter unicode61');
                create virtual table term_pairs using fts5(norm, sha unindexed, n unindexed, tokenize='porter unicode61');
                create table headings(sha text, lineage text, occurrence integer, level integer, line integer, own_end integer, subtree_end integer);
                create table citations(sha text, line integer, host text, form text, fenced integer, written text, path text, lineage text, key text, unit text);
                create table units(sha text, name text, kind text, line_start integer, line_end integer);
                create table structures(sha text, structure text, name text, unit text, line integer);
                create table passages(id integer primary key, sha text, lineage text, line_start integer, line_end integer, text text, text_sha text);
                create virtual table passage_terms using fts5(norm, pid unindexed, tokenize='porter unicode61');
                create table embeddings(text_sha text primary key, vector blob);
                create virtual table passage_vectors using vec0(embedding float[{DIMENSIONS}] distance_metric=cosine);
                create table sentences(id integer primary key, sha text, pid integer, text text, text_sha text);
                create virtual table sentence_terms using fts5(norm, pid unindexed, tokenize='porter unicode61');
                create virtual table sentence_vectors using vec0(embedding float[{DIMENSIONS}] distance_metric=cosine);
                create index sentences_sha on sentences(sha);
                create index sentences_pid on sentences(pid);
                create index sentences_text on sentences(text_sha);
                create index placed_sha on placed(sha);
                create index headings_sha on headings(sha);
                create index citations_target on citations(path, lineage);
                create index citations_sha on citations(sha);
                create index structures_name on structures(name, structure);
                create index passages_sha on passages(sha);
                create index passages_text on passages(text_sha);
                create table term_rows(sha text, name text, first integer, last integer);
                create index term_rows_sha on term_rows(sha);
                create index units_sha on units(sha);
                create index structures_sha on structures(sha);
            """)
            db.execute("insert or replace into meta values('schema', ?)", (SCHEMA + "/" + MODEL,))
            db.commit()
            self.built = True
        # the answers the search kept, one to a question: what was asked, the snapshot code of the files it answered
        # over, the code of the search's own reading, and for a search of the working files the code of the operative
        # files as they stand (`kept_answer`)
        db.execute("create table if not exists answers(asked text primary key, snapshot text, reading text, operative text, held text)")
        # the index holds each target's files apart, which content stands at which path in each, and a search reads
        # its own target's alone: `files` is those, and `known` adds the operative files as they stand for a search of
        # the working files, which reads a place a working file names against them and gives no place among them
        known = (self.target, CURRENT_OPERATIVE) if self.target == WORKING else (self.target,)
        db.execute(f"create temp view files as select path, sha, size, mtime_ns from placed where target = '{self.target}'")
        db.execute("create temp view known as select path, sha from placed where target in (" + ", ".join(f"'{t}'" for t in known) + ")")
        return db

    def update(self):
        """Bring the index up to date for the search's target, and for the operative files as they stand where a search
        of the working files reads what its places name against them."""
        started = time.perf_counter()
        # the results an earlier version of the search wrote here, which nothing reads now, cleared as stale output
        shutil.rmtree(self.scratch / OLD_RESULTS, ignore_errors=True)
        if self.target == WORKING:
            self._bring(CURRENT_OPERATIVE)
        listed, _ = self._bring(self.target, own=True)
        self._codes.clear()
        self.db.commit()
        self.seconds = time.perf_counter() - started
        if not self.quiet:
            if self.built:
                print(f"index: built whole from {self.read_count} files in {self.seconds:.1f} seconds", file=sys.stderr)
            else:
                print(f"index: {listed} files covered, {self.read_count} read again, {self.seconds:.2f} seconds", file=sys.stderr)

    def _selection(self, paths, target, tree):
        base = tree or self.root
        manual = sorted(languages.manual(self.root)) if target == CURRENT_OPERATIVE else []
        declared = code_checks.stack_languages(base) if target in (CURRENT_OPERATIVE, COMMITTED_OPERATIVE) else []
        suffixes = sorted({Path(p).suffix.lower() for p in paths})
        field = "selection:" + target
        prior = self.db.execute("select value from meta where key=?", (field,)).fetchone()
        previous = json.loads(prior[0]) if prior else {}
        names = previous.get("names", {})
        identity = [own_reading(), str(languages.runtime.home()), languages.runtime.inventory(), manual, declared]
        if previous.get("identity") != identity or previous.get("suffixes") != suffixes:
            names = {ext: name for ext in suffixes if (name := languages.variant("source" + ext))}
        if target == self.target:
            # The search can index its own tooling without making it an application dependency.
            possible = (path for path in paths if Path(path).suffix.lower() in names)
            observed = {names[Path(path).suffix.lower()] for path in languages.application_paths(base, possible)}
            self.selected_languages = observed | set(manual) | set(declared)
        state = {"identity": identity, "suffixes": suffixes, "names": names}
        cache = languages.pack()
        folder = Path(cache.cache_dir())
        files = []
        for file in sorted(folder.glob("*")):
            try:
                stat = file.stat()
            except FileNotFoundError:
                continue  # Concurrent setup replaced the entry. The next refresh sees its final state.
            files.append([file.name, stat.st_size, stat.st_mtime_ns])
        state["cache"] = files
        state["available"] = cache.downloaded_languages()
        # A permission change need not touch the grammar file. Recheck the bindings
        # actually used by this target, including failures, before reusing answers.
        prior_reads = self.db.execute(
            "select distinct c.language, c.note like '%parser unavailable%' from contents c "
            "join placed f on f.sha=c.sha where f.target=? and c.uses_parser=1", (target,))
        if previous.get("cache") != files:
            compiled_queries.cache_clear()
            _PARSERS.clear()
        changed = False
        for language, failed in prior_reads:
            _PARSERS.pop(languages.canonical(language), None)
            try:
                tree_sitter_parser(language)
                blocked = False
            except Exception:
                blocked = True
            changed |= bool(failed) != blocked
        if changed:
            compiled_queries.cache_clear()
        state["retry"] = previous.get("retry", 0) + changed
        encoded = json.dumps(state, sort_keys=True)
        if not prior or prior[0] != encoded:
            self.db.execute("insert or replace into meta values(?,?)", (field, encoded))
        digest = hashlib.sha256(encoded.encode()).hexdigest()
        return {ext: name + digest for ext, name in names.items()}

    def _bring(self, target, own=False):
        """Bring one target's files up to date -> whether any changed, with the count listed where `own`. A file as it
        stands is read only where its size or the time it was changed differs from what the index holds, and a
        commit's only where git's own name for its content does. A content is parsed only where it is new to the
        index. A working file the search in hand was not given keeps its content in the index, held apart, so a search
        given it again reads it only where it changed."""
        db, tree = self.db, self.tree if target in OF_A_COMMIT else None
        listed, left, read, moved = self.covered(target), set(), 0, False
        evidence = self._selection(listed, target, tree)
        sources = (WORKING, HELD) if target == WORKING else (target,)
        held = {}
        for source in sources:
            for p, sha, size, mtime, stamp in db.execute("select path, sha, size, mtime_ns, stamp from placed where target=?", (source,)):
                held[p] = (sha, size, mtime, stamp, source)
        stack = code_checks.code_roots(tree or self.root) if self.cover is None else None
        self._roots = stack[0] if stack else []
        # Keep the source snapshot independent of the interpretation of identical bytes.
        for rel in listed:
            was = held.get(rel)
            suffix = Path(rel).suffix.lower()
            variant = "test definition" if suffix in languages.TEST_DEFINITIONS else evidence.get(suffix, "")
            key = hashlib.sha256((rel + "\0" + variant).encode()).hexdigest() if variant else ""
            if tree is not None:
                stamp, size, mtime = tree.store["files"][rel], 0, 0
                same = was and was[3] == stamp
            else:
                try:
                    stat = (self.root / rel).stat()
                except OSError:
                    continue
                stamp, size, mtime = "", stat.st_size, stat.st_mtime_ns
                same = was and was[1] == size and was[2] == mtime
                if same and self.verify_contents:
                    data = (self.root / rel).read_bytes()
                    same = hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() == was[0][:64]
            if same and was[0][64:] == key:
                if was[4] != target:
                    db.execute("update placed set target=? where target=? and path=?", (target, was[4], rel))
                    moved = True
                continue
            data = ((tree if tree is not None else self.root) / rel).read_bytes()  # a commit's files are held already
            read += 1
            sha = hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() + key
            if not db.execute("select 1 from contents where sha=?", (sha,)).fetchone():
                self._index(sha, rel, data)
            if was:
                left.add(was[0])
                db.execute("delete from placed where target=? and path=?", (was[4], rel))
            db.execute("insert or replace into placed values(?,?,?,?,?,?)", (target, rel, sha, size, mtime, stamp))
        gone = set(held) - set(listed)
        for p in gone:
            if target == WORKING and (self.root / p).is_file():
                if held[p][4] != HELD:
                    db.execute("update placed set target=? where target=? and path=?", (HELD, WORKING, p))
                    moved = True
                continue
            left.add(held[p][0])
            db.execute("delete from placed where target=? and path=?", (held[p][4], p))
        gone = {p for p in gone if not (target == WORKING and (self.root / p).is_file())}
        self.read_count += read
        if read or gone:
            # only the content a changed or removed file held is looked at again, so this costs what changed; no
            # vector is computed here, since only a search by meaning reads one (`_embed_missing`)
            for sha in left:
                if not db.execute("select 1 from placed where sha=? limit 1", (sha,)).fetchone():
                    self._drop(sha)
        changed = bool(read or gone or moved)
        return (len(listed), changed) if own else changed

    def _drop(self, sha):
        """Take out of the index what one content gave, no file holding that content any more."""
        db = self.db
        passages = db.execute("select id, text_sha from passages where sha=?", (sha,)).fetchall()
        parts = db.execute("select id, text_sha from sentences where sha=?", (sha,)).fetchall()
        db.executemany("delete from passage_vectors where rowid=?", [(pid,) for pid, _ in passages])
        db.executemany("delete from passage_terms where rowid=?", [(pid,) for pid, _ in passages])
        db.executemany("delete from sentence_vectors where rowid=?", [(sid,) for sid, _ in parts])
        db.executemany("delete from sentence_terms where rowid=?", [(sid,) for sid, _ in parts])
        for name, first, last in db.execute("select name, first, last from term_rows where sha=?", (sha,)).fetchall():
            db.execute(f"delete from {name} where rowid between ? and ?", (first, last))
        for table in ("contents", "lines", "parts", "term_rows", "headings", "citations", "units", "structures", "passages", "sentences"):
            db.execute(f"delete from {table} where sha=?", (sha,))
        db.executemany("delete from embeddings where text_sha=? and not exists (select 1 from passages where text_sha=?) and not exists (select 1 from sentences where text_sha=?)",
                       [(ts, ts, ts) for ts in {ts for _, ts in passages + parts}])

    def _terms(self, name, sha, rows):
        """Index the words of a content's lines under row numbers of its own run, kept so the rows are found again by
        their numbers when the content leaves the index."""
        db = self.db
        first = (db.execute("select value from meta where key=?", (name,)).fetchone() or ("0",))[0]
        first = int(first) + 1
        db.executemany(f"insert into {name}(rowid, norm, sha, n) values(?,?,?,?)", [(first + i, norm, sha, n) for i, (norm, n) in enumerate(rows)])
        if rows:
            db.execute("insert into term_rows values(?,?,?,?)", (sha, name, first, first + len(rows) - 1))
            db.execute("insert or replace into meta values(?,?)", (name, str(first + len(rows) - 1)))

    def _index(self, sha, rel, data):
        db, suffix, stem = self.db, Path(rel).suffix.lower(), Path(rel).stem
        try:
            text = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            db.execute("insert into contents values(?,?,?,?,0)", (sha, "binary", "", "it is no text, and nothing in it is searched"))
            return
        lines = text.split("\n")
        kind, language, note, stands = "text", "", "", [""] * len(lines)
        uses_parser = False
        if suffix == ".md":
            kind = "markdown"
            plain = strip_links(text)
            rows = markdown_lines(plain)
            stands = [STANDS.get(ln.stands_in, "") for ln in reading.lines(plain)]
            heads = markdown_headings(rows)
            db.executemany("insert into headings values(?,?,?,?,?,?,?)", [(sha,) + h for h in heads])
            db.executemany("insert into parts values(?,?,?,?,?)", [(sha,) + p for p in markdown_parts([r[0] for r in rows], [r[1] for r in rows], heads)])
            db.executemany("insert into citations values(?,?,?,?,?,?,?,?,?,'')", [(sha,) + c for c in markdown_citations(rows, heads)])
            db.executemany("insert into passages(sha, lineage, line_start, line_end, text, text_sha) values(?,?,?,?,?,?)",
                           [(sha, p[0], p[1], p[2], p[3], hashlib.sha256(p[3].encode()).hexdigest()) for p in markdown_passages(rows, heads)])
        elif suffix in languages.TEST_DEFINITIONS:
            # Step implementations are indexed in their own programming language.
            kind = "text"
        elif suffix in languages.CODE or suffix in NO_UNITS or self._is_code(rel) or languages.variant(rel):
            kind, language = "code", LANGUAGES.get(suffix) or languages.variant(rel) or ""
            comments = None
            if language:
                (units, structures, note, comments), uses_parser = indexed_units(text, stem, language)
            else:
                units, structures = [(stem, "file", 1, len(lines))], []
                note = (f"{NO_UNITS[suffix]} has no units, so the file is one unit and no structure is searched in it" if suffix in NO_UNITS
                        else f"the search has no parser for a {suffix or 'file of this kind'} file, so the file is one unit and no structure is searched in it")
            db.executemany("insert into units values(?,?,?,?,?)", [(sha,) + u for u in units])
            db.executemany("insert into structures values(?,?,?,?,?)", [(sha,) + s for s in structures])
            for line, written, path, lineage, key in comment_annotations(lines):
                if comments is not None and line not in comments:
                    continue
                db.execute("insert into citations values(?,?,?,?,?,?,?,?,?,?)", (sha, line, "", "annotation", 0, written, path, lineage, key, unit_covered(units, comments, lines, line)))
            if language == "python":
                try:
                    for node in ast.walk(ast.parse(text)):
                        doc = ast.get_docstring(node) if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) else None
                        for piece in split_passage(squeeze(doc)) if doc else []:
                            first = getattr(node, "lineno", 1)
                            db.execute("insert into passages(sha, lineage, line_start, line_end, text, text_sha) values(?,?,?,?,?,?)",
                                       (sha, "", first, first + doc.count("\n") + 1, piece, hashlib.sha256(piece.encode()).hexdigest()))
                except (SyntaxError, ValueError):
                    pass
        db.execute("insert into contents values(?,?,?,?,?)", (sha, kind, language, note, uses_parser))
        db.executemany("insert into lines values(?,?,?,?)", [(sha, i + 1, line, stands[i] if i < len(stands) else "") for i, line in enumerate(lines)])
        self._terms("terms", sha, [(normalize(line), i + 1) for i, line in enumerate(lines) if line.strip()])
        self._terms("term_pairs", sha, [(normalize(line + " " + lines[i + 1]), i + 1) for i, line in enumerate(lines[:-1]) if line.strip() and lines[i + 1].strip()])
        held = db.execute("select id, text from passages where sha=?", (sha,)).fetchall()
        db.executemany("insert into passage_terms(rowid, norm, pid) values(?,?,?)", [(pid, normalize(t), pid) for pid, t in held])
        db.executemany("insert into sentences(sha, pid, text, text_sha) values(?,?,?,?)",
                       [(sha, pid, s, hashlib.sha256(s.encode()).hexdigest()) for pid, t in held for s in sentences(t)])
        db.executemany("insert into sentence_terms(rowid, norm, pid) values(?,?,?)",
                       [(sid, normalize(t), pid) for sid, pid, t in db.execute("select id, pid, text from sentences where sha=?", (sha,)).fetchall()])

    def _is_code(self, rel):
        if self.cover is not None:
            return Path(rel).suffix.lower() not in ("", ".txt")
        if self._roots is None:
            stack = code_checks.code_roots(self.root)
            self._roots = stack[0] if stack else []
        return rel.startswith(".ai/skills/") and "/scripts/" in rel or any(rel.startswith(r + "/") for r in self._roots)

    _roots = None

    def _embed(self, new):
        """Embed the passages and eligible sentences in new content, reusing each vector by text hash."""
        db, todo = self.db, {}
        for sha in new:
            for table in ("passages", "sentences"):
                for text, text_sha in db.execute(f"select text, text_sha from {table} where sha=? and text_sha not in (select text_sha from embeddings)", (sha,)):
                    todo[text_sha] = text
        # the model pads a batch to its longest text, and holds what a batch needs: texts of a like length are run
        # together, a few at a time, and each run's vectors are written before the next, so memory stays level
        ordered = sorted(todo.items(), key=lambda item: len(item[1]))
        for at in range(0, len(ordered), EMBED_RUN):
            run = ordered[at:at + EMBED_RUN]
            db.executemany("insert or replace into embeddings values(?,?)", list(zip([k for k, _ in run], self._vectors([v for _, v in run]))))
        for sha in new:
            db.execute("insert into passage_vectors(rowid, embedding) select p.id, e.vector from passages p join embeddings e on e.text_sha = p.text_sha"
                       " where p.sha=? and p.id not in (select rowid from passage_vectors)", (sha,))
            db.execute("insert into sentence_vectors(rowid, embedding) select s.id, e.vector from sentences s join embeddings e on e.text_sha = s.text_sha"
                       " where s.sha=? and s.id not in (select rowid from sentence_vectors)", (sha,))

    def _embed_missing(self):
        """Give each passage and each sentence the index holds with no vector yet its vector, through `_embed`, so only
        a search by meaning computes one, and the vectors it writes are kept for every later search."""
        missing = [sha for (sha,) in self.db.execute(
            "select sha from passages where id not in (select rowid from passage_vectors)"
            " union select sha from sentences where id not in (select rowid from sentence_vectors)")]
        if missing:
            self._embed(missing)
            self.db.commit()

    def _vectors(self, texts):
        import sqlite_vec
        if self.embedder is None:
            self.embedder = embedder()
        return [sqlite_vec.serialize_float32([float(x) for x in v]) for v in self.embedder.embed(texts, batch_size=EMBED_BATCH)]

    # -- helpers the searches share

    def _narrow(self, narrowed):
        """-> the paths a search is narrowed to, a search of the working files being narrowed to the paths it was given
        where it names none narrower."""
        return [p.replace("\\", "/").strip("/") for p in narrowed or []] or list(getattr(self, "paths", []))

    def _within(self, path, narrowed):
        return not narrowed or any(path == n or path.startswith(n + "/") for n in narrowed)

    def _place(self, path, line, end=None):
        """-> a place to read: a Spec of Record address of the narrowest of a keyed part, a section or a file that holds every line
        from `line` to `end`, with those lines and what they all stand in. Where two headings of a file share a path,
        the path names what both hold, read together: a place under either is named by the path with its own lines, and
        the result notes that the path stands more than once and where, so its reader reads each."""
        end = line if end is None else end
        row = self.db.execute(
            "select h.lineage, f.sha from files f join headings h on h.sha = f.sha where f.path=? and h.line<=? and h.subtree_end>? and h.lineage != '' "
            "order by h.line desc limit 1", (path, line, end)).fetchone()
        lineage, key = (row[0] if row else ""), None
        if row:
            if self.db.execute("select count(*) from headings where sha=? and lineage=?", (row[1], lineage)).fetchone()[0] > 1:
                self.repeated.add((path, lineage))
            part = self.db.execute("select key from parts where sha=? and lineage=? and line_start<=? and line_end>=? order by line_end - line_start, line_start limit 1",
                                   (row[1], lineage, line, end)).fetchone()
            key = part[0] if part else None
        return Place(path, lineage, key, line, end, self._stands(path, line, end))

    def _stands(self, path, line, end):
        """-> what every line of a place that is not blank stands in, `table`, `heading` or `fenced block`, or '' where
        they stand in running text or in more than one."""
        found = {r[0] for r in self.db.execute("select distinct l.stands from files f join lines l on l.sha=f.sha where f.path=? and l.n between ? and ? and trim(l.text) != ''", (path, line, end))}
        return found.pop() if len(found) == 1 else ""

    def _finish(self, result):
        result.target = self.target
        result.commit, result.last_commit = (self.commit, None) if self.named else (None, self.commit)
        result.snapshot = self.snapshot_code()
        result.operative = self.snapshot_code(CURRENT_OPERATIVE) if self.target == WORKING else None
        for path, lineage in sorted(self.repeated):
            result.notes.append(self._shared(path, lineage))
        self.repeated.clear()
        if self.target == WORKING and not result.narrowed:
            result.narrowed = list(self.paths)
        if result.kind == "code structure":
            gaps = self.db.execute("select f.path, c.language, c.note from files f join contents c on c.sha=f.sha "
                                   "where c.kind='code' and c.note != '' order by f.path")
            result.coverage = [[path, lang or "unknown", result.query.split()[0], note,
                                ("check the project language version and inspect source manually" if "syntax version" in note
                                 else "run setup-spec-of-record.py --prepare-languages" if "unavailable" in note
                                 else "inspect source for unsupported syntax or operations")]
                               for path, lang, note in gaps if self._within(path, result.narrowed)
                               and operation_gap(lang, result.query.split()[0], note)] or "verified"
        result.name = result.key()
        return result

    # -- the state of the files a search answers for, and the answers the search keeps

    def snapshot_code(self, target=None):
        """-> the snapshot code of the files of a target as the index now holds them, the search's own unless another
        is named: built from the path and the content of each file, in the order of their paths, and written as
        sixteen hexadecimal digits. One code for the whole target, whatever paths a search is narrowed to; for the
        working files, the code of the paths the search was given. It is built one way whatever the target, so the
        files a commit held and the files as they stand take one code where each file holds the same."""
        target = target or self.target
        if target not in self._codes:
            held = hashlib.sha256()
            for path, sha in self.db.execute("select path, sha from placed where target=? order by path", (target,)):
                held.update(f"{path}\0{sha[:64]}\n".encode())
            self._codes[target] = held.hexdigest()[:16]
        return self._codes[target]

    def _asked(self, kind, query, narrowed, exact=False):
        """-> the name the search keeps an answer under: the kind of search, what was asked, whether a search by terms
        was asked for exact, the target, with the commit its asker named, and the paths it was narrowed to."""
        asked = [kind, squeeze(query), "exact" if exact else "", self.target, self.commit if self.named else "", "\0".join(narrowed), "\0".join(self.paths)]
        selection = self.db.execute("select value from meta where key=?", ("selection:" + self.target,)).fetchone()
        return hashlib.sha256("\1".join(asked + [selection[0] if selection else ""]).encode()).hexdigest()

    def kept_answer(self, kind, query, narrowed, exact=False):
        """-> the answer the search kept for this question, or None where it kept none that still stands. The question
        is the kind of search, the Query, asking for exact or by default, the Target, with the Commit, and the paths. An
        answer still stands where the snapshot code of the Target's files and the search's own reading
        (`own_reading`) are those it was kept under. `_keeps` says which kinds of search an answer is kept of."""
        if not self._keeps(kind, query):
            return None
        row = self.db.execute("select snapshot, reading, operative, held from answers where asked=?", (self._asked(kind, query, narrowed, exact),)).fetchone()
        if not row or (row[0], row[1], row[2]) != (self.snapshot_code(), own_reading(), self._operative()):
            return None
        held = json.loads(row[3])
        places = [Place(*p) if isinstance(p, list) else p for p in held["places"]]
        result = Result(kind, held["query"], held["narrowed"], held["run_as"], held["completeness"], places, held["notes"], names_nothing=held["names_nothing"], exact=exact)
        result.kept = True
        return result

    def _keeps(self, kind, query):
        return kind in KEPT_KINDS and not (kind == "code structure" and squeeze(query).split(" ")[0] in NOT_KEPT_STRUCTURES)

    def _operative(self):
        """-> the snapshot code of the operative files as they stand, which a search of the working files reads what its
        places name against and so keeps its answer under too, or '' for a search of another target."""
        return self.snapshot_code(CURRENT_OPERATIVE) if self.target == WORKING else ""

    def _keep(self, result, query, narrowed):
        """Keep an answer the search computed, in place of any it kept for the same question."""
        if not self._keeps(result.kind, query):
            return
        places = [[p.path, p.lineage, p.key, p.first, p.last, p.stands, p.apart] if isinstance(p, Place) else str(p) for p in result.places]
        held = json.dumps({"query": result.query, "narrowed": result.narrowed, "run_as": result.run_as, "completeness": result.completeness,
                           "places": places, "notes": [str(n) for n in result.notes], "names_nothing": result.names_nothing})
        self.db.execute("insert or replace into answers values(?,?,?,?,?)", (self._asked(result.kind, query, narrowed, result.exact), self.snapshot_code(), own_reading(), self._operative(), held))
        self.db.commit()

    def _answer(self, kind, query, narrowed, compute, exact=False):
        """-> the result of a search of a kind the search may keep an answer of: the answer it kept where one still
        stands, and otherwise the answer computed anew, which it then keeps."""
        kept = self.kept_answer(kind, query, narrowed, exact)
        if kept is not None:
            return self._finish(kept)
        self.computed += 1
        self._unread = {}  # each file whose code's comments the search needed and could not read, with why
        result = compute()
        self._nothing_under(result, narrowed)
        result = self._finish(result)
        if not self._unread:  # an answer short for a grammar missing is not given again once the grammar is there
            self._keep(result, query, narrowed)
        return result

    def _nothing_under(self, result, narrowed):
        """Tell the caller of each path the search was narrowed to under which no file of its target stands."""
        for path in narrowed:
            if not self.db.execute("select 1 from files where path=? or (path > ? and path < ?) limit 1", (path, path + "/", path + "0")).fetchone():
                result.notes.append(f"the search was narrowed to `{path}`, and no file of `{self.target}` stands under it, so it asked of nothing there")
                if NO_FILE not in result.names_nothing:
                    result.names_nothing.append(NO_FILE)

    def _shared(self, path, lineage, among="files"):
        """-> the note of a path more than one heading of a file holds: how many times it stands and at which lines,
        so a reader of a place under one of them reads each."""
        at = [r[0] for r in self.db.execute(f"select h.line from {among} f join headings h on h.sha=f.sha where f.path=? and h.lineage=? order by h.line", (path, lineage))]
        return (f"`{path}`: the path `{lineage}` stands more than once in the file, {len(at)} times, at lines {', '.join(str(n) for n in at)}. "
                f"A Spec of Record address of it names what they hold together, so read each")

    def _rows(self, path, first, last, among="files"):
        """-> [(line, text, a reference's link set aside)] of a file's lines from `first` up to `last`."""
        return [(n, strip_links(text)) for n, text in self.db.execute(
            f"select l.n, l.text from {among} f join lines l on l.sha=f.sha where f.path=? and l.n>=? and l.n<? order by l.n", (path, first, last))]

    def _resolve(self, citation, among="files"):
        """-> (path, lineage, key, why): the place a Spec of Record address names among the target's files, or why it names none.
        With `among` "known", a search of the working files reads it against the operative files as they stand too,
        for the place a working file names."""
        parsed = parse_citation(citation.strip().strip("`"))
        if not parsed:
            return None, None, None, "it is not in a Spec of Record address's form"
        path, lineage, key = parsed
        if path is None:
            return None, None, None, "it names no file, and a search has no file of its own to read a same-file Spec of Record address against"
        if not self.db.execute(f"select 1 from {among} where path=? or path like ?", (path, path + "/%")).fetchone():
            return path, lineage, key, f"`{path}` is not among the files the search covers"
        if lineage and not self.db.execute(f"select 1 from {among} f join headings h on h.sha=f.sha where f.path=? and h.lineage=?", (path, lineage)).fetchone():
            return path, lineage, key, f"`{path}` holds no section `{lineage}`"
        return path, lineage, key, None

    # -- who refers to a place

    def citers(self, citation, narrowed=None):
        narrowed = self._narrow(narrowed)
        return self._answer("citers", citation, narrowed, lambda: self._citing(citation, narrowed))

    def _citing(self, citation, narrowed=None):
        """-> the result of a search for the places referring to a place, not yet written as a file."""
        narrowed = self._narrow(narrowed)
        path, lineage, key, why = self._resolve(citation, "known")
        if why and path is None:
            return Result("citers", citation, narrowed, "as asked", "complete", [], [f"the Spec of Record address does not resolve: {why}"], names_nothing=[NO_PLACE])
        columns = "select f.path, c.line, c.form, c.fenced, c.written, coalesce(c.path, f.path), c.lineage, c.key, c.unit from citations c join files f on f.sha = c.sha "
        rows = sorted(set(
            self.db.execute(columns + "where c.path = ?", (path,)).fetchall()
            + self.db.execute(columns + "where c.path > ? and c.path < ?", (path + "/", path + "0")).fetchall()
            + self.db.execute(columns + "where c.path is null and c.sha in (select sha from files where path = ?)", (path,)).fetchall()),
            key=lambda r: (r[0], r[1], r[4], r[2]))
        places, notes, related = [], [], []
        for host, line, form, fenced, written, target, tl, tk, unit in rows:
            if not self._within(host, narrowed):
                continue
            how = None
            if form == "bare":
                tl, tk = self._bare(target, tl)
                if tl is None:
                    continue
                written = target + " § " + tl + (f" [{tk}]" if tk else "")
            if target == path and tl == lineage and (tk or None) == key:
                how = "refers to it"
            elif target == path and tl == lineage and key and not tk:
                how = "refers to the section holding it"
            elif form == "label" and target == path and not lineage:
                how = "refers to it"
            elif target == path and tl == lineage and key is None and tk:
                how = f"refers to a part of it, `[{tk}]`"
            elif target == path and lineage and tl.startswith(lineage + " § "):
                how = "refers to a section within it"
            elif target == path and lineage and tl and lineage.startswith(tl + " § "):
                how = "refers to a section above it"
            elif target == path and lineage and not tl:
                how = "refers to its file"
            elif target == path and not lineage and tl:
                how = "refers to a section within it"
            elif target != path and target.startswith(path + "/"):
                how = "refers to a file within it"
            if how is None:
                continue
            place = self._place(host, line)
            marks = [m for m in ("a `technical-specs` label, not a reference" if form == "label" else "",
                                 f"an annotation over the unit `{unit}`" if form == "annotation" and unit else ("an annotation" if form == "annotation" else "")) if m]
            if how == "refers to it":
                places.append(place)
                if marks:
                    notes.append(f"{place}: {', '.join(marks)}")
            else:
                related.append(f"{place}: {how}{', ' + ', '.join(marks) if marks else ''}, as `{written}`")
        if why:
            notes.insert(0, f"the Spec of Record address does not resolve: {why}")
        if related:
            notes.append("Related places, each told apart from the places referring to it:")
            notes += related
        return Result("citers", citation, narrowed, "as asked", "complete", places, notes, names_nothing=[NO_PLACE] if why else [])

    # -- which sections are referred to, and from where

    def cited_sections(self, narrowed=None):
        """-> every section, keyed part and file a place of the target refers to, each with every place referring to it: a place
        is a referring place of the target and says what it refers to, the list ordered by what is referred to, so what is referred to is
        no place of the result. What it gives for one agrees with the places `citers` gives asked of that one alone."""
        narrowed = self._narrow(narrowed)
        return self._answer("cited sections", "every place cited", narrowed, lambda: self._cited_sections(narrowed))

    def _cited_sections(self, narrowed):
        rows = self.db.execute("select f.path, c.line, c.form, c.written, coalesce(c.path, f.path), c.lineage, c.key from citations c join files f on f.sha = c.sha").fetchall()
        found = set()
        for host, line, form, written, target, lineage, key in rows:
            if not self._within(host, narrowed):
                continue
            if form == "bare":
                lineage, key = self._bare(target, lineage)
                if lineage is None:
                    continue
            cited = target + (" § " + lineage if lineage else "") + (f" [{key}]" if key else "")
            found.add((cited, host, line))
        places = [f"{self._place(host, line)} cites {reading.code_span(cited)}" for cited, host, line in sorted(found)]
        run = ("every reference the target's files hold, each read to the section, the keyed part or the file it names, as written: a reference to a place that does not stand is listed as written, "
               "and a reference to a section within a section is listed under its own and not under the one above it")
        return Result("cited sections", "every place cited", narrowed, run, "complete", places)

    def _bare(self, path, rest):
        """-> (lineage, key) a Spec of Record address written bare names: the longest heading path of the file it names that the rest
        of its line opens with, and the key standing in brackets right after it, or (None, None) where it opens with
        none."""
        if path not in self._lineages:
            self._lineages[path] = sorted((r[0] for r in self.db.execute(
                "select distinct h.lineage from known f join headings h on h.sha=f.sha where f.path=? and h.lineage != ''", (path,))), key=len, reverse=True)
        for lineage in self._lineages[path]:
            if rest == lineage or (rest.startswith(lineage) and not (rest[len(lineage)].isalnum() or rest[len(lineage):].startswith(" § "))):
                key = re.match(r" \[([^\]]*)\]", rest[len(lineage):])
                return lineage, ("; ".join(squeeze(p) for p in key.group(1).split(";")) if key else None)
        return None, None

    # -- which lines a Spec of Record address names

    def lines(self, citation, narrowed=None):
        """-> the lines a Spec of Record address names, where they stand within the paths the search is narrowed to."""
        narrowed = self._narrow(narrowed)
        return self._answer("lines", citation, narrowed, lambda: self._lines(citation, narrowed))

    def _lines(self, citation, narrowed):
        path, lineage, key, why = self._resolve(citation)
        if why:
            return Result("lines", citation, narrowed, "as asked", "complete", [], [f"the Spec of Record address does not resolve: {why}"], names_nothing=[NO_PLACE])
        if not self._within(path, narrowed):
            return Result("lines", citation, narrowed, "as asked", "complete", [], ["the Spec of Record address names a place outside the paths the search was narrowed to"])
        if not self.db.execute("select 1 from files where path=?", (path,)).fetchone():
            return Result("lines", citation, narrowed, "as asked", "complete", [f"`{path}/`"], ["it names a folder, which holds no lines of its own"])
        heads = self.db.execute("select h.lineage, h.occurrence, h.level, h.line, h.own_end, h.subtree_end from files f join headings h on h.sha=f.sha "
                                "where f.path=? order by h.line", (path,)).fetchall()
        total = self.db.execute("select count(*) from files f join lines l on l.sha=f.sha where f.path=?", (path,)).fetchone()[0]
        if not heads:
            return Result("lines", citation, narrowed, "as asked", "complete", [Place(path, "", None, 1, total, self._stands(path, 1, total))])
        # where two headings share the path, a Spec of Record address of it names what both hold together: each one's lines are
        # given, a keyed part being the first of them to hold its key
        mine = [h for h in heads if h[0] == lineage]
        head, notes = mine[0], []
        if len(mine) > 1:
            notes.append(self._shared(path, lineage))
        cite = f"`{path}{' § ' + lineage if lineage else ''}`"
        places = []
        if key:
            head, span = next(((h, found) for h in mine for found in [self._part(path, h, key)] if found), (head, None))
            if not span:
                return Result("lines", citation, narrowed, "as asked", "complete", [], [f"the Spec of Record address does not resolve: {cite} holds no part `[{key}]`"], names_nothing=[NO_PLACE])
            places.append(Place(path, lineage, key, span[0], span[1], self._stands(path, span[0], span[1])))
            notes.append(f"{cite} lines {head[3]}-{head[5] - 1}: the section holding the part")
        else:
            for h in mine:
                places.append(Place(path, lineage, None, h[3], h[4] - 1, self._stands(path, h[3], h[4] - 1)))
                if lineage and h[5] != h[4]:
                    notes.append(f"{cite} lines {h[3]}-{h[5] - 1}: its whole subtree")
        segments = lineage.split(" § ") if lineage else []
        for depth in range(len(segments) - 1, -1, -1):
            above = " § ".join(segments[:depth])
            h = next((x for x in heads if x[0] == above), None)
            if h is None:
                continue
            label = f"`{path}{' § ' + above if above else ''}`"
            if depth == len(segments) - 1 and above:
                notes.append(f"{label} lines {h[3]}-{h[5] - 1}: its parent whole")
            if h[4] > h[3]:
                notes.append(f"{label} lines {h[3]}-{h[4] - 1}: " + ("its file's text before its first section" if not above else "an ancestor's text before its first child heading"))
        return Result("lines", citation, narrowed, "as asked", "complete", places, notes)

    def _part(self, path, head, key):
        """-> (first line, last line) of the keyed part a Spec of Record address names within a section: a record, by its
        identifying fields, or a table's row, by the columns its key names."""
        if head[0] == "Test Fixtures":
            # Consult the complete file's index. A section slice would hide a second heading.
            return self.db.execute("""
                select p.line_start, p.line_end from parts p join files f on f.sha=p.sha
                where f.path=? and p.lineage=? and p.key=?""", (path, head[0], key)).fetchone()
        return find_part(self._rows(path, head[3], head[5]), key)

    # -- where a term is used

    # @canon-spec specs/methodology/glossary/writing-an-entry.md § Writing an Entry
    def other_names(self, term):
        """-> the other names the glossary gives a term: its abbreviation and each name its entry is also called."""
        rows = self.db.execute("select l.text from known f join lines l on l.sha=f.sha where f.path='specs/methodology/glossary/glossary.md' and l.text like '|%'").fetchall()
        wanted = squeeze(term).lower()
        for (text,) in rows:
            cells = [squeeze(c) for c in constructs._cells(strip_links(text))]
            if len(cells) < 3 or cells[0] in ("Term", "") or set(cells[0]) <= set("-: "):
                continue
            names = [cells[0]] + ([cells[1]] if cells[1] else [])
            also = re.search(r"Also called ([^.]*)\.", cells[2])
            names += [squeeze(n) for n in also.group(1).split(",")] if also else []
            if wanted in [n.lower() for n in names]:
                return [n for n in names if n.lower() != wanted]
        return []

    def terms(self, term, narrowed=None, exact=False):
        """-> every place using a word, a phrase or an identifier, in every form it takes and under every other name the
        glossary gives it: where a form's words stand together, and, unless asked for exact, each sentence of prose
        holding a form's words in their order with other words between, marked `words apart`."""
        narrowed = self._narrow(narrowed)
        return self._answer("terms", term, narrowed, lambda: self._terms_used(term, narrowed, exact), exact)

    def _terms_used(self, term, narrowed, exact=False):
        forms = [squeeze(term)] + self.other_names(term)
        found = {}
        for form in forms:
            query = phrase(form)
            if not query:
                continue
            alone = set(self.db.execute("select f.path, t.n from terms t join files f on f.sha = t.sha where terms match ?", (query,)))
            # a phrase standing only where a line is read with the line after it is broken across the two
            broken = {(path, n) for path, n in self.db.execute("select f.path, t.n from term_pairs t join files f on f.sha = t.sha where term_pairs match ?", (query,))
                      if (path, n) not in alone and (path, n + 1) not in alone}
            for path, n in alone | broken:
                if self._within(path, narrowed) and self._together_in_prose(path, n, form, (path, n) in broken):
                    found.setdefault((path, n), form)
        places = [self._place(path, n) for path, n in sorted(found)]
        if not exact:
            apart = self._words_apart(forms, narrowed)
            places = sorted(places + [self._place(path, first, last).marked_apart() for path, first, last in apart], key=lambda p: (p.path, p.first, p.apart))
        run = ("each form searched as a phrase, every word reduced to its stem and every identifier split into its words: "
               + ", ".join(f"`{f}`" for f in forms) + (". The glossary gives the term no other name" if len(forms) == 1 else ". The names after the first are the glossary's other names for it")
               + (". Asked for exact, only where a form's words stand together" if exact else
                  ". A form written as more than one word is found too where those words stand in their order within one sentence of prose with other words between them, "
                  "each such place marked `words apart`; an identifier written as one word keeps its words together"))
        result = Result("terms", term, narrowed, run, "complete", places, exact=exact)
        if not phrase(squeeze(term)):
            result.notes.append("the term reduces to no word, so the search asked of nothing by it")
            result.names_nothing.append(NO_WORD)
        for path, why in sorted(self._unread.items()):
            result.notes.append(f"`{path}`: its code's comments were not all read, so words apart in them are missing here. {why}. "
                                "Run setup-spec-of-record.py --prepare-languages, then search again")
        return result

    # -- which places match a pattern

    def _prose(self, path):
        """-> [(first line, last line, sentence)] of each sentence of prose a file of the target holds, read once for each
        content in a search, as `prose_sentences` reads them."""
        row = self.db.execute("select f.sha, c.kind, c.language from files f join contents c on c.sha = f.sha where f.path=?", (path,)).fetchone()
        if not row:
            return []
        held = self.__dict__.setdefault("_prose_of", {})
        if row[0] not in held:
            text, unread = "\n".join(r[0] for r in self.db.execute("select text from lines where sha=? order by n", (row[0],))), []
            held[row[0]] = prose_sentences(text, row[1], row[2], self.selected_languages, unread), unread
        said, unread = held[row[0]]
        if unread:
            self._unread[path] = unread[0]
        return said

    def _together_in_prose(self, path, n, form, broken=False):
        """Whether a place where the index finds a form's words together holds them together within one sentence: on
        line n alone, or, broken, across line n and the line after it. A form of one word always does, and so do lines
        no sentence of prose covers, since words outside prose, in code or in a heading, are found together alone. Lines
        of prose do only where a sentence covering them holds the form's words together, or, on one line, where the
        line's text outside the sentences standing on it alone, code before a comment, holds them: so words standing
        in two sentences, two cells, two rows or two fields are never found together."""
        wanted = stems(form)
        if len(wanted) < 2:
            return True
        last_line = n + 1 if broken else n
        covering = [(first, last, s) for first, last, s in self._prose(path) if first <= last_line and last >= n]
        if not covering or any(together_in(stems(s), wanted) for _, _, s in covering):
            return True
        if broken:
            return False
        rest = self._line(path, n)
        for first, last, s in covering:
            if first == last == n:
                rest = rest.replace(s, " ")
        return any(together_in(stems(sentence), wanted) for _, _, sentence in run_sentences([(n, rest)]))

    def _line(self, path, n):
        """-> the text of a file's line n, counted from 1, as the index holds it."""
        row = self.db.execute("select l.text from lines l join files f on f.sha = l.sha where f.path=? and l.n=?", (path, n)).fetchone()
        return row[0] if row else ""

    def _words_apart(self, forms, narrowed):
        """-> {(path, first line, last line)} of each sentence of prose holding a form's words in their order with other
        words between them and holding them nowhere together. Each word of a form as its searcher wrote it, apart from
        the next by white space, is one group of stems: an identifier the index splits into several words, `TypeScript`
        or `append_entry`, stays one group, so only the words a searcher wrote apart may stand apart. A file is read
        only where it holds every word of the form somewhere."""
        apart = set()
        for form in forms:
            groups = [g for g in (stems(word) for word in form.split()) if g]
            if len(groups) < 2:
                continue
            holding = None
            for word in set(re.findall(r"[^\W_]+", normalize(form))):
                shas = {r[0] for r in self.db.execute("select sha from terms where terms match ?", (f'"{word}"',))}
                holding = shas if holding is None else holding & shas
                if not holding:
                    break
            for path, in self.db.execute("select path from files where sha in (%s) order by path" % ",".join("?" * len(holding or ())), tuple(holding or ())) if holding else []:
                if not self._within(path, narrowed):
                    continue
                for first, last, sentence in self._prose(path):
                    if words_apart(sentence, groups):
                        apart.add((path, first, last))
        return apart

    def pattern(self, expression, narrowed=None):
        narrowed = self._narrow(narrowed)
        regex = re.compile(expression, re.M)   # a pattern that is no regular expression is refused before anything is read
        return self._answer("pattern", expression, narrowed, lambda: self._pattern(expression, regex, narrowed))

    def _pattern(self, expression, regex, narrowed):
        places = []
        for path, sha in self.db.execute("select path, sha from files order by path").fetchall():
            if not self._within(path, narrowed):
                continue
            lines = [r[0] for r in self.db.execute("select text from lines where sha=? order by n", (sha,))]
            if not lines:
                continue
            text, starts, at = "\n".join(lines), [], 0
            for line in lines:
                starts.append(at)
                at += len(line) + 1
            seen = set()
            for m in regex.finditer(text):
                first = max(i for i, s in enumerate(starts) if s <= m.start()) + 1
                last = max(i for i, s in enumerate(starts) if s <= max(m.start(), m.end() - 1)) + 1
                if (first, last) not in seen:
                    seen.add((first, last))
                    places.append(self._place(path, first, last))
        return Result("pattern", expression, narrowed, "as asked, in Python's `re` syntax with `^` and `$` matching at each line, over each file's whole text. A pattern is for a flaw in formatting or structure: a term, a citer or a structure has a search of its own",
                      "complete", places)

    # -- which units of code hold a structure

    def code_structure(self, structure, name, narrowed=None):
        narrowed = self._narrow(narrowed)
        if structure not in STRUCTURES:
            raise ValueError(f"no structure `{structure}`: a structure is one of {', '.join(STRUCTURES)}")
        return self._answer("code structure", f"{structure} {name}", narrowed, lambda: self._code_structure(structure, name, narrowed))

    def _code_structure(self, structure, name, narrowed):
        places, notes = [], []
        if structure == "annotated-with":
            rows = self.db.execute("select f.path, c.line, c.unit, c.written from citations c join files f on f.sha=c.sha where c.form='annotation' and c.fenced=0 "
                                   "and c.written like ? order by f.path, c.line", ("%" + name + "%",)).fetchall()
            for path, line, unit, written in rows:
                if self._within(path, narrowed):
                    places.append(self._place(path, line))
                    covered = f"the unit `{unit}`" if unit else "the statement under it"
                    notes.append(f"`{path}` line {line}: {covered}, annotated with `{written}`")
        else:
            wanted = [structure] + (["calls"] if structure == "constructs" else [])
            classes = {r[0] for r in self.db.execute("select distinct s.name from structures s join units u on u.sha=s.sha and u.name=s.unit "
                                                     "where s.structure='defines' and u.kind in ('class','struct','record')")}
            rows = self.db.execute(f"select f.path, s.line, s.unit, s.structure, c.language from structures s join files f on f.sha=s.sha join contents c on c.sha=s.sha "
                                   f"where s.name=? and s.structure in ({','.join('?' * len(wanted))}) order by f.path, s.line, s.unit", [name] + wanted).fetchall()
            seen = set()
            for path, line, unit, found, language in rows:
                if not self._within(path, narrowed) or (path, line, unit) in seen:
                    continue
                if structure == "constructs" and found == "calls" and not (name in classes or (language == "python" and name[:1].isupper())):
                    continue
                seen.add((path, line, unit))
                places.append(self._place(path, line))
                notes.append(f"`{path}` line {line}: the unit `{unit}`")
            if structure in ("extends", "implements") and any(r[4] == "c_sharp" for r in rows):
                notes.append("C#'s syntax does not tell a class extended from an interface implemented, so each name in a type's base list is listed for both.")
        blind = self.db.execute("select f.path, c.note, c.language from files f join contents c on c.sha=f.sha where c.kind='code' and c.note != '' order by f.path").fetchall()
        blind = [(p, n) for p, n, lang in blind if self._within(p, narrowed) and operation_gap(lang, structure, n)]
        if blind:
            notes.append("Files no structure was searched in, or not wholly:")
            notes += [f"`{p}`: {n}" for p, n in blind]
        run = "as asked, matched on the name as the code writes it, in no comment and no string. The answer holds what the syntax shows, and is blind to a call made by reflection or by a name built as the code runs"
        return Result("code structure", f"{structure} {name}", narrowed, run, "complete", places, notes)

    # -- which places say the same as a passage

    def meaning(self, passage, narrowed=None, limit=None, start=None):
        """-> a part of the ranking of the places saying the same as a passage, or as the section a Spec of Record address names:
        `limit` places from the place `start`, the first RANKED where neither is given. What was asked is ranked
        against distinct whole-passage and eligible sentence views. Lexical and vector retrieval propose parents.
        A rare close match carries more weight than a view similar to many other parents. A resolved application
        can receive one hop of evidence from its identifiable provision. The result gives the containing passage.

        Asked by a Spec of Record address, the search gives others and not the one it was given: the ranking holds neither that
        section nor a place whose section refers to it, and those places are listed apart, whole, with every part. Asked
        by a passage, it sets no place apart, and its caller leaves out by their Spec of Record addresses the places it does not want.
        What it ranks is a section's prose: no line of a fenced block, no heading, no front matter, and no passage or
        sentence shorter than SENTENCE.

        Parts asked one after another make up one ranking while the files stand: the first places are ordered from each
        ranking's first CANDIDATES, and a part further on reads each ranking further without reordering what an
        earlier reading gave (TIERS)."""
        limit, start = RANKED if limit is None else limit, 1 if start is None else start
        if limit < 1 or start < 1:
            raise ValueError("a ranking's limit and its start are each a whole number from 1")
        asked, own, citing = squeeze(passage.strip("`")) if passage.strip().startswith("`") else squeeze(passage), None, set()
        if is_question(asked):
            raise ValueError(QUESTION_TURNED_BACK)
        narrowed = self._narrow(narrowed)
        self._embed_missing()
        texts = [asked]

        def nothing(note, names=()):
            return self._finish(Result("meaning", passage, narrowed, "as asked", "ranked", [], [note], part=(start, 0), names_nothing=names))

        if parse_citation(asked) and parse_citation(asked)[0]:
            path, lineage, key, why = self._resolve(asked, "known")
            if why:
                return nothing(f"the Spec of Record address does not resolve: {why}", [NO_PLACE])
            own = (path, lineage)
            texts = [r[0] for r in self.db.execute("select p.text from passages p join known f on f.sha=p.sha where f.path=? and p.lineage=? order by p.line_start", (path, lineage))]
            if not texts:
                return nothing("the place it names holds no passage of prose to compare")
            citing = {(p.path, p.lineage) for p in self._citing(f"{own[0]}{' § ' + own[1] if own[1] else ''}").places}
        units = [list(dict.fromkeys([text, *sentences(text)])) for text in texts]
        vectors = iter(self._vectors([u for group in units for u in group]))
        units = [[(u, next(vectors)) for u in group] for group in units]
        scorer = PassageScores(self, narrowed, units)
        stands = {}

        def where(pid):
            """-> the file and the section a passage stands in, or None where it stands in no file of the target or
            outside what the search is narrowed to."""
            if pid not in stands:
                rows = self.db.execute("select f.path, p.lineage from passages p join files f on f.sha=p.sha where p.id=? order by f.path", (pid,))
                stands[pid] = next((tuple(row) for row in rows if self._within(row[0], narrowed) and tuple(row) != own), None)
            return stands[pid]

        def rankings(text, vector):
            """-> the rankings of the passages against one text: by its words and by its vector, each against every
            passage and against every sentence. Each takes how many rows to read and gives the rows it read and the
            passages they rank."""
            words = re.findall(r"[^\W_]+", normalize(text))
            query = " OR ".join('"' + w + '"' for w in dict.fromkeys(words))

            def passage_terms(pool):
                rows = [r[0] for r in self.db.execute("select pid from passage_terms where passage_terms match ? order by bm25(passage_terms) limit ?", (query, pool))] if words else []
                return len(rows), rows

            by_passage, by_sentence = scorer.nearest(vector)

            def passage_vectors(pool):
                return len(by_passage[:pool]), by_passage[:pool]

            def sentence_terms(pool):
                rows = [r[0] for r in self.db.execute("select pid from sentence_terms where sentence_terms match ? order by bm25(sentence_terms) limit ?", (query, pool))] if words else []
                return len(rows), list(dict.fromkeys(rows))

            def sentence_vectors(pool):
                return len(by_sentence[:pool]), by_sentence[:pool]

            return passage_terms, passage_vectors, sentence_terms, sentence_vectors

        def candidates(fetch, depth):
            """-> the first `depth` passages of a ranking that stand in the target's files, within what the search is
            narrowed to, and whether the ranking held more. The index holds the passages of each target reading its
            kind of durable file, and of no file of the other kind, so more of the ranking is read until that many of
            the target's own are found or the ranking ends."""
            pool = min(depth * 4, DEEPEST)
            while True:
                read, ranking = fetch(pool)
                kept = []
                for pid in ranking:
                    if where(pid) is None:
                        continue
                    kept.append(pid)
                    if len(kept) == depth:
                        return kept, True
                if read < pool or pool >= DEEPEST:
                    return kept, False
                pool = min(pool * 4, DEEPEST)

        def fused(depth):
            """-> the places in the order the rankings read to `depth` fuse to, and whether any ranking held more."""
            found, more = set(), False
            for group in units:
                for text, vector in group:
                    for fetch in rankings(text, vector):
                        ranking, held = candidates(fetch, depth)
                        found.update(ranking)
                        more = more or held
            order, seen = [], set()
            for pid in scorer.order(found, " ".join(texts)):
                for path, first, last in self.db.execute("select f.path, p.line_start, p.line_end from passages p join files f on f.sha=p.sha where p.id=? order by f.path", (pid,)):
                    place = self._place(path, first, last)
                    if place not in seen and (path, place.lineage) != own and self._within(path, narrowed):
                        seen.add(place)
                        order.append(place)
            return order, more

        ranking, given, alike = [], set(), None
        for depth, upto in TIERS:
            order, more = fused(depth)
            alike = order if alike is None else alike
            for place in order:
                if upto is not None and len(ranking) >= upto:
                    break
                if place not in given and (place.path, place.lineage) not in citing:
                    given.add(place)
                    ranking.append(place)
            if len(ranking) >= start - 1 + limit or not more:
                break
        places, notes = ranking[start - 1:start - 1 + limit], []
        if citing:
            # the places listed apart are every passage of a section referring to the one asked with, the same whatever part
            # is asked for: those most alike first, in the order the first reading ranks them, then the rest
            apart = [p for p in alike if (p.path, p.lineage) in citing]
            held = set(apart)
            for path, lineage in sorted(citing):
                for first, last in self.db.execute("select p.line_start, p.line_end from passages p join files f on f.sha=p.sha where f.path=? and p.lineage=? order by p.line_start", (path, lineage)).fetchall():
                    place = self._place(path, first, last)
                    if place not in held and self._within(path, narrowed):
                        held.add(place)
                        apart.append(place)
            if apart:
                notes.append("Places whose section refers to the passage's own, listed apart, since each may rely on it and not restate it:")
                notes += apart
        run = (f"passages retrieved by words and by the vectors of the local model `{MODEL}`, ranked by their distinct passage "
               f"and sentence matches, comparable conditions and resolved applications, and {limit} place{'' if limit == 1 else 's'} "
               f"given from place {start} of the ranking")
        self.computed += 1
        result = Result("meaning", passage, narrowed, run, "ranked", places, notes, part=(start, len(places)))
        if own is None and not re.findall(r"[^\W_]+", normalize(asked)):
            result.notes.append("the passage reduces to no word, so nothing of it was ranked by its words")
            result.names_nothing.append(NO_WORD)
        self._nothing_under(result, narrowed)
        return self._finish(result)


def snapshot(root, target=CURRENT_OPERATIVE, paths=None, commit=None, cover=None, scratch=None, verify_contents=False):
    """-> the snapshot code of the files of a target as they stand, fresh: the files are walked, a file whose size or
    time of change moved is read again, as the index is brought up to date today, and the code is built from the path
    and the content of each file, in the order of their paths. One code for the whole target, whatever paths a search
    is narrowed to; for the working files, the code of the paths named. The code is built one way whatever the target,
    so the files a commit held and the files as they stand take one code where each file holds the same. It is asked
    through the SDK as every search is (`search_of`)."""
    return search_of(root, target=target, commit=commit, paths=paths if target == WORKING else None, cover=cover, scratch=scratch,
                     verify_contents=verify_contents).snapshot_code()


# ---------------------------------------------------------------------------------------------------------------------
# The process serving the project's searches, and the SDK every searcher reaches it by

IDLE = 15 * 60      # seconds after its last search before a serving process ends
VERSION = "v1"      # the version of the service a searcher requests, the first part of every path of a search
TRIES = 5           # processes lost while running one search before it stops and says why
STARTS = 3          # starts that never serve before a search stops and says why
READY = 60          # seconds a started process has to come to be ready; past them it ends itself, its start never serving
LIVE = 10           # seconds a liveness check may go unanswered before its silence is weighed
KEEP = 60           # seconds a finished or withdrawn search's status is kept while its searcher has not deleted it
STAND = 60          # seconds a dispose gives the running search to finish before it ends the process outright
RUN = 3600          # seconds a search may run before its process is ended outright
POLL = 5            # the most seconds a poll of a status asks the process to wait for the search to end
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Serving Process
PROCESS = ".ai/tmp/" + SKILL + "-process"   # the serving process's own folder among the working files, apart from SCRATCH
# the bounds a test may shorten, which the SDK hands each process it starts
BOUNDS = ("IDLE", "TRIES", "STARTS", "READY", "LIVE", "KEEP", "STAND", "RUN", "POLL")
# the files of PROCESS: the serving lock, the address with the key and the process it is reached at, and why the last
# process to fail before it was ready failed; each process's run record stands beside them as run-<its id>.json
ADDRESS, SERVING_LOCK, FAILURE = "address.json", "serving.lock", "failure.txt"
SEARCH_LOCK = "search.lock"   # the search lock of a folder searched in its asker's own process, in its scratch space
# the headers naming, in every answer, the project root a process serves and its own process
ROOT_HEADER, PROCESS_HEADER = "X-Project-Root", "X-Serving-Process"
# the calls a search is requested by, each a search of `Search`
CALLS = ("citers", "cited_sections", "lines", "terms", "code_structure", "pattern", "meaning", "snapshot_code")
# what a run record says of the search it names: running, ended by its process, run past RUN, or ended by a dispose
RUNNING, ENDED, RUN_PAST, DISPOSED = "running", "ended", "run past", "disposed"
# what a searcher finds at an address: the project's own process ready, one live and not ready, one silent while a
# search it began within RUN runs, or an address left by a process gone
READY_NOW, NOT_READY, BUSY, GONE = "ready", "not ready", "busy", "gone"


class NotServed(MissingRequirements):
    """A search no serving process could answer: it stops as on a missing requirement, and is never read as the search
    refusing what it was asked."""


# -- the processes, known by their id and when they started

_KERNEL = []
QUERY, TERMINATE, SYNCHRONIZE, STILL_ACTIVE = 0x1000, 0x0001, 0x00100000, 259


def _kernel():
    """Windows: -> the system's kernel functions a process is known and ended by."""
    if not _KERNEL:
        import ctypes
        from ctypes import wintypes
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        k.OpenProcess.argtypes, k.OpenProcess.restype = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD), wintypes.HANDLE
        k.GetExitCodeProcess.argtypes, k.GetExitCodeProcess.restype = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)), wintypes.BOOL
        k.GetProcessTimes.argtypes, k.GetProcessTimes.restype = (wintypes.HANDLE,) + (ctypes.POINTER(wintypes.FILETIME),) * 4, wintypes.BOOL
        k.TerminateProcess.argtypes, k.TerminateProcess.restype = (wintypes.HANDLE, wintypes.UINT), wintypes.BOOL
        k.WaitForSingleObject.argtypes, k.WaitForSingleObject.restype = (wintypes.HANDLE, wintypes.DWORD), wintypes.DWORD
        k.CloseHandle.argtypes, k.CloseHandle.restype = (wintypes.HANDLE,), wintypes.BOOL
        _KERNEL.append(k)
    return _KERNEL[0]


def _started_of(handle):
    """Windows: -> when the process a handle opens started, while it runs, or None."""
    import ctypes
    from ctypes import wintypes
    k, code = _kernel(), wintypes.DWORD()
    if not k.GetExitCodeProcess(handle, ctypes.byref(code)) or code.value != STILL_ACTIVE:
        return None
    return _creation_of(handle)


def _creation_of(handle):
    """Windows: -> when the process a handle opens started, whether or not it still runs, or None."""
    import ctypes
    from ctypes import wintypes
    times = [wintypes.FILETIME() for _ in range(4)]
    if not _kernel().GetProcessTimes(handle, *(ctypes.byref(t) for t in times)):
        return None
    return str(times[0].dwHighDateTime << 32 | times[0].dwLowDateTime)


def released(pid, started, seconds=10):
    """-> whether the process recorded by its id and when it started has let go of every file it held, waiting up to
    `seconds` for it. Windows sets a process's exit code before it closes the process's files, so a process
    `process_started` finds no longer alive may still hold them until the system signals its end, which this waits
    for; elsewhere a process no longer alive holds none."""
    if os.name != "nt" or not started:
        return True
    k = _kernel()
    handle = k.OpenProcess(QUERY | SYNCHRONIZE, False, int(pid))
    if not handle:
        return True
    try:
        return _creation_of(handle) != started or k.WaitForSingleObject(handle, int(seconds * 1000)) == 0
    finally:
        k.CloseHandle(handle)


def process_started(pid):
    """-> when the process of an id started, as the system tells it, or None where no process of that id is alive. A
    process is known by its id and this together, so an id the system has given again names no process it once named."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return None
    if pid <= 0:
        return None
    if os.name == "nt":
        k = _kernel()
        handle = k.OpenProcess(QUERY, False, pid)
        if not handle:
            return None
        try:
            return _started_of(handle)
        finally:
            k.CloseHandle(handle)
    if Path("/proc/self/stat").is_file():
        try:
            text = (Path("/proc") / str(pid) / "stat").read_text()
        except OSError:
            return None
        fields = text[text.rindex(")") + 2:].split()
        return None if fields[0] in ("Z", "X") else fields[19]
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return None
    except PermissionError:
        pass
    said = subprocess.run(["ps", "-o", "stat=,lstart=", "-p", str(pid)], capture_output=True, text=True).stdout.split()
    return None if not said or said[0].startswith("Z") else " ".join(said[1:])


def _process_table():
    """-> {the id of each process: (its parent's id, when it started, whether it runs Python)}, each process's row read
    from the system at one moment, so no id given again between two readings mixes two processes in it. Whether a
    process runs Python is read on Windows alone."""
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class Entry(ctypes.Structure):
            # the opening fields of Windows's SYSTEM_PROCESS_INFORMATION
            _fields_ = [("next", wintypes.ULONG), ("threads", wintypes.ULONG), ("private", ctypes.c_int64),
                        ("faults", wintypes.ULONG), ("most_threads", wintypes.ULONG), ("cycles", ctypes.c_uint64),
                        ("created", ctypes.c_int64), ("user", ctypes.c_int64), ("kernel", ctypes.c_int64),
                        ("name_bytes", wintypes.USHORT), ("name_room", wintypes.USHORT), ("name", ctypes.c_void_p),
                        ("priority", ctypes.c_long), ("id", ctypes.c_size_t), ("parent", ctypes.c_size_t)]
        ask = ctypes.WinDLL("ntdll").NtQuerySystemInformation
        ask.argtypes = (ctypes.c_int, ctypes.c_void_p, wintypes.ULONG, ctypes.POINTER(wintypes.ULONG))
        ask.restype = wintypes.LONG
        room, needed, processes, too_small = 1 << 20, wintypes.ULONG(), 5, -0x3FFFFFFC
        while True:
            held = ctypes.create_string_buffer(room)
            answer = ask(processes, held, room, ctypes.byref(needed))
            if answer != too_small:
                break
            room = max(room, needed.value) * 2
        if answer < 0:
            return {}
        table, at = {}, 0
        while True:
            entry = Entry.from_buffer(held, at)
            name = ctypes.wstring_at(entry.name, entry.name_bytes // 2) if entry.name else ""
            table[entry.id] = entry.parent, str(entry.created), name.casefold() in ("python.exe", "pythonw.exe")
            if not entry.next:
                return table
            at += entry.next
    if Path("/proc/self/stat").is_file():
        table = {}
        for stat in Path("/proc").glob("[0-9]*/stat"):
            try:
                text = stat.read_text()
            except OSError:
                continue
            fields = text[text.rindex(")") + 2:].split()
            table[int(stat.parent.name)] = int(fields[1]), fields[19], False
        return table
    said = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,lstart="], capture_output=True, text=True).stdout
    rows = [line.split() for line in said.splitlines() if line.strip()]
    return {int(row[0]): (int(row[1]), " ".join(row[2:]), False) for row in rows}


class Started:
    """What one process, known by its id and when it started, started. A process names its parent by the id alone, so
    one is told as started by another only while that id can name no third. On Windows a process keeps its parent's id
    after the parent has ended, and an open handle keeps an id from being given again: one is held on the process, and
    on each redirector found, until this closes. Elsewhere the system gives an ended process's children another parent
    at once, so only a process still alive after the table was read is read as having started any."""

    def __init__(self, pid, started):
        self.first, self.starters, self.handles = int(pid), [], []
        self._keep(self.first, started)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        for handle in self.handles:
            _kernel().CloseHandle(handle)

    def _keep(self, pid, started):
        if os.name == "nt":
            handle = _kernel().OpenProcess(QUERY, False, pid)
            if not handle:
                return
            self.handles.append(handle)
            if _creation_of(handle) != started:
                return
        self.starters.append((pid, started))

    def read(self):
        """-> [(id, when it started)] of each process, alive or ending, the process started. A virtual environment's
        Python on Windows is a redirector starting the interpreter it stands for, so the Python processes a Python
        process there started count too. A process older than its parent there was started by an earlier process of
        the parent's id."""
        table, out = _process_table(), {}
        redirected = os.name == "nt" and sys.prefix != sys.base_prefix
        for starter, born in self.starters:
            if os.name != "nt" and process_started(starter) != born:
                continue
            for child, (parent, when, python) in table.items():
                if parent != starter or child == self.first or child in out or starter != self.first and not python:
                    continue
                if os.name == "nt" and int(when) < int(born):
                    continue
                out[child] = when
                if redirected and python and child != os.getpid() and (child, when) not in self.starters:
                    self._keep(child, when)
        return list(out.items())


def started_by(pid, started):
    """-> [(id, when it started)] of each process alive that the process of `pid`, started at `started`, started."""
    with Started(pid, started) as begun:
        return [child for child in begun.read() if process_started(child[0]) == child[1]]


def end_outright(pid, started):
    """End outright, from outside it, the process recorded by its id and when it started, and only where the process
    alive with that id started then, never by what any answer names -> whether it was so ended. It returns once the
    process is gone. Each process it started that still stands, a git process its search runs among them, is ended
    after it, the process making the ending never among them, so none outlives it holding a folder open, and a watcher
    ending its serving process ends that process before anything else. What it started is read before it is ended, since
    a system may give an ended process's children another parent. It is read again once those found have ended, until a
    reading finds no more, since only an ended process starts no other. Each is waited for until it has let go of its
    files, one the system ended with its redirector among them. `Started` tells what it started from a process it did
    not, and one it cannot tell is left standing."""
    if not started or process_started(pid) != started:
        return False
    with Started(pid, started) as begun:
        met = set()
        found = begun.read()
        ended = _end_one(pid, started)
        while True:
            for child, when in found:
                if child != os.getpid():
                    _end_one(child, when)
                    released(child, when)
            met.update(found)
            found = [child for child in begun.read() if child not in met]
            if not found:
                return ended


def _end_one(pid, started):
    if not started or process_started(pid) != started:
        return False
    if os.name == "nt":
        k = _kernel()
        handle = k.OpenProcess(QUERY | TERMINATE | SYNCHRONIZE, False, int(pid))
        if not handle:
            return False
        try:
            if _started_of(handle) != started:
                return False
            k.TerminateProcess(handle, 1)
            k.WaitForSingleObject(handle, 10000)
        finally:
            k.CloseHandle(handle)
        return True
    import signal
    os.kill(int(pid), signal.SIGKILL)
    until = time.monotonic() + 10
    while process_started(pid) == started and time.monotonic() < until:
        time.sleep(0.02)
    return True


class FileLock:
    """A lock of the operating system's on a file, freed by the system where the process holding it dies."""

    def __init__(self, path):
        self.path, self.fd = Path(path), None

    def take(self, wait=True):
        """Take the lock, waiting for it while another holds it unless told not to -> whether it was taken."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_RDWR | os.O_CREAT, 0o666)
        while True:
            try:
                if os.name == "nt":
                    import msvcrt
                    os.lseek(fd, 0, os.SEEK_SET)
                    msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(fd, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
                self.fd = fd
                return True
            except OSError:
                if not wait:
                    os.close(fd)
                    return False
                time.sleep(0.05)

    def free(self):
        if self.fd is None:
            return
        try:
            if os.name == "nt":
                import msvcrt
                os.lseek(self.fd, 0, os.SEEK_SET)
                msvcrt.locking(self.fd, msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.fd, fcntl.LOCK_UN)
        except OSError:
            pass
        os.close(self.fd)
        self.fd = None


# -- the files the serving process keeps in its folder

def _write_json(path, data):
    """Write a file whole, so a reader finds either the file it replaces or this one."""
    path = Path(path)
    temporary = path.with_name(f"{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    temporary.write_text(json.dumps(data), encoding="utf-8")
    for _ in range(100):
        try:
            os.replace(temporary, path)
            return
        except PermissionError:   # a reader holds it open for a moment, on a system that keeps it from being replaced
            time.sleep(0.02)
    os.replace(temporary, path)


def _read_json(path):
    for _ in range(25):
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None
        except (OSError, ValueError):
            time.sleep(0.02)
            continue
        return data if isinstance(data, dict) else None
    return None


def read_address(folder):
    """-> what the serving folder records of the process that wrote its address, its port, key, process id and when
    that process started among it, or None where no address is written."""
    held = _read_json(Path(folder) / ADDRESS)
    return held if held and all(k in held for k in ("port", "key", "pid", "started")) else None


def _run_record(folder, pid):
    return Path(folder) / f"run-{int(pid)}.json"


def read_run(folder, pid):
    """-> the run record of a process, by its id: which search it runs or ran last, when it began it and how it ended."""
    return _read_json(_run_record(folder, pid))


def mark_run(folder, pid, disposed=False):
    """Before a process is ended outright: mark the search its run record names, where that search has not ended, as
    run past RUN where it began more than RUN ago, whatever ends the process, and else as ended by a dispose where a
    dispose ends it, so the search's searcher reads one ending whoever acts first."""
    record = read_run(folder, pid)
    if not record or record.get("state") != RUNNING:
        return
    if time.time() - record.get("began", 0) > RUN:
        record["state"] = RUN_PAST
    elif disposed:
        record["state"] = DISPOSED
    else:
        return
    try:
        _write_json(_run_record(folder, pid), record)
    except OSError:
        pass


def _end_recorded(folder, address, disposed=False):
    """End outright the process an address records, where it is the one alive, marking its run record first."""
    if not address or process_started(address["pid"]) != address["started"]:
        return False
    mark_run(folder, address["pid"], disposed)
    return end_outright(address["pid"], address["started"])


def forget_address(folder, pid):
    """Remove a serving folder's address where it records the process `pid`: the process at its own ending, and its
    watcher or a run's start ending it outright after it, so a serving process reads the same once ended, whichever
    process heard the ending first. A delete refused while a reader holds the address open for a moment is tried again,
    each try first reading that the address still records `pid`, so a try made once the next process has written its
    address deletes nothing."""
    for _ in range(100):
        written = read_address(folder)
        if not written or written["pid"] != pid:
            return
        try:
            (Path(folder) / ADDRESS).unlink(missing_ok=True)
            return
        except PermissionError:   # a reader holds it open for a moment, on a system that keeps it from being deleted
            time.sleep(0.02)
        except OSError:
            return


def end_serving_within(folder):
    """End outright each serving process, and its watcher, whose address a serving folder within `folder` records,
    where the process alive with that id started then -> how many it ended. A process serving a project outside
    `folder` is left as it stands, so a run ends only what its own project root's work started."""
    ended = 0
    for written in sorted(Path(folder).glob("**/" + PROCESS + "/" + ADDRESS)):
        address = read_address(written.parent)
        if _end_recorded(written.parent, address, disposed=True):
            forget_address(written.parent, address["pid"])
            ended += 1
        if address:
            end_outright(address.get("watcher"), address.get("watcher_started"))
    return ended


def _wait_gone(pid, started, seconds):
    until = time.monotonic() + seconds
    while started and process_started(pid) == started and time.monotonic() < until:
        time.sleep(0.05)
    return not started or process_started(pid) != started


# -- the service's requests, made over HTTP on the machine's own address

def _quoted(root):
    from urllib.parse import quote
    return quote(str(Path(root)), safe="")


def _request(address, method, path, body=None, timeout=None, headers=()):
    """-> (status, headers, the JSON body or None) of one request to the address, bearing its key. It raises
    TimeoutError where no answer comes within `timeout`, LIVE where none is given, and OSError, an HTTPException or a
    ValueError where anything but an answer in the service's form comes."""
    connection = http.client.HTTPConnection(address.get("host", "127.0.0.1"), int(address["port"]), timeout=LIVE if timeout is None else timeout)
    try:
        sent = {"Authorization": "Bearer " + str(address["key"]), **dict(headers)}
        data = None if body is None else json.dumps(body).encode("utf-8")
        if data is not None:
            sent["Content-Type"] = "application/json"
        connection.request(method, path, body=data, headers=sent)
        answer = connection.getresponse()
        payload = answer.read()
        return answer.status, answer.headers, (json.loads(payload) if payload else None)
    finally:
        connection.close()


def _names(headers, root, pid):
    """Whether an answer names the project root and the process its folder records: the project's own process's."""
    return headers is not None and headers.get(ROOT_HEADER) == _quoted(root) and headers.get(PROCESS_HEADER) == str(pid)


def _retry(headers):
    try:
        return max(0.05, float(headers.get("Retry-After") or 1))
    except (TypeError, ValueError):
        return 1.0


ANSWERED_NOT = (OSError, http.client.HTTPException, ValueError)


# -- the routing of a search, decided from the folder its files stand in

def is_served(root, project=None):
    """-> whether a search of the files standing in `root` is sent to a serving process: where the folder is the
    project's own folder, `project` where a test names the project it wrote, else `home()`. It is decided from the
    folder alone, never from the project root it resolves to, so a worktree copy of the project, whose project root is
    the project's, is searched in its asker's own process."""
    served = Path(project).resolve() if project else home()
    return os.path.normcase(str(Path(root).resolve())) == os.path.normcase(str(served))


def search_of(root, target=CURRENT_OPERATIVE, commit=None, paths=None, project=None, owner=None, cover=None, scratch=None,
              verify_contents=False, quiet=True):
    """-> what answers a search over the files standing in `root`, the SDK's one entry for every caller: a `Served`
    requesting each search of the project's serving process where `root` is the project's own folder (`is_served`),
    else a `Local`, searching in the asker's own process under that folder's search lock. `owner`, given by a test,
    is the process a serving process the SDK starts ends with; `cover` and `scratch`, given by a test, reach a search
    in the asker's process alone."""
    if is_served(root, project):
        if cover is not None or scratch is not None:
            raise ValueError("a search of the project's own folder covers the project's files in its own scratch space")
        return Served(root, target, commit, paths, owner=owner, verify_contents=verify_contents)
    return Local(root, target, commit, paths, cover=cover, scratch=scratch, verify_contents=verify_contents, quiet=quiet)


class Searcher:
    """A search over one project's files and one target, as the SDK gives it: each search method of `Search`, and
    `snapshot_code`, asked of whatever answers it. Nothing stays open between calls."""

    def __init__(self, root, target=CURRENT_OPERATIVE, commit=None, paths=None, verify_contents=False):
        self.root = Path(root).resolve()
        self.target, self.commit, self.named = target or CURRENT_OPERATIVE, commit, bool(commit)
        self.paths = [p.replace("\\", "/").strip("/") for p in paths or []]
        self.verify_contents = verify_contents

    def _given(self):
        return {"target": self.target, "commit": self.commit if self.named else None, "paths": self.paths or None,
                "verify_contents": bool(self.verify_contents)}

    def citers(self, citation, narrowed=None):
        return self._call("citers", [citation, narrowed])

    def cited_sections(self, narrowed=None):
        return self._call("cited_sections", [narrowed])

    def lines(self, citation, narrowed=None):
        return self._call("lines", [citation, narrowed])

    def terms(self, term, narrowed=None, exact=False):
        return self._call("terms", [term, narrowed], {"exact": exact})

    def code_structure(self, structure, name, narrowed=None):
        return self._call("code_structure", [structure, name, narrowed])

    def pattern(self, expression, narrowed=None):
        return self._call("pattern", [expression, narrowed])

    def meaning(self, passage, narrowed=None, limit=None, start=None):
        return self._call("meaning", [passage, narrowed], {"limit": limit, "start": start})

    def snapshot_code(self):
        return self._call("snapshot_code")

    def close(self):
        """Nothing stays open between calls, so nothing is closed."""

    def _answered(self, value, commit):
        if not self.named:
            self.commit = commit
        return value


def _searched(root, given, call, args=(), kwargs=None, cover=None, scratch=None, quiet=True, locked=False):
    """-> (what one search gives, the commit it read): a `Search` opened over the target given, asked one call, and
    closed, so nothing of the scratch space stays open once it answers."""
    if call not in CALLS:
        raise ValueError(f"no search `{call}`: a search is one of {', '.join(CALLS)}")
    search = Search(root, cover=cover, scratch=scratch, quiet=quiet, target=given.get("target") or CURRENT_OPERATIVE, commit=given.get("commit"),
                    paths=given.get("paths"), verify_contents=bool(given.get("verify_contents")), locked=locked)
    try:
        value = search.snapshot_code() if call == "snapshot_code" else getattr(search, call)(*args, **(kwargs or {}))
        return value, search.commit
    finally:
        search.close()


class Local(Searcher):
    """A search of a copy of the project's files, a worktree copy among them, or of a project a test wrote: each
    call runs in its asker's own process, holding that folder's search lock while it runs, taken once the search has
    passed its checks of what it requires and of the commit it was given, so searches of one such folder made at once
    wait their turn and none fails on its index."""

    def __init__(self, root, target=CURRENT_OPERATIVE, commit=None, paths=None, cover=None, scratch=None, verify_contents=False, quiet=True):
        super().__init__(root, target, commit, paths, verify_contents)
        self.cover, self.scratch, self.quiet = cover, scratch, quiet

    def _call(self, call, args=(), kwargs=None):
        return self._answered(*_searched(self.root, self._given(), call, args, kwargs, self.cover, self.scratch, self.quiet, locked=True))


# -- a search's result and its error, carried between the serving process and its searcher

def _carried(item):
    return {"place": [item.path, item.lineage, item.key, item.first, item.last, item.stands, item.apart]} if isinstance(item, Place) else {"text": str(item)}


def _uncarried(item):
    return Place(*item["place"]) if "place" in item else item["text"]


def _value_data(value):
    if not isinstance(value, Result):
        return {"value": value}
    return {"result": {"coverage": value.coverage, "kind": value.kind, "query": value.query, "narrowed": value.narrowed, "run_as": value.run_as, "completeness": value.completeness,
                       "places": [_carried(p) for p in value.places], "notes": [_carried(n) for n in value.notes], "target": value.target,
                       "commit": value.commit, "last_commit": value.last_commit, "snapshot": value.snapshot, "operative": value.operative,
                       "names_nothing": value.names_nothing, "kept": value.kept, "exact": value.exact, "part": list(value.part) if value.part else None,
                       "name": value.name or value.key()}}


def _value_of(data):
    if "result" not in data:
        return data.get("value")
    held = data["result"]
    result = Result(held["kind"], held["query"], held["narrowed"], held["run_as"], held["completeness"], [_uncarried(p) for p in held["places"]],
                    [_uncarried(n) for n in held["notes"]], target=held["target"], commit=held["commit"], part=tuple(held["part"]) if held["part"] else None,
                    names_nothing=held["names_nothing"], exact=held["exact"])
    result.coverage = held.get("coverage", "unverified")
    result.last_commit, result.snapshot, result.operative, result.kept, result.name = held["last_commit"], held["snapshot"], held["operative"], held["kept"], held["name"]
    if result.name != result.key():
        raise ValueError("Served result content or coverage does not match its key")
    return result


def _error_data(error):
    kind = ("requirements" if isinstance(error, MissingRequirements) else "cannot" if isinstance(error, CannotSearch)
            else "pattern" if isinstance(error, re.error) else "refused" if isinstance(error, ValueError) else "failed")
    return {"kind": kind, "said": str(error) if kind != "failed" else f"{type(error).__name__}: {error}"}


def _raised(error):
    """Raise again the error a search raised in the serving process, as the kind of error it was."""
    kinds = {"requirements": MissingRequirements, "cannot": CannotSearch, "refused": ValueError, "pattern": re.error}
    said = error.get("said", "")
    if error.get("kind") not in kinds:
        said = f"{SKILL}: the search failed in the process serving it: {said}"
    raise kinds.get(error.get("kind"), RuntimeError)(said)


# -- the SDK's client of the serving process

class Served(Searcher):
    """Each search method of `Search`, and `snapshot_code`, requested of the project's serving process.

    Up: it reads the address in PROCESS and asks the liveness and the readiness checks. An answer is the project's own
    process's only where it names the project root and the process PROCESS records. Where no address is written, or
    anything else answers at it, a refusal among it, or it is silent past LIVE while the run record names no search
    begun within RUN that still runs, the address is one left by a process gone: it ends outright the process PROCESS
    records where that process is the one alive, then starts a process through a launcher (`launch`) and waits up to
    READY for a ready one, starting no other in that time. A live process not ready, or silent while a search it began
    within RUN runs, is waited on, counting nothing.

    Search: it POSTs the search and polls its status until it answers, however long the searches ahead take. Where a
    POST is answered 503 or the status withdrawn it goes back to Up and requests the search again. Where the process
    is lost, it reads the lost process's run record at once, as `mark_run` has a search's ending recorded: its search
    run past RUN stops and says why; its search named as running is counted against it, TRIES such losses stopping
    it; every other is requested again with nothing counted. STARTS starts that never serve stop it too, saying what
    the last process to fail wrote. Its reply is the result, or the error the search raised, raised again here."""

    def __init__(self, root, target=CURRENT_OPERATIVE, commit=None, paths=None, owner=None, verify_contents=False):
        super().__init__(root, target, commit, paths, verify_contents)
        self.owner, self.folder, self._checked = owner, self.root / PROCESS, False

    def _call(self, call, args=(), kwargs=None):
        if not self._checked:
            # what the search requires is asked here before any process is started, so a search lacking it stops at once
            check_requirements(self.root)
            self._checked = True
        body = {"call": call, "args": list(args), "kwargs": kwargs or {}, "search": self._given(),
                "generation": os.environ.get("SPEC_OF_RECORD_GENERATION")}
        losses, starts, key = 0, {"count": 0, "at": None, "first": None}, secrets.token_hex(16)
        while True:
            address = self._up(starts)
            try:
                status, headers, data = _request(address, "POST", f"/{VERSION}/searches", body, headers={"Idempotency-Key": key})
            except ANSWERED_NOT:
                continue   # what answers at the address is weighed again by Up
            if not _names(headers, self.root, address["pid"]):
                continue
            if status == 503:
                time.sleep(_retry(headers))
                continue
            if status == 404:
                raise NotServed(f"{SKILL}: the process serving the project does not serve the version `{VERSION}` of the search's service, "
                                f"though it serves the search's code as the project's files hold it: {(data or {}).get('error', '')}")
            if status != 202 or not headers.get("Location"):
                raise NotServed(f"{SKILL}: the process serving the project answered the search with {status}: {(data or {}).get('error', '')}")
            location = headers["Location"]
            how, data = self._await(address, location)
            if how == "done":
                self._let_go(address, location)
                if data.get("state") == "failed":
                    _raised(data.get("error", {}))
                value = _value_of(data["answer"])
                if isinstance(value, Result):
                    value.served = data.get("served")
                return self._answered(value, data["answer"].get("commit", data.get("commit")))
            if how == "withdrawn":
                self._let_go(address, location)
            else:
                # the process is lost: its run record, read at once, says how the search ended
                record, search = read_run(self.folder, address["pid"]) or {}, location.rsplit("/", 1)[-1]
                if record.get("search") == search:
                    past = record.get("state") == RUN_PAST or (record.get("state") == RUNNING and time.time() - record.get("began", 0) > RUN)
                    if past:
                        raise NotServed(f"{SKILL}: the search ran past {RUN} seconds, the most one search may run, so its process was ended and it is not sent again: {record.get('asked', '')}")
                    if record.get("state") == RUNNING:
                        losses += 1
                        if losses >= TRIES:
                            raise NotServed(f"{SKILL}: the process running the search was lost {losses} times while it ran it, so it is not sent again: {record.get('asked', '')}")
            key = secrets.token_hex(16)

    def _probe(self, address):
        """-> (what answers at the address, the seconds to wait before asking again)."""
        status = headers = None
        for path in ("/health/live", "/health/ready"):
            try:
                status, headers, _ = _request(address, "GET", path)
            except TimeoutError:
                return (BUSY, 0) if self._busy(address) else (GONE, 0)
            except ANSWERED_NOT:
                return GONE, 0
            if not _names(headers, self.root, address["pid"]) or (path == "/health/live" and status != 200):
                return GONE, 0
        if status == 200:
            return READY_NOW, 0
        return (NOT_READY, _retry(headers)) if status == 503 else (GONE, 0)

    def _busy(self, address):
        """Whether a silent process is busy: the process its folder records is alive, and its run record names a search
        it began within RUN that still runs, as a search holding the interpreter's lock through one long match keeps
        it silent."""
        if process_started(address["pid"]) != address["started"]:
            return False
        record = read_run(self.folder, address["pid"]) or {}
        return record.get("state") == RUNNING and time.time() - record.get("began", 0) <= RUN

    def _up(self, starts):
        """-> the address of the project's own process once it is ready, a process started where none is up."""
        while True:
            address = read_address(self.folder)
            verdict, wait = self._probe(address) if address else (GONE, 0)
            if verdict == READY_NOW:
                starts["at"] = None   # the start served, so it is no start that never served
                return address
            if verdict in (NOT_READY, BUSY):
                time.sleep(min(wait or 0.2, LIVE))
                continue
            if starts["at"] is not None and time.monotonic() - starts["at"] < READY:
                time.sleep(0.05)
                continue
            if starts["at"] is not None:
                starts["count"], starts["at"] = starts["count"] + 1, None
                if starts["count"] >= STARTS:
                    raise NotServed(self._never_served(starts))
            _end_recorded(self.folder, address)
            starts["first"] = starts["first"] or time.time()
            launch(self.root, owner=self.owner)
            starts["at"] = time.monotonic()

    def _never_served(self, starts):
        said = ""
        try:
            if (self.folder / FAILURE).stat().st_mtime >= starts["first"] - 1:
                said = (self.folder / FAILURE).read_text(encoding="utf-8").strip()
        except OSError:
            pass
        return (f"{SKILL}: no process came to serve the project's searches: {starts['count']} were started, and none was ready within {READY} seconds of its start. "
                + (f"The last to fail wrote: {said}" if said else "None wrote why it failed."))

    def _await(self, address, location):
        """-> ("done", the status), ("withdrawn", None) or ("lost", None): the status polled until the search ends,
        each poll asking the process to wait for its end up to POLL seconds."""
        wait = max(0, min(POLL, LIVE - 1))
        while True:
            try:
                status, headers, data = _request(address, "GET", location, timeout=LIVE + wait, headers={"Prefer": f"wait={wait}"})
            except ANSWERED_NOT:
                if self._probe(address)[0] == GONE:
                    return "lost", None
                time.sleep(0.05)
                continue
            if not _names(headers, self.root, address["pid"]):
                return "lost", None
            if status == 202:
                if not wait:
                    time.sleep(min(_retry(headers), 0.2))
                continue
            if status == 200:
                return ("withdrawn", None) if (data or {}).get("state") == "withdrawn" else ("done", data or {})
            if status == 404:
                raise NotServed(f"{SKILL}: the process serving the project does not serve the version `{VERSION}` of the search's service")
            return "lost", None   # its status is gone

    def _let_go(self, address, location):
        try:
            _request(address, "DELETE", location)
        except ANSWERED_NOT:
            pass


def served_code(root):
    """-> the search's script a serving process over `root` runs: the one the project's files hold, so it serves the
    code they hold, or this one where they hold none, as a project a test wrote does."""
    held = Path(root) / ".ai" / "skills" / "lib" / "search.py"
    return held.resolve() if held.is_file() else Path(__file__).resolve()


NEW_PROCESS_GROUP, BREAKAWAY_FROM_JOB, NO_WINDOW = 0x00000200, 0x01000000, 0x08000000

# the working folder of every process the serving machinery starts: the folder holding the search's own code, which no
# caller removes, so no such process holds a project's serving folder open by standing in it
STANDS_IN = Path(__file__).resolve().parent


def _start(argv, cwd, detached=True):
    """-> a process started with no console and none of its starter's input or output; `detached`, in a session and
    process group of its own, out of its starter's job wherever the system lets it leave."""
    given = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True, cwd=str(cwd))
    if os.name == "nt":
        # A Windows venv redirector starts another process without forwarding the
        # console flags. Launch the interpreter directly, as multiprocessing does,
        # and let it use the selected environment's executable and packages.
        base = getattr(sys, "_base_executable", sys.executable)
        if argv[0] == sys.executable and base and os.path.normcase(base) != os.path.normcase(sys.executable):
            given.update(executable=base, env=dict(os.environ, __PYVENV_LAUNCHER__=sys.executable))
        # A detached console application can leave its children without a console to inherit.
        # Give both the server and its watcher a non-interactive console with no visible window.
        flags = NO_WINDOW | (NEW_PROCESS_GROUP if detached else 0)
        try:
            return subprocess.Popen(argv, creationflags=flags | BREAKAWAY_FROM_JOB, **given)
        except OSError:   # the starter's job lets no process leave it
            return subprocess.Popen(argv, creationflags=flags, **given)
    return subprocess.Popen(argv, start_new_session=detached, **given)


def _handed():
    return {name: globals()[name] for name in BOUNDS}


def launch(root, owner=None, began_with=None):
    """Start a process serving the project in `root` apart from the asker's own: a launcher is started that starts the
    serving process and ends at once, and is waited for, so the serving process stands in a session and process group
    of its own, out of the asker's job wherever the system allows, with no console and none of the asker's input or
    output, and its parent is gone, so no process tree walked from the asker by its parent links holds it. `owner` is a
    process it ends with; `began_with`, given by a test, the code of the search it is told it started with. Where
    `owner` is given and no longer alive, it starts nothing and stops, saying so, so a searcher its ended test left
    asks for no serving process that no owner's ending would end."""
    root = Path(root).resolve()
    owner_started = process_started(owner) if owner else None
    if owner and not owner_started:
        raise CannotSearch(f"{SKILL}: the search's owner, process {owner}, has ended, so no process is started to serve it")
    folder = root / PROCESS
    folder.mkdir(parents=True, exist_ok=True)
    given = {"root": str(root), "owner": owner, "owner_started": owner_started, "began_with": began_with, "bounds": _handed()}
    _start([sys.executable, "-B", str(served_code(root)), "--launch", json.dumps(given)], STANDS_IN).wait()


def dispose(root, project=None):
    """Dispose of the process serving the project in `root` -> whether one was up. It DELETEs the process's resource,
    which has the process stand down. It then waits for the process to end and to let go of every file it and its
    watcher held. It ends the process outright, by what its folder records, where anything but that process answers at
    its address, or where the search it ran has not finished STAND after the DELETE. It then marks the search the run
    record names as `mark_run` has it. `project` is the project's own folder where a test names the one it wrote; a
    dispose reads the serving folder of `root` either way."""
    root = Path(root).resolve()
    folder = root / PROCESS
    address = read_address(folder)
    if not address or process_started(address["pid"]) != address["started"]:
        return False
    pid, started = address["pid"], address["started"]
    try:
        status, headers, _ = _request(address, "DELETE", f"/{VERSION}/process")
        own = status == 202 and _names(headers, root, pid)
    except ANSWERED_NOT:
        own = False
    if own:
        record = read_run(folder, pid) or {}
        running, since = record.get("search") if record.get("state") == RUNNING else None, time.monotonic()
        while process_started(pid) == started:
            record = read_run(folder, pid) or {}
            still = running and record.get("search") == running and record.get("state") == RUNNING
            if (still and time.monotonic() - since > STAND) or time.monotonic() - since > STAND + KEEP + LIVE:
                break
            time.sleep(0.05)
    if process_started(pid) == started:
        _end_recorded(folder, address, disposed=True)
    if not _wait_gone(address.get("watcher"), address.get("watcher_started"), 5):
        end_outright(address.get("watcher"), address.get("watcher_started"))
    released(pid, started)
    released(address.get("watcher"), address.get("watcher_started"))
    return True


def watch(root, pid, started, owner=None, owner_started=None):
    """The watcher, a small process the serving process starts beside it as it takes the serving lock. While the
    serving process lives, it ends it outright where its `owner`, given by a test, has ended, marking the search its
    run record names as ended by a dispose, as the owner's teardown would have disposed of it, and where that search
    began more than RUN ago and has not ended, marking it run past RUN, whatever the search holds of the serving
    process's own interpreter and whether or not any searcher waits on it. Either way it removes the address the
    process wrote, as the process does at its own ending. It ends as the serving process ends."""
    folder = Path(root) / PROCESS
    while process_started(pid) == started:
        record = read_run(folder, pid) or {}
        owner_gone = bool(owner) and process_started(owner) != owner_started
        if owner_gone or (record.get("state") == RUNNING and time.time() - record.get("began", 0) > RUN):
            mark_run(folder, pid, disposed=owner_gone)
            end_outright(pid, started)
            forget_address(folder, pid)
            return 0
        time.sleep(max(0.05, min(1.0, RUN / 10)))
    return 0


# -- the serving process

class _Listening(http.server.ThreadingHTTPServer):
    """The service's listener on the machine's own address, at the port the system gives it free."""
    allow_reuse_address = False
    daemon_threads = True

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)   # no name of the machine looked up
        self.server_name, self.server_port = self.server_address[:2]


class _Answering(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *args):
        pass

    def do_GET(self):
        self.server.service.answer(self, "GET")

    def do_POST(self):
        self.server.service.answer(self, "POST")

    def do_DELETE(self):
        self.server.service.answer(self, "DELETE")


class Service:
    """The serving process's state, which its threads share under one condition: its state (starting, idle, searching,
    standing down, ended), its one queue in the order searches arrive, each search's status, and the search running."""

    def __init__(self, root, began_with, owner, owner_started):
        self.root, self.folder = root, root / PROCESS
        self.me, self.started, self.since = os.getpid(), process_started(os.getpid()), time.monotonic()
        self.began_with, self.owner, self.owner_started = began_with, owner, owner_started
        self.key, self.state, self.cond = secrets.token_urlsafe(32), "starting", threading.Condition()
        self.queue, self.items, self.keys, self.running, self.last = collections.deque(), {}, {}, None, time.monotonic()

    def live(self):
        return {"root": str(self.root), "pid": self.me, "started": self.started, "state": self.state, "version": VERSION,
                "held": len(self.queue) + (1 if self.running else 0), "loads": MODEL_LOADS, "threads": model_threads()}

    def answer(self, handler, method):
        """Answer one request: each answer names the project root and the process, and a request without the key is
        refused as unauthorized."""
        try:
            status, body, headers = self._answered(handler, method)
            data = b"" if body is None else json.dumps(body).encode("utf-8")
            handler.send_response(status)
            handler.send_header(ROOT_HEADER, _quoted(self.root))
            handler.send_header(PROCESS_HEADER, str(self.me))
            for name, value in headers:
                handler.send_header(name, value)
            if data:
                handler.send_header("Content-Type", "application/json")
            handler.send_header("Content-Length", str(len(data)))
            handler.end_headers()
            handler.wfile.write(data)
        except (ConnectionError, OSError):
            pass

    def _answered(self, handler, method):
        if not hmac.compare_digest(handler.headers.get("Authorization", ""), "Bearer " + self.key):
            return 401, {"error": "a request bears the key the process wrote beside its address"}, [("WWW-Authenticate", "Bearer")]
        length = int(handler.headers.get("Content-Length") or 0)
        try:
            body = json.loads(handler.rfile.read(length)) if length else None
        except ValueError:
            body = None
        parts = [p for p in handler.path.split("?")[0].split("/") if p]
        if method == "GET" and parts == ["health", "live"]:
            with self.cond:
                return 200, self.live(), []
        if method == "GET" and parts == ["health", "ready"]:
            with self.cond:
                state = self.state
            if state in ("idle", "searching"):
                return 200, {"state": state}, []
            return 503, {"state": state}, [("Retry-After", "0" if state == "starting" else "1")]
        if not parts or not re.fullmatch(r"v\d+", parts[0]):
            return 404, {"error": "no such resource"}, []
        if method == "POST" and parts[1:] == ["searches"]:
            # the search's own code is weighed as each search is requested, before the version it names
            try:
                changed = code_reading() != self.began_with
                if isinstance(body, dict) and body.get("generation"):
                    changed |= body["generation"] != os.environ.get("SPEC_OF_RECORD_GENERATION")
            except OSError:
                changed = True
            if changed:
                self.stand_down()
                return 503, {"error": "the search's own code changed under the process, which stands down"}, [("Retry-After", "1")]
        if parts[0] != VERSION:
            return 404, {"error": f"the version `{parts[0]}` is not served: this process serves `{VERSION}`"}, []
        if method == "POST" and parts[1:] == ["searches"]:
            return self._accept(body, handler.headers.get("Idempotency-Key"))
        if len(parts) == 3 and parts[1] == "searches" and method == "GET":
            return self._status(parts[2], handler.headers.get("Prefer", ""))
        if len(parts) == 3 and parts[1] == "searches" and method == "DELETE":
            with self.cond:
                held = self.items.pop(parts[2], None)
                self.cond.notify_all()
            return (204, None, []) if held else (410, {"error": "no such status, deleted or expired"}, [])
        if method == "DELETE" and parts[1:] == ["process"]:
            self.stand_down()
            return 202, {"state": "standing down"}, []
        return 404, {"error": "no such resource"}, []

    def _accept(self, body, key):
        with self.cond:
            if self.state not in ("idle", "searching"):
                return 503, {"state": self.state}, [("Retry-After", "0" if self.state == "starting" else "1")]
            search = self.keys.get(key) if key else None
            if search not in self.items:
                if not isinstance(body, dict) or body.get("call") not in CALLS:
                    return 400, {"error": "no search the service makes"}, []
                search = secrets.token_hex(8)
                self.items[search] = {"state": "queued", "body": body, "set": None}
                if key:
                    self.keys[key] = search
                self.queue.append(search)
                self.state = "searching"
                self.cond.notify_all()
            state = self.items[search]["state"]
        return 202, {"state": state}, [("Location", f"/{VERSION}/searches/{search}"), ("Retry-After", "1")]

    def _status(self, search, prefer):
        """Reading a status changes nothing: it is waited on, up to what the request prefers, while the search is
        queued or running."""
        asked = re.search(r"wait=(\d+(?:\.\d+)?)", prefer)
        until = time.monotonic() + min(float(asked.group(1)) if asked else 0.0, LIVE)
        with self.cond:
            while search in self.items and self.items[search]["state"] in ("queued", RUNNING) and time.monotonic() < until:
                self.cond.wait(until - time.monotonic())
            item = self.items.get(search)
            if item is None:
                return 410, {"error": "no such status, deleted or expired"}, []
            if item["state"] in ("queued", RUNNING):
                return 202, {"state": item["state"]}, [("Retry-After", "1")]
            return 200, {"state": item["state"], **item.get("outcome", {})}, []

    def stand_down(self):
        """Stand down, on a change of code or a dispose: answer that it is not ready and accept no search, withdraw
        each search queued behind the one it runs, and finish that one."""
        with self.cond:
            if self.state in ("standing down", "ended"):
                return
            self.state = "standing down"
            for search in self.queue:
                self.items[search].update(state="withdrawn", set=time.monotonic())
                self.items[search].pop("body", None)
            self.queue.clear()
            self.cond.notify_all()

    def work(self):
        """The one queue processor: it runs the searches first in, first out, one at a time, recording in its run
        record which search it runs and when it began it, and marking it ended there as it ends."""
        while True:
            with self.cond:
                while not self.queue and self.state != "ended":
                    self.cond.wait(0.5)
                if self.state == "ended":
                    return
                search = self.queue.popleft()
                item = self.items[search]
                item["state"], self.running = RUNNING, search
                self.cond.notify_all()
            body, began = item.pop("body"), time.time()
            record = {"pid": self.me, "started": self.started, "search": search, "asked": _described(body), "began": began, "state": RUNNING}
            try:
                _write_json(_run_record(self.folder, self.me), record)
            except OSError:
                pass
            try:
                value, commit = _searched(self.root, body.get("search") or {}, body["call"], body.get("args") or [], body.get("kwargs") or {})
                state, outcome = "answered", {"answer": dict(_value_data(value), commit=commit)}
            except Exception as error:
                state, outcome = "failed", {"error": _error_data(error)}
            ended = time.time()
            try:
                _write_json(_run_record(self.folder, self.me), dict(record, state=ENDED, ended=ended))
            except OSError:
                pass
            outcome["served"] = {"process": self.me, "began": began, "ended": ended, "threads": model_threads(), "loads": MODEL_LOADS}
            with self.cond:
                item.update(state=state, outcome=outcome, set=time.monotonic())
                self.running, self.last = None, time.monotonic()
                if self.state == "searching" and not self.queue:
                    self.state = "idle"
                self.cond.notify_all()

    def tend(self):
        """-> why the process ends, once it should: its owner ended; standing down, or idle IDLE after its last
        search, with no search held and no status kept. Each status finished or withdrawn is let go KEEP after it was
        set, and each run record of a process gone is deleted once KEEP has passed since this one started."""
        now = time.monotonic()
        if self.owner and process_started(self.owner) != self.owner_started:
            return "owner"
        with self.cond:
            for search, item in list(self.items.items()):
                if item["set"] is not None and now - item["set"] > KEEP:
                    del self.items[search]
            kept = sum(1 for item in self.items.values() if item["set"] is not None)
            held = len(self.queue) + (1 if self.running else 0)
            if held == 0 and kept == 0 and self.state == "standing down":
                return "stood down"
            if held == 0 and kept == 0 and self.state == "idle" and now - self.last > IDLE:
                return "idle"
        if now - self.since > KEEP:
            for path in self.folder.glob("run-*.json"):
                held = _read_json(path) or {}
                if held.get("pid") != self.me and process_started(held.get("pid")) != held.get("started"):
                    try:
                        path.unlink()
                    except OSError:
                        pass
        return None


def _described(body):
    """-> a few words saying which search a request asked, for a run record's reader."""
    args = [a for a in body.get("args") or [] if a]
    return f"{body.get('call')} {json.dumps(args)[:200]} over `{(body.get('search') or {}).get('target') or CURRENT_OPERATIVE}`"


def start_watcher(root, pid, started, owner=None, owner_started=None):
    """Start the watcher of the serving process `pid`, working from the folder holding the search's code, never from
    the serving folder -> the watcher's process."""
    return _start([sys.executable, "-B", str(Path(__file__).resolve()), "--watch",
                   json.dumps({"root": str(root), "pid": pid, "started": started, "owner": owner,
                               "owner_started": owner_started, "bounds": _handed()})], STANDS_IN, detached=False)


def serve(root, owner=None, owner_started=None, began_with=None):
    """The serving process over the project in `root`.

    Election: it takes the project's serving lock in PROCESS, the operating system's, freed if it dies, and holds it for
    its whole life, ending as soon as it finds another live process's address written, waiting for the lock while none
    is, and ending READY after it started without taking it. Holding it, it starts its watcher (`watch`), and before it
    loads anything it listens on 127.0.0.1 at the port the system gives it free and writes that address, a key it made,
    its process id and when it started in PROCESS. Where it fails before it is ready, or is not ready READY after it
    started, it writes why in PROCESS, deletes its address and ends.

    It answers the liveness and readiness checks apart from its queue processor, takes each search into its one queue
    and runs them one at a time (`Service.work`) over the code it started with, `began_with` where a test names other,
    filing and finding each kept answer under that reading alone. It loads the model on the first search needing a
    vector and keeps it. Whenever no search runs, it holds no file of the scratch space open. It ends IDLE after its
    last search, once stood down, and as soon as `owner`, where given, ends, deleting its address as it ends."""
    global _OWN_READING
    root = Path(root).resolve()
    folder = root / PROCESS
    folder.mkdir(parents=True, exist_ok=True)
    me, since, lock = os.getpid(), time.monotonic(), FileLock(folder / SERVING_LOCK)
    while not lock.take(wait=False):
        other = read_address(folder)
        if other and other["pid"] != me and process_started(other["pid"]) == other["started"]:
            return 0
        if time.monotonic() - since > READY or (owner and process_started(owner) != owner_started):
            return 0
        time.sleep(0.05)
    service = Service(root, began_with, owner, owner_started)

    def ended(code):
        with service.cond:
            service.state = "ended"
            service.cond.notify_all()
        forget_address(folder, me)
        lock.free()
        os._exit(code)

    try:
        watcher = start_watcher(root, me, service.started, owner, owner_started)
        listening = _Listening(("127.0.0.1", 0), _Answering)
        listening.service = service
        threading.Thread(target=listening.serve_forever, kwargs={"poll_interval": 0.2}, daemon=True).start()
        _write_json(folder / ADDRESS, {"host": "127.0.0.1", "port": listening.server_address[1], "key": service.key, "pid": me,
                                       "started": service.started, "root": str(root), "watcher": watcher.pid, "watcher_started": process_started(watcher.pid)})
        _OWN_READING = service.began_with = began_with or code_reading()
        check_requirements(root)
        if time.monotonic() - since > READY:
            raise TimeoutError(f"it was not ready within {READY} seconds of its start")
        with service.cond:
            if service.state == "starting":
                service.state, service.last = "idle", time.monotonic()
        threading.Thread(target=service.work, daemon=True).start()
    except BaseException as error:
        try:
            (folder / FAILURE).write_text(f"the process {me} failed before it was ready: {type(error).__name__}: {error}\n", encoding="utf-8")
        except OSError:
            pass
        ended(1)
    while True:
        time.sleep(0.1)
        why = service.tend()
        watcher.poll()
        if why:
            if why == "owner":
                mark_run(folder, me, disposed=True)
            else:
                try:
                    _run_record(folder, me).unlink()
                except OSError:
                    pass
            ended(0)


def internal(argv):
    """The serving process's own steps, run by this script as a process of its own: --launch, which starts the serving
    process and ends at once; --serve, the serving process; and --watch, its watcher. Each is given what it serves and
    the bounds its starter holds."""
    if len(argv) != 2 or argv[0] not in ("--launch", "--serve", "--watch"):
        return 2
    given = json.loads(argv[1])
    for name, value in (given.get("bounds") or {}).items():
        if name in BOUNDS:
            globals()[name] = value
    if argv[0] == "--launch":
        _start([sys.executable, "-B", str(Path(__file__).resolve()), "--serve", argv[1]], STANDS_IN)
        return 0
    if argv[0] == "--serve":
        return serve(given["root"], owner=given.get("owner"), owner_started=given.get("owner_started"), began_with=given.get("began_with"))
    return watch(given["root"], given["pid"], given["started"], given.get("owner"), given.get("owner_started"))


# ---------------------------------------------------------------------------------------------------------------------
# The entry script's actions

def files_worked_over():
    """-> the folder holding the files a search naming no project works over: the nearest folder at or above the
    working directory that holds the search's own skill, as the project root and each copy of the project's files do,
    whichever holds the script being run. It is told from the files. Where the working directory lies in no such
    folder, the search answers over the one its own script stands in."""
    here = Path.cwd().resolve()
    return next((p for p in (here, *here.parents) if (p / ".ai" / "skills" / SKILL).is_dir()), Path(__file__).resolve().parents[3])


class Asked:
    """What one run of the entry script asked: the project, the values its action takes, the paths it is narrowed to,
    the target and the commit it names, and the part of a ranking it asks for."""

    def __init__(self, root, values, narrowed, target, commit, part, exact=False, output=None):
        self.root, self.values, self.narrowed, self.target, self.commit, self.part = root, values, narrowed, target, commit, part
        self.exact, self.output = exact, output

    def search(self):
        """-> the search over the project and the target asked for, the operative files as they stand where none is
        named, as the SDK gives it: requested of the project's serving process, or run in this process over a copy."""
        return search_of(self.root, target=self.target or CURRENT_OPERATIVE, commit=self.commit, paths=self.narrowed if self.target == WORKING else None, quiet=False)


def stopping(action):
    """-> an action that stops with its reason in place of an answer: with the exit code 1 where something the search
    requires is missing or a commit's files cannot be searched, and 2 where it was asked what the search refuses."""
    def run(asked):
        try:
            return action(asked)
        except (MissingRequirements, CannotSearch) as e:
            print(e)
            return 1
        except (ValueError, re.error) as e:
            print(f"{SKILL}: {e}")
            return 2
    return run


def _places(asked, ask):
    """-> 0, one search run and its whole result written to the file `--output` names: printed, where it was written
    and how many places it holds, with each thing the question named nothing by and, where it found no place, the notes
    saying why, and never the places themselves."""
    search = asked.search()
    result = ask(search)
    search.close()
    result.write(Path(asked.output))
    print(result.summary(asked.root))
    for nothing in result.names_nothing:
        print("  the question names nothing to ask of: " + nothing)
    for note in result.notes if not result.places else []:
        print("  note: " + note)
    return 0


@stopping
def run_show_citers(asked):
    return _places(asked, lambda search: search.citers(asked.values[0], asked.narrowed))


@stopping
def run_show_cited_sections(asked):
    return _places(asked, lambda search: search.cited_sections(asked.narrowed))


@stopping
def run_show_lines(asked):
    return _places(asked, lambda search: search.lines(asked.values[0], asked.narrowed))


@stopping
def run_show_term_uses(asked):
    return _places(asked, lambda search: search.terms(asked.values[0], asked.narrowed, exact=asked.exact))


@stopping
def run_show_code_structure(asked):
    return _places(asked, lambda search: search.code_structure(asked.values[0], asked.values[1], asked.narrowed))


@stopping
def run_show_similar_passages(asked):
    return _places(asked, lambda search: search.meaning(asked.values[0], asked.narrowed, **asked.part))


@stopping
def run_show_pattern_matches(asked):
    return _places(asked, lambda search: search.pattern(asked.values[0], asked.narrowed))


@stopping
def run_show_snapshot_code(asked):
    search = asked.search()
    code = search.snapshot_code()
    search.close()
    print(code)
    print(f"the snapshot code of `{search.target}`" + (f" under {', '.join('`' + p + '`' for p in search.paths)}" if search.target == WORKING else "")
          + (f" at the commit {search.commit}" if search.target in OF_A_COMMIT else "") + ", as its files now stand")
    return 0


@stopping
def run_check_requirements(asked):
    text, count = requirements_report(asked.root)
    print(text)
    return 1 if count else 0


def run_check_result(asked):
    if not Path(asked.values[0]).is_file():
        print(f"{SKILL}: no file {asked.values[0]}")
        return 2
    problems = Result.check(asked.values[0])
    print("\n".join(problems) if problems else f"{Path(asked.values[0]).name}: a search's result in its form, its content as the search gave it")
    return 1 if problems else 0


@stopping
def run_install_model(asked):
    print(f"{SKILL}: the model's files are in {install_model(asked.root).as_posix()}, where every search of the project finds them")
    return 0


def run_dispose(asked):
    """-> 0, the process serving the project's searches disposed of where one was up, and which was so said."""
    if dispose(asked.root):
        print(f"{SKILL}: the process serving the searches of `{asked.root.as_posix()}` was disposed of; the next search starts another")
    else:
        print(f"{SKILL}: no process serves the searches of `{asked.root.as_posix()}`, so none was disposed of")
    return 0


# The script's actions, stated once: each action's flag, the values it takes, the unit that runs it and what it gives.
# `main` runs an action from this tuple and the usage is written from it, so the actions are read from here alone.
FLAGS = (
    ("--show-citers", "CITATION", run_show_citers, "every place referring to a section, a keyed part or a file"),
    ("--show-cited-sections", "", run_show_cited_sections, "each section, keyed part and file referred to, with every place referring to it"),
    ("--show-lines", "CITATION", run_show_lines, "the lines a Spec of Record address names"),
    ("--show-term-uses", "TERM", run_show_term_uses, "every place using a word, a phrase or an identifier, in every form it takes"),
    ("--show-code-structure", "STRUCTURE NAME", run_show_code_structure, "every unit of code holding a structure: " + ", ".join(STRUCTURES)),
    ("--show-similar-passages", "PASSAGE", run_show_similar_passages, "the places stating the same as a passage, or as a section a Spec of Record address names, in other words"),
    ("--show-pattern-matches", "EXPRESSION", run_show_pattern_matches, "every place a regular expression matches, for a flaw in formatting or structure"),
    ("--show-snapshot-code", "", run_show_snapshot_code, "the present snapshot code of a target's files, read fresh"),
    ("--check-requirements", "", run_check_requirements, "what the search requires, and whether each is present"),
    ("--check-result", "FILE", run_check_result, "whether a result's file is in its form and its content is as the search gave it"),
    ("--install-model", "", run_install_model, "download the model's files, the one action that reaches the network"),
    ("--dispose-serving-process", "", run_dispose, "dispose of the process serving the project's searches, where one is up"),
)
# what an action may be given beside its values: each option's flag, the value it takes and what it sets
OPTIONS = (
    ("--target", "TARGET", "the files to answer over, one of:"),
    ("--commit", "COMMIT", f"the commit a search of {COMMITTED_OPERATIVE} or of {COMMITTED_FIXTURE} answers for, the last where none is named"),
    ("--limit", "N", f"how many places of its ranking --show-similar-passages gives, {RANKED} where none is named"),
    ("--start", "N", "the place of its ranking it gives them from, the first where none is named"),
    ("--paths", "PATH ...", f"answer over these files and folders alone, which a search of {WORKING} requires"),
    ("--exact", "", "--show-term-uses gives only where a phrase's words stand together, and no sentence holding them apart"),
    ("--output", "FILE", "the file a search's whole result is written to, which every search of places requires"),
)
# the actions searching for places, each writing its whole result to the file `--output` names, and no other
WRITES_A_RESULT = tuple(flag for flag, _, run, _ in FLAGS if flag.startswith("--show-") and flag != "--show-snapshot-code")
COVERS = (
    (CURRENT_OPERATIVE, "the operative files as they stand, where none is named"),
    (COMMITTED_OPERATIVE, "the operative files as a commit held them"),
    (CURRENT_FIXTURE, "the fixture files as they stand"),
    (COMMITTED_FIXTURE, "the fixture files as a commit held them"),
    (WORKING, "the working files under the paths given"),
)


def usage():
    """-> the script's usage, written from its actions, its options and its targets as they are stated."""
    def row(flag, metavar, text):
        return f"  {(flag + ' ' + metavar).strip():<39}{text}"

    widest = max(len(target) for target, _ in COVERS)
    out = [f"usage: {SKILL}.py ACTION " + " ".join(f"[{(flag + ' ' + metavar).strip()}]" for flag, metavar, _ in OPTIONS), "",
           "Each search answers one question over the files of Spec of Record's scope and the code, writes its whole result",
           "to the file --output names, and prints where it wrote it and how many places it holds. Every search first",
           "checks everything the search requires. A search of the project's own files is answered by the one process",
           f"serving them, started where none is up and kept in {PROCESS}/;",
           "a search of a copy's files is answered in its own process.", ""]
    out += [row(flag, metavar, text) for flag, metavar, _, text in FLAGS] + [""]
    for flag, metavar, text in OPTIONS:
        out.append(row(flag, metavar, text))
        if flag == "--target":
            out += [" " * 43 + f"{target:<{widest + 2}}{covers}" for target, covers in COVERS]
    return "\n".join(out) + "\n"


USAGE = usage()


def main(argv, root=None):
    root = Path(root).resolve() if root else files_worked_over()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = list(argv[1:])
    narrowed = []
    if "--paths" in args:
        at = args.index("--paths")
        # the paths are the values standing after the flag, up to the next flag
        end = next((n for n in range(at + 1, len(args)) if args[n].startswith("--")), len(args))
        narrowed = args[at + 1:end]
        del args[at:end]
        if not narrowed:
            print(USAGE)
            return 2
    # asking for exact is a search by terms' alone, and takes no value
    exact = "--exact" in args
    if exact:
        args.remove("--exact")
        if "--show-term-uses" not in args:
            print(USAGE)
            return 2
    given = {}
    for flag in [flag for flag, metavar, _ in OPTIONS if flag != "--paths" and metavar]:
        if flag in args:
            at = args.index(flag)
            if at + 1 >= len(args) or args[at + 1].startswith("--"):
                print(USAGE)
                return 2
            given[flag] = args[at + 1]
            del args[at:at + 2]
    part = {}
    for flag in ("--limit", "--start"):
        # a part is asked of a ranking alone, and by a whole number from 1
        if flag in given and (not given[flag].isdigit() or int(given[flag]) < 1 or "--show-similar-passages" not in args):
            print(USAGE)
            return 2
        if flag in given:
            part[flag[2:]] = int(given[flag])
    # an action takes as many values as its statement names, and nothing else
    actions = {flag: (len(metavar.split()), run) for flag, metavar, run, _ in FLAGS}
    if not args or args[0] not in actions or len(args) != 1 + actions[args[0]][0]:
        print(USAGE)
        return 2
    # a search of places writes its whole result to the file its caller names, and runs only where one is named
    if (args[0] in WRITES_A_RESULT) != ("--output" in given):
        print(f"{SKILL}: {args[0]} writes its whole result to the file --output names, and none was named"
              if args[0] in WRITES_A_RESULT else f"{SKILL}: {args[0]} writes no result, so it takes no --output")
        return 2
    return actions[args[0]][1](Asked(root, args[1:], narrowed, given.get("--target"), given.get("--commit"), part, exact, given.get("--output")))


if __name__ == "__main__":
    # run as a process of its own, a serving process, its launcher or its watcher: the module is taken by its own name,
    # so the process holds one copy of it
    sys.dont_write_bytecode = True
    import search as _search
    sys.exit(_search.internal(sys.argv[1:]))

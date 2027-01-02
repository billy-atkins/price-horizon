"""Identity for search."""

import project_scope
import source_text
from pathlib import Path
import record_types
import hashlib
import os
import re
import reading
import sys

SKILL = "search-spec-of-record-scope"

# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space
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

# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search
KINDS = ("citers", "cited sections", "lines", "terms", "code structure", "meaning", "pattern")
STRUCTURES = ("defines", "calls", "constructs", "extends", "implements", "references", "annotated-with")

# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Search Targets
# the files a search answers over, one target to a search and to its result, each named for the files it reads
CURRENT_OPERATIVE, COMMITTED_OPERATIVE, CURRENT_FIXTURE, COMMITTED_FIXTURE, WORKING = (
    "current-operative-files", "committed-operative-files", "current-fixture-files", "committed-fixture-files",
    "working-files")
TARGETS = (CURRENT_OPERATIVE, COMMITTED_OPERATIVE, CURRENT_FIXTURE, COMMITTED_FIXTURE, WORKING)

# the leaves of the tree of scopes the candidates and the reading units place a file by
CORE_CANON, SKILLS = source_text.CORE_CANON, source_text.SKILLS

# the kind of durable file each target of the durable files reads, and the targets reading them as a commit held them
DURABLE_KIND = {CURRENT_OPERATIVE: source_text.OPERATIVE, COMMITTED_OPERATIVE: source_text.OPERATIVE,
                CURRENT_FIXTURE: source_text.FIXTURE, COMMITTED_FIXTURE: source_text.FIXTURE}
OF_A_COMMIT = (COMMITTED_OPERATIVE, COMMITTED_FIXTURE)

# the index of each kind of durable file, a file of its own in the scratch space, so neither holds the other's text
INDEX = {source_text.OPERATIVE: "index.sqlite", source_text.FIXTURE: "fixture-files-index.sqlite"}
HELD = "working-files-held"   # a working file the index holds and the search in hand was not given, its content kept


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def working_files():
    """-> the paths of the working files, as the tree of scopes reads them, a directory's without its closing slash."""
    return tuple(w.rstrip("/") for w in project_scope.WORKING_FILE_PATHS)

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


def code_reading():
    """-> the code of all the search's reading rests on but the files it searches, read afresh: what its entry script,
    this script and each module of the shared code it imports hold, the constructs' home, the Python running it, the
    form of its index and the name of its model. A serving process compares it, as each search is requested, with the
    reading it started with."""
    from library_inputs import dependencies
    lib = Path(__file__).resolve().parents[1]
    # Cache syntax only. A package can displace a module without editing its importer.
    files = {p.relative_to(lib).as_posix() for p in lib.rglob("*.py") if p.is_file()}
    seen, todo = {}, ["search/__init__.py", "search/__main__.py"]
    while todo:
        name = todo.pop()
        if name in seen or name not in files:
            continue
        data = (lib / name).read_bytes().replace(b"\r\n", b"\n")
        seen[name] = hashlib.sha256(data).hexdigest()
        todo.extend(dependencies(lib, name, data.decode("utf-8-sig"), "", files=files) & files)
    entry = lib.parents[1] / SKILL / "scripts" / (SKILL + ".py")
    if entry.is_file():
        seen["\0entry"] = hashlib.sha256(entry.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    # the constructs' home declares the keys their parts are listed by, so the index is built anew where it changes
    canon = lib.parents[3] / record_types.CONSTRUCTS_HOME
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

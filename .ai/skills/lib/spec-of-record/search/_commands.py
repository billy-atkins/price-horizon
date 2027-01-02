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
paths of (TARGETS). A search of a commit's files is the one search that asks version control anything. Where
the project has no last commit, it reads the copy a design keeps in its place (`committed_tree`). It stops where
neither can be read (`version_control`, `asked`).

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

from pathlib import Path
from . import _clients as search_clients
from . import _identity as search_identity
from . import _install_model as search_install_model
from . import _launch as search_launch
from . import _models as search_models
from . import _processes as search_processes
from . import _requirements as search_requirements
from . import _results as search_results
import re
import sys


# ---------------------------------------------------------------------------------------------------------------------
# The entry script's actions

def files_worked_over():
    """-> the folder holding the files a search naming no project works over: the nearest folder at or above the
    working directory that holds the search's own skill, as the project root and each copy of the project's files do,
    whichever holds the script being run. It is told from the files. Where the working directory lies in no such
    folder, the search answers over the one its own script stands in."""
    here = Path.cwd().resolve()
    return next((p for p in (here, *here.parents) if (p / ".ai" / "skills" / search_identity.SKILL).is_dir()), Path(__file__).resolve().parents[5])


class Asked:
    """What one run of the entry script asked: the project, the values its action takes, the paths it is narrowed to,
    the target and the commit it names, and the part of a ranking it asks for."""

    def __init__(self, root, values, narrowed, target, commit, part, exact=False, output=None):
        self.root, self.values, self.narrowed, self.target, self.commit, self.part = root, values, narrowed, target, commit, part
        self.exact, self.output = exact, output

    def search(self):
        """-> the search over the project and the target asked for, the operative files as they stand where none is
        named, as the SDK gives it: requested of the project's serving process, or run in this process over a copy."""
        return search_clients.search_of(self.root, target=self.target or search_identity.CURRENT_OPERATIVE, commit=self.commit, paths=self.narrowed if self.target == search_identity.WORKING else None, quiet=False)


def stopping(action):
    """-> an action that stops with its reason in place of an answer: with the exit code 1 where something the search
    requires is missing or a commit's files cannot be searched, and 2 where it was asked what the search refuses."""
    def run(asked):
        try:
            return action(asked)
        except (search_models.MissingRequirements, search_requirements.CannotSearch) as e:
            print(e)
            return 1
        except (ValueError, re.error) as e:
            print(f"{search_identity.SKILL}: {e}")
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
    print(f"the snapshot code of `{search.target}`" + (f" under {', '.join('`' + p + '`' for p in search.paths)}" if search.target == search_identity.WORKING else "")
          + (f" at the commit {search.commit}" if search.commit else " in the copy standing in for the last commit" if search.target in search_identity.OF_A_COMMIT else "") + ", as its files now stand")
    return 0


@stopping
def run_check_requirements(asked):
    text, count = search_install_model.requirements_report(asked.root)
    print(text)
    return 1 if count else 0


def run_check_result(asked):
    if not Path(asked.values[0]).is_file():
        print(f"{search_identity.SKILL}: no file {asked.values[0]}")
        return 2
    problems = search_results.Result.check(asked.values[0])
    print("\n".join(problems) if problems else f"{Path(asked.values[0]).name}: a search's result in its form, its content as the search gave it")
    return 1 if problems else 0


@stopping
def run_install_model(asked):
    print(f"{search_identity.SKILL}: the model's files are in {search_install_model.install_model(asked.root).as_posix()}, where every search of the project finds them")
    return 0


def run_dispose(asked):
    """-> 0, the process serving the project's searches disposed of where one was up, and which was so said."""
    if search_launch.dispose(asked.root):
        print(f"{search_identity.SKILL}: the process serving the searches of `{asked.root.as_posix()}` was disposed of; the next search starts another")
    else:
        print(f"{search_identity.SKILL}: no process serves the searches of `{asked.root.as_posix()}`, so none was disposed of")
    return 0

# The script's actions, stated once: each action's flag, the values it takes, the unit that runs it and what it gives.
# `main` runs an action from this tuple and the usage is written from it, so the actions are read from here alone.
FLAGS = (
    ("--show-citers", "CITATION", run_show_citers, "every place referring to a section, a keyed part or a file"),
    ("--show-cited-sections", "", run_show_cited_sections, "each section, keyed part and file referred to, with every place referring to it"),
    ("--show-lines", "CITATION", run_show_lines, "the lines a Spec of Record address names"),
    ("--show-term-uses", "TERM", run_show_term_uses, "every place using a word, a phrase or an identifier, in every form it takes"),
    ("--show-code-structure", "STRUCTURE NAME", run_show_code_structure, "every unit of code holding a structure: " + ", ".join(search_identity.STRUCTURES)),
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
    ("--commit", "COMMIT", f"the commit a search of {search_identity.COMMITTED_OPERATIVE} or of {search_identity.COMMITTED_FIXTURE} answers for, the last where none is named, or the copy a design keeps where the project has no commit"),
    ("--limit", "N", f"how many places of its ranking --show-similar-passages gives, {search_identity.RANKED} where none is named"),
    ("--start", "N", "the place of its ranking it gives them from, the first where none is named"),
    ("--paths", "PATH ...", f"answer over these files and folders alone, which a search of {search_identity.WORKING} requires"),
    ("--exact", "", "--show-term-uses gives only where a phrase's words stand together, and no sentence holding them apart"),
    ("--output", "FILE", "the file a search's whole result is written to, which every search of places requires"),
)

# the actions searching for places, each writing its whole result to the file `--output` names, and no other
WRITES_A_RESULT = tuple(flag for flag, _, run, _ in FLAGS if flag.startswith("--show-") and flag != "--show-snapshot-code")
COVERS = (
    (search_identity.CURRENT_OPERATIVE, "the operative files as they stand, where none is named"),
    (search_identity.COMMITTED_OPERATIVE, "the operative files as a commit held them, or as the copy standing in for one does"),
    (search_identity.CURRENT_FIXTURE, "the fixture files as they stand"),
    (search_identity.COMMITTED_FIXTURE, "the fixture files as a commit held them, or as the copy standing in for one does"),
    (search_identity.WORKING, "the working files under the paths given"),
)


def usage():
    """-> the script's usage, written from its actions, its options and its targets as they are stated."""
    def row(flag, metavar, text):
        return f"  {(flag + ' ' + metavar).strip():<39}{text}"

    widest = max(len(target) for target, _ in COVERS)
    out = [f"usage: {search_identity.SKILL}.py ACTION " + " ".join(f"[{(flag + ' ' + metavar).strip()}]" for flag, metavar, _ in OPTIONS), "",
           "Each search answers one question over the files of Spec of Record's scope and the code, writes its whole result",
           "to the file --output names, and prints where it wrote it and how many places it holds. Every search first",
           "checks everything the search requires. A search of the project's own files is answered by the one process",
           f"serving them, started where none is up and kept in {search_processes.PROCESS}/;",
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
        print(f"{search_identity.SKILL}: {args[0]} writes its whole result to the file --output names, and none was named"
              if args[0] in WRITES_A_RESULT else f"{search_identity.SKILL}: {args[0]} writes no result, so it takes no --output")
        return 2
    return actions[args[0]][1](Asked(root, args[1:], narrowed, given.get("--target"), given.get("--commit"), part, exact, given.get("--output")))

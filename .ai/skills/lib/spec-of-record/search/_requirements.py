"""Requirements for search."""

import project_files
import source_text
import languages
from pathlib import Path
from . import _identity as search_identity
from . import _models as search_models
import external_references
import importlib.util
import os
import re
import subprocess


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
        done = subprocess.run(command, cwd=root, capture_output=True, **source_text.NO_WINDOW, **given)
    except OSError as e:
        if isinstance(e, FileNotFoundError) and Path(root).is_dir():
            raise CannotSearch(f"{search_identity.SKILL}: the project is under git and git is not installed or not on the path. "
                               f"Install git or select its executable on PATH. The search asked {said}: {e}") from e
        raise CannotSearch(f"{search_identity.SKILL}: the committed files cannot be searched, since git could not be run. The search asked {said}, and the answer was: {e}")
    if done.returncode:
        words = done.stderr.decode("utf-8", "replace").strip() or f"no words, and the exit code {done.returncode}"
        raise CannotSearch(f"{search_identity.SKILL}: the committed files cannot be searched, since git answered with a failure. The search asked {said}, and git answered: {words}")
    return done.stdout


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def _copy_for_a_commit(root):
    """-> the folder of the copy standing in for the last commit of a project with no version control or no commit yet,
    or None where the project has a last commit or keeps no copy. Git is asked only where a copy stands."""
    folder = project_files.standing_copy(root)
    if folder is None or version_control(root) == NONE_READ:
        return folder
    try:
        head = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=root, capture_output=True, **source_text.NO_WINDOW)
    except OSError:
        return None  # the search of a commit then says why git cannot be run
    return None if head.returncode == 0 else folder


# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Search Targets
def committed_tree(root, commit=None):
    """Return the commit's full name and its source_text.CommitTree. Use HEAD when no commit is named. In a project
    with no last commit, a search naming none reads the copy standing in for it, and the name returned is None.
    Stop the search if neither can be read."""
    if commit is None:
        folder = _copy_for_a_commit(root)
        if folder is not None:
            return None, project_files.copy_tree(folder)
    case = version_control(root)
    if case == NONE_READ:
        raise CannotSearch(f"{search_identity.SKILL}: the committed files cannot be searched, since the project is under no version control the search reads, neither `{Path(root).as_posix()}` nor a folder above it holding a repository, "
                           f"and " + ("no copy stands in for a commit named" if commit else "no design keeps a copy standing in for its last commit") + ". "
                           f"A search of `{search_identity.CURRENT_OPERATIVE}`, of `{search_identity.CURRENT_FIXTURE}` or of `{search_identity.WORKING}` needs none.")
    name = asked(["git", "rev-parse", "--verify", (commit or "HEAD") + "^{commit}"], root).decode("utf-8", "replace").strip()
    tree = source_text.CommitTree(root, name, run_git=asked)
    for rel in sorted(tree.tracked())[:1]:
        try:
            (tree / rel).read_bytes()
        except (ValueError, KeyError) as error:
            raise CannotSearch(f"{search_identity.SKILL}: the committed files cannot be searched, since git gave no content for a file the commit lists. "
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
        _HOME = project_root_of(Path(__file__).resolve().parents[5])
    return _HOME

# the most memory a process holding the search's model takes, the model and its working memory with room, which the
# test of scale holds a build of an index under and a run of the tests counts each process at
MODEL_MEMORY = 1 << 30


def model_threads():
    """-> the threads the search's model works on: the number a run of the tests hands the process it starts, or,
    handed none, half the machine's processors, so a search run by hand leaves the rest to whoever is using the
    machine."""
    handed = os.environ.get(project_files.MODEL_THREADS_NAMED, "")
    return int(handed) if handed.isdigit() and int(handed) > 0 else max(1, (os.cpu_count() or 2) // 2)


def model_folder():
    """A verified generation, or the original cache used by existing workspaces."""
    scratch = home() / search_identity.SCRATCH
    try:
        name = (scratch / "active-model").read_text(encoding="ascii").strip()
    except FileNotFoundError:
        return scratch / "model"
    except UnicodeDecodeError as error:
        raise search_models.MissingRequirements(f"{search_identity.SKILL}: invalid active-model name in {scratch}") from error
    if not re.fullmatch(r"model-[a-zA-Z0-9_-]+", name):
        raise search_models.MissingRequirements(f"{search_identity.SKILL}: invalid active-model name in {scratch}")
    return scratch / name

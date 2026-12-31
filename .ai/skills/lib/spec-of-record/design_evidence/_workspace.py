"""Workspace for design documents."""

from . import _forms as design_forms
from pathlib import Path
import spec_text
import re
import reading
import reference_text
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


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def show_refactor_and_refine_of_existing_specs(baseline):
    """What a Refactor and Refine cycle changed since its baseline commit, for a reader to trace:
    every line of six words or more now repeated more often than at the baseline, every line now
    held fewer times than at the baseline, and every line held more times, each with the files
    holding it. It decides nothing, since whether a repeat is a second home or one made by design,
    and whether a loss or a gain is a steer, is judgment."""
    def git(*a):
        return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
    try:
        top = git("rev-parse", "--show-toplevel")
    except FileNotFoundError:
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: git is not installed, and this reads through it\n")
        return 2
    if top.returncode or Path(top.stdout.strip()).resolve() != Path.cwd().resolve():
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: run it from the repository's root\n")
        return 2
    if git("rev-parse", "--verify", "--quiet", baseline + "^{commit}").returncode:
        sys.stderr.write("show-refactor-and-refine-of-existing-specs: no such commit: %s\n" % baseline)
        return 2

    def count(texts):
        n, where = {}, {}
        for path, text in texts:
            for t in refactor_and_refine_lines(text):
                n[t] = n.get(t, 0) + 1
                where.setdefault(t, []).append(path)
        return n, where
    then_files = git("ls-tree", "-r", "--name-only", baseline, "--", *REFACTOR_AND_REFINE_PATHS).stdout.split()
    now_files = sorted(set(git("ls-files", "--", *REFACTOR_AND_REFINE_PATHS).stdout.split())
                       | set(git("ls-files", "--others", "--exclude-standard", "--", *REFACTOR_AND_REFINE_PATHS).stdout.split()))
    # both sides are read the same way, each reference's link set aside, so a line differs only where its text does
    then, then_where = count((f, reference_text.strip(git("show", "%s:%s" % (baseline, f)).stdout)) for f in then_files)
    now, where = count((f, reference_text.strip(Path(f).read_text(encoding="utf-8"))) for f in now_files if Path(f).is_file())
    # a line of six words or more repeats only by being copied or by design; a shorter line,
    # a heading or a table's header, repeats by nature, so a gain in one is listed as new instead
    repeated = sorted(t for t in now if now[t] > 1 and now[t] > then.get(t, 0) and len(t.split()) >= 6)
    lost = sorted(t for t in then if then[t] > now.get(t, 0))
    new = sorted(t for t in now if now[t] > then.get(t, 0) and t not in repeated)
    print("== show-refactor-and-refine-of-existing-specs since %s" % baseline)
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


def git_change_paths(root):
    """List both sides of a rename, including a deleted suite declaration. Preserve spaces in names."""
    paths = []
    for args in (["diff", "--no-renames", "--name-only", "-z", "HEAD"],
                 ["ls-files", "-z", "--others", "--exclude-standard"]):
        try:
            run = subprocess.run(["git", *args], capture_output=True, cwd=root, **spec_text.NO_WINDOW)
        except FileNotFoundError:
            return None
        if run.returncode:
            return None
        paths.extend(p.decode("utf-8", "surrogateescape") for p in run.stdout.split(b"\0") if p)
    return paths


def uncommitted_changes(root):
    """The project changes, including untracked files outside the ignore rules."""
    return git_change_paths(root) or []


def kept_changes(root, design_text):
    """-> the paths the project holds changed against the last commit, where the design is not applying, so its
    reading is the last commit's, as the canon has a send-back's reading made while kept changes stand; else none.
    While a design is applying, the changes are its apply's own writing: a reading of the files takes them as they
    stand, and a reading of the plan's references alone takes the last commit, which check_cited_headings asks for
    itself."""
    return [] if is_applying(design_text) else uncommitted_changes(root)

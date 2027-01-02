"""Scope selection, checkout checks and publication for ensure-spec-format."""
import argparse
from collections import defaultdict
import os
from pathlib import Path
import stat
import subprocess
import tempfile

import format_directives
import project_files
import source_text
import spec_format


def _relative(root, name):
    path = root / name
    if ".." in path.parts or not path.is_file() or path.resolve() != path.absolute():
        raise ValueError(f"{name}: expected a regular project file without links")
    return path.relative_to(root).as_posix()


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def selected(root, scope, files):
    tree = project_files.scope_tree(root)
    if tree.problems:
        raise ValueError(str(tree.problems[0]))
    if files:
        paths = {_relative(root, path) for path in files}
        # the durable files alone: a working file is the script's that wrote it, or evidence kept byte for byte
        for name in sorted(paths):
            if tree.is_working_file(name):
                raise ValueError(f"{name}: a working file, which no selection formats")
            if source_text.SPECS not in tree.scopes_of(name):
                raise ValueError(f"{name}: outside the specs")
        return sorted(paths)
    paths = tree.walk(tree.paths(scope) + [p for p in tree.named[source_text.SPECS] if not p.endswith("/")])
    return [_relative(root, name) for name in paths if source_text.durable_kind(name) == source_text.OPERATIVE
            and (scope in tree.scopes_of(name) or tree.scope_naming(name) == source_text.SPECS)]


def _ranges(numbers):
    """Compress adjacent source lines without concealing gaps."""
    first = last = numbers[0]
    for line in numbers[1:]:
        if line > last + 1:
            yield str(first) if first == last else f"{first}-{last}"
            first = line
        last = line
    yield str(first) if first == last else f"{first}-{last}"


def _publish(path, before, after):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(after)
            stream.close()
            temp.chmod(stat.S_IMODE(path.stat().st_mode))
            if path.is_symlink() or path.read_bytes() != before:
                raise ValueError(f"{path}: changed since preview")
            os.replace(temp, path)
        finally:
            stream.close()
            temp.unlink(missing_ok=True)


def _batches(paths):
    """Allow room for quoting and stay below the Windows command line limit."""
    batch = []
    size = 0
    for path in paths:
        if batch and size + len(path) > 12000:
            yield batch
            batch = []
            size = 0
        batch.append(path)
        size += len(path) + 3
    if batch:
        yield batch


def _index_endings(root, paths):
    for batch in _batches(paths):
        process = subprocess.run(["git", "--literal-pathspecs", "ls-files", "--eol", "-z", "--", *batch],
                                 cwd=root, capture_output=True)
        if process.returncode:
            raise ValueError(process.stderr.decode(errors="replace").strip())
        for entry in process.stdout.split(b"\0"):
            if entry:
                info, name = entry.split(b"\t", 1)
                yield name.decode(), info.split()[0]


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def checkout(root, paths, external):
    process = subprocess.run(["git", "check-attr", "-z", "--stdin", "text", "eol"], cwd=root,
                             input=b"".join(p.encode() + b"\0" for p in paths), capture_output=True)
    if process.returncode:
        raise ValueError(process.stderr.decode(errors="replace").strip())
    fields = process.stdout.decode().split("\0")
    attributes = {(path, name): value for path, name, value in zip(fields[::3], fields[1::3], fields[2::3])}
    stored = dict(_index_endings(root, paths))
    for path in paths:
        preserve = "line-endings" in external.get(path, ())
        if path.lower().endswith(".md"):
            data = (root / path).read_text(encoding="utf-8-sig")
            if format_directives.mentions(data):
                mask, errors = format_directives.exclusions(data)
                if errors:
                    yield path, errors[0][1]
                    continue
                preserve |= any("line-endings" in rules for rules in mask)
        text, eol = attributes[path, "text"], attributes[path, "eol"]
        if preserve and text != "unset":
            yield path, "protect exact bytes with -text"
        elif not preserve and (text == "unset" or eol != "lf"):
            yield path, "missing text eol=lf"
        elif not preserve and stored.get(path) in (b"i/crlf", b"i/mixed"):
            yield path, "Git index contains CRLF, renormalize the stored text to LF"


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
# Actions are flags, as a skill's script takes them.
FLAGS = (
    ("--check-format", "report each correction the formatter would make and each place it leaves as written, and write no file"),
    ("--fix-format", "make each correction and report each place left as written"),
    ("--check-checkout", "report each selected file Git would not check out with the line endings the formatter keeps"),
)


def main(argv=None):
    parser = argparse.ArgumentParser(allow_abbrev=False)
    actions = parser.add_mutually_exclusive_group(required=True)
    for flag, help_text in FLAGS:
        actions.add_argument(flag, action="store_true", help=help_text)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--scope", choices=(source_text.CANON_SPECS, source_text.APPLICATION_SPECS, source_text.SPECS))
    selection.add_argument("--files", nargs="+")
    parser.add_argument("--exclude", nargs=2, action="append", default=[], metavar=("PATH", "RULES"))
    args = parser.parse_args(argv)
    root = Path.cwd().resolve()
    try:
        paths = selected(root, args.scope, args.files)
        if not paths:
            raise ValueError("selection contains no files")
        external = {}
        for name, value in args.exclude:
            path = _relative(root, name)
            if path not in paths or path in external:
                raise ValueError(f"{name}: duplicate or unselected exclusion")
            external[path] = format_directives.rule_names(value)
        if args.check_checkout:
            problems = list(checkout(root, paths, external))
            for path, problem in problems:
                print(f"{path}: {problem}")
            print(f"{len(paths)} files, {len(problems)} protection gaps")
            return int(bool(problems))
        changed = unresolved = 0
        tree = project_files.scope_tree(root)
        for path in paths:
            file = root / path
            before = file.read_bytes()
            # a canon code file's canon-spec annotations are the formatter's; an application's are implement-specs' to correct
            tags = ("canon",) if source_text.CANON_SPECS in tree.scopes_of(path) else ()
            result = spec_format.preview(before, path.lower().endswith(".md"), external.get(path, ()), tags, path)
            for line, message in result.issues:
                print(f"{path}:{line}: {message}")
                unresolved += 1
            if result.data != before:
                changed += 1
                if args.fix_format:
                    _publish(file, before, result.data)
                locations = defaultdict(list)
                for line, rule in result.edits:
                    locations[rule].append(line)
                for rule, numbers in locations.items():
                    print(f"{path}:{','.join(_ranges(numbers))}: {rule} ({len(numbers)})")
        verb = "corrected" if args.fix_format else "would change"
        print(f"{len(paths)} files, {changed} {verb}, {unresolved} unresolved")
        return int(bool(unresolved or (changed and args.check_format)))
    except (OSError, ValueError) as error:
        print(error)
        return 2

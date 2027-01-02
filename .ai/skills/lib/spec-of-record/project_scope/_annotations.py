"""Annotations for code checks."""

from pathlib import Path

import reading
import source_text
from . import _classification
from . import _stack as code_stack


# The language of a file's suffix and the reader of a file's units, given by the package holding the code parsers.
# That package stands above this one, so it hands its reader down and this one imports nothing from it.
_units = None


def provide_units(languages, read):
    """Take the parsers' map of a suffix to its language and their reader of a file's units."""
    global _units
    _units = (languages, read)


def annotation_lines(text, path, tag=None, *, parsed=None):
    """Apply search's comment boundaries to candidates, keeping the no-grammar fallback."""
    candidates = reading.annotation_candidates(text, path, tag)
    suffix = Path(path).suffix.lower()
    if suffix in (".py", ".pyi", ".pyw"):
        yield from candidates
        return
    for n, line in candidates:
        if parsed is None:
            # Load code parsers only for files containing a candidate annotation.
            if _units is None:
                raise RuntimeError("no code parsers were provided: import the search package before reading a code file's annotations")
            languages, read = _units
            language = languages.get(suffix) or _classification.variant(path)
            parsed = read(text, Path(path).stem, language) if language else ((), (), "", None)
        comments = parsed[3]
        if comments is None or n in comments:
            yield n, line


def annotations(f):
    """-> [(line number, line)] of every line naming the tag."""
    try:
        text = f.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return []
    return list(annotation_lines(text, f.as_posix(), code_stack.TAG))


def rule_of(finding):
    """-> the section a finding of check_annotations enforces: the technical stack's for a finding on the stack
    file, the annotations' rule for any other."""
    return code_stack.STACK_RULE if finding[0] == "stack.md" else code_stack.RULE


# @canon-spec: specs/methodology/code.md § Citing the Specs From Code
def check_annotations(root):
    stack = code_stack.code_roots(root)
    if stack is None:
        return [("stack.md", 0, "no stack file naming a code root: " + code_stack.STACK)]
    found, heads = code_stack.missing_roots(root, *stack) + code_stack.unnamed_languages(root), {}
    for f, rel in code_stack.code_files(root, *stack):
        run = []
        for n, line in annotations(f) + [(None, None)]:
            m = code_stack.FORM.match(line) if line is not None else None
            if line is not None and not m:
                found.append((rel, n, "not an annotation in the form the rule sets: " + line.strip()))
            if m and run and run[-1][0] == n - 1:
                run.append((n, m.group(1)))
            else:
                if len(run) > 1 and [c for _, c in run] != sorted(c for _, c in run):
                    found.append((rel, run[0][0], "annotations not in plain character order"))
                run = [(n, m.group(1))] if m else []
            if not m:
                continue
            # an annotation off only in its spacing names the place its text in the canon's spacing names
            path, _, target = reading.parted(reading.spaced_address(m.group(1)) or m.group(1))
            if not path.startswith(code_stack.SPECS) or not path.endswith(".md"):
                found.append((rel, n, "cites no product or technical spec: " + m.group(1)))
                continue
            if path not in heads:
                spec = root / path
                heads[path] = source_text.lineages(spec.read_text(encoding="utf-8")) if spec.is_file() else None
            if heads[path] is None:
                found.append((rel, n, "names no file that exists: " + path))
            elif target and target not in heads[path]:
                found.append((rel, n, "names no section that exists: " + m.group(1)))
    return found

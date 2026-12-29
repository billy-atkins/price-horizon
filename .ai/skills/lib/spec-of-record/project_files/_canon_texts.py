"""Canon texts for spec text."""

import source_text
from . import _fixtures as spec_fixtures
from . import _scope_paths as spec_scope_paths


def canon_texts():
    """-> {path: text, references' links stripped} of each Markdown file of the canon beside the script's own code, the tests'
    files aside, read once, for a check taking its setup from the canon apart from the texts it checks."""
    if not canon_texts.held:
        base = source_text.own_files()
        canon = {p for p in spec_scope_paths.canon_files(base) if not p.startswith(source_text.TESTS + "/")}
        # Keep the same indexed Markdown order. Only open files retained in the canon.
        files = ((path.relative_to(base).as_posix(), path) for path in spec_fixtures.md_files(base))
        canon_texts.held.update({name: source_text.read(path) for name, path in files if name in canon})
    return canon_texts.held
canon_texts.held = {}

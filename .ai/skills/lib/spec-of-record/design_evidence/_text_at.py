"""Text at for design documents."""

import spec_text
import subprocess


def text_at(root, path, kept):
    """-> a file's text as a search reads it: at the last commit where a send-back's kept changes stand, as the canon
    has a send-back's reading made, else as it stands; None where it cannot be read."""
    if path in kept:
        shown = subprocess.run(["git", "show", "HEAD:" + path], capture_output=True, cwd=root, **spec_text.NO_WINDOW)
        return shown.stdout.decode("utf-8", "replace").replace("\r\n", "\n") if shown.returncode == 0 else None
    try:
        return (root / path).read_text(encoding="utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        return None

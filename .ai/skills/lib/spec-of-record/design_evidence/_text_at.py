"""Text at for design documents."""

from . import _earlier as design_earlier


def text_at(root, path, kept):
    """-> a file's text as a reading for a design takes it: as it stood before a design's changes where a send-back's
    kept changes stand, as the canon has a send-back's reading made, else as it stands; None where it cannot be read."""
    if path in kept:
        # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
        # without a last commit, the copy gives the text
        earlier = design_earlier.before(root)
        return earlier.text(path) if earlier else None
    try:
        return (root / path).read_text(encoding="utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        return None

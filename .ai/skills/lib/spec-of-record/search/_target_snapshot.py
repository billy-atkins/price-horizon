"""Read a fresh snapshot of one search target through its client."""

from . import _clients as search_clients
from . import _identity as search_identity


def snapshot(root, target=search_identity.CURRENT_OPERATIVE, paths=None, commit=None, cover=None, scratch=None, verify_contents=False):
    """-> the snapshot code of the files of a target as they stand, fresh: the files are walked, a file whose size or
    time of change moved is read again, as the index is brought up to date today, and the code is built from the path
    and the content of each file, in the order of their paths. One code for the whole target, whatever paths a search
    is narrowed to; for the working files, the code of the paths named. The code is built one way whatever the target,
    so the files a commit held and the files as they stand take one code where each file holds the same. It is asked
    through the SDK as every search is (`search_of`)."""
    return search_clients.search_of(root, target=target, commit=commit, paths=paths if target == search_identity.WORKING else None, cover=cover, scratch=scratch,
                     verify_contents=verify_contents).snapshot_code()

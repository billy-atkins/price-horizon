"""Run the search launcher, server or watcher."""

import sys

from ._service import internal


if __name__ == "__main__":
    sys.exit(internal(sys.argv[1:]))

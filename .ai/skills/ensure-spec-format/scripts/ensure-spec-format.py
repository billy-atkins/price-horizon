#!/usr/bin/env python3
"""Check or correct formatting on the user's selection."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib" / "spec-of-record"))
from format_selection import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())

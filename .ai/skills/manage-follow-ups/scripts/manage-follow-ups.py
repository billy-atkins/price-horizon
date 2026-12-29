#!/usr/bin/env python3
"""Manage the project's optional follow-ups."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib" / "spec-of-record"))
from follow_ups import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())

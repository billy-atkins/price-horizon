#!/usr/bin/env python3
"""implement-specs' entry script: the design document tooling the skills share, reading the design documents that
change code, under .ai/plans/implement-specs/. Its actions are in its --help; --check-design among them reads each
step's Drafts before the apply, each Place against its step's What and each Draft of code by its spec annotations,
and --check-constructs reads applied spec files, which no step of a code design names in its What; --check-work runs
the script checks of the code and of the specs over the code a design changing it writes."""

import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib" / "spec-of-record"))
from design_documents import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(sys.argv, plans=".ai/plans/implement-specs"))

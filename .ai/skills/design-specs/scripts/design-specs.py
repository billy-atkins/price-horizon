#!/usr/bin/env python3
"""design-specs' entry script: the design document tooling the skills share, reading the design documents that
change the specs, under .ai/plans/design-specs/, and the construct checks, which its --check-design runs over each
step's Draft before the apply and its --check-constructs on a file in scope, and the script checks of the specs and of
the code, which its --check-work runs over a design's work.
Its actions are in its --help."""

import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib" / "spec-of-record"))
from design_documents import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(sys.argv, plans=".ai/plans/design-specs"))

"""Tests run for design documents."""

from . import _test_runs as design_test_runs
import contextlib


def tests_run(root, changed, design=None, full=False, audit=None):
    """Runs `_tests_run`, freeing the run's turn over its folder however the run ends."""
    with contextlib.ExitStack() as at_end:
        return design_test_runs._tests_run(root, changed, at_end, design, audit=audit, full=full)

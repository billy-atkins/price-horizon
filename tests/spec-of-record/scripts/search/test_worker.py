"""Search workers preserve the interpreter environment and run independently of a visible terminal."""
import json
from pathlib import Path
import sys

import pytest

from search_set import unseen
import search._launch as search_launch
import os


@pytest.mark.parametrize("detached", [True, False])
@pytest.mark.reads("search-served.md", "worker-reporting-its-environment")
def test_worker_runs_directly_in_the_selected_environment_without_a_console(detached, fixtures, work):
    script = work / "worker.py"
    script.write_text(fixtures["worker-reporting-its-environment"], encoding="utf-8")
    report = work / "worker.json"
    with search_launch._start([sys.executable, "-B", str(script), str(report)], work, detached) as worker:
        assert worker.wait(timeout=30) == 0
    pid, executable, prefix, console = json.loads(report.read_text())
    assert pid == worker.pid
    assert Path(executable) == Path(sys.executable)
    assert Path(prefix) == Path(sys.prefix)
    assert console is None


@pytest.mark.skipif(os.name != "nt", reason="Windows console flags")
@pytest.mark.parametrize("detached", [True, False], ids=["detached", "attached"])
def test_a_process_the_search_starts_requests_no_visible_console(work, launches, detached):
    search_launch._start([sys.executable, "-B"], work, detached)
    assert [unseen(flags) for flags in launches] == [True, True]

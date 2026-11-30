"""The native pytest worker and a console process it starts."""
import pytest

from design_script_set import design_documents


@pytest.mark.action("--check-kept-tests")
@pytest.mark.reads("design-script-kept-sets.md", "test-reporting-its-console")
def test_pytest_worker_and_its_child_run_without_a_visible_console(work, fixtures):
    probe = work / "test_console.py"
    probe.write_text(fixtures["test-reporting-its-console"], encoding="utf-8")
    done = design_documents.run_pytest(work, work / "report", ["-q", "-p", "no:cacheprovider", probe.name], 1)
    assert done.returncode == 0, (done.stdout + done.stderr).decode("utf-8", "replace")
    assert b"1 passed" in done.stdout

"""Processes for spec text."""

import process_info
from pathlib import Path
from . import _test_run as spec_test_run
import os
import subprocess


# On Windows, a console program a process with no console starts, as the search's serving process starts git, opens
# a console window of its own, which takes the user's focus; the flag gives it none.
NO_WINDOW = {"creationflags": 0x08000000} if os.name == "nt" else {}


def publish_manual_report(staged, destination, selected, finished, exitstatus):
    """Publish a complete manual JUnit run after the writer closes it, still under the project turn."""
    import xml.etree.ElementTree as ET
    if not selected or any(item not in finished for item in selected) or exitstatus not in (0, 1) or not staged.is_file():
        return False
    try:
        report = ET.parse(staged)
    except ET.ParseError:
        return False
    if report.find(".//testcase") is None:
        return False
    staged.replace(destination)
    return True


def manual_attempt(root, source, node):
    """The same case can be invoked with different pytest root directories."""
    import hashlib
    identity = source + "::" + node.partition("::")[2]
    return Path(root) / spec_test_run.TEST_RUN / "evidence" / "manual" / hashlib.sha256(identity.encode()).hexdigest()


def pytest_environment(run):
    """Run the project's pytest configuration independently of the caller's test selection and plugins."""
    env = dict(os.environ, **{spec_test_run.TEST_RUN_NAMED: str(run)}, **run_starter())
    env.pop("PYTEST_ADDOPTS", None)
    env.pop("PYTEST_PLUGINS", None)
    # Exclude caller tracing context from both the child and its input fingerprint.
    # Leave unrelated application thread and session settings alone.
    for key in tuple(env):
        if key.endswith("_TOOL_CALL_ID"):
            prefix = key.removesuffix("_TOOL_CALL_ID")
            for suffix in ("_TOOL_CALL_ID", "_THREAD_ID", "_SESSION_ID"):
                env.pop(prefix + suffix, None)
    env.pop("SPEC_OF_RECORD_TEST_DESIGN", None)
    env.pop("SPEC_OF_RECORD_AUDIT_REPORT", None)
    env.pop("SPEC_OF_RECORD_FULL_TESTS", None)
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    return env


def run_starter():
    """-> the variable naming this process and when it started, for a run it starts, so the run can tell whether its
    starter, holding the project root's turn, still runs."""
    return {spec_test_run.TEST_RUN_STARTER: "%d %s" % (os.getpid(), process_info.process_started(os.getpid()))}


def background_worker():
    """Give a Windows worker a hidden console that its own console children can inherit."""
    if os.name != "nt":
        return {}
    startup = subprocess.STARTUPINFO()
    startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startup.wShowWindow = subprocess.SW_HIDE
    return {"startupinfo": startup, "creationflags": subprocess.CREATE_NEW_CONSOLE}

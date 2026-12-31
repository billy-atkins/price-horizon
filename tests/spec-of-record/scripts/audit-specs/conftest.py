"""The audit's set of tests: which files are the audit's, and what the set's tests share.

A test calls one of the audit's check units with the input the unit's kind takes, written from the test's fixtures:
a file's path and its text, those with a scope, or a scope alone. A scope is read from a project of fixtures held in
memory (`scope`), each fixture placed at the path the test gives it. An action, and a run of an audit by readers, is
run over a project of fixtures written within the test's own folder (`project`). No test audits the project's own
files. The audit reads its forms from the canon of the files its code stands in, as it does when it
is run by hand. A test file takes these names by `from audit_set import ...`, the name this file is registered under
as the runner reads it.
"""
import subprocess
import sys
from pathlib import Path

# The files of the script these tests are of, the audit: its code, and each file of the canon it reads a form from
# as it runs. A path ending in a slash names each file beneath it.
SCRIPT_FILES = (".ai/skills/audit-specs/scripts/", ".ai/skills/lib/spec-of-record/")
FORM_FILES = (".ai/skills/search-spec-of-record-scope/SKILL.md",
              "specs/methodology/checks.md",
              "specs/methodology/design-workflow/design-refactor-refine.md",
              "specs/methodology/external-references.md",
              "specs/methodology/modeling-constructs.md",
              "specs/methodology/scope/rules-and-skills.md",
              "specs/methodology/scope/what-spec-of-record-governs.md",
              "specs/methodology/semantic-check-methods/reading-units.md",
              "specs/methodology/skills/authoring-a-skill.md",
              "specs/methodology/skills/registered-skills.md",
              "specs/methodology/sourcing-and-citation/external-reference.md",
              "specs/methodology/spec-placement/design-decision.md",
              "specs/methodology/spec-placement/open-question.md",
              "specs/methodology/spec-style/clear-prose.md",
              "specs/methodology/spec-style/markdown.md",
              "specs/methodology/spec-style/what-a-finished-spec-reads-like.md",
              "specs/methodology/working-files/check-evidence.md",
              "specs/methodology/working-files/checks-report/builder-check.md",
              "specs/methodology/working-files/checks-report/cause.md",
              "specs/methodology/working-files/checks-report/delivery-record.md",
              "specs/methodology/working-files/checks-report/finding.md",
              "specs/methodology/working-files/checks-report/frame-judgment.md",
              "specs/methodology/working-files/checks-report/goal-judgment.md",
              "specs/methodology/working-files/checks-report/parts-of-a-checks-report.md",
              "specs/methodology/working-files/checks-report/read-assessment.md",
              "specs/methodology/working-files/checks-report/reading-and-the-settlement.md",
              "specs/methodology/working-files/checks-report/reviewer-reading.md",
              "specs/methodology/working-files/checks-report/search.md",
              "specs/methodology/working-files/checks-report/settlement.md",
              "specs/methodology/working-files/checks-report/trace.md",
              "specs/methodology/working-files/design-document/assessed-area.md",
              "specs/methodology/working-files/design-document/frame-part.md",
              "specs/methodology/working-files/design-document/parts-of-a-design-document.md",
              "specs/methodology/working-files/design-goal.md",
              "specs/methodology/working-files/design-log-entry.md",
              "specs/methodology/working-files/design-plan-step.md",
              "specs/methodology/working-files/diagnosis.md",
              "specs/methodology/working-files/kept-observation.md",
              "specs/methodology/working-files/retired-phrase.md",
              "specs/methodology/working-files/steering-decision.md")
ACTIONS_IN = ".ai/skills/audit-specs/scripts/audit-specs.py"

PROJECT_FILES = Path(__file__).resolve().parents[4]
LIB = PROJECT_FILES / ".ai" / "skills" / "lib" / "spec-of-record"
if str(LIB) not in sys.path:
    sys.path.insert(0, str(LIB))
import audit_run  # noqa: E402
import citation_links  # noqa: E402
import code_checks  # noqa: E402
import constructs  # noqa: E402
import layout  # noqa: E402
import project_files  # noqa: E402
import record_types  # noqa: E402
import spec_checks  # noqa: E402
import spec_text  # noqa: E402

ENTRY = PROJECT_FILES / ".ai" / "skills" / "audit-specs" / "scripts" / "audit-specs.py"


def entry_script():
    """-> the audit's entry script as a module, loaded from its file once, so a test calls the unit carrying out an
    action."""
    if "audit_entry_script" not in sys.modules:
        import importlib.util
        spec = importlib.util.spec_from_file_location("audit_entry_script", ENTRY)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
    return sys.modules["audit_entry_script"]


def project(work, fixtures, placed):
    """-> the folder of a project of fixtures written within the test's own folder, each fixture at its path, for a
    test running an action over a project on disk."""
    root = work / "project"
    for key, path in placed.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(fixtures[key], encoding="utf-8", newline="\n")
    return root


def scope(fixtures, placed, tracked=None):
    """-> the audit's scope of a project of fixtures held in memory: each fixture placed at its path, `placed` mapping
    a fixture's key to the path it stands at; `tracked`, the paths version control tracks, all of them where none is
    given."""
    return spec_checks.Scope({path: fixtures[key] for key, path in placed.items()}, tracked)


def messages(found, rule=None):
    """-> the messages of a unit's findings, of one rule where one is given, in the order the unit gives them."""
    return [f[-1] for f in found if rule is None or f[0] == rule]


# Tide guide projects used across the audit run tests.
REPORT = ".ai/tmp/audit-specs/tides.md"
CHECKS, METHOD = "specs/methodology/semantic-check-methods/specification-reading-checks.md", "specs/methodology/semantic-check-methods/finished-style.md"
LIMITS, STYLE, GUIDE = "specs/methodology/design-workflow/audit-assignment.md", "docs/style.md", "docs/tides.md"
TIDES = {"tide-reading-checks-style-alone": CHECKS, "tide-style-method": METHOD, "tide-limits": LIMITS,
         "tide-style": STYLE, "tide-guide": GUIDE}
READS = ("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
RULE, SPRING, NEAP = STYLE + " § Tide Style", GUIDE + " § Spring Tides", GUIDE + " § Neap Tides"
KEY = "Finished style | "


def tides(work, fixtures, **placed):
    """-> a tide guide's project, each fixture named placed at its path in place of the one that path holds."""
    held = {path: key for key, path in TIDES.items()}
    held.update({path: key.replace("_", "-") for key, path in placed.items()})
    return project(work, fixtures, {key: path for path, key in held.items()})


def started(root, base=None, afresh=False, report=REPORT):
    """-> (the run, its shares) of an audit of the guide's documentation, the change since `base` where one is given."""
    return audit_run.start(root, report, ["documentation"], base, afresh)

ALL, OVER_GUIDE, OVER_RULE = "tide-answers-satisfied", "tide-answers-satisfied-over-the-guide", "tide-answers-satisfied-over-the-rule"


def answer(root, share, answers=""):
    """Write a share's answers file as a fixture holds it, an empty one where none is given."""
    (root / share["answers"]).write_text(answers, encoding="utf-8", newline="\n")


def ended(root, fixtures, report=REPORT):
    """-> the run of a project every judgment of which a reader answered as satisfied, joined to its end."""
    run, shares = started(root, report=report)
    for share in shares:
        answer(root, share, fixtures[ALL])
    assert run.join() == [] and run.data["ended"]
    return run


def named(share, unit):
    """-> the name a share gives the judgment of a unit."""
    return next(j for j, (key, _) in share["judgments"].items() if key.endswith("| " + unit))


def keys(shares):
    return sorted(key for share in shares for key, _ in share["judgments"].values())


def committed(root):
    """Put a project under version control, every file it holds committed -> the commit's hash."""
    def git(*args):
        done = subprocess.run(["git", "-c", "user.name=audit-tests", "-c", "user.email=audit-tests@example.invalid",
                               "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main"]
                              + list(args), cwd=root, capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
        assert done.returncode == 0, "git %s: %s" % (" ".join(args), done.stderr)
        return done.stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "-m", "a commit made for a test")
    return git("rev-parse", "HEAD")


def neaps_changed(work, fixtures):
    """-> (a tide guide's project whose section on neap tides changed since its commit, the commit)."""
    root = tides(work, fixtures)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    return root, base


def ran(root, *given):
    """-> the entry script run over a project with the arguments given."""
    return subprocess.run([sys.executable, "-B", str(ENTRY), "--root", str(root)] + list(given), capture_output=True,
                          text=True, encoding="utf-8", **spec_text.background_worker())

COPY = "docs/styles.md § Tide Style"


def with_a_copy(work, fixtures):
    """-> a tide guide's project holding its rule of style at a second place, in the same words."""
    root = tides(work, fixtures)
    (root / "docs/styles.md").write_text(fixtures["tide-style"], encoding="utf-8", newline="\n")
    return root

PAIRS = {"tide-reading-checks-of-pairs": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE}
SUMMARY, HOME = "Directory summary currency", "Whether the home holds the fact"


def changed_since_a_commit(work, fixtures, placed, changed, path):
    """-> (a project committed and then changed in one file, the commit)."""
    root = project(work, fixtures, placed)
    base = committed(root)
    (root / path).write_text(fixtures[changed], encoding="utf-8", newline="\n")
    return root, base

CITED, PASSAGE, BOATS = "docs/style.md § Tide Style", "docs/notes.md:3", GUIDE + " § Harbor Boats"
NOTES = dict(PAIRS, **{"tide-guide": GUIDE, "tide-notes-citing": "docs/notes.md", "tide-follow-ups": ".ai/follow-ups.md"})


def compared(work, fixtures):
    """-> (a run over the revised rule of style, its comparison's judgment, the comparison's role naming its revision
    as HEAD)."""
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, _ = audit_run.start(root, REPORT, ["documentation"], base)
    comparison = "%s | %s -> its text at the revision %s, for the passages depending on it" % (HOME, CITED, base)
    return run, comparison, audit_run.EARLIER + "HEAD, for the passages depending on it"


def replaced_read(work, fixtures):
    """-> (a run whose check reads a change against what it replaced, that reading's judgment)."""
    root = tides(work, fixtures, tide_reading_units_reading_a_change=audit_run.READING_UNITS)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, _ = started(root, base)
    return run, KEY + NEAP + " -> the text its change replaced, at the revision " + base

TESTS, FIXTURE_FILE = "tests/spec-of-record/scripts/harbor/test_clock.py", "tests/spec-of-record/fixtures/harbor.md"
CLOCK = {"tide-reading-checks-of-skill-form": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE,
         "tide-fixture-file": FIXTURE_FILE, "tide-fixture-tests": TESTS,
         "tide-fixture-tests-set": "tests/spec-of-record/scripts/harbor/conftest.py"}
CLOCK_READS = ("audit-run.md", *CLOCK)
HIGH, LOW = (FIXTURE_FILE + " § Test Fixtures [Fixture: %s]" % key for key in ("high-tide", "low-tide"))
WITH_TESTS = "the tests reading it"

# the comparisons as the design script gives them, a test of two cases giving one to each case
OF_HIGH = {"%s [Fixture: high-tide] -> scripts.harbor.test_clock::%s" % (FIXTURE_FILE, test) for test in (
    "test_a_high_tide_is_read[summer]", "test_a_high_tide_is_read[winter]", "test_a_low_tide_follows_a_high_tide")}
OF_LOW = {"%s [Fixture: low-tide] -> scripts.harbor.test_clock::test_a_low_tide_follows_a_high_tide" % FIXTURE_FILE}


def fixture_judgments(root, base=None, comparisons=frozenset(OF_HIGH | OF_LOW)):
    """-> the judgments a run lists over the harbor's fixture file, (unit, what is read with it)."""
    listed = audit_run.judgments(root, audit_run.Texts(root), ["skills"], base, comparisons)[0]
    return sorted((unit, place or "") for _, unit, place in listed.values() if unit.startswith(FIXTURE_FILE))

CLOCK_CODE = ".ai/skills/lib/spec-of-record/clock.py"
CLOCK_USERS = ".ai/skills/lib/spec-of-record/harbor.py"
CLOCK_CHANGE = {"tide-reading-checks-of-skill-form": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE,
                "tide-clock-before": CLOCK_CODE, "tide-clock-callers": CLOCK_USERS}
CLOCK_CHANGE_READS = ("audit-run.md", *CLOCK_CHANGE, "tide-clock-after")


def changed_clock(work, fixtures):
    root = project(work, fixtures, CLOCK_CHANGE)
    base = committed(root)
    (root / CLOCK_CODE).write_text(fixtures["tide-clock-after"], encoding="utf-8", newline="\n")
    return root, base

SKILL_FOLDER = ".ai/skills/bake-bread/"


def keep_satisfied(run, key):
    import time
    run.hold(run.fp(key), [dict(judgment=key, result="satisfied", basis="", support=[], at=time.time_ns())])
    audit_run.save(run.store_file, run.store)
    assert audit_run.Run(run.root, run.report).good(key)


sys.modules["audit_set"] = sys.modules[__name__]

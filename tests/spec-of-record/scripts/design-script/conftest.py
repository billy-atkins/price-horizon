"""The design script's set of tests: which files are the design script's, and what the set's tests share.

A test calls a unit of the design script with a small input written from its fixtures, or calls an action as the
entry scripts call it, in a project of fixtures written within the test's own folder, each fixture at the path the
test gives it. A few tests run an entry script as a process, each holding one part of its wiring. No project holds a
file of the canon or a copy of the skills' code: the script reads each form from the canon of the files its code
stands in, and what it checks from the project. A test file takes these names by `from design_script_set import ...`,
the name this file is registered under as the runner reads it.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

# The files of the script these tests are of, the design script: its code, and each file of the canon it reads a form
# from as it runs, the checks of the specs and of the code it runs over a design's work among them. A path ending in a
# slash names each file beneath it.
SCRIPT_FILES = (".ai/skills/lib/spec-of-record/", ".ai/skills/design-specs/scripts/", ".ai/skills/implement-specs/scripts/")
FORM_FILES = (".ai/skills/search-spec-of-record-scope/SKILL.md",
              "specs/methodology/checks.md",
              "specs/methodology/design-workflow/design-refactor-refine.md",
              "specs/methodology/design-workflow/designs-reviews.md",
              "specs/methodology/design-workflow/order-of-a-designs-work.md",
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
              "specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md",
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
              "specs/methodology/working-files/design-document/scope-a-design-declares.md",
              "specs/methodology/working-files/design-goal.md",
              "specs/methodology/working-files/design-log-entry.md",
              "specs/methodology/working-files/design-plan-step.md",
              "specs/methodology/working-files/diagnosis.md",
              "specs/methodology/working-files/kept-observation.md",
              "specs/methodology/working-files/retired-phrase.md",
              "specs/methodology/working-files/steering-decision.md")
ACTIONS_IN = ".ai/skills/lib/spec-of-record/design_documents/_commands.py"

PROJECT_FILES = Path(__file__).resolve().parents[4]
LIB = PROJECT_FILES / ".ai" / "skills" / "lib" / "spec-of-record"
if str(LIB) not in sys.path:
    sys.path.insert(0, str(LIB))
import audit_run
import design_documents  # noqa: E402
import spec_text  # noqa: E402
import design_evidence

ENTRY = {skill: PROJECT_FILES / ".ai" / "skills" / skill / "scripts" / (skill + ".py") for skill in ("design-specs", "implement-specs")}
# where a design of the fixtures stands in a project, and its reports, by the name its fixtures give it
NAME = "ferry-times-in-the-guide"
DESIGN = ".ai/plans/design-specs/%s.md" % NAME
REPORTS = ".ai/tmp/design-specs/%s/reports" % NAME
TRIAGE = REPORTS + "/audit-triaged/1.md"
SPECS_RUN = ".ai/tmp/audit-specs/ferry-guide-2026-01-01.md"
CODE_RUN = ".ai/tmp/audit-spec-implementation/run.md"


def request_audit(audit="specs", path=SPECS_RUN, scope="documentation", kind=None):
    kind = kind or ("standard" if audit == "specs" else "full")
    fields = [DESIGN, "audit-requested", "Audit=" + audit, "Audit Report=" + path, "Audit Kind=" + kind]
    if audit == "specs":
        fields.append("Settled Sub-scopes=" + scope)
    return fields


def audit_response(kind, request=1):
    fields = [DESIGN, kind, "Request=audit-requested-%d" % request]
    if kind == "audit-triaged":
        fields.extend(["Model=a model", "Effort=medium", "Led To=validating"])
    return fields


def ended_run(root, fixtures, path=SPECS_RUN, record="ferry-run-ended-over-documentation"):
    """Place beside the report at `path` the record a fixture holds of a run of the audit of the specs that has ended
    with no judgment listed and none left unanswered, for a test of what follows a run and not of the run."""
    place = (root / path).with_suffix(".assignment.json")
    place.parent.mkdir(parents=True, exist_ok=True)
    import json
    body = json.loads(fixtures[record])
    design = root / DESIGN
    if design.is_file():
        entries = design_documents.log_entries(design.read_text(encoding="utf-8"))
        item = next((f for k, _, f in reversed(entries)
                     if k == "audit-requested" and f.get("Audit Report") == path), {})
        if "Selected Runs" in item:
            inputs = json.loads(item["Audit Inputs"])
            selection = (audit_run.Selection(root, **body["selection"]).record()
                         if "selection" in body else json.loads(item["Requested Readings"]))
            body.update(selection=selection, revision=inputs["revision"], destination=path)
            if inputs["base"]:
                body["base revision"] = inputs["base"]
            body["discovery"] = audit_run.discovery_proof(body)
            audit_run.seal_report(root / path, body)
    place.write_text(json.dumps(body), encoding="utf-8", newline="\n")


def returned_audit(work, fixtures, monkeypatch, triage, run="audit-run-noticing-nothing"):
    """Log the request before placing the auditor's report, then hand it back for the builder's triage."""
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN})
    if acted(monkeypatch, root, design_documents.log_entry, request_audit()):
        pytest.fail("could not set up the audit request")
    project(work, fixtures, {run: SPECS_RUN, triage: TRIAGE})
    ended_run(root, fixtures)
    if acted(monkeypatch, root, design_documents.log_entry, audit_response("audit-completed")):
        pytest.fail("could not set up the audit hand-back")
    return root


def stamped_as_earlier(root, kind, n=1):
    """Stamp a report of the ferry's design as it stands, as a script asking less of it once did."""
    dd = design_documents
    path, text = root / REPORTS / kind / ("%d.md" % n), (root / DESIGN).read_text(encoding="utf-8")
    entries = dd.log_entries(text)
    dd.write_report_stamp(path, "2026-01-01T00:00:00Z sha256:" + "0" * 16)
    files = dd.report_stamp_files(root, text, kind, entries, root / DESIGN)
    dd.write_report_stamp(path, "2026-01-01T00:00:00Z " + dd.report_hash(
        root, path.read_text(encoding="utf-8"), files, None, path, dd.review_digest(kind, entries)))


def reader_run(root, path, base=None, scope=("documentation",), left=0):
    """Run an audit of the specs by readers to its end, its report at `path`, a targeted run reading the change since
    `base` where one is given: each candidate declined and each judgment answered as satisfied, but the last `left`
    of them, which no reader answers -> the run's own record, which names the Revision it read."""
    import json
    import audit_run
    run, shares = audit_run.start(root, path, list(scope), base)
    owed = sorted(run.owed())
    unread = set(owed[len(owed) - left:]) if left else set()
    while True:  # a run holding nothing to read ends as its answers are joined
        for share in shares:
            lines = [{"kind": "candidate", "candidate": name, "judgment": None, "reason": "Read, and nothing found."}
                     for name in share["candidates"]]
            judged = {(run.data["judgments"][key][0], run.texts.place(run.data["judgments"][key][1])[0])
                      for key, _ in share["judgments"].values()}
            lines += [{"kind": "satisfied", "check": check, "file": file,
                       "except": [name for name, (key, _) in share["judgments"].items() if key in unread]}
                      for check, file in sorted(judged)]
            (root / share["answers"]).write_text("".join(json.dumps(line) + "\n" for line in lines), encoding="utf-8")
        shares = run.join()
        if not shares:
            return run.data


def project(work, fixtures, placed):
    """-> the folder of a project of fixtures written within the test's own folder, each fixture at its path, `placed`
    mapping a fixture's key to the path it stands at."""
    root = work / "project"
    for key, path in placed.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(fixtures[key], encoding="utf-8", newline="\n")
    root.mkdir(parents=True, exist_ok=True)
    return root


@pytest.fixture
def terraform_naming_no_definition(monkeypatch):
    """Read any Terraform text as its grammar reads a test file, naming no definition, so no test needs the grammar on
    the machine. The search's own tests hold the grammar to that answer."""
    import search
    read = search.read_units

    def read_units(text, stem, language):
        if language != "hcl":
            return read(text, stem, language)
        return [(stem, "module", 1, len(text.split("\n")))], [], search.TAG_LIMIT, set()
    monkeypatch.setattr(search, "read_units", read_units)


@pytest.fixture
def ferry_ranking(monkeypatch):
    """Answer the ferry request with the one ranked place the research reports record."""
    import search

    def ranking(self, passage, narrowed, limit, start):
        assert (start, limit) == (1, 20)
        return search.Result("meaning", passage, narrowed, "", "ranked", ["`docs/guide.md § The Ferry`"])
    monkeypatch.setattr(search.Local, "meaning", ranking)


def acted(monkeypatch, root, action, value, plans=None):
    """-> the exit status of one of the design script's actions, called as an entry script calls it, in the project's
    root, the plans folder of the skill running it the one given, or the design skill's."""
    monkeypatch.chdir(root)
    monkeypatch.setattr(design_evidence, "PLANS", plans or ".ai/plans/design-specs")
    return action(value)


def held(root, under="."):
    """-> {path: bytes} of each file under a folder of a project, to compare before and after an action."""
    base = Path(root) / under
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(base.rglob("*")) if p.is_file()}


def kept(root):
    """-> {path: bytes} of each file of a project but the index the search keeps of it, to compare before and after
    an action that searches."""
    return {p: b for p, b in held(root).items() if not p.startswith(".ai/tmp/search-spec-of-record-scope/")}


def plans_linked(root):
    """Move a project's `.ai/plans` into another checkout beside it and link it back, as a linked worktree's plans
    folder is linked into the main checkout's -> the other checkout's root; the test is skipped where no link can be
    made."""
    other = Path(root).parent / "main-checkout"
    (other / ".ai").mkdir(parents=True)
    shutil.move(str(Path(root) / ".ai/plans"), str(other / ".ai/plans"))
    try:
        os.symlink(other / ".ai/plans", Path(root) / ".ai/plans", target_is_directory=True)
    except OSError:
        if sys.platform != "win32":
            pytest.skip("no link can be made here")
        import _winapi
        _winapi.CreateJunction(str(other / ".ai/plans"), str(Path(root) / ".ai/plans"))
    return other


def entry_run(root, *args, skill="design-specs"):
    """-> (the exit status, what it printed) of an entry script run as a process of its own at a project's root."""
    done = subprocess.run([sys.executable, "-B", str(ENTRY[skill])] + [str(a) for a in args], cwd=root, capture_output=True,
                          text=True, encoding="utf-8", **spec_text.background_worker())
    return done.returncode, done.stdout + done.stderr


def git(root, *args):
    """-> what git prints, run in a project with a user of its own and no signing, the test failing where it fails."""
    done = subprocess.run(["git", "-c", "user.name=design-script-tests", "-c", "user.email=design-script-tests@example.invalid",
                           "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main"] + list(args),
                          cwd=root, capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
    assert done.returncode == 0, "git %s: %s" % (" ".join(args), done.stderr)
    return done.stdout.strip()


def applied_evidence(root, review, assignment):
    """Place the assignment beside its project report, substituting the run's revision in both."""
    path = root / review
    revision = design_documents.evidence_revision(root)
    path.write_text(path.read_text(encoding="utf-8").replace("REVISION", revision), encoding="utf-8")
    path.with_suffix(".assignment.json").write_text(assignment.replace("REVISION", revision), encoding="utf-8")


def committed(root):
    """Put a project under version control, every file it holds committed -> its root."""
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "--allow-empty", "-m", "a commit made for a test")
    return root


sys.modules["design_script_set"] = sys.modules[__name__]

# the tests' group: a project's own runner and its set of tests, written as fixtures, which the design script
# runs in that project in place of the project's own
TEST_FOLDER = "tests/spec-of-record"
TEST_RUN = ".ai/tmp/tests"
GUIDE_SET = TEST_FOLDER + "/scripts/guide"
GUIDE_TESTS = GUIDE_SET + "/test_guide.py"
TEST_FIXTURES = TEST_FOLDER + "/fixtures"
# the fixtures make_test_set takes beside the guide's file of tests, which a test names among its own
TEST_SET_READS = (pytest.mark.reads("design-script-test-runs.md", "test-runner-settings", "test-runner-conftest"),
                  pytest.mark.reads("design-script-test-sets.md", "guide-script", "guide-set-conftest", "fixture-file-of-one-line",
                                    "index-listing-one-file"))


def make_test_set(work, fixtures, placed=None, tests="guide-set-tests", left_out=()):
    """-> the root of a project of fixtures holding a runner of its own and the guide's set of tests: the
    runner's settings and what it hands each test, the guide's script at tools/guide.py, the file its set says which
    files are its script's in, its file of
    tests, the fixture `tests` names, the fixture file one test reads and the fixtures' index, each but the keys
    left_out; and each fixture placed maps to its path, written after them."""
    held = {"test-runner-settings": TEST_FOLDER + "/pytest.ini", "test-runner-conftest": TEST_FOLDER + "/conftest.py", "guide-script": "tools/guide.py",
            "guide-set-conftest": GUIDE_SET + "/conftest.py", tests: GUIDE_TESTS, "fixture-file-of-one-line": TEST_FIXTURES + "/guide.md",
            "index-listing-one-file": TEST_FIXTURES + "/index.md"}
    for key in left_out:
        held.pop(key)
    held.update(placed or {})
    return project(work, fixtures, held)


# the workstack's and the log's group: the designs a name in a Depends On Designs can be of, one unfinished, one
# complete and one abandoned in the design skill's plans folder, and one complete in its archive, where no design of
# the workstack stands; a test file takes WORKSTACK_READS among its markers

WORKSTACK = {"quay-rebuilt-in-progress": ".ai/plans/design-specs/quay-rebuilt.md",
             "harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md",
             "pier-closed-abandoned": ".ai/plans/design-specs/pier-closed.md",
             "tide-tables-printed-complete": ".ai/plans/design-specs/archive/tide-tables-printed.md"}
WORKSTACK_READS = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
                   pytest.mark.reads("design-script-workstack.md", "quay-rebuilt-in-progress", "pier-closed-abandoned", "tide-tables-printed-complete"),
                   pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")]


def workstack(work, fixtures, placed=None):
    """-> the root of a project holding the guide and the designs of WORKSTACK, with each fixture placed at its path."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", **WORKSTACK, **(placed or {})})

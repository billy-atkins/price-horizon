"""The audit of the specs run by readers, over a small tide guide on disk: the judgments a run lists, the shares it
packs them into, the answers it takes in and keeps, and what an ended run leaves unanswered."""
from itertools import combinations
import subprocess
import sys

import pytest

from audit_set import ENTRY, audit_run, entry_script, project, spec_text

REPORT = ".ai/tmp/audit-specs/tides.md"
CHECKS, METHOD = "specs/methodology/semantic-check-methods/specification-reading-checks.md", "specs/methodology/semantic-check-methods/finished-style.md"
LIMITS, STYLE, GUIDE = "specs/methodology/design-workflow/audit-assignment.md", "docs/style.md", "docs/tides.md"
TIDES = {"tide-reading-checks-style-alone": CHECKS, "tide-style-method": METHOD, "tide-limits": LIMITS,
         "tide-style": STYLE, "tide-guide": GUIDE}
READS = ("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
SMALL = ("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits-of-a-small-share", "tide-style", "tide-guide")
RULE, SPRING, NEAP = STYLE + " § Tide Style", GUIDE + " § Spring Tides", GUIDE + " § Neap Tides"
KEY = "Finished style | "


STATION_STACK = "specs/application/technical/stack/"
STATION_FILES = {"tide-placement-check": CHECKS, "tide-placement-method": "specs/methodology/semantic-check-methods/placement.md",
                 "tide-limits": LIMITS, "tide-style": STYLE, "tide-station-stack": STATION_STACK + "parts.md",
                 "tide-station-dependencies": STATION_STACK + "dependencies.md"}
STATION_READS = ("audit-run.md", *STATION_FILES, "tide-station-authoring-skills")


def station_terms(root, base=None):
    report = ".ai/tmp/audit-specs/stations-%s.md" % (base or "full")
    run, shares = audit_run.start(root, report, ["application-specs"], base)
    tasks = [key for key, (_, _, place) in run.data["judgments"].items() if place == audit_run.search.STACK_TERMS]
    pieces = [piece for share in shares if set(tasks).intersection(keys([share]))
              for piece in audit_run.share_pieces(root, share["share"])]
    return {key: run.fp(key) for key in tasks}, "\n".join(pieces)


STATION_SINGLE = {key: path for key, path in STATION_FILES.items() if not path.startswith(STATION_STACK)}
STATION_SINGLE["tide-station-complete"] = STATION_STACK.rstrip("/") + ".md"


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_SINGLE)
def test_authoring_skills_compare_each_skill_covering_the_same_task(work, fixtures):
    tasks, pieces = station_terms(project(work, fixtures, STATION_SINGLE))
    path = STATION_SINGLE["tide-station-complete"]
    rows = fixtures["tide-station-complete"].splitlines()
    expected = set()
    for skill in ("station-readings", "station-settings"):
        row = "| `%s` | Configuring Stations in Atmos |" % skill
        number = rows.index(row) + 1
        expected.add(audit_run.key_of("Placement", f"{path}:{number}-{number}", audit_run.search.STACK_TERMS))
        assert row in pieces
    assert tasks.keys() == expected and "YAML" in pieces


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS, "tide-station-task", "tide-station-renamed")
@pytest.mark.parametrize("shift", ["current", "earlier"])
def test_authoring_skills_keep_comparisons_when_only_line_offsets_change(work, fixtures, shift):
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md",
              "tide-station-task": STATION_STACK + "work.md"}

    def comparison(folder, padding):
        root = project(folder, fixtures, placed)
        task = root / STATION_STACK / "work.md"
        task.write_text((padding if shift == "earlier" else "") + fixtures["tide-station-task"], encoding="utf-8")
        base = committed(root)
        task.write_text((padding if shift == "current" else "") + fixtures["tide-station-renamed"], encoding="utf-8")
        return station_terms(root, base)[0]

    original = comparison(work / "a", "")
    assert len(original) == 1 and comparison(work / "b", "\n" * 9) == original


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_SINGLE, "tide-station-instructions")
def test_authoring_skills_ignore_procedure_changes(work, fixtures):
    root = project(work, fixtures, STATION_SINGLE)
    base = committed(root)
    project(work, fixtures, {"tide-station-instructions": ".ai/skills/station-readings/SKILL.md"})
    assert not station_terms(root, base)[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_FILES)
def test_authoring_skills_owe_no_comparison_without_entries(work, fixtures):
    assert not station_terms(project(work, fixtures, STATION_FILES))[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("adding", [True, False])
def test_authoring_skills_owe_only_surviving_entries_after_a_change(work, fixtures, adding):
    choice = {"tide-station-authoring-skills": STATION_STACK + "writing.md"}
    root = project(work, fixtures, STATION_FILES if adding else {**STATION_FILES, **choice})
    base = committed(root)
    if adding:
        project(work, fixtures, choice)
    else:
        (root / STATION_STACK / "writing.md").unlink()
    tasks, pieces = station_terms(root, base)
    assert len(tasks) == int(adding)
    if adding:
        assert "writing.md" in next(iter(tasks))
        assert "Writing a gauge reading" in pieces and "Python" in pieces and "SQLite" in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS, "tide-station-instructions")
def test_authoring_skills_read_surviving_use_with_lost_definition_across_files(work, fixtures):
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md",
              "tide-station-instructions": ".ai/skills/station-readings/SKILL.md"}
    tasks, pieces = station_terms(project(work / "full", fixtures, placed))
    assert len(tasks) == 1 and "SQLite" in pieces and "Read the gauge" not in pieces
    root = project(work, fixtures, placed)
    base = committed(root)
    (root / STATION_STACK / "parts.md").unlink()
    again, pieces = station_terms(root, base)
    assert again.keys() == tasks.keys() and again != tasks
    assert "earlier stack definition" in pieces and "absent tables: parts" in pieces
    assert "Writing a gauge reading" in pieces and "| Stations | Python |" in pieces and "SQLite" in pieces
    assert "Read the gauge" not in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("original, renamed, definition", [
    pytest.param(original, renamed, definition, marks=pytest.mark.reads("audit-run.md", original, renamed))
    for original, renamed, definition in [
        ("tide-station-task", "tide-station-renamed", "Writing a gauge reading means logging"),
        ("tide-station-task-table", "tide-station-renamed-table", "| Writing a gauge reading | Logging"),
    ]
])
def test_authoring_skills_reopen_a_use_when_the_task_changes_name(work, fixtures, original, renamed, definition):
    task = STATION_STACK + "work.md"
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md", original: task}
    prior, pieces = station_terms(project(work / "full", fixtures, placed))
    assert definition in pieces
    root = project(work, fixtures, placed)
    base = committed(root)
    project(work, fixtures, {renamed: task})
    current, pieces = station_terms(root, base)
    assert current.keys() == prior.keys() and current != prior
    assert "Registering a measurement" in pieces and definition in pieces
    assert "Writing a gauge reading for Stations" in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS, "tide-station-defining-choice")
def test_authoring_skills_reopen_a_surviving_use_when_a_defining_choice_is_removed(work, fixtures):
    other = STATION_STACK + "other.md"
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md",
              "tide-station-defining-choice": other}
    prior, _ = station_terms(project(work / "full", fixtures, placed))
    root = project(work, fixtures, placed)
    base = committed(root)
    (root / other).unlink()
    current, pieces = station_terms(root, base)
    key, = current
    assert len(prior) == 2 and "writing.md" in key and prior[key] != current[key]
    assert "recording the tide at noon" in pieces and "Writing a gauge reading for Stations" in pieces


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


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_standard_run_lists_each_unit_once(work, fixtures):
    root = tides(work, fixtures)
    run, _ = started(root)
    assert sorted(run.data["judgments"]) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))
    spans = [run.texts.place(unit, "alone") for _, unit, _ in run.data["judgments"].values()]
    read = [(path, line) for path, lines in spans for line in lines]
    assert len(read) == len(set(read))  # no line of a file stands in two units


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_share_holds_its_judgments_with_their_units_their_method_and_the_rule_enforced(work, fixtures):
    root = tides(work, fixtures)
    run, shares = started(root)
    assert keys(shares) == sorted(run.data["judgments"]) and len(shares) == 1
    share = (root / shares[0]["share"]).read_text(encoding="utf-8")
    assert "### %s\n" % GUIDE in share and "| unit: `%s`" % NEAP in share and METHOD in share and RULE in share


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_a_targeted_run_lists_only_the_units_the_change_touched(work, fixtures):
    root = tides(work, fixtures)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, shares = started(root, base)
    assert list(run.data["judgments"]) == [KEY + NEAP] and keys(shares) == [KEY + NEAP]
    assert run.data["base revision"] == base


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*SMALL)
def test_a_share_holds_what_its_limit_gives(work, fixtures):
    root = tides(work, fixtures, tide_limits_of_a_small_share=LIMITS)
    _, first = started(root)
    # the rule and one section fit a share together, and the guide's two sections do not
    assert [keys([share]) for share in first] == [sorted([KEY + RULE, KEY + NEAP]), [KEY + SPRING]]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits-of-a-share-holding-the-guide",
                   "tide-style", "tide-guide")
def test_one_checks_judgments_over_a_file_stay_in_one_share_where_it_holds_them(work, fixtures):
    root = tides(work, fixtures, tide_limits_of_a_share_holding_the_guide=LIMITS)
    _, shares = started(root)
    # the share the rule opened has room for one section of the guide, and the two go together to a share of their own
    assert [keys([share]) for share in shares] == [[KEY + RULE], [KEY + NEAP, KEY + SPRING]]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS, "tide-guide-neaps-changed")
def test_a_short_units_pairs_stay_together_when_the_larger_sides_are_in_different_files(work, fixtures, monkeypatch):
    root = tides(work, fixtures, tide_guide_neaps_changed="docs/water.md")
    run, _ = started(root)
    pairs = [(RULE, GUIDE), (RULE, "docs/water.md § Neap Tides")]
    run.data["judgments"] = {audit_run.key_of("Finished style", u, p): ["Finished style", u, p] for u, p in pairs}
    sample, = run.pack(publish=False)
    run.data["pass"] -= 1
    run.data["judgments"][KEY + NEAP] = ["Finished style", NEAP, None]
    monkeypatch.setattr(audit_run, "limits", lambda _: (sample["entry"] + 2 * sample["body"], 0, 0))
    shares = run.pack()
    assert len(shares) == 2
    assert any(sum(RULE in key for key in keys([share])) == 2 for share in shares)
    assert len(keys(shares)) == 3


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style", "tide-guide-of-boats")
def test_a_section_holding_only_its_records_owes_no_judgment_and_each_record_does(work, fixtures):
    run, _ = started(tides(work, fixtures, tide_guide_of_boats=GUIDE))
    assert sorted(run.data["judgments"]) == [KEY + STYLE + " § Tide Style", KEY + GUIDE + " § Harbor Boats [Name: ferry]"]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*SMALL)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_a_pass_joined_over_two_calls_counts_the_answers_of_both(work, fixtures):
    root = tides(work, fixtures, tide_limits_of_a_small_share=LIMITS)
    run, first = started(root)
    answer(root, first[0], fixtures[ALL])
    assert run.join() == [first[1]]
    answer(root, first[1])
    # the last call adds no answer and the pass did, so the judgment left goes to another pass
    second = audit_run.Run(root, root / REPORT).join()
    assert [(share["pass"], keys([share])) for share in second] == [(2, [KEY + SPRING])]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*SMALL)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-two-left-open", "tide-answers-satisfied")
def test_a_later_pass_packs_a_share_half_the_size(work, fixtures):
    root = tides(work, fixtures, tide_limits_of_a_small_share=LIMITS)
    run, first = started(root)
    answer(root, first[0], fixtures["tide-answers-two-left-open"])  # the rule and the neap tides, the two the share holds
    answer(root, first[1], fixtures[ALL])
    second = run.join()
    # the pass after holds the judgments still owed alone, a share of it half the size: the two no longer fit one
    assert [share["pass"] for share in second] == [2, 2]
    assert [keys([share]) for share in second] == [[KEY + RULE], [KEY + NEAP]]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*SMALL)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_a_share_no_reader_answered_stays_in_its_pass(work, fixtures):
    root = tides(work, fixtures, tide_limits_of_a_small_share=LIMITS)
    run, first = started(root)
    answer(root, first[1], fixtures[ALL])
    assert run.join() == [first[0]] and run.data["pass"] == 1 and not run.data.get("ended")
    assert run.owed() == sorted([KEY + NEAP, KEY + RULE])
    answer(root, first[0], fixtures[ALL])
    assert run.join() == [] and run.data["ended"] and run.data["unanswered"] == {}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_an_answer_is_kept_and_a_later_run_owes_nothing_while_its_text_stands(work, fixtures):
    root = tides(work, fixtures)
    ended(root, fixtures)
    later, shares = started(root, report=".ai/tmp/audit-specs/later.md")
    assert shares == [] and later.owed() == []


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares", "--join-answers")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_a_run_started_again_takes_no_kept_answer_as_good(work, fixtures):
    root = tides(work, fixtures)
    ended(root, fixtures)
    afresh, shares = started(root, afresh=True, report=".ai/tmp/audit-specs/afresh.md")
    assert keys(shares) == sorted(afresh.data["judgments"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
@pytest.mark.parametrize("changed, path, owed", [
    pytest.param("tide-guide-neaps-changed", GUIDE, [NEAP], id="unit",
                 marks=pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")),
    pytest.param("tide-style-method-revised", METHOD, [NEAP, SPRING, RULE], id="method",
                 marks=pytest.mark.reads("audit-run.md", "tide-style-method-revised")),
    pytest.param("tide-style-revised", STYLE, [NEAP, SPRING, RULE], id="enforced-rule",
                 marks=pytest.mark.reads("audit-run.md", "tide-style-revised")),
])
def test_an_answer_is_good_no_longer_once_its_unit_its_method_or_its_enforced_rule_changes(work, fixtures, changed, path, owed):
    root = tides(work, fixtures)
    ended(root, fixtures)
    (root / path).write_text(fixtures[changed], encoding="utf-8", newline="\n")
    later, shares = started(root, report=".ai/tmp/audit-specs/later.md")
    assert keys(shares) == sorted(KEY + unit for unit in owed)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-outside-their-form")
def test_a_line_outside_the_answers_form_is_refused_and_its_judgment_left_owed(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-outside-their-form"])
    (after,) = run.join()
    assert len(run.data["refused"]) == 6 and all(share["answers"] + " line" in line for line in run.data["refused"])
    assert keys([after]) == sorted([KEY + NEAP, KEY + SPRING]) and after["pass"] == 2


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-outside-their-form", "tide-answers-satisfied-over-the-guide")
def test_a_report_counts_the_answers_refused(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-outside-their-form"])
    (after,) = run.join()
    answer(root, after, fixtures[OVER_GUIDE])
    assert run.join() == []
    report = (root / REPORT).read_text(encoding="utf-8")
    assert len(run.data["refused"]) == 6
    for n, reason in enumerate(run.data["refused"], 1):
        assert f"line {n}: " in reason and reason.split(": ", 1)[1] and reason in report


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers", "audit-report-accounts-for-every-judgment")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_a_report_holds_each_finding_and_each_observation_as_a_record(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert run.join() == []
    report = (root / REPORT).read_text(encoding="utf-8")
    assert "- **%s.** The rule names no time zone." % (KEY + RULE) in report.split("## Findings")[1].split("## ")[0]
    observed = report.split("## Review Observations")[1].split("## ")[0]
    assert "  - **Finding:** observation-1 \\\n    **Verdict:** review observation \\\n    **Description:** The guide never names the harbor. \\\n" in observed


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-candidate-declined-with-no-reason")
def test_no_answer_over_a_file_is_kept_while_a_candidate_of_it_stands_unanswered(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    run, (share,) = started(root)
    (candidate, text), = share["candidates"].items()  # the count of boats, a place the script lists for the reader
    assert text.startswith(GUIDE + ":7 ") and "- %s | %s" % (candidate, text) in (root / share["share"]).read_text(encoding="utf-8")
    answer(root, share, fixtures["tide-answers-candidate-declined-with-no-reason"])
    (after,) = run.join()
    # a candidate declined with no reason is not answered: each answer over the rule's file is kept, none over the guide
    assert "declines one with no reason" in run.data["refused"][-1]
    assert {key.split(" | ")[1].split(" § ")[0] for key in keys([after])} == {GUIDE} and len(keys([after])) == 4
    assert all("a candidate of its file stands unanswered" in left["why"] for left in run.data["unanswered"].values())


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-candidate-declined")
def test_a_candidate_declined_with_its_reason_is_answered_and_the_report_holds_it(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    run, (share,) = started(root)
    (candidate, text), = share["candidates"].items()
    answer(root, share, fixtures["tide-answers-candidate-declined"])
    assert run.join() == [] and run.data["unanswered"] == {}
    declined = (root / REPORT).read_text(encoding="utf-8").split("## Candidates Declined")[1].split("## ")[0]
    assert text in declined and "The count restates no list." in declined


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "audit-report-accounts-for-every-judgment")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-rule-satisfied-neaps-open", "tide-answers-first-left-open")
def test_a_run_ends_when_a_pass_adds_no_answer_and_its_report_names_each_judgment_left(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-rule-satisfied-neaps-open"])
    (after,) = run.join()
    assert keys([after]) == sorted([KEY + NEAP, KEY + SPRING])
    answer(root, after, fixtures["tide-answers-first-left-open"])  # the neap tides, the first the later share holds
    assert run.join() == [] and run.data["ended"]
    assert audit_run.unanswered(root / REPORT) == 2
    left = (root / REPORT).read_text(encoding="utf-8").split("## Unanswered Judgments")[1].split("## ")[0]
    assert "**%s.** its reader left it open: The quarter moon's day is not given." % (KEY + NEAP) in left
    assert "**%s.** none was written." % (KEY + SPRING) in left
    assert "- Judgments on the list: 3" in (root / REPORT).read_text(encoding="utf-8")


GAP = ["no good answer as the files stand: " + KEY + NEAP]


def neaps_changed(work, fixtures):
    """-> (a tide guide's project whose section on neap tides changed since its commit, the commit)."""
    root = tides(work, fixtures)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    return root, base


def owed_at_the_commit(root, base, *accepted):
    return audit_run.owed_for_change(root, root / ".ai/tmp/audit-specs", ["documentation"], base, accepted=accepted)


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_a_run_is_reported_as_not_ended_until_its_answers_are_joined(work, fixtures):
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    assert audit_run.unended(root / REPORT) == ["the audit's run has not ended: " + (root / REPORT).as_posix()]
    answer(root, share)
    assert run.join() == [] and audit_run.unended(root / REPORT) == []


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_a_judgment_a_run_left_unanswered_is_owed_until_the_user_accepts_the_runs_report(work, fixtures):
    root, base = neaps_changed(work, fixtures)
    assert owed_at_the_commit(root, base) == GAP  # the list is the change's, made with no run
    run, (share,) = started(root, base)
    answer(root, share)
    assert run.join() == [] and run.data["ended"]
    assert owed_at_the_commit(root, base) == GAP and owed_at_the_commit(root, base, REPORT) == []


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_a_change_is_accounted_for_by_the_answers_a_standard_audit_was_given(work, fixtures):
    root, base = neaps_changed(work, fixtures)
    ended(root, fixtures, report=".ai/tmp/audit-specs/full.md")
    assert owed_at_the_commit(root, base) == []


SHARE = ".ai/tmp/audit-specs/tides.shares/share-%d-1"


def ran(root, *given):
    """-> the entry script run over a project with the arguments given."""
    return subprocess.run([sys.executable, "-B", str(ENTRY), "--root", str(root)] + list(given), capture_output=True,
                          text=True, encoding="utf-8", **spec_text.background_worker())


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_the_entry_script_packs_the_shares_and_prints_each_with_its_answers_file(work, fixtures):
    root = tides(work, fixtures)
    packed = ran(root, "--pack-shares", REPORT, "--sub-scope", "documentation")
    share = SHARE % 1
    assert packed.returncode == 0 and "%s.md -> %s.answers.jsonl  (3 judgments)" % (share, share) in packed.stdout
    assert "1 shares to read, 3 judgments owed of 3" in packed.stdout


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_busy_input_that_opens_on_retry_is_in_the_packed_revision(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    target = root / GUIDE
    original = type(target).open
    blocked = [target]

    def open_file(path, *args, **kwargs):
        if path in blocked:
            blocked.remove(path)
            raise PermissionError("busy")
        return original(path, *args, **kwargs)

    monkeypatch.setattr(type(target), "open", open_file)
    run, shares = started(root)
    assert not blocked and keys(shares) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))
    assert run.data["revision"] == audit_run.designs.evidence_revision(root)
    kept = audit_run.designs.kept_copy(root, run.data["revision"])
    assert (kept / GUIDE).read_bytes() == target.read_bytes()


def blocked_revision(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    report = root / REPORT
    original = type(root).open
    attempts = []

    def open_file(path, *args, **kwargs):
        if path in (root / STYLE, root / GUIDE):
            attempts.append(path)
            raise PermissionError("access refused")
        return original(path, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(type(root), "open", open_file)
        with pytest.raises(ValueError, match="fresh report path") as failure:
            started(root)
    return root, report, attempts, failure


@pytest.mark.action("--pack-shares")
@pytest.mark.reports
@pytest.mark.reads(*READS)
def test_a_blocked_revision_names_each_unreadable_input(work, fixtures, monkeypatch):
    root, report, attempts, failure = blocked_revision(work, fixtures, monkeypatch)
    assert 2 < len(attempts) <= 6
    data = audit_run.load(report.with_suffix(audit_run.RUN))
    assert not data["complete inventory"] and data["phase"] == "reading the revision"
    assert all(item in str(failure.value) and item in data["incomplete"] for item in (GUIDE, STYLE, "access refused"))
    assert not report.exists() and not report.with_suffix(".shares").exists()


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
def test_a_blocked_revision_cannot_be_joined(work, fixtures, monkeypatch):
    root, *_ = blocked_revision(work, fixtures, monkeypatch)
    with pytest.raises(SystemExit, match="preparation incomplete"):
        entry_script().join_answers(None, root, None, REPORT)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_fresh_report_can_retry_after_access_returns(work, fixtures, monkeypatch):
    root, *_ = blocked_revision(work, fixtures, monkeypatch)
    retry, shares = started(root, report=".ai/tmp/audit-specs/retry.md")
    assert retry.data["complete inventory"] and keys(shares) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))


@pytest.mark.action("--pack-shares")
@pytest.mark.reports
@pytest.mark.reads(*READS)
def test_a_copy_failure_keeps_the_discovered_questions_without_publishing_a_run(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    copy = audit_run.designs.shutil.copyfile

    def copy_input(source, target):
        if source == root / GUIDE:
            raise PermissionError(13, "cannot copy", str(source))
        return copy(source, target)

    monkeypatch.setattr(audit_run.designs.shutil, "copyfile", copy_input)
    with pytest.raises(ValueError, match="preserving the revision"):
        started(root)
    data = audit_run.load((root / REPORT).with_suffix(audit_run.RUN))
    assert sorted(data["judgments"]) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))
    assert "tides.md" in data["incomplete"] and not data["shares"] and "prepared" not in data
    assert not audit_run.inventory_stands(data) and not (root / REPORT).exists()


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule")
def test_the_entry_script_joins_the_answers_and_packs_the_judgments_still_owed(work, fixtures):
    root = tides(work, fixtures)
    started(root)
    answer(root, {"answers": SHARE % 1 + ".answers.jsonl"}, fixtures[OVER_RULE])
    joined = ran(root, "--join-answers", REPORT)
    assert joined.returncode == 0 and "share-2-1.md" in joined.stdout and "2 judgments owed of 3" in joined.stdout


@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
def test_the_entry_script_refuses_to_join_a_report_no_run_was_started_for(work, fixtures):
    root = tides(work, fixtures)
    refused = ran(root, "--join-answers", REPORT)
    assert refused.returncode != 0 and "names no run --pack-shares started" in refused.stderr


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule")
def test_the_entry_script_reports_a_run_ended_with_judgments_unanswered(work, fixtures):
    root = tides(work, fixtures)
    started(root)
    answer(root, {"answers": SHARE % 1 + ".answers.jsonl"}, fixtures[OVER_RULE])
    assert ran(root, "--join-answers", REPORT).returncode == 0
    answer(root, {"answers": SHARE % 2 + ".answers.jsonl"})
    done = ran(root, "--join-answers", REPORT)
    assert done.returncode == 1 and "2 judgments unanswered of 3" in done.stdout
    assert "Finished style: no test case; its reading: 2 without a result, 1 satisfied" in done.stdout.splitlines()


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_an_ended_run_joined_again_after_its_files_changed_is_refused_and_packs_nothing(work, fixtures):
    root = tides(work, fixtures)
    run = ended(root, fixtures)
    assert audit_run.Run(root, root / REPORT).join() == []  # its files as they were, it is as it ended
    held = (run.file.read_bytes(), run.report.read_bytes())
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    with pytest.raises(ValueError, match="the run has ended, and the files it read have changed since"):
        audit_run.Run(root, root / REPORT).join()
    assert (run.file.read_bytes(), run.report.read_bytes()) == held


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule")
@pytest.mark.parametrize("whole, observed", [
    pytest.param(ALL, 0, id="satisfied", marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")),
    pytest.param("tide-answers-finding-and-observation", 1, id="a-finding",
                 marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")),
])
def test_answers_a_reader_writes_after_a_join_are_counted_once_at_the_next(work, fixtures, whole, observed):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[OVER_RULE])
    (second,) = run.join()  # the reader still writes, and the two sections it has not reached go to another share
    answer(root, share, fixtures[whole])
    late = audit_run.Run(root, root / REPORT)
    # the late answers settle every judgment, so the share packed meanwhile is left to no reader
    assert not (root / second["answers"]).exists() and late.join() == [] and late.data["unanswered"] == {}
    assert late.data["readers"] == [[share["share"], 3, 0]] and len(late.data["observations"]) == observed
    # what the reader's file says of the rule at the last join is its answer
    assert late.store[late.fp(KEY + RULE)]["result"] == ("finding" if observed else "satisfied")


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_answers_written_after_a_run_ended_are_counted_in_its_report(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share)  # the reader has opened its file and written nothing yet
    assert run.join() == [] and audit_run.unanswered(root / REPORT) == 3
    answer(root, share, fixtures[ALL])
    assert audit_run.Run(root, root / REPORT).join() == [] and audit_run.unanswered(root / REPORT) == 0


COPY = "docs/styles.md § Tide Style"


def with_a_copy(work, fixtures):
    """-> a tide guide's project holding its rule of style at a second place, in the same words."""
    root = tides(work, fixtures)
    (root / "docs/styles.md").write_text(fixtures["tide-style"], encoding="utf-8", newline="\n")
    return root


def findings(root, report=REPORT):
    return (root / report).read_text(encoding="utf-8").split("## Findings")[1].split("## ")[0]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_judgments_on_the_same_texts_are_asked_once_and_a_finding_is_reported_at_each_place(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    assert len(run.data["judgments"]) == 4 and keys([share]) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))
    line = next(line for line in (root / share["share"]).read_text(encoding="utf-8").split("\n") if line.startswith("- J1 "))
    assert "unit: `%s`" % RULE in line and "J1.1" in line and "J1.2 `%s`" % COPY in line
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert run.join() == [] and run.data["unanswered"] == {}
    told = findings(root)
    assert "- **%s.** The rule names no time zone.\n" % (KEY + RULE) in told
    assert "- **%s.** The rule names no time zone. The reader was given the same texts as `%s`." % (KEY + COPY, KEY + RULE) in told


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule")
def test_an_answer_counts_for_each_judgment_on_its_texts_and_the_reports_counts_add_up(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[OVER_RULE])
    (second,) = run.join()
    answer(root, second)
    assert run.join() == [] and run.data["readers"] == [[share["share"], 2, 2], [second["share"], 0, 2]]
    report = (root / REPORT).read_text(encoding="utf-8")
    assert ("- Judgments on the list: 4\n  - answered by this run's readers: 2\n  - answered by an answer kept before: 0\n"
            "  - covered by the answers on their parts: 0\n  - unanswered: 2\n") in report


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "audit-report-accounts-for-every-judgment")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-guide", "tide-answers-finding-and-observation")
@pytest.mark.parametrize("second, late", [
    pytest.param(OVER_RULE, "tide-answers-finding-and-observation", id="a-finding-after-a-satisfied-answer",
                 marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule")),
    pytest.param("tide-answers-finding-and-observation", ALL, id="a-satisfied-answer-after-a-finding",
                 marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")),
])
def test_where_two_readers_differ_on_the_same_texts_the_finding_stands_whichever_came_first(work, fixtures, second, late):
    root = tides(work, fixtures)
    run, (first,) = started(root)
    answer(root, first, fixtures[OVER_GUIDE])
    (after,) = run.join()
    answer(root, after, fixtures[second])
    assert run.join() == [] and run.data["ended"]
    answer(root, first, fixtures[late])  # the first reader answers the rule once another has
    assert audit_run.Run(root, root / REPORT).join() == []
    assert ("- **%s.** The rule names no time zone. Readers differed: 1 of 2 answers on these texts found them satisfied."
            % (KEY + RULE)) in findings(root)


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation", "tide-answers-satisfied")
def test_a_finding_kept_from_an_earlier_run_is_not_overwritten_by_a_run_started_again(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert run.join() == []
    later = ".ai/tmp/audit-specs/afresh.md"
    afresh, (share,) = started(root, afresh=True, report=later)
    answer(root, share, fixtures[ALL])
    assert afresh.join() == []
    assert "The rule names no time zone." in findings(root)
    assert "The rule names no time zone." not in findings(root, later)
    assert len(afresh.all_answers(afresh.fp(KEY + RULE))) == 2


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule", "tide-answers-two-left-open")
def test_a_satisfied_answer_its_reader_then_leaves_open_stands_no_longer(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[OVER_RULE])
    (second,) = run.join()
    assert not run.good(KEY + NEAP) and run.good(KEY + RULE)
    answer(root, share, fixtures["tide-answers-two-left-open"])
    assert run.join() == [second] and run.owed() == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule")
def test_an_ended_run_packs_no_more_where_late_answers_settle_only_part(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share)
    assert run.join() == []
    answer(root, share, fixtures[OVER_RULE])
    late = audit_run.Run(root, root / REPORT)
    assert late.join() == [] and late.data["pass"] == 1 and audit_run.unanswered(root / REPORT) == 2


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_a_run_whose_files_change_before_it_ends_is_refused(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    answer(root, share)
    late = audit_run.Run(root, root / REPORT)
    with pytest.raises(ValueError, match="files changed since packing"):
        late.join()
    assert not late.report.exists() and not late.data["shares"][0]["taken"]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_a_run_packed_in_another_form_is_refused_and_left_as_it_was(work, fixtures):
    root = tides(work, fixtures)
    run = ended(root, fixtures)
    del run.data["form"]
    audit_run.save(run.file, run.data)
    held = (run.file.read_bytes(), run.report.read_bytes(), run.store_file.read_bytes())
    with pytest.raises(ValueError, match="another version of this script packed the run"):
        audit_run.Run(root, root / REPORT).join()
    assert (run.file.read_bytes(), run.report.read_bytes(), run.store_file.read_bytes()) == held


def joined_with_an_eval_case(work, fixtures, capsys, declared):
    """-> (the exit status, the lines printed) of joining an ended run once the project holds the eval case declared."""
    root = tides(work, fixtures)
    project(work, fixtures, {declared: "tests/spec-of-record/evals/tides.json"})
    ended(root, fixtures)
    capsys.readouterr()
    status = entry_script().join_answers(None, root, None, REPORT)
    return status, capsys.readouterr().out.splitlines()


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-eval-case")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_an_offline_eval_does_not_supply_a_specification_script_case(work, fixtures, capsys):
    status, printed = joined_with_an_eval_case(work, fixtures, capsys, "tide-eval-case")
    assert status == 0 and "Finished style: no test case; its reading: 3 satisfied" in printed


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-eval-case-without-a-task")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_an_invalid_offline_eval_does_not_fail_a_specifications_audit(work, fixtures, capsys):
    status, printed = joined_with_an_eval_case(work, fixtures, capsys, "tide-eval-case-without-a-task")
    assert status == 0 and not any("eval declaration" in line for line in printed)
    assert "Finished style: no test case; its reading: 3 satisfied" in printed


PAIRS = {"tide-reading-checks-of-pairs": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE}
STATIONS = dict(PAIRS, **{"tide-station-stack": "specs/application/technical/stack.md",
                          "tide-clock-before": "stations/quay/gauge.py"})
STATION_READS = ("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-station-stack",
                 "tide-clock-before", "tide-helper")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS)
def test_an_exclusion_link_does_not_make_its_target_an_audit_input(work, fixtures, monkeypatch):
    root = project(work, fixtures, STATIONS)
    revision = audit_run.designs.evidence_revision(root)
    omitted = {"stations/quay/receipt.data", "stations/.meter.lock", "stations/quay/.meter.lock",
               "stations/east/new/.meter.lock", "stations/quay/sample-3.data", "stations/quay/generated/notes.py"}
    for path in omitted:
        project(work, fixtures, {"tide-helper": path})
    original = type(root).open

    def open_file(path, *args, **kwargs):
        assert not path.is_relative_to(root) or path.relative_to(root).as_posix() not in omitted
        return original(path, *args, **kwargs)

    monkeypatch.setattr(type(root), "open", open_file)
    run, shares = audit_run.start(root, REPORT, ["application-specs"], depth="deep", all_options=True)
    assert run.data["revision"] == revision and not omitted.intersection(run.texts.held)
    assert any("stations/quay/gauge.py" in key for key in keys(shares))
    assert not any(path in key for path in omitted for key in run.data["judgments"])


def station_files(work, fixtures):
    root = project(work, fixtures, STATIONS)
    kept = {"stations/quay/gauge.py", "stations/east/new/sample-3.data", "stations/quay/receipt.data.more",
            "stations/quay/other.lock", "stations/quay/generated-source/source.py"}
    omitted = {"stations/quay/receipt.data", "stations/quay/sample-3.data", "stations/east/new/.meter.lock",
               "stations/generated/source.py", "stations/west/new/generated/source.py"}
    for path in sorted(omitted | (kept - {"stations/quay/gauge.py"})):
        project(work, fixtures, {"tide-helper": path})
    base = committed(root)
    return root, base, kept, omitted


@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("committed_tree", [False, True], ids=["disk", "commit"])
def test_station_patterns_preserve_neighbors_in_scope_classification(work, fixtures, committed_tree):
    root, base, kept, omitted = station_files(work, fixtures)
    tree = spec_text.CommitTree(root, base) if committed_tree else root
    scope = spec_text.scope_tree(tree)
    assert {p for p in kept | omitted if scope.scope_naming(p) == "code"} == kept


@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("committed_tree", [False, True], ids=["disk", "commit"])
def test_station_patterns_preserve_neighbors_in_scope_walk(work, fixtures, committed_tree):
    root, base, kept, omitted = station_files(work, fixtures)
    tree = spec_text.CommitTree(root, base) if committed_tree else root
    scope = spec_text.scope_tree(tree)
    assert set(scope.walk(scope.paths("code"))) == kept


@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("committed_tree", [False, True], ids=["disk", "commit"])
def test_station_patterns_preserve_neighbors_in_stack_listing(work, fixtures, committed_tree):
    import code_checks
    root, base, kept, omitted = station_files(work, fixtures)
    tree = spec_text.CommitTree(root, base) if committed_tree else root
    assert {p for _, p in code_checks.stack_files(tree, *code_checks.code_roots(tree))} == kept


@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("committed_tree", [False, True], ids=["disk", "commit"])
def test_station_patterns_preserve_neighbors_in_search(work, fixtures, committed_tree):
    import search
    root, base, kept, omitted = station_files(work, fixtures)
    tree = spec_text.CommitTree(root, base) if committed_tree else root
    assert {p for p in search.listed(tree, root) if p.startswith("stations/")} == kept


@pytest.mark.reads(*STATION_READS)
def test_station_patterns_keep_excluded_files_out_of_snapshots(work, fixtures):
    root, _, kept, omitted = station_files(work, fixtures)
    assert not omitted.intersection(spec_text.FileTree.of_folder(root).store["files"])
    assert kept <= set(spec_text.FileTree.of_folder(root).store["files"])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS)
def test_an_excluded_file_adds_no_targeted_judgments(work, fixtures):
    root, base, _, _ = station_files(work, fixtures)
    project(work, fixtures, {"tide-helper": "stations/west/next/.meter.lock"})
    run, shares = audit_run.start(root, REPORT, ["application-specs"], base)
    assert not shares and not run.data["judgments"]


OVERVIEW, HARBOR = "specs/harbor/architecture.md", "specs/harbor/posting.md"
ALMANAC = "docs/almanac.md"
SUMMARY, HOME = "Directory summary currency", "Whether the home holds the fact"
HARBOR_PROJECT = dict(PAIRS, **{
    "tide-product-index-of-a-folder": "specs/index.md", "tide-harbor-folder-index": "specs/harbor/index.md",
    "tide-product-harbor": HARBOR, "tide-product-overview": OVERVIEW})


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-product-index-of-a-folder",
                   "tide-harbor-folder-index", "tide-product-harbor", "tide-product-overview")
def test_a_standard_run_reads_a_file_with_its_directorys_overview_and_its_row_of_the_index(work, fixtures):
    root = project(work, fixtures, HARBOR_PROJECT)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes())
    full = list(run.data["judgments"].values())
    assert [SUMMARY, HARBOR, OVERVIEW] in full and [SUMMARY, HARBOR, "specs/harbor/index.md row `posting.md`"] in full


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-product-index-of-a-folder",
                   "tide-harbor-folder-index", "tide-product-harbor", "tide-product-overview", "tide-product-overview-posting-changed")
def test_a_targeted_run_reads_a_changed_line_of_the_overview_with_the_places_saying_it(work, fixtures):
    root = project(work, fixtures, HARBOR_PROJECT)
    base = committed(root)
    (root / OVERVIEW).write_text(fixtures["tide-product-overview-posting-changed"], encoding="utf-8", newline="\n")
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    # the overview's changed section is read with the places saying what its changed line says, the unchanged file
    # among them by its section; no file is read with the whole overview, and the overview's unchanged section is no unit
    changed = list(run.data["judgments"].values())
    assert [SUMMARY, OVERVIEW + " § Posting", HARBOR + " § Harbor"] in changed
    assert [SUMMARY, HARBOR, OVERVIEW] not in changed
    assert not [unit for _, unit, _ in changed if unit == OVERVIEW + " § Moorings"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-almanac",
                   "tide-notes-citing-the-almanac")
def test_a_file_cited_whole_is_read_by_the_parts_saying_what_the_passage_says_and_the_rest_is_left_out(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{
        "tide-almanac": ALMANAC, "tide-notes-citing-the-almanac": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", include=["citation-support"])
    (check, unit, place), = run.data["judgments"].values()
    assert check == HOME and place == "docs/notes.md:3"
    # the unit is lines of the almanac: those of its section on the fog signal, which the passage restates, are among
    # them, and those of at least one of its four sections are not
    path, lines = run.texts.place(unit)
    fog = run.texts.units_of(ALMANAC)[ALMANAC + " § Fog Signal"][1]
    assert path == ALMANAC and fog <= lines
    assert any(not (span & lines) for name, (_, span) in run.texts.units_of(ALMANAC).items()
               if " § " in name and span)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.parametrize("answers, units", [
    # the one section naming the flooded slipway
    pytest.param("tide-answers-further-search", [SPRING], id="by-a-search",
                 marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")),
    # every place the check governs, the one already judged aside
    pytest.param("tide-answers-further-all", [RULE, SPRING], id="every-place",
                 marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-all")),
])
def test_the_judgments_a_further_line_names_are_listed_and_owed(work, fixtures, answers, units):
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    assert list(run.data["judgments"]) == [KEY + NEAP]
    answer(root, share, fixtures[answers])
    (second,) = run.join()
    assert run.data["refused"] == [] and second["pass"] == 2
    assert keys([second]) == sorted(KEY + unit for unit in units)
    assert sorted(run.data["judgments"]) == sorted(KEY + unit for unit in units + [NEAP])


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")
@pytest.mark.parametrize("complete", [True, False, None])
def test_empty_further_search_skips_inventory_only_with_complete_evidence(work, fixtures, monkeypatch, complete):
    from types import SimpleNamespace
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    answer(root, share, fixtures["tide-answers-further-search"])
    order = []
    inventory = audit_run.judgments

    def match(*args):
        order.append("search")
        if complete is None:
            return SimpleNamespace(places=[])
        return SimpleNamespace(places=[], completeness="complete" if complete else "incomplete")

    def discover(*args, **kwargs):
        order.append("inventory")
        return inventory(*args, **kwargs)

    monkeypatch.setattr(audit_run, "search_result", match)
    monkeypatch.setattr(audit_run, "judgments", discover)
    remaining = run.join()
    if complete:
        assert not remaining and order == ["search"]
    else:
        assert keys(remaining) == sorted([KEY + RULE, KEY + SPRING])
        assert order == ["search", "inventory"]


def further_named(work, fixtures):
    """-> (the project, its commit) of a run never ended whose reader named further reading by a search."""
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    answer(root, share, fixtures["tide-answers-further-search"])
    run.join()
    return root, base


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")
def test_a_later_run_of_the_same_change_lists_what_a_kept_further_line_names(work, fixtures):
    root, base = further_named(work, fixtures)
    later, _ = audit_run.start(root, ".ai/tmp/audit-specs/later.md", ["documentation"], base)
    assert sorted(later.data["judgments"]) == sorted(KEY + unit for unit in (SPRING, NEAP))


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")
def test_a_run_started_afresh_lists_nothing_a_kept_further_line_names(work, fixtures):
    root, base = further_named(work, fixtures)
    again, _ = audit_run.start(root, ".ai/tmp/audit-specs/again.md", ["documentation"], base, afresh=True)
    assert list(again.data["judgments"]) == [KEY + NEAP]


def refused_over_the_neaps(work, fixtures, answers):
    """-> the one reason a run over the changed neap tides refused a reader's answers with, its judgment left unanswered
    and no other listed."""
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    answer(root, share, fixtures[answers])
    assert run.join() == [] and list(run.data["judgments"]) == [KEY + NEAP] == list(run.data["unanswered"])
    (line,) = run.data["refused"]
    return line


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.parametrize("answers, refusal", [
    pytest.param(answers, refusal, marks=pytest.mark.reads("audit-reader-answers.md", answers), id=answers.partition("tide-answers-")[2])
    for answers, refusal in [
        ("tide-answers-further-for-a-check-outside-the-share", "a further line names no check of the share"),
        ("tide-answers-satisfied-over-a-check-outside-the-share", "a satisfied line names a check and a file no judgment of the share holds"),
        ("tide-answers-satisfied-over-the-rule", "a satisfied line names a check and a file no judgment of the share holds"),
    ]
])
def test_a_line_naming_what_its_share_does_not_hold_is_refused_and_lists_nothing(work, fixtures, answers, refusal):
    assert refusal in refused_over_the_neaps(work, fixtures, answers)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.parametrize("answers, refusal", [
    pytest.param(answers, refusal, marks=pytest.mark.reads("audit-reader-answers.md", answers), id=answers.partition("tide-answers-")[2])
    for answers, refusal in [
        ("tide-answers-further-search-with-no-query", "a further line holds a search with no Kind or no Query"),
        ("tide-answers-further-search-of-the-working-files", "a search of another Target than current-operative-files"),
    ]
])
def test_a_further_search_out_of_its_form_is_refused_and_lists_nothing(work, fixtures, answers, refusal):
    assert refusal in refused_over_the_neaps(work, fixtures, answers)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed", "tide-further-null-reason")
def test_a_further_request_needs_a_reason(work, fixtures):
    assert "a further line needs a reason" in refused_over_the_neaps(work, fixtures, "tide-further-null-reason")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_keyed_part_is_read_by_the_section_holding_it(work, fixtures):
    root = tides(work, fixtures)
    run, _ = started(root)
    assert run.texts.place(NEAP + " [Moon: quarter]") == run.texts.place(NEAP) != (None, None)


MOORINGS, ROW = HARBOR + " § Moorings", "specs/harbor/index.md row `posting.md`"
TWO_SECTIONS = dict(HARBOR_PROJECT, **{"tide-product-harbor-of-two-sections": HARBOR})
del TWO_SECTIONS["tide-product-harbor"]
HARBOR_READS = ("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-product-index-of-a-folder",
                "tide-harbor-folder-index", "tide-product-harbor-of-two-sections", "tide-product-overview")


def changed_since_a_commit(work, fixtures, placed, changed, path):
    """-> (a project committed and then changed in one file, the commit)."""
    root = project(work, fixtures, placed)
    base = committed(root)
    (root / path).write_text(fixtures[changed], encoding="utf-8", newline="\n")
    return root, base


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-product-harbor-moorings-changed")
def test_a_targeted_run_reads_a_changed_unit_of_a_file_in_the_files_place(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, TWO_SECTIONS, "tide-product-harbor-moorings-changed", HARBOR)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    # the changed section stands for its file with the file's row and with the overview; the file is not read whole,
    # and its unchanged section is in no judgment
    assert sorted(run.data["judgments"].values()) == [[SUMMARY, MOORINGS, OVERVIEW], [SUMMARY, MOORINGS, ROW]]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-harbor-folder-index-posting-row-rewritten")
def test_a_targeted_run_reads_a_file_whole_with_its_own_rewritten_row_and_no_other_file_of_the_index(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, TWO_SECTIONS, "tide-harbor-folder-index-posting-row-rewritten",
                                        "specs/harbor/index.md")
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    listed = list(run.data["judgments"].values())
    assert [SUMMARY, HARBOR, ROW] in listed
    # the overview's row was not written, so the changed index brings no judgment of the overview
    assert not [unit for _, unit, place in listed if OVERVIEW in (unit, place)]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-harbor-folder-index-posting-row-rewritten", "tide-product-harbor-moorings-changed")
def test_a_file_changed_inside_whose_own_row_was_rewritten_is_read_whole_with_that_row_alone(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, TWO_SECTIONS, "tide-harbor-folder-index-posting-row-rewritten",
                                        "specs/harbor/index.md")
    (root / HARBOR).write_text(fixtures["tide-product-harbor-moorings-changed"], encoding="utf-8", newline="\n")
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    listed = list(run.data["judgments"].values())
    # the new row is held to the whole file, and with the overview the file gives way to the section the change wrote
    assert [SUMMARY, HARBOR, ROW] in listed and [SUMMARY, MOORINGS, OVERVIEW] in listed
    assert [SUMMARY, HARBOR, OVERVIEW] not in listed


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-product-harbor-moorings-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-summaries-satisfied")
def test_a_satisfied_answer_on_a_file_whole_is_kept_for_each_unit_so_a_later_change_owes_its_units_alone(work, fixtures):
    root = project(work, fixtures, TWO_SECTIONS)
    run, shares = audit_run.start(root, REPORT, spec_text.run_sub_scopes())
    for share in shares:
        answer(root, share, fixtures["tide-answers-summaries-satisfied"])
    assert run.join() == [] and run.data["unanswered"] == {}
    (root / HARBOR).write_text(fixtures["tide-product-harbor-moorings-changed"], encoding="utf-8", newline="\n")
    later, shares = audit_run.start(root, ".ai/tmp/audit-specs/later.md", spec_text.run_sub_scopes())
    # the file's pairs give way to the one unit of it whose text changed, with each place the file is read with
    assert keys(shares) == sorted("%s | %s -> %s" % (SUMMARY, MOORINGS, place) for place in (OVERVIEW, ROW))


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-product-harbor-moorings-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-summaries-satisfied")
def test_a_satisfied_answer_on_a_file_changed_since_its_share_was_packed_is_kept_for_no_unit(work, fixtures):
    root = project(work, fixtures, TWO_SECTIONS)
    run, shares = audit_run.start(root, REPORT, spec_text.run_sub_scopes())
    for share in shares:
        answer(root, share, fixtures["tide-answers-summaries-satisfied"])
    (root / HARBOR).write_text(fixtures["tide-product-harbor-moorings-changed"], encoding="utf-8", newline="\n")
    # no reader saw the changed section, so the file is owed whole again
    with pytest.raises(ValueError, match="files changed since packing"):
        audit_run.Run(root, root / REPORT).join()
    assert not audit_run.load(run.store_file)


CITED, PASSAGE, BOATS = "docs/style.md § Tide Style", "docs/notes.md:3", GUIDE + " § Harbor Boats"
NOTES = dict(PAIRS, **{"tide-guide": GUIDE, "tide-notes-citing": "docs/notes.md", "tide-follow-ups": ".ai/follow-ups.md"})


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_cited_section_is_listed_as_a_pair_with_the_passage_citing_it(work, fixtures):
    run, _ = audit_run.start(project(work, fixtures, NOTES), REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert [HOME, CITED, PASSAGE] in run.data["judgments"].values()


@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-of-boats",
                   "tide-notes-citing-the-boats")
def test_a_cited_section_holding_only_its_records_is_read_with_them(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-guide-of-boats": GUIDE, "tide-notes-citing-the-boats": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    (key, (check, unit, place)), = run.data["judgments"].items()
    assert (check, unit, place) == (HOME, BOATS, PASSAGE)
    assert run.texts.text(unit, audit_run.role_of(place)).strip() == fixtures["tide-guide-of-boats"].strip()


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-of-boats",
                   "tide-guide-of-boats-ferry-moved", "tide-notes-citing-the-boats")
def test_moving_a_boat_invalidates_its_citing_passage(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-guide-of-boats": GUIDE, "tide-notes-citing-the-boats": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    (key, (check, unit, place)), = run.data["judgments"].items()
    keep_satisfied(run, key)
    (root / GUIDE).write_text(fixtures["tide-guide-of-boats-ferry-moved"], encoding="utf-8", newline="\n")
    assert audit_run.Run(root, root / REPORT).fp(key) != run.fp(key)
    assert not audit_run.Run(root, root / REPORT).good(key)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_citation_in_a_tables_enforces_cell_gives_no_pair(work, fixtures):
    root = project(work, fixtures, NOTES)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    # the notes cite the rule of style twice, once in a sentence and once in their table's Enforces column
    assert (root / "docs/notes.md").read_text(encoding="utf-8").count(CITED) == 2
    assert {place for check, _, place in run.data["judgments"].values() if check == HOME} == {PASSAGE}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-notes-showing-a-citation")
def test_a_citation_an_example_only_shows_and_one_of_no_file_give_no_pair(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-notes-showing-a-citation": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert [key for key, (check, _, _) in run.data["judgments"].items() if check == HOME] == []


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_working_file_a_passage_names_gives_no_pair(work, fixtures):
    root = project(work, fixtures, NOTES)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert "`.ai/follow-ups.md`" in (root / "docs/notes.md").read_text(encoding="utf-8")
    assert {unit.split(" § ")[0].split(":")[0] for check, unit, _ in run.data["judgments"].values() if check == HOME} == {STYLE, GUIDE}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_share_writes_a_pairs_unit_with_the_place_it_is_read_with(work, fixtures):
    root = project(work, fixtures, NOTES)
    _, (share,) = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert "- %s | %s | unit: `%s` | read with: `%s`" % (named(share, CITED + " -> " + PASSAGE), HOME, CITED, PASSAGE) in (
        root / share["share"]).read_text(encoding="utf-8")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_changed_section_is_compared_once_for_the_passages_citing_it(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, shares = audit_run.start(root, REPORT, ["documentation"], base)
    comparison = "%s | %s -> its text at the revision %s, for the passages depending on it" % (HOME, CITED, base)
    # the passage did not change, so its pair is not listed: the section's one comparison decides it
    assert run.data["comparisons"] == {comparison: [[HOME, CITED, PASSAGE]]}
    assert "%s | %s -> %s" % (HOME, CITED, PASSAGE) not in run.data["judgments"]
    share = next(s for s in shares if comparison in keys([s]))
    assert "the passages depending on it: `%s`" % PASSAGE in (root / share["share"]).read_text(encoding="utf-8")


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-home-satisfied-with-further-reading")
def test_a_comparisons_reader_names_the_pairs_to_judge(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, shares = audit_run.start(root, REPORT, ["documentation"], base)
    for each in shares:
        answer(root, each, fixtures["tide-answers-home-satisfied-with-further-reading"])
    # the reader calls for every pair of the section, which is listed and owed
    (second,) = run.join()
    assert keys([second]) == ["%s | %s -> %s" % (HOME, CITED, PASSAGE)]


def compared(work, fixtures):
    """-> (a run over the revised rule of style, its comparison's judgment, the comparison's role naming its revision
    as HEAD)."""
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, _ = audit_run.start(root, REPORT, ["documentation"], base)
    comparison = "%s | %s -> its text at the revision %s, for the passages depending on it" % (HOME, CITED, base)
    return run, comparison, audit_run.EARLIER + "HEAD, for the passages depending on it"


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparisons_fingerprint_stands_whatever_its_revision_is_named(work, fixtures):
    run, comparison, renamed = compared(work, fixtures)
    assert audit_run.fingerprint(run.texts, run.held, HOME, CITED, renamed) == run.fp(comparison)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparisons_fingerprint_changes_with_the_earlier_text(work, fixtures):
    run, comparison, renamed = compared(work, fixtures)

    class OtherEarlierText:
        def __getattr__(self, name):
            return getattr(run.texts, name)

        def earlier(self, base, unit, role):
            return "another text"
    assert audit_run.fingerprint(OtherEarlierText(), run.held, HOME, CITED, renamed) != run.fp(comparison)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparison_takes_the_earlier_text_as_the_revision_held_it(work, fixtures):
    run, _, renamed = compared(work, fixtures)
    assert run.texts.earlier("HEAD", CITED, audit_run.role_of(renamed)) == fixtures["tide-style"].rstrip("\n") + "\n"


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised", "tide-notes-citing-lower")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-home-satisfied-with-further-reading")
def test_an_unanswered_judgment_the_user_accepted_is_still_found_after_its_passage_moves(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, shares = audit_run.start(root, REPORT, ["documentation"], base)
    for each in shares:
        answer(root, each, fixtures["tide-answers-home-satisfied-with-further-reading"])
    # the reader of the pair the comparison called for writes nothing, and the run ends with it unanswered
    (second,) = run.join()
    answer(root, second)
    assert run.join() == []
    # the notes then hold the passage two lines lower: the pair is listed where the passage now stands, by the further
    # line kept with the comparison's answer, and what the user accepted is found by its text
    (root / "docs/notes.md").write_text(fixtures["tide-notes-citing-lower"], encoding="utf-8", newline="\n")
    moved = "no good answer as the files stand: %s | %s -> docs/notes.md:5" % (HOME, CITED)

    def owed(*accepted):
        return audit_run.owed_for_change(root, root / ".ai/tmp/audit-specs", ["documentation"], base, accepted=accepted)
    assert owed() == [moved] and owed(REPORT) == []


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-opening",
                   "tide-guide-opening-longer", "tide-notes-citing", "tide-follow-ups")
def test_a_comparison_of_a_files_opening_takes_the_earlier_opening_and_no_line_beside_it(work, fixtures):
    placed = dict(NOTES, **{"tide-guide-opening": GUIDE})
    del placed["tide-guide"]
    root, base = changed_since_a_commit(work, fixtures, placed, "tide-guide-opening-longer", GUIDE)
    run, _ = audit_run.start(root, REPORT, ["documentation"], base)
    # the notes refer to the guide whole, so its changed opening is compared for them, named by the lines it now holds
    (unit, place), = [(unit, place) for check, unit, place in run.data["judgments"].values() if check == HOME]
    assert unit == GUIDE + ":1-4" and place.startswith(audit_run.EARLIER)
    assert run.texts.earlier(base, unit, audit_run.role_of(place)) == "The guide gives the tides.\n"


def replaced_read(work, fixtures):
    """-> (a run whose check reads a change against what it replaced, that reading's judgment)."""
    root = tides(work, fixtures, tide_reading_units_reading_a_change=audit_run.READING_UNITS)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, _ = started(root, base)
    return run, KEY + NEAP + " -> the text its change replaced, at the revision " + base


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_check_reading_a_change_against_what_it_replaced_lists_that_reading_apart(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    assert sorted(run.data["judgments"]) == sorted([KEY + NEAP, replaced])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_reading_against_the_text_replaced_reads_the_unit_alone(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    role = audit_run.role_of(run.data["judgments"][replaced][2])
    assert run.texts.place(NEAP, role) == run.texts.place(NEAP, "alone") != (None, None)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_reading_against_the_text_replaced_holds_a_fingerprint_of_its_own(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    assert run.fp(KEY + NEAP) != run.fp(replaced)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers", "audit-report-accounts-for-every-judgment")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_the_report_counts_all_three_satisfied_judgments_and_leaves_none_unanswered(work, fixtures):
    root = tides(work, fixtures)
    run = ended(root, fixtures)
    assert sorted(run.data["judgments"]) == sorted(KEY + unit for unit in (RULE, NEAP, SPRING))
    assert run.data["unanswered"] == {}
    report = (root / REPORT).read_text(encoding="utf-8")
    assert "- Judgments on the list: 3" in report.splitlines()
    assert audit_run.unanswered(root / REPORT) == 0


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-harbor-folder-index-showing-a-row")
def test_a_row_shown_in_a_fenced_block_of_an_index_is_no_row_of_it(work, fixtures):
    index = "specs/harbor/index.md"
    texts = audit_run.Texts(project(work, fixtures, dict(PAIRS, **{"tide-harbor-folder-index-showing-a-row": index})))
    assert texts.text(index + " row `posting.md`") == "| `posting.md` | Where the harbor posts its tides |"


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


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_full_run_judges_each_fixture_once_with_every_test_reading_it(work, fixtures):
    root = project(work, fixtures, CLOCK)
    assert fixture_judgments(root) == [(HIGH, WITH_TESTS), (LOW, WITH_TESTS)]
    assert audit_run.fixture_readers(audit_run.Texts(root), OF_HIGH | OF_LOW) == {
        HIGH: [TESTS + "::test_a_high_tide_is_read", TESTS + "::test_a_low_tide_follows_a_high_tide"],
        LOW: [TESTS + "::test_a_low_tide_follows_a_high_tide"]}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_fixture_no_test_reads_is_still_one_judgment(work, fixtures):
    assert fixture_judgments(project(work, fixtures, CLOCK), comparisons=OF_HIGH) == [(HIGH, WITH_TESTS), (LOW, "")]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.parametrize("changed, path, listed", [
    pytest.param("tide-fixture-file-low-tide-changed", FIXTURE_FILE, [LOW],
                 marks=pytest.mark.reads("audit-run.md", "tide-fixture-file-low-tide-changed")),
    pytest.param("tide-fixture-tests-order-changed", TESTS, [HIGH, LOW],
                 marks=pytest.mark.reads("audit-run.md", "tide-fixture-tests-order-changed")),
], ids=["a-fixture", "a-test-reading-two"])
@pytest.mark.reads(*CLOCK_READS)
def test_a_targeted_run_judges_the_fixtures_a_change_to_them_or_to_their_tests_touched(work, fixtures, changed, path, listed):
    root, base = changed_since_a_commit(work, fixtures, CLOCK, changed, path)
    assert fixture_judgments(root, base) == [(unit, WITH_TESTS) for unit in listed]


def clock_run(root, monkeypatch):
    """-> (the run, its shares) of an exhaustive reading of the harbor's tests, the tests collected taken as given."""
    monkeypatch.setattr(audit_run, "script_tests", lambda *_: ({}, OF_HIGH | OF_LOW))
    return audit_run.start(root, REPORT, ["skills"], depth="deep", all_options=True)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads(*CLOCK_READS)
@pytest.mark.reads("audit-run.md", "tide-fixture-tests-order-changed")
def test_an_answer_on_a_fixture_falls_with_a_change_to_any_test_reading_it(work, fixtures, monkeypatch):
    root = project(work, fixtures, CLOCK)
    key = "Skill form | %s -> %s" % (HIGH, WITH_TESTS)
    run = clock_run(root, monkeypatch)[0]
    before = run.fp(key)
    keep_satisfied(run, key)
    assert audit_run.Run(root, root / REPORT).fp(key) == before  # a run taken up again reads the same tests
    (root / TESTS).write_text(fixtures["tide-fixture-tests-order-changed"], encoding="utf-8", newline="\n")
    assert audit_run.Run(root, root / REPORT).fp(key) != before
    assert not audit_run.Run(root, root / REPORT).good(key)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_share_names_each_test_reading_a_fixture_once(work, fixtures, monkeypatch):
    root = project(work, fixtures, CLOCK)
    _, shares = clock_run(root, monkeypatch)
    lines = "\n".join((root / share["share"]).read_text(encoding="utf-8") for share in shares).splitlines()
    high = [line.partition(" | read with: ")[2] for line in lines if "`%s`" % HIGH in line]
    assert high == ["%s, `%s`: `test_a_high_tide_is_read`, `test_a_low_tide_follows_a_high_tide`" % (WITH_TESTS, TESTS)]


@pytest.mark.parametrize("asked", [GUIDE + ":3-5", PASSAGE], ids=["by-the-record", "by-the-place-saying-it"])
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-of-boats",
                   "tide-notes-citing-the-boats")
def test_a_passage_under_the_label_of_a_sections_records_is_the_first_records(work, fixtures, asked):
    root = project(work, fixtures, dict(PAIRS, **{"tide-guide-of-boats": GUIDE, "tide-notes-citing-the-boats": "docs/notes.md"}))
    pairs = {frozenset(pair) for pair in audit_run.same_saying(root, audit_run.Texts(root), {asked})}
    # the record's own words are compared, whichever side is asked, and never the section's heading and label
    assert {BOATS + " [Name: ferry]", "docs/notes.md § Notes"} in pairs
    assert not [pair for pair in pairs if BOATS in pair]


@pytest.mark.reads("audit-run.md", "tide-guide-asking")
def test_a_passage_closing_on_a_question_is_asked_as_a_statement(work, fixtures):
    texts = audit_run.Texts(project(work, fixtures, {"tide-guide-asking": GUIDE}))
    assert audit_run.asked_of(texts, GUIDE + ":3-3") == (
        "The rule determines the answer to “The slipway floods at high water. When does it dry?”.")


@pytest.mark.reads(*READS)
def test_a_project_within_a_repository_keeps_its_answers_to_itself(work, fixtures):
    root = tides(work, fixtures)
    committed(work)
    kept = ".ai/tmp/audit-specs/kept-answers.json"
    assert audit_run.store_path(root) == root / kept
    assert audit_run.store_path(work).resolve() == (work / kept).resolve()


@pytest.mark.reads(*READS)
def test_a_worktree_keeps_its_answers_in_the_main_project(work, fixtures):
    root = tides(work, fixtures)
    committed(root)
    made = subprocess.run(["git", "worktree", "add", "-q", "--detach", str(work / "beside")], cwd=root, capture_output=True,
                          **spec_text.NO_WINDOW)
    assert made.returncode == 0
    assert audit_run.store_path(work / "beside").resolve() == (root / ".ai/tmp/audit-specs/kept-answers.json").resolve()


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_show_share_prints_the_piece_header(work, fixtures):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    shown = ran(root, "--show-share", share["share"])
    assert shown.returncode == 0 and shown.stdout.startswith("Piece 1 of 1 of " + share["share"])


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_share_is_shown_with_its_methods_its_rules_and_each_unit_whole(work, fixtures):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    _, body = audit_run.read_piece(root, share["share"], 1)
    printed = body.splitlines()
    for path in (METHOD, STYLE, GUIDE):
        lines = (root / path).read_text(encoding="utf-8").rstrip("\n").split("\n")
        assert [line for n, line in enumerate(lines, 1) if "%d: %s" % (n, line) not in printed] == []


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style",
                   "tide-guide-of-one-long-line")
def test_a_line_longer_than_a_piece_is_shown_whole_over_pieces(work, fixtures, monkeypatch):
    root = tides(work, fixtures, tide_guide_of_one_long_line=GUIDE)
    _, (share,) = started(root)
    monkeypatch.setattr(audit_run, "PIECE", 100)
    pieces = audit_run.share_pieces(root, share["share"])
    continued = [line for piece in pieces for line in piece.split("\n") if not line.endswith(", continued")]
    line = (root / GUIDE).read_text(encoding="utf-8").split("\n")[2]
    assert "3: " + line in "".join(continued)
    assert max(len(piece) for piece in pieces) <= 100 + len("== %s, continued\n" % CHECKS)


def shown(root, share):
    """-> (the lines a share's pieces open with, saying where each thing it gives stands, the lines of its units and the
    places read with them)."""
    lines = "\n".join(audit_run.share_pieces(root, share["share"])).split("\n")
    return (lines[:lines.index("=== The methods and the rules they enforce")],
            lines[lines.index("=== The methods and the rules they enforce") + 1:])


def numbered(root, path, first, last):
    """-> the lines of a file as a piece prints them, each after its number."""
    lines = (root / path).read_text(encoding="utf-8").split("\n")
    return ["%d: %s" % (n, lines[n - 1]) for n in range(first, last + 1)]


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_pair_is_shown_with_both_its_sides(work, fixtures):
    root = project(work, fixtures, NOTES)
    _, (share,) = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    said, printed = shown(root, share)
    pair, = [line for line in said if "unit `%s`" % CITED in line]
    assert pair.endswith("; read with `%s`: `docs/notes.md` lines 3-3" % PASSAGE)
    at = printed.index("== docs/notes.md, lines 3-3")
    assert printed[at + 1] == numbered(root, "docs/notes.md", 3, 3)[0]
    at = next(n for n, line in enumerate(printed) if line.startswith("== %s, lines 1-" % STYLE))
    assert printed[at + 1:at + 4] == numbered(root, STYLE, 1, 3)


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_fixture_is_shown_with_each_test_reading_it(work, fixtures, monkeypatch):
    root = project(work, fixtures, CLOCK)
    _, shares = clock_run(root, monkeypatch)
    share = next(share for share in shares if "Skill form | %s -> %s" % (HIGH, WITH_TESTS) in keys([share]))
    said, printed = shown(root, share)
    high, = [line for line in said if "unit `%s`" % HIGH in line]
    assert "`%s::test_a_high_tide_is_read`: `%s` lines 1-2" % (TESTS, TESTS) in high
    assert "`%s::test_a_low_tide_follows_a_high_tide`: `%s` lines 5-6" % (TESTS, TESTS) in high
    lines = (root / FIXTURE_FILE).read_text(encoding="utf-8").split("\n")
    snippet = next(n for n, line in enumerate(lines, 1) if line.strip() == "06:10")
    for line in numbered(root, TESTS, 1, 2) + numbered(root, TESTS, 5, 6) + numbered(root, FIXTURE_FILE, snippet, snippet):
        assert line in printed


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_unit_read_against_the_text_replaced_is_shown_with_that_text(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    (share,), place = run.data["shares"], run.data["judgments"][replaced][2]
    _, printed = shown(run.root, share)
    neaps = fixtures["tide-guide"].split("\n")
    neaps = "\n".join(neaps[neaps.index("## Neap Tides"):]).rstrip("\n")
    # the unit stands as the change left it, and after it, last of the share, as the revision held it
    now, _, before = "\n".join(printed).partition("== %s, %s\n" % (named(share, NEAP + " -> " + place), place))
    assert "The ferry runs at every tide." in now and before.rstrip("\n") == neaps


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_changed_section_is_shown_with_its_earlier_text(work, fixtures):
    run, comparison, _ = compared(work, fixtures)
    (share,), place = run.data["shares"], run.data["judgments"][comparison][2]
    index, printed = shown(run.root, share)
    question = named(share, CITED + " -> " + place)
    reference = next(line for line in index if line.startswith(question + ", "))
    assert place in reference
    owner = reference.partition("reuse earlier lines from ")[2].partition(";")[0] or question
    now, marker, before = "\n".join(printed).partition("== " + owner + ", ")
    assert marker and "It gives each height in meters." in now
    assert before.partition("\n")[2].rstrip("\n") == fixtures["tide-style"].rstrip("\n")


@pytest.mark.action("--pack-shares", "--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_changed_section_is_shown_with_the_passages_depending_on_it(work, fixtures):
    run, comparison, _ = compared(work, fixtures)
    (share,) = run.data["shares"]
    said, printed = shown(run.root, share)
    line, = [line for line in said if "unit `%s`" % CITED in line and "for the passages depending on it" in line]
    assert line.endswith("; the passages depending on it `%s`: `docs/notes.md` lines 3-3" % PASSAGE)
    assert printed[printed.index("== docs/notes.md, lines 3-3") + 1] == numbered(run.root, "docs/notes.md", 3, 3)[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_the_passages_depending_on_a_changed_section_count_in_its_shares_size(work, fixtures, monkeypatch):
    run, comparison, _ = compared(work, fixtures)
    asked, place = [], run.texts.place
    monkeypatch.setattr(run.texts, "place", lambda name, role="pair": asked.append(name) or place(name, role))
    monkeypatch.setattr(run, "owed", lambda: [comparison])
    run.pack()
    assert PASSAGE in asked  # the size of a share is the size of the places packing looks up


@pytest.mark.action("--show-share")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("asked, told", [(("share-9-9.md",), "no run packed the share"), (("share-1-1.md", "--piece", "2"), "no piece 2")])
def test_a_share_or_a_piece_the_run_does_not_hold_is_refused(work, fixtures, asked, told):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    refused = ran(root, "--show-share", share["share"].replace("share-1-1.md", asked[0]), *asked[1:])
    assert refused.returncode == 1 and told in refused.stdout


ADDED, OWN = "AGENTS.md § Spec of Record", "AGENTS.md § The Harbor's Own"
INSTRUCTIONS = dict(PAIRS, **{"tide-agents-citing-the-style-twice": "AGENTS.md"})
INSTRUCTIONS_READS = ("audit-run.md", *INSTRUCTIONS)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_an_audit_reads_only_what_spec_of_record_added_to_the_root_instructions(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    # both sections cite the rule in the same words
    assert [(unit, place) for check, unit, place in run.data["judgments"].values() if check == HOME] == [(CITED, "AGENTS.md:9")]


@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_a_place_saying_the_same_is_never_the_projects_own_part_of_the_root_instructions(work, fixtures):
    texts = audit_run.Texts(project(work, fixtures, INSTRUCTIONS))
    found = {name for pair in audit_run.same_saying(texts.root, texts, {STYLE + ":3"}) for name in pair}
    assert ADDED in found and OWN not in found


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*INSTRUCTIONS_READS)
@pytest.mark.reads("audit-run.md", "harbor-clock-instruction")
def test_a_change_to_the_projects_own_part_of_the_root_instructions_owes_no_judgment(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    base = committed(root)
    project(work, fixtures, {"harbor-clock-instruction": "AGENTS.md"})
    run, shares = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    assert run.data["judgments"] == {} and shares == []


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "harbor-flood-instruction", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")
def test_a_further_search_of_documentation_excludes_both_parts_of_root_instructions(work, fixtures):
    root = tides(work, fixtures, harbor_flood_instruction="AGENTS.md")
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, (share,) = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    answer(root, share, fixtures["tide-answers-further-search"])
    run.join()
    # Both sections match, but this check only reads documentation.
    assert KEY + SPRING in run.data["judgments"]
    assert KEY + ADDED not in run.data["judgments"] and KEY + OWN not in run.data["judgments"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*INSTRUCTIONS_READS)
@pytest.mark.reads("audit-run.md", "tide-notes-citing-the-instructions")
def test_a_passage_citing_the_root_instructions_is_read_with_the_added_part_alone(work, fixtures, monkeypatch):
    import search
    root = project(work, fixtures, dict(INSTRUCTIONS, **{"tide-notes-citing-the-instructions": "docs/notes.md"}))
    engine = type(search.search_of(root))
    given = engine.cited_sections

    def with_the_file_whole(self, *args):
        """The search reads the bare name on line 7 as no reference, so what it would give for one is added."""
        answer = given(self, *args)
        answer.places.append(next(str(p) for p in answer.places if " line 5 cites" in str(p)).replace(
            " line 5 ", " line 7 ").replace(ADDED, "AGENTS.md"))
        return answer
    monkeypatch.setattr(engine, "cited_sections", with_the_file_whole)
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    read = {place: run.texts.text(unit) for check, unit, place in run.data["judgments"].values() if unit.startswith("AGENTS.md")}
    # the notes refer to the project's own section on line 3, the added one on line 5 and the file whole on line 7
    assert sorted(read) == ["docs/notes.md:5", "docs/notes.md:7"]
    assert all(text.startswith("## Spec of Record") and "The Harbor's Own" not in text for text in read.values())


@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_a_check_reads_no_unit_and_no_passage_of_the_projects_own_part_of_the_root_instructions(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    assert audit_run.designs.instructions_reached(root, {"AGENTS.md", STYLE}) == {ADDED, STYLE}


@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_qualified_instruction_passages_exclude_the_projects_own_part(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    pair = " -> " + CITED
    assert audit_run.designs.instructions_reached(root, {
        "AGENTS.md:5", "AGENTS.md:9", OWN, ADDED, "AGENTS.md:5" + pair, "AGENTS.md:9" + pair, OWN + pair}) == {
        "AGENTS.md:9", ADDED, "AGENTS.md:9" + pair}


CLOCK_CODE = ".ai/skills/lib/clock.py"
CLOCK_USERS = ".ai/skills/lib/harbor.py"
CLOCK_CHANGE = {"tide-reading-checks-of-skill-form": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE,
                "tide-clock-before": CLOCK_CODE, "tide-clock-callers": CLOCK_USERS}
CLOCK_CHANGE_READS = ("audit-run.md", *CLOCK_CHANGE, "tide-clock-after")


def changed_clock(work, fixtures):
    root = project(work, fixtures, CLOCK_CHANGE)
    base = committed(root)
    (root / CLOCK_CODE).write_text(fixtures["tide-clock-after"], encoding="utf-8", newline="\n")
    return root, base


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS)
def test_a_targeted_clock_change_reaches_surviving_callers_once_and_leaves_an_unrelated_clock_alone(work, fixtures):
    root, base = changed_clock(work, fixtures)
    texts = audit_run.Texts(root)
    listed = audit_run.judgments(root, texts, ["skills"], base)[0]
    subjects = [unit for check, unit, place in listed.values() if check == "Skill form" and not place]
    assert sorted(u for u in subjects if u.startswith(CLOCK_USERS)) == [
        CLOCK_USERS + "::light", CLOCK_USERS + "::read_tide", CLOCK_USERS + "::ring"]
    assert texts.callers[CLOCK_USERS + "::read_tide"] == [CLOCK_CODE + "::tide"]
    assert texts.callers[CLOCK_USERS + "::light"] == [CLOCK_CODE + "::lamp"]
    assert CLOCK_CODE + "::tide" in subjects
    assert not {CLOCK_CODE + "::" + name for name in ("sunrise", "bell", "lamp")} & set(subjects)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS)
@pytest.mark.parametrize("name, expected", [
    ("tide", ""), ("dock", "def dock(time):"), ("hour", None),
    ("reading", "value = time.hour"), ("chime", "def bell(time)")])
def test_a_change_comparison_gets_only_its_predecessor(work, fixtures, name, expected):
    root, base = changed_clock(work, fixtures)
    prior = audit_run.Texts(root).earlier(base, CLOCK_CODE + "::" + name, "alone")
    if expected is None:
        assert prior == fixtures["tide-clock-before"].split("\n\n")[0]
    elif expected:
        assert expected in prior
    else:
        assert prior == ""
    assert "return time.sunrise" not in prior


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-clock-change-rule")
def test_a_reader_sees_an_addition_without_the_removed_body(work, fixtures):
    root, base = changed_clock(work, fixtures)
    project(work, fixtures, {"tide-clock-change-rule": audit_run.READING_UNITS})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    caller = audit_run.key_of("Skill form", CLOCK_USERS + "::read_tide", None)
    question = audit_run.key_of("Skill form", CLOCK_CODE + "::tide", audit_run.REPLACED + base)
    assert caller in keys(shares) and question in keys(shares)
    assert audit_run.key_of("Skill form", CLOCK_USERS + "::read_tide", audit_run.REPLACED + base) not in keys(shares)
    removed = fixtures["tide-clock-before"].splitlines().index("def lamp(time):") + 1
    assert all(not (first <= removed <= last) for s in shares
               for first, last in s["ranges"]["earlier"].get(base + ":" + CLOCK_CODE, []))
    (share, jid), = [(s, j) for s in shares for j, (k, _) in s["judgments"].items() if k == question]
    assert any(line.startswith(jid + ":") and "no earlier lines" in line
               for line in (root / share["share"]).read_text(encoding="utf-8").splitlines())


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-clock-change-rule")
def test_a_moved_definition_keeps_its_earlier_path_and_text_in_a_reconstructed_share(work, fixtures):
    root = project(work, fixtures, CLOCK_CHANGE)
    base = committed(root)
    moved = ".ai/skills/lib/quay.py"
    (root / CLOCK_CODE).unlink()
    project(work, fixtures, {"tide-clock-after": moved, "tide-clock-change-rule": audit_run.READING_UNITS})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    unit = moved + "::dock"
    assert run.data["predecessors"][unit][0] == CLOCK_CODE
    key = audit_run.key_of("Skill form", unit, audit_run.REPLACED + base)
    share, = [s for s in shares if key in keys([s])]
    shown = "\n".join(audit_run.share_pieces(root, share["share"]))
    assert "earlier file `" + CLOCK_CODE + "`" in shown and "def dock(time):" in shown


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-clock-change-rule")
def test_a_reopened_caller_keeps_its_context_until_the_clock_changes(work, fixtures):
    root, base = changed_clock(work, fixtures)
    project(work, fixtures, {"tide-clock-change-rule": audit_run.READING_UNITS})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    caller = audit_run.key_of("Skill form", CLOCK_USERS + "::read_tide", None)
    reopened = audit_run.Run(root, root / REPORT)
    assert reopened.fp(caller) == run.fp(caller)
    (root / CLOCK_CODE).write_text(fixtures["tide-clock-before"], encoding="utf-8", newline="\n")
    assert audit_run.Run(root, root / REPORT).fp(caller) != run.fp(caller)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS, "tide-clock-shared-reads")
def test_a_removed_test_with_a_shared_declaration_reaches_only_the_fixtures_it_read(work, fixtures):
    root = project(work, fixtures, dict(CLOCK, **{"tide-clock-shared-reads": TESTS}))
    base = committed(root)
    (root / TESTS).write_text("", encoding="utf-8")
    assert fixture_judgments(root, base, set()) == [(HIGH, "")]



@pytest.mark.reads("audit-run.md", "tide-clock-citing-the-style")
@pytest.mark.parametrize("line, span", [
    pytest.param(1, "1-21", id="the-module"), pytest.param(6, "6-8", id="a-statement"),
    pytest.param(12, "12-14", id="a-function"), pytest.param(18, "18-21", id="a-method")])
def test_a_line_of_code_citing_a_section_is_read_as_the_unit_its_annotation_covers(work, fixtures, line, span):
    texts = audit_run.Texts(project(work, fixtures, {"tide-clock-citing-the-style": CLOCK_CODE}))
    assert texts.annotated("%s:%d" % (CLOCK_CODE, line)) == "%s:%s" % (CLOCK_CODE, span)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", *PAIRS, "tide-clock-citing-the-style")
@pytest.mark.reads("audit-run.md", "harbor-clock-next-hour")
def test_an_answer_on_a_section_cited_from_code_falls_with_a_change_to_the_code(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-clock-citing-the-style": CLOCK_CODE}))
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    key = "%s | %s -> %s:12-14" % (HOME, CITED, CLOCK_CODE)
    assert key in run.data["judgments"]
    keep_satisfied(run, key)
    project(work, fixtures, {"harbor-clock-next-hour": CLOCK_CODE})
    assert audit_run.Run(root, root / REPORT).fp(key) != run.fp(key)
    assert not audit_run.Run(root, root / REPORT).good(key)


SKILL_FOLDER = ".ai/skills/bake-bread/"


@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-the-instructions", "tide-style", "tide-agents-naming-a-helper", "tide-helper",
                   "tide-fixture-tests")
@pytest.mark.reads("audit-skill-form.md", "registry-of-a-bread-skill", "bread-skill-in-its-form")
def test_each_check_reads_a_registered_skills_files_and_principles_held_the_shared_code_too(work, fixtures):
    root = project(work, fixtures, {
        "tide-reading-checks-of-the-instructions": CHECKS, "tide-style": STYLE, "tide-agents-naming-a-helper": "AGENTS.md",
        "tide-helper": "tools/tide-helper.txt", "tide-fixture-tests": SKILL_FOLDER + "scripts/bake.py",
        "registry-of-a-bread-skill": spec_text.REGISTRY, "bread-skill-in-its-form": SKILL_FOLDER + "SKILL.md"})
    project(work, fixtures, {"tide-fixture-tests": ".ai/skills/lib/clock.py", "tide-helper": "tools/tide-clock.txt"})
    units = audit_run.designs.independent_readings(root, spec_text.run_sub_scopes())
    of_the_skill = {SKILL_FOLDER + "SKILL.md", SKILL_FOLDER + "scripts/bake.py"}
    assert units["Agent agnostic"] == of_the_skill | {"AGENTS.md § Spec of Record", "tools/tide-helper.txt"}
    assert units["Principles held"] == of_the_skill | {".ai/skills/lib/clock.py", CHECKS, spec_text.REGISTRY}


OPTIONS = ["citation-support", "repeated-rules", "skill-scripts", "tests-and-fixtures"]
READINGS = pytest.mark.parametrize("additions", [
    *[pytest.param(c, id="+".join(c) or "standard") for n in range(len(OPTIONS) + 1) for c in combinations(OPTIONS, n)],
    pytest.param(None, id="all"),
])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@READINGS
def test_each_depth_gives_its_own_questions_without_changing_the_files(work, additions):
    expected = {
        ("Finished style", GUIDE): None,
        (HOME, GUIDE): OPTIONS[0],
        ("Where a rule lives", GUIDE): OPTIONS[1],
        ("Skill form", ".ai/skills/audit-specs/SKILL.md"): None,
        ("Skill form", ".ai/skills/lib/time.py"): OPTIONS[2],
        (HOME, ".ai/skills/lib/time.py:4"): OPTIONS[2],
        ("Skill form", FIXTURE_FILE): OPTIONS[3],
        (HOME, TESTS + ":3"): OPTIONS[3],
    }
    choice = audit_run.Selection(work, "deep" if additions != () else None, additions or (), additions is None)
    assert choice.options == OPTIONS
    assert {q for q in expected if choice.includes(*q)} == {
        q for q, reading in expected.items() if not reading or additions is None or reading in additions}


@pytest.mark.action("--pack-shares")
@pytest.mark.reports
@pytest.mark.parametrize("choice", [
    {"depth": "full"}, {"depth": "deep"}, {"include": ["citation-support"]},
    {"depth": "deep", "include": ["missing"]}, {"depth": "standard", "targeted": True},
    {"depth": "deep", "include": ["citation-support"], "all_options": True},
])
def test_an_invalid_reading_is_never_a_smaller_audit(work, choice):
    with pytest.raises(ValueError):
        audit_run.Selection(work, **choice)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide",
                   "tide-notes-citing", "tide-follow-ups")
def test_a_request_keeps_its_files_and_only_prepares_selected_comparisons(work, fixtures, monkeypatch):
    root = project(work, fixtures, NOTES)
    with monkeypatch.context() as patch:
        patch.setattr(audit_run, "cited_parts", lambda *args: pytest.fail("unrequested lookup"))
        routine, _ = audit_run.start(root, REPORT, ["documentation"])
    deep, _ = audit_run.start(root, ".ai/tmp/audit-specs/added.md", ["documentation"],
                              depth="deep", include=["citation-support"])
    assert deep.data["files"] == routine.data["files"] and STYLE in deep.data["files"]
    assert [HOME, CITED, PASSAGE] in deep.data["judgments"].values()
    assert not any(j[0] == HOME for j in routine.data["judgments"].values())


def overlapping_share(work, fixtures, monkeypatch):
    import json
    root = tides(work, fixtures)
    sample = json.loads(fixtures["tide-overlapping-input"])
    run, _ = started(root)
    check = "Finished style"
    units = [sample["source"] + ":%d-%d" % tuple(pair) for pair in sample["current"]]
    run.data["judgments"] = {KEY + u: [check, u, None] for u in units}
    monkeypatch.setattr(audit_run, "PIECE", 300)
    share, = run.pack()
    return run, share, units, sample


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-overlapping-input")
def test_overlapping_judgments_fit_and_keep_each_address(work, fixtures, monkeypatch):
    run, share, units, sample = overlapping_share(work, fixtures, monkeypatch)
    assert keys([share]) == sorted(KEY + u for u in units)
    assert share["entry"] + share["body"] * (1 + share["work"]) / share["factor"] <= share["limit"]
    assert sample["distinct_current_lines"] == sum(last - first + 1 for first, last in share["ranges"]["source"][GUIDE])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-overlapping-input")
def test_each_piece_reuses_the_packed_lines_without_redelivery(work, fixtures, monkeypatch):
    run, share, units, sample = overlapping_share(work, fixtures, monkeypatch)
    monkeypatch.setattr(audit_run, "delivery", lambda *args: pytest.fail("a second delivery"))
    pieces = [audit_run.read_piece(run.root, share["share"], n)[1] for n in range(1, share["pieces"] + 1)]
    assert len(pieces) > 1
    shown = "\n".join(pieces)
    assert shown.count("== %s, lines 1-6" % GUIDE) == 1


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-overlapping-input")
def test_overlapping_comparisons_deliver_earlier_lines_once(work, fixtures, monkeypatch):
    run, share, units, sample = overlapping_share(work, fixtures, monkeypatch)
    monkeypatch.undo()
    earlier = sample["earlier"]
    old = audit_run.Texts(run.root)
    old.held[GUIDE] = [""] * (earlier[0][0] - 1) + sample["earlier_text"]
    run.texts.before["original", GUIDE] = old
    monkeypatch.setattr(run.texts, "earlier_lines", lambda *_: (GUIDE, dict(enumerate(sample["earlier_text"], earlier[0][0]))))
    old_place = audit_run.EARLIER + "original"
    for key, _ in share["judgments"].values():
        run.data["judgments"][key][2] = old_place
    pieces, index, _, _ = audit_run.delivery(run.texts, run.data, share, run.held)
    assert "\n".join(pieces).count("\n".join(sample["earlier_text"])) == 1
    assert any("reuse earlier lines from" in line for line in index)
    assert share["ranges"]["earlier"]["original:" + GUIDE] == [tuple(pair) for pair in earlier]
    assert len(sample["earlier_text"]) == sample["distinct_earlier_lines"]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares", "--show-share")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--show-share", "shares-cover-owed-questions")
@pytest.mark.reads(*READS)
def test_a_changed_piece_is_not_a_valid_delivery(work, fixtures):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    part = (root / share["share"]).with_suffix(".pieces") / "1"
    part.write_bytes(part.read_bytes()[:-1])
    with pytest.raises(ValueError, match="prepared reading"):
        audit_run.read_piece(root, share["share"], 1)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares", "--join-answers")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style")
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-time-repaired", "ferry-guide-two-crossings")
@pytest.mark.reads("audit-reader-answers.md", "tide-citation-support", "tide-answers-satisfied")
def test_lost_support_reopens_an_unchanged_question_and_uses_the_original_base(work, fixtures):
    root = tides(work, fixtures, ferry_time_repaired=GUIDE)
    run, (share,) = started(root)
    answer(root, share, fixtures[ALL].rstrip() + "\n" + fixtures["tide-citation-support"])
    assert not run.join() and run.good(KEY + RULE)
    (root / GUIDE).write_text(fixtures["ferry-guide-two-crossings"], encoding="utf-8")
    check, shares = audit_run.start(root, ".ai/tmp/audit-specs/repair.md", [], verify=REPORT)
    assert check.data["base revision"] == run.data["revision"]
    assert KEY + RULE in keys(shares)
    assert check.data["prior"]["path"] == REPORT


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "ferry-unlisted-obligation")
def test_a_run_declaring_no_work_cannot_replace_a_prepared_inventory(work, fixtures):
    import json
    file = work / "earlier.md"
    invalid = json.loads(fixtures["ferry-unlisted-obligation"])
    file.write_text(fixtures["ferry-unlisted-obligation"], encoding="utf-8")
    audit_run.seal_report(file, invalid)
    assert not audit_run.reconciled(file, invalid)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--join-answers")
@pytest.mark.reports
def test_emptying_a_prepared_inventory_invalidates_its_discovery_proof(work):
    file = work / "earlier.md"
    file.touch()
    key = KEY + RULE
    partial = dict(initial=[key], judgments={key: ["Finished style", RULE, None]}, answered={}, covered=[],
                   unanswered={key: {}}, **{"complete inventory": True})
    partial["discovery"] = audit_run.discovery_proof(partial)
    audit_run.seal_report(file, partial)
    assert audit_run.reconciled(file, partial)
    partial.update(initial=[], judgments={}, unanswered={})
    audit_run.seal_report(file, partial)
    assert not audit_run.reconciled(file, partial)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied", "tide-answers-satisfied-over-the-rule")
def test_answering_the_rest_after_starting_again_never_restores_older_answers(work, fixtures):
    root = tides(work, fixtures)
    ended(root, fixtures)
    again, (share,) = started(root, afresh=True, report=".ai/tmp/audit-specs/again.md")
    answer(root, share, fixtures[OVER_RULE])
    second, = again.join()
    answer(root, second)
    assert not again.join()
    resumed, shares = started(root, report=".ai/tmp/audit-specs/rest.md")
    assert resumed.good(KEY + RULE)
    assert keys(shares) == [KEY + NEAP, KEY + SPRING]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.parametrize("kind", ("terms", "pattern", "citers", "lines", "meaning", "cited sections", "code structure"))
def test_each_further_search_keeps_its_own_meaning(kind):
    class Requests:
        def __getattr__(self, name):
            return lambda *args: (name, args)

    query = "function read" if kind == "code structure" else "tide"
    expected = {"cited sections": (), "code structure": ("function", "read")}.get(kind, (query,))
    assert audit_run.search_result(Requests(), {"kind": kind, "query": query}) == (kind.replace(" ", "_"), expected)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *PAIRS, "tide-clock-citing-the-style", "tide-notes-citing")
@READINGS
def test_an_exhaustive_inventory_keeps_an_outside_caller_without_adding_its_file(work, fixtures, additions):
    root = project(work, fixtures, dict(PAIRS, **{"tide-clock-citing-the-style": CLOCK_CODE,
                                                "tide-notes-citing": "docs/notes.md"}))
    choice = audit_run.Selection(root, "deep" if additions or additions is None else None,
                                 additions or (), additions is None)
    texts = audit_run.Texts(root)
    actual = audit_run.judgments(root, texts, ["documentation"], selection=choice)[0]
    expected = set()
    if additions is None or "skill-scripts" in additions:
        expected.update(CLOCK_CODE + ":" + span for span in ("1-21", "6-8", "12-14", "18-21"))
    if additions is None or "citation-support" in additions:
        expected.add(PASSAGE)
    assert {place for check, unit, place in actual.values() if check == HOME and unit == CITED} == expected
    assert STYLE in texts.subjects and CLOCK_CODE not in texts.subjects


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
@pytest.mark.reads("audit-run.md", "harbor-high-reader")
def test_removing_one_consumer_still_checks_the_fixture_with_its_remaining_reader(work, fixtures):
    root = project(work, fixtures, CLOCK)
    base = committed(root)
    project(work, fixtures, {"harbor-high-reader": TESTS})
    still_read = {pair for pair in OF_HIGH if "test_a_high" in pair}
    assert fixture_judgments(root, base, still_read) == [(HIGH, WITH_TESTS), (LOW, "")]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied", "tide-answers-further-search-with-no-query")
def test_a_refused_dependency_keeps_an_otherwise_satisfied_judgment_open(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[ALL].rstrip() + "\n" + fixtures["tide-answers-further-search-with-no-query"])
    assert not run.join()
    assert set(run.data["unanswered"]) == set(run.data["judgments"]) and run.data["refused"]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "split-support")
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_one_reader_distinguishes_locations_and_only_changed_support_reopens(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    group = named(share, RULE)
    answer(root, share, fixtures["split-support"].replace("LEFT", group + ".1").replace("RIGHT", group + ".2"))
    assert not run.join() and not run.data["unanswered"]
    assert run.data["readers"] == [[share["share"], 4, 0]]
    assert len(run.data["shares"]) == 1
    loaded = audit_run.Run(root, root / REPORT)
    assert loaded.good(KEY + RULE) and loaded.good(KEY + COPY)
    for unit, support in [(RULE, SPRING), (COPY, NEAP)]:
        one, = loaded.answers(loaded.fp(KEY + unit))
        assert one["support"][0][0] == support and one["share"] == share["share"]
    assert not started(root, report=".ai/tmp/audit-specs/unchanged.md")[1]
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8")
    after, shares = started(root, report=".ai/tmp/audit-specs/after.md")
    assert after.good(KEY + RULE) and KEY + COPY in keys(shares)
    assert KEY + RULE not in keys(shares)


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "spring-support")
def test_support_without_a_verdict_cannot_create_another_assignment(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["spring-support"].replace("LEFT", named(share, RULE)))
    assert not run.join()
    assert run.data["ended"] and len(run.data["shares"]) == 1
    assert run.data["added"] == 0 and set(run.data["unanswered"]) == set(run.data["judgments"])


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "split-retry")
@pytest.mark.parametrize("problem", [
    pytest.param(key, marks=pytest.mark.reads("audit-reader-answers.md", key))
    for key in ("split-missing", "split-open", "split-unresolved")])
def test_only_one_unsettled_location_needs_another_pass(work, fixtures, problem):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    group = named(share, RULE)
    answer(root, share, fixtures[problem].replace("LEFT", group + ".1").replace("RIGHT", group + ".2"))
    retry, = run.join()
    assert retry["pass"] == 2 and retry["factor"] == 0.5
    assert keys([retry]) == [KEY + COPY] and run.good(KEY + RULE)
    assert run.data["readers"] == [[share["share"], 3, 1]]
    answer(root, retry, fixtures["split-retry"])
    loaded = audit_run.Run(root, root / REPORT)
    assert not loaded.join() and not loaded.data["unanswered"]
    assert loaded.data["readers"][-1] == [retry["share"], 1, 0]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "location-finding")
def test_a_local_finding_stays_at_its_location_after_an_unchanged_rerun(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    group = named(share, RULE)
    answer(root, share, fixtures["location-finding"].replace("LEFT", group + ".1").replace("RIGHT", group + ".2"))
    assert not run.join() and set(run.data["findings"]) == {KEY + COPY}
    again, shares = started(root, report=".ai/tmp/audit-specs/reuse.md")
    assert not shares and not again.join()
    assert set(again.data["findings"]) == {KEY + COPY} and again.good(KEY + RULE)


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*READS)
def test_a_file_added_after_packing_refuses_the_join_even_before_answers(work, fixtures):
    root = tides(work, fixtures)
    run, _ = started(root)
    (root / "docs/styles.md").write_text(fixtures["tide-style"], encoding="utf-8")
    with pytest.raises(ValueError, match="files changed since packing"):
        run.join()
    assert not run.report.exists()


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-style-revised", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_an_unanswered_repair_survives_another_comparison_with_the_original(work, fixtures):
    root = tides(work, fixtures)
    first, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert not first.join() and KEY + RULE in first.data["findings"]
    (root / STYLE).write_text(fixtures["tide-style-revised"], encoding="utf-8")
    second, shares = audit_run.start(root, ".ai/tmp/audit-specs/second.md", [], verify=REPORT)
    for share in shares:
        answer(root, share)
    assert not second.join() and "undecided" in next(iter(second.data["repairs"].values()))
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8")
    third, shares = audit_run.start(root, ".ai/tmp/audit-specs/third.md", [], verify=second.report)
    assert third.data["base revision"] == first.data["revision"]
    assert {KEY + RULE, KEY + NEAP} <= set(keys(shares))
    assert set(third.data["prior"]["issues"]) == set(second.data["repairs"])


@pytest.mark.action("--pack-shares")
@pytest.mark.reports
@pytest.mark.reads(*READS)
def test_missing_fresh_start_evidence_cannot_restore_earlier_answers(work, fixtures):
    root = tides(work, fixtures)
    fresh, _ = started(root, afresh=True)
    fresh.boundary_file.unlink()
    with pytest.raises(ValueError, match="fresh start record"):
        started(root, report=".ai/tmp/audit-specs/resume.md")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_equal_words_in_different_reading_contexts_keep_their_own_answers(work, fixtures):
    root = tides(work, fixtures)
    target = SKILL_FOLDER + "SKILL.md"
    project(work, fixtures, {"tide-style": target})
    run, _ = started(root)
    check = "Finished style"
    assert run.fp(KEY + RULE) != audit_run.fingerprint(run.texts, run.held, check, target + " § Tide Style", None)
    run.prints.clear()
    run._candidates = {STYLE: [(3, [check], "a new style candidate")]}
    assert run.fp(KEY + RULE) != audit_run.fingerprint(run.texts, run.held, check, RULE, None)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-reader-answers.md", key))
    for key in ("except-object", "except-string", "except-boolean", "except-number", "except-null")
])
def test_a_satisfaction_exception_list_must_be_an_array(work, fixtures, key):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[key])
    assert not run.join()
    assert run.data["refused"] == [share["answers"] + " line 1: except must be an array of judgments"]
    assert {KEY + SPRING, KEY + NEAP} <= set(run.data["unanswered"])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "harbor-lost-import")
def test_the_earlier_import_links_a_surviving_caller_to_its_changed_clock(work, fixtures):
    root, base = changed_clock(work, fixtures)
    project(work, fixtures, {"harbor-lost-import": CLOCK_USERS})
    texts = audit_run.Texts(root)
    audit_run.judgments(root, texts, ["skills"], base)
    assert texts.callers[CLOCK_USERS + "::read_tide"] == [CLOCK_CODE + "::tide"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "harbor-clock-alias", "station-clock-export", "tide-clock-after")
def test_a_reexported_module_alias_keeps_the_clock_as_a_possible_target(work, fixtures):
    root = project(work, fixtures, {"harbor-clock-alias": CLOCK_USERS, "station-clock-export": ".ai/skills/lib/station.py",
                                    "tide-clock-after": CLOCK_CODE})
    changed = {"tide": {CLOCK_CODE + "::tide"}}
    references = audit_run.script_references(audit_run.Texts(root), CLOCK_USERS, changed)
    assert (5, changed["tide"]) in list(references)

# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_verifying_an_unchanged_finding_does_not_repeat_discovery(work, fixtures, monkeypatch):
    import json
    root = tides(work, fixtures)
    first, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert first.join() == []
    log = root / "timing.jsonl"
    monkeypatch.setenv("SPEC_OF_RECORD_AUDIT_TIMINGS", str(log))
    repair, shares = audit_run.start(root, ".ai/tmp/audit-specs/comparison.md", [], verify=REPORT)
    assert set(repair.data["judgments"]) == {KEY + RULE}
    assert repair.good(KEY + RULE) and not shares
    event = json.loads(log.read_text(encoding="utf-8"))
    assert event["ok"] and event["counts"]["prior_questions"] == 1
    assert event["phases"]["judgments"]["calls"] == 1
    assert event["phases"]["independent_readings"]["calls"] == 1
    assert event["counts"].get("ranking_requests", 0) == 0
    assert event["phases"]["start"]["wall_ns"] > 0


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("operation", ["same_saying", "cited_parts"])
def test_identical_queries_keep_every_caller_and_target_with_one_lookup_per_file(work, fixtures, monkeypatch, operation):
    from types import SimpleNamespace
    import search
    root = tides(work, fixtures)
    calls = []

    def meaning(query, limit, narrowed=None):
        calls.append((query, limit, narrowed))
        return SimpleNamespace(places=[SimpleNamespace(path=STYLE, first=3, last=3, lineage="Tide Style")])

    engine = SimpleNamespace(meaning=meaning, close=lambda: None)
    monkeypatch.setattr(search, "search_of", lambda root: engine)
    monkeypatch.setattr(audit_run, "asked_of", lambda texts, passage: fixtures["tide-style"])
    texts = audit_run.Texts(root)
    callers = {GUIDE + ":3", GUIDE + ":7"}
    if operation == "same_saying":
        assert audit_run.same_saying(root, texts, callers) == {(SPRING, RULE), (NEAP, RULE)}
        assert len(calls) == 1
    else:
        requested = {(file, passage) for file in (STYLE, GUIDE) for passage in callers}
        found = audit_run.cited_parts(root, texts, requested)
        assert {(unit.split(":")[0], passage) for unit, passage in found} == requested
        assert len(calls) == 2


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_surviving_line_without_the_citation_does_not_resurrect_a_comparison(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    base = committed(root)
    readings = audit_run.designs.independent_readings(root, ["documentation"])
    readings[audit_run.HOME_HOLDS] = []
    monkeypatch.setattr(audit_run.designs, "independent_readings", lambda *args: dict(readings))
    claim = [audit_run.HOME_HOLDS, RULE, GUIDE + ":3"]
    prior = dict(judgment=audit_run.key_of(*claim), subjects=claim, support=[[RULE, "obsolete"]])
    result = audit_run.judgments(root, audit_run.Texts(root), ["documentation"], base, support=[prior])
    assert prior["judgment"] not in result[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_progress_identifies_a_blocked_phase_before_preparation_finishes(work, fixtures, monkeypatch, capsys):
    import json
    from functools import wraps
    from threading import Event

    root = tides(work, fixtures)
    log = root / "preparation.jsonl"
    progress = root / "preparation.jsonl.progress.jsonl"
    monkeypatch.setenv("SPEC_OF_RECORD_AUDIT_TIMINGS", str(log))
    monkeypatch.setattr(audit_run, "PROGRESS_SECONDS", 0.01)
    seen = Event()
    write = audit_run.write_timing
    readings = audit_run.designs.independent_readings

    def observe(path, event):
        write(path, event)
        if event.get("stack", [])[-1:] == ["independent_readings"]:
            seen.set()

    @wraps(readings)
    def wait_for_progress(*args, **kwargs):
        assert seen.wait(3), "no observation during a blocked inventory"
        assert progress.exists() and not log.exists()
        return readings(*args, **kwargs)

    monkeypatch.setattr(audit_run, "write_timing", observe)
    monkeypatch.setattr(audit_run.designs, "independent_readings", wait_for_progress)
    run, shares = started(root)
    assert shares and len(run.data["judgments"]) == 3
    summary = json.loads(log.read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in progress.read_text(encoding="utf-8").splitlines()]
    assert any(r["stack"][-1] == "independent_readings" and r["elapsed_ns"] >= r["phase_ns"] > 0 for r in rows)
    assert all(r["started_ns"] == summary["started_ns"] for r in rows)
    assert "independent_readings" in capsys.readouterr().err
    assert "Tide Style" not in progress.read_text(encoding="utf-8")
    assert summary["ok"] and summary["phases"]["Run.pack"]["calls"] == 1


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
def test_local_candidates_skip_unrelated_documents_without_changing_the_reading(work, fixtures, monkeypatch):
    from pathlib import Path
    import search
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    subjects = {"Ordinals and counts": {GUIDE}, "Finished style": {GUIDE}}
    expected = [(heading, [row for row in rows if row[0] == GUIDE], counted)
                for heading, rows, counted in search.candidate_groups(root) if any(c in heading for c in subjects)]
    original, reads = Path.read_bytes, []

    def opened(path):
        reads.append(path)
        return original(path)

    monkeypatch.setattr(Path, "read_bytes", opened)
    assert search.candidate_groups(root, subjects) == expected
    assert root / GUIDE in reads and root / STYLE not in reads
    assert any(rows for _, rows, _ in expected)
    reads.clear()
    search.candidate_groups(root, {"Markup": {GUIDE}})
    assert root / STYLE in reads  # a heading in another file can supply a name


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide-with-notes")
def test_each_check_keeps_its_own_judgment_when_the_unit_is_printed_once(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS, tide_guide_with_notes=GUIDE)
    run, (share,) = started(root)
    table = (root / share["share"]).read_text(encoding="utf-8")
    assert "Unit in this file | Finished style | Ordinals and counts" in table
    assert len(share["judgments"]) == 10
    pieces = (root / share["share"]).with_suffix(".pieces")
    evidence = "\n".join((pieces / str(i)).read_text(encoding="utf-8") for i in range(1, share["pieces"] + 1))
    for row in ("Spring Tides", "Neap Tides", "Notes", "Checks"):
        assert evidence.count(": ## " + row + "\n") == 1
        ids = [j for j, (key, _) in share["judgments"].items() if run.data["judgments"][key][1] == GUIDE + " § " + row]
        assert len(ids) == 2 and "`%s` | %s" % (row, " | ".join(ids)) in table
        assert ", ".join(ids) + ":" in table


@pytest.mark.reads(*READS)
@pytest.mark.parametrize("variant", ["repeat", "scope", "snapshot", "damaged"])
def test_a_retry_uses_only_finished_comparisons_on_the_same_evidence(work, fixtures, monkeypatch, variant):
    import search
    from types import SimpleNamespace
    root = tides(work, fixtures)
    engine = SimpleNamespace(snapshot_code=lambda: "first", close=lambda: None)
    calls = []

    def rank(query, **options):
        calls.append(query)
        if len(calls) == 2:
            raise OSError("worker stopped")
        return SimpleNamespace(places=[SimpleNamespace(path=STYLE, lineage="Tide Style", first=3, last=3)])

    engine.meaning = rank
    monkeypatch.setattr(search, "search_of", lambda p: engine)

    def discover(scope):
        texts = audit_run.Texts(root)
        texts.comparison_scope = scope
        return audit_run.same_saying(root, texts, {GUIDE + ":3-3", GUIDE + ":7-7"})

    with pytest.raises(OSError, match="worker stopped"):
        discover(["documentation"])
    expected = {(NEAP, RULE), (SPRING, RULE)}
    assert discover(["documentation"]) == expected and len(calls) == 3
    scope = ["documentation"]
    if variant == "scope":
        scope.append("skills")
    elif variant == "snapshot":
        engine.snapshot_code = lambda: "second"
    elif variant == "damaged":
        db = root / audit_run.designs.SCRATCH_SPACE / "audit-specs" / "rule-comparisons.sqlite"
        db.write_bytes(b"incomplete checkpoint")
    assert discover(scope) == expected and len(calls) == (3 if variant == "repeat" else 5)


@pytest.mark.reads(*READS)
@pytest.mark.parametrize("match", [STYLE, GUIDE])
@pytest.mark.parametrize("already_listed", [False, True])
def test_a_rule_pair_follows_a_hit_on_either_end_once(work, fixtures, monkeypatch, match, already_listed):
    import search
    from types import SimpleNamespace
    root = tides(work, fixtures)
    run = audit_run.Run(root, root / REPORT)
    seed = [audit_run.RULE_LIVES, NEAP, None]
    key = audit_run.key_of(*seed)
    pair = [audit_run.RULE_LIVES, RULE, SPRING]
    name = audit_run.key_of(*pair)
    run.data = dict(scope=["documentation"], judgments={key: seed}, initial=[key], comparisons={})
    run.tests = ({}, set())
    line = [audit_run.RULE_LIVES, [dict(kind="terms", query="tide")]]
    monkeypatch.setattr(run, "good", lambda k: k == key)
    monkeypatch.setattr(run, "answers", lambda fp: [dict(further=[line])])
    calls = []

    def discover(*args, **kwargs):
        calls.append(match)
        return {name: pair}, None, None, None

    def terms(*args, **kwargs):
        return SimpleNamespace(places=[SimpleNamespace(path=match, first=3, last=3)], completeness="complete")

    monkeypatch.setattr(search, "search_of", lambda p: SimpleNamespace(terms=terms, close=lambda: None))
    monkeypatch.setattr(audit_run, "judgments", discover)
    if already_listed:
        run.data["judgments"][name] = pair
        run.data["initial"].append(name)
        run.data["selection"] = dict(kind="deep", all=True)
    run.owe_further()
    run.owe_further()
    assert calls == ([] if already_listed else [match])
    assert set(run.data["judgments"]) == {name, key}


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_join_reuses_only_the_file_checks_of_a_matching_prepass(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    checks = audit_run.spec_checks
    calls = []
    original = checks.check

    def check(*args, **kwargs):
        calls.append("files")
        return original(*args, **kwargs)

    def ignore(tree):
        calls.append("ignore")
        return []

    monkeypatch.setattr(checks, "check", check)
    monkeypatch.setattr(checks, "ignore_rules", ignore)
    audit_run.prepass(root, [])
    run = ended(root, fixtures)
    assert calls == ["files", "ignore", "ignore"]
    assert len(run.data["answered"]) == 3 and not run.data["unanswered"]
    audit_run.prepass(root, [])
    assert calls[-2:] == ["files", "ignore"]


@pytest.mark.reads(*READS)
@pytest.mark.parametrize("change", [
    "missing", pytest.param("damaged", marks=pytest.mark.reads("audit-run.md", "damaged-receipt")), "altered", "checker",
    pytest.param("inputs", marks=pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")),
    pytest.param("tracked", marks=pytest.mark.reads("audit-whole-project.md", "project-ignore-file")),
])
def test_a_stale_prepass_runs_the_current_checks(work, fixtures, monkeypatch, change):
    root = tides(work, fixtures)
    import json
    calls = []

    def check(tree, warned, **options):
        calls.append(options)
        warned.append(("notice", GUIDE, 3, "one warning"))
        return [("check", GUIDE, 7, "one finding")]

    monkeypatch.setattr(audit_run.spec_checks, "check", check)
    monkeypatch.setattr(audit_run.spec_checks, "ignore_rules", lambda tree: [])
    path = audit_run.prepass_path(root)
    if change == "tracked":
        project(work, fixtures, {"project-ignore-file": ".gitignore"})
        committed(root)
        extra = root / "docs" / "extra guide.md"
        extra.write_text(fixtures["tide-guide"], encoding="utf-8")
    if change != "missing":
        audit_run.prepass(root, [])
        warned = []
        assert audit_run.report_checks(root, warned) == [("check", GUIDE, 7, "one finding")]
        assert warned == [("notice", GUIDE, 3, "one warning")] and calls == [{"check_ignore": False}]
    if change == "damaged":
        path.write_text(fixtures["damaged-receipt"], encoding="utf-8")
    elif change == "altered":
        record = json.loads(path.read_text(encoding="utf-8"))
        record["findings"] = []
        audit_run.save(path, record)
    elif change == "inputs":
        (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8")
    elif change == "checker":
        monkeypatch.setattr(audit_run, "checker_reading", lambda: "updated")
    elif change == "tracked":
        subprocess.run(["git", "add", "--", "docs/extra guide.md"], cwd=root, check=True, **spec_text.NO_WINDOW)
    calls.clear()
    warned = []
    assert audit_run.report_checks(root, warned) == [("check", GUIDE, 7, "one finding")]
    assert warned == [("notice", GUIDE, 3, "one warning")] and calls == [{}]


@pytest.mark.reads(*READS)
def test_prepass_storage_is_optional(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    from pathlib import Path

    def denied(*args):
        raise PermissionError("busy")

    with monkeypatch.context() as patch:
        patch.setattr(audit_run.designs, "save_attempt", denied)
        assert audit_run.prepass(root, [])
    assert not audit_run.prepass_path(root).exists()


@pytest.mark.reads(*READS)
def test_a_required_input_must_be_read_even_with_a_saved_prepass(work, fixtures, monkeypatch):
    from pathlib import Path
    root = tides(work, fixtures)

    def denied():
        raise PermissionError("busy")

    audit_run.prepass(root, [])
    original = Path.read_bytes
    monkeypatch.setattr(Path, "read_bytes", lambda p: denied() if p == root / GUIDE else original(p))
    with pytest.raises(PermissionError, match="busy"):
        audit_run.report_checks(root, [])


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reports
@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check", "bread-script-annotated-in-form",
                   "bread-script-citing-a-loaf-shaped-check")
def test_prepass_checks_repeated_annotations_once_and_reports_each_bad_location(fixtures, monkeypatch):
    checks = audit_run.spec_checks
    scripts = [".ai/skills/bake-bread/scripts/" + name for name in ("a.py", "b.py")]
    files = {"specs/methodology/skills/registered-skills.md": fixtures["registry-of-one-skill"],
             "specs/methodology/loaves.md": fixtures["loaves-spec-of-a-script-check"]}
    original, calls = checks.record_citation, []

    def validate(*args):
        calls.append(args[0])
        return original(*args)

    monkeypatch.setattr(checks, "record_citation", validate)
    files.update(dict.fromkeys(scripts, fixtures["bread-script-annotated-in-form"]))
    for attempt in (1, 2):
        assert checks.canon_spec_findings(checks.Scope(files)) == []
        assert len(calls) == attempt
    files.update(dict.fromkeys(scripts, fixtures["bread-script-citing-a-loaf-shaped-check"]))
    found = checks.canon_spec_findings(checks.Scope(files))
    assert [(path, line) for _, path, line, _ in found] == [(path, 1) for path in scripts]
    assert all("matches 0 records" in message for _, _, _, message in found)


@pytest.mark.reads(*READS)
def test_prepass_reads_each_construct_once_and_resets_between_passes(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    constructs = audit_run.spec_checks.constructs
    original, seen = constructs._read_declarations, set()

    def parse(body, sections, problems):
        key = body, tuple(sections.items())
        assert key not in seen
        seen.add(key)
        return original(body, sections, problems)

    monkeypatch.setattr(constructs, "_read_declarations", parse)
    first = audit_run.prepass(root, [])
    assert seen
    prior = seen.copy()
    seen.clear()
    assert audit_run.prepass(root, []) == first
    assert seen == prior


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-candidate-satisfied")
def test_refuse_candidate_satisfied(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-candidate-satisfied"])
    run.join()
    assert any("line 1" in problem and "names no accepted finding" in problem for problem in run.data["refused"])
    assert not any(GUIDE in k for k, _ in share["kept"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads("audit-run.md", "tide-reading-checks", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-candidate-null")
def test_refuse_candidate_null(work, fixtures):
    root = tides(work, fixtures, tide_reading_checks=CHECKS)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-candidate-null"])
    run.join()
    assert any("line 1" in problem and "declines one with no reason" in problem for problem in run.data["refused"])
    assert not any(GUIDE in k for k, _ in share["kept"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-null")
def test_refuse_finding_null(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-null"])
    run.join()
    assert any("line 1" in problem and "a basis" in problem for problem in run.data["refused"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-numeric-query")
def test_refuse_numeric_query(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-numeric-query"])
    run.join()
    assert any("line 1" in problem and "a text query" in problem for problem in run.data["refused"])
    assert share["judgments"]["J2"][0] in run.data["unanswered"]


STATION = ".ai/skills/lib/station.py"


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *CLOCK_CHANGE, "tide-clock-change-rule", "tide-clock-delegates", "tide-station-reading")
def test_a_predecessor_extracted_to_a_new_module_survives_reopening(work, fixtures):
    root = project(work, fixtures, dict(CLOCK_CHANGE, **{"tide-clock-change-rule": audit_run.READING_UNITS}))
    base = committed(root)
    project(work, fixtures, {"tide-clock-delegates": CLOCK_CODE, "tide-station-reading": STATION})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    moved = STATION + "::reading"
    assert audit_run.key_of("Skill form", moved, audit_run.REPLACED + base) in keys(shares)
    reopened = audit_run.Run(root, root / REPORT)
    for texts in (run.texts, reopened.texts):
        path, lines = texts.earlier_lines(base, moved, "alone")
        assert path == CLOCK_CODE and list(lines.values()) == fixtures["tide-clock-before"].splitlines()[1:3]
        assert texts.earlier(base, STATION + "::noon", "alone") == ""


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS, "tide-keys-before", "tide-keys-after", "tide-keys-imported")
def test_an_unchanged_decorator_losing_imported_keys_reaches_the_prior_fixtures(work, fixtures):
    helper = "tests/spec-of-record/scripts/harbor/tides.py"
    root = project(work, fixtures, dict(CLOCK, **{"tide-keys-before": helper, "tide-keys-imported": TESTS}))
    base = committed(root)
    project(work, fixtures, {"tide-keys-after": helper})
    assert (LOW, "") in fixture_judgments(root, base, set())


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-station-forecast", "tide-forecast-caller")
def test_a_bridge_export_links_the_surviving_caller_to_the_changed_definition(work, fixtures):
    root = project(work, fixtures, dict(CLOCK_CHANGE, **{"tide-station-forecast": STATION, "tide-forecast-caller": CLOCK_USERS}))
    base = committed(root)
    project(work, fixtures, {"tide-clock-after": CLOCK_CODE})
    texts = audit_run.Texts(root)
    audit_run.judgments(root, texts, ["skills"], base)
    assert texts.callers[CLOCK_USERS + "::read_tide"] == [CLOCK_CODE + "::tide"]


def keep_satisfied(run, key):
    import time
    run.hold(run.fp(key), [dict(judgment=key, result="satisfied", basis="", support=[], at=time.time_ns())])
    audit_run.save(run.store_file, run.store)
    assert audit_run.Run(run.root, run.report).good(key)

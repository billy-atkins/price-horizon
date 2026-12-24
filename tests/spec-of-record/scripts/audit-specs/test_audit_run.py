"""The audit of the specs run by readers, over a small tide guide on disk: the judgments a run lists, the shares it
packs them into, the answers it takes in and keeps, and what an ended run leaves unanswered."""
import subprocess
import sys

import pytest

from audit_set import ENTRY, audit_run, project, spec_text

REPORT = ".ai/tmp/audit-specs/tides.md"
CHECKS, METHOD = "specs/methodology/semantic-check-methods/specification-reading-checks.md", "specs/methodology/semantic-check-methods/finished-style.md"
LIMITS, STYLE, GUIDE = "specs/methodology/design-workflow/audit-assignment.md", "docs/style.md", "docs/tides.md"
TIDES = {"tide-reading-checks-style-alone": CHECKS, "tide-style-method": METHOD, "tide-limits": LIMITS,
         "tide-style": STYLE, "tide-guide": GUIDE}
READS = ("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style", "tide-guide")
SMALL = ("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits-of-a-small-share", "tide-style", "tide-guide")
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


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_full_run_lists_each_unit_once(work, fixtures):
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


@pytest.mark.action("--join-answers")
@pytest.mark.passes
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


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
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
@pytest.mark.action("--join-answers")
@pytest.mark.reports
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
@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-outside-their-form", "tide-answers-satisfied-over-the-guide")
def test_a_report_counts_the_answers_refused(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-outside-their-form"])
    (after,) = run.join()
    answer(root, after, fixtures[OVER_GUIDE])
    assert run.join() == []
    assert "- Answers the script's check refused: 6" in (root / REPORT).read_text(encoding="utf-8")


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--join-answers")
@pytest.mark.passes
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
@pytest.mark.action("--join-answers")
@pytest.mark.reports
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


@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_a_run_is_reported_as_not_ended_until_its_answers_are_joined(work, fixtures):
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    assert audit_run.unended(root / REPORT) == ["the audit's run has not ended: " + (root / REPORT).as_posix()]
    answer(root, share)
    assert run.join() == [] and audit_run.unended(root / REPORT) == []


@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
def test_a_judgment_a_run_left_unanswered_is_owed_until_the_user_accepts_the_runs_report(work, fixtures):
    root, base = neaps_changed(work, fixtures)
    assert owed_at_the_commit(root, base) == GAP  # the list is the change's, made with no run
    run, (share,) = started(root, base)
    answer(root, share)
    assert run.join() == [] and run.data["ended"]
    assert owed_at_the_commit(root, base) == GAP and owed_at_the_commit(root, base, REPORT) == []


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_a_change_is_accounted_for_by_the_answers_a_full_audit_was_given(work, fixtures):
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


@pytest.mark.action("--join-answers")
@pytest.mark.passes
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


@pytest.mark.action("--join-answers")
@pytest.mark.reports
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


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-product-index", "tide-product-harbor")
def test_a_unit_read_with_another_place_is_listed_as_a_pair_with_that_place(work, fixtures):
    root = project(work, fixtures, {
        "tide-reading-checks-of-pairs": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE, "tide-guide": GUIDE,
        "tide-notes-citing": "docs/notes.md", "tide-follow-ups": ".ai/follow-ups.md",
        "tide-product-index": "specs/index.md", "tide-product-harbor": "specs/harbor.md"})
    run, (share,) = audit_run.start(root, REPORT, spec_text.run_sub_scopes())
    summary, cited, parts = sorted(run.data["judgments"].values())
    # a file is read with its row of its directory's index, and a cited section with the passage citing it
    assert summary == ["Directory summary currency", "specs/harbor.md", "specs/index.md row `harbor.md`"]
    assert cited == ["Whether the home holds the fact", RULE, "docs/notes.md:3"]
    # a file cited whole is read by the lines of its parts the search finds for the citing passage
    assert parts[1].startswith(GUIDE + ":") and parts[2] == "docs/notes.md:3"
    assert run.texts.place(parts[1])[1] <= run.texts.place(GUIDE)[1]
    # no pair is listed for the cell of a table's Enforces column, nor for a working file a passage names
    assert "- %s | Whether the home holds the fact | unit: `%s` | read with: `docs/notes.md:3`" % (
        named(share, RULE + " -> docs/notes.md:3"), RULE) in (root / share["share"]).read_text(encoding="utf-8")


PAIRS = {"tide-reading-checks-of-pairs": CHECKS, "tide-limits": LIMITS, "tide-style": STYLE}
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
def test_a_full_run_reads_a_file_with_its_directorys_overview_and_its_row_of_the_index(work, fixtures):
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
    run, _ = audit_run.start(root, REPORT, ["documentation"])
    (check, unit, place), = run.data["judgments"].values()
    assert check == HOME and place == "docs/notes.md:3"
    # the unit is lines of the almanac: those of its section on the fog signal, which the passage restates, are among
    # them, and those of at least one of its five sections are not
    path, lines = run.texts.place(unit)
    fog = run.texts.units_of(ALMANAC)[ALMANAC + " § Fog Signal"][1]
    assert path == ALMANAC and fog <= lines < run.texts.place(ALMANAC)[1]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search", "tide-answers-further-all")
def test_the_judgments_a_further_line_names_are_listed_and_owed(work, fixtures):
    root, base = neaps_changed(work, fixtures)
    run, (share,) = started(root, base)
    assert list(run.data["judgments"]) == [KEY + NEAP]
    # a search a reader names lists the places it finds, here the one section naming the flooded slipway
    answer(root, share, fixtures["tide-answers-further-search"])
    (second,) = run.join()
    assert keys([second]) == [KEY + SPRING] and second["pass"] == 2 and run.data["refused"] == []
    # `all` lists every place the check governs, here adding the rule of style, the one place not yet listed
    answer(root, second, fixtures["tide-answers-further-all"])
    (third,) = run.join()
    assert keys([third]) == [KEY + RULE] and sorted(run.data["judgments"]) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))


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
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")
def test_a_run_started_afresh_lists_nothing_a_kept_further_line_names(work, fixtures):
    root, base = further_named(work, fixtures)
    again, _ = audit_run.start(root, ".ai/tmp/audit-specs/again.md", ["documentation"], base, afresh=True)
    assert list(again.data["judgments"]) == [KEY + NEAP]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "tide-guide-neaps-changed")
@pytest.mark.parametrize("answers, refusal", [
    pytest.param("tide-answers-further-search-with-no-query", "a further line holds a search with no Kind or no Query", marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search-with-no-query"), id="further-search-with-no-query"),
    pytest.param("tide-answers-further-search-of-the-working-files", "a search of another Target than current-operative-files", marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search-of-the-working-files"), id="further-search-of-the-working-files"),
    pytest.param("tide-answers-further-for-a-check-outside-the-share", "a further line names no check of the share", marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-for-a-check-outside-the-share"), id="further-for-a-check-outside-the-share"),
    pytest.param("tide-answers-satisfied-over-a-check-outside-the-share", "", marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-a-check-outside-the-share"), id="satisfied-over-a-check-outside-the-share"),
    pytest.param("tide-answers-satisfied-over-the-rule", "", marks=pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied-over-the-rule"), id="satisfied-over-the-rule"),
])
def test_a_line_naming_what_its_share_does_not_hold_is_refused_and_lists_nothing(work, fixtures, answers, refusal):
    root = tides(work, fixtures)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, (share,) = started(root, base)
    answer(root, share, fixtures[answers])
    assert run.join() == [] and len(run.data["refused"]) == 1 and refusal in run.data["refused"][0]
    assert list(run.data["judgments"]) == [KEY + NEAP] == list(run.data["unanswered"])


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


CITED, PASSAGE = "docs/style.md § Tide Style", "docs/notes.md:3"
NOTES = dict(PAIRS, **{"tide-guide": GUIDE, "tide-notes-citing": "docs/notes.md", "tide-follow-ups": ".ai/follow-ups.md"})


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


@pytest.mark.action("--join-answers")
@pytest.mark.passes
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


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparisons_fingerprint_holds_the_earlier_text_and_no_name_of_its_revision(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, _ = audit_run.start(root, REPORT, ["documentation"], base)
    comparison = "%s | %s -> its text at the revision %s, for the passages depending on it" % (HOME, CITED, base)
    renamed = audit_run.EARLIER + "HEAD, for the passages depending on it"
    assert audit_run.fingerprint(run.texts, run.held, HOME, CITED, renamed) == run.fp(comparison)

    class OtherEarlierText:
        def __getattr__(self, name):
            return getattr(run.texts, name)

        def earlier(self, base, unit):
            return "another text"
    assert audit_run.fingerprint(OtherEarlierText(), run.held, HOME, CITED, renamed) != run.fp(comparison)


@pytest.mark.action("--join-answers")
@pytest.mark.passes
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
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_check_reading_a_change_against_what_it_replaced_lists_that_reading_apart(work, fixtures):
    root = tides(work, fixtures, tide_style_method_reading_a_change=METHOD)
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, (share,) = started(root, base)
    replaced = KEY + NEAP + " -> the text its change replaced, at the revision " + base
    assert sorted(run.data["judgments"]) == sorted([KEY + NEAP, replaced])
    # each is read as the unit alone and holds a fingerprint of its own, so an answer to one never stands for the other
    assert run.fp(KEY + NEAP) != run.fp(replaced) and run.texts.place(NEAP, audit_run.role_of(run.data["judgments"][replaced][2])) == run.texts.place(NEAP, "alone")


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--join-answers")
@pytest.mark.passes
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

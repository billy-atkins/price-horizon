"""Reuse accepted readings and refuse stale results."""
import pytest
from audit_set import audit_run, entry_script, project
import design_documents
import shutil
from audit_set import (
    ALL, COPY, GUIDE, KEY, NEAP, OVER_GUIDE, OVER_RULE, READS, REPORT, RULE, SPRING, STYLE, answer, ended,
    keys, neaps_changed, ran, started, tides, with_a_copy,
)

GAP = ["no good answer as the files stand: " + KEY + NEAP]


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
    assert run.data["revision"] == design_documents.evidence_revision(root)
    kept = design_documents.kept_copy(root, run.data["revision"])
    assert (kept / GUIDE).read_bytes() == target.read_bytes()


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_preparation_retries_a_temporarily_busy_report_directory(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    directory = (root / REPORT).parent
    original = type(directory).mkdir
    blocked = [directory]

    def mkdir(path, *args, **kwargs):
        if path in blocked:
            blocked.remove(path)
            raise PermissionError("busy")
        return original(path, *args, **kwargs)

    monkeypatch.setattr(type(directory), "mkdir", mkdir)
    run, shares = started(root)
    assert not blocked and shares and run.data["complete inventory"]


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
    copy = shutil.copyfile

    def copy_input(source, target):
        if source == root / GUIDE:
            raise PermissionError(13, "cannot copy", str(source))
        return copy(source, target)

    monkeypatch.setattr(shutil, "copyfile", copy_input)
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


def findings(root, report=REPORT):
    return (root / report).read_text(encoding="utf-8").split("## Findings")[1].split("## ")[0]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_judgments_on_the_same_texts_are_asked_once(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    assert len(run.data["judgments"]) == 4 and keys([share]) == sorted(KEY + unit for unit in (RULE, SPRING, NEAP))
    line = next(line for line in (root / share["share"]).read_text(encoding="utf-8").split("\n") if line.startswith("- J1 "))
    assert "unit: `%s`" % RULE in line and "J1.1" in line and "J1.2 `%s`" % COPY in line


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-finding-and-observation")
def test_a_finding_on_shared_texts_is_reported_at_each_place(work, fixtures):
    root = with_a_copy(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    assert run.join() == [] and run.data["unanswered"] == {}
    told = findings(root)
    assert len([line for line in told.splitlines() if line.startswith("- ")]) == 2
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
            % (KEY + RULE)) in findings(root).splitlines()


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

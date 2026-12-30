"""Pack, answer and join an audit of the tide guide."""
import json
import pytest
from audit_set import audit_run, entry_script, project, spec_text
import audit_selection
import design_evidence
from audit_set import (
    ALL, CHECKS, GUIDE, KEY, LIMITS, METHOD, NEAP, OVER_GUIDE, READS, REPORT, RULE, SPRING, STYLE, answer,
    committed, ended, keys, started, tides,
)
SMALL = ("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits-of-a-small-share", "tide-style", "tide-guide")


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
    monkeypatch.setattr(audit_selection, "limits", lambda _: (sample["entry"] + 2 * sample["body"], 0, 0))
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
@pytest.mark.reads("audit-reader-answers.md", ALL, "tide-answers-search-as-pairs")
def test_a_search_given_as_pairs_leaves_its_check_unanswered(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures[ALL].rstrip() + "\n" + fixtures["tide-answers-search-as-pairs"])
    assert run.join() == []
    assert sorted(run.data["unanswered"]) == keys([share])
    assert any("each search must be an object" in reason for reason in run.data["refused"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers", "reader-answers-in-their-form")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-uppercase-exception")
def test_a_satisfied_line_with_an_uppercase_key_credits_no_judgment(work, fixtures):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-uppercase-exception"])
    assert run.join() == []
    assert sorted(run.data["unanswered"]) == keys([share])
    assert "refused line" in run.data["unanswered"][KEY + NEAP]["why"]
    assert any("keys must be lowercase" in reason for reason in run.data["refused"])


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
    rejected = share["judgments"]["J3"][0]
    assert "refused line 4" in run.data["unanswered"][rejected]["why"]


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
@pytest.mark.reads("design-script-settled.md", "audit-messages-quoting-fences")
def test_quoted_fences_do_not_move_findings_between_sections(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    run, (share,) = started(root)
    answer(root, share, fixtures["tide-answers-finding-and-observation"])
    messages = json.loads(fixtures["audit-messages-quoting-fences"])

    def diagnostics(root, warned):
        warned.append(messages["warning"])
        return [messages["finding"]]

    monkeypatch.setattr(run, "finding", lambda key: messages["basis"])
    monkeypatch.setattr(audit_selection, "report_checks", diagnostics)
    assert run.join() == []
    report = (root / REPORT).read_text(encoding="utf-8")
    assert "      ~~~python" in design_evidence.section(report, "Findings")
    assert "      ~~~\n" in design_evidence.section(report, "Script Checks")
    assert "observation-1" in design_evidence.section(report, "Review Observations")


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
    items = report.split("## Findings")[1].split("## ")[0].strip().splitlines()
    assert items == ["- **%s.** The rule names no time zone." % (KEY + RULE)]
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


@pytest.mark.reads("audit-skill-registry.md", "short-script-threshold")
def test_line_threshold_comes_from_the_named_report(fixtures, monkeypatch):
    entry = entry_script()
    monkeypatch.setattr(entry, "canon_texts", lambda: {entry.AUTHORING_HOME: fixtures["short-script-threshold"]})
    assert entry.script_line_threshold() == 42


@pytest.mark.action("--check-scope")
@pytest.mark.reads("audit-skill-registry.md", "missing-script-threshold")
def test_scope_check_reports_a_missing_line_threshold_before_scanning(work, fixtures, monkeypatch, capsys):
    entry = entry_script()
    monkeypatch.setattr(entry, "canon_texts", lambda: {entry.AUTHORING_HOME: fixtures["missing-script-threshold"]})
    monkeypatch.setattr(entry.audit_run, "prepass", lambda *_: pytest.fail("scope scan started without its threshold"))
    assert entry.check_scope(None, work, lambda path: True, None) == 2
    assert "Long scripts" in capsys.readouterr().err


BAKERY_REGISTRY = pytest.mark.reads("audit-skill-registry.md", "registry-of-two-skills", "two-line-icing-script",
                                    "three-line-bread-script", "four-line-oven-helper")
BAKERY_THRESHOLD = 2


@pytest.fixture
def bakery_scripts(work, fixtures, monkeypatch):
    root = project(work, fixtures, {"registry-of-two-skills": spec_text.REGISTRY})
    entry = entry_script()
    shared = ".ai/skills/lib/spec-of-record/bakery/oven.py"
    script = ".ai/skills/bake-bread/scripts/bake.py"
    other = ".ai/skills/ice-cakes/scripts/ice.py"
    host = ".ai/skills/lib/bakery/oven.py"
    monkeypatch.setattr(entry, "script_line_threshold", lambda: BAKERY_THRESHOLD)
    for path, key in [(shared, "four-line-oven-helper"), (script, "three-line-bread-script"),
                      (other, "two-line-icing-script"), (host, "four-line-oven-helper"),
                      (".ai/skills/unregistered/scripts/bake.py", "three-line-bread-script")]:
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        # CRLF between lines and no final newline.
        file.write_bytes(b"\r\n".join(fixtures[key].encode().splitlines()))
    # Leave a warning in the reading to show counts stay separate from it.
    def prepass(root, warnings):
        warnings.append(("rule", script, 2, "warning held by the specs"))
        return []
    monkeypatch.setattr(entry.audit_run, "prepass", prepass)
    monkeypatch.setattr(entry.audit_run, "view_findings", lambda root: [])
    return entry, root, script, shared


@pytest.mark.action("--check-scope")
@BAKERY_REGISTRY
def test_large_scripts_are_listed_once_without_affecting_the_audit(bakery_scripts, capsys):
    entry, root, script, shared = bakery_scripts
    assert entry.check_scope(None, root, lambda path: True, None) == 0
    output = capsys.readouterr().out
    assert "0 findings" in output and "Warnings, 1 rule" in output
    assert output.partition(f"Scripts over {BAKERY_THRESHOLD} lines (for information only)\n")[2].splitlines() == [
        f"  {script}  3 lines", f"  {shared}  4 lines"]


@BAKERY_REGISTRY
def test_only_the_selected_large_script_is_returned(bakery_scripts):
    entry, root, _, shared = bakery_scripts
    assert list(entry.oversized_scripts(root, lambda path: path == shared, BAKERY_THRESHOLD)) == [(shared, 4)]


@pytest.mark.action("--check-scope")
@BAKERY_REGISTRY
def test_no_script_list_is_printed_for_an_empty_selection(bakery_scripts, capsys):
    entry, root, _, _ = bakery_scripts
    assert entry.check_scope(None, root, lambda path: False, None) == 0
    assert "Scripts over" not in capsys.readouterr().out

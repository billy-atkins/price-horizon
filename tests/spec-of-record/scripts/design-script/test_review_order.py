"""What an applied self-review reads and when the work goes on: --prepare-assignment owes a reading the units changed
since the last reading read them; --stamp-settled-report keeps each unit's digest as it was read and holds the evidence
to those units; and --check-self-review lets a post-apply review start, the first round or a further one, only while a
self-review after the last apply entry still stands over the applied work as it stands. Most projects are
a ferry design applied to the guide, with the guide's set of tests, committed, then the guide changed and the
self-review's report given; a further round's is a design whose log holds a post-apply round and a pass."""
import pytest

from design_script_set import DESIGN, TEST_SET_READS, NAME, REPORTS, acted, applied_evidence, committed, design_documents as dd, held, make_test_set, project

APPLIED_READS = list(TEST_SET_READS) + [pytest.mark.reads("design-script-ferry.md", "island-guide"),
                                        pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry"),
                                        pytest.mark.reads("design-script-test-sets.md", "guide-set-tests"),
                                        pytest.mark.reads("design-script-designs.md", "ferry-design-applying"),
                                        pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review"),
                                        pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")]
ROUND = "ferry-design-applying-after-a-post-apply-round-and-a-pass"
SELF_REVIEW = [DESIGN, "self-review", "Model=a model", "Effort=as the agent allows"]
SELF, PASS = REPORTS + "/self-review/1.md", REPORTS + "/self-review/2.md"


def reading_the_applied_work(test):
    """The fixtures a test of the ferry design applied to the guide reads."""
    for mark in reversed(APPLIED_READS):
        test = mark(test)
    return test


def applied(work, fixtures):
    """-> the root of a project holding the guide's set of tests, the guide and the design, committed; then the
    guide giving the first ferry and the self-review's report given."""
    root = committed(make_test_set(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN}, tests="guide-set-tests"))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "ferry-guide-review": SELF})
    applied_evidence(root, SELF, fixtures["ferry-guide-assignment"])
    return root


def self_reviewed(work, fixtures, monkeypatch):
    """-> the root of the project once its self-review over the applied work is stamped and its entry appended."""
    root = applied(work, fixtures)
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    return root


def after_a_round(work, fixtures, monkeypatch, stale):
    """-> the root of a project whose design's log holds a post-apply round and a pass after the first self-review,
    each self-review's report standing, the stamp of each report whose path stale holds no longer current."""
    root = project(work, fixtures, {"island-guide": "docs/guide.md", ROUND: DESIGN, "ferry-self-review-report": SELF})
    (root / PASS).write_bytes((root / SELF).read_bytes())
    monkeypatch.setattr(dd, "stamp_problems", lambda root_, text, kind, entries, path, judgments=None:
                        [("rule", "stale")] if path.as_posix().endswith(tuple(stale)) else [])
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@reading_the_applied_work
def test_review_starts_after_a_self_review_current_with_the_applied_work(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    before = (root / DESIGN).read_bytes()
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@reading_the_applied_work
def test_review_start_is_refused_before_the_self_review(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures)
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    out = capsys.readouterr().out
    assert "its log holds no self-review entry after its last apply entry" in out and dd.ORDER_RULE in out
    assert (root / DESIGN).read_bytes() == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@reading_the_applied_work
def test_review_start_is_refused_where_the_work_changed_after_its_self_review(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    project(work, fixtures, {"island-guide": "docs/guide.md"})
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "the applied work holds changes no reading has read since its last self-review, self-review-" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", ROUND)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_further_round_starts_after_the_pass_proving_its_fixes(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, monkeypatch, stale=[SELF])
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", ROUND)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_further_round_is_refused_where_the_work_changed_after_its_pass(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, monkeypatch, stale=[PASS])
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "the applied work holds changes no reading has read since its last self-review, self-review-2" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@reading_the_applied_work
def test_the_commit_is_offered_once_the_last_stamp_holds_the_work(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out


def owing_its_units(work, fixtures, monkeypatch):
    """-> the root of the applied project once the self-review's assignment is prepared from the units it touched."""
    root = applied(work, fixtures)
    (root / SELF).with_suffix(".assignment.json").unlink()
    assert acted(monkeypatch, root, dd.prepare_assignment, [SELF]) == 0
    return root


GUIDE = "docs/guide.md"
SOUTH_QUAY = "guide-giving-the-first-ferry-from-the-south-quay"
KEEPER_AT_DAWN = "guide-giving-the-first-ferry-from-the-south-quay-its-keeper-at-dawn"
READS_SOUTH_QUAY = pytest.mark.reads("design-script-pages-changed.md", SOUTH_QUAY)


def guide_unit(root, title):
    """-> the unit of the guide whose section the title ends."""
    return next(unit for unit in dd.units_of(root, GUIDE) if unit.endswith(" § " + title))


def guide_becomes(work, fixtures, name):
    """Place the guide the fixture of that name holds."""
    project(work, fixtures, {name: GUIDE})


def now(root):
    """-> {unit: digest} of the guide as it stands."""
    return {unit: digest for unit, (digest, _) in dd.units_of(root, GUIDE).items()}


def with_inventory(text, manifest):
    """-> the report's text with its Check Inventory holding the manifest given."""
    import json
    start = text.index("~~~json\n", text.index("## Check Inventory")) + len("~~~json\n")
    return text[:start] + json.dumps(manifest, ensure_ascii=False) + text[text.index("\n~~~", start):]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@reading_the_applied_work
def test_evidence_answering_its_assignments_units_is_held_complete(fixtures, work, monkeypatch):
    import json
    root = owing_its_units(work, fixtures, monkeypatch)
    manifest = json.loads((root / SELF).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    # the report's inventory holds the assignment the script prepared, a revision no fixture can know beforehand
    text = with_inventory((root / SELF).read_text(encoding="utf8"), manifest)
    (root / SELF).write_text(text, encoding="utf8")
    assert manifest["revision"]
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@reading_the_applied_work
def test_evidence_leaving_out_a_unit_its_assignment_owes_is_reported(fixtures, work, monkeypatch, capsys):
    import json
    root = owing_its_units(work, fixtures, monkeypatch)
    manifest = json.loads((root / SELF).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    reading, units = next((key, units) for key, units in sorted(manifest["judgments"].items()) if units)
    # the report's inventory drops a unit the change owes that reading
    shown = dict(manifest, judgments=dict(manifest["judgments"], **{reading: units[1:]}))
    text = with_inventory((root / SELF).read_text(encoding="utf8"), shown)
    (root / SELF).write_text(text, encoding="utf8")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 1
    assert "%s: inventory missing %s" % (reading, units[0]) in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@reading_the_applied_work
@pytest.mark.parametrize("pass_after_review", [False, True])
def test_unexamined_assigned_unit_stops_testing(fixtures, work, monkeypatch, capsys, pass_after_review):
    import json
    root = owing_its_units(work, fixtures, monkeypatch)
    path = root / SELF
    manifest = json.loads(path.with_suffix(".assignment.json").read_text(encoding="utf8"))
    name, units = next((k, v) for k, v in manifest["judgments"].items() if v)
    text = with_inventory(path.read_text(encoding="utf8"), manifest)
    path.write_text(text.replace('**Examined:** ["docs/guide.md"]', '**Examined:** []'), encoding="utf8")
    monkeypatch.setattr(dd, "tests_run", lambda *args, **kwargs: pytest.fail("ran tests before evidence passed"))
    if pass_after_review:
        monkeypatch.setattr(dd, "is_pass", lambda entries: True)
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 1
    assert f"{name}: Examined missing {units[0]}" in capsys.readouterr().out
    assert dd.report_stamp(path.read_text(encoding="utf8")) is None


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@reading_the_applied_work
def test_the_stamp_keeps_each_units_digest(fixtures, work, monkeypatch):
    root = self_reviewed(work, fixtures, monkeypatch)
    kept = dd.stamped_units_of((root / SELF).read_text(encoding="utf-8"))
    assert kept and kept == now(root)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_the_stamp_keeps_what_the_reading_read_so_its_own_fix_is_unread(fixtures, work, monkeypatch):
    root = owing_its_units(work, fixtures, monkeypatch)
    ferry = guide_unit(root, "The Ferry")
    read = now(root)
    guide_becomes(work, fixtures, SOUTH_QUAY)
    text = (root / DESIGN).read_text(encoding="utf-8")
    kept = dd.stamped_digests(root, root / DESIGN, text, dd.log_entries(text), root / SELF)
    assert kept[ferry] == read[ferry] != now(root)[ferry]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report")
@pytest.mark.passes
@reading_the_applied_work
@READS_SOUTH_QUAY
@pytest.mark.reads("design-script-pages-changed.md", KEEPER_AT_DAWN)
def test_a_unit_edited_during_a_pass_keeps_its_earlier_digest(fixtures, work, monkeypatch):
    root = self_reviewed(work, fixtures, monkeypatch)
    ferry, lighthouse = guide_unit(root, "The Ferry"), guide_unit(root, "The Lighthouse")
    before = now(root)
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert acted(monkeypatch, root, dd.prepare_assignment, [PASS]) == 0
    guide_becomes(work, fixtures, KEEPER_AT_DAWN)
    text = (root / DESIGN).read_text(encoding="utf-8")
    kept = dd.stamped_digests(root, root / DESIGN, text, dd.log_entries(text), root / PASS)
    assert kept[ferry] == now(root)[ferry] != before[ferry]
    assert kept[lighthouse] == before[lighthouse] != now(root)[lighthouse]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_a_unit_changed_since_it_was_read_is_named_under_both_gates_rules(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    ferry, lighthouse = guide_unit(root, "The Ferry"), guide_unit(root, "The Lighthouse")
    guide_becomes(work, fixtures, SOUTH_QUAY)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    out = capsys.readouterr().out
    assert "changed since it was read: " + ferry in out and lighthouse not in out
    assert dd.ORDER_RULE in out and dd.COMMIT_RULE in out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_fixes_accepted_as_good_enough_stand_until_the_work_moves_on(fixtures, work, monkeypatch):
    root = self_reviewed(work, fixtures, monkeypatch)
    ferry = guide_unit(root, "The Ferry")
    # the reading read the ferry before its own settling fixed it: its stamped report keeps the earlier digest
    read = dict(dd.stamped_units_of((root / SELF).read_text(encoding="utf-8")), **{ferry: "0" * 16})
    monkeypatch.setattr(dd, "stamped_units_of", lambda text: read)
    text = (root / DESIGN).read_text(encoding="utf-8")
    entries = dd.log_entries(text)
    accepted = entries + [("passes-choice", 1, {"Choice": "good enough"})]
    assert dd.changed_since_stamp(root, root / DESIGN, text, entries) == {ferry}
    assert dd.changed_since_stamp(root, root / DESIGN, text, accepted) == set()
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert ferry in dd.changed_since_stamp(root, root / DESIGN, text, accepted)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_a_pass_owes_each_unit_changed_since_it_was_read_and_no_other(fixtures, work, monkeypatch):
    import json
    root = self_reviewed(work, fixtures, monkeypatch)
    ferry = guide_unit(root, "The Ferry")
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert acted(monkeypatch, root, dd.prepare_assignment, [PASS]) == 0
    manifest = json.loads((root / PASS).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert manifest["revision"] == {ferry: now(root)[ferry]} and manifest["scope"] == [GUIDE]


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_a_pass_without_version_control_owes_each_unit_changed_since_it_was_read(fixtures, work, monkeypatch):
    import json
    import os
    import shutil
    import stat
    root = self_reviewed(work, fixtures, monkeypatch)
    shutil.rmtree(root / ".git", onerror=lambda func, path, _: (os.chmod(path, stat.S_IWRITE), func(path)))
    ferry = guide_unit(root, "The Ferry")
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert acted(monkeypatch, root, dd.prepare_assignment, [PASS]) == 0
    manifest = json.loads((root / PASS).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert set(manifest["revision"]) == {ferry}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
def test_a_self_review_owes_of_an_audits_readings_only_the_units_it_touched():
    audit = {"Scope membership": {"docs/guide.md", "docs/fares.md"},
             "Principles held": {"docs/guide.md", "docs/fares.md"},
             "Placement": {"docs/ -> docs/guide.md", "docs/ -> docs/tides.md"},
             "Skill form": {"docs/guide.md § The Ferry", "docs/guide.md § The Ferry § Times", "docs/guide.md § Piers",
                            "docs/guide.md § The Ferry [Stop: Point]", "docs/fares.md § Fare by Day [Day: weekday]"},
             "Whether the home holds the fact": {"docs/guide.md:4 -> docs/fares.md § Ferry Fares", "docs/map.md:2 -> docs/map.md § Piers"}}
    owed = {"docs/guide.md § The Ferry", "docs/guide.md § The Ferry [Stop: Harbour]", "docs/tides.md", "docs/fares.md § Fare by Day"}
    sized = dd.owed_obligations(audit, owed, {"docs/tides.md"}, {"docs/fares.md § Fare by Day"})
    assert sized["Scope membership"] == audit["Scope membership"]
    assert sized["Placement"] == {"docs/ -> docs/tides.md"}
    assert sized["Principles held"] == {"docs/guide.md § The Ferry", "docs/guide.md § The Ferry [Stop: Harbour]", "docs/fares.md § Fare by Day"}
    assert sized["Skill form"] == {"docs/guide.md § The Ferry", "docs/fares.md § Fare by Day [Day: weekday]"}
    assert sized["Whether the home holds the fact"] == {"docs/guide.md:4 -> docs/fares.md § Ferry Fares"}
    assert audit["Principles held"] == {"docs/guide.md", "docs/fares.md"}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
def test_a_comparing_reading_owes_the_pairs_its_touched_units_give():
    readings = {"Directory summary currency": {"docs/index.md -> docs/tides.md", "docs/index.md -> docs/guide.md",
                                               "docs/architecture.md -> docs/guide.md", "docs/architecture.md -> docs/map.md"},
                "Diagram currency": {"docs/charts.md:12", "docs/charts.md:12 -> docs/tides.md", "docs/charts.md:40"},
                "Counterpart currency": {"docs/product/ferry.md -> docs/technical/ferry.md",
                                         "docs/product/map.md -> docs/technical/map.md"}}
    spans = {"docs/index.md § Pages [Page: `tides.md`]": ({5}, "| `tides.md` | the tides of the island |"),
             "docs/architecture.md § Ferries": ({3, 4}, "The ferry stands in `docs/guide.md § The Ferry`."),
             "docs/charts.md § Crossing": ({10, 11, 12, 13}, "```mermaid\nflowchart LR\n```"),
             "docs/technical/ferry.md § Times": ({2}, "The ferry runs hourly.")}
    sized = dd.owed_obligations(readings, set(spans), spans=spans)
    assert sized["Directory summary currency"] == {"docs/index.md -> docs/tides.md", "docs/architecture.md -> docs/guide.md"}
    assert sized["Diagram currency"] == {"docs/charts.md:12", "docs/charts.md:12 -> docs/tides.md"}
    assert sized["Counterpart currency"] == {"docs/product/ferry.md -> docs/technical/ferry.md"}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
def test_a_self_review_owes_the_fixture_comparisons_of_the_units_it_touched():
    fixtures = "tests/spec-of-record/fixtures/ferry.md"
    comparisons = {fixtures + " [Fixture: harbour] -> scripts.guide.test_times::test_first_sailing[early]",
                   fixtures + " [Fixture: harbour] -> scripts.guide.test_times::test_last_sailing",
                   fixtures + " [Fixture: piers] -> scripts.guide.test_piers::test_each_pier",
                   fixtures + " [Fixture: tides] -> scripts.guide.test_tides::test_high_water"}
    owed = {"tests/spec-of-record/scripts/guide/test_times.py::test_first_sailing",
            fixtures + " § Fixtures [Fixture: piers]"}
    assert dd.owed_script_comparisons(comparisons, owed) == {
        fixtures + " [Fixture: harbour] -> scripts.guide.test_times::test_first_sailing[early]",
        fixtures + " [Fixture: piers] -> scripts.guide.test_piers::test_each_pier"}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
def test_a_self_review_after_the_first_of_an_apply_is_a_pass():
    assert not dd.is_pass([("apply", 1, {})])
    assert dd.is_pass([("apply", 1, {}), ("self-review", 1, {})])
    assert dd.is_pass([("apply", 1, {}), ("self-review", 1, {}), ("user-edit", 1, {})])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@reading_the_applied_work
def test_an_assignment_is_written_only_for_a_self_review_over_the_applied_work(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    other = REPORTS + "/adversarial-review/1.md"
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.prepare_assignment, [other]) == 1
    assert "takes a self-review's report" in capsys.readouterr().out
    assert not (root / other).with_suffix(".assignment.json").exists()


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_repeated_edits_require_distinct_authorizations(work, fixtures, monkeypatch, capsys):
    root = committed(project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN}))
    for event in (["drafting-finished"], ["apply-authorized"], ["apply"],
                  ["change-authorized", "Subject=apply-1", "Value=docs/guide.md"],
                  ["change-authorized", "Subject=apply-1", "Value=docs/guide.md"]):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *event]) == 0
    edit = [DESIGN, "direct-edit", "Places=docs/guide.md", "Subject=change-authorized-2"]
    assert acted(monkeypatch, root, dd.log_entry, edit) == 0
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.log_entry, edit) == 1
    assert "reused change-authorized" in capsys.readouterr().out
    assert (root / DESIGN).read_bytes() == before
    edit[-1] = "Subject=change-authorized-1"
    assert acted(monkeypatch, root, dd.log_entry, edit) == 0


LAUNCH = [DESIGN, "review-started", "Model=agent managed", "Effort=medium", "Subject=adversarial-review-1"]
RETURNED = REPORTS + "/adversarial-review/1.md"
STEP_DESIGN = "ferry-steps-awaiting-completion"


def reading_proposal_or_steps(test):
    for file, key in [("design-script-ferry.md", "island-guide"), ("design-script-pages.md", "notes-citing-nothing"),
                      ("audit-whole-project.md", "project-registry-of-one-skill"),
                      ("design-script-searched.md", "research-taken-up-searching-both-ways")]:
        test = pytest.mark.reads(file, key)(test)
    return test


def before_launch(work, fixtures, monkeypatch, steps=True):
    design = STEP_DESIGN if steps else "ferry-proposal-researched"
    review = "ferry-self-review-before-approval" if steps else "ferry-proposal-self-review"
    root = project(work, fixtures, {
        design: DESIGN, "island-guide": "docs/guide.md", "notes-citing-nothing": "docs/notes.md",
        "project-registry-of-one-skill": "specs/methodology/skills/registered-skills.md", review: SELF,
        "research-taken-up-searching-both-ways": REPORTS + "/handed-off-judgment/1.md"})
    if steps:
        project(work, fixtures, {"ferry-plan-pass": PLAN_PASS})
        record_plan_pass(root, monkeypatch)
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    if steps:
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    return root


def finish_round(work, fixtures, monkeypatch, root, report):
    project(work, fixtures, {report: RETURNED})
    assert acted(monkeypatch, root, dd.take_up_report, RETURNED) == 0
    settlement = fixtures["ferry-proposal-settled"]
    with (root / RETURNED).open("a", encoding="utf-8") as stream:
        stream.write("\n" + settlement[settlement.index("## Settlement"):])
    assert acted(monkeypatch, root, dd.stamp_settled_report, RETURNED) == 0
    assert acted(monkeypatch, root, dd.log_entry, [
        DESIGN, "adversarial-review", "Model=agent managed", "Effort=medium", "Led To=changing"]) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@reading_proposal_or_steps
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval", "ferry-plan-pass")
@pytest.mark.passes
def test_launch_records_settings_before_a_report_exists(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    fields = dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][2]
    assert dd.activity_data(fields) == {"subject": "adversarial-review-1",
                                        "value": ["self-review-1", dd.plan_digest(dd.read(root / DESIGN))]}
    path = root / DESIGN
    path.write_text(dd.read(path) + "\nA later edit.\n", encoding="utf8")
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert fields["Effort"] == "medium" and fields[dd.BASIS].startswith("steps:")
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@reading_proposal_or_steps
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval", "ferry-plan-pass")
@pytest.mark.passes
@pytest.mark.reads("design-script-handed-back.md", "goals-all-met")
@pytest.mark.reads("design-script-reports.md", "ferry-proposal-settled")
@pytest.mark.reads("design-script-self-reviewed.md", "second-self-review-holding-no-re-evaluation")
def test_steps_read_in_full_support_approval(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    finish_round(work, fixtures, monkeypatch, root, "goals-all-met")
    project(work, fixtures, {"second-self-review-holding-no-re-evaluation": PASS})
    assert acted(monkeypatch, root, dd.stamp_settled_report, PASS) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    assert acted(monkeypatch, root, dd.stamp_validation, DESIGN) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@reading_proposal_or_steps
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval", "ferry-plan-pass")
@pytest.mark.reports
@pytest.mark.reads("design-script-handed-back.md", "goals-structure")
def test_withdrawal_preserves_a_returning_step_review(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-invalidated", "Subject=changed grounds"]) == 0
    project(work, fixtures, {"goals-structure": RETURNED})
    assert acted(monkeypatch, root, dd.check_handed_back, RETURNED) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 1
    assert acted(monkeypatch, root, dd.stamp_validation, DESIGN) == 1


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@reading_proposal_or_steps
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval", "ferry-plan-pass")
@pytest.mark.reports
def test_stopped_launch_cannot_cover_a_retry(work, fixtures, monkeypatch, capsys):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "review-stopped", "Subject=review-started-1"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "review-stopped", "Subject=review-started-2"]) == 0
    report = root / RETURNED
    report.parent.mkdir(parents=True, exist_ok=True)
    report.touch()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "missing activity for review-started" in capsys.readouterr().out
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
def test_completed_drafting_needs_fresh_review_inputs(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {STEP_DESIGN: DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert "drafting completion missing" in capsys.readouterr().out
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert "self-review followed by successful validation" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@reading_proposal_or_steps
@pytest.mark.reads("design-script-log.md", "ferry-proposal-researched")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-proposal-self-review")
@pytest.mark.passes
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "ferry-proposal-settled")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
def test_joint_agreement_uses_the_completed_proposal_once(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch, steps=False)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    finish_round(work, fixtures, monkeypatch, root, "ferry-proposal-reading")
    project(work, fixtures, {"unchanged-proposal-second-review": PASS})
    assert acted(monkeypatch, root, dd.stamp_settled_report, PASS) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH[:-1] + ["Subject=adversarial-review-2"]) == 1


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@reading_proposal_or_steps
@pytest.mark.reads("design-script-log.md", "ferry-proposal-researched")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-proposal-self-review")
@pytest.mark.reports
def test_withdrawn_proposal_cannot_use_a_late_reading(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch, steps=False)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-invalidated", "Subject=changed grounds"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "review-stopped", "Subject=review-started-1"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 1


PLAN_PASS = REPORTS + "/design-refactor-refine/1.md"


def reading_plan(test):
    test = pytest.mark.reads("design-script-designs.md", "ferry-plan-before-reading")(test)
    test = pytest.mark.reads("design-script-ferry.md", "island-guide")(test)
    test = pytest.mark.reads("design-script-reports.md", "ferry-plan-pass")(test)
    return pytest.mark.reads("design-script-self-reviewed.md", "ferry-plan-reading")(test)


def plan_pass(work, fixtures, monkeypatch):
    root = project(work, fixtures, {"ferry-plan-before-reading": DESIGN, "ferry-plan-pass": PLAN_PASS,
                                    "island-guide": "docs/guide.md", "ferry-plan-reading": SELF})
    record_plan_pass(root, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    return root


def record_plan_pass(root, monkeypatch):
    path = root / PLAN_PASS
    now = "2026-01-01T00:00:03Z "
    dd.write_report_stamp(path, now + "sha256:" + "0" * 16)
    dd.write_report_stamp(path, now + dd.report_hash(root, dd.read(path), []))
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "design-refactor-refine", *SELF_REVIEW[2:]]) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-activities")
@pytest.mark.reports
@reading_plan
@pytest.mark.parametrize("when", ["before stamp", "before append", "before launch"])
def test_plan_launch(work, fixtures, monkeypatch, when):
    root = plan_pass(work, fixtures, monkeypatch)
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH + ["Value=forged"]) == 1
    for point, action, args in (("before stamp", dd.stamp_settled_report, SELF),
                                ("before append", dd.log_entry, SELF_REVIEW),
                                ("before launch", dd.log_entry, LAUNCH)):
        if point == when:
            path.write_text(dd.read(path) + "\nA changed plan.\n", encoding="utf8")
            before = path.read_bytes()
            assert acted(monkeypatch, root, action, args) == 1
            assert path.read_bytes() == before
            return
        assert acted(monkeypatch, root, action, args) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--log-entry", "--check-self-review")
@pytest.mark.reports
@reading_the_applied_work
def test_applied_launch_checks_the_latest_reading(work, fixtures, monkeypatch):
    root = applied(work, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    launch = [*LAUNCH[:-1], "Subject=post-apply-review-1"]
    assert acted(monkeypatch, root, dd.log_entry, launch) == 1
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, launch) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "review-stopped", "Subject=review-started-1"]) == 0
    path = root / "docs/guide.md"
    path.write_text(dd.read(path) + "\nAnother sailing.\n", encoding="utf8")
    assert acted(monkeypatch, root, dd.log_entry, launch) == 1
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    entries = dd.log_entries(dd.read(root / DESIGN))
    failed = dict(dd.activity_fields("self-review-2", "failed:sha256:0000000000000000"))
    failed.update({"Entry": "self-review-2", "Implementation Flaws": "1"})
    entries.append(("self-review", 2, failed))
    assert dd.unsuccessful_passes(entries) == 1
    assert dd.reading_before(entries, "self-review") == (None, None)

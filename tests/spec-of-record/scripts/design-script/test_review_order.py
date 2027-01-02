"""What an applied self-review reads and when the work goes on: --prepare-assignment owes a reading the units changed
since the last reading read them; --stamp-settled-report keeps each unit's digest as it was read and holds the evidence
to those units; and --check-self-review lets a post-apply review start, the first round or a further one, only while a
self-review after the last apply entry still stands over the applied work as it stands. Most projects are
a ferry design applied to the guide, with the guide's set of tests, committed, then the guide changed and the
self-review's report given; a further round's is a design whose log holds a post-apply round and a pass."""
import pytest

from design_script_set import DESIGN, TEST_SET_READS, NAME, REPORTS, acted, applied_evidence, committed, design_documents as dd, held, make_test_set, project
import design_documents._stamp_problems as design_documents_stamp_problems
import design_documents._stamped_digests as design_documents_stamped_digests
import design_documents._tests_run as design_documents_tests_run
import spec_text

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
    monkeypatch.setattr(design_documents_stamp_problems, "stamp_problems", lambda root_, text, kind, entries, path, judgments=None:
                        [("rule", "stale")] if path.as_posix().endswith(tuple(stale)) else [])
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--check-self-review", "post-apply-review-started-after-the-self-review")
@reading_the_applied_work
def test_review_starts_after_a_self_review_current_with_the_applied_work(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    before = (root / DESIGN).read_bytes()
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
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


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-self-review", "post-apply-review-started-after-the-self-review")
@reading_the_applied_work
def test_review_start_is_refused_where_the_work_changed_after_its_self_review(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    project(work, fixtures, {"island-guide": "docs/guide.md"})
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "the applied work holds changes no reading has read since its last self-review, self-review-" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", ROUND)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_further_round_starts_after_the_pass_proving_its_fixes(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, monkeypatch, stale=[SELF])
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", ROUND)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_further_round_is_refused_where_the_work_changed_after_its_pass(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, monkeypatch, stale=[PASS])
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "the applied work holds changes no reading has read since its last self-review, self-review-2" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
@pytest.mark.action("--check-self-review", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--check-self-review", "commit-offered-after-the-last-reading")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--check-settled-report", "--prepare-assignment")
@pytest.mark.passes("--check-settled-report", "applied-evidence-holds-its-units")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--check-settled-report", "--prepare-assignment")
@pytest.mark.reports("--check-settled-report", "applied-evidence-holds-its-units")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--stamp-settled-report", "--prepare-assignment")
@pytest.mark.reports("--stamp-settled-report", "applied-evidence-holds-its-units")
@reading_the_applied_work
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review-examining-nothing")
@pytest.mark.parametrize("pass_after_review", [False, True])
def test_unexamined_assigned_unit_stops_testing(fixtures, work, monkeypatch, capsys, pass_after_review):
    import json
    root = owing_its_units(work, fixtures, monkeypatch)
    path = root / SELF
    manifest = json.loads(path.with_suffix(".assignment.json").read_text(encoding="utf8"))
    name, units = next((k, v) for k, v in manifest["judgments"].items() if v)
    path.write_text(with_inventory(fixtures["ferry-guide-review-examining-nothing"], manifest), encoding="utf8")
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: pytest.fail("ran tests before evidence passed"))
    if pass_after_review:
        monkeypatch.setattr(design_documents_stamped_digests, "is_pass", lambda entries: True)
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 1
    assert f"{name}: Examined missing {units[0]}" in capsys.readouterr().out
    assert dd.report_stamp(path.read_text(encoding="utf8")) is None


TERRAFORM_TEST = "infra/fares.tftest.hcl"


def adding_a_terraform_test(work, fixtures, monkeypatch):
    """-> the root of the applied project once it adds a Terraform test file, and the assignment is prepared anew."""
    root = applied(work, fixtures)
    project(work, fixtures, {"hcl-test-file": TERRAFORM_TEST})
    (root / SELF).with_suffix(".assignment.json").unlink()
    assert acted(monkeypatch, root, dd.prepare_assignment, [SELF]) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@reading_the_applied_work
@pytest.mark.usefixtures("terraform_naming_no_definition")
@pytest.mark.reads("search-corpus-code.md", "hcl-test-file")
def test_an_added_terraform_test_file_is_assigned_whole(fixtures, work, monkeypatch):
    import json
    root = adding_a_terraform_test(work, fixtures, monkeypatch)
    judgments = json.loads((root / SELF).with_suffix(".assignment.json").read_text(encoding="utf-8"))["judgments"]
    owed = {unit for units in judgments.values() for unit in units if TERRAFORM_TEST in unit}
    assert owed == {TERRAFORM_TEST}


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report")
@pytest.mark.passes("--stamp-settled-report", "applied-evidence-holds-its-units")
@reading_the_applied_work
@pytest.mark.usefixtures("terraform_naming_no_definition")
@pytest.mark.reads("search-corpus-code.md", "hcl-test-file")
def test_the_stamp_keeps_a_terraform_test_file_as_one_unit(fixtures, work, monkeypatch):
    root = adding_a_terraform_test(work, fixtures, monkeypatch)
    text = (root / DESIGN).read_text(encoding="utf-8")
    kept = dd.stamped_digests(root, root / DESIGN, text, dd.log_entries(text), root / SELF)
    assert [unit for unit in kept if unit.startswith(TERRAFORM_TEST)] == [TERRAFORM_TEST]


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--stamp-settled-report", "applied-evidence-holds-its-units")
@reading_the_applied_work
def test_the_stamp_keeps_each_units_digest(fixtures, work, monkeypatch):
    root = self_reviewed(work, fixtures, monkeypatch)
    kept = dd.stamped_units_of((root / SELF).read_text(encoding="utf-8"))
    assert kept and kept == now(root)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--stamp-settled-report", "--prepare-assignment")
@pytest.mark.passes("--stamp-settled-report", "applied-evidence-holds-its-units")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--prepare-assignment", "--stamp-settled-report", "applied-evidence-holds-its-units")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--prepare-assignment", "--stamp-settled-report", "applied-evidence-holds-its-units")
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_a_unit_deleted_during_a_pass_keeps_its_earlier_digest(fixtures, work, monkeypatch):
    root = self_reviewed(work, fixtures, monkeypatch)
    lighthouse, before = guide_unit(root, "The Lighthouse"), now(root)
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert acted(monkeypatch, root, dd.prepare_assignment, [PASS]) == 0
    standing = (root / GUIDE).read_text(encoding="utf-8")
    (root / GUIDE).write_text(standing[:standing.index("## The Lighthouse")], encoding="utf-8", newline="\n")
    text = (root / DESIGN).read_text(encoding="utf-8")
    kept = dd.stamped_digests(root, root / DESIGN, text, dd.log_entries(text), root / PASS)
    assert lighthouse not in now(root) and kept[lighthouse] == before[lighthouse]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--check-self-review", "post-apply-review-started-after-the-self-review", "commit-offered-after-the-last-reading")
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


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--check-self-review", "post-apply-review-started-after-the-self-review")
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_fixes_accepted_as_good_enough_stand_until_the_work_moves_on(fixtures, work, monkeypatch):
    root = self_reviewed(work, fixtures, monkeypatch)
    ferry = guide_unit(root, "The Ferry")
    # the reading read the ferry before its own settling fixed it: its stamped report keeps the earlier digest
    read = dict(dd.stamped_units_of((root / SELF).read_text(encoding="utf-8")), **{ferry: "0" * 16})
    monkeypatch.setattr(design_documents_stamped_digests, "stamped_units_of", lambda text: read)
    text = (root / DESIGN).read_text(encoding="utf-8")
    entries = dd.log_entries(text)
    accepted = entries + [("passes-choice", 1, {"Choice": "good enough"})]
    assert dd.changed_since_stamp(root, root / DESIGN, text, entries) == {ferry}
    assert dd.changed_since_stamp(root, root / DESIGN, text, accepted) == set()
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert ferry in dd.changed_since_stamp(root, root / DESIGN, text, accepted)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports("--stamp-settled-report", "report-stamped-only-where-its-checks-pass")
@reading_the_applied_work
@pytest.mark.reads("search-corpus-code.md", "partial-declaration")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_a_report_in_the_plans_form_is_told_so_before_a_file_whose_units_cannot_be_read(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures)
    project(work, fixtures, {"partial-declaration": "src/sample.ts", "ferry-self-review-report": SELF})
    dd.write_report_stamp(root / SELF, "2026-01-01T00:00:00Z sha256:" + "0" * 16)
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: pytest.fail("ran tests over a report out of its form"))
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 1
    out = capsys.readouterr().out
    assert 0 < out.find("has no Delivery Record naming a place") < out.find("src/sample.ts: cannot verify enclosing units")
    assert dd.report_stamp((root / SELF).read_text(encoding="utf-8")) is None


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports("--stamp-settled-report", "report-stamped-only-where-its-checks-pass")
@reading_the_applied_work
def test_a_sound_report_is_refused_where_the_units_of_the_work_cannot_be_read(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures)

    def unread(*args):
        raise ValueError("docs/guide.md: cannot verify enclosing units")
    monkeypatch.setattr(design_documents_stamped_digests, "stamped_digests", unread)
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: pytest.fail("ran tests over work whose units cannot be read"))
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 1
    out = capsys.readouterr().out
    assert "docs/guide.md: cannot verify enclosing units" in out and "1 problem\n" in out
    assert dd.report_stamp((root / SELF).read_text(encoding="utf-8")) is None


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--stamp-settled-report", "report-stamped-only-where-its-checks-pass")
@reading_the_applied_work
def test_a_second_self_review_refused_for_its_receipt_loses_the_stamp_it_held(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    (root / PASS).write_bytes((root / SELF).read_bytes())
    (root / PASS).with_suffix(".unsuccessful").write_bytes(b"the hash of another report")
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.stamp_settled_report, PASS) == 1
    assert "completed unsuccessful pass changed" in capsys.readouterr().out
    assert dd.report_stamp((root / PASS).read_text(encoding="utf-8")) is None


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports("--stamp-settled-report", "report-stamped-only-where-its-checks-pass")
@pytest.mark.reads("design-script-log.md", "ferry-steps-awaiting-completion")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_a_self_review_of_a_changed_plan_no_pass_has_read_loses_the_stamp_it_held(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-steps-awaiting-completion": DESIGN, "ferry-self-review-report": SELF})
    dd.write_report_stamp(root / SELF, "2026-01-01T00:00:00Z sha256:" + "0" * 16)
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 1
    assert "repeat design-refactor-refine on the current plan" in capsys.readouterr().out
    assert dd.report_stamp((root / SELF).read_text(encoding="utf-8")) is None


@pytest.mark.action("--prepare-assignment", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--prepare-assignment")
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_preparing_an_assignment_writes_the_reports_starting_inventory(fixtures, work, monkeypatch):
    import json
    root = self_reviewed(work, fixtures, monkeypatch)
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert acted(monkeypatch, root, dd.prepare_assignment, [PASS]) == 0
    manifest = json.loads((root / PASS).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    inventory = dd.section((root / PASS).read_text(encoding="utf-8"), "Check Inventory").strip()
    assert json.loads(inventory.removeprefix("~~~json\n").removesuffix("\n~~~")) == manifest


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@reading_the_applied_work
def test_preparing_an_assignment_leaves_a_standing_report_as_its_coordinator_left_it(fixtures, work, monkeypatch):
    root = applied(work, fixtures)
    before = (root / SELF).read_bytes()
    (root / SELF).with_suffix(".assignment.json").unlink()
    assert acted(monkeypatch, root, dd.prepare_assignment, [SELF]) == 0
    assert (root / SELF).with_suffix(".assignment.json").is_file() and (root / SELF).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--prepare-assignment", "applied-assignment-owes-its-units")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--prepare-assignment", "applied-assignment-owes-its-units")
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages.md", "index-row-of-the-tides-page", "sentence-citing-the-ferry", "crossing-flowchart", "sentence-naming-no-page")
def test_a_comparing_reading_owes_the_pairs_its_touched_units_give(fixtures):
    readings = {"Directory summary currency": {"docs/index.md -> docs/tides.md", "docs/index.md -> docs/guide.md",
                                               "docs/architecture.md -> docs/guide.md", "docs/architecture.md -> docs/map.md"},
                "Diagram currency": {"docs/charts.md:12", "docs/charts.md:12 -> docs/tides.md", "docs/charts.md:40"},
                "Counterpart currency": {"docs/product/ferry.md -> docs/technical/ferry.md",
                                         "docs/product/map.md -> docs/technical/map.md"}}
    spans = {"docs/index.md § Pages [Page: `tides.md`]": ({5}, fixtures["index-row-of-the-tides-page"]),
             "docs/architecture.md § Ferries": ({3, 4}, fixtures["sentence-citing-the-ferry"]),
             "docs/charts.md § Crossing": ({10, 11, 12, 13}, fixtures["crossing-flowchart"]),
             "docs/technical/ferry.md § Times": ({2}, fixtures["sentence-naming-no-page"])}
    sized = dd.owed_obligations(readings, set(spans), spans=spans)
    assert sized["Directory summary currency"] == {"docs/index.md -> docs/tides.md", "docs/architecture.md -> docs/guide.md"}
    assert sized["Diagram currency"] == {"docs/charts.md:12", "docs/charts.md:12 -> docs/tides.md"}
    assert sized["Counterpart currency"] == {"docs/product/ferry.md -> docs/technical/ferry.md"}


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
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


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment", "--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--prepare-assignment", "applied-assignment-owes-its-units")
@reading_the_applied_work
def test_an_assignment_is_written_only_for_a_self_review_over_the_applied_work(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    other = REPORTS + "/independent-review/1.md"
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.prepare_assignment, [other]) == 1
    assert "takes a self-review's report" in capsys.readouterr().out
    assert not (root / other).with_suffix(".assignment.json").exists()


EDIT = [DESIGN, "direct-edit", "Places=docs/guide.md"]


def authorized_twice(work, fixtures, monkeypatch):
    """-> the root of a project whose design's log holds two authorizations of a change to the guide, the second one's
    edit logged."""
    root = committed(project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN}))
    for event in (["drafting-finished"], ["plan-approval", "Approval=approved"], ["apply-authorized"], ["apply"],
                  ["change-authorized", "Subject=apply-1", "Value=docs/guide.md"],
                  ["change-authorized", "Subject=apply-1", "Value=docs/guide.md"]):
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, *event]) == 0
    assert acted(monkeypatch, root, dd.log_entry, EDIT + ["Subject=change-authorized-2"]) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_edit_reusing_its_authorization_is_refused(work, fixtures, monkeypatch, capsys):
    root = authorized_twice(work, fixtures, monkeypatch)
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.log_entry, EDIT + ["Subject=change-authorized-2"]) == 1
    assert "reused change-authorized" in capsys.readouterr().out
    assert (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_repeated_edit_with_an_authorization_of_its_own_is_appended(work, fixtures, monkeypatch, capsys):
    root = authorized_twice(work, fixtures, monkeypatch)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.log_entry, EDIT + ["Subject=change-authorized-1"]) == 0
    assert "- **Entry:** direct-edit-2" in capsys.readouterr().out
    assert "- **Entry:** direct-edit-2" in (root / DESIGN).read_text(encoding="utf-8")


LAUNCH = [DESIGN, "review-started", "Model=agent managed", "Effort=medium", "Subject=independent-review-1"]
RETURNED = REPORTS + "/independent-review/1.md"
STEP_DESIGN = "ferry-steps-awaiting-completion"


def reading_proposal_or_steps(test):
    for file, key in [("design-script-ferry.md", "island-guide"), ("design-script-pages.md", "notes-citing-nothing"),
                      ("audit-whole-project.md", "project-registry-of-one-skill"),
                      ("design-script-searched.md", "research-taken-up-searching-both-ways")]:
        test = pytest.mark.reads(file, key)(test)
    return pytest.mark.usefixtures("ferry_ranking")(test)


def reading_steps(test):
    """The fixtures a test of a design's steps ready for their review reads."""
    test = pytest.mark.reads("design-script-log.md", STEP_DESIGN)(test)
    return reading_proposal_or_steps(pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval", "ferry-plan-pass")(test))


def reading_a_proposal(test):
    """The fixtures a test of a proposal ready for its review reads."""
    test = pytest.mark.reads("design-script-log.md", "ferry-proposal-researched")(test)
    return reading_proposal_or_steps(pytest.mark.reads("design-script-self-reviewed.md", "ferry-proposal-self-review")(test))


def edited(fixtures, path):
    """Add a sentence to a design as a later edit does, on the text a run has written its own entries into."""
    path.write_text(spec_text.read(path) + "\n" + fixtures["sentence-added-to-a-design"], encoding="utf8")


READS_EDIT = pytest.mark.reads("design-script-pages.md", "sentence-added-to-a-design")
NO_READING = "refuse dispatch and return to the missing reading"
UNREADY = NO_READING + ": current self-review followed by successful validation required for a plan or proposal"


def before_launch(work, fixtures, monkeypatch, steps=True):
    """-> the root of a project whose design, its steps or its proposal alone, has the self-review and the validation
    its review is launched on."""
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


def finish_round(work, fixtures, monkeypatch, root, report, settlement="settlement-of-a-round-finding-nothing"):
    """Take the round's report up, settle it by this settlement as its builder does, below the fingerprints the take-up
    writes, and log its entry."""
    project(work, fixtures, {report: RETURNED})
    assert acted(monkeypatch, root, dd.take_up_report, RETURNED) == 0
    with (root / RETURNED).open("a", encoding="utf-8") as stream:
        stream.write("\n" + fixtures[settlement])
    assert acted(monkeypatch, root, dd.stamp_settled_report, RETURNED) == 0
    assert acted(monkeypatch, root, dd.log_entry, [
        DESIGN, "independent-review", "Model=agent managed", "Effort=medium", "Led To=changing"]) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--log-entry", "activity-evidence-complete")
@reading_steps
def test_launch_records_settings_before_a_report_exists(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    fields = dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))[-1][2]
    assert dd.activity_data(fields) == {"subject": "independent-review-1",
                                        "value": ["self-review-1", dd.plan_digest(spec_text.read(root / DESIGN))]}
    assert fields["Model"] == "agent managed" and fields["Effort"] == "medium" and fields[dd.BASIS].startswith("steps:")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_steps
def test_new_review_needs_the_current_assignment_name(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH[:-1] + ["Subject=unknown-review-1"]) == 1
    assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@reading_steps
@READS_EDIT
def test_launch_stands_through_a_later_edit_of_the_design(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    edited(fixtures, root / DESIGN)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


def steps_read_in_full(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    finish_round(work, fixtures, monkeypatch, root, "goals-all-met", "settlement-of-a-round-finding-nothing-after-a-plan-pass")
    project(work, fixtures, {"second-self-review-holding-no-re-evaluation": PASS})
    assert acted(monkeypatch, root, dd.stamp_settled_report, PASS) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-design", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--stamp-design", "activity-evidence-complete")
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-all-met")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing-after-a-plan-pass")
@pytest.mark.reads("design-script-self-reviewed.md", "second-self-review-holding-no-re-evaluation")
def test_steps_read_in_full_support_validation(work, fixtures, monkeypatch):
    root = steps_read_in_full(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    assert "**Validated:** " in spec_text.read(root / DESIGN)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-design", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--log-entry", "activity-evidence-complete")
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-all-met")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing-after-a-plan-pass")
@pytest.mark.reads("design-script-self-reviewed.md", "second-self-review-holding-no-re-evaluation")
def test_steps_read_in_full_support_approval(work, fixtures, monkeypatch):
    root = steps_read_in_full(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    assert "- **Entry:** plan-approval-1" in (root / DESIGN).read_text(encoding="utf-8")
    assert_approval_basis(root / DESIGN)


def assert_approval_basis(path):
    import design_evidence as ev
    from design_documents import _archive
    _, fields, _, text = ev.read_design(path)
    assert dict(fields)["Status"] == "approved"
    proof = _archive.validation_support(path, text, ev.design_folder(path), current=True)
    assert proof["inputs"] == _archive.approved_decision(path, text)
    assert proof["routes"] and proof["inputs"]["reports"]


def withdrawn_under_review(work, fixtures, monkeypatch):
    """-> the root of a project whose frame was withdrawn while its steps' review was out, that review since
    returned."""
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-change", "Subject=changed grounds"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-invalidated", "Subject=changed grounds"]) == 0
    return project(work, fixtures, {"goals-structure": RETURNED})


@pytest.mark.action("--check-handed-back", "--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.passes
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-structure")
def test_withdrawal_preserves_a_returning_step_review(work, fixtures, monkeypatch, capsys):
    root = withdrawn_under_review(work, fixtures, monkeypatch)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_handed_back, RETURNED) == 0
    assert "== check-handed-back %s\n0 problems" % RETURNED in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-structure")
def test_log_entry_review_returned_to_a_withdrawn_frame_supports_no_agreement_and_no_approval(work, fixtures, monkeypatch, capsys):
    action, value, said = dd.log_entry, [DESIGN, "frame-agreed"], "current proposal needs completed independent review"
    root = withdrawn_under_review(work, fixtures, monkeypatch)
    capsys.readouterr()
    assert acted(monkeypatch, root, action, value) == 1
    assert said in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--stamp-design", "--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--stamp-design", "activity-evidence-complete")
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-structure")
def test_stamp_design_review_returned_to_a_withdrawn_frame_supports_no_agreement_and_no_approval(work, fixtures, monkeypatch, capsys):
    action, value, said = dd.stamp_design, DESIGN, "approval needs completed independent review of the current steps"
    root = withdrawn_under_review(work, fixtures, monkeypatch)
    capsys.readouterr()
    assert acted(monkeypatch, root, action, value) == 1
    assert said in capsys.readouterr().out


def launch_stopped(work, fixtures, monkeypatch):
    """-> the root of a project whose steps' review was launched and stopped."""
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "review-stopped", "Subject=review-started-1"]) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--log-entry", "activity-evidence-complete")
@reading_steps
def test_launch_after_a_stopped_one_is_appended(work, fixtures, monkeypatch, capsys):
    root = launch_stopped(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert "- **Entry:** review-started-2" in capsys.readouterr().out
    assert "- **Entry:** review-started-2" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_steps
def test_launch_beside_one_still_out_is_refused(work, fixtures, monkeypatch, capsys):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert "review-started-2: invalid or already active review assignment" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-structure")
def test_report_standing_beside_a_stopped_launch_alone_is_reported(work, fixtures, monkeypatch, capsys):
    root = launch_stopped(work, fixtures, monkeypatch)
    project(work, fixtures, {"goals-structure": RETURNED})
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "missing activity for review-started:independent-review-1" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_steps
@pytest.mark.reads("design-script-handed-back.md", "goals-structure")
def test_stopped_launch_cannot_cover_a_retry_once_its_report_stands(work, fixtures, monkeypatch, capsys):
    root = launch_stopped(work, fixtures, monkeypatch)
    project(work, fixtures, {"goals-structure": RETURNED})
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert "refuse dispatch of an assignment already reported" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
def test_launch_before_drafting_is_completed_is_refused(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {STEP_DESIGN: DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert "drafting completion missing" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", STEP_DESIGN)
def test_completed_drafting_needs_fresh_review_inputs(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {STEP_DESIGN: DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert "self-review followed by successful validation" in capsys.readouterr().out


def proposal_read_in_full(work, fixtures, monkeypatch):
    """-> the root of a project whose proposal its independent review and the self-review after it have read."""
    root = before_launch(work, fixtures, monkeypatch, steps=False)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    finish_round(work, fixtures, monkeypatch, root, "ferry-proposal-reading")
    project(work, fixtures, {"unchanged-proposal-second-review": PASS})
    assert acted(monkeypatch, root, dd.stamp_settled_report, PASS) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--log-entry", "activity-evidence-complete")
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
def test_joint_agreement_uses_the_completed_proposal_once(work, fixtures, monkeypatch):
    root = proposal_read_in_full(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    first, second = [fields for kind, _, fields in dd.log_entries(spec_text.read(root / DESIGN)) if kind == "frame-agreed"]
    # the first agreement takes the proposal its review read as its basis, and the second takes none again
    assert first[dd.BASIS].startswith("proposal:") and dd.BASIS not in second


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--check-activities", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
def test_history_accepts_consecutive_frame_agreements(work, fixtures, monkeypatch):
    root = proposal_read_in_full(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


def keeping_a_first_observation(work, fixtures, monkeypatch, out_of_scope, *, agreed):
    """Keep the first observation after review, either before or after agreement."""
    root = proposal_read_in_full(work, fixtures, monkeypatch)
    if agreed:
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    before, heading, after = spec_text.read(root / DESIGN).partition("## Out of Scope\n")
    assert heading and "\n## " not in after
    if out_of_scope == "aside":
        after = "\n" + fixtures["changed-proposal-exclusion"]
    observation = "first-kept-observation" if agreed else "first-observation-from-proposal-review"
    (root / DESIGN).write_text(before + heading + after + "\n" + fixtures[observation], encoding="utf-8")
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.parametrize("word, status", [
    pytest.param("out", 0, marks=pytest.mark.passes("--log-entry", "activity-evidence-complete")),
    pytest.param("aside", 1, marks=[pytest.mark.reports("--log-entry", "activity-evidence-complete"),
                                    pytest.mark.reads("design-script-designs.md", "changed-proposal-exclusion")]),
])
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
@pytest.mark.reads("design-script-designs.md", "first-observation-from-proposal-review")
def test_frame_agreement_after_first_kept_observation_requires_the_reviewed_scope(work, fixtures, monkeypatch, capsys, word, status):
    root = keeping_a_first_observation(work, fixtures, monkeypatch, word, agreed=False)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == status
    entries = dd.log_entries(spec_text.read(root / DESIGN))
    assert [kind for kind, _, _ in entries if kind == "frame-agreed"] == ([] if status else ["frame-agreed"])
    if status:
        assert "frame-agreed-1: current proposal needs completed independent review" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--check-activities", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
@pytest.mark.reads("design-script-designs.md", "first-kept-observation")
def test_first_kept_observation_leaves_the_agreement_standing(work, fixtures, monkeypatch, capsys):
    root = keeping_a_first_observation(work, fixtures, monkeypatch, "out", agreed=True)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "proposal changed since agreement, record frame invalidation" not in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--check-activities", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
@pytest.mark.reads("design-script-designs.md", "first-kept-observation")
@pytest.mark.reads("design-script-designs.md", "changed-proposal-exclusion")
def test_changed_out_of_scope_beside_a_first_kept_observation_ends_the_agreement(work, fixtures, monkeypatch, capsys):
    root = keeping_a_first_observation(work, fixtures, monkeypatch, "aside", agreed=True)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "proposal changed since agreement, record frame invalidation" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--take-up-report", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
@pytest.mark.reads("design-script-reports.md", "settlement-of-a-round-finding-nothing")
@pytest.mark.reads("design-script-self-reviewed.md", "unchanged-proposal-second-review")
def test_review_of_the_proposal_launches_no_review_of_the_finished_steps(work, fixtures, monkeypatch, capsys):
    root = proposal_read_in_full(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH[:-1] + ["Subject=independent-review-2"]) == 1
    assert UNREADY in capsys.readouterr().out


def proposal_withdrawn(work, fixtures, monkeypatch):
    """-> the root of a project whose proposal was withdrawn while its review was out, and that review stopped."""
    root = before_launch(work, fixtures, monkeypatch, steps=False)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-change", "Subject=changed grounds"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-invalidated", "Subject=changed grounds"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "review-stopped", "Subject=review-started-1"]) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_a_proposal
def test_withdrawn_proposal_is_not_read_again_before_a_new_self_review(work, fixtures, monkeypatch, capsys):
    root = proposal_withdrawn(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, LAUNCH) == 1
    assert UNREADY in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report", "--check-design")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_a_proposal
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
def test_withdrawn_proposal_cannot_use_a_late_reading(work, fixtures, monkeypatch, capsys):
    root = proposal_withdrawn(work, fixtures, monkeypatch)
    project(work, fixtures, {"ferry-proposal-reading": RETURNED})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "frame-agreed"]) == 1
    out = capsys.readouterr().out
    assert "frame-agreed-1: current proposal needs completed independent review" in out
    assert "missing activity for review-started:independent-review-1" in out


PLAN_PASS = REPORTS + "/design-refactor-refine/1.md"


def reading_plan(test):
    test = pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")(test)
    test = pytest.mark.reads("design-script-designs.md", "ferry-plan-before-reading")(test)
    test = pytest.mark.reads("design-script-ferry.md", "island-guide")(test)
    test = pytest.mark.reads("design-script-reports.md", "ferry-plan-pass")(test)
    return pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")(test)


def plan_pass(work, fixtures, monkeypatch):
    root = project(work, fixtures, {"ferry-plan-before-reading": DESIGN, "ferry-plan-pass": PLAN_PASS,
                                    "project-registry-of-one-skill": "specs/methodology/skills/registered-skills.md",
                                    "island-guide": "docs/guide.md", "ferry-self-review-before-approval": SELF})
    record_plan_pass(root, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 0
    return root


def record_plan_pass(root, monkeypatch):
    path = root / PLAN_PASS
    now = "2026-01-01T00:00:03Z "
    dd.write_report_stamp(path, now + "sha256:" + "0" * 16)
    dd.write_report_stamp(path, now + dd.report_hash(root, spec_text.read(path), []))
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "design-refactor-refine", *SELF_REVIEW[2:]]) == 0


def launch_of_a_plan_refused(root, monkeypatch, capsys, fields, said):
    """Hold that a launch of the plan's review is refused as said and written nowhere."""
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.log_entry, fields) == 1
    assert said in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@reading_plan
def test_plan_launch_before_its_self_review_is_refused(work, fixtures, monkeypatch, capsys):
    launch_of_a_plan_refused(plan_pass(work, fixtures, monkeypatch), monkeypatch, capsys, LAUNCH, UNREADY)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@reading_plan
def test_plan_launch_giving_its_own_reading_proof_is_refused(work, fixtures, monkeypatch, capsys):
    launch_of_a_plan_refused(plan_pass(work, fixtures, monkeypatch), monkeypatch, capsys, LAUNCH + ["Value=forged"],
                             "the script supplies the reading proof")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.reports("--stamp-settled-report", "activity-evidence-complete")
@reading_plan
@READS_EDIT
def test_stamp_plan_changed_since_its_last_pass_is_refused_on_the_way_to_its_review(work, fixtures, monkeypatch, capsys):
    action, value, said = dd.stamp_settled_report, SELF, "repeat design-refactor-refine on the current plan"
    root = plan_pass(work, fixtures, monkeypatch)
    edited(fixtures, root / DESIGN)
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, value) == 1
    assert said in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_plan
@READS_EDIT
def test_entry_plan_changed_since_its_last_pass_is_refused_on_the_way_to_its_review(work, fixtures, monkeypatch, capsys):
    done, action, value, said = [(dd.stamp_settled_report, SELF)], dd.log_entry, SELF_REVIEW, "repeat design-refactor-refine on the current plan"
    root = plan_pass(work, fixtures, monkeypatch)
    for step, given in done:
        assert acted(monkeypatch, root, step, given) == 0
    edited(fixtures, root / DESIGN)
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, value) == 1
    assert said in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "activity-evidence-complete")
@reading_plan
@READS_EDIT
def test_launch_plan_changed_since_its_last_pass_is_refused_on_the_way_to_its_review(work, fixtures, monkeypatch, capsys):
    done, action, value, said = [(dd.stamp_settled_report, SELF), (dd.log_entry, SELF_REVIEW)], dd.log_entry, LAUNCH, UNREADY
    root = plan_pass(work, fixtures, monkeypatch)
    for step, given in done:
        assert acted(monkeypatch, root, step, given) == 0
    edited(fixtures, root / DESIGN)
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, value) == 1
    assert said in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


POST_APPLY_LAUNCH = [*LAUNCH[:-1], "Subject=post-apply-review-1"]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@reading_the_applied_work
def test_post_apply_launch_before_the_applied_self_review_is_refused(work, fixtures, monkeypatch, capsys):
    root = applied(work, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    assert acted(monkeypatch, root, dd.log_entry, POST_APPLY_LAUNCH) == 1
    assert NO_READING in capsys.readouterr().out


def recorded_and_self_reviewed(work, fixtures, monkeypatch):
    """-> the root of the applied project, its log's history started and its self-review entered."""
    root = applied(work, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEW) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "post-apply-review-started-after-the-self-review")
@reading_the_applied_work
def test_post_apply_launch_after_the_applied_self_review_is_appended(work, fixtures, monkeypatch, capsys):
    root = recorded_and_self_reviewed(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, POST_APPLY_LAUNCH) == 0
    assert "- **Entry:** review-started-1" in capsys.readouterr().out
    assert "- **Entry:** review-started-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "post-apply-review-started-after-the-self-review")
@reading_the_applied_work
@READS_SOUTH_QUAY
def test_post_apply_launch_over_work_changed_since_its_self_review_is_refused(work, fixtures, monkeypatch, capsys):
    root = recorded_and_self_reviewed(work, fixtures, monkeypatch)
    guide_becomes(work, fixtures, SOUTH_QUAY)
    assert acted(monkeypatch, root, dd.log_entry, POST_APPLY_LAUNCH) == 1
    assert NO_READING in capsys.readouterr().out


# an apply, its self-review, and a second one that failed by a flaw it counted
AFTER_A_FAILED_PASS = [
    ("apply", 1, {"Entry": "apply-1"}),
    ("self-review", 1, {"Entry": "self-review-1", **dict(dd.activity_fields("self-review-1", "sha256:0000000000000001"))}),
    ("self-review", 2, {"Entry": "self-review-2", "Implementation Flaws": "1",
                        **dict(dd.activity_fields("self-review-2", "failed:sha256:0000000000000000"))}),
]


def test_pass_counting_a_flaw_is_counted_unsuccessful():
    assert dd.unsuccessful_passes(AFTER_A_FAILED_PASS) == 1


@pytest.mark.parametrize("entries, reading", [
    pytest.param(AFTER_A_FAILED_PASS[:2], (1, ["self-review-1", "sha256:0000000000000001"]), id="a-completed-one"),
    pytest.param(AFTER_A_FAILED_PASS, (None, None), id="a-failed-one-after-it"),
])
def test_latest_self_review_is_a_reading_only_where_it_did_not_fail(entries, reading):
    assert dd.reading_before(entries, "self-review") == reading


WINTER_SOURCE = "ferry-step-with-goal-source-and-winter-sailings-"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "applying")
@pytest.mark.parametrize("variant, stands", [
    pytest.param("holding-the-sections-goal", True, marks=[pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "holding-the-sections-goal")]),
    pytest.param("changing", False, marks=[pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "changing")]),
])
def test_agreement_survives_new_evidence_only_for_unchanged_impact(fixtures, variant, stands):
    original = fixtures[WINTER_SOURCE + "applying"]
    current = fixtures[WINTER_SOURCE + variant]
    ferry = dd.place_of("`docs/guide.md § The Ferry`")
    winter = dd.place_of("`docs/guide.md § The Ferry § Winter Sailings`")
    prior = {(ferry, "guide-says-when-the-ferry-runs"): ({"changes"}, REPORTS + "/handed-off-judgment/1.md"),
             (winter, "passenger-fares"): ({"applies"}, REPORTS + "/handed-off-judgment/2.md")}
    restored = dd.proposal_with_prior_sources(current, prior)
    assert (dd.review_basis(restored, "proposal") == dd.review_basis(original, "proposal")) is stands


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "applying")
@pytest.mark.parametrize("variant", [
    pytest.param(name, marks=pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + name))
    for name in ("holding-the-sections-goal", "changing")
])
def test_new_evidence_changes_the_steps_basis(fixtures, variant):
    first = fixtures[WINTER_SOURCE + "applying"]
    assert dd.review_basis(first, "steps") != dd.review_basis(fixtures[WINTER_SOURCE + variant], "steps")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "applying")
@pytest.mark.parametrize("other, same", [
    pytest.param(name, same, marks=pytest.mark.reads("design-script-designs.md", name))
    for name, same in [(WINTER_SOURCE + "holding-the-sections-goal", True), ("ferry-times-and-fares-drafted", False)]
])
def test_research_account_does_not_change_the_cases(fixtures, other, same):
    first = fixtures[WINTER_SOURCE + "applying"]
    assert (dd.proposal_decisions(first) == dd.proposal_decisions(fixtures[other])) is same


# Recorded by the earlier writer on the winter sailings design before its heading changed.
EARLIER = ("proposal:f62fd6c1aa575a237e755131b1e5c7c408ad538f85be910b1da76b389cbcae4c+"
           "d8f51c54d282f79b37c37b1004470483fa95eafe6cb889fe6335b8f2ebcbde3a")


WINTER_CHANGES = (("clarification", True), ("new-beneficiary", False), ("unsupported-clarification", False))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "applying")
def test_heading_migration_preserves_the_agreement(fixtures):
    from design_documents import agreement_stands

    assert agreement_stands(None, fixtures[WINTER_SOURCE + "applying"], [], {}, EARLIER)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("before_migration", [
    True,
    pytest.param(False, marks=pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "applying")),
])
@pytest.mark.parametrize("variant, stands", [
    pytest.param(key, stands, marks=pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + key))
    for key, stands in WINTER_CHANGES
])
def test_migrated_agreement_retains_the_agreed_grounds(fixtures, variant, stands, before_migration):
    from design_documents import agreement_stands, review_basis

    agreed = EARLIER if before_migration else review_basis(fixtures[WINTER_SOURCE + "applying"], "proposal")
    assert agreement_stands(None, fixtures[WINTER_SOURCE + variant], [], {}, agreed) is stands


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + "applying")
@pytest.mark.parametrize("basis", ["proposal", "steps"])
@pytest.mark.parametrize("variant", [
    pytest.param(key, marks=pytest.mark.reads("design-script-designs.md", WINTER_SOURCE + key))
    for key, _ in WINTER_CHANGES
])
def test_each_purpose_edit_requires_fresh_review(fixtures, variant, basis):
    from design_documents import review_basis

    migrated = fixtures[WINTER_SOURCE + "applying"]
    assert review_basis(fixtures[WINTER_SOURCE + variant], basis) != review_basis(migrated, basis)


@pytest.mark.parametrize("text, expected", [
    ("0.1.0", (0, 1, 0)),
    ("10.20.30", (10, 20, 30)),
    ("01.0.0", None),
    ("1.00.0", None),
    ("1.0.01", None),
])
def test_version_counters_have_one_spelling(text, expected):
    from design_evidence import parse_version

    assert parse_version(text) == expected


@pytest.mark.action("--rename-part")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-goal-with-conflicting-bindings")
def test_same_version_bindings_cannot_authorize_a_rename(fixtures, work, monkeypatch):
    from design_documents import rename_part

    root = project(work, fixtures, {"ferry-goal-with-conflicting-bindings": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, rename_part, (DESIGN, "guide-says-when-the-ferry-runs", "new-timetable")) == 1
    assert held(root) == before


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--log-entry", "--stamp-design", "--check-design", "--stamp-settled-report")
@pytest.mark.passes("--stamp-design")
@reading_steps
def test_approval_before_first_round_can_capture_research(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    assert dict(dd.read_design(root / DESIGN)[1])["Status"] == "in-progress"
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    _, fields, _, text = dd.read_design(root / DESIGN)
    assert dict(fields)["Status"] == "approved"
    assert dd.validation(text, fields)[0] == "validated"
    assert all(k != "apply-authorized" for k, _, _ in dd.log_entries(text))
    assert_approval_basis(root / DESIGN)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_explicit_application_freezes_and_resumes_once(work, fixtures, monkeypatch):
    from design_documents import _dependencies
    from design_evidence import _forms
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: ["docs/guide.md"])
    request = [DESIGN, "apply the design"]
    assert acted(monkeypatch, root, _dependencies.direct_apply, request) == 0
    assert dict(dd.read_design(path)[1])["Status"] == "directed"
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: [])
    for _ in range(2):
        assert acted(monkeypatch, root, _dependencies.direct_apply, request) == 0
    _, fields, _, text = dd.read_design(path)
    assert dict(fields)["Status"] == "applying"
    assert [k for k, _, _ in dd.log_entries(text)].count("apply") == 1
    assert _forms.continuation(path)["actor"] == "user"
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--stamp-design", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--stamp-design")
@reading_steps
def test_direction_prevents_validation_while_waiting(work, fixtures, monkeypatch):
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: ["docs/guide.md"])
    request = [DESIGN, "apply the design"]
    assert acted(monkeypatch, root, _dependencies.direct_apply, request) == 0
    assert dict(dd.read_design(path)[1])["Status"] == "directed"
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 1
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-self-review", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_directed_apply_still_requires_self_review(work, fixtures, monkeypatch, capsys):
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "no self-review entry after its last apply" in capsys.readouterr().out
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_directed_audit_owner_uses_the_continuation(work, fixtures, monkeypatch):
    from design_documents import _dependencies, _with_entry
    from design_evidence import _forms
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    text = dd.read_design(path)[3]
    report = ".ai/tmp/audit-specs/run.md"
    requested, _ = _with_entry.with_entry(text, _forms.REQUEST, [("Audit Report", report)])
    _with_entry.write_design(path, text, requested)
    assert dd.audit_owner(root, root / report) == path
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--free-design", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--free-design", "--direct-apply")
@reading_steps
@pytest.mark.reads("design-script-researched.md", "two-pending-designs")
def test_directed_release_does_not_restart_framing(work, fixtures, monkeypatch):
    from design_documents import _dependencies
    from design_evidence import _forms
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("**Depends On Designs:** none", fixtures["two-pending-designs"].strip()), encoding="utf-8")
    for name in ("one", "two"):
        path.with_name(name + ".md").write_text(text, encoding="utf-8")
    original = path.read_bytes()
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    for name, expected in (("one", "directed"), ("two", "applying")):
        path.with_name(name + ".md").write_text(_dependencies.with_status(text, "complete"), encoding="utf-8")
        assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
        assert dict(dd.read_design(path)[1])["Status"] == expected
    assert set(_forms.continuation(path)["released"]) == {"one", "two"}
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--free-design", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--free-design", "--direct-apply")
@reading_steps
def test_changed_retained_file_still_blocks_after_git_is_clean(work, fixtures, monkeypatch):
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    text = path.read_text(encoding="utf-8")
    original = path.read_bytes()
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    other = path.with_name("late.md")
    other.write_text(text, encoding="utf-8")
    workfile = root / "guide.md"
    workfile.write_text("applied", encoding="utf-8")
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: ["guide.md"])
    assert acted(monkeypatch, root, dd.free_design, [DESIGN, "wait=late", "kept=guide.md"]) == 0
    assert dict(dd.read_design(path)[1])["Status"] == "directed"
    other.write_text(_dependencies.with_status(text, "complete"), encoding="utf-8")
    monkeypatch.setattr(_dependencies.design_evidence, "logged_places", lambda text, kind: {"guide.md"})
    workfile.write_text("unrelated change", encoding="utf-8")
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, dd.free_design, [DESIGN]) == 0
    assert dict(dd.read_design(path)[1])["Status"] == "directed"
    workfile.write_text("applied", encoding="utf-8")
    assert acted(monkeypatch, root, dd.free_design, [DESIGN]) == 0
    assert dict(dd.read_design(path)[1])["Status"] == "applying"
    assert [k for k, _, _ in dd.log_entries(dd.read_design(path)[3])].count("apply") == 1
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_directed_release_rejects_stale_writes(work, fixtures, monkeypatch):
    from design_documents import _dependencies, _with_entry
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    text = path.read_text(encoding="utf-8")
    original = path.read_bytes()
    monkeypatch.setattr(_dependencies.design_evidence, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    with pytest.raises(ValueError, match="stale write"):
        _with_entry.write_design(path, original.decode(), text)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--direct-apply", "activity-evidence-complete")
@reading_steps
def test_direction_rejects_a_changed_plan(work, fixtures, monkeypatch):
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    path.write_bytes(original + b" ")
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 1
    assert path.read_bytes() == original + b" "


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_reading_rejects_a_changed_frozen_plan(work, fixtures, monkeypatch):
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    path.write_bytes(original + b" ")
    with pytest.raises(ValueError, match="revision changed"):
        dd.read_design(path)


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry")
@reading_steps
@pytest.mark.reads("design-script-researched.md", "two-pending-designs")
def test_approval_while_blocked_does_not_promote(work, fixtures, monkeypatch):
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("**Depends On Designs:** none", fixtures["two-pending-designs"].strip()), encoding="utf-8")
    for name in ("one", "two"):
        path.with_name(name + ".md").write_text(text, encoding="utf-8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    _, fields, _, effective = dd.read_design(path)
    assert dict(fields)["Status"] == "in-progress"
    assert "plan-approval" in [kind for kind, _, _ in dd.log_entries(effective)]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--log-entry", "--stamp-design", "--check-design", "--stamp-settled-report")
@pytest.mark.reports("--stamp-design")
@reading_steps
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-hour-alone")
def test_approval_rejects_changed_inputs(work, fixtures, monkeypatch, capsys):
    root = before_launch(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    guide = root / "docs/guide.md"
    guide.write_text(fixtures["island-guide-with-hour-alone"], encoding="utf-8")
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 1
    assert "approval inputs changed" in capsys.readouterr().out
    assert dict(dd.read_design(root / DESIGN)[1])["Status"] == "in-progress"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--free-design", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_direction_precedes_legacy_resolution(work, fixtures, monkeypatch):
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    prior = ev.records_read
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    with monkeypatch.context() as blocked:
        blocked.setattr(ev, "records_read", lambda body, key="Records": [[]] if key == "Reliances" else prior(body, key))
        blocked.setattr(ev, "values_of", lambda item: {})
        assert acted(blocked, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
        assert dict(ev.read_design(path)[1])["Status"] == "directed"
        assert ev.continuation(path)["blocks"]
    assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_mirror_blocks_stale_plan_writes(work, fixtures, monkeypatch):
    from design_documents import _with_entry
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    ev.history_path(path).unlink()
    with pytest.raises(ValueError, match="stale write"):
        _with_entry.write_design(path, original.decode(), "stale")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_direction_ends_only_plan_decisions(work, fixtures, monkeypatch):
    from design_documents import _review_launches
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    entries = ev.log_entries(ev.effective_text(path))
    authority, = [entry for entry in entries if entry[0] == "apply-authorized"]
    launches = _review_launches.Launches(design=path)
    launches.acknowledged.update(plan="independent-review-1", result="post-apply-review-1")
    launches.read([], authority)
    assert launches.acknowledged == {"result": "post-apply-review-1"}


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_direction_during_receipt_publication(work, fixtures, monkeypatch):
    import design_evidence as ev
    from design_documents import _dependencies, _validation
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    folder = ev.validation_folder(path)
    logged, = [p for p in folder.glob("*.recorded") if p.is_file()]
    logged = logged.rename(logged.with_suffix(".pending"))
    for key, outcome in (("first", "failed"), ("late", "passed"), ("unknown", None)):
        ev.save_attempt(folder / (key + ".pending"), dict(purpose="approval", **({"outcome": outcome} if outcome else {})))
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    assert _validation.reconcile_attempt(path, logged)
    assert not _validation.reconcile_attempt(path, folder / "late.pending")
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--show-validation", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--show-validation")
@reading_steps
def test_validation_display_distinguishes_late_receipts(work, fixtures, monkeypatch, capsys):
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    original = path.read_bytes()
    folder = ev.validation_folder(path)
    logged, = [p for p in folder.glob("*.recorded") if p.is_file()]
    logged = logged.rename(logged.with_suffix(".pending"))
    for key, outcome in (("first", "failed"), ("late", "passed"), ("unknown", None)):
        ev.save_attempt(folder / (key + ".pending"), dict(purpose="approval", **({"outcome": outcome} if outcome else {})))
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_validation, DESIGN) == 0
    shown = capsys.readouterr().out
    assert "failed validation: first" in shown and "interrupted validation: unknown" in shown
    assert "late success without validation credit: late" in shown and logged.stem not in shown
    assert path.read_bytes() == original


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--direct-apply", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_concurrent_directions_in_both_skills(work, fixtures, monkeypatch):
    import concurrent.futures
    import design_evidence as ev
    from design_documents import _dependencies
    root = before_launch(work, fixtures, monkeypatch)
    paths = [root / DESIGN, root / ".ai/plans/implement-specs/other.md"]
    paths[1].parent.mkdir(parents=True, exist_ok=True)
    paths[1].write_bytes(paths[0].read_bytes())
    before = [p.read_bytes() for p in paths]
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    with concurrent.futures.ThreadPoolExecutor(2) as workers:
        assert list(workers.map(_dependencies.direct_apply, [[str(p), "apply"] for p in paths])) == [0, 0]
    assert sorted(dict(ev.read_design(p)[1])["Status"] for p in paths) == ["applying", "directed"]
    assert [p.read_bytes() for p in paths] == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
def test_late_issue_requires_another_reading_before_acceptance():
    from design_documents import _applied_history
    issue = ("late.md", "missing-result")
    events = [("applied-reading", "start-1", "self-review-1", []),
              ("settlement", ("post-apply-review-1", [issue]), None, []),
              ("self-review", ("self-review-1", []), "start-1", [])]
    accept = ("approval", "result-reviewed-1", None, [])
    with pytest.raises(ValueError, match="unresolved applied issues"):
        _applied_history.replay_apply(set(), None, events + [accept], DESIGN, [])
    check = {"Check": "post-apply-review-1--1", "Kind": "applied issue",
             "Places Checked": dd.cite((DESIGN, "Design Log Entries", "Entry: post-apply-review-1")),
             "Result": "verified the missing result now appears"}
    events += [("applied-reading", "start-2", "self-review-2", []),
               ("self-review", ("self-review-2", []), "start-2", [check])]
    assert not _applied_history.replay_apply(set(), None, events + [accept], DESIGN, [])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
@pytest.mark.parametrize("during", [False, True])
def test_a_second_settlement_reopens_a_verified_issue(during):
    from design_documents import _applied_history
    issue = ("late.md", "missing-result")
    events = [("settlement", ("post-apply-review-1", [issue]), None, [])]
    check = {"Check": "post-apply-review-1--1", "Kind": "applied issue",
             "Places Checked": dd.cite((DESIGN, "Design Log Entries", "Entry: post-apply-review-1")),
             "Result": "verified the missing result now appears"}
    events += [("applied-reading", "start-2", "self-review-2", []),
               ("self-review", ("self-review-2", []), "start-2", [check])]
    events.insert(len(events) - int(during), ("settlement", ("post-apply-review-2", [issue]), None, []))
    assert _applied_history.replay_apply(set(), None, events, DESIGN, []) == {issue}


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--stamp-design", "--direct-apply", "--log-entry", "--check-design", "--stamp-settled-report")
@pytest.mark.passes("--direct-apply")
@reading_steps
def test_archive_keeps_the_approved_proof_after_interruption(work, fixtures, monkeypatch):
    import design_evidence as ev
    from design_documents import _dependencies, _archive, _with_entry
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    text = ev.effective_text(path)
    _with_entry.write_design(path, text, _dependencies.with_status(text, "complete"))
    # Simulate an interruption after part of the working evidence has gone.
    # The archive action's separate readiness check is exercised by test_archiving.
    folder = ev.design_folder(path)
    saved = _archive.checked_copy(path, folder)
    next((folder / "research").glob("*.json")).unlink()
    assert _archive.checked_copy(path, folder) == saved


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--stamp-design", "--direct-apply", "--show-validation", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--show-validation")
@reading_steps
def test_validation_display_reads_archived_evidence(work, fixtures, monkeypatch, capsys):
    import design_evidence as ev
    from design_documents import _dependencies, _archive, _with_entry
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    text = ev.effective_text(path)
    _with_entry.write_design(path, text, _dependencies.with_status(text, "complete"))
    # The archive action's separate readiness check is exercised by test_archiving.
    folder = ev.design_folder(path)
    _archive.checked_copy(path, folder)
    archived = path.parent / "archive" / path.name
    archived.parent.mkdir(exist_ok=True)
    path.rename(archived)
    assert archived.read_bytes() == original
    assert acted(monkeypatch, root, dd.show_validation, str(archived)) == 0
    assert "validated" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--stamp-design", "--direct-apply", "--show-validation", "--check-design", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--show-validation")
@reading_steps
def test_validation_display_rejects_lost_archived_evidence(work, fixtures, monkeypatch, capsys):
    import design_evidence as ev
    from design_documents import _dependencies, _archive, _with_entry
    root = before_launch(work, fixtures, monkeypatch)
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "plan-approval", "Approval=approved"]) == 0
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0
    original = path.read_bytes()
    monkeypatch.setattr(ev, "uncommitted_changes", lambda root: [])
    assert acted(monkeypatch, root, _dependencies.direct_apply, [DESIGN, "apply"]) == 0
    text = ev.effective_text(path)
    _with_entry.write_design(path, text, _dependencies.with_status(text, "complete"))
    # The archive action's separate readiness check is exercised by test_archiving.
    folder = ev.design_folder(path)
    _archive.checked_copy(path, folder)
    archived = path.parent / "archive" / path.name
    archived.parent.mkdir(exist_ok=True)
    path.rename(archived)
    assert archived.read_bytes() == original
    kept = ev.history_path(archived).parent / "evidence"
    next((kept / "research").glob("*.json")).unlink()
    assert acted(monkeypatch, root, dd.show_validation, str(archived)) == 1
    assert "missing or changed archived evidence" in capsys.readouterr().out

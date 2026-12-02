"""--check-self-review: a post-apply review starts, the first round or a further one, only once the log, after its last
apply entry, holds a self-review whose report's stamp is current with the applied work as it stands. Most projects are
a ferry design applied to the guide, with the guide's set of tests, committed, then the guide changed and the
self-review's report given; a further round's is a design whose log holds a post-apply round and a pass."""
import pytest

from design_script_set import DESIGN, TEST_SET_READS, NAME, REPORTS, acted, applied_evidence, committed, design_documents as dd, make_test_set, project

APPLIED_READS = list(TEST_SET_READS) + [pytest.mark.reads("design-script-ferry.md", "island-guide"),
                                        pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry"),
                                        pytest.mark.reads("design-script-test-sets.md", "guide-set-tests"),
                                        pytest.mark.reads("design-script-designs.md", "ferry-design-applying"),
                                        pytest.mark.reads("audit-case-evidence.md", "ferry-guide-review", "ferry-guide-assignment")]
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


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@reading_the_applied_work
def test_review_starts_after_a_self_review_current_with_the_applied_work(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    before = (root / DESIGN).read_bytes()
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out and (root / DESIGN).read_bytes() == before


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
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


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@reading_the_applied_work
def test_review_start_is_refused_where_the_work_changed_after_its_self_review(fixtures, work, monkeypatch, capsys):
    root = self_reviewed(work, fixtures, monkeypatch)
    project(work, fixtures, {"island-guide": "docs/guide.md"})
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "the applied work changed after its last self-review, self-review-" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", ROUND)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_further_round_starts_after_the_pass_proving_its_fixes(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, monkeypatch, stale=[SELF])
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 0
    assert "== check-self-review %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]
@pytest.mark.action("--check-self-review")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", ROUND)
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_further_round_is_refused_where_the_work_changed_after_its_pass(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, monkeypatch, stale=[PASS])
    assert acted(monkeypatch, root, dd.check_self_review, DESIGN) == 1
    assert "the applied work changed after its last self-review, self-review-2" in capsys.readouterr().out

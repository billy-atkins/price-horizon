"""Select affected passages and pairs after a change."""
import pytest
import design_evidence
from audit_set import audit_run, project, spec_text
import audit_selection
import design_documents
import project_files
import source_text
from audit_set import (
    HOME, KEY, NEAP, PAIRS, READS, REPORT, RULE, SPRING, SUMMARY, answer, changed_since_a_commit, committed,
    keys, neaps_changed, started, tides,
)
STATIONS = dict(PAIRS, **{"tide-station-stack": "specs/application/technical/stack.md",
                          "tide-clock-before": "stations/quay/gauge.py"})
STATION_READS = ("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-station-stack",
                 "tide-clock-before", "tide-helper")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*STATION_READS)
def test_an_exclusion_link_does_not_make_its_target_an_audit_input(work, fixtures, monkeypatch):
    root = project(work, fixtures, STATIONS)
    revision = design_evidence.evidence_revision(root)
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


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
@pytest.mark.reads(*STATION_READS)
@pytest.mark.parametrize("tracked", [True, False], ids=["version-control", "none"])
def test_a_file_the_stack_excludes_is_served_and_is_no_file_of_the_project(work, fixtures, monkeypatch, tracked):
    root, _, kept, omitted = station_files(work, fixtures)
    if not tracked:
        monkeypatch.setattr(source_text, "file_inventory", lambda root: (None, None))
    served, listed = project_files.project_paths(root)
    assert omitted <= served and kept <= served & listed and not omitted & listed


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
HARBOR_PROJECT = dict(PAIRS, **{
    "tide-product-index-of-a-folder": "specs/index.md", "tide-harbor-folder-index": "specs/harbor/index.md",
    "tide-product-harbor": HARBOR, "tide-product-overview": OVERVIEW})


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

    monkeypatch.setattr(audit_selection, "search_result", match)
    monkeypatch.setattr(audit_selection, "judgments", discover)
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

MOORINGS = HARBOR + " § Moorings"
TWO_SECTIONS = dict(HARBOR_PROJECT, **{"tide-product-harbor-of-two-sections": HARBOR})
del TWO_SECTIONS["tide-product-harbor"]
HARBOR_READS = ("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-product-index-of-a-folder",
                "tide-harbor-folder-index", "tide-product-harbor-of-two-sections", "tide-product-overview")


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-product-harbor-moorings-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-summaries-satisfied")
def test_a_satisfied_answer_on_a_file_whole_is_kept_for_each_unit_so_a_later_change_owes_its_units_alone(work, fixtures):
    root = project(work, fixtures, TWO_SECTIONS)
    run, shares = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", include=["architecture"])
    for share in shares:
        answer(root, share, fixtures["tide-answers-summaries-satisfied"])
    assert run.join() == [] and run.data["unanswered"] == {}
    (root / HARBOR).write_text(fixtures["tide-product-harbor-moorings-changed"], encoding="utf-8", newline="\n")
    later, shares = audit_run.start(root, ".ai/tmp/audit-specs/later.md", spec_text.run_sub_scopes(), depth="deep", include=["architecture"])
    assert keys(shares) == [f"{SUMMARY} | {MOORINGS} -> {OVERVIEW}"]


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-product-harbor-moorings-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-summaries-satisfied")
def test_a_satisfied_answer_on_a_file_changed_since_its_share_was_packed_is_kept_for_no_unit(work, fixtures):
    root = project(work, fixtures, TWO_SECTIONS)
    run, shares = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", include=["architecture"])
    for share in shares:
        answer(root, share, fixtures["tide-answers-summaries-satisfied"])
    (root / HARBOR).write_text(fixtures["tide-product-harbor-moorings-changed"], encoding="utf-8", newline="\n")
    # no reader saw the changed section, so the file is owed whole again
    with pytest.raises(ValueError, match="files changed since packing"):
        audit_run.Run(root, root / REPORT).join()
    assert not audit_run.load(run.store_file)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-product-index-of-a-folder",
                   "tide-harbor-folder-index", "tide-product-harbor", "tide-product-overview")
@pytest.mark.parametrize("extras", [(), ("architecture",), ("index-descriptions",),
                                    ("architecture", "index-descriptions"), None])
def test_release_comparisons_are_independent_and_keep_the_same_files(work, fixtures, extras):
    root = project(work, fixtures, HARBOR_PROJECT)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep" if extras != () else None,
                             include=extras or (), all_options=extras is None)
    listed = list(run.data["judgments"].values())
    assert set(HARBOR_PROJECT.values()) <= set(run.data["files"])
    assert ([SUMMARY, HARBOR, OVERVIEW] in listed) == (extras is None or "architecture" in extras)
    indexes = [row for row in listed if row[0] == "Index descriptions"]
    if extras is None or "index-descriptions" in extras:
        assert ["Index descriptions", HARBOR, "specs/harbor/index.md row `posting.md`"] in indexes
        assert ["Index descriptions", "specs/harbor/index.md", "specs/index.md row `harbor/`"] in indexes
    else:
        assert not indexes


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-product-index-of-a-folder",
                   "tide-harbor-folder-index", "tide-product-harbor", "tide-product-overview", "tide-product-overview-posting-changed")
def test_a_targeted_run_skips_release_comparisons_even_when_the_overview_changed(work, fixtures):
    root = project(work, fixtures, HARBOR_PROJECT)
    base = committed(root)
    (root / OVERVIEW).write_text(fixtures["tide-product-overview-posting-changed"], encoding="utf-8", newline="\n")
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    assert not run.data["judgments"]
    assert run.data["selection"]["excluded"] == ["architecture", "index-descriptions"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-product-harbor-moorings-changed")
def test_targeted_verification_rechecks_only_the_reported_overview_pair(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, TWO_SECTIONS, "tide-product-harbor-moorings-changed", HARBOR)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    assert not run.data["judgments"]
    subjects = [SUMMARY, HARBOR, OVERVIEW]
    previous = {"subjects": subjects, "key": audit_run.key_of(*subjects)}
    verified = audit_run.judgments(root, audit_run.Texts(root), spec_text.run_sub_scopes(), base,
                                   repairs=[previous])[0]
    assert set(verified) == {previous["key"]}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-harbor-folder-index-posting-row-rewritten")
def test_a_targeted_run_owes_no_summary_judgment_for_a_rewritten_index_row(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, TWO_SECTIONS, "tide-harbor-folder-index-posting-row-rewritten",
                                        "specs/harbor/index.md")
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    assert not run.data["judgments"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*HARBOR_READS)
@pytest.mark.reads("audit-run.md", "tide-harbor-folder-index-posting-row-rewritten", "tide-product-harbor-moorings-changed")
def test_rewriting_a_section_and_its_index_entry_owes_no_release_comparisons(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, TWO_SECTIONS, "tide-harbor-folder-index-posting-row-rewritten",
                                        "specs/harbor/index.md")
    (root / HARBOR).write_text(fixtures["tide-product-harbor-moorings-changed"], encoding="utf-8", newline="\n")
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    listed = list(run.data["judgments"].values())
    assert listed == []

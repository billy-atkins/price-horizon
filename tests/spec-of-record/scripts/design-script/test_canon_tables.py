"""The design script's readings of a table of the canon: a table found by the Reference Key it declares, wherever its
columns and its section's other tables stand, a table its section does not hold stopping the script, and the values a
table writes in backticks read bare; and a Spec of Record address whose key holds a backtick read and written as the canon has it."""
import pytest

from design_script_set import design_documents as dd, project
import search
import record_types
import spec_text


@pytest.mark.parametrize("key, column, held", [
    pytest.param(key, column, held, marks=pytest.mark.reads("design-script-record-parts.md", key))
    for key, column, held in [
        ("triages-under-a-table-of-ferries", "Triage", ["folded in", "open"]),
        ("scopes-and-impacts-written-last", "Scope", ["`north`", "`south`"]),
        ("scopes-and-impacts-written-last", "Impact", ["`moves`", "`none`"]),
    ]
])
def test_a_table_is_found_by_its_reference_key_wherever_its_column_and_the_other_tables_stand(fixtures, key, column, held):
    header, rows = record_types.table_holding(fixtures[key], column)
    assert header[0] == column and [row[0] for row in rows] == held


@pytest.mark.parametrize("key, path, code, held", [
    pytest.param(key, path, code, held, marks=pytest.mark.reads("design-script-pages.md", key))
    for key, path, code, held in [
        ("ferry-reading-units-one-reading-a-change", "semantic-check-methods/reading-units.md", False, {"Finished style"}),
        ("ferry-code-checks-one-reading-a-change", "code-reading-checks.md", True, {"Revise, Never Patch"}),
    ]
])
def test_a_check_reading_a_change_is_the_one_its_column_marks(fixtures, work, key, path, code, held):
    root = project(work, fixtures, {key: "specs/methodology/" + path})
    assert dd.change_reading_checks(root, code) == held and dd.change_reading_checks(root, not code) == set()


METHODS = "specs/methodology/semantic-check-methods/"


def as_a_commit(work, held):
    """-> a commit's tree holding each text given at its path."""
    blobs = {path: text.encode() for path, text in held.items()}
    dirs = {""} | {path.rsplit("/", i)[0] for path in held for i in range(1, path.count("/") + 1)}
    return spec_text.CommitTree(work, "HEAD", store={"files": {path: path for path in held}, "dirs": dirs, "blobs": blobs})


@pytest.mark.reads("design-script-pages.md", "ferry-reading-units-before-the-column", "ferry-method-reading-a-change",
                   "ferry-code-checks-before-the-column")
def test_a_commit_made_before_the_column_is_read_by_what_it_said(fixtures, work):
    placed = {"ferry-reading-units-before-the-column": METHODS + "reading-units.md",
              "ferry-method-reading-a-change": METHODS + "finished-style.md",
              "ferry-code-checks-before-the-column": "specs/methodology/code-reading-checks.md"}
    tree = as_a_commit(work, {path: fixtures[key] for key, path in placed.items()})
    assert dd.change_reading_checks(tree, False) == {"Finished style"} and dd.change_reading_checks(tree, True) == {"Revise, Never Patch"}
    root = project(work, fixtures, placed)
    assert dd.change_reading_checks(root, False) == set() == dd.change_reading_checks(root, True)


@pytest.mark.reads("design-script-pages.md", "ferry-residue-in-a-table")
def test_a_commit_s_residue_patterns_are_read_from_the_table_it_held(fixtures, work):
    import spec_checks
    held = "ferry-residue-in-a-table"
    pattern = spec_checks.style_phrases(as_a_commit(work, {spec_checks.FINISHED_STYLE_FILE: fixtures[held]}))
    assert pattern.search("It runs for the season, daily.") and not pattern.search("It states the hours.")
    assert spec_checks.style_phrases(project(work, fixtures, {held: spec_checks.FINISHED_STYLE_FILE})) is None


@pytest.mark.parametrize("columns", [["Ferry"], ["Triage", "Ferry"]], ids=["no-table-of-its-key", "no-column-beside-its-key"])
def test_a_canon_section_holding_no_such_table_stops_the_script(columns):
    with pytest.raises(dd.CanonTableError, match="holds no table of " + ", ".join(columns)):
        dd.canon_table(dd.TRIAGES_HOME, *columns)


def test_each_question_of_an_audits_sub_scopes_is_read_with_the_leaf_it_asks_of():
    _, _, conditions, _, asks = dd.audit_choice_table()
    assert set(asks) == set(conditions) and asks["Other files changed?"] == "other"


@pytest.mark.reads("design-script-record-parts.md", "audit-sub-scopes-asked-in-other-words")
def test_a_question_of_an_audits_sub_scopes_naming_no_leaf_the_script_reads_stops_it(fixtures, monkeypatch):
    monkeypatch.setattr(spec_text, "canon_texts", lambda: {dd.AUDIT_CHOICE_HOME[0]: fixtures["audit-sub-scopes-asked-in-other-words"]})
    with pytest.raises(dd.CanonTableError, match="the question of Documentation changed\\? names no leaf"):
        dd.audit_choice_table()


def test_an_audits_sub_scopes_given_by_no_table_stop_the_script(monkeypatch):
    monkeypatch.setattr(spec_text, "canon_texts", lambda: {})
    with pytest.raises(dd.CanonTableError, match="holds no Decision Table"):
        dd.audit_choice_table()


def test_the_scopes_a_design_declares_are_read_from_the_canon_bare():
    scopes = dd.declared_scopes()
    assert "documentation" in scopes and not any("`" in scope for scope in scopes)


def test_the_impacts_are_read_from_the_canon_bare():
    impacts, problems = dd.impact_members()
    assert {"changes", "none"} <= set(impacts) and not any("`" in impact for impact in impacts) and problems == []


@pytest.mark.parametrize("written, read", [
    ("``docs/guide.md § Tides [Code: `10:30`]``", ("docs/guide.md", "Tides", "Code: `10:30`")),
    ("`docs/guide.md § Tides`, `docs/guide.md § Fares`", None),
])
def test_a_citation_whose_key_holds_a_backtick_is_read_and_written_as_the_canon_has_it(written, read):
    assert dd.place_of(written) == read and (read is None or dd.cite(read) == written)


def test_a_citing_place_whose_own_heading_holds_the_word_cites_is_kept(monkeypatch):
    import search._clients as clients
    place = "`docs/guide.md § What A Page Cites` line 3 cites ``docs/tides.md § Tides [Code: `T1`]``"
    odd = "`docs/guide.md § A page cites now` line 5 cites `docs/tides.md § Tides`"

    class Engine:
        def cited_sections(self):
            return search.Result("cited sections", "every place cited", [], "", "complete", [place, odd])

        def close(self):
            pass
    monkeypatch.setattr(clients, "search_of", lambda root: Engine())
    assert dd.citing_places(None) == [("docs/guide.md", 3, "docs/tides.md", "Tides"), ("docs/guide.md", 5, "docs/tides.md", "Tides")]

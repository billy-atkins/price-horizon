"""The design script's readings of a table of the canon: a table found by the Reference Key it declares, wherever its
columns and its section's other tables stand, a table its section does not hold stopping the script, and the values a
table writes in backticks read bare; and a citation whose key holds a backtick read and written as the canon has it."""
import pytest

from design_script_set import design_documents as dd


@pytest.mark.parametrize("key, column, held", [
    pytest.param(key, column, held, marks=pytest.mark.reads("design-script-record-parts.md", key))
    for key, column, held in [
        ("triages-under-a-table-of-ferries", "Triage", ["folded in", "open"]),
        ("scopes-and-impacts-written-last", "Scope", ["`north`", "`south`"]),
        ("scopes-and-impacts-written-last", "Impact", ["`moves`", "`none`"]),
    ]
])
def test_a_table_is_found_by_its_reference_key_wherever_its_column_and_the_other_tables_stand(fixtures, key, column, held):
    header, rows = dd.record_types.table_holding(fixtures[key], column)
    assert header[0] == column and [row[0] for row in rows] == held


@pytest.mark.parametrize("columns", [["Ferry"], ["Triage", "Ferry"]], ids=["no-table-of-its-key", "no-column-beside-its-key"])
def test_a_canon_section_holding_no_such_table_stops_the_script(columns):
    with pytest.raises(dd.CanonTableError, match="holds no table of " + ", ".join(columns)):
        dd.canon_table(dd.TRIAGES_HOME, *columns)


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
    import search
    place = "`docs/guide.md § What A Page Cites` line 3 cites ``docs/tides.md § Tides [Code: `T1`]``"
    odd = "`docs/guide.md § A page cites now` line 5 cites `docs/tides.md § Tides`"

    class Engine:
        def cited_sections(self):
            return search.Result("cited sections", "every place cited", [], "", "complete", [place, odd])

        def close(self):
            pass
    monkeypatch.setattr(search, "search_of", lambda root: Engine())
    assert dd.citing_places(None) == [("docs/guide.md", 3, "docs/tides.md", "Tides"), ("docs/guide.md", 5, "docs/tides.md", "Tides")]

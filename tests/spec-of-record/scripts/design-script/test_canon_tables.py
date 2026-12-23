"""The design script's readings of a table of the canon: found by the Reference Key it declares, wherever its columns
and its section's other tables stand, and a table gone from its section stopping the script; and a citation whose key
holds a backtick read and written as the canon has it."""
import pytest

from design_script_set import design_documents as dd


@pytest.mark.reads("design-script-record-parts.md", "triages-under-a-table-of-ferries")
def test_a_canon_table_is_found_by_its_reference_key_wherever_its_column_stands(fixtures, monkeypatch):
    monkeypatch.setattr(dd, "declaration", lambda home: (fixtures["triages-under-a-table-of-ferries"], home[0]))
    assert dd.triages() == ("folded in", "open")


def test_a_canon_table_gone_from_its_section_stops_the_script(monkeypatch):
    monkeypatch.setattr(dd, "declaration", lambda home: ("The table moved.", home[0]))
    with pytest.raises(dd.CanonTableError, match="holds no table of Triage"):
        dd.triages()
    with pytest.raises(dd.CanonTableError, match="holds no table of Part, Heading, Required, Holds"):
        dd.report_parts()


@pytest.mark.parametrize("written, read", [
    ("``docs/guide.md § Tides [Code: `10:30`]``", ("docs/guide.md", "Tides", "Code: `10:30`")),
    ("`docs/guide.md § Tides`, `docs/guide.md § Fares`", None),
])
def test_a_citation_whose_key_holds_a_backtick_is_read_and_written_as_the_canon_has_it(written, read):
    assert dd.place_of(written) == read and (read is None or dd.cite(read) == written)


@pytest.mark.reads("design-script-record-parts.md", "scopes-and-impacts-written-last")
def test_the_scopes_and_the_impacts_are_read_from_the_column_their_reference_key_names(fixtures, monkeypatch):
    monkeypatch.setattr(dd, "declaration", lambda home: (fixtures["scopes-and-impacts-written-last"], home[0]))
    assert dd.declared_scopes() == ["north", "south"] and dd.impact_members() == (("moves", "none"), [])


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

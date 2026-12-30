"""Each language the search claims a structure of, read from an example. A language whose reader this machine lacks is
held to the gap it owes instead, its case marked as one that reports, and no grammar is fetched."""
import json
import warnings

import pytest

from search_set import line_holding, project, reader_missing, search
import search._parsers as search_parsers
import search._references as search_references
import design_documents

READS = "search-corpus-code.md"
GAPS = ("ptx", "jinja2")

# each structure's name in the six examples read through an index, with the unit holding it and its line there. The
# name Fake stands in their strings and comments alone.
INDEXED = {
    "python": ("ledger-python", "py", {"defines": ("Ledger", "Ledger", 11), "calls": ("append_entry", "Ledger.post", 15),
                                       "references": ("append_entry", "Ledger.post", 15), "constructs": ("Receipt", "Ledger.post", 14),
                                       "extends": ("Base", "Ledger", 11)}),
    "typescript": ("ledger-typescript", "ts", {"defines": ("Ledger", "Ledger", 8), "calls": ("appendEntry", "Ledger.post", 12),
                                               "references": ("appendEntry", "Ledger.post", 12), "constructs": ("Receipt", "Ledger.post", 11),
                                               "extends": ("Base", "Ledger", 8), "implements": ("Auditable", "Ledger", 8)}),
    "csharp": ("ledger-csharp", "cs", {"defines": ("Ledger", "Ledger", 6), "calls": ("AppendEntry", "Ledger.Post", 12),
                                       "references": ("AppendEntry", "Ledger.Post", 12), "constructs": ("Receipt", "Ledger.Post", 11),
                                       "extends": ("Base", "Ledger", 6), "implements": ("IAuditable", "Ledger", 6)}),
    "javascript": ("ledger-js", "js", {"defines": ("Ledger", "Ledger", 1), "calls": ("appendEntry", "Ledger.post", 1),
                                       "references": ("appendEntry", "Ledger.post", 1), "constructs": ("Receipt", "Ledger.post", 1),
                                       "extends": ("Base", "Ledger", 1)}),
    "tsx": ("ledger-tsx", "tsx", {"defines": ("Store", "Store", 3), "calls": ("post", "Ledger", 1), "references": ("post", "Ledger", 1),
                                  "constructs": ("Receipt", "Store.save", 3), "extends": ("Base", "Store", 3),
                                  "implements": ("Auditable", "Store", 3)}),
    "go": ("ledger-go", "go", {"defines": ("Post", "Ledger.Post", 3), "calls": ("appendEntry", "Ledger.Post", 3),
                               "references": ("appendEntry", "Ledger.Post", 3), "constructs": ("Receipt", "Ledger.Post", 3)}),
}
CLAIMED = sorted({*INDEXED, *GAPS, *search.TAGGED_CALLS, *search.TAGGED_REFERENCES, *search.RELATIONS})
MISSING = {language for language in CLAIMED if reader_missing(language)}
if MISSING:
    warnings.warn("%d of %d languages have no reader here: their examples are unverified" % (len(MISSING), len(CLAIMED)))


def way(language):
    """-> the mark of a language's case: reporting where its reader is missing, passing where it is not."""
    return pytest.mark.reports if language in MISSING else pytest.mark.passes


def case(language, *rest, marks=()):
    """-> a case of a language, marked by whether its reader is missing."""
    return pytest.param(language, *rest, id="-".join((language, *rest)), marks=[way(language), *marks])


def example(fixtures, key, language):
    """-> the one example a list holds of a language, without the language's name."""
    row, = [row for row in json.loads(fixtures[key]) if row[0] == language]
    return row[1:]


def read(language, source):
    """-> (units, facts, note) the search reads from a source."""
    return search.read_units(source, "sample", language)[:3]


def only_a_gap(language, facts, note):
    """-> whether a language's reader is missing here, its reading then checked to hold no fact and to say so."""
    if language not in MISSING:
        return False
    assert "parser unavailable" in note and not facts
    return True


@pytest.mark.reads(READS, "catalog-calls", "catalog-relations", "catalog-references")
def test_every_language_a_structure_is_claimed_of_has_an_example(fixtures):
    held = {key: sorted(row[0] for row in json.loads(fixtures[key])) for key in ("catalog-calls", "catalog-relations", "catalog-references")}
    assert held == {"catalog-calls": sorted(search.TAGGED_CALLS), "catalog-relations": sorted(search.RELATIONS),
                    "catalog-references": sorted(search.TAGGED_REFERENCES)}


@pytest.mark.action("--show-code-structure")
@pytest.mark.parametrize("language, structure", [
    case(language, structure, marks=[pytest.mark.reads(READS, key)]) for language, (key, _, held) in INDEXED.items() for structure in held])
def test_a_structure_is_found_at_the_unit_holding_it_and_never_in_a_comment_or_a_string(shared, fixtures, language, structure):
    key, extension, held = INDEXED[language]
    path = "code/sample." + extension
    index = shared.once(language, lambda: shared.opened(project(shared.folder / language, fixtures, {key: path}), cover=[path],
                                                        scratch=shared.folder / (language + "-index")))
    name, unit, line = held[structure]
    result = index.code_structure(structure, name)
    if language in MISSING:
        assert result.coverage[0][:3] == [path, language, structure] and not result.places
        return
    found = [(place.first, note.split(": the unit ")[1].strip("`")) for place, note in zip(result.places, result.notes)]
    assert result.coverage == "verified"
    assert (line, unit) in found and (structure == "references" or len(found) == 1)
    assert not index.code_structure(structure, "Fake").places


@pytest.mark.action("--show-code-structure")
@pytest.mark.reads(READS, "catalog-calls")
@pytest.mark.parametrize("language", [case(language) for language in sorted(search.TAGGED_CALLS)])
def test_a_language_whose_calls_are_claimed_gives_its_declaration_and_its_call(fixtures, language):
    owner, first, last, at, source, *names = example(fixtures, "catalog-calls", language)
    declaration, call, defined = names or ("post", "appendEntry", first)
    units, facts, note = read(language, source)
    if only_a_gap(language, facts, note):
        return
    assert [search.operation_gap(language, op, note) for op in ("defines", "calls", "references")] == ["", "", ""]
    assert (owner, first, last) in {(u[0], *u[2:]) for u in units}
    assert {("defines", declaration, owner, defined), ("calls", call, owner, at), ("references", call, owner, at)} <= set(facts)
    assert not {("calls", declaration), ("defines", "Fake"), ("calls", "Fake"), ("references", "Fake")} & {f[:2] for f in facts}


@pytest.mark.action("--show-code-structure")
@pytest.mark.reads(READS, "catalog-references")
@pytest.mark.parametrize("language", [case(language) for language in sorted(search.TAGGED_REFERENCES)])
def test_a_language_whose_references_alone_are_claimed_gives_them_and_a_gap_for_its_calls(fixtures, language):
    declaration, owner, first, last, name, scope, at, source = example(fixtures, "catalog-references", language)
    units, facts, note = read(language, source)
    assert search.operation_gap(language, "calls", note)
    if only_a_gap(language, facts, note):
        return
    assert [search.operation_gap(language, op, note) for op in ("defines", "references")] == ["", ""]
    assert (owner, first, last) in {(u[0], *u[2:]) for u in units}
    assert {("defines", declaration, owner, first), ("references", name, scope, at)} <= set(facts)
    assert not {("defines", "Fake"), ("references", "Fake")} & {f[:2] for f in facts}


RELATED = {"constructs": ("Receipt", "Ledger.post", 1), "extends": ("Base", "Ledger", 2), "implements": ("Auditable", "Ledger", 3)}


@pytest.mark.action("--show-code-structure")
@pytest.mark.reads(READS, "catalog-relations")
@pytest.mark.parametrize("language, relation", [case(language, relation) for language, held in sorted(search.RELATIONS.items())
                                                for relation in sorted(held)])
def test_a_relation_claimed_of_a_language_is_found_at_the_unit_holding_it(fixtures, language, relation):
    held = example(fixtures, "catalog-relations", language)
    name, unit, line = RELATED[relation]
    _, facts, note = read(language, held[0])
    if only_a_gap(language, facts, note):
        return
    assert not search.operation_gap(language, relation, note)
    assert (relation, name, unit, held[line]) in facts and (relation, "Fake") not in {f[:2] for f in facts}


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@pytest.mark.reads(READS, "catalog-relations")
@pytest.mark.parametrize("language, relation", [pytest.param(language, relation, id=language + "-" + relation)
                                                for language, held in sorted(search.RELATIONS.items()) for relation in sorted(set(RELATED) - held)])
def test_a_relation_not_claimed_of_a_language_is_a_gap(fixtures, language, relation):
    held = example(fixtures, "catalog-relations", language)
    assert held[RELATED[relation][2]] is None
    assert search.operation_gap(language, relation, read(language, held[0])[2])


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@pytest.mark.reads(READS, "catalog-gaps")
@pytest.mark.parametrize("structure", ["defines", "calls", "references"])
@pytest.mark.parametrize("language", GAPS)
def test_a_language_misread_by_its_reader_is_a_gap(fixtures, language, structure):
    source, = example(fixtures, "catalog-gaps", language)
    assert search.operation_gap(language, structure, read(language, source)[2])


@pytest.mark.parametrize("language, structure", [("yaml", "defines"), ("markdown", "references"), ("lua", "constructs"), ("rust", "extends")])
def test_a_structure_no_example_shows_is_a_gap(language, structure):
    assert search.operation_gap(language, structure, search.TAG_LIMIT) == search.TAG_LIMIT


@pytest.mark.action("--show-code-structure")
@pytest.mark.parametrize("language, key, owner, callee, unit", [
    pytest.param(language, key, *rest, id=language, marks=[way(language), pytest.mark.reads(READS, key)]) for language, key, *rest in (
        ("tsx", "ledger-tsx", "Ledger", "post", ("function", 1, 1)),
        ("javascript", "ledger-js", "Ledger.post", "appendEntry", ("method", 1, 1)),
        ("go", "ledger-go", "Ledger.Post", "appendEntry", ("method", 3, 3)),
        ("python", "ledger-python-generic", "post", "append_entry", ("function", 1, 2)))])
def test_an_example_gives_the_kind_of_its_unit_and_its_call_once(fixtures, language, key, owner, callee, unit):
    source = fixtures[key]
    units, facts, note = read(language, source)
    if only_a_gap(language, facts, note):
        assert {held[1] for held in units} == {"file"}
        return
    assert not note and (owner, *unit) in units
    assert [row for row in facts if row[:2] == ("calls", callee)] == [("calls", callee, owner, line_holding(source, callee + "("))]
    assert ("defines", owner.split(".")[-1], owner) in {row[:3] for row in facts}


@pytest.mark.action("--show-code-structure")
@pytest.mark.reads(READS, "interpolated-call")
@pytest.mark.parametrize("language", [case(language) for language in ("javascript", "typescript", "tsx")])
def test_of_a_template_string_the_substitution_alone_gives_a_call(fixtures, language):
    _, facts, note = read(language, fixtures["interpolated-call"])
    if only_a_gap(language, facts, note):
        return
    assert not note and [fact for fact in facts if fact[0] == "calls"] == [("calls", "test", "hello", 1)]


@pytest.mark.reads(READS, "partial-declaration")
def test_a_damaged_declaration_is_read_with_a_gap(fixtures):
    units, _, note = read("typescript", fixtures["partial-declaration"])
    assert note and ("typescript" in MISSING or "Ledger" in {unit[0] for unit in units})


@pytest.mark.reads(READS, "partial-declaration")
def test_the_units_of_a_source_read_with_a_gap_cannot_be_verified(fixtures):
    with pytest.raises(ValueError, match="cannot verify enclosing units"):
        design_documents.text_units("sample.ts", fixtures["partial-declaration"])


@pytest.mark.parametrize("key, path, language", [
    pytest.param(key, path, language, marks=pytest.mark.reads(READS, key))
    for key, path, language in [("hcl-test-file", "infra/fares.tftest.hcl", "hcl"), ("hcl-comment-alone", "infra/fares.tf", "terraform")]])
def test_a_source_the_search_names_no_definition_in_is_one_unit_whole(fixtures, key, path, language):
    text = fixtures[key]
    if reader_missing(language):
        with pytest.raises(ValueError, match=f"cannot verify enclosing units: {language} parser unavailable"):
            design_documents.text_units(path, text)
        return
    units = design_documents.text_units(path, text)
    assert {unit: lines for unit, (_, lines) in units.items()} == {path: set(range(1, len(text.split("\n")) + 1))}


@pytest.mark.reads(READS, "hcl-test-file-damaged")
def test_a_damaged_source_naming_no_definition_is_refused(fixtures):
    why = "hcl parser unavailable" if reader_missing("hcl") else "its parser met text it could not read"
    with pytest.raises(ValueError, match="cannot verify enclosing units: " + why):
        design_documents.text_units("infra/fares.tftest.hcl", fixtures["hcl-test-file-damaged"])


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@pytest.mark.reads(READS, "ledger-python-generic")
def test_python_neither_of_its_readers_can_read_is_a_gap(fixtures, monkeypatch):
    def unavailable(name):
        raise RuntimeError("blocked")

    monkeypatch.setattr(search_parsers, "tree_sitter_parser", unavailable)
    monkeypatch.setattr(search_references, "read_python", lambda text, stem: ([], [], "unsupported syntax"))
    _, facts, note = read("python", fixtures["ledger-python-generic"])
    assert not facts and "syntax version" in note and "blocked" in note

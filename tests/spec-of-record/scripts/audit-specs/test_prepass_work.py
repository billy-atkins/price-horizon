"""Count repeated pre-pass work independently of wall time and machine load."""
from collections import Counter

import pytest

from audit_set import constructs, scope, spec_checks, spec_text
import citation_links
import project_files
import source_text


@pytest.mark.reads("audit-citation-links.md", "harbor-readme-citing-bare")
@pytest.mark.parametrize("key", [
    "harbor-readme-citing-bare",
    pytest.param("harbor-readme-citing-by-link", marks=pytest.mark.reads("audit-citation-links.md", "harbor-readme-citing-by-link")),
])
def test_stripping_an_ordinary_link_needs_no_block_parse(fixtures, monkeypatch, key):
    def unexpected(text):
        pytest.fail("reading blocks for a file without fences or front matter")

    monkeypatch.setattr(citation_links.reading, "lines", unexpected)
    assert citation_links.strip(fixtures[key]) == fixtures["harbor-readme-citing-bare"]


@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-citation-links.md", key))
    for key in ("harbor-citation-in-front-matter", "harbor-citation-in-a-quotation")
])
def test_only_the_live_citation_loses_its_link(fixtures, key):
    body = fixtures[key]
    lines = citation_links.strip(body).splitlines()
    assert lines[:4] == body.splitlines()[:4]
    assert lines[4:] == ["`docs/tides.md § Springs`"]


@pytest.mark.reads("audit-citation-links.md", "harbor-tides", "harbor-readme-citing-bare")
def test_unused_setup_text_needs_no_record_or_citation_scan(fixtures, monkeypatch):
    body = fixtures["harbor-tides"]
    canon = dict(spec_text.canon_texts(), **{"specs/tides.md": body})
    monkeypatch.setattr(project_files, "canon_texts", lambda: canon)

    def observe(fn):
        def read(text):
            assert text != body, "scanned a setup file without records, types or a keyed reference"
            return fn(text)
        return read

    for module in (source_text,):
        monkeypatch.setattr(module, "sections", observe(module.sections))
    found, warned, _ = constructs.run_checks({"README.md": fixtures["harbor-readme-citing-bare"]}, citations=True)
    assert not found and not warned


@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check", "bread-script-annotated-in-form")
def test_annotation_headings_are_read_once_even_for_an_unindexed_target(fixtures, monkeypatch):
    path = "specs/methodology/loaves.md"
    placed = scope(fixtures, {"registry-of-one-skill": "specs/methodology/skills/registered-skills.md",
                              "loaves-spec-of-a-script-check": path,
                              "bread-script-annotated-in-form": ".ai/skills/bake-bread/scripts/bake.py"})
    original = source_text.read
    reads = []

    def observe(file):
        if file.rel == path:
            reads.append(file)
        return original(file)

    monkeypatch.setattr(source_text, "read", observe)
    assert spec_checks.canon_spec_findings(placed) == []
    assert len(reads) == 1
    placed.text_of[path] = fixtures["loaves-spec-of-a-script-check"]
    placed.lineage[path] = source_text.lineages(placed.text_of[path])
    assert spec_checks.canon_spec_findings(placed) == []
    assert len(reads) == 1


@pytest.mark.reads("audit-run.md", "tide-guide")
def test_cross_file_checks_share_one_reading_per_body_per_run(fixtures, monkeypatch):
    body = fixtures["tide-guide"]
    counts = Counter()

    def observe(fn):
        def count(text):
            if text == body:
                counts[fn.__name__] += 1
            return fn(text)
        return count

    monkeypatch.setattr(source_text, "sections", observe(source_text.sections))
    monkeypatch.setattr(source_text, "strip_fences", observe(source_text.strip_fences))
    for attempt in (1, 2):
        found, warned, _ = constructs.run_checks({"docs/a.md": body, "docs/b.md": body})
        assert not found and not warned
        assert counts == {"sections": attempt, "strip_fences": attempt}


@pytest.mark.reads("audit-abbreviations.md", "index-of-a-bakery-application", "index-of-specs-holding-an-application",
                   "ovens-recording-dko", "proving-leaflet-abbreviated")
@pytest.mark.reads("audit-glossary.md", "bakery-glossary")
def test_abbreviations_do_not_scan_application_paths_for_each_line(fixtures, monkeypatch):
    placed = scope(fixtures, {"index-of-specs-holding-an-application": "specs/index.md",
                              "index-of-a-bakery-application": "specs/application/index.md",
                              "ovens-recording-dko": "specs/application/ovens.md",
                              "bakery-glossary": "specs/methodology/glossary/glossary.md",
                              "proving-leaflet-abbreviated": "docs/proving.md"})
    equals = source_text.CommitTree.__eq__
    comparisons = []

    def compare(left, right):
        if left.rel.startswith("specs/application/"):
            comparisons.append(left.rel)
        return equals(left, right)

    monkeypatch.setattr(source_text.CommitTree, "__eq__", compare)
    found = spec_checks.abbreviation_findings(placed)
    assert [(path, line) for _, path, line, _ in found] == [("docs/proving.md", 3)]
    assert not comparisons

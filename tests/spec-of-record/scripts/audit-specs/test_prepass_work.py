"""Count repeated pre-pass work independently of wall time and machine load."""
from collections import Counter

import pytest

from audit_set import constructs, scope, spec_checks, spec_text


@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check", "bread-script-annotated-in-form")
def test_annotation_headings_are_read_once_even_for_an_unindexed_target(fixtures, monkeypatch):
    path = "specs/methodology/loaves.md"
    placed = scope(fixtures, {"registry-of-one-skill": "specs/methodology/skills/registered-skills.md",
                              "loaves-spec-of-a-script-check": path,
                              "bread-script-annotated-in-form": ".ai/skills/bake-bread/scripts/bake.py"})
    original = spec_checks.read
    reads = []

    def observe(file):
        if file.rel == path:
            reads.append(file)
        return original(file)

    monkeypatch.setattr(spec_checks, "read", observe)
    assert spec_checks.canon_spec_findings(placed) == []
    assert len(reads) == 1
    placed.text_of[path] = fixtures["loaves-spec-of-a-script-check"]
    placed.lineage[path] = spec_text.lineages(placed.text_of[path])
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

    monkeypatch.setattr(spec_text, "sections", observe(spec_text.sections))
    monkeypatch.setattr(spec_text, "strip_fences", observe(spec_text.strip_fences))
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
    equals = spec_text.CommitTree.__eq__
    comparisons = []

    def compare(left, right):
        if left.rel.startswith("specs/application/"):
            comparisons.append(left.rel)
        return equals(left, right)

    monkeypatch.setattr(spec_text.CommitTree, "__eq__", compare)
    found = spec_checks.abbreviation_findings(placed)
    assert [(path, line) for _, path, line, _ in found] == [("docs/proving.md", 3)]
    assert not comparisons

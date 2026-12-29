"""Check constructs in the audit readings."""
import pytest
import design_evidence
from audit_set import CHECKS, GUIDE, LIMITS, METHOD, READS, REPORT, STYLE, audit_run, spec_text, tides


def construct_share(project_files, target, *spans):
    texts = audit_run.Texts(project_files)
    texts.held[GUIDE] = target.splitlines()
    held = audit_run.methods(project_files, texts)
    judgments = {f"J{n}": ["Construct choice and form", GUIDE + " lines " + span, ""]
                 for n, span in enumerate(spans, 1)}
    record = {"share": REPORT, "judgments": {j: (j, "") for j in judgments}}
    pieces, _, _, _ = audit_run.delivery(texts, {"judgments": judgments}, record, held)
    return "\n".join(pieces).split("=== The units and the places read with them")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
def test_prose_keeps_selection_without_the_unrelated_table_readings(project_files, fixtures):
    rules, _ = construct_share(project_files, fixtures["tide-construct-readings"], "1-3")
    assert "### Construct Selection" in rules and "## When to Use Which" in rules
    assert "### Construct Correctness" not in rules and "### Reading a Decision Table" not in rules


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
def test_a_changed_row_keeps_its_context_and_inherited_rules(project_files, fixtures):
    rules, evidence = construct_share(project_files, fixtures["tide-construct-readings"], "11")
    for section in ("Construct Selection", "Construct Correctness", "Reading a Basic Table", "Tabular Construct",
                    "Keyed Construct"):
        assert "### " + section + "\n" in rules
    assert "### Reading a Decision Table" not in rules and "### Reading a State Machine" not in rules
    assert "## Expressions" not in rules
    for text in ("**Reference Key:** Word", "| Word | Meaning |", "| Bell | trigger |", "| Ticket | guard |"):
        assert evidence.count(text) == 1
    assert "## Crossing" not in evidence


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
def test_mixed_targets_keep_both_readings_and_one_copy_of_their_common_rules(project_files, fixtures):
    rules, evidence = construct_share(project_files, fixtures["tide-construct-readings"], "11", "20")
    for section in ("Construct Correctness", "Reading a Basic Table", "Reading a Decision Table", "Ordered Construct"):
        assert rules.count("### " + section + "\n") == 1
    assert "## Expressions" in rules and "### Reading an Algorithm" not in rules
    assert "| false | - | wait |" in evidence and "| true | true | board |" in evidence


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-unknown")
def test_uncertain_construct_keeps_the_whole_method(project_files, fixtures):
    rules, _ = construct_share(project_files, fixtures["tide-construct-unknown"], "20")
    assert "### Reading a State Machine" in rules and "### Reading an Algorithm" in rules


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
@pytest.mark.parametrize("key, changed", [
    pytest.param(key, changed, marks=pytest.mark.reads("audit-run.md", key))
    for key, changed in [("tide-construct-condition", True), ("tide-construct-traveler", False)]
])
def test_an_answer_on_a_row_depends_on_the_rest_of_its_construct(project_files, fixtures, key, changed):
    def stamp(body):
        texts = audit_run.Texts(project_files)
        texts.held[GUIDE] = body.splitlines()
        return audit_run.fingerprint(texts, audit_run.methods(project_files, texts),
                                     "Construct choice and form", GUIDE + " lines 11", "")
    assert (stamp(fixtures["tide-construct-readings"]) != stamp(fixtures[key])) == changed


@pytest.fixture
def partitioned_table(project_files, fixtures):
    texts = audit_run.Texts(project_files)
    texts.held[GUIDE] = fixtures["tide-construct-readings"].splitlines()
    held = audit_run.methods(project_files, texts)
    data = {"judgments": {n: ["Construct choice and form", GUIDE + " lines " + n, ""] for n in ("11", "12")}}
    return texts, data, held


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
@pytest.mark.parametrize("rows, owner", [(["12", "11"], "11"), (["12"], "12")])
def test_partitioned_rows_have_one_whole_table_reader(partitioned_table, rows, owner):
    texts, data, _ = partitioned_table
    assert set(audit_run.whole_table_owners(texts, data, rows)) == {owner}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
@pytest.mark.parametrize("n", ["11", "12"])
def test_each_partition_keeps_the_header_and_only_the_owner_gets_the_whole_table(partitioned_table, n):
    texts, data, held = partitioned_table
    owners = audit_run.whole_table_owners(texts, data, ["12", "11"])
    record = {"share": REPORT, "judgments": {"J1": (n, "")},
              "whole tables": {"J1": owners[n]} if n in owners else {}}
    pieces, refs, _, _ = audit_run.delivery(texts, data, record, held)
    evidence = "\n".join(pieces).split("=== The units and the places read with them")[1]
    assert evidence.count("| Word | Meaning |") == 1
    assert evidence.count("| Ticket | guard |") == 1
    assert ("| Bell | trigger |" in evidence) == (n == "11")
    assert ("J1 covers the whole table" in "\n".join(refs)) == (n == "11")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-logs")
def test_a_separate_records_section_does_not_widen_a_prose_reading(project_files, fixtures):
    rules, _ = construct_share(project_files, fixtures["tide-construct-logs"], "1-3")
    assert "### Construct Selection" in rules and "### Reading a State Machine" not in rules


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-logs")
def test_a_records_section_keeps_the_whole_method(project_files, fixtures):
    text = fixtures["tide-construct-logs"]
    n = text.splitlines().index("**Records:**") + 1
    rules, _ = construct_share(project_files, text, str(n))
    assert "### Reading a State Machine" in rules


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-construct-readings")
def test_markdown_files_share_the_logic_table_only_within_one_snapshot(work, fixtures, monkeypatch):
    loads = []
    original = design_evidence.logic_constructs

    def counted():
        names = original()
        loads.append(names)
        return names

    monkeypatch.setattr(design_evidence, "logic_constructs", counted)
    body = fixtures["tide-construct-readings"].splitlines()
    for expected in (1, 2):
        texts = audit_run.Texts(work)
        assert texts.units_of("absent.md") == {}
        assert len(loads) == expected - 1
        for file in (GUIDE, STYLE):
            texts.held[file] = body
            units = texts.units_of(file)
            assert file + " § Terms [Word: Bell]" in units
            assert not any(name.startswith(file + " § Crossing [") for name in units)
            assert units[file + " § Crossing"][1] >= {20, 21, 22}
        assert len(loads) == expected


@pytest.mark.action("--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_report_setup_reads_only_indexed_canon_texts(work, fixtures, monkeypatch):
    root = tides(work, fixtures)
    import source_text
    from project_files import _fixtures, _scope_paths
    monkeypatch.setattr(source_text, "own_files", lambda: root)
    monkeypatch.setattr(_scope_paths, "canon_files", lambda base: [METHOD, CHECKS, LIMITS])
    monkeypatch.setattr(_fixtures, "md_files", lambda base: [base / CHECKS, base / GUIDE, base / METHOD])
    monkeypatch.setattr(spec_text.canon_texts, "held", {})
    read = spec_text.read
    opened = []

    def counted(path):
        opened.append(path)
        return read(path)

    monkeypatch.setattr(source_text, "read", counted)
    assert list(spec_text.canon_texts()) == [CHECKS, METHOD]
    assert spec_text.canon_texts()[METHOD] == read(root / METHOD)
    assert opened == [root / CHECKS, root / METHOD]

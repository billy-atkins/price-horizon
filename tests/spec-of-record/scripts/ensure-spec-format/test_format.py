"""The shared formatter, its exclusion boundaries and selection."""
import subprocess

import pytest

import format_directives
import format_selection
import layout
import record_types
import spec_format


def windows(text):
    return (text.rstrip("\n") + "\n").replace("\n", "\r\n").encode()


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
@pytest.mark.action("--check-format", "--fix-format")
@pytest.mark.passes("--check-format", "--fix-format", "specs/methodology/spec-style/formatting.md § Formatting")
@pytest.mark.reports("--check-format", "specs/methodology/spec-style/formatting.md § Formatting")
@pytest.mark.reads("ensure-spec-format.md", "city-list")
def test_preview_matches_repair_and_second_pass_leaves_file_alone(work, monkeypatch, fixtures):
    monkeypatch.chdir(work)
    path = work / "specs" / "application" / "cities.md"
    path.parent.mkdir(parents=True)
    raw = windows(fixtures["city-list"])
    path.write_bytes(raw)
    args = ["--files", "specs/application/cities.md"]
    assert format_selection.main(["--check-format", *args]) == 1
    assert path.read_bytes() == raw
    assert format_selection.main(["--fix-format", *args]) == 0
    assert path.read_bytes() == b"**Region:** north \\\n**Cities:**\n  - Kingston\n  - Leeds\n"
    assert format_selection.main(["--check-format", *args]) == 0
    monkeypatch.setattr(format_selection, "_publish", lambda *a: pytest.fail("unnecessary rewrite"))
    assert format_selection.main(["--fix-format", *args]) == 0


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "first-city")
def test_next_includes_children_but_stops_before_sibling(fixtures):
    result = spec_format.preview(windows(fixtures["first-city"]))
    assert not result.issues
    assert result.data.endswith(b"-->\n- Kingston\r\n  - Dock\r\n- Leeds\n")


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.reads("ensure-spec-format.md", "city-example", "city-endings")
def test_literal_is_inert_and_file_exclusion_is_selective(fixtures):
    raw = windows(fixtures["city-example"])
    assert spec_format.preview(raw).data == raw.replace(b"\r\n", b"\n")
    assert spec_format.preview(raw, external={"line-endings"}).data == raw
    result = spec_format.preview(windows(fixtures["city-endings"]))
    assert result.data.endswith(b"# Cities\r\n\r\nKingston\r\n")


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.reports
@pytest.mark.reads("ensure-spec-format.md", "unknown-format")
def test_a_directive_that_cannot_be_read_keeps_what_it_stands_over(fixtures):
    raw = windows(fixtures["unknown-format"])
    result = spec_format.preview(raw)
    assert result.data == raw and result.issues[0][0] == 1 and not result.edits


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
@pytest.mark.action("--fix-format")
@pytest.mark.reports("--fix-format")
@pytest.mark.reads("ensure-spec-format.md", "unknown-format")
def test_report_an_unread_directive_and_refuse_a_path_outside_specs(work, monkeypatch, fixtures):
    monkeypatch.chdir(work)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    raw = windows(fixtures["unknown-format"])
    path.write_bytes(raw)
    assert format_selection.main(["--fix-format", "--files", "specs/AGENTS.md"]) == 1
    assert path.read_bytes() == raw
    unrelated = work / "other.md"
    unrelated.write_bytes(raw)
    assert format_selection.main(["--fix-format", "--files", "other.md"]) == 2
    assert unrelated.read_bytes() == raw


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.action("--check-checkout")
@pytest.mark.passes("--check-checkout")
@pytest.mark.reports("--check-checkout")
@pytest.mark.reads("ensure-spec-format.md", "city-endings")
def test_exact_endings_need_protection_from_git(work, monkeypatch, fixtures):
    monkeypatch.chdir(work)
    subprocess.run(["git", "init", "-q"], check=True)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    path.write_bytes(windows(fixtures["city-endings"]))
    args = ["--check-checkout", "--files", "specs/AGENTS.md"]
    attributes = work / ".gitattributes"
    attributes.write_bytes(b"*.md text eol=lf\n")
    assert format_selection.main(args) == 1
    attributes.write_bytes(b"*.md -text\n")
    assert format_selection.main(args) == 0


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key in ("protected-cities", "protected-sample", "protected-nested")
])
def test_protected_field_covers_its_value_and_stops_before_the_next_key(fixtures, key):
    raw = windows(fixtures[key])
    result = spec_format.preview(raw)
    assert not result.issues
    protected, sibling = raw.split(b"\r\n\r\n**Region:**")
    gap = b"" if key == "protected-nested" else b"\n"
    assert result.data == (protected.replace(b"-->\r\n", b"-->\n") + b"\r\n" + gap
                           + b"**Region:**" + sibling.replace(b"\r\n", b"\n"))
    assert not spec_format.preview(result.data).edits


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
@pytest.mark.reads("ensure-spec-format.md", "field-errors-in-example")
def test_example_fields_report_original_lines_without_rewriting(fixtures):
    raw = fixtures["field-errors-in-example"].encode()
    result = spec_format.preview(raw)
    assert result.data == raw and not result.edits
    assert [(line, message.split()[0]) for line, message in result.issues] == [
        (2, "field-breaks"), (4, "list-indentation")]


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
@pytest.mark.action("--check-format", "--fix-format")
@pytest.mark.reports("--check-format")
@pytest.mark.passes("--fix-format")
@pytest.mark.reads("ensure-spec-format.md", "separated-fields")
def test_gap_and_breaks_in_one_pass_with_all_source_locations(work, monkeypatch, fixtures, capsys):
    monkeypatch.chdir(work)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    raw = fixtures["separated-fields"].rstrip("\n").encode()
    path.write_bytes(raw)
    args = ["--files", "specs/AGENTS.md"]
    assert format_selection.main(["--check-format", *args]) == 1
    output = capsys.readouterr().out
    assert "specs/AGENTS.md:1,3-4: field-breaks (3)" in output
    assert "specs/AGENTS.md:2: blank-lines (1)" in output
    assert path.read_bytes() == raw
    assert format_selection.main(["--fix-format", *args]) == 0
    assert path.read_bytes() == b" \\\n".join(line for line in raw.splitlines() if line)
    assert not spec_format.preview(path.read_bytes()).edits


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.reads("ensure-spec-format.md", "nested-directives")
def test_child_directive_combines_with_its_parent_in_preview_and_revision(fixtures):
    raw = windows(fixtures["nested-directives"])
    logical = raw.decode().replace("\r\n", "\n")
    mask, issues = format_directives.exclusions(logical)
    assert not issues and mask[3] == {"line-endings", "tabs"}
    assert mask[4] == {"line-endings"} and not mask[5]
    expected = raw.replace(b"-->\r\n", b"-->\n", 1).replace(b"Leeds\r\n", b"Leeds\n")
    assert spec_format.preview(raw).data == expected
    assert format_directives.revision(raw.decode(), logical) == expected


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.reads("ensure-spec-format.md", "literal-directive")
def test_multiline_code_span_never_activates_a_directive(fixtures):
    raw = windows(fixtures["literal-directive"])
    result = spec_format.preview(raw)
    assert not result.issues and result.data == raw.replace(b"\r\n", b"\n")


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key in ("yaml-field-example", "indented-field-example")
])
def test_literal_blocks_never_receive_field_repairs(fixtures, key):
    text = fixtures[key]
    assert not record_types.block_findings(text)
    result = spec_format.preview(text.encode())
    expected = text.replace("# Heading\nText", "# Heading\n\nText")
    assert not result.issues and result.data.decode() == expected
    assert not spec_format.preview(result.data).edits


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key in ("protected-span-keys", "protected-span-directive", "protected-field-span")
])
def test_literal_continuations_stay_in_the_protected_element(fixtures, key):
    raw = windows(fixtures[key])
    logical = raw.decode().replace("\r\n", "\n")
    control, remaining = raw.split(b"\r\n", 1)
    protected, last = remaining.split(b"\r\n\r\nLast.")
    expected = control + b"\n" + protected + b"\r\n\nLast." + last.replace(b"\r\n", b"\n")
    result = spec_format.preview(raw)
    assert not result.issues and result.data == expected
    assert format_directives.revision(raw.decode(), logical) == expected


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key in ("literal-fields", "literal-indent")
])
def test_literal_text_survives_line_ending_correction(fixtures, key):
    raw = windows(fixtures[key])
    result = spec_format.preview(raw)
    assert not result.issues and result.data == raw.replace(b"\r\n", b"\n")
    assert not layout.findings(result.data.decode(), layout.rules()[0])
    assert not record_types.block_findings(result.data.decode())
    assert spec_format.for_delivery(result.data.decode()) == result.data.decode()


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.action("--check-format", "--fix-format")
@pytest.mark.reports("--check-format", "--fix-format")
@pytest.mark.parametrize("key,line", [
    pytest.param(key, line, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key, line in (("underlined-heading", 2), ("ambiguous-child", 2), ("protected-ambiguous-child", 4))
])
def test_ambiguous_structure_is_left_at_its_line_and_its_endings_alone_corrected(work, monkeypatch, fixtures, key, line):
    monkeypatch.chdir(work)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    raw = windows(fixtures[key])
    path.write_bytes(raw)
    result = spec_format.preview(raw)
    assert result.issues[0][0] == line and {rule for _, rule in result.edits} <= {"line-endings"}
    assert result.data.replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n")
    assert format_selection.main(["--check-format", "--files", "specs/AGENTS.md"]) == 1
    assert path.read_bytes() == raw
    assert format_selection.main(["--fix-format", "--files", "specs/AGENTS.md"]) == 1
    assert path.read_bytes() == result.data
    with pytest.raises(ValueError, match=f"line {line}: .*left as written"):
        spec_format.for_delivery(raw.decode())


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.parametrize("key,excluded", [
    pytest.param(key, excluded, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key, excluded in (("combined-record-errors", None), ("combined-record-errors", "list-indentation"),
                          ("combined-record-errors", "field-breaks"), ("protected-record-indent", "list-indentation"),
                          ("protected-record-break", "field-breaks"))
])
def test_diagnostics_on_one_line_keep_their_own_rules(fixtures, key, excluded):
    raw = fixtures[key].rstrip("\n") + "\n"
    external = {excluded} if excluded and key == "combined-record-errors" else ()
    indent = "" if excluded == "list-indentation" else "  "
    br = "" if excluded == "field-breaks" else " \\"
    expected = f"**Records:**\n{indent}- **Name:** Ann{br}\n{indent}  **Age:** 8\n"
    result = spec_format.preview(raw.encode(), external=external)
    assert not result.issues and result.data.decode() == raw.partition("**Records:**")[0] + expected


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
@pytest.mark.parametrize("key,gaps,fields", [
    pytest.param(key, gaps, fields, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key, gaps, fields in (("fenced-exclusions", 0, 0), ("first-fence-only", 1, 2), ("partial-fence", 0, 1))
])
def test_example_inherits_outer_rules_in_both_readers(fixtures, key, gaps, fields):
    text = fixtures[key]
    table, _ = layout.rules()
    assert len(layout.findings(text, table)) == gaps
    assert len(record_types.block_findings(text)) == fields
    result = spec_format.preview(text.encode())
    assert len(result.issues) == gaps + fields and result.data == text.encode()


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.action("--check-checkout")
@pytest.mark.reports("--check-checkout", "specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text")
@pytest.mark.reads("ensure-spec-format.md", "checkout-text")
@pytest.mark.parametrize("mixed", [False, True])
def test_lf_worktree_and_attributes_cannot_hide_stored_crlf(work, monkeypatch, capsys, fixtures, mixed):
    monkeypatch.chdir(work)
    stored = windows(fixtures["checkout-text"])
    if mixed:
        stored = stored.replace(b"\r\n", b"\n", 1)
    git = ["git", "-c", "core.autocrlf=false", "-c", "core.safecrlf=false"]
    subprocess.run([*git, "init", "-q"], check=True)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    path.write_bytes(stored)
    (work / ".gitattributes").write_bytes(b"*.md -text\n")
    subprocess.run([*git, "add", "--", "specs/AGENTS.md"], check=True)
    (work / ".gitattributes").write_bytes(b"*.md text=auto eol=lf\n")
    path.write_bytes(stored.replace(b"\r\n", b"\n"))
    assert format_selection.main(["--check-checkout", "--files", "specs/AGENTS.md"]) == 1
    assert "index contains CRLF" in capsys.readouterr().out
    assert subprocess.check_output([*git, "show", ":specs/AGENTS.md"]) == stored


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.action("--fix-format")
@pytest.mark.reports("--fix-format")
@pytest.mark.reads("ensure-spec-format.md", "checkout-text")
@pytest.mark.parametrize("working", [
    ".ai/follow-ups.md", ".ai/plans/design-specs/sample.md", ".ai/tmp/design-specs/sample/reports/audit/1.md",
    ".ai/tmp/design-specs/sample/applying.files/specs/AGENTS.md"])
def test_a_working_file_refuses_the_entire_selection_before_writing(work, monkeypatch, capsys, fixtures, working):
    monkeypatch.chdir(work)
    durable = "specs/AGENTS.md"
    raw = windows(fixtures["checkout-text"])
    for name in (durable, working):
        (work / name).parent.mkdir(parents=True, exist_ok=True)
        (work / name).write_bytes(raw)
    assert format_selection.main(["--fix-format", "--files", durable, working]) == 2
    assert "a working file" in capsys.readouterr().out
    assert (work / durable).read_bytes() == (work / working).read_bytes() == raw


def text_of(fixtures, key):
    return fixtures[key].rstrip("\n") + "\n"


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.passes
@pytest.mark.parametrize("key,rules", [
    pytest.param(key, rules, marks=pytest.mark.reads("ensure-spec-format.md", key + "-before", key + "-after"))
    for key, rules in (
        ("fenced-value-moves", ('list-indentation',)),
        ("item-fence-moves", ('list-indentation',)),
        ("short-line", ('list-indentation',)),
        ("short-nested-line", ('list-indentation',)),
        ("record-field-short", ('list-indentation',)),
        ("record-field-over", ('list-indentation',)),
        ("star-markers", ('list-markers',)),
        ("star-record", ('list-markers',)),
        ("wide-marker", ('list-markers',)),
        ("numbered-wide", ('list-markers',)),
        ("numbered-nested-wide", ('list-markers',)),
        ("numbered-nested-deep", ('list-markers',)),
        ("numbered-in-bullets-wide", ('list-markers',)),
        ("key-gap", ('field-spacing',)),
        ("fenced-value-one-out", ('list-indentation',)),
        ("sources-order", ('item-order',)),
        ("curly-prose", ('quotation-marks',)),
        ("curly-cell", ('quotation-marks',)),
        ("address-spacing", ('reference-spacing',)),
        ("directive-spacing", ('reference-spacing', 'list-markers')),
    )
])
def test_each_correction_gives_its_after_text_and_then_rests(fixtures, key, rules):
    before, after = text_of(fixtures, key + "-before"), text_of(fixtures, key + "-after")
    result = spec_format.preview(before.encode())
    assert result.data.decode() == after and not result.issues
    assert {rule for _, rule in result.edits} == set(rules)
    again = spec_format.preview(result.data)
    assert again.data == result.data and not again.edits and not again.issues


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key in ("kept-numbered-paren", "kept-numbered-mixed", "kept-numbered-ten", "kept-numbered-from-three", "kept-numbered-in-bullets", "kept-algorithm-steps", "kept-gherkin", "kept-numbered-year", "kept-html-block", "kept-display-math", "kept-faulty-address",
                "kept-quoted-continuation")
])
def test_text_the_rules_do_not_name_is_kept_as_written(fixtures, key):
    text = text_of(fixtures, key)
    result = spec_format.preview(text.encode())
    assert result.data.decode() == text and not result.edits and not result.issues


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.reports
@pytest.mark.parametrize("key,line,cause", [
    pytest.param(key, line, cause, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key, line, cause in (
        ("left-adjacent-lists", 1, 'one marker would join'),
        ("left-numbered-from-two", 3, 'would take in'),
        ("left-empty-item", 3, 'would take in'),
        ("left-misspelled-directive", 1, 'cannot be read'),
        ("left-unknown-rule-directive", 1, 'does not have'),
        ("left-quoted-short-line", 2, 'left as written'),
    )
])
def test_a_place_left_is_reported_at_its_line_with_its_cause(fixtures, key, line, cause):
    text = text_of(fixtures, key)
    result = spec_format.preview(text.encode())
    assert [l for l, message in result.issues if cause in message][:1] == [line]
    assert [l for l in result.data.decode().split("\n") if l] == [l for l in text.split("\n") if l]
    with pytest.raises(ValueError, match=f"line {line}: "):
        spec_format.for_delivery(text)


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.action("--check-format", "--fix-format")
@pytest.mark.reports("--check-format", "--fix-format")
@pytest.mark.reads("ensure-spec-format.md", "confined-doubt", "confined-doubt-after")
def test_a_doubt_keeps_its_section_and_the_rest_is_corrected(work, monkeypatch, fixtures, capsys):
    monkeypatch.chdir(work)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    raw = windows(fixtures["confined-doubt"])
    path.write_bytes(raw)
    assert format_selection.main(["--check-format", "--files", "specs/AGENTS.md"]) == 1
    assert path.read_bytes() == raw
    assert format_selection.main(["--fix-format", "--files", "specs/AGENTS.md"]) == 1
    output = capsys.readouterr().out
    assert "specs/AGENTS.md:5: lines 5 to" in output and "specs/AGENTS.md:3: list-markers (1)" in output
    assert path.read_bytes().decode() == text_of(fixtures, "confined-doubt-after")


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.reads("ensure-spec-format.md", "three-lines")
def test_an_ending_that_may_hold_a_line_is_left_and_reported(fixtures):
    text = text_of(fixtures, "three-lines")
    doubled = text.replace("\n", "\r\r\n", 1).replace("Leeds\n", "Leeds\r\n").encode()
    result = spec_format.preview(doubled)
    assert result.data == text.replace("\n", "\r\r\n", 1).encode() and [l for l, _ in result.issues] == [1]
    alone = text.replace("Kingston\n", "Kingston\r").replace("York\n", "York\r\n").encode()
    result = spec_format.preview(alone)
    assert result.data == text.replace("Kingston\n", "Kingston\r").encode() and [l for l, _ in result.issues] == [1]
    old = text.replace("\n", "\r").encode()
    result = spec_format.preview(old)
    assert result.data == text.encode() and not result.issues


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.reads("ensure-spec-format.md", "canon-annotations-before", "canon-annotations-after")
def test_canon_annotations_take_their_spacing_and_no_other_line_changes(fixtures):
    before, after = text_of(fixtures, "canon-annotations-before"), text_of(fixtures, "canon-annotations-after")
    result = spec_format.preview(before.encode(), False, (), ("canon",), "bake.py")
    assert result.data.decode() == after and not result.issues
    assert result.edits == [(4, "reference-spacing"), (5, "reference-spacing")]
    assert spec_format.preview(before.encode(), False).data.decode() == before
    assert spec_format.preview(before.encode(), False, ("reference-spacing",), ("canon",), "bake.py").data.decode() == before
    assert not spec_format.preview(result.data, False, (), ("canon",), "bake.py").edits


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.reads("ensure-spec-format.md", "address-spellings", "annotation-spellings")
def test_every_reader_gives_one_answer_for_an_address_however_it_is_spaced(fixtures):
    import reading
    import spec_text
    form, *others = text_of(fixtures, "address-spellings").strip().split("\n")
    wanted = reading.parse_citation(form)
    assert wanted.written == form and reading.spaced_address(form) == form
    for written in others:
        read = reading.parse_citation(written)
        assert (read.file, read.lineage, read.part, read.selector, read.written) == (
            wanted.file, wanted.lineage, wanted.part, wanted.selector, form)
        assert reading.spaced_address(written) == form
        assert reading.spaced_key(written[written.index("[") + 1:written.rindex("]")]) == wanted.selector
        # the parts a reader takes from an address by the shared splits are the same however it is spaced
        assert reading.file_of(written) == wanted.file and reading.parted(written)[0] == wanted.file
        assert reading.titles(written[:written.index("[")]) == reading.titles(form[:form.index("[")])
        assert reading.leaf(written[:written.index("[")]) == "Piping" and reading.nested(written)
        assert [p.partition(":")[0].strip() for p in reading.pairs(written[written.index("[") + 1:written.rindex("]")])] == ["Name", "Size"]
    assert not reading.nested("§ Frosting") and reading.beneath("Frosting § Piping", "Frosting")
    assert reading.cited_names("`§ Piping [Name: rose]` and `cakes.md §Piping[ Name :rose ]`", "Piping") == ["rose", "rose"]
    assert reading.named("[ Name : rose ]") == "rose" and reading.named("[Name: rose; Size: small]") is None
    assert reading.depth("Frosting § Piping") == 1 and reading.depth("Frosting") == 0
    form, *others = text_of(fixtures, "annotation-spellings").strip().split("\n")
    address = reading.ANNOTATION.match(form)[2]
    for written in (form, *others):
        assert reading.parse_citation(reading.ANNOTATION.match(written)[2]).written == address
        assert reading.parse_citation(spec_text.ANNOTATION.match(written)[1]).written == address
        sign, tag, rest, closer = reading.annotation(written)
        assert (tag, closer) == ("canon", "") and reading.annotation_line("#", tag, reading.spaced_address(rest)) == form
        assert bool(reading.CANON_ANNOTATION.strict(written)) == (written == form)


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.reads("ensure-spec-format.md", "curly-key-row")
def test_a_reference_names_the_same_row_whichever_mark_the_key_or_the_reference_holds(fixtures):
    import design_evidence
    import reading
    curly = text_of(fixtures, "curly-key-row")
    formatted = spec_format.preview(curly.encode())
    assert {rule for _, rule in formatted.edits} == {"quotation-marks"} and not formatted.issues
    straight = formatted.data.decode()
    assert "King's Lynn" in straight and "\u2019" not in straight
    for text in (curly, straight):
        for key in ("Town: King\u2019s Lynn", "Town: King's Lynn"):
            assert design_evidence.holds_part(text, "Towns", reading.parse_citation("towns.md \u00a7 Towns [%s]" % key).key)
        assert not design_evidence.holds_part(text, "Towns", "Town: Kings Lynn")
    assert reading.parse_citation("towns.md \u00a7 Towns [Town: King\u2019s Lynn]").part == reading.parse_citation("towns.md \u00a7 Towns [Town: King's Lynn]").part


def own_spellings(text):
    """-> [(line, what)] for each string of a module's code that spells an address, a keyed part, a code span or a
    spec annotation itself, where the shared reading holds the one spelling."""
    import io
    import re
    import tokenize
    out = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type != tokenize.STRING:
            continue
        body = re.sub(r"^[rbfRBF]*", "", token.string)
        if body[:3] in ('"' * 3, "'" * 3):
            continue
        body, pattern = body[1:-1], bool(re.search(r"\bre\.\w+\(|\bcompile\(", token.line))
        if body.strip() == "\u00a7":
            out.append((token.start[0], "the section mark written out"))
        elif re.search(r"app\|canon|@\(?(\?:)?(app|canon)\b", body) and (pattern or re.search(r"-spec.*(\\[sb]|\()", body)):
            out.append((token.start[0], "a spec annotation's tag in a pattern"))
        elif "(?<!`)(`+)" in body or re.search(r"\(\?P<\w+>`\+\)", body):
            out.append((token.start[0], "a code span's pattern"))
        elif pattern and "\u00a7" in body:
            out.append((token.start[0], "an address in a pattern"))
        elif pattern and re.search(r"\\\[[^\]]*\b[A-Z]\w*\s*(\\s\*)?:", body):
            out.append((token.start[0], "a keyed part in a pattern"))
    return out


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
def test_no_module_of_the_shared_code_spells_an_address_or_an_annotation_itself():
    from pathlib import Path
    import reading
    home = Path(reading.__file__).resolve()
    found = [f"{path.relative_to(home.parent).as_posix()}:{line}: {what}" for path in sorted(home.parent.rglob("*.py"))
             if path != home for line, what in own_spellings(path.read_text(encoding="utf-8"))]
    assert not found, "take these from reading.py: " + "; ".join(found)
    # the check reports each spelling where one stands
    mark, tag = "\u00a7", "(app|" + "canon)-spec"
    sample = "\n".join([
        'a = x.split(" %s ")' % mark,
        'b = re.compile(r"^#\\s*@%s")' % tag,
        'c = re.findall(r"`%s Goals \\[Name: (.+)\\]`", t)' % mark,
        'd = re.search(r"\\[Name: ([^\\]]+)\\]", t)',
        'e = re.sub(r"(?<!`)(`+)(?!`)", "", t)',
        'f = re.compile(r"(?P<ticks>`+)(?!`)[^`]+(?P=ticks)")', ""])
    assert [what for _, what in own_spellings(sample)] == [
        "the section mark written out", "a spec annotation's tag in a pattern", "an address in a pattern",
        "a keyed part in a pattern", "a code span's pattern", "a code span's pattern"]


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "log-less-design")
def test_a_log_a_script_opens_stands_in_form_as_written(fixtures):
    from design_documents import _with_entry
    import design_evidence
    text = text_of(fixtures, "log-less-design")
    written = _with_entry.with_entry(text, "history-started", [])[0]
    assert "\n\n## " + design_evidence.LOG + "\n\n" in written
    table, _ = layout.rules()
    assert not [f for f in layout.findings(written, table) if "blank line" in f[2]]


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "report-item-message")
def test_an_audit_reports_items_stand_in_form_as_written(fixtures):
    from audit_run import _session
    import reading
    message = fixtures["report-item-message"].rstrip("\n")
    written = "## Findings\n\n" + _session.report_item(message) + "\n" + _session.report_item("the next finding") + "\n"
    result = spec_format.preview(written.encode())
    assert result.data.decode() == written and not result.edits and not result.issues
    assert [ln.text for ln in reading.lines(written) if ln.kind in (reading.LIST_ITEM, reading.HEADING)] == [
        "## Findings", "- The check found this:", "- the next finding"]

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
@pytest.mark.passes("--check-format", "--fix-format")
@pytest.mark.reports("--check-format")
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
@pytest.mark.reads("ensure-spec-format.md", "unknown-format")
def test_bad_directive_blocks_repair(fixtures):
    raw = windows(fixtures["unknown-format"])
    result = spec_format.preview(raw)
    assert result.data == raw and result.issues[0][0] == 1


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
@pytest.mark.action("--fix-format")
@pytest.mark.reports("--fix-format")
@pytest.mark.reads("ensure-spec-format.md", "unknown-format")
def test_refuse_an_uncertain_target_and_a_path_outside_specs(work, monkeypatch, fixtures):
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
def test_ambiguous_structure_blocks_all_writes(work, monkeypatch, fixtures, key, line):
    monkeypatch.chdir(work)
    path = work / "specs" / "AGENTS.md"
    path.parent.mkdir()
    raw = windows(fixtures[key])
    path.write_bytes(raw)
    result = spec_format.preview(raw)
    assert not result.edits and result.data == raw and result.issues[0][0] == line
    for action in ("--check-format", "--fix-format"):
        assert format_selection.main([action, "--files", "specs/AGENTS.md"]) == 1
        assert path.read_bytes() == raw
    with pytest.raises(ValueError, match="structure"):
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
@pytest.mark.reports("--check-checkout")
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
@pytest.mark.parametrize("folder", ["applying.files", "reports/audit/1.files", "research/inputs", "archived"])
def test_saved_evidence_rejects_the_entire_selection_before_writing(work, monkeypatch, capsys, fixtures, folder):
    monkeypatch.chdir(work)
    ordinary = ".ai/follow-ups.md"
    saved = f".ai/tmp/design-specs/sample/{folder}/specs/AGENTS.md"
    raw = windows(fixtures["checkout-text"])
    for name in (ordinary, saved):
        (work / name).parent.mkdir(parents=True, exist_ok=True)
        (work / name).write_bytes(raw)
    if folder == "archived":
        ((work / saved).parents[1] / ".revision").write_bytes(b"reviewed\n")
    assert format_selection.main(["--fix-format", "--files", ordinary, saved]) == 2
    assert "saved evidence" in capsys.readouterr().out
    assert (work / ordinary).read_bytes() == (work / saved).read_bytes() == raw

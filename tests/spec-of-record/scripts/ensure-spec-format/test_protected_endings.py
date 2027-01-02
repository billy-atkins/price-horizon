"""Physical endings when updating a report or a design on logical lines."""
import pytest

from design_documents import _stamp_problems, _with_entry


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.reads("ensure-spec-format.md", "protected-report")
def test_stamp_and_removal_preserve_report_bytes(work, fixtures):
    # a report is published through its design, so it stands in a design's folder
    design = work / ".ai/plans/design-specs/tides.md"
    design.parent.mkdir(parents=True)
    design.write_text("# Tides\n", encoding="utf-8", newline="\n")
    path = work / ".ai/tmp/design-specs/tides/reports/validation/1.md"
    path.parent.mkdir(parents=True)
    raw = fixtures["protected-report"].replace("\n", "\r\n").encode()
    path.write_bytes(raw)
    _stamp_problems.write_report_stamp(path, "sample")
    assert b"**Validated:** sample" in path.read_bytes()
    assert b"\n" not in path.read_bytes().replace(b"\r\n", b"")
    _stamp_problems.write_report_stamp(path, None)
    assert path.read_bytes() == raw


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
@pytest.mark.reads("ensure-spec-format.md", "protected-cities")
def test_inserting_before_a_protected_field_retains_its_mixed_endings(work, fixtures):
    path = work / "design.md"
    raw = fixtures["protected-cities"].replace("\n", "\r\n").replace("Leeds\r\n", "Leeds\n")
    path.write_bytes(raw.encode())
    updated = "# Design\n\n" + raw.replace("\r\n", "\n")
    _with_entry.write_design(path, raw, updated)
    assert path.read_bytes() == ("# Design\n\n" + raw.replace("-->\r\n", "-->\n").replace(
        "\r\n\r\n**Region:** North", "\r\n\n**Region:** North").replace("North\r\n", "North\n")).encode()

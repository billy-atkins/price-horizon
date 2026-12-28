from concurrent.futures import ThreadPoolExecutor
import importlib.util
from pathlib import Path
import sys

import pytest


SCRIPT = Path(__file__).resolve().parents[4] / ".ai/skills/author-mermaid-diagram/scripts/author-mermaid-diagram.py"


@pytest.fixture
def renderer(monkeypatch):
    spec = importlib.util.spec_from_file_location("preview_renderer", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    monkeypatch.setattr(module.shutil, "which", lambda name: "mmdc")

    def render(mmdc, code, out):
        if code.strip() == "invalid":
            return None, "invalid"
        out.write_bytes(code.encode())
        return "test renderer", ""

    monkeypatch.setattr(module, "render", render)
    return module


def invoke(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", [str(SCRIPT), *map(str, args)])


@pytest.mark.action("--render-diagrams")
@pytest.mark.reports
def test_missing_cli_stops_before_render_io(renderer, work, monkeypatch, capsys):
    monkeypatch.setattr(renderer.shutil, "which", lambda name: None)
    destination = work / "previews"
    source = work / "missing.mmd"
    original = Path.open

    def guard(path, *args, **kwargs):
        if path == source:
            pytest.fail("render input opened before checking the CLI")
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", guard)
    invoke(monkeypatch, "--render-diagrams", source, "--output-directory", destination)
    assert renderer.main() == 1
    assert "mmdc is missing from PATH" in capsys.readouterr().err
    assert not destination.exists()


def reported_paths(capsys):
    return [Path(line.strip()) for line in capsys.readouterr().out.splitlines() if line.startswith("  ")]


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_a_second_render_is_numbered_after_the_first_and_leaves_it(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.mmd"
    source.write_text(fixtures["raw-flow"])
    invoke(monkeypatch, "--render-diagrams", source, "--output-directory", work)
    assert [renderer.main(), renderer.main()] == [0, 0]
    first, second = reported_paths(capsys)
    assert first.name.endswith("-1.png") and second.name.endswith("-2.png")
    assert first.read_text() == second.read_text() == fixtures["raw-flow"]


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_renders_made_at_once_each_keep_a_preview_of_their_own(renderer, work, fixtures):
    source = work / "flow.mmd"
    source.write_text(fixtures["raw-flow"])
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda _: renderer.render_diagrams(str(source), None, work), range(8)))
    assert results == [0] * 8
    files = list(work.glob("*.png"))
    assert {int(p.stem.rsplit("-", 1)[1]) for p in files} == set(range(1, 9))
    assert all(p.read_text() == fixtures["raw-flow"] for p in files)


@pytest.mark.action("--list-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "mixed-blocks")
def test_the_list_gives_each_block_and_renders_none(renderer, work, monkeypatch, capsys, fixtures):
    monkeypatch.setattr(renderer.shutil, "which", lambda name: None)
    source = work / "flow.md"
    source.write_text(fixtures["mixed-blocks"])
    invoke(monkeypatch, "--list-diagrams", source)
    assert renderer.main() == 0
    listed = capsys.readouterr()
    assert [line.split(":")[0] for line in listed.out.splitlines()] == ["1", "2"] and not listed.err
    assert not list(work.glob("*.png"))


@pytest.mark.action("--list-diagrams")
@pytest.mark.reports
@pytest.mark.reads("mermaid-previews.md", "fence-closed-with-a-quotation-mark")
def test_list_diagrams_warns_of_a_quotation_mark_glued_to_a_fence(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["fence-closed-with-a-quotation-mark"])
    invoke(monkeypatch, "--list-diagrams", source)
    assert renderer.main() == 0
    assert capsys.readouterr().err.splitlines() == [
        "warning: a quotation mark on line 3 keeps the fence there from closing the mermaid block"]


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "mixed-blocks")
def test_a_block_named_is_the_only_one_rendered(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["mixed-blocks"])
    invoke(monkeypatch, "--render-diagrams", source, "--block", 2, "--output-directory", work)
    assert renderer.main() == 0
    output, = reported_paths(capsys)
    assert output.read_text() == "good"


@pytest.mark.action("--render-diagrams")
@pytest.mark.reports
@pytest.mark.reads("mermaid-previews.md", "mixed-blocks")
def test_a_block_that_fails_is_named_and_its_sibling_is_still_rendered(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["mixed-blocks"])
    invoke(monkeypatch, "--render-diagrams", source, "--output-directory", work)
    assert renderer.main() == 1
    said = capsys.readouterr()
    assert "block 1: invalid" in said.err and "rendered block 2" in said.out
    output, = work.glob("*.png")
    assert output.read_text() == "good"


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "batch-blocks")
@pytest.mark.reads("mermaid-previews.md", "empty-markdown")
def test_a_file_holding_no_diagram_renders_none_and_leaves_earlier_previews(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["batch-blocks"])
    invoke(monkeypatch, "--render-diagrams", source, "--output-directory", work)
    assert renderer.main() == 0
    earlier = set(reported_paths(capsys))
    assert len(earlier) == 2
    source.write_text(fixtures["empty-markdown"])
    assert renderer.main() == 0
    assert reported_paths(capsys) == []
    assert set(work.glob("*.png")) == earlier


@pytest.mark.action("--list-diagrams")
@pytest.mark.reports
def test_listing_a_file_that_is_missing_names_it(renderer, work, monkeypatch, capsys):
    invoke(monkeypatch, "--list-diagrams", work / "absent.md")
    assert renderer.main() == 2
    assert "absent.md" in capsys.readouterr().err


@pytest.mark.action("--render-diagrams")
@pytest.mark.reports
@pytest.mark.reads("mermaid-previews.md", "batch-blocks")
def test_a_preview_that_cannot_be_written_leaves_no_part_and_spares_its_sibling(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["batch-blocks"])
    copy = renderer.shutil.copyfileobj

    def fail_first(src, dst):
        if src.read() == b"first":
            dst.write(b"partial")
            raise OSError("copy failed")
        src.seek(0)
        copy(src, dst)

    monkeypatch.setattr(renderer.shutil, "copyfileobj", fail_first)
    assert renderer.render_diagrams(str(source), None, work) == 1
    assert reported_paths(capsys) == list(work.glob("*.png"))
    assert [p.read_bytes() for p in work.glob("*.png")] == [b"second"]


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_two_sources_whose_names_read_alike_share_no_preview(renderer, work, capsys, fixtures):
    for name in ("a_b.mmd", "a-b.mmd"):
        source = work / name
        source.write_text(fixtures["raw-flow"])
        assert renderer.render_diagrams(str(source), None, work) == 0
    first, second = reported_paths(capsys)
    assert first != second and first.name.endswith("-1.png") and second.name.endswith("-1.png")


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "long-heading")
def test_a_long_heading_gives_a_preview_name_within_the_limit(renderer, work, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["long-heading"])
    assert renderer.render_diagrams(str(source), None, work) == 0
    output, = reported_paths(capsys)
    assert len(output.name) <= renderer.MAX_NAME and output.read_text() == "good"


@pytest.mark.parametrize("name", ["source", "source.mermaid"])
@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_a_file_not_in_markdown_is_rendered_whole(renderer, work, name, capsys, fixtures):
    source = work / name
    source.write_text(fixtures["raw-flow"])
    assert renderer.render_diagrams(str(source), None, work) == 0
    output, = reported_paths(capsys)
    assert output.read_text() == fixtures["raw-flow"]

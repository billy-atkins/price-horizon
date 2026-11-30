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
    invoke(monkeypatch, "--render-diagrams", work / "missing.mmd", "--output-directory", destination)
    assert renderer.main() == 1
    assert "mmdc is missing from PATH" in capsys.readouterr().err
    assert not destination.exists()


def reported_paths(capsys):
    return [Path(line.strip()) for line in capsys.readouterr().out.splitlines() if line.startswith("  ")]


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_render_diagrams(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.mmd"
    source.write_text(fixtures["raw-flow"])
    invoke(monkeypatch, "--render-diagrams", source, "--output-directory", work)
    for suffix in (1, 2):
        assert renderer.main() == 0
        output = Path(capsys.readouterr().out.splitlines()[-1].strip())
        assert output.name.endswith(f"-{suffix}.png")
        assert output.read_text() == fixtures["raw-flow"]
    assert len(list(work.glob("*.png"))) == 2


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_concurrent_requests(renderer, work, fixtures):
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
def test_list_diagrams(renderer, work, monkeypatch, capsys, fixtures):
    monkeypatch.setattr(renderer.shutil, "which", lambda name: None)
    source = work / "flow.md"
    source.write_text(fixtures["mixed-blocks"])
    invoke(monkeypatch, "--list-diagrams", source)
    assert renderer.main() == 0
    assert "2:" in capsys.readouterr().out
    assert not list(work.glob("*.png"))

@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "mixed-blocks")
def test_select_block(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["mixed-blocks"])
    invoke(monkeypatch, "--render-diagrams", source, "--block", 2, "--output-directory", work)
    assert renderer.main() == 0
    output, = reported_paths(capsys)
    assert output.read_text() == "good"


@pytest.mark.action("--render-diagrams")
@pytest.mark.reports
@pytest.mark.reads("mermaid-previews.md", "mixed-blocks")
def test_batch_reports_successful_sibling(renderer, work, monkeypatch, capsys, fixtures):
    source = work / "flow.md"
    source.write_text(fixtures["mixed-blocks"])
    invoke(monkeypatch, "--render-diagrams", source, "--output-directory", work)
    assert renderer.main() == 1
    output, = reported_paths(capsys)
    assert [output] == list(work.glob("*.png"))
    assert output.read_text() == "good"


@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "batch-blocks")
@pytest.mark.reads("mermaid-previews.md", "empty-markdown")
def test_empty_markdown_retains_previews(renderer, work, monkeypatch, capsys, fixtures):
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
def test_list_missing_file(renderer, work, monkeypatch):
    invoke(monkeypatch, "--list-diagrams", work / "absent.md")
    assert renderer.main() == 2


@pytest.mark.action("--render-diagrams")
@pytest.mark.reports
@pytest.mark.reads("mermaid-previews.md", "batch-blocks")
def test_publication_failure(renderer, work, monkeypatch, capsys, fixtures):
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
@pytest.mark.reads("mermaid-previews.md", "long-heading")
def test_colliding_and_long_citations(renderer, work, fixtures):
    for name in ("a_b.md", "a-b.md"):
        source = work / name
        source.write_text(fixtures["long-heading"])
        assert renderer.render_diagrams(str(source), None, work) == 0
    files = list(work.glob("*.png"))
    assert len(files) == 2 and all(p.read_text() == "good" for p in files)
    assert all(p.name.endswith("-1.png") and len(p.name) <= renderer.MAX_NAME for p in files)


@pytest.mark.parametrize("name", ["source", "source.mermaid"])
@pytest.mark.action("--render-diagrams")
@pytest.mark.passes
@pytest.mark.reads("mermaid-previews.md", "raw-flow")
def test_raw_source_names(renderer, work, name, capsys, fixtures):
    source = work / name
    source.write_text(fixtures["raw-flow"])
    assert renderer.render_diagrams(str(source), None, work) == 0
    output, = reported_paths(capsys)
    assert output.read_text() == fixtures["raw-flow"]

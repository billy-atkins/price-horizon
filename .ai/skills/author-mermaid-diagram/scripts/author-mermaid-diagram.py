#!/usr/bin/env python3
"""Render a Mermaid diagram to PNG so it can actually be looked at.

Hand-tracing Mermaid grammar catches parse errors and nothing else. Layout and
semantic defects survive it intact and only show up on render. This renders a
diagram to an image file, which an agent can then read back.

Renderers, tried in order:
  - mmdc (@mermaid-js/mermaid-cli), if on PATH. Local, offline, and pinnable,
    so what is rendered matches whatever version is installed. Needs Node 18+.
  - mermaid.ink over HTTPS. No install, but sends the diagram to a third party
    and runs whatever Mermaid version that service runs.

Usage, the arguments given the script:
  --render-diagrams FILE              # every mermaid block in FILE
  --render-diagrams FILE --block 2    # one block, by number (1-based)
  --list-diagrams FILE                # list blocks without rendering
  --render-diagrams - < diagram.mmd   # one diagram from stdin
  --render-diagrams FILE --output-directory path/  # default: .ai/tmp/author-mermaid-diagram

Paths are resolved against the current working directory, so run it from the
project root (or pass --output-directory) if the default output location matters.

Markdown blockquote prefixes ("> ") are stripped, so a diagram quoted inside a
design note renders the same as one checked into a spec.

Each success reports its absolute PNG path. Earlier previews belong to the caller.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import os
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

sys.dont_write_bytecode = True  # no cache beside the shared code, untracked in the project
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
import reading  # noqa: E402  the one reading of a text's fenced blocks and headings, standard library only

DEFAULT_OUT_DIR = Path(".ai/tmp/author-mermaid-diagram")
PATH_SEP = "_"      # between folder segments; slug() never produces it
SEP = "--"          # between the path and each heading; slug() never produces it
MAX_NAME = 150      # under the 255-byte name limit on Linux and macOS, and keeps the
                    # full output path under Windows' 260-character limit


def extract_blocks(text: str) -> list[tuple[list[str], str]]:
    """Return (heading lineage, code) for every fenced block whose info string is
    mermaid, as the one reading of a text gives a fenced block: a block quoted in
    a design note among them, its quote prefix taken off, and a block fenced by
    tildes or indented in a list item. The lineage is the chain of headings the
    block stands under, below the level-1 title. A heading inside any fenced block
    is none, since a `# comment` in a code sample is not a section."""
    stands, found = reading.lines(text), []
    for block in reading.blocks(text):
        if block.info.strip().lower() != "mermaid":
            continue
        if not block.closed:
            sys.stderr.write("warning: unterminated mermaid block; rendering it anyway\n")
        found.append((list(stands[block.opens - 1].lineage), block.content.rstrip()))
    return found


def slug(text: str) -> str:
    """Lowercase ASCII letters, digits and single hyphens only, so a name is legal
    on every filesystem: no path separator or NUL (Linux), no colon (macOS Finder), none of
    the characters Windows forbids (<>:"/\\|?*), no spaces, and no leading dot
    (a hidden file) or leading hyphen (read as an option by command-line tools).
    Lowercase because Windows and macOS filesystems ignore case by default, so
    "Flow" and "flow" would be one file there and one render would overwrite the
    other; with no case in the name, two names differ everywhere or nowhere."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "x"


def source_prefix(path: Path) -> str:
    """The source path, relative to the working directory where possible, as one
    filename-safe string: docs/api/overview.md -> docs_api_overview. Folders are
    joined by an underscore, which slug() never produces, so a hyphen inside a
    name cannot be mistaken for a folder boundary: a/b-c.md -> a_b-c, while
    a-b/c.md -> a-b_c."""
    try:
        rel = Path(os.path.relpath(path.resolve(), Path.cwd()))
    except ValueError:  # on another drive, on Windows
        rel = path.resolve()
    parts = [p for p in rel.with_suffix("").parts if p not in ("..", ".", rel.anchor)]
    return PATH_SEP.join(slug(p) for p in parts)


def preview_stem(file, lineage):
    path = None if file == "-" else Path(file).resolve()
    source = None if path is None else os.path.normcase(str(path))
    identity = json.dumps([source, lineage]).encode("ascii")
    digest = hashlib.sha256(identity).hexdigest()[:16]
    prefix = "stdin" if path is None else source_prefix(path)
    readable = SEP.join([prefix, *(slug(heading) for heading in lineage)])
    return f"{readable[:MAX_NAME - 40]}{SEP}{digest}"


def publish(preview, directory, stem):
    prefix = stem + "-"
    numbers = []
    for entry in directory.iterdir():
        name = entry.name.lower()
        if name.startswith(prefix) and name.endswith(".png"):
            digits = name[len(prefix):-4]
            if digits.isascii() and digits.isdecimal():
                numbers.append(int(digits))
    number = max(numbers, default=0) + 1
    while True:
        path = directory / f"{stem}-{number}.png"
        try:
            output = path.open("xb")
        except FileExistsError:
            number += 1
            continue
        try:
            with output, preview.open("rb") as source:
                shutil.copyfileobj(source, output)
        except BaseException:
            path.unlink(missing_ok=True)
            raise
        return path


def render_local(code: str, out: Path) -> bool:
    mmdc = shutil.which("mmdc") or shutil.which("mmdc.cmd")
    if not mmdc:
        return False
    with tempfile.NamedTemporaryFile("w", suffix=".mmd", delete=False, encoding="utf-8") as fh:
        fh.write(code)
        src = Path(fh.name)
    try:
        proc = subprocess.run(
            [mmdc, "-i", str(src), "-o", str(out), "-b", "white"],
            capture_output=True, text=True, timeout=120,
        )
        if proc.returncode != 0:
            sys.stderr.write(f"mmdc failed, falling back to mermaid.ink:\n{proc.stderr.strip()}\n")
            return False
        return out.exists()
    except Exception as exc:  # noqa: BLE001 - any local failure just means fall back
        sys.stderr.write(f"mmdc error, falling back to mermaid.ink: {exc}\n")
        return False
    finally:
        src.unlink(missing_ok=True)


def render_remote(code: str, out: Path, attempts: int = 2) -> tuple[bool, str]:
    """Render via mermaid.ink. Returns (ok, reason) where reason is '', 'invalid'
    when the service rejected the diagram, or 'unreachable' when the network did.
    The distinction matters: 'invalid' means fix the diagram, 'unreachable' means
    it simply has not been checked yet."""
    import urllib.error
    import urllib.request

    payload = json.dumps({"code": code}).encode()
    deflate = zlib.compressobj(9, zlib.DEFLATED, 15)
    packed = deflate.compress(payload) + deflate.flush()
    token = base64.urlsafe_b64encode(packed).decode().rstrip("=")
    url = f"https://mermaid.ink/img/pako:{token}?type=png"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                data = resp.read()
        except urllib.error.HTTPError as exc:
            detail = ""
            try:
                detail = exc.read().decode("utf-8", "replace")[:400]
            except Exception:  # noqa: BLE001
                pass
            sys.stderr.write(
                f"mermaid.ink rejected the diagram (HTTP {exc.code}); it most likely "
                f"does not parse.\n{detail}\n"
            )
            return False, "invalid"
        except Exception as exc:  # noqa: BLE001
            if attempt < attempts:
                sys.stderr.write(f"mermaid.ink did not respond ({exc}); retrying.\n")
                continue
            sys.stderr.write(f"mermaid.ink unreachable after {attempts} attempts: {exc}\n")
            return False, "unreachable"

        if not data.startswith(b"\x89PNG"):
            sys.stderr.write("mermaid.ink returned something that is not a PNG.\n")
            return False, "invalid"
        out.write_bytes(data)
        return True, ""

    return False, "unreachable"


def render(code: str, out: Path) -> tuple[str | None, str]:
    """Returns (renderer_used, failure_reason)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    if render_local(code, out):
        return "mmdc (local)", ""
    ok, reason = render_remote(code, out)
    return ("mermaid.ink (remote)", "") if ok else (None, reason)


def load(file):
    """Read a raw diagram or the Mermaid blocks of a Markdown source."""
    if file == "-":
        return [([], sys.stdin.read())]
    path = Path(file)
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".md", ".markdown", ".mdown", ".mkd"} or reading.blocks(text):
        return extract_blocks(text)
    return [([], text)]


def list_diagrams(file) -> int:
    for i, (lineage, code) in enumerate(load(file), 1):
        where = " > ".join(lineage) or "(no heading)"
        print(f"{i}: {where}  ({len(code.splitlines())} lines)")
    return 0


def render_diagrams(file, block, out_dir) -> int:
    blocks = load(file)
    if block is not None and not 1 <= block <= len(blocks):
        sys.stderr.write(f"--block {block} out of range; the file has {len(blocks)}\n")
        return 2

    directory = Path(out_dir).resolve()
    status = 0
    for i, (lineage, code) in enumerate(blocks, 1):
        if block is not None and block != i:
            continue
        try:
            directory.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=directory) as work:
                preview = Path(work) / "preview.png"
                via, reason = render(code, preview)
                if not via:
                    message = "DOES NOT PARSE" if reason == "invalid" else "NOT CHECKED, no renderer reachable"
                    print(f"block {i} {message}", file=sys.stderr)
                    status = 1
                    continue
                path = publish(preview, directory, preview_stem(file, lineage))
            print(f"rendered block {i} via {via}\n  {path}")
        except OSError as error:
            print(f"block {i}: {error}", file=sys.stderr)
            status = 1
    return status


FLAGS = (
    ("--list-diagrams", "list selectable Mermaid blocks without rendering"),
    ("--render-diagrams", "render Mermaid blocks to numbered PNG files"),
)


def main() -> int:
    # each action is a flag
    ap = argparse.ArgumentParser(description="Render Mermaid diagrams to PNG.", allow_abbrev=False)
    for flag, description in FLAGS:
        ap.add_argument(flag, metavar="FILE", action="append",
                        help=f"{description}; - reads stdin; repeat for multiple files")
    ap.add_argument("--block", type=int, metavar="N",
                    help="with a single --render-diagrams, render only block N, 1-based, as --list-diagrams numbers them")
    ap.add_argument("--output-directory", metavar="DIR", default=str(DEFAULT_OUT_DIR), help="the directory renders are written to")
    args = ap.parse_args()
    renders, lists = args.render_diagrams or [], args.list_diagrams or []
    if not (renders or lists):
        ap.print_usage(sys.stderr)
        return 2
    if args.block is not None and len(renders) != 1:
        sys.stderr.write("--block narrows a single --render-diagrams\n")
        return 2
    if (renders + lists).count("-") > 1:
        sys.stderr.write("stdin can be read by one action per run\n")
        return 2
    status = 0
    for action, files in ((list_diagrams, lists), (render_diagrams, renders)):
        for file in files:
            try:
                result = action(file) if action is list_diagrams else action(file, args.block, args.output_directory)
            except (OSError, UnicodeError) as error:
                print(error, file=sys.stderr)
                result = 2
            status = max(status, result)
    return status


if __name__ == "__main__":
    raise SystemExit(main())

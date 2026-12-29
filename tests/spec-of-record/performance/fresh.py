"""Measure the entire fresh pre-pass in a clean interpreter, optionally against another checkout."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch

from screen import BUDGET, OUTPUT, ROOT


def project(tmp, case):
    if case == "checkout":
        return ROOT
    from support import fixtures

    os.environ["GIT_CEILING_DIRECTORIES"] = str(tmp)
    root = tmp / "project"

    def put(name, text):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    if case == "documents":
        for i in range(120):
            put(f"docs/guide{i}.md", "".join(
                f"## Station {i} region {j}\n\nThe clerk records the level at the pier each evening. "
                "The watch checks the gauge before the next shift.\n\n" for j in range(12)))
        put("docs/issue.md", "## Departure\n\nRepeat  this  line.\n\n**Open\n")
    else:
        fx = fixtures("audit-skill-registry", "audit-canon-spec-annotations")
        put("specs/index.md", "| `methodology/` | Project methods |\n")
        put("specs/methodology/index.md", "| `loaves.md` | Baking |\n| `skills/` | Skills |\n")
        put("specs/methodology/skills/index.md", "| `registered-skills.md` | Skill registry |\n")
        put("specs/methodology/skills/registered-skills.md", fx["registry-of-one-skill"])
        put("specs/methodology/loaves.md", fx["loaves-spec-of-a-script-check"])
        for i in range(100):
            key = "bread-script-annotated-in-form" if i % 10 else "bread-script-citing-a-loaf-shaped-check"
            put(f".ai/skills/bake-bread/scripts/bake{i}.py", fx[key])
    return root


def library(source):
    base = source / ".ai/skills/lib"
    owned = base / "spec-of-record"
    return owned if owned.is_dir() else base


def measure(tmp, case, source):
    sys.path.insert(0, str(library(source)))
    import audit_run as audit
    # Patch the provider in the selected checkout, including the original flat layout.
    receipts = sys.modules[audit.prepass.__module__]
    import reading
    from support import digest

    root = project(tmp, case)
    warnings = []
    receipt = tmp / "receipt.json"
    with patch.object(receipts, "prepass_path", return_value=receipt), \
            patch.object(receipts, "check_evidence", wraps=audit.check_evidence) as evidence:
        start = time.perf_counter_ns()
        findings = audit.prepass(root, warnings)
        elapsed = (time.perf_counter_ns() - start) / 1_000_000
    cache = reading._read.cache_info()._asdict()
    tree = evidence.call_args.args[0]
    blobs = tree.store["blobs"]
    inputs = audit.evidence_digest([sorted(tree.tracked()), [(p, digest(blobs[p])) for p in sorted(blobs)]])
    results = audit.evidence_digest([sorted(findings), sorted(warnings)])
    if case == "citations":
        assert sum("matches 0 records" in row[-1] for row in findings) == 10
    if case == "documents":
        assert len(findings) == 6
    return dict(ms=elapsed, case=case, findings=len(findings), warnings=len(warnings), inputs=inputs,
                results=results, reading=cache, source=json.loads(receipt.read_text(encoding="utf-8"))["source"])


def compare(args, folder):
    folder.mkdir(parents=True)
    started = time.monotonic()
    builds = {"before": args.before, "current": ROOT} if args.before else {"current": ROOT}
    samples = {}
    for name, source in builds.items():
        if not any((library(source) / name).is_file() for name in ("audit_run/__init__.py", "audit_run.py")):
            sys.exit(f"Missing audit library in {source}")
        cmd = [sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), args.label, args.case,
               "--worker", name, "--source", str(source.resolve())]
        try:
            subprocess.run(cmd, cwd=ROOT, check=True, timeout=BUDGET - (time.monotonic() - started))
        except subprocess.TimeoutExpired:
            sys.exit(f"Time limit reached during {name}. No comparison recorded.")
        sample = json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))
        samples[name] = sample
        print(f"{name} {sample['ms']:.2f} ms, {sample['findings']} findings and {sample['warnings']} warnings")
    if args.before:
        for key in ("inputs", "results"):
            if samples["before"][key] != samples["current"][key]:
                sys.exit(f"Different {key}. No comparison recorded.")
        print(f"Change {samples['current']['ms'] / samples['before']['ms'] - 1:+.1%} with identical inputs and results.")
    (folder / "results.json").write_text(json.dumps(samples, indent=2), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label")
    parser.add_argument("case", choices=("documents", "citations", "checkout"))
    parser.add_argument("--before", type=Path, help="another checkout with the pre-pass and the same installed canon")
    parser.add_argument("--worker", choices=("before", "current"), help=argparse.SUPPRESS)
    parser.add_argument("--source", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if not __debug__ or not args.label.isidentifier():
        parser.error("Use a new identifier and enable assertions.")
    folder = OUTPUT / args.label
    if args.worker:
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            result = measure(Path(tmp), args.case, args.source)
        with (folder / (args.worker + ".json")).open("x", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    else:
        compare(args, folder)

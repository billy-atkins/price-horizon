"""Check audit performance and work counts against the stored synthetic baseline."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUTPUT = ROOT / ".ai/tmp/audit-performance"
SUITES = ("scenarios", "groups", "follow", "bench", "verify", "citations", "rule", "report", "prepass")
BUDGET = 75


def worker(group, folder):
    sys.path[:0] = [str(HERE), str(ROOT / ".ai/skills/lib/spec-of-record")]
    os.environ.pop("SPEC_OF_RECORD_AUDIT_TIMINGS", None)
    with tempfile.TemporaryDirectory(dir=folder) as name:
        tmp = Path(name)
        os.environ["GIT_CEILING_DIRECTORIES"] = str(tmp)
        if group == "scenarios":
            import scenarios
            cases = scenarios.run(tmp)
        elif group in ("groups", "follow"):
            import readers
            cases = getattr(readers, group)(tmp)
        elif group == "prepass":
            import prepass
            cases = prepass.run()
        else:
            import packing
            cases = packing.run(tmp, group)
    with (folder / (group + ".json")).open("x", encoding="utf-8") as f:
        json.dump(cases, f, sort_keys=True, indent=2)


def compare(reference, actual):
    if actual.keys() != reference.keys():
        raise ValueError(f"Changed scenarios {sorted(actual.keys() ^ reference.keys())}")
    rows = []
    for key, expected in reference.items():
        case = actual[key]
        if case["result"] != expected["result"]:
            raise ValueError(f"{key} changed coverage or results. Review the raw measurements.")
        for field, limit in expected.get("limits", {}).items():
            value = case["details"][field]
            if value > limit:
                raise ValueError(f"{key} {field} increased from {limit} to {value}")
        before, after = expected["ms"], case["ms"]
        review = after > before * 1.25 and after - before > 5
        rows.append((key, before, after, review))
    return rows


def signature():
    paths = [*HERE.glob("*.py"), HERE / "baseline.json", *(ROOT / ".ai/skills/lib/spec-of-record").rglob("*.py")]
    fixtures = ROOT / "tests/spec-of-record/fixtures"
    paths.extend(fixtures.glob("audit-*.md"))
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def screen(folder, groups):
    started = time.monotonic()
    folder.mkdir(parents=True)
    reference = json.loads((HERE / "baseline.json").read_text(encoding="utf-8"))
    if groups == ("prepass",):
        reference = {k: v for k, v in reference.items() if k.startswith("prepass.")}
    inputs = signature()
    actual = {}
    for group in groups:
        remaining = BUDGET - (time.monotonic() - started)
        if remaining <= 0:
            sys.exit(f"Time limit reached before {group}. No passing report written.")
        print(f"Running {group} with {remaining:.1f}s remaining", flush=True)
        cmd = [sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), folder.name, "--worker", group]
        log = folder / (group + ".log")
        with log.open("x", encoding="utf-8") as stream:
            try:
                subprocess.run(cmd, cwd=ROOT, check=True, timeout=remaining, stdout=stream, stderr=subprocess.STDOUT)
            except subprocess.TimeoutExpired:
                sys.exit(f"Time limit reached in {group}. See {log}")
            except subprocess.CalledProcessError:
                sys.exit(f"Failed in {group}. See {log}")
        data = json.loads((folder / (group + ".json")).read_text(encoding="utf-8"))
        if actual.keys() & data.keys():
            raise ValueError(f"Duplicate timing in {group}")
        actual.update(data)
    rows = compare(reference, actual)
    if signature() != inputs:
        sys.exit("Inputs changed while timing the screen. Repeat with a fresh label.")
    elapsed = time.monotonic() - started
    if elapsed > BUDGET:
        sys.exit("Time limit reached. No passing report written.")
    review = [name for name, _, _, flag in rows if flag]
    summary = dict(seconds=elapsed, cases=actual, review=review, inputs=inputs, runtime=sys.version)
    (folder / "results.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    lines = ["# Audit performance", "", f"Work and coverage checks passed in {elapsed:.1f} seconds.",
             "Review changes over both 25% and 5 ms. Repeat flagged cases before attributing a slowdown.",
             "", "| Scenario | Reference ms | Current ms | Change | Review |", "|---|---:|---:|---:|---|"]
    for name, before, after, flag in rows:
        lines.append(f"| {name} | {before:.2f} | {after:.2f} | {after/before-1:+.1%} | {'investigate' if flag else ''} |")
    lines.extend(["", "## Pre-pass work", "",
                  "The control disables one optimization at a time. Each timing is the median of three samples.",
                  "", "| Scenario | Without reuse ms | Current ms | Work counted | Without reuse | Current |",
                  "|---|---:|---:|---|---:|---:|"])
    for key, row in reference.items():
        if "without_reuse" in row:
            control = row["without_reuse"]
            for field, value in control["work"].items():
                lines.append(f"| {key} | {control['ms']:.2f} | {actual[key]['ms']:.2f} | {field} "
                             f"| {value} | {actual[key]['details'][field]} |")
    (folder / "screen.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(rows)} timings in {elapsed:.1f}s. Review {len(review)} changes. See {folder / 'screen.md'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label", help="unused run identifier under .ai/tmp/audit-performance")
    parser.add_argument("--prepass", action="store_true", help="only the five pre-pass measurements")
    parser.add_argument("--worker", choices=SUITES, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if not __debug__ or not args.label.isidentifier():
        parser.error("Use a new identifier and enable assertions.")
    dest = OUTPUT / args.label
    if args.worker:
        worker(args.worker, dest)
    elif dest.exists():
        parser.error("Choose an unused label.")
    else:
        screen(dest, ("prepass",) if args.prepass else SUITES)

"""Exercise each saved reader delivery in a separate checked process."""
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[3]
COMMAND = ROOT / ".ai/skills/audit-specs/scripts/audit-specs.py"


def verify_opening(data, record, pieces):
    """Pin each measurement to the assigned family and its actual check list."""
    keys = [key for key, _ in record["judgments"].values()]
    routes = [data["routes"][key] for key in keys]
    if not routes or any(route[:2] != record["bundle"] for route in routes):
        raise ValueError("Mixed or empty family")
    opening = b"".join((pieces / str(i)).read_bytes() for i in range(1, record["package pieces"] + 1))
    if sha256(opening).hexdigest() != record["prefix"]:
        raise ValueError("Changed package")
    instructions = opening.decode("utf-8").partition("=== The methods and the rules they enforce")[0]
    labels = set(re.findall(r"^Check: (.+)$", instructions, re.M))
    slugs = set(re.findall(r"^([a-z0-9-]+) — ", instructions, re.M))
    if labels != {data["judgments"][k][0] for k in keys} or slugs != {s for r in routes for s in r[2]}:
        raise ValueError("Check list differs from the assignment")


def measure(root, data, record):
    share = record["share"]
    count = record["pieces"]
    pieces = (root / share).with_suffix(".pieces")
    if "bundle" in record:
        verify_opening(data, record, pieces)
    expected = "".join("Piece %d of %d of %s\n%s\n" % (
        i, count, share, (pieces / str(i)).read_bytes().decode("utf-8")) for i in range(1, count + 1))
    start = perf_counter()
    proc = subprocess.run([sys.executable, "-B", "-X", "utf8", str(COMMAND), "--root", str(root),
                           "--show-share", share, "--piece-stream"],
                          input="".join("%d\n" % i for i in range(1, count + 1)), capture_output=True,
                          encoding="utf-8", timeout=75)
    elapsed = perf_counter() - start
    if proc.returncode or proc.stdout != expected.replace("\r\n", "\n"):
        raise ValueError(f"{share} did not reproduce its saved delivery. Exit {proc.returncode}. "
                         f"{proc.stderr[-500:]} {proc.stdout[-150:]}")
    return dict(share=share, pieces=count, seconds=elapsed)


def benchmark(root, assignment):
    data = json.loads(assignment.read_text(encoding="utf-8"))
    if not data["shares"]:
        raise ValueError("Empty delivery")
    return [measure(root, data, record) for record in data["shares"]]


if __name__ == "__main__":
    print(json.dumps(benchmark(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))

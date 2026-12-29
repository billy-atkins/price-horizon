"""Blind reader benchmark. Only the assignment and its pieces go to a reader."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import statistics
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / ".ai/skills/lib"))
import audit_run as audit

FORM = "Construct choice and form"
CASE = "One case to a sentence"
HOME = "specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence"
TABLE = "**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` " + "\\"
# Slugs identify separate expected observations. Never pass the issue lists to the reader.
CASES = [
    (FORM, "Receipt", """A clerk stamps a paid invoice. The clerk leaves an unpaid invoice unstamped.""", ()),
    (FORM, "Routing register", """A reviewer records a lane for each request. Lane accepts only red, amber or green.

**Reference Key:** Request \\
**Required:** Lane

| Request | Lane |
|---|---|
| North | amber |
| South | green |

A reviewer accepts a submission when its prerequisite passes. A failed prerequisite causes rejection. A pending prerequisite defers the submission.""",
     ("constrained-record", "prerequisite-routing")),
    (FORM, "Pickup", f"""A clerk uses the two answers to choose a pickup desk.

{TABLE}
**Conditions:** Paid?, Booked?

| Paid? | Booked? | Desk |
|---|---|---|
| true | true | express |
| true | false | reservations |
| false | - | cashier |""", ()),
    (CASE, "Archive", """A supervisor signs the weekly ledger and a courier delivers the monthly parcels.""",
     ("independent-obligations",)),
    (FORM, "Inspection", """The inspector assigns a blue tag to a sealed crate, a yellow tag to an open crate and a red tag to a damaged crate. Each crate has exactly one of these three conditions.""",
     ("three-way-choice",)),
    (CASE, "Grouping", """Group the applicable checks by evidence as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Semantic Families`](/specs/methodology/semantic-check-methods/reading-units.md#semantic-families) directs.""", ()),
    (FORM, "Dispatch", f"""The clerk assigns a dispatch queue for every combination of the two answers.

{TABLE}
**Conditions:** Packed?, Insured?

| Packed? | Insured? | Queue |
|---|---|---|
| true | - | departure |
| false | true | packing |""", ("uncovered-false-false",)),
    (FORM, "Reference words", """The editor uses these short definitions.

**Reference Key:** Word \\
**Required:** Meaning

| Word | Meaning |
|---|---|
| Trigger | a starting signal |
| Guard | a condition on a transition |""", ()),
    (FORM, "Shift roster", """Every roster entry must use a Shift from the closed set dawn, day and night.

**Reference Key:** Station \\
**Required:** Shift

| Station | Shift |
|---|---|
| West | dawn |
| East | day |""", ("roster-record",)),
    (CASE, "Opening", """An attendant opens the gallery at noon.""", ()),
]
KEY = {f"J{i}": set(issues) for i, (_, _, _, issues) in enumerate(CASES, 1)}
BASE = ROOT / ".ai/tmp/construct-benchmark"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def prepare(folder, whole_method=False):
    texts = audit.Texts(ROOT)
    held = {FORM: audit.methods(ROOT, texts)[FORM], CASE: ([HOME], "", [])}
    if whole_method:
        # Exercise the stock whole-method path with exactly the same methods and governing rules.
        texts.held[audit.READING_UNITS] = []
    data, ids, lines = {"judgments": {}}, {}, []
    for i, (check, title, body, _) in enumerate(CASES, 1):
        path = f"specs/examples/example-{i}.md"
        target = f"## {title}\n\n{body}"
        texts.held[path] = target.splitlines()
        j = f"J{i}"
        unit = f"{path} lines 1-{len(texts.held[path])}"
        data["judgments"][j] = [check, unit, ""]
        ids[j] = [j, digest(target)]
        lines.append(f"- {j} | {check} | {unit}")
    rel = (folder / "share.md").relative_to(ROOT).as_posix()
    share = {"share": rel, "judgments": ids, "alike": {}}
    times = []
    for _ in range(6):
        start = time.perf_counter()
        pieces, refs, overhead, subjects = audit.delivery(texts, data, share, held)
        times.append(round((time.perf_counter() - start) * 1000, 3))
    manifest = "\n".join(["# Reader assignment", "", *lines, "", *refs, ""])
    budget, work, _ = audit.limits(ROOT)
    size = (sum(audit.tokens("\n".join(texts.lines(p))) for p in audit.ENTRY) + audit.BRIEF_TOKENS
            + audit.tokens(manifest) + overhead + subjects
            + sum(audit.tokens(f"Piece {n} of {len(pieces)} of {rel}\n") + 1 for n in range(1, len(pieces)+1)))
    if size + subjects * work > budget:
        raise ValueError("Benchmark exceeds the reader limit")
    share.update(input=size, limit=budget)
    folder.mkdir(parents=True, exist_ok=False)
    path = ROOT / rel
    path.write_text(manifest, encoding="utf-8", newline="\n")
    audit.save_delivery(path, pieces, digest(json.dumps(ids)), share)
    for n, piece in enumerate(pieces, 1):
        if audit.read_piece(ROOT, rel, n) != (len(pieces), piece):
            raise ValueError("Delivery mismatch")
    metrics = dict(targets=ids, key=digest(json.dumps(CASES)), package=digest("".join(pieces)),
                   whole_method=whole_method,
                   input=size, subjects=subjects, pieces=len(pieces), first_ms=times[0],
                   warm_ms=statistics.median(times[1:]), rules=share["ranges"]["method"])
    (folder / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(size, subjects, len(pieces), times)


def score(answers, reviewed):
    """A reviewer matches each distinct reason to a seeded issue, or marks an unsupported flag."""
    if set(answers) != set(KEY) or set(reviewed) != set(KEY):
        raise ValueError("Every assigned judgment needs an answer and a review")
    caught, missed, extra = [], [], []
    for j, expected in KEY.items():
        reasons, labels = answers[j], reviewed[j]
        if not isinstance(reasons, list) or not isinstance(labels, list) or len(reasons) != len(labels):
            raise ValueError(f"Match one label to each reason for {j}")
        if any(not isinstance(r, str) or not r.strip() for r in reasons):
            raise ValueError(f"Empty reason for {j}")
        if set(labels) - expected - {"extra"}:
            raise ValueError(f"Unexpected issue label for {j}")
        caught.extend(sorted(expected.intersection(labels)))
        missed.extend(sorted(expected.difference(labels)))
        extra.extend(j for label in labels if label == "extra")
    return dict(caught=caught, missed=missed, extra=extra,
                clean=sum(not answers[j] for j in KEY if not KEY[j]))


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate judgment")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--score", action="store_true")
    action.add_argument("--piece", type=int)
    action.add_argument("--whole-method", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch("[a-z0-9-]+", args.label):
        parser.error("Use a lowercase label")
    folder = BASE / args.label
    if args.piece is not None:
        path = (folder / "share.md").relative_to(ROOT).as_posix()
        count, text = audit.read_piece(ROOT, path, args.piece)
        print(f"Piece {args.piece} of {count} of {path}\n{text}")
    elif args.score:
        def load(name):
            return json.loads((folder / name).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        if load("metrics.json")["key"] != digest(json.dumps(CASES)):
            raise ValueError("The benchmark changed since preparation")
        result = score(load("answers.json"), load("review.json"))
        print(json.dumps(result, indent=2))
        if result["missed"] or result["extra"]:
            raise SystemExit(1)
    else:
        prepare(folder, args.whole_method)

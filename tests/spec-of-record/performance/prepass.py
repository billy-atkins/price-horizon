"""Isolate the five sources of repeated work in a fresh mechanical check."""
from collections import Counter
from statistics import median
from time import perf_counter_ns
from unittest.mock import patch

import constructs
import spec_checks as checks
import source_text
import modeling._forms as forms
import modeling._read_declarations as read_declarations
import record_types
import spec_rules._coverage as coverage
from support import fixtures

LOAVES = "specs/methodology/loaves.md"
REGISTRY = "specs/methodology/skills/registered-skills.md"
TAG = ".ai/skills/bake-bread/scripts/bake.py"


def sample(operation):
    times = []
    for i in range(3):
        started = perf_counter_ns()
        result, counts = operation()
        times.append((perf_counter_ns() - started) / 1_000_000)
        if i:
            assert previous == (result, counts), operation.__name__
        previous = result, counts
    return dict(ms=median(times), samples=times, result=result, details=counts)


def annotation_cases(fx):
    valid = fx["bread-script-annotated-in-form"].splitlines()
    bad = fx["bread-script-citing-a-loaf-shaped-check"].splitlines()[0]
    files = {LOAVES: fx["loaves-spec-of-a-script-check"], REGISTRY: fx["registry-of-one-skill"],
             "specs/index.md": "| `methodology/` | Methods |\n",
             "specs/methodology/index.md": "| `loaves.md` | Bread |\n"}
    scope = checks.Scope(files)
    assert LOAVES in scope.text_of

    def annotations(lines):
        return [("bake-bread", TAG, i * 2 + 1, text) for i, text in enumerate(lines)]

    # The scan of Python files is outside these two measurements. The first exercises
    # headings alone. The second adds one keyed check and two invalid references.
    headings = annotations([valid[0], valid[2]] * 250)
    records = annotations([valid[1]] * 250 + [bad, bad])
    read, validate = source_text.read, record_types.record_citation

    def targets():
        reads = 0

        def observed(path):
            nonlocal reads
            if path.rel == LOAVES:
                reads += 1
            return read(path)

        with patch.object(coverage, "canon_spec_annotations", return_value=headings), patch.object(source_text, "read", observed):
            assert not checks.canon_spec_findings(scope)
        return len(headings), dict(target_reads=reads)

    def selectors():
        calls = 0

        def observed(*args):
            nonlocal calls
            calls += 1
            return validate(*args)

        with patch.object(coverage, "canon_spec_annotations", return_value=records), patch.object(record_types, "record_citation", observed):
            found = checks.canon_spec_findings(scope)
        assert all("matches 0 records" in message for _, _, _, message in found)
        assert [(path, line) for _, path, line, _ in found] == [(TAG, 501), (TAG, 503)]
        return len(records), dict(validations=calls)

    return targets, selectors


def document_case(fx):
    # More bodies than the Markdown reader holds. No construct declarations.
    documents = {f"docs/{i}.md": fx["tide-guide"] + f"\nStation {i}.\n" for i in range(288)}
    bodies = set(documents.values())
    sections, live = source_text.sections, source_text.strip_fences

    def projections():
        calls = Counter()

        def observed(fn, key):
            def read(text):
                if text in bodies:
                    calls[key] += 1
                return fn(text)
            return read

        with patch.object(source_text, "sections", observed(sections, "sections")), \
                patch.object(source_text, "strip_fences", observed(live, "live")):
            found, warned, _ = constructs.run_checks(documents)
        assert not found and not warned
        return len(bodies), dict(calls)

    return projections


def declaration_case(fx):
    body = fx["watering-need"]
    headings = source_text.sections(body)
    parse = read_declarations._read_declarations

    def declarations():
        calls = 0

        def observed(*args):
            nonlocal calls
            calls += 1
            return parse(*args)

        with forms._reuse_declarations(), patch.object(read_declarations, "_read_declarations", observed):
            for _ in range(2000):
                item, = constructs.declarations(body, headings)
                assert item[1] == "Decision Table" and len(item[3][0]["rows"]) == 4
        return 2000, dict(parses=calls)

    return declarations


def application_case(fx):
    app = "specs/application/"
    files = {"specs/index.md": fx["index-of-specs-holding-an-application"],
             "specs/methodology/glossary/glossary.md": fx["bakery-glossary"],
             "docs/proving.md": fx["proving-leaflet-abbreviated"],
             app + "ovens.md": fx["ovens-recording-dko"]}
    index = fx["index-of-a-bakery-application"].rstrip() + "\n"
    for i in range(80):
        index += f"| `page{i}.md` | Dough |\n"
        files[app + f"page{i}.md"] = fx["proving-leaflet-spelled-out"] * 16
    files[app + "index.md"] = index
    scope = checks.Scope(files)
    equals = source_text.CommitTree.__eq__

    def membership():
        comparisons = 0

        def observed(left, right):
            nonlocal comparisons
            if left.rel.startswith(app):
                comparisons += 1
            return equals(left, right)

        with patch.object(source_text.CommitTree, "__eq__", observed):
            found = checks.abbreviation_findings(scope)
        assert [(path, line) for _, path, line, _ in found] == [("docs/proving.md", 3)]
        return len(scope.text_of), dict(path_comparisons=comparisons)

    return membership


def run():
    fx = fixtures("audit-run", "audit-abbreviations", "audit-glossary", "audit-canon-spec-annotations",
                  "audit-skill-registry", "audit-constructs-decision-tables")
    operations = (*annotation_cases(fx), document_case(fx), declaration_case(fx), application_case(fx))
    cases = {}
    for operation in operations:
        name = "prepass." + operation.__name__
        print(name, flush=True)
        cases[name] = sample(operation)
    return cases

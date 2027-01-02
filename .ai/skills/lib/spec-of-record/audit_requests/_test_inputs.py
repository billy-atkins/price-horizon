"""Test inputs for design documents."""

import reading
import design_evidence
import library_inputs
import project_scope
import project_files
import spec_text
import json
import re
import sys


def case_inputs(root, sets, rows):
    """Map each case to its conservative input closure. No inference of independence within a source file."""
    import importlib.metadata
    import platform
    # Fingerprint the environment passed to pytest, excluding the location and liveness
    # tokens generated for each run. Never persist environment values.
    environment = spec_text.pytest_environment("")
    for key in (spec_text.TEST_RUN_NAMED, spec_text.TEST_RUN_STARTER, "PYTEST_CURRENT_TEST"):
        environment.pop(key, None)
    tools = (sys.executable, sys.version, platform.platform(), importlib.metadata.version("pytest"),
             sorted((dist.name or "", dist.version) for dist in importlib.metadata.distributions()),
             environment)
    environment = design_evidence.result_digest(json.dumps(tools, sort_keys=True).encode())
    digests, links, inputs = {}, {}, {}
    membership = {}
    script_paths = None
    def digest(name):
        if name not in digests:
            digests[name] = design_evidence.file_digest(root / name)
        return digests[name]
    def references(name):
        if name not in links:
            data = (root / name).read_text(encoding="utf8") if digest(name) else ""
            links[name] = {c.file for _, line in project_scope.annotation_lines(data, name)
                           if (m := reading.CANON_ANNOTATION.match(line)) and (c := reading.parse_citation(m[1].strip("`")))
                           and c.file.endswith(".md")}
            links[name].update(re.findall(r"""['"]((?:specs|\.ai/skills)/[\w./-]+\.md)['"]""", data))
            links[name].update(imported(name, data))
        return links[name]

    def imported(name, data):
        """-> the project's files a script imports, wherever in it: each module standing beside it or in the code the
        skills share, so a test set's inputs follow the script's own imports and rest on no list kept by hand. Each
        place the import looks before it finds the module is one too, as where no file stands: a module deleted, or
        added there, changes what the script imports."""
        return library_inputs.dependencies(root, name, data)

    def closure(paths):
        # Follow transitive form dependencies separately from logical references. Missing
        # declared targets stay in the digest, so deletion and restoration both invalidate it.
        pending = list(paths)
        reached = set(paths)
        while pending:
            name = pending.pop()
            if name.endswith(".py"):
                more = references(name)
            elif name.startswith("specs/") and name.endswith(".md"):
                if name not in links:
                    source = (root / name).read_text(encoding="utf8") if digest(name) else ""
                    links[name] = set(re.findall(r"\]\(/(specs/[\w./-]+\.md)(?:#|\))", source))
                more = links[name]
            else:
                continue
            pending.extend(more - reached)
            reached.update(more)
        return reached

    for one in sets:
        if one["files"] is None:
            continue
        shared = set(design_evidence.TEST_SHARED)
        for path in one["files"]:
            if path.endswith("/"):
                shared.update(p.relative_to(root).as_posix() for p in (root/path).rglob("*")
                              if p.is_file() and "__pycache__" not in p.parts)
            else:
                shared.add(path)
        shared.update(p.relative_to(root).as_posix() for p in (root/one["folder"]).rglob("*.py")
                      if p.relative_to(root).as_posix() not in one["tests"])
        shared = closure(shared)
        per_file = {}
        for row in rows:
            name = row["file"]
            if name not in one["tests"]:
                continue
            if name not in per_file:
                per_file[name] = closure({name})
                # Collection declares fixture reads. Repository-wide readers also consume
                # directory membership, including paths not owned by the current suite.
                if "tracked paths" in row.get("repository", ()):
                    tracked = spec_text.tracked(root)
                    membership[name] = sorted(project_files.project_paths(root)[0] if tracked is None else tracked)
                if "test placement" in row.get("repository", ()):
                    for suite in sets:
                        per_file[name].add(suite["folder"] + "/" + design_evidence.TEST_DECLARES)
                        per_file[name].update(suite["tests"])
                if "skill scripts" in row.get("repository", ()):
                    if script_paths is None:
                        script_paths = {p.relative_to(root).as_posix() for skill in spec_text.skill_dirs(root)
                                        for p in (root / ".ai/skills" / skill).rglob("*.py")
                                        if p.is_file()}
                    per_file[name].update(script_paths)
            paths = shared | per_file[name]
            paths.update("%s/%s" % (spec_text.FIXTURES, f) for f, _ in row["reads"])
            paths.update(reading.titles(v)[0] for v in row["script_checks"] if v.startswith("specs/"))
            hashes = {p: digest(p) for p in sorted(paths)}
            if name in membership:
                hashes["<tracked paths>"] = membership[name]
            manual = design_evidence.file_digest(spec_text.manual_attempt(root, name, row["test"]))
            fingerprint = design_evidence.result_digest(json.dumps((environment, row, hashes, manual), sort_keys=True).encode())
            inputs[row["test"]] = (fingerprint, paths)
    # Unresolved references may reach any consumer of canon forms. Include the
    # unassigned files in those consumers' closure so an unchanged retry stays cheap.
    known = set().union(*(paths for _, paths in inputs.values()))
    orphan = {p.relative_to(root).as_posix() for p in (root / "specs").rglob("*.md")} - known
    if orphan:
        fallback = design_evidence.result_digest(json.dumps({p: digest(p) for p in sorted(orphan)}).encode())
        for node, (fingerprint, paths) in inputs.items():
            if any(p.startswith("specs/") and p.endswith(".md") for p in paths):
                inputs[node] = (design_evidence.result_digest((fingerprint + fallback).encode()), paths)
    return inputs


def pass_applies(run, record, fingerprint, identity, parsed):
    """Re-read the original result. Never accept a label, a pending attempt or an ambiguous identity."""
    return result_matches(run, record, fingerprint, identity, parsed, "passed")


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
def result_matches(run, record, fingerprint, identity, parsed, status):
    """A failed result can support an audit finding but cannot authorize reuse."""
    if record.get("status") != status or record.get("inputs") != fingerprint:
        return False
    key = record.get("xml")
    if not isinstance(key, str) or not re.fullmatch("[a-f0-9]{64}", key):
        return False
    cache_key = (key, record.get("revision"))
    if not isinstance(cache_key[1], str):
        return False
    if cache_key not in parsed:
        path = run / "evidence" / (key + ".xml")
        parsed[cache_key] = xml_outcomes(path, cache_key[1]) if design_evidence.file_digest(path) == key else {}
    return parsed[cache_key].get(identity) == status


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
def xml_outcomes(receipt, revision):
    """Only a nonempty, unique set of cases for the requested revision supplies evidence."""
    results, document = design_evidence.read_test_report(receipt)
    outcomes = {r["test"]: r["outcome"] for r in results or []}
    whole = results and len(results) == len(outcomes)
    return outcomes if whole and all(s.get("name") == revision for s in document.iter("testsuite")) else {}

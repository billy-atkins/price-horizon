"""Check work for design documents."""

import design_evidence
import constructs
from . import _canon_tables as design_canon_tables
import search
import project_files
import source_text
import spec_format
import format_forms
import spec_text
import collections
import sys


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def formatting_findings(root, changes):
    """Check all current formatting in changed specs, including a defect inherited from the base."""
    tree = project_files.scope_tree(root)
    rule = "spec-style/formatting.md § Formatting"
    for path in sorted(changes):
        file = root / path
        if source_text.CODE in tree.scopes_of(path) and file.is_file() and not file.is_symlink():
            yield from app_spec_spacing(path, file)
            continue
        if (source_text.SPECS not in tree.scopes_of(path) or not file.is_file() or file.is_symlink()
                or source_text.durable_kind(path) != source_text.OPERATIVE):
            continue
        seen = set()
        for line, name, message in spec_format.findings(file.read_bytes(), path.lower().endswith(".md")):
            # each place left is reported, and each rule a correction is due by once, at its first line
            if name is None or name not in seen:
                yield rule, path, line, message
                seen.add(name)


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
def app_spec_spacing(path, file):
    """Each app-spec annotation of a changed code file whose only fault is its spacing, with the line as the canon
    spaces it, for the builder to write as the code is worked on. An annotation with any other fault is the code
    checks' to report, and stops the work as the canon has it stop."""
    try:
        lines = file.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    except UnicodeDecodeError:
        return
    out = spec_format.Preview(b"")
    spaced = list(lines)
    format_forms.annotations(spaced, ("app",), out, path)
    for line, _ in sorted(set(out.edits)):
        yield ("sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code", path, line,
               "an app-spec annotation out of the canon's spacing, a correction that does not stop the work: write " + spaced[line - 1].strip())


def check_work(value):
    """--check-work DESIGN: the specs' and the code's script checks over the work, the files changed against the files
    before the design's changes: each finding new against them, by the checks as they stood in each tree, each older one
    on a line the work added, every finding where nothing kept those files, and each candidate in the reach the builder
    zooms out to; -> 1 where a finding is reported."""
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    root = design_evidence.repo_root()
    # @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, a finding is new where the copy's files do not give it
    earlier = design_evidence.before(root, design.resolve())
    now = design_evidence.checks_over(root, None)
    found = [tuple(f) for f in now["findings"]] + [tuple(f) for f in now["code"]]
    print("== check-work " + design.stem)
    if earlier is None:
        reported, candidates = found, [(h, [tuple(c) for c in rows]) for h, rows in now["candidates"]]
        code_candidates = [tuple(c) for c in now["code_candidates"]]
        heading = ("nothing kept the files before the design's changes: %d finding%s the scope holds, each to read against "
                   "the builder's own account of the files it changed")
        changes = None
    else:
        then = design_evidence.checks_over(root, earlier.commit, earlier.folder)
        changes, added_lines = design_evidence.work_changes(root, earlier)
        before = collections.Counter((r, p, m) for r, p, _, m in
                                     [tuple(f) for f in then["findings"]] + [tuple(f) for f in then["code"]])
        reported = []
        by_key = {}
        for f in found:
            by_key.setdefault((f[0], f[1], f[3]), []).append(f)
        for key, now_found in by_key.items():
            # matched by rule, file and message, its repeats counted, never by its line; a matched finding on a line
            # the change added is reported too, the change having rewritten what holds it
            added = [f for f in now_found if f[2] and f[2] in added_lines.get(f[1], ())]
            others = sorted((f for f in now_found if f not in added), key=lambda f: f[2])
            new = max(0, len(now_found) - before[key])
            reported += added + others[:max(0, new - len(added))]
        text_of = spec_text.spec_texts(root)
        if constructs.HOME in changes and not design_evidence.application_research_chosen(spec_text.read(design))[0]:
            prior = spec_text.spec_texts(earlier.tree)
            migration = collections.Counter(f for f in design_canon_tables.decision_migration(prior, text_of, prior)
                                            if constructs.in_application_specs(f[1]) and f[1] not in changes)
            deferred = []
            for finding in reported:
                if migration[finding]:
                    migration[finding] -= 1
                    deferred.append(finding)
            if deferred:
                reported = list((collections.Counter(reported) - collections.Counter(deferred)).elements())
                print(f"{len(deferred)} application findings for migration")
                for rule, path, line, message in sorted(deferred):
                    print(f"  {path}:{line}  {rule}\n    {message}")
        try:
            citing = search.citing_places(root)
        except Exception as exc:  # the search's own account of what it requires and lacks
            sys.stderr.write("--check-work finds the places referring to what the work changed by the search the skills share, which "
                             "cannot be run: %s\n" % exc)
            return 2
        reach = {p: {n + 1 for n in lines} for p, lines in search.markdown_reach(text_of, changes, citing).items()}
        for p, lines in search.script_reach(root, changes).items():
            reach.setdefault(p, set()).update(lines)
        candidates = [(h, [tuple(c) for c in rows if c[0] in reach and (not c[1] or c[1] in reach[c[0]])])
                      for h, rows in now["candidates"]]
        before_code = {(c[0], c[2]) for c in then["code_candidates"]}
        code_candidates = [tuple(c) for c in now["code_candidates"] if c[0] in changes or (c[0], c[2]) not in before_code]
        heading = "%d finding%s new against " + "%s, over %d changed file%s" % (
            earlier.name, len(changes), "" if len(changes) == 1 else "s")
    if changes:
        reported.extend(formatting_findings(root, changes))
    by_rule = {}
    for rule, path, line, msg in reported:
        by_rule.setdefault(rule, []).append((path, line, msg))
    for rule in sorted(by_rule):
        print("\n%s" % rule)
        for path, line, msg in sorted(by_rule[rule]):
            print("  %s\n    %s" % ("%s:%s" % (path, line) if line else path, msg))
    print("\n" + heading % (len(reported), "" if len(reported) == 1 else "s"))
    listed = [(h, rows) for h, rows in candidates if rows]
    if code_candidates:
        listed.append(("Candidates for audit-spec-implementation's reading, on a file the change added or changed or "
                       "new since: places to read, not findings",
                       [(p, n, "", what) for p, n, what in code_candidates]))
    if listed:
        print("\nCandidates %s, never findings" % ("in the reach the builder zooms out to" if changes is not None
                                                   else "over the whole scope"))
    for h, rows in listed:
        print("\n" + h)
        for path, line, name, context in sorted(rows):
            print("  %s:%s%s\n    %s" % (path, line, "  [%s]" % name if name else "", context))
    print()
    return 1 if reported else 0

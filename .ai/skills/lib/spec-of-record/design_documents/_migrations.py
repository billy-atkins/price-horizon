"""Migrations for design documents."""

import design_evidence
import constructs
from . import _canon_tables as design_canon_tables
from . import _entries as design_entries
from . import _stand_step as design_stand_step
from pathlib import Path
import spec_text
import collections
import layout
import reading
import sys


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def draft_problems(design, text, root):
    """-> the problems of each step, read in the files its Drafts would leave. A step answers for each finding on a line
    of a Draft's Snippet, a file's, a section's or a keyed item's, and for each finding its change newly causes anywhere in those files, a
    surviving reference or annotation of a part or heading it removes among them. Of a code Draft, its annotations are
    read."""
    # the files before the design's changes while the design is applying, its writing among the files, and while a
    # send-back's or a design reassessment's changes are kept, as check_cited_headings reads a Draft's references then
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # which are the copy's in a project with no last commit
    earlier = design_evidence.before(root) if design_evidence.is_applying(text) or design_evidence.kept_changes(root, text) else None
    source = earlier.tree if earlier else Path(root)
    stood = design_stand_step.stood_steps(text, root, source)
    if not stood:
        return []
    checked = set(spec_text.spec_texts(source))
    problems, definitions = [], {}
    keyed_sections = set()
    source_annotations = None
    code_drafts = {}
    found = None
    for s, before, files, drafts, outside in stood:
        name = s["name"]
        problems += list(outside.values())
        texts = [(d, w) for d, w in drafts if d["info"] == layout.MARKDOWN_INFO or d.get("selector")]
        problems += ["design plan step %s's Draft, line %d: it stands nowhere: %s" % (name, d["line"] + 1, w)
                     for d, w in texts if isinstance(w, str)]
        spans = [(d, w) for d, w in texts if isinstance(w, tuple)]
        for path in {d["path"] for d, _ in spans if not d.get("selector")}:
            if spec_text.durable_kind(path) == spec_text.FIXTURE and path != spec_text.FIXTURES + "/" + spec_text.FIXTURES_INDEX:
                for line, error in spec_text.fixtures_of(files[path])[1]:
                    problems.append(f"design plan step {name}: {path}, line {line}: {error}")
        for draft, _ in spans:
            reason = design_canon_tables.unnecessary_draft(draft, before, files)
            if reason:
                problems.append(f"design plan step {name}'s Draft, line {draft['line'] + 1}: {reason}")
        # a new operative Markdown file a Draft creates is checked as the files it joins are
        checked |= {w[0] for _, w in spans if w[0].endswith(".md") and spec_text.durable_kind(w[0]) == spec_text.OPERATIVE
                    and not design_evidence.is_working_file(w[0])}
        keyed = [(d, w) for d, w in spans if d.get("selector")]
        proposed_code = [d for d, _ in drafts if d["info"] != layout.MARKDOWN_INFO and not d.get("selector")]
        prior_targets, projected_targets = set(), set()
        for draft, _ in spans:
            if draft.get("selector"):
                continue
            path, owner = draft["path"], draft["lineage"]
            prior_targets.update(design_canon_tables.draft_targets(path, before.get(path, ""), owner))
            projected_targets.update(design_canon_tables.draft_targets(path, files[path], owner))
        previous, _ = constructs.draft_conventions(before.get(constructs.HOME, ""))
        proposed, _ = constructs.draft_conventions(files.get(constructs.HOME, ""))
        changed = {d["path"] for d, _ in spans}
        removed_headings = {(path, heading) for path in changed
                            for heading in spec_text.lineages(before.get(path, "")) - spec_text.lineages(files.get(path, ""))}
        if keyed or prior_targets != projected_targets or previous != proposed or removed_headings:
            keyed_sections.update((d["path"], d["lineage"]) for d, _ in keyed)
            keyed_sections.update((path, owner) for path, owner, _ in prior_targets | projected_targets)
            removed = prior_targets - projected_targets
            removed.update((d["path"], d["lineage"], reading.parse_citation(d["place"]).part)
                           for d, _ in keyed if d["operation"] == "remove")
            if removed or removed_headings:
                if source_annotations is None:
                    import spec_checks
                    source_annotations = collections.defaultdict(list)
                    for _, path, line, content in spec_checks.canon_spec_annotations(source):
                        source_annotations[path].append((line, content))
                # Code Snippets describe proposed means. Only untouched sources and explicit
                # annotations from earlier steps can establish a surviving reference here.
                known = dict(source_annotations)
                known.update(code_drafts)
                for draft in proposed_code:
                    known.pop(draft["path"], None)
                for path, annotations in known.items():
                    for line, content in annotations:
                        match = reading.ANNOTATION.match(content)
                        citation = reading.parse_citation(match.group(2)) if match and match.group(1) == "canon" else None
                        if citation and (citation.file, citation.path, citation.part) in removed:
                            problems.append(f"design plan step {name}: {path}, line {line}: annotation cites a removed item: {match.group(2)}")
                        elif citation and (citation.file, citation.path) in removed_headings:
                            problems.append(f"design plan step {name}: {path}, line {line}: annotation cites a removed heading: {match.group(2)}")
        for draft in proposed_code:
            code_drafts[draft["path"]] = [(n, line) for n, line in enumerate(draft["text"].splitlines(), 1)
                                           if reading.ANNOTATION.match(line)]
        if spans:
            # the same checks read the files before the step and after it, a role the step first declares among them. A
            # step changing no decision convention is compared with the reading the step before it ended on
            if found is None or previous != proposed:
                installed = design_canon_tables.prior_decisions(source)
                coverage = {role: installed[role] for role in proposed if role in installed}
                coverage.update(previous)
                old, _, _ = constructs.run_checks({p: before[p] for p in checked if p in before},
                                                  definitions=definitions or design_entries.definitions_in(before),
                                                  citations=True, draft=True, decisions=coverage)
                old += design_canon_tables.heading_findings(before, source)
            else:
                old = found
            if changed & {constructs.HOME, constructs.DIAGRAMS_HOME}:
                definitions = design_entries.definitions_in(files)
            found, _, _ = constructs.run_checks({p: files[p] for p in checked if p in files}, definitions=definitions,
                                                citations=True, draft=True)
            found += design_canon_tables.heading_findings(files, source)

            def identity(finding, state, cache):
                rule, path, line, message = finding
                if path not in cache:
                    cache[path] = state.get(path, "").splitlines()
                lines = cache[path]
                source_line = lines[line - 1].strip() if line and 0 < line <= len(lines) else ""
                return rule, path, message, source_line
            old_lines, new_lines = {}, {}
            existing = collections.Counter(identity(f, before, old_lines) for f in old)
            migration = collections.Counter()
            if constructs.HOME in changed and not design_evidence.application_research_chosen(text)[0]:
                migration.update(identity(f, before, old_lines)
                                 for f in design_canon_tables.decision_migration(before, files, checked)
                                 if constructs.in_application_specs(f[1]) and f[1] not in changed)
                migration -= existing
            ownership = design_evidence.draft_decision_table("Findings of a Step")
            deferred = 0
            for finding in sorted(found, key=lambda f: (str(f[1]), f[2] or 0)):
                rule, path, line, message = finding
                held = [(d, first, lead) for d, (at, first, last, lead) in spans
                        if at == path and line is not None and first + 1 <= line <= last + 1]
                signature = identity(finding, files, new_lines)
                belongs = constructs.evaluate(*ownership, ["Belongs to the step?"], {
                    "New?": not existing[signature], "In the Snippet?": bool(held)})["Belongs to the step?"]
                if existing[signature]:
                    existing[signature] -= 1
                if belongs == "false":
                    continue
                problems += ["design plan step %s's Draft, line %d: %s: %s" % (
                    name, d["line"] + 2 + lead + line - 1 - first, rule, message) for d, first, lead in held]
                if held:
                    continue
                if migration[signature]:
                    migration[signature] -= 1
                    deferred += 1
                else:
                    problems.append("design plan step %s: %s, line %s: %s: %s" % (name, path, line, rule, message))
            if deferred:
                print(f"{name} leaves {deferred} application findings for migration", file=sys.stderr)
        problems += ["design plan step %s's Draft, line %d: %s" % (name, d["line"] + 2 + n, msg)
                     for d in proposed_code
                     for n, msg in design_canon_tables.annotation_findings(d["text"], files, keyed_sections, d["path"])]
    return problems

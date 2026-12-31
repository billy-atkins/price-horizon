"""Comparisons for design documents."""

import design_evidence
from dataclasses import replace
from . import _cold_parts_problems as design_cold_parts_problems
from . import _current_support as design_current_support
from . import _fold_verdicts as design_fold_verdicts
from . import _history as design_history
from . import _research_inputs as design_research_inputs
from . import _stamp_problems as design_stamp_problems
import spec_text


def research_context(design, text, root):
    kept = [] if design_evidence.over_applied(design_evidence.log_entries(text)) else design_evidence.kept_changes(root, text)
    return {"root": root, "kept_paths": kept, "kept": bool(kept), "design_rel": design_evidence.rel_to(design, root)}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § Coverage of Research's Matches
class ResearchWork:
    """One requested state, used for inspection, take-up, frame derivation and approval."""

    def __init__(self, design, history, basis, blobs, ctx, frozen=False):
        self.history, self.basis, self.blobs = history, basis, blobs
        self.folder = design_evidence.input_folder(design)
        self.frozen = frozen
        self.tasks, self.changes, self.readings = {}, {}, {}
        self.gaps = list(history.errors)
        # what the builder is told and nothing waits on
        self.notes = []
        self.saved, self.referring = {}, {}
        for answer in history.answers.values():
            self.consider(answer.goal, answer.area, answer.source(), answer.basis, answer.proof, answer)
        for (goal, origin), (key, area, proof) in history.discovery.items():
            self.consider(goal, area, "none", key, proof, None, origin)

    def recover(self, key):
        if key not in self.saved:
            self.saved[key] = self.blobs.get(key)
            if self.saved[key] is None:
                self.saved[key] = design_evidence.recovered(self.folder, key)
        return self.saved[key]

    def missing(self, proof, answer=None):
        # The inventory supports discovery. An individual answer rests on its own area,
        # its stated context and the search observations protected in each state.
        required = None
        if answer:
            required = {answer.area[0]} | {p[0] for p in design_evidence.place_list(answer.verdict.get("Context", ""))}

        missing = set()
        if answer and answer.basis:
            original = self.recover(answer.basis)
            if original and not design_research_inputs.search_facts_hold(answer, original):
                missing.add("unverified search evidence")
        for key in proof:
            state = self.recover(key)
            if not state:
                missing.add(key)
                continue
            for files in state["files"].values():
                for path, digest in files.items():
                    if required is not None and path not in required:
                        continue
                    if self.recover(digest) is None:
                        missing.add(digest)
        return sorted(missing)

    def covers_match(self, goal, place, search):
        """A discovery answers only matches inside its area and the exact request it read."""
        request = design_evidence.input_key(design_research_inputs.research_request(search))
        for (g, origin), (key, area) in self.history.checked.items():
            if g != goal or not design_evidence.covers(area, place) or (goal, "none", origin) in self.history.open:
                continue
            state = self.recover(key)
            if not state:
                continue
            row = state["searches"].get(request)
            if row and design_evidence.cite(place) in row["places"]:
                return True
        return False

    # @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands
    def consider(self, goal, area, source, key, proof, answer, origin=""):
        """A finished answer stands through any change. Only an unanswered question is owed. A comparison with what
        changed is offered, for the builder to ask for."""
        task = self.history.open.get((goal, source) if answer else (goal, source, origin))
        if task:
            for ref in sorted(task.missing()):
                self.readings[ref] = dict(task.questions[ref], Goal=goal, Source=source,
                                          Cause=ref if task.loss else task.cause if source != "none" else None)
                self.gaps.append("missing answer for %s at %s: %s" % (goal, task.questions[ref]["Place"], ref))
            return
        if not key:
            return
        before = self.recover(key)
        if before is None or self.missing(proof, answer):
            if answer:
                self.notes.append("the evidence of the answer for %s at %s cannot be recovered, so judge whether it "
                                  "still holds: %s" % (goal, design_evidence.cite(area), source))
            return
        after = design_research_inputs.prior_scope(self.basis, before)
        if self.frozen or area is None or before == after or answer and design_research_inputs.only_route_changed(answer, before, after):
            return
        change = design_evidence.input_key([key, after])
        if change not in self.changes:
            self.changes[change] = {"edits": design_research_inputs.changes_in_inputs(before, after, self.recover), "targets": list(after["files"])}
        identity = [goal, design_evidence.cite(area), source, change]
        if origin:
            identity.append(origin)
        if answer:
            identity += [answer.path, design_evidence.report_version(answer.rep), answer.verdict]
        name = "compare-" + design_evidence.input_key(identity)
        self.tasks[name] = {"Comparison": name, "Change": change, "Area": design_evidence.cite(area), "Goal": goal,
                            "Source": source, "interrupted": {}, "prior": key, "missing": []}
        if origin:
            self.tasks[name]["origin"] = origin

    def referring_then(self, area, gone):
        """-> each place that referred to an area when it was read and that the files, as they stand, no longer show
        doing so: its own reference dropped, or, where gone, the area it names gone."""
        target, found, seen = design_evidence.CURRENT_FIXTURES if spec_text.durable_kind(area[0]) == spec_text.FIXTURE else design_evidence.CURRENT_FILES, {}, set()
        for answer in self.history.answers.values():
            state = self.recover(answer.basis) if answer.basis and design_evidence.reaches(answer.area, area) else None
            for path, key in (state["files"].get(target, {}) if state else {}).items():
                now = self.basis["files"].get(target, {}).get(path)
                if (path, key) in seen or not gone and key == now:
                    continue
                seen.add((path, key))
                text = self.recover(key)
                if text is None or area[0] not in text and path != area[0]:
                    continue
                if (path, key) not in self.referring:
                    self.referring[path, key] = design_research_inputs.referring_places(text, path)
                for place, named in self.referring[path, key]:
                    if not design_evidence.covers(area, place) and any(design_evidence.covers(area, p) for p in named):
                        body = self.recover(now) if now and not gone else None
                        if body is None or not design_research_inputs.refers(body, place, area):
                            found[place] = None
        return list(found)

    def referred_then(self, place, area):
        """Whether the place already referred to the area when the area was last read. True where no saved state tells."""
        told = False
        for answer in self.history.answers.values():
            state = self.recover(answer.basis) if answer.basis and design_evidence.reaches(answer.area, area) else None
            if not state:
                continue
            told = True
            for files in state["files"].values():
                text = self.recover(files[place[0]]) if files.get(place[0]) else None
                if text is not None and design_research_inputs.refers(text, place, area):
                    return True
        return not told

    def holds(self, place):
        path, lineage, selector = place
        for files in self.basis["files"].values():
            if path not in files:
                continue
            text = self.recover(files[path])
            if text is not None and (not lineage or lineage in spec_text.lineages(text)):
                if not selector or design_evidence.holds_part(text, lineage, selector):
                    return True
        return False

    def assign(self, path, rep):
        """Check only what this share returns, telling everything it lacks. Other shares remain explicitly outstanding."""
        assignments, lacks, raised = {}, [], set()
        for row in rep["records"][design_evidence.COMPARISONS]:
            name = row.get("Comparison")
            if name not in self.tasks or name in assignments:
                lacks.append("unassigned, stale or duplicate comparison %s: keep one for each comparison assigned" % name)
                continue
            # A historical area identifies the assigned source. Only the places of
            # questions that still need answers must stand in the requested state.
            for question in row.get("Questions", []):
                place = design_evidence.place_of(question["Place"])
                raised.add("%s, %s, %s" % (design_research_inputs.research_entry(rep), name, question["Question"]))
                if not place or not self.holds(place):
                    lacks.append("question has no current place %s: name a place that stands" % question["Place"])
            assignments[name] = self.tasks[name]
        for a in rep["records"]["Read Assessments"]:
            for v in design_evidence.assessment_verdicts(a):
                cause = v.get(design_evidence.ASSESSED_AGAIN_FOR, "").strip("`")
                if cause.startswith("loss-") and cause not in self.readings:
                    lacks.append("unverified loss or obsolete key %s: name the cause this report's assignment gives" % cause)
                for ref in design_evidence.names_of_text(v.get("Answers", "")):
                    if ref not in self.readings and ref not in raised:
                        lacks.append("unassigned, duplicate or obsolete answer %s: answer only a question assigned to "
                                     "this report or raised in it" % ref)
        seal = {"basis": design_evidence.input_key(self.basis), "report": design_evidence.input_key(design_evidence.cleared_report(rep["text"], design_evidence.JUDGMENT)),
                "checked": {t.cause: t.basis for t in self.history.open.values() if t.missing() <= self.readings.keys()},
                "assignments": assignments}
        stood = len(self.history.errors)
        self.history.append(path, rep, seal)
        # what the replay refuses is told with the rest, so that one run tells the writer everything
        lacks = self.history.errors[:stood] + lacks + self.history.errors[stood:]
        if lacks:
            raise ValueError("\n".join(dict.fromkeys(lacks)))
        return seal

    def handoff(self, goal, area, compare=False):
        """Lay out the assignment and exact references for this place and goal: a full reading, or, where the builder
        asks for it, the comparisons with what changed."""
        comparisons = {}
        for name, row in sorted(self.tasks.items()):
            if compare and row["Goal"] == goal and design_evidence.place_of(row["Area"]) == area:
                comparison = {k: row[k] for k in ("Comparison", "Goal", "Area", "Source", "Change")}
                comparisons[name] = dict(comparison, **{"Interrupted Questions": []})
        readings = {ref: row for ref, row in sorted(self.readings.items())
                    if row["Goal"] == goal and design_evidence.place_of(row["Place"]) == area}
        assignment = {"Place": design_evidence.cite(area), "Goals": [goal]}
        if comparisons:
            assignment["Comparison Only"] = [goal]
        return {"Assignments": [assignment], design_evidence.COMPARISONS: list(comparisons.values()), "readings": readings,
                "changes": {row["Change"]: self.changes[row["Change"]] for row in comparisons.values()}}

    def view(self):
        return {"assignments": self.tasks, "changes": self.changes, "readings": self.readings,
                "inventory": self.basis["files"], "searches": self.basis["searches"],
                "questions": [{"source": a.source(), "goal": a.goal, "report": a.path,
                               "reason": a.verdict.get("Reason"), "context": a.verdict.get("Context"),
                               "facts": a.verdict.get("Search Evidence")} for a in self.history.answers.values()]}

    def combine(self, evidence, details=None):
        for answer in self.history.effective():
            area, goal, path = answer.area, answer.goal, answer.path
            design_current_support.combine_answer(evidence, (area, goal), design_evidence.names_of_text(answer.verdict["Impact"]), path)
            if details is not None:
                row = design_current_support.answer_detail(path, area, goal, answer.verdict, [answer.source()], None, answer.basis)
                row["reference"] = answer.reference
                details.append(row)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § The Results Kept at Approval
def research_work(design, text, history, ctx, frozen=False, approval=None, candidate=None):
    folder = design_evidence.input_folder(design)
    if frozen:
        saved = ctx.get("approved", {}).get(design_evidence.SAVED_RESEARCH, {})
        basis, blobs = design_evidence.recovered(folder, saved.get("basis")), {}
        if not basis or saved.get("events") != history.events:
            raise ValueError("missing or changed saved research inputs")
    else:
        reports = history.reports + ([candidate] if candidate else [])
        ctx["returning"] = candidate[0] if candidate else None
        basis, blobs = design_research_inputs.research_inputs(design, text, reports, ctx)
    work = ResearchWork(design, history, basis, blobs, ctx, frozen)
    if approval is not None and not work.gaps:
        for body in blobs.values():
            design_evidence.keep_input(folder, body)
        approval[design_evidence.SAVED_RESEARCH] = {"basis": design_evidence.keep_input(folder, basis), "events": history.events}
    return work


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
def check_research_return(design, path, rep, publish=False):
    text = spec_text.read(design).replace("\r\n", "\n")
    root, folder = design_evidence.repo_root(), design_evidence.input_folder(design)
    entries, plan = design_evidence.log_entries(text), design_evidence.read_plan(text)
    ctx = research_context(design, text, root)
    reports = []
    for i in design_evidence.research_indexes(design, entries, design_evidence.binding(entries, design)):
        kind, n, _ = entries[i]
        earlier = design_evidence.report_file(design, kind, n)
        old = design_evidence.load_report(design, kind, n)
        if (design_evidence.input_mark(old) or rep["records"][design_evidence.COMPARISONS] or any(
                v.get(design_evidence.ASSESSED_AGAIN_FOR, "").startswith("loss-")
                for a in rep["records"]["Read Assessments"] for v in design_evidence.assessment_verdicts(a))) and (
                design_stamp_problems.stamp_problems(root, text, kind, entries[:i], earlier) or design_cold_parts_problems.cold_parts_problems(old, kind)):
            raise ValueError("unverified original report " + str(earlier))
        reports.append((design_evidence.rel_to(earlier, root), old))
    history = research_history(design, text, plan, reports)
    work = research_work(design, text, history, ctx, candidate=(path, rep))
    seal = work.assign(path, rep)
    if publish:
        for body in work.blobs.values():
            design_evidence.keep_input(folder, body)
        design_evidence.keep_input(folder, work.basis)
        again, _ = design_research_inputs.research_inputs(design, text, history.reports, research_context(design, text, root))
        if again != work.basis or spec_text.read(design).replace("\r\n", "\n") != text:
            raise ValueError("research inputs changed during take-up")
        return design_evidence.keep_input(folder, seal)
    return None


def linked_reports(design, text):
    body = design_evidence.carried_forward(design_evidence.frame_parts(text)) or ""
    if "**Links:**" not in body:
        return [], {}
    links = design_evidence.question_links(body)
    entries = design_evidence.log_entries(text)
    versions = {row["Earlier Major"] for row in links}
    earlier = {}
    for end in design_evidence.major_starts(entries):
        for i in design_evidence.read_entries(entries[:end], design_evidence.steer_changes(text), design):
            kind, n, _ = entries[i]
            version = str(design_evidence.entry_version(entries[i])[0])
            if version in versions:
                rel = design_evidence.rel_to(design_evidence.report_file(design, kind, n), design_evidence.repo_root())
                earlier.setdefault(version, {})[rel] = design_evidence.load_report(design, kind, n)
    return links, earlier



def has_research_inputs(reports, design, text):
    if any(design_evidence.input_mark(rep) for _, rep in reports):
        return True
    _, earlier = linked_reports(design, text)
    return any(design_evidence.input_mark(rep) for group in earlier.values() for rep in group.values()) if earlier else False


def research_history(design, text, plan, reports):
    """Bring across individual effective answers, keeping their original question distinct."""
    folder = design_evidence.input_folder(design)
    history = design_history.ResearchHistory(plan)
    links, groups = linked_reports(design, text)
    for version, group in groups.items():
        names = {row["Original Goal"] for row in links if row["Earlier Major"] == version}
        earlier = design_history.replay_research(dict(plan, major=int(version), goals=sorted(names)), list(group.items()), folder)
        history.errors.extend(earlier.errors)
        history.events.update(earlier.events)
        history.reports.extend(earlier.reports)
        for link in links:
            if link["Earlier Major"] != version:
                continue
            goal, old = link["Goal"], link["Original Goal"]
            def carry(task, origin=""):
                rebound = replace(task, goal=goal, origin=origin,
                                  answers={ref: replace(a, goal=goal) for ref, a in task.answers.items()})
                history.open[rebound.key()] = rebound

            for a in earlier.answers.values():
                if a.goal != old:
                    continue
                copied = replace(a, goal=goal)
                history.answers[copied.identity()] = copied
                if a.identity() in earlier.open:
                    carry(earlier.open[a.identity()])
            for (owner, stream), state in earlier.discovery.items():
                if owner != old:
                    continue
                origin = design_evidence.input_key([version, old, stream])
                history.discovery[goal, origin] = state
                if (old, stream) in earlier.checked:
                    history.checked[goal, origin] = earlier.checked[old, stream]
                pending = earlier.open.get((old, "none", stream))
                if pending:
                    carry(pending, origin)
    return design_history.replay_research(plan, reports, folder, history)


def checked_work(design, text, plan, reports, ctx, frozen=False, approval=None):
    history = research_history(design, text, plan, reports)
    return research_work(design, text, history, ctx, frozen, approval)


def fold_supported(design, text, plan, reports, evidence):
    if not has_research_inputs(reports, design, text):
        design_fold_verdicts.fold_verdicts(plan, reports, evidence)
        return []
    frozen = dict(design_evidence.read_design(design)[1]).get("Status") in ("approved", "applying", "complete")
    ctx = research_context(design, text, design_evidence.repo_root())
    if frozen:
        ctx["approved"] = design_current_support.approval_routes(design, text)
    evidence.clear()
    try:
        work = checked_work(design, text, plan, reports, ctx, frozen=frozen)
        work.combine(evidence)
        return work.gaps
    except (OSError, ValueError) as exc:
        return [str(exc)]


# @canon-spec specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work
def files_changed_since(design, text):
    """-> ([(what became of it, path)] of each file changed, added or removed since the research, [the entry of each
    report whose saved state cannot be read, for which nothing can be told]), from the one fingerprint a file the research saved. A file the research read is held to its last reading, and any other to the
    last research that searched it. No commit log is read."""
    import search as searching
    root, folder, entries = design_evidence.repo_root(), design_evidence.input_folder(design), design_evidence.log_entries(text)
    _, earlier = linked_reports(design, text)
    reports = [rep for _, group in sorted(earlier.items(), key=lambda x: int(x[0])) for rep in group.values()]
    reports += [design_evidence.load_report(design, *entries[i][:2]) for i in design_evidence.research_indexes(design, entries, design_evidence.binding(entries, design))]
    active, read_then, last, untold = design_evidence.rel_to(design, root), {}, {}, []
    for rep in reports:
        state = design_evidence.recovered(folder, (design_evidence.recovered(folder, design_evidence.input_mark(rep)) or {}).get("basis")) if design_evidence.input_mark(rep) else None
        if not state:
            untold.append(design_research_inputs.research_entry(rep))
            continue
        last = {path: digest for name, files in state["files"].items() if name in (design_evidence.CURRENT_FILES, design_evidence.CURRENT_FIXTURES, "support")
                for path, digest in files.items()}
        for a in rep["records"]["Read Assessments"]:
            places = design_evidence.place_list(a.get("Area")) + [p for v in design_evidence.assessment_verdicts(a) for p in design_evidence.place_list(v.get("Context"))]
            read_then.update((p[0], last[p[0]]) for p in places if p[0] in last)
    if not last:
        return [], untold
    kept = design_evidence.kept_changes(root, text)
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without a last commit, the kept changes are set aside by reading the copy
    tree, include = design_evidence.before(root).tree if kept else root, design_evidence.sweep_includes(root, text)
    now = {path for kind in (spec_text.OPERATIVE, spec_text.FIXTURE) for path in searching.listed(tree, root, kind) if include(path)}
    out, then = [], dict(last, **read_then)
    for path in sorted(now | then.keys() - {active}):
        body = design_evidence.text_at(tree, path, ()) if path in now else design_evidence.text_at(root, path, kept)
        if path == active or path in now and body is None:
            continue
        if path not in then:
            out.append(("added", path))
        elif body is None:
            out.append(("removed", path))
        elif design_evidence.input_key(body) != then[path]:
            out.append(("changed", path))
    return out, untold

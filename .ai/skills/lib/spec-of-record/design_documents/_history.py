"""History for design documents."""

import design_evidence
from dataclasses import dataclass
from . import _cold_parts_problems as design_cold_parts_problems
from . import _research_inputs as design_research_inputs


# @canon-spec specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict
@dataclass
class ResearchAnswer:
    area: tuple
    goal: str
    path: str
    rep: dict
    verdict: dict
    basis: str
    reference: str = ""
    comparison: str = ""
    proof: tuple = ()

    def source(self):
        parts = [design_research_inputs.research_entry(self.rep), design_evidence.cite(self.area).strip("`"), self.verdict["Goal"]]
        return ", ".join(parts + [x for x in (self.reference, self.comparison) if x])

    def identity(self):
        return self.goal, self.source()


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Interrupted Question
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@dataclass
class ReadingDue:
    source: str
    goal: str
    area: tuple
    cause: str
    basis: str
    questions: dict
    answers: dict
    proof: tuple
    loss: bool = False
    origin: str = ""

    def key(self):
        return (self.goal, self.source, self.origin) if self.source == "none" else (self.goal, self.source)

    def missing(self):
        return self.questions.keys() - self.answers.keys()

    def interrupted(self):
        return {ref: {"claim": q["Claim"], "place": q["Place"],
                      "return": design_research_inputs.research_entry(self.answers[ref].rep) if ref in self.answers else None}
                for ref, q in self.questions.items() if self.source != "none" or ref not in self.answers}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
class ResearchHistory:
    """Replay the immutable reports. Pending replacements hide only their own source."""

    def __init__(self, plan):
        self.plan = plan
        self.answers = {}
        self.open = {}
        self.discovery = {}
        self.errors = []
        self.reports = []
        self.events = {}
        self.checked = {}

    def goal_at_reading(self, rep, spelling):
        identity = design_evidence.resolve_report_name(self.plan, "goal", spelling, design_evidence.report_version(rep))
        return identity[1] if identity else None

    def begin_discovery(self, goal, basis, area):
        if not any(g == goal for g, _ in self.discovery):
            self.discovery[goal, ""] = basis, area, (basis,) if basis else ()

    def effective(self):
        for key, answer in self.answers.items():
            if key not in self.open:
                yield answer

    def finish(self, task):
        key = task.key()
        if task.source == "none":
            for ref, answer in task.answers.items():
                self.answers[answer.identity()] = answer
        if task.missing():
            self.open[key] = task
            return
        self.open.pop(key, None)
        if task.source != "none":
            self.answers.pop(key, None)
            for answer in task.answers.values():
                self.answers[answer.identity()] = answer

    def compare(self, rep, record, basis, assignment):
        if not assignment or any(record[k] != assignment[k] for k in ("Comparison", "Source", "Goal", "Area", "Change")):
            raise ValueError("unassigned or obsolete comparison, source or change")
        # Authenticate the literal spelling before resolving it in the version the reader saw.
        goal = self.goal_at_reading(rep, record["Goal"])
        if not goal:
            return
        source, origin = record["Source"], assignment.get("origin", "")
        discovery = source == "none"
        key = (goal, source, origin) if discovery else (goal, source)
        original = self.answers.get(key)
        result, area = record["Result"], design_evidence.place_of(record["Area"])
        cause = design_research_inputs.research_entry(rep) + ", " + record["Comparison"]
        if not discovery and (not original or area != original.area):
            raise ValueError("comparison has no active original")
        allowed = ("first reading", "no reading") if discovery else ("stands", "reread", "no reading")
        lost = bool(assignment.get("lost"))
        if lost and (result == "stands" or not assignment["interrupted"] and result != "no reading"):
            raise ValueError("lost grounds require a direct reading or a justified retirement")
        if result not in allowed or not record.get("Reason") or record["Reason"] == "none":
            raise ValueError("wrong comparison result or missing grounds")
        questions = record.get("Questions", [])
        if bool(questions) != (result in ("reread", "first reading")):
            raise ValueError("questions required exactly for first reading or reread")
        expected = {}
        for q in questions:
            name, place = q["Question"], design_evidence.place_of(q["Place"])
            ref = cause + ", " + name
            if not place or not name or "," in name or ref in expected or not q["Claim"]:
                raise ValueError("invalid or duplicate reading " + ref)
            if not discovery and not design_evidence.covers(area, place):
                raise ValueError("replacement outside its assigned area " + ref)
            expected[ref] = q
        prior = self.open.get(key)
        earlier = prior.interrupted() if prior else {}
        if assignment.get("interrupted", {}) != earlier:
            raise ValueError("interrupted assignment has changed")
        proof = original.proof if original else self.discovery.get((goal, origin), (None, None, ()))[2]
        if prior:
            proof += prior.proof
        if lost or discovery and assignment.get("missing"):
            proof = ()
        proof = tuple(dict.fromkeys((*proof, basis)))
        task = ReadingDue(source, goal, area, cause, basis, expected, {}, proof, origin=origin)
        seen = set()
        for disposition in record.get("Interrupted Questions", []):
            old = disposition["Earlier"]
            current = design_evidence.names_of_text(disposition["Current"])
            if old not in earlier or old in seen or not disposition["Reason"] or not current:
                raise ValueError("missing, foreign or repeated interruption " + old)
            seen.add(old)
            if current == ["none"]:
                current = []
            refs = [cause + ", " + name for name in current]
            if len(set(refs)) != len(refs) or not set(refs) <= expected.keys():
                raise ValueError("unknown current reading for " + old)
            retained = disposition["Retained"]
            if retained == "none":
                continue
            entry, _, name = retained.rpartition(", ")
            ref = cause + ", " + name
            answer = prior.answers.get(old)
            if (not answer or design_research_inputs.research_entry(answer.rep) != entry or ref not in refs or ref in task.answers
                    or lost or prior.loss or old in assignment.get("unverified", ())
                    or not design_evidence.covers(answer.area, design_evidence.place_of(expected[ref]["Place"]))):
                raise ValueError("no verified return to retain for " + old)
            task.answers[ref] = ResearchAnswer(answer.area, goal, answer.path, answer.rep, answer.verdict,
                                               basis, ref, cause, tuple(dict.fromkeys((*answer.proof, *proof))))
        if seen != earlier.keys():
            raise ValueError("missing interrupted questions " + str(sorted(earlier.keys() - seen)))
        if lost and expected:
            # Each current question now has its own direct key. The disposition
            # supplied the correspondence, never evidence for a verdict.
            task.questions = {"loss-" + design_evidence.input_key([assignment["Comparison"], ref, basis]): q
                              for ref, q in expected.items()}
            task.loss = True
        self.open.pop(key, None)
        if discovery:
            self.discovery[goal, origin] = basis, area, proof
            self.checked[goal, origin] = basis, area
        if result == "stands":
            del self.answers[key]
            original.comparison, original.basis, original.proof = cause, basis, proof
            self.answers[original.identity()] = original
        elif result == "no reading":
            self.answers.pop(key, None)
        else:
            self.finish(task)

    def accept(self, answer, refs, cause, checked_inputs=None):
        if not refs or len(set(refs)) != len(refs):
            raise ValueError("missing or duplicate answer reference")
        tasks = [t for t in self.open.values() if t.goal == answer.goal and set(refs) <= t.questions.keys()]
        if len(tasks) != 1:
            raise ValueError("obsolete, repeated or unassigned answer " + ", ".join(refs))
        task = tasks[0]
        if task.loss and refs != [cause]:
            raise ValueError("each lost question needs its direct reading")
        expected = "" if task.source == "none" else task.cause
        if (cause != expected or task.goal != answer.goal or
                task.basis != answer.basis and (checked_inputs or {}).get(task.cause) != task.basis):
            raise ValueError("wrong cause, goal or inputs for " + refs[0])
        if task.source != "none" and answer.area != task.area:
            raise ValueError("wrong replacement area for " + refs[0])
        for ref in refs:
            place = design_evidence.place_of(task.questions[ref]["Place"])
            if ref in task.answers or not design_evidence.covers(answer.area, place):
                raise ValueError("duplicate answer or wrong place for " + ref)
            task.answers[ref] = ResearchAnswer(answer.area, answer.goal, answer.path, answer.rep, answer.verdict,
                                               answer.basis, ref, "", tuple(dict.fromkeys((*task.proof, answer.basis))))
        self.finish(task)

    def answer_all(self, answer, refs, cause, checked_inputs=None):
        """One reading of a place answers every question due there for the goal, whichever comparison raised each."""
        groups = [(t, [ref for ref in refs if ref in t.questions]) for t in self.open.values() if t.goal == answer.goal]
        groups = [(t, held) for t, held in groups if held]
        causes = ["" if t.source == "none" else t.cause for t, _ in groups]
        if len(groups) < 2 or len(set(refs)) != len(refs) or sum(len(held) for _, held in groups) != len(refs):
            return self.accept(answer, refs, cause, checked_inputs)
        if cause not in causes or not cause and any(causes):
            raise ValueError("wrong cause for " + refs[0])
        for (_, held), each in zip(groups, causes):
            self.accept(answer, held, each, checked_inputs)

    def direct(self, answer, cause, assignment):
        if not assignment:
            existing = [t for t in self.open.values()
                        if t.loss and t.goal == answer.goal and cause in t.missing() and t.area == answer.area]
            if len(existing) != 1 or existing[0].basis != answer.basis:
                raise ValueError("unverified loss or obsolete assignment " + cause)
            existing[0].cause = cause
            self.accept(answer, [cause], cause)
            return
        if cause not in assignment.get("direct", {}):
            raise ValueError("unverified loss or wrong direct assignment " + cause)
        issued = assignment["Goal"]
        if issued != answer.verdict["Goal"] or self.goal_at_reading(answer.rep, issued) != answer.goal:
            raise ValueError("wrong goal for direct assignment " + cause)
        key = answer.goal, assignment["Source"]
        if key not in self.answers or self.answers[key].area != answer.area:
            raise ValueError("no active source for " + cause)
        prior = self.open.get(key)
        if not prior or not prior.loss or prior.basis != answer.basis:
            if assignment["interrupted"] != (prior.interrupted() if prior else {}):
                raise ValueError("unverified interrupted loss")
            self.open[key] = ReadingDue(key[1], key[0], answer.area, "", answer.basis,
                                        assignment["direct"], {}, (answer.basis,), True)
        task = self.open[key]
        task.cause = cause
        self.accept(answer, [cause], cause)

    def append(self, path, rep, seal):
        basis = seal.get("basis", "")
        self.reports.append((path, rep))
        assigned = seal.get("assignments", {})
        for record in rep["records"].get(design_evidence.COMPARISONS, []):
            try:
                self.compare(rep, record, basis, assigned.get(record["Comparison"]))
            except (KeyError, TypeError, ValueError) as exc:
                self.errors.append("%s for %s in %s: %s" % (record.get("Area"), record.get("Goal"), path, exc))
        # a verdict whose take-up kept no evidence of its Area is no answer: kept_verdicts passes it over
        for area, v in design_evidence.kept_verdicts(rep):
            resolved = design_evidence.resolve_report_name(self.plan, "goal", v.get("Goal"), design_evidence.report_version(rep))
            if not area or not resolved or not resolved[1]:
                continue
            goal = resolved[1]
            answer = ResearchAnswer(area, goal, path, rep, v, basis, proof=(basis,) if basis else ())
            cause = v.get(design_evidence.ASSESSED_AGAIN_FOR, "").strip("`")
            try:
                if cause.startswith("loss-"):
                    if "Answers" in v:
                        raise ValueError("loss needs a direct reading")
                    self.direct(answer, cause, assigned.get(cause))
                elif "Answers" in v:
                    self.answer_all(answer, design_evidence.names_of_text(v["Answers"]), cause, seal.get("checked"))
                elif ", " in cause and cause.startswith(design_evidence.JUDGMENT):
                    raise ValueError("a comparison requires its assigned answer references")
                else:
                    previous = [k for k, a in self.answers.items() if a.area == area and a.goal == goal]
                    chosen = cause == design_research_inputs.BUILDERS_CHOICE
                    if basis and not chosen and (len(previous) > 1 or any(k in self.open for k in previous)):
                        raise ValueError("a finding replaces one answer, and several stand here: the builder has the "
                                         "place read again whole, by an assignment of its own")
                    for k in previous:
                        self.open.pop(k, None)
                        del self.answers[k]
                    self.answers[answer.identity()] = answer
                if basis:
                    self.begin_discovery(goal, basis, area)
            except (KeyError, TypeError, ValueError) as exc:
                self.errors.append("%s for %s in %s: %s" % (design_evidence.cite(area), goal, path, exc))
        if basis:
            for search in rep["records"]["Searches"]:
                for goal in design_evidence.names_of_text(search.get("Goals", "")):
                    if current := self.goal_at_reading(rep, goal):
                        self.begin_discovery(current, basis, None)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
def replay_research(plan, reports, folder, history=None):
    history = history or ResearchHistory(plan)
    for path, rep in reports:
        mark = design_evidence.input_mark(rep)
        if mark and design_cold_parts_problems.cold_parts_problems(rep, design_evidence.JUDGMENT):
            history.errors.append("changed protected hand-back for " + path)
            continue
        seal = design_evidence.recovered(folder, mark) if mark else {}
        if mark and (not seal or seal.get("report") != design_evidence.input_key(design_evidence.cleared_report(rep["text"], design_evidence.JUDGMENT))):
            history.errors.append("missing or changed protected research inputs for " + path)
            continue
        if mark:
            history.events[path] = mark
        history.append(path, rep, seal)
    return history

"""Manage audit shares, answers and supporting evidence."""

from ._packing import Packing

import reading
import audit_requests
import audit_selection
import design_evidence
import search

from . import _assignments as audit_assignments
from . import _observation_records as audit_observation_records
from pathlib import Path
import spec_checks
import spec_text
import hashlib
import json
import time


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
def report_item(message):
    """Keep quoted list markers and headings inside this report item, in the form the formatter leaves as written."""
    # A later line stands at the item's text. One that read alone would open a list, a heading or another block
    # stands four spaces beyond it, where it stays the item's text.
    # After a blank line the text is kept as code, as written, so nothing in it is read as Markdown.
    first, *later = message.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out, code = ["- " + first], False
    for line in later:
        code = code or not line.strip()
        if not line.strip():
            out.append("")
        elif code or reading.opens_block(line):
            out.append("      " + line)
        else:
            out.append("  " + line.strip())
    # a blank line parts an item ending in code from what follows it, as the canon's blank lines have it
    return "\n".join(out) + ("\n" if code and out[-1] else "")


class Run(Packing):
    """One run of an audit of the specs: its list, its answers and its shares, kept beside its report."""

    pack = audit_selection.measured(Packing.pack, "Run.pack")

    def __init__(self, root, report):
        self.root, self.report = Path(root).resolve(), Path(report)
        self.file = self.report.with_suffix(audit_selection.RUN)
        self.data = audit_selection.load(self.file)
        self.texts = audit_selection.Texts(self.root, self.data)
        self.held = audit_selection.methods(self.root, self.texts)
        self.store_file = audit_selection.store_path(self.root)
        self.store = audit_selection.load(self.store_file)
        self.boundary_file = self.store_file.with_name("fresh-starts.json")
        self.boundaries = self.read_boundaries()
        self.prints, self.tests = {}, None
        self.given = self.given_prints()
        self.packages = None
        if "routes" in self.data:
            self.prepare_packages()

    def prepare_packages(self, body=None, *, selected=None, references=None):
        """Use the reading inventory when the installed canon supplies one. Small standalone methods stay whole."""
        import audit_packages
        self.packages = None
        if body is None:
            body = "\n".join(self.texts.lines(audit_selection.READING_UNITS) or ())
        if "### Semantic Families" not in body:
            if "routes" in self.data:
                raise ValueError("Missing semantic families for the saved assignments")
            return
        self.packages = audit_packages.Families(self, body, selected, references)
        if "base obligations" not in self.data:
            self.data["base obligations"] = list(self.data["initial"])
            self.packages.distribute(self.data["initial"])
            self.data["initial"] = sorted(self.data["judgments"])

    def read_boundaries(self):
        """Earlier answers must never become available because their exclusion record vanished."""
        limits = audit_selection.load(self.boundary_file)
        witness = self.boundary_file.with_suffix(".receipt")
        if (not isinstance(limits, dict) or any(type(at) is not int or at <= 0 for at in limits.values())
                or self.boundary_file.exists() and not limits and not witness.exists()
                or witness.exists() and (not self.boundary_file.is_file()
                                         or witness.read_text(encoding="ascii") != audit_selection.evidence_digest(limits))):
            raise ValueError("the fresh start record is missing or inconsistent")
        return limits

    def given_prints(self):
        """-> the fingerprints this run's shares hold an answer to."""
        return {print_ for share in self.data.get("shares", []) for _, print_ in share.get("kept", [])}

    @audit_selection.measured
    def script_tests(self):
        """-> what script_tests gives of the run's sub-scopes, the tests collected once as the files stand."""
        if self.tests is None:
            self.tests = audit_assignments.script_tests(self.root, self.report, self.data["scope"])
        return self.tests

    def candidate_index(self, check=None, path=None):
        """Index the inventory together. Follow-up answers can introduce a new check or file later."""
        if not hasattr(self, "_candidates") or (check and path and path not in self._subjects.get(check, ())):
            subjects = getattr(self, "_subjects", {})
            for method, unit, place in self.data["judgments"].values():
                source = self.texts.place(unit, audit_selection.role_of(place))[0]
                if source:
                    subjects.setdefault(method, set()).add(source)
            if check and path:
                subjects.setdefault(check, set()).add(path)
            index = {}
            for heading, listed, _ in audit_selection.measured(spec_checks.candidate_groups)(self.root, subjects):
                named = [c for c in self.held if c in heading]
                for file, line, name, context in listed:
                    index.setdefault(file, []).append(
                        (int(line), named, "%s:%s [%s] %s" % (file, line, name, context)))
                audit_selection.count_work("candidate_records", len(listed))
            self._subjects, self._candidates = subjects, index
        return self._candidates

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def fp(self, key, judgment=None, parent=None):
        if key not in self.prints:
            audit_selection.count_work("fingerprints", 1)
            check, unit, place = judgment or self.data["judgments"][key]
            value = audit_selection.fingerprint(self.texts, self.held, check, unit, place) if check in self.held else ""
            if value and self.packages and (parent or key) in self.packages.routes:
                route = self.packages.routes[parent or key]
                binding = [value, self.packages.identity, route]
                for citation in self.packages.annotations(parent or key):
                    binding.append([citation, self.texts.text(citation, "rule")])
                if "candidate-equivalence" in route[2] or route[4]:
                    source = self.packages.parents[key]
                    binding.extend([self.data["revision"], source])
                    if route[4]:
                        binding.append(self.fp(source))
                value = audit_selection.evidence_digest(binding)
            if value and not place and unit in self.texts.callers:
                dependencies = []
                for target in self.texts.callers[unit]:
                    current = self.texts.units_of(design_evidence.unit_file(target)).get(target)
                    dependencies.append([target, current[0] if current else None])
                value = audit_selection.evidence_digest([value, dependencies])
            path, numbers = self.texts.place(unit, audit_selection.role_of(place))
            candidates = [text for n, checks, text in self.candidate_index(check, path).get(path, ())
                          if check in checks and n in (numbers or ())]
            if value and candidates:
                value = audit_selection.evidence_digest([value, candidates])
            if value and (self.store or self.data.get("separate")):
                # A location-specific answer applies only to this key on this evidence.
                individual = audit_selection.evidence_digest([value, key])
                if individual in self.store or key in self.data.get("separate", {}):
                    value = individual
            self.prints[key] = value
        return self.prints[key]

    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
    def good(self, key, judgment=None):
        """Return whether this judgment has eligible evidence."""
        if self.packages and self.packages.condition(key) != "ask":
            return False
        if self.packages and key in self.packages.routes and "candidate-equivalence" in self.packages.routes[key][2]:
            return self.packages.relation(key) in ("same", "different")
        return bool(self.store) and self.stands(self.fp(key, judgment))

    def stands(self, print_):
        return bool(print_) and bool(self.answers(print_))

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def answers(self, print_):
        boundary = max(self.boundaries.get(print_, 0), self.data.get("since", 0))
        if self.data.get("afresh") and print_:
            self.boundaries[print_] = boundary
        return [a for a in self.all_answers(print_) if self.eligible(a, boundary)]

    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
    def eligible(self, answer, boundary):
        if "support" not in answer or answer.get("at", 0) < boundary:
            return False
        return all(audit_selection.valid_support(self.texts, item) for item in answer.get("support", []))

    def all_answers(self, print_):
        """-> every answer kept on one text, the one that stands first."""
        held = self.store.get(print_)
        return [{k: v for k, v in held.items() if k != "others"}] + held.get("others", []) if held else []

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer
    def hold(self, print_, answers):
        """Keep the answers given on one text, each whole: a finding stands before a satisfied one, whoever gave it."""
        answers = sorted(answers, key=lambda one: one["result"] != "finding")
        self.store.pop(print_, None)
        if answers:
            self.store[print_] = dict(answers[0], **({"others": answers[1:]} if answers[1:] else {}))

    # @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read
    @audit_selection.measured
    def owed(self):
        """Expand coverage into the inventory and return outstanding keys."""
        listed, owed = self.data["judgments"], set()
        for key in sorted(listed):
            if self.packages and self.packages.condition(key) == "inapplicable":
                continue
            if self.good(key):
                continue
            if self.packages and key in self.packages.routes and (
                    self.packages.routes[key][4] or "candidate-equivalence" in self.packages.routes[key][2]):
                owed.add(key)
                continue
            pairs = self.data.get("comparisons", {}).get(key)
            sides = [pairs] if pairs is not None else audit_selection.part_pairs(self.texts, *listed[key])
            for side in sides:
                if self.packages and self.store:
                    # A whole-file answer can cover only parts judged by the same reading.
                    for part in side:
                        if audit_selection.key_of(*part) not in listed:
                            self.fp(audit_selection.key_of(*part), part, parent=key)
                left = [p for p in side if not self.good(audit_selection.key_of(*p), p)]
                if len(left) < len(side) and not (left and pairs is not None):
                    for part in side:
                        child = audit_selection.key_of(*part)
                        listed.setdefault(child, list(part))
                        if self.packages and child not in self.packages.routes:
                            self.packages.routes[child] = self.packages.routes[key]
                            self.packages.parents[child] = self.packages.parents[key]
                    owed.update(audit_selection.key_of(*part) for part in left)
                    break
            else:
                owed.add(key)
        return sorted(owed)

    def written(self, share):
        """-> what tells one state of a share's answers file from another, None while there is no file."""
        file = self.root / share["answers"]
        return hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers
    def answer_locations(self, share, lines):
        """Expand only groups the reader distinguished."""
        ids = dict(share["judgments"])
        locations = set()
        for _, line in lines:
            if isinstance(line, dict) and line.get("kind") in ("answer", "support", "further", "candidate"):
                name = line.get("judgment")
                if isinstance(name, str) and "." in name:
                    locations.add(name.partition(".")[0])
        for j in share.get("alike", {}):
            keys = audit_assignments.asked_as(share, j)
            if j not in locations:
                # A reader may replace an earlier return for this same share.
                for key in keys:
                    if self.data.get("separate", {}).pop(key, None):
                        self.prints.pop(key, None)
                continue
            _, common = ids.pop(j)
            audit_selection.count_work("individual_locations", len(keys))
            for n, key in enumerate(keys, 1):
                self.data.setdefault("separate", {})[key] = True
                self.prints[key] = audit_selection.evidence_digest([common, key])
                ids[f"{j}.{n}"] = [key, self.prints[key]]
        return ids

    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
    @audit_selection.measured
    def take(self, share):
        """Reconcile a share's answers with its question index. Return the number of newly answered texts."""
        given = share["candidates"]
        assigned = {j: self.data["judgments"][k] for j, (k, _) in share["judgments"].items()}
        results, declined, answered, refused, asked, observed = {}, [], set(), [], [], []
        before = {print_ for _, print_ in share.get("kept", [])}
        for print_ in before:
            self.hold(print_, [one for one in self.all_answers(print_) if one.get("share") != share["share"]])
        share["read"], share["kept"], left, added = self.written(share), [], 0, set()
        self.given = self.given_prints()
        raw = (self.root / share["answers"]).read_text(encoding="utf-8", errors="replace").split("\n")
        parsed, supports, invalid = [], {}, set()
        lines = []
        for n, text in enumerate(raw, 1):
            if not text.strip():
                continue
            try:
                lines.append((n, json.loads(text)))
            except ValueError as error:
                refused.append("%s line %d: %s" % (share["answers"], n, error))
        ids = self.answer_locations(share, lines)
        info = {j: self.data["judgments"][k] for j, (k, _) in ids.items()}
        pairs = {j for j, (key, _) in ids.items() if self.packages and
                 "candidate-equivalence" in self.packages.routes[key][2]}
        decisions = {}
        misplaced = set()
        rejected_answers = {}
        for n, line in lines:
            try:
                kind = line["kind"]
                if any(key != key.lower() for key in line):
                    raise ValueError("answer keys must be lowercase")
                if kind == "relationship":
                    j = line["judgment"]
                    if j not in pairs or j in decisions or line["result"] not in ("same", "different", "open") or (
                            not isinstance(line["basis"], str) or not line["basis"].strip()):
                        raise ValueError("one relationship, its result and basis are required for each assigned pair")
                    decisions[j] = line["result"]
                elif kind == "satisfied":
                    if any(info[j][0] == line["check"] for j in pairs):
                        raise ValueError("a relationship requires an explicit decision")
                    if not isinstance(line["except"], list):
                        raise ValueError("except must be an array of judgments")
                    line["check"], line["file"]
                    if any(j not in assigned or assigned[j][0] != line["check"]
                           or (self.texts.place(assigned[j][1])[0] or "") != (line["file"] or "") for j in line["except"]):
                        raise ValueError("an except names no judgment of the share")
                    if not any(check == line["check"] and (self.texts.place(unit)[0] or "") == (line["file"] or "")
                               for check, unit, _ in assigned.values()):
                        raise ValueError("a satisfied line names a check and a file no judgment of the share holds")
                elif kind == "answer":
                    j = line["judgment"]
                    if j in pairs:
                        raise ValueError("use a relationship line for a passage pair")
                    if j not in ids:
                        raise ValueError("an answer names no judgment of the share")
                    if line["result"] == "finding" and ids[j][0] in self.data.get("comparisons", {}):
                        misplaced.add(j)
                        raise ValueError(f"{j} compares revisions. Use further for affected passages. "
                                         "Only their assigned pairs can receive citation findings.")
                    if line["result"] == "satisfied" and "." in j:
                        line["basis"] = ""
                    elif (line["result"] not in ("finding", "open")
                          or not isinstance(line["basis"], str) or not line["basis"].strip()):
                        raise ValueError("an answer needs a finding or open result and a basis")
                elif kind == "candidate":
                    if line["candidate"] not in given or line["judgment"] not in list(ids) + [None] or (
                            line["judgment"] is None and (
                                not isinstance(line["reason"], str) or not line["reason"].strip())):
                        raise ValueError("a candidate line names no candidate of the share, or declines one with no reason")
                elif kind == "support":
                    j, places = line["judgment"], line["places"]
                    if j not in ids or not isinstance(places, list) or not places:
                        raise ValueError("support requires a judgment and its places")
                    for name in places:
                        if not isinstance(name, str) or not name or Path(name).is_absolute() or ".." in Path(name).parts:
                            raise ValueError("invalid support address")
                        evidence = audit_selection.support_at(self.texts, name)
                        if evidence not in supports.setdefault(j, []):
                            supports[j].append(evidence)
                elif kind == "observation":
                    if any(not isinstance(line.get(field), str) or not line[field].strip() for field in ("place", "text")):
                        raise ValueError("an observation needs a place and text")
                elif kind == "further":
                    line["check"], line["searches"]
                    if not isinstance(line.get("reason"), str) or not line["reason"].strip():
                        raise ValueError("a further line needs a reason")
                    if line["check"] not in {check for check, _, _ in info.values()}:
                        raise ValueError("a further line names no check of the share")
                    if line.get("judgment") is not None and info.get(line["judgment"], [None])[0] != line["check"]:
                        raise ValueError("a further line names no judgment of its check in the share")
                    if line["searches"] != "all":  # each search by the names the canon gives its fields, in either case
                        if not isinstance(line["searches"], list) or not all(isinstance(s, dict) for s in line["searches"]):
                            raise ValueError("a further line needs an array of searches and each search must be an object")
                        line["searches"] = [{k.lower(): v for k, v in s.items()} for s in line["searches"]]
                        if not line["searches"] or not all(str(s.get("query", "")).strip() and s.get("kind") for s in line["searches"]):
                            raise ValueError("a further line holds a search with no Kind or no Query")
                        for request in line["searches"]:
                            audit_selection.validate_search(request)

                        if any(s.get("target", search.CURRENT_OPERATIVE) != search.CURRENT_OPERATIVE for s in line["searches"]):
                            raise ValueError("a further line holds a search of another Target than " + search.CURRENT_OPERATIVE)
                else:
                    raise ValueError("a line of no kind the answers' form gives")
                parsed.append((n, line))
            except (ValueError, KeyError, TypeError) as error:
                reason = f"the script's check refused line {n}: {error}"
                if isinstance(line, dict) and line.get("kind") in ("relationship", "answer"):
                    requested = line.get("judgment")
                    if isinstance(requested, str) and requested in pairs:
                        invalid.add(requested)
                    elif isinstance(requested, str) and requested in ids:
                        rejected_answers[requested] = reason
                if isinstance(line, dict) and line.get("kind") == "satisfied":
                    for j, (check, unit, _) in info.items():
                        if check == line.get("check") and (self.texts.place(unit)[0] or "") == line.get("file"):
                            rejected_answers.setdefault(j, reason)
                if isinstance(line, dict) and line.get("kind") in ("support", "further"):
                    requested = line.get("judgment")
                    if isinstance(requested, str) and requested in ids:
                        invalid.add(requested)
                    elif isinstance(requested, str) and requested.partition(".")[0] in share.get("alike", {}):
                        group = requested.partition(".")[0]
                        invalid.update(j for j in ids if j.partition(".")[0] == group)
                    else:
                        invalid.update(j for j in ids if not line.get("check") or info[j][0] == line["check"])
                refused.append("%s line %d: %s" % (share["answers"], n, error))
        for _, line in parsed:
            if line["kind"] == "satisfied":
                for j, (check, unit, _) in info.items():
                    if j in assigned and check == line["check"] and j not in line["except"] and (
                            self.texts.place(unit)[0] or "") == (line["file"] or ""):
                        results.setdefault(j, ("satisfied", ""))
            elif line["kind"] == "relationship":
                result = "open" if line["result"] == "open" else "satisfied"
                results[line["judgment"]] = (result, line["basis"])
            elif line["kind"] == "answer":
                results[line["judgment"]] = (line["result"], line["basis"])
        for n, line in parsed:
            if line["kind"] == "candidate":
                j = line["judgment"]
                if j is not None and (j in invalid or results.get(j, (None,))[0] != "finding"):
                    refused.append("%s line %d: candidate %s names no accepted finding" % (
                        share["answers"], n, line["candidate"]))
                    continue
                answered.add(line["candidate"])
                if line["judgment"] is None:
                    declined.append("%s: %s" % (given[line["candidate"]], line["reason"]))
            elif line["kind"] == "observation":
                observed.append([line["place"], line["text"]])
            elif line["kind"] == "further":
                named = line.get("judgment")  # the comparison the reading follows from, or each of its check's in the share
                asked.append((line["check"], line["searches"], line["reason"], [
                    j for j in ids if j == named or (named is None and info[j][0] == line["check"])]))
        open_files = {c.split(":", 1)[0] for cid, c in given.items() if cid not in answered}

        def keep(key, print_, result, basis, sources, subjects, relationship=None):
            others = self.all_answers(print_)
            own = next((one for one in others if one.get("share") == share["share"]), None)
            if own and (own["result"] == "finding" or result == "satisfied"):
                return  # one reader's finding on a unit stands before its satisfied answer on the file whole
            if own:
                others.remove(own)
            else:
                share["kept"].append([key, print_])
                if not self.stands(print_) and print_ not in before:
                    added.add(print_)
            answer = {"judgment": key, "result": result, "basis": basis, "share": share["share"],
                      "subjects": list(subjects), "at": share["assigned"], "support": sources}
            if relationship:
                answer["relationship"] = relationship
            self.hold(print_, others + [answer])
            self.given.add(print_)
        for j, (key, print_) in ids.items():
            result, basis = results.get(j, (None, ""))
            every = audit_assignments.asked_as(share, j) if j in assigned else [key]
            why = None
            if j in misplaced:
                why = "a citation finding was submitted for a changed source. Return the comparison and its further reading"
            elif j in invalid:
                why = ("missing or conflicting relationship evidence" if j in pairs else
                       "the script's check refused a support or further search declaration")
            elif result is None:
                why = rejected_answers.get(j, "none was written")
            elif any(self.texts.place(self.data["judgments"][k][1])[0] in open_files for k in every):
                why = "the script's check refused it: a candidate of its file stands unanswered"
            elif result == "open":
                why = "its reader left it open: " + basis
            if why:
                self.data.setdefault("unanswered", {}).update((k, {"fingerprint": print_, "why": why}) for k in every)
                left += len(every)
                continue
            keep(key, print_, result, basis, supports.get(j, []), info[j], decisions.get(j))
            for k in every:
                self.data.setdefault("unanswered", {}).pop(k, None)
            # a satisfied answer on a file whole was given on every unit of the file as its reader was given it, so it is
            # kept for each while the file stands so
            if (result == "satisfied" and j not in pairs and self.fp(key) == print_
                    and not (self.packages and self.packages.routes[key][4])):
                for part in [p for side in audit_selection.part_pairs(self.texts, *info[j]) for p in side]:
                    keep(audit_selection.key_of(*part), self.fp(audit_selection.key_of(*part), part, parent=key), result, basis, supports.get(j, []), part)
        # a further line is kept with the answer of each judgment it follows from, so every later list finds it
        sections = self.data.get("comparisons", {})
        for check, searches, reason, following in asked:
            if any(ids[j][0] in sections for j in following):  # a line a section's comparison is among follows from it
                following = [j for j in following if ids[j][0] in sections]
            for print_ in sorted({ids[j][1] for j in following}):
                answers = self.all_answers(print_)
                for own in (one for one in answers if one.get("share") == share["share"]):
                    if [check, searches] not in own.setdefault("further", []):
                        own["further"].append([check, searches])
                    request = [check, searches, reason]
                    if request not in own.setdefault("further reasons", []):
                        own["further reasons"].append(request)
                self.hold(print_, answers)
        share.update(taken=True, left=left, declined=declined, refused=refused, observations=observed)
        taken = [s for s in self.data["shares"] if s["taken"]]
        for part in ("declined", "refused", "observations"):
            self.data[part] = [line for s in taken for line in s.get(part, [])]
        self.data["readers"] = []
        for s in taken:  # a judgment counts once for each it stands for, so the counts are the list's
            total = len(s["judgments"]) + sum(map(len, s.get("alike", {}).values()))
            self.data["readers"].append([s["share"], total - s["left"], s["left"]])
        return len(added)

    # @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule
    @audit_selection.measured
    def owe_further(self):
        """Expand the inventory from the searches attached to eligible answers, retaining their origins."""
        pending = [[check.split(" [", 1)[0], searches, [key]] for key in sorted(self.data["judgments"]) if self.good(key)
                   for one in self.answers(self.fp(key)) for check, searches in one.get("further", [])]
        previous = self.data.get("furthered", [])
        if previous == pending:
            return
        if any(line not in pending for line in previous):
            # Drop a chain whose initiating answer ceased to stand, including a cycle.
            self.data["judgments"] = {k: self.data["judgments"][k] for k in self.data["initial"]}
            self.data.pop("furthered", None)
            return self.owe_further()
        self.data["furthered"] = pending
        selection = self.data.get("selection", {})
        if selection.get("kind") == "deep" and selection.get("all") and "base revision" not in self.data:
            # The complete current inventory already includes both ends of every rule pair.
            pending = [line for line in pending if line[0] != audit_selection.RULE_LIVES]
            if not pending:
                return
        listed, sections, reached = {}, self.data.get("comparisons", {}), []
        populations = {}

        def governed(check):
            if check not in populations:
                only = audit_selection.Selection(self.root, targeted=True)
                only.needs = lambda method: method == check
                only.includes = lambda method, unit: method == check
                additional = audit_selection.Texts(self.root)
                additional.resume_comparisons = True
                audit_selection.count_work("followup_inventories", 1)
                every = audit_selection.judgments(self.root, additional, self.data["scope"],
                                  comparisons=self.script_tests()[1], selection=only)[0]
                self.data.setdefault("fixture readers", {}).update(additional.readers)
                self.texts.readers = self.data["fixture readers"]
                populations[check] = {k: list(v) for k, v in every.items() if v[0] == check}
            return populations[check]
        tree, scope = spec_text.scope_tree(self.root), set(self.data["scope"])
        engine = search.search_of(self.root)

        def matches(searches):
            for asked in searches:
                result = audit_selection.measured(audit_selection.search_result, "search.further")(engine, asked)
                if getattr(result, "completeness", None) != "complete" or (
                        asked["kind"] == "code structure" and result.coverage != "verified"):
                    raise ValueError("further search does not bound the affected set")
                yield from result.places
        try:
            for check, searches, keys in pending:
                pairs = [pair for key in keys for pair in sections.get(key, ())]
                if pairs and searches != "all":
                    try:
                        found = [(m.path, set(range(m.first, m.last + 1))) for m in matches(searches)]
                    except (ValueError, OSError, KeyError):
                        pass  # a search without a reliable bound requires every governed pair
                    else:
                        pairs = [pair for pair in pairs if any(
                            path == self.texts.place(pair[2])[0] and numbers & self.texts.place(pair[2])[1] for path, numbers in found)]
                if any(key in sections for key in keys):
                    listed.update((audit_selection.key_of(*pair), list(pair)) for pair in pairs)
                    continue
                if [check, searches] in reached:
                    continue  # one line kept with several answers of its check reaches the same places once
                reached.append([check, searches])
                if searches == "all":
                    listed.update(governed(check))
                    continue
                try:
                    hits = {}
                    for match in matches(searches):
                        if scope & set(tree.sub_scopes_of(match.path)):
                            hits.setdefault(match.path, set()).update(range(match.first, match.last + 1))
                except (ValueError, OSError, KeyError):
                    audit_selection.count_work("unbounded_followups", 1)
                    listed.update(governed(check))
                    continue
                if not hits:
                    audit_selection.count_work("empty_followups", 1)
                    continue
                # A pair can be discovered only from its other side. Preserve that search for a positive hit.
                audit_selection.count_work("followup_files", len(hits))
                for key, judgment in governed(check).items():
                    _, unit, place = judgment
                    if check == audit_selection.RULE_LIVES and place:
                        # A pair's stored order is lexical. A hit on either end reaches it.
                        subjects = [(unit, "pair"), (place, "pair")]
                    elif check == audit_selection.HOME_HOLDS:
                        subjects = [(place, "pair")]
                    else:
                        subjects = [(unit, audit_selection.role_of(place))]
                    for subject, role in subjects:
                        path, lines = self.texts.place(subject, role)
                        if path in hits and hits[path].intersection(lines):
                            listed[key] = judgment
                            break
        finally:
            engine.close()
        for key, value in listed.items():
            self.data["judgments"].setdefault(key, value)
        if self.packages:
            self.packages.distribute(listed)
        self.owe_further()  # a judgment so listed may hold a kept answer with a further line of its own

    # @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run
    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
    @audit_selection.measured
    def join(self):
        """Take in what the readers wrote since the last join, in any pass, then pack the next pass or end the run -> the
        shares still to read, of this pass while one has no answers file and of the next pass after, empty as the run
        ends. An ended run packs no more: joined again it takes in what a reader wrote late, and raises ValueError where
        a judgment its report accounts for is owed again, the files having changed. A run packed in another form raises
        ValueError too, and nothing of it changes."""
        if self.data.get("form") != audit_selection.FORM:
            raise ValueError("another version of this script packed the run, so this one cannot join its answers: %s stands "
                             "as it was written, and --pack-shares starts a run of its own" % self.report.as_posix())
        if self.data.get("incomplete") or not audit_selection.inventory_stands(self.data):
            raise ValueError("the prepared inventory is incomplete or changed")
        if design_evidence.evidence_revision(self.root) != self.data["revision"]:
            raise ValueError("the run has ended, and the files it read have changed since packing" if self.data.get("ended")
                             else "the files changed since packing, start a new audit")
        if self.data.get("since", 0) < audit_requests.requested_boundary(self.root, self.report, self.data.get("afresh", False)):
            raise ValueError("answers predate the fresh attempt")
        self.boundaries.update(self.read_boundaries())
        late = [s for s in self.data.get("shares", []) if self.written(s) not in (None, s.get("read"))]
        for share in late:
            path = self.root / share["share"]
            folder = path.with_suffix(".pieces")
            index = folder / "index.json"
            info = audit_selection.load(index)
            if (not info or hashlib.sha256(index.read_bytes()).hexdigest() != share.get("receipt")
                    or info["revision"] != self.data["revision"] or info["share"] != share["share"]
                    or info["index"] != hashlib.sha256(path.read_bytes()).hexdigest()
                    or any(hashlib.sha256((folder / str(n)).read_bytes()).hexdigest() != digest
                           for n, digest in enumerate(info["pieces"], 1))):
                raise ValueError("delivery changed since assignment")
        if self.data.get("ended"):
            left = {key: value["fingerprint"] for key, value in self.data["unanswered"].items()}
            if any(left.get(key) != self.fp(key) for key in self.owed()):
                raise ValueError("the run has ended, and the files it read have changed since: %s stands as it was "
                                 "written, and --pack-shares starts a run of its own over the files as they stand"
                                 % self.report.as_posix())
            if not late:
                return []
        for share in late:
            self.data["added"] = self.data.get("added", 0) + self.take(share)
        audit_selection.save(self.store_file, self.store)
        # a share whose every judgment another share's late answers have settled leaves nothing to read
        unread = [s for s in self.data.get("shares", []) if not s["taken"]
                  and not all(self.good(key) for key, _ in s["judgments"].values())]
        if unread and not self.data.get("ended"):  # a share no reader has started is still this pass's, at its own size
            audit_selection.save(self.file, self.data)
            return unread
        self.owe_further()
        outstanding = self.owed()
        ready = not self.packages or any(self.packages.condition(k) == "ask" for k in outstanding)
        if outstanding and ready and self.data.get("added") and not self.data.get("ended"):
            more = self.pack()
            if more:
                return more
        self.data["ended"] = True
        for key in outstanding:
            # the text a judgment is left on is the one standing as the run ends, whatever stood as it was packed
            waiting = self.packages and self.packages.condition(key) == "open"
            why = "candidate equivalence is unresolved" if waiting else "none was written"
            self.data.setdefault("unanswered", {}).setdefault(key, {"why": why})["fingerprint"] = self.fp(key)
        owed = set(outstanding)  # one answered or covered since it was left unanswered is no longer owed
        self.data["unanswered"] = {k: v for k, v in self.data.get("unanswered", {}).items() if k in owed}
        audit_selection.save(self.file, self.data)
        self.write_report()
        return []

    def without_cases(self):
        """Report readings without script cases in this assignment."""
        cases = self.data.get("cases", {})
        results, owed = {}, set(self.owed())
        for key, (check, _, _) in sorted(self.data["judgments"].items()):
            given = self.answers(self.fp(key))[0]["result"] if self.good(key) else None if key in owed else "covered by other answers"
            results.setdefault(check.split(" [", 1)[0], []).append(given)
        return design_evidence.checks_without_cases(cases, results)

    # @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
    def finding(self, key):
        """-> what the report says of a finding: each reader's Basis, the judgment a reader was given where this one only
        shares its texts, and that readers differed where another found the texts satisfied."""
        answers = self.answers(self.fp(key))
        found = [one for one in answers if one["result"] == "finding"]
        said = " Another reader's Basis: ".join(dict.fromkeys(one["basis"] for one in found))
        if key not in [one["judgment"] for one in found]:
            said += " The reader was given the same texts as `%s`." % found[0]["judgment"]
        if len(found) < len(answers):
            said += " Readers differed: %d of %d answers on these texts found them satisfied." % (
                len(answers) - len(found), len(answers))
        return said

    def describe_coverage(self, lines, tree, selection):
        """Report file membership separately from readings, without expanding excluded comparisons."""
        data = self.data
        catalog = audit_selection.Selection(self.root, targeted=True)
        closed, gaps, companions = {}, {}, set()
        for key, (check, unit, place) in data["judgments"].items():
            if self.packages:
                check = self.packages.routes[key][3]
            subject, partner = (place, unit) if check == audit_selection.HOME_HOLDS and audit_selection.role_of(place) == "pair" else (unit, place)
            path = self.texts.place(subject)[0] or subject
            label = "change" if data.get("base revision") else catalog.label(check, subject)
            by_file = gaps if key in data["unanswered"] else closed
            by_file.setdefault(path, set()).add(label)
            if audit_selection.companion_kind(partner) == "source":
                companions.add(self.texts.place(partner)[0])
        if selection["excluded"]:
            lines.append("- Excluded comparisons were not counted. Their exact size is unknown.")
        applicable = set().union(*closed.values(), *gaps.values())
        empty = set(selection["include"]) - applicable
        if empty:
            lines.append("- Selected additions with no judgments: " + ", ".join(sorted(empty)))
        for path in data["files"]:
            scopes = sorted(set(tree.sub_scopes_of(path)) & set(data["scope"]))
            reads = ", ".join(sorted(closed.get(path, ()))) or "no completed judgment"
            if path in gaps:
                reads += ". Open: " + ", ".join(sorted(gaps[path]))
            lines.append("- `%s` (%s) — %s" % (path, ", ".join(scopes), reads))
        for other in sorted(companions - set(data["files"]) - {None}):
            lines.append("- Evidence only outside the selected files: `%s`" % other)

    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
    def repair_status(self, old):
        """A line number or a missing complaint cannot by itself establish a repair."""
        key = old["key"]
        check, unit, place = old["subjects"]
        if not self.data["prior"]["preserved"]:
            return "undecided (original state unavailable)"
        names = [unit, place] if audit_selection.companion_kind(place) == "source" else [unit]
        for name in names:
            if self.texts.place(name)[0] is None:
                return "undecided (removed or moved subject)"
        if any(audit_selection.LINES.match(name) for name in names) or self.data["judgments"].get(key, old["subjects"]) != old["subjects"]:
            return "undecided (ambiguous correspondence)"
        if key not in self.data["judgments"]:
            return "undecided (reading omitted)"
        if not self.good(key):
            return "undecided (present evidence unavailable)"
        if key in self.data["findings"]:
            if self.data["findings"][key]["basis"] == old["basis"]:
                return "outstanding"
            return "undecided (changed finding)"
        if self.fp(key) == old["fingerprint"]:
            return "undecided (unchanged evidence)"
        return "resolved by current answer " + self.fp(key)

    # @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
    @audit_selection.measured
    def write_report(self):
        """Write the run's one report from the kept answers and the readers' files: each judgment of the list once,
        owed no answer, a finding among its Findings, or among its Unanswered judgments."""
        data = self.data
        findings = [(k, self.finding(k)) for k in sorted(data["judgments"])
                    if self.good(k) and self.answers(self.fp(k))[0]["result"] == "finding"]
        data["findings"] = {k: {"basis": basis, "subjects": data["judgments"][k], "fingerprint": self.fp(k)}
                            for k, basis in findings}
        tree = spec_text.scope_tree(self.root)
        warned = []
        keep = (lambda p: any(s in tree.sub_scopes_of(p) for s in data["scope"])) if data["scope"] else (lambda p: True)
        script = [f for f in audit_selection.report_checks(self.root, warned) if keep(f[1])]
        lines = ["# Audit of the specs", "", "**Revision:** %s \\" % data["revision"],
                 "**Scope:** %s" % ", ".join(data["scope"])]
        if data.get("base revision"):
            lines[-1] += " \\"
            lines.append("**Base Revision:** %s" % data["base revision"])
        selection = data.get("selection", {})
        if selection:
            lines += ["", "## Coverage", "",
                      "- Audit: " + selection["kind"], "- Catalog: " + selection["catalog"],
                      "- Additions: " + (", ".join(selection["include"]) or "none"),
                      "- Excluded: " + (", ".join(selection["excluded"]) or "none"),
                      "- Files in scope: %d" % len(data["files"])]
            self.describe_coverage(lines, tree, selection)
        lines += ["", "## Findings", ""] + ([report_item("**%s.** %s" % f) for f in findings] or ["none"])
        prior = data.get("prior")
        if prior:
            repairs = ["", "## Repair Results", "", "Earlier report: `%s` on %s" % (prior["path"], prior["revision"])]
            if prior.get("unanswered"):
                repairs.append("- Earlier unanswered judgments: %d" % len(prior["unanswered"]))
            if prior["missing"]:
                repairs.append("- Undecided: earlier finding evidence unavailable")
            data["repairs"] = {}
            for identity, old in prior["issues"].items():
                key = old["key"]
                status = self.repair_status(old)
                data["repairs"][identity] = status
                repairs.append(report_item("%s: %s. Earlier evidence at %s: %s" % (key, status, old["revision"], old["basis"])))
            for key, item in data["findings"].items():
                if key not in (prior["findings"] or {}) or prior["findings"][key]["basis"] != item["basis"]:
                    repairs.append("- Newly observed: " + key)
        lines += ["", "## Script Checks", ""] + ([report_item("`%s:%s` %s: %s" % (p, n, r, m)) for r, p, n, m in sorted(script)] or ["none"])
        lines += ["", "### Warnings", ""] + ([report_item("`%s:%s` %s" % (p, n, m)) for _, p, n, m in sorted(w for w in warned if keep(w[1]))] or ["none"])
        lines += ["", "## Candidates Declined", ""] + ([report_item(d) for d in data.get("declined", [])] or ["none"])
        lines += ["", "## Review Observations", ""] + audit_observation_records.observation_records(data.get("observations", []))
        lines += ["", "## Unanswered Judgments", ""] + ([
            report_item("**%s.** %s Fingerprint `%s`." % (k, v["why"].rstrip(".") + ".", v["fingerprint"])) for k, v in sorted(data["unanswered"].items())] or ["none"])
        good = [k for k in data["judgments"] if self.good(k)]
        by_run = sum(self.fp(k) in self.given for k in good)
        covered = set(data["judgments"]) - set(good) - set(data["unanswered"])
        if set(good) & set(data["unanswered"]) or set(self.owed()) != set(data["unanswered"]):
            raise ValueError("audit inventory does not reconcile")
        data["accounted"] = len(good) + len(covered) + len(data["unanswered"])
        data["origins"] = {self.fp(k): [[a["share"], a["at"]] for a in self.answers(self.fp(k))] for k in good}
        data["covered"] = sorted(covered)
        excluded = {k: self.packages.parents[k] for k in covered
                    if self.packages and self.packages.condition(k) == "inapplicable"}
        if self.packages:
            data["inapplicable"] = excluded
        data["answered"] = {k: self.fp(k) for k in good}
        data["boundaries"] = {fp: self.boundaries[fp] for fp in data["origins"] if fp in self.boundaries}
        lines += ["", "## Measurements", "", "- Judgments on the list: %d" % len(data["judgments"]),
                  "  - answered by this run's readers: %d" % by_run,
                  "  - answered by an answer kept before: %d" % (len(good) - by_run),
                  "  - covered by the answers on their parts: %d" % (len(covered) - len(excluded)),
                  *(["  - ownership inapplicable after comparing the rules: %d" % len(excluded)] if excluded else []),
                  "  - unanswered: %d" % len(data["unanswered"]),
                  "- Readers started: %d" % len(data.get("readers", []))]
        lines += ["- `%s`: %d answered, %d left" % tuple(r) for r in data.get("readers", [])]
        lines += ["- Answers the script's check refused: %d" % len(data.get("refused", []))]
        lines += ["  - " + r for r in data.get("refused", [])]
        seen, repeated = {}, {"source": 0, "method": 0, "earlier": 0}
        for share in data["shares"]:
            for kind, files in share.get("ranges", {}).items():
                for path, spans in files.items():
                    prior_lines = seen.setdefault(path, set())
                    for first, last in spans:
                        numbers = range(first, last + 1)
                        repeated[kind] += len(prior_lines.intersection(numbers))
                        prior_lines.update(numbers)
        data["repeated lines"] = repeated
        lines += ["- Repeated %s lines across shares and passes: %d" % item for item in repeated.items()]
        lines += ["- Distinct questions: %d" % len({self.fp(k) or k for k in data["judgments"]}),
                  "- Preparation to first work (seconds): %.3f" % (data.get("prepared", 0) - data.get("started", 0)),
                  "- Elapsed (seconds): %.3f" % (time.time() - data.get("started", time.time())),
                  "- Delivered input (estimated tokens): %d" % sum(s.get("input", 0) for s in data["shares"]),
                  "- Reader opening and index (estimated tokens): %d" % sum(s["entry"] for s in data["shares"]),
                  "- Source body (estimated tokens): %d" % sum(s["body"] for s in data["shares"]),
                  "- Retry shares: %d" % sum(s.get("factor", 1) < 1 for s in data["shares"]),
                  "- Oversized questions: %d" % len(set(data.get("oversized", []))),
                  "- Oversized packing attempts: %d" % len(data.get("oversized", [])),
                  "- Judgments still blocked by size: %d" % len(set(data.get("size blocks", data.get("oversized", [])))
                                                               & set(data["unanswered"])),
                  "- Retrieval time and actual reader usage: unknown",
                  "- Fresh input, cache reads and writes, parent and output tokens: unknown"]
        if prior:
            lines += repairs
        cases = self.report.with_suffix(".cases.json")
        lines += ["", "## Case Results", ""] + (["```json", cases.read_text(encoding="utf-8").strip(), "```"]
                                                if cases.is_file() else ["none recorded"])
        if design_evidence.evidence_revision(self.root) != data["revision"] or not audit_selection.inventory_stands(data):
            raise ValueError("audit inputs changed before the report was completed")
        self.report.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        audit_selection.seal_report(self.report, data)
        audit_selection.save(self.file, data)

"""Scoring for search."""

import source_text
from pathlib import Path
from . import _identity as search_identity
from . import _requirements as search_requirements
from . import _tokens as search_tokens
import search_targets
import collections
import functools
import re


def operative_files(root, committed=False):
    """-> [path from the root] of every operative file, as the files stand or, committed, as the last commit holds
    them, listed with no search run and no index opened: nothing the search requires is asked for, but git for the
    committed files, the search stopping as `committed_tree` has it where they cannot be read."""
    root = Path(root).resolve()
    return search_targets.listed(search_requirements.committed_tree(root)[1] if committed else root, root, source_text.OPERATIVE)


def fixture_files(root, committed=False):
    """-> [path from the root] of every fixture file, as the files stand or, committed, as the last commit holds them,
    listed as `operative_files` lists the operative files."""
    root = Path(root).resolve()
    return search_targets.listed(search_requirements.committed_tree(root)[1] if committed else root, root, source_text.FIXTURE)


def comparable_counts(text):
    """Explicit cardinals keyed by the counted noun and the action in their sentence."""
    numbers = "zero one two three four five six seven eight nine ten".split()
    counts = collections.defaultdict(set)
    for sentence in re.split(r"[.!?;]", text.lower()):
        for match in re.finditer(r"\b(\d+|" + "|".join(numbers) + r")\s+([a-z]+)\b", sentence):
            value, noun = match.groups()
            others = set(search_tokens.stems(sentence[:match.start()] + " " + sentence[match.end():]))
            counts[noun.rstrip("s")].add((int(value) if value.isdigit() else numbers.index(value), frozenset(others)))
    return counts


def prerequisite_roles(text):
    """Subjects explicitly waived as prerequisites, and existing subjects governed by a rule."""
    waived = re.findall(r"\bno\s+(\w+)\s+(?:is|was|will be)\s+(?:needed|required|necessary)\b", text, re.I)
    governed = re.findall(r"(?:^|[.!?]\s+)(?:a|an|each|every|the)\s+(\w+)\b", text, re.I)
    return {s for word in waived for s in search_tokens.stems(word)}, {s for word in governed for s in search_tokens.stems(word)}
_KEPT_SCORES = {}


class PassageScores:
    """Query evidence for distinct passage and sentence views in the permitted files, and the views standing nearest
    a vector. What the files alone decide, the views, their vectors, the reference links and each view's background,
    is read once and kept by the process while the files stand, since the serving process opens a search for each
    call. Only how near each view stands to what was asked is worked out at each search."""

    def __init__(self, engine, narrowed, units):
        import numpy as np
        self.np = np
        self.engine = engine
        kept = _KEPT_SCORES  # one state at a time: the last index, target, snapshot and narrowing asked
        state = (str(engine.root), str(engine.scratch), engine.target, engine.commit, engine.snapshot_code(), repr(narrowed))
        if kept.get("state") != state:
            self._read(narrowed)
            self._backgrounds()
            self._citation_links()
            kept.clear()  # replaced only once all three are read, so a reading that fails keeps nothing half read
            kept.update(state=state, held={k: v for k, v in vars(self).items() if k not in ("np", "engine")})
        vars(self).update(kept["held"])
        queries = np.stack([np.frombuffer(raw, dtype="<f4") for group in units for _, raw in group])
        self.similarity = np.einsum("vf,qf->vq", self.matrix, queries).max(axis=1)

    def _read(self, narrowed):
        np, engine = self.np, self.engine
        self.texts, self.views, self.sections = {}, {}, collections.defaultdict(list)
        self.locations = {}
        self.edges = collections.defaultdict(set)
        vectors = []
        starts = []
        sentence_views, sentence_starts, self.sentence_pids = [], [], []
        rows = engine.db.execute("""
            select p.id, f.path, p.lineage, p.line_start, p.line_end, p.text, e.vector
            from files f join passages p on p.sha=f.sha join embeddings e on e.text_sha=p.text_sha
            order by p.id, f.path""")
        for pid, path, section, first, last, text, vector in rows:
            if not engine._within(path, narrowed):
                continue
            self.sections[path, section].append((pid, first, last))
            if pid in self.views:
                continue
            starts.append(len(vectors))
            self.texts[pid] = text
            self.locations[pid] = (path, first, last, text)
            views = self.views[pid] = {text: len(vectors)}
            vectors.append(np.frombuffer(vector, dtype="<f4"))
            first_sentence = len(sentence_views)
            for part, raw in engine.db.execute("""
                    select s.text, e.vector from sentences s join embeddings e on e.text_sha=s.text_sha
                    where s.pid=? order by s.id""", (pid,)):
                if part not in views:
                    views[part] = len(vectors)
                    vectors.append(np.frombuffer(raw, dtype="<f4"))
                sentence_views.append(views[part])
            if len(sentence_views) > first_sentence:
                sentence_starts.append(first_sentence)
                self.sentence_pids.append(pid)
        self.starts = np.array(starts, dtype=int)
        self.pids = list(self.views)
        self.sentence_views, self.sentence_starts = np.array(sentence_views, dtype=int), np.array(sentence_starts, dtype=int)
        self.matrix = np.asarray(vectors, dtype=np.float32).reshape(-1, search_identity.DIMENSIONS)

    def _citation_links(self):
        """Bind explicit applications to individual provisions. Ambiguous or routing references keep their words."""
        stop = set(search_tokens.stems("a an as at be by for from has have in is it of on or that the their this to what which with who"))

        @functools.lru_cache(maxsize=4096)
        def vocabulary(text):
            return set(search_tokens.stems(text)) - stop

        def identified(choices, anchor, context):
            words = vocabulary(anchor)
            ranked = []
            for pid, text in choices:
                shared = len(words & vocabulary(text))
                if shared and text in self.views[pid]:
                    similarity = float(self.matrix[self.views[pid][text]] @ context)
                    ranked.append((shared + similarity, pid, text))
            ranked.sort(reverse=True)
            if ranked and (len(ranked) == 1 or ranked[0][0] > ranked[1][0] + 0.02):
                return ranked[0][1:]
            return None

        @functools.lru_cache(maxsize=4096)
        def provisions(pid):
            # Even an ineligible clause prevents treating a multi-rule paragraph as a unique provision.
            return [(pid, part.strip()) for part in re.split(r"(?<=[.?!;:])\s+", self.texts[pid]) if part.strip()]

        rows = self.engine.db.execute("""
            select f.path, c.host, c.line, c.written, c.path, c.lineage, c.key
            from citations c join files f on c.sha=f.sha where c.form='citation' and c.fenced=0""")
        for path, section, line, written, target, lineage, key in rows:
            local = self.sections.get((path, section), ())
            remote = self.sections.get((target or path, lineage), ())
            if not local or not remote:
                continue
            if key:
                parts = self.engine.db.execute("""
                    select part.line_start, part.line_end from parts part join files f on f.sha=part.sha
                    where f.path=? and part.lineage=? and part.key=?""", (target or path, lineage, key)).fetchall()
                remote = [(p, a, b) for p, a, b in remote if any(lo <= a and b <= hi for lo, hi in parts)]
            for i, (pid, first, last) in enumerate(local):
                if not first <= line <= last:
                    continue
                local_clauses = provisions(pid)
                for index, (_, clause) in enumerate(local_clauses):
                    before, mark, after = clause.partition(written)
                    if not mark:
                        continue
                    inline = re.search(r",?\s+(?:as|under|pursuant to|in accordance with)\s*$", before, re.I)
                    back = re.match(r"^What (.+?) (?:is|are) (?:set out|described|defined|specified) in\s*$", before, re.I)
                    named = re.match(r"^(?:this|that|these|those|the preceding)\s+(.+?)\s+(?:is|are)\s+"
                                     r"(?:set out|described|defined|specified|governed|required)\s+(?:in|by|under)\s*$",
                                     before, re.I)
                    obligation = re.search(r"\b(?:must|shall|is required to|may only)\b", before, re.I)
                    directs = re.search(r"\b(?:see|consult|refer to|look up)\b|\bread\s*$|"
                                        r"\bread\b[^.;!?]*\b(?:manual|procedure|guide|section|rule|policy)\b", before, re.I)
                    if directs:
                        continue
                    context = self.matrix[self.views[pid].get(clause, self.views[pid][self.texts[pid]])]
                    if (back or named) and (index or (i and local[i-1][2] < first)):
                        anchor, gloss = (back or named)[1], None
                        previous_clauses = local_clauses[:index] if index else provisions(local[i-1][0])
                        local_span = None
                        if named:
                            subject = vocabulary(anchor) - vocabulary("rule requirement action provision obligation")
                            antecedents = [(p, s) for p, s in previous_clauses if subject & vocabulary(s)]
                            if len(antecedents) != 1:
                                continue
                            local_span = antecedents[0]
                            anchor = local_span[1]
                    elif inline and not (back or named):
                        anchor = before[:inline.start()]
                        gloss = re.match(r"\s*has (.+?) (?:dealt with|handled|stated|defined)\b", after, re.I)
                        local_span = (pid, clause)
                    elif obligation and not after.strip(" ).,;"):
                        anchor, gloss = before, None
                        local_span = (pid, clause)
                    else:
                        continue
                    choices = [choice for rp, _, _ in remote for choice in provisions(rp)]
                    other = identified(choices, gloss[1] if gloss else anchor, context)
                    if back and other and other[1] in self.views[other[0]]:
                        # The back-reference identifies the provision. Use its meaning to
                        # distinguish the action it explains from neighboring statements.
                        target_vector = self.matrix[self.views[other[0]][other[1]]]
                        matches = sorted(((float(self.matrix[self.views[p][s]] @ (target_vector + context)), p, s)
                                          for p, s in previous_clauses if s in self.views[p]), reverse=True)
                        if matches and (len(matches) == 1 or matches[0][0] > matches[1][0] + 0.02):
                            local_span = matches[0][1:]
                    if local_span and other and local_span[0] != other[0]:
                        for left, right in ((local_span, other), (other, local_span)):
                            if left[1] in self.views[left[0]] and right[1] in self.views[right[0]]:
                                self.edges[left[0]].add((left[1], right[0], right[1]))

    def _backgrounds(self):
        """Each view's background, how near the ten other passages nearest it stand: decided by the files alone, so
        worked out for every view at once, a block of views at a time."""
        np = self.np
        passages = len(self.starts)
        k = min(10, passages - 1)
        self.background = np.zeros(len(self.matrix), dtype=np.float32)
        if not k:
            return
        owner = np.searchsorted(self.starts, np.arange(len(self.matrix)), side="right") - 1
        for first in range(0, len(self.matrix), 512):
            block = slice(first, min(first + 512, len(self.matrix)))
            nearby = np.maximum.reduceat(self.matrix[block] @ self.matrix.T, self.starts, axis=1)
            nearby[np.arange(nearby.shape[0]), owner[block]] = -np.inf
            self.background[block] = np.partition(nearby, -k, axis=1)[:, -k:].mean(axis=1)

    def nearest(self, vector):
        """-> (the passages in the order their own vectors stand nearest a vector, the passages in the order their
        nearest sentences do), read from the vectors kept, which hold every passage and sentence of the files."""
        np = self.np
        near = self.matrix @ np.frombuffer(vector, dtype="<f4")
        by_passage = [self.pids[i] for i in np.argsort(-near[self.starts], kind="stable")]
        if not len(self.sentence_starts):
            return by_passage, []
        best = np.maximum.reduceat(near[self.sentence_views], self.sentence_starts)
        return by_passage, [self.sentence_pids[i] for i in np.argsort(-best, kind="stable")]

    def evidence(self, pid, view):
        at = self.views[pid][view]
        return 2 * self.similarity[at] - self.background[at]

    def order(self, candidates, query):
        eligible = set(candidates)
        eligible.update(other for pid in candidates for _, other, _ in self.edges.get(pid, ()))
        wanted = comparable_counts(query)
        waived, governed = prerequisite_roles(query)

        def key(pid):
            direct, matched = max((self.evidence(pid, view), view) for view in self.views[pid])
            score = 2 * direct
            for local, other, remote in self.edges.get(pid, ()):
                if other in eligible:
                    score = max(score, self.evidence(pid, local) + self.evidence(other, remote))
            held = comparable_counts(matched) if wanted else {}
            conflict = any(v != w and len(a & b) >= 2 and not any(w == n for n, _ in held[noun])
                           for noun in wanted.keys() & held.keys() for w, a in wanted[noun] for v, b in held[noun])
            other_waived, other_governed = prerequisite_roles(matched)
            different_role = (governed & other_waived) | (waived & other_governed)
            return conflict or bool(different_role), -score, self.locations[pid]

        return sorted(eligible, key=key)

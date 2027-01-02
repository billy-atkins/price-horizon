"""Maintain a search target and answer queries against its current index."""

import project_scope
import source_text
import code_checks
import constructs
import languages
from pathlib import Path
from . import _identity as search_identity
from . import _index_storage as index_storage
from . import _install_model as search_install_model
from . import _markdown_keys as search_markdown_keys
from . import _models as search_models
from . import _parsers as search_parsers
from . import _processes as search_processes
from . import _records as search_records
from . import _references as search_references
from . import _requirements as search_requirements
from . import _results as search_results
from . import _scoring as search_scoring
from . import _tokens as search_tokens
import search_targets
import hashlib
import json
import re
import reading
import runtime
import shutil
import sys
import time


class Search:
    """The search over one project and one target. `Search(root)` checks everything the search requires, then brings
    the index up to date for the operative files as they stand. `target` names another: COMMITTED_OPERATIVE, the
    operative files as `commit` held them, the last commit unless one is named, or the copy standing in for it in a
    project with none; CURRENT_FIXTURE and COMMITTED_FIXTURE,
    the fixture files the same two ways; or WORKING, the working files under `paths`, which that target requires. It
    opens the index of the kind of durable file its target reads, which holds no file of the other kind, so nothing it
    answers rests on one. `cover` names the files to cover in place of the canon's listing, each
    still told for its kind by where it stands. `locked` has it hold the search lock of its scratch space, taken once
    it has passed its checks of what it requires and of the commit it was given, until it is closed (`close`), as a
    search run in its asker's process does (`Local`)."""

    def __init__(self, root, cover=None, scratch=None, quiet=False, target=search_identity.CURRENT_OPERATIVE, commit=None, paths=None,
                 verify_contents=False, locked=False):
        self.root = Path(root).resolve()
        self.verify_contents, self.db, self._lock = verify_contents, None, None
        search_install_model.check_requirements(self.root)
        if target not in search_identity.TARGETS:
            raise ValueError(f"no target `{target}`: a target is one of {', '.join(search_identity.TARGETS)}")
        if commit and target not in search_identity.OF_A_COMMIT:
            raise ValueError(f"a commit is named for a search of `{search_identity.COMMITTED_OPERATIVE}` or of `{search_identity.COMMITTED_FIXTURE}` alone, and this one is of `{target}`")
        self.target, self.commit, self.tree, self.paths = target, None, None, self._narrow(paths)
        # the kind of durable file whose index the search reads: its target's, and the operative files' for a search
        # of the working files, which reads what its places name against them
        self.kind = search_identity.DURABLE_KIND.get(target, source_text.OPERATIVE)
        # whether its asker named the commit: a search naming none reads the last commit, and its result says so
        self.named = bool(commit)
        self.computed, self._codes = 0, {}
        if target == search_identity.WORKING:
            if not self.paths:
                raise ValueError(f"a search of `{search_identity.WORKING}` answers over the paths it is given and is given none: name them with --paths")
            for p in self.paths:
                if not project_scope.is_working_file(p):
                    raise ValueError(f"`{p}` is no working file: a search of `{search_identity.WORKING}` covers paths under " + ", ".join(f"`{w}`" for w in search_identity.working_files()) + " alone")
        if target in search_identity.OF_A_COMMIT:
            # asked before anything is read or written, so a search that cannot be answered leaves nothing behind
            self.commit, self.tree = search_requirements.committed_tree(self.root, commit)
        self.scratch = Path(scratch) if scratch else self.root / search_identity.SCRATCH
        self.cover, self.quiet, self.embedder = cover, quiet, None
        self.read_count, self.built, self.seconds, self._lineages, self.repeated = 0, False, 0.0, {}, set()
        self.scratch.mkdir(parents=True, exist_ok=True)
        if locked:
            self._lock = search_records.FileLock(self.scratch / search_processes.SEARCH_LOCK)
            self._lock.take()
        try:
            self.db, self.built = index_storage.open_index(self.scratch, self.kind, self.target)
            self.update()
        except BaseException:
            self.close()
            raise

    def close(self):
        """Close the index, and free the search lock where the search holds it, so the search holds no file of the
        scratch space open."""
        if self.db is not None:
            self.db.close()
        if self._lock is not None:
            self._lock.free()
            self._lock = None

    # -- the files a search covers

    def covered(self, target=None):
        """-> [path from the root] of every file a target holds, the search's own unless another is named. A target of
        the durable files holds the files of its kind alone, the operative files or the fixture files, as `listed`
        gives them: as they stand, read from the folders with no version control asked, or as the commit held them,
        the scope's listing and the stack read from the commit too. The working files are those under the paths the
        search was given. A cache a tool leaves among them is not listed."""
        target = target or self.target
        if target == search_identity.WORKING:
            return self._working(self.paths)
        tree, kind = self.tree if target in search_identity.OF_A_COMMIT else self.root, search_identity.DURABLE_KIND[target]
        if self.cover is not None:
            return sorted(f for f in self.cover if source_text.durable_kind(f) == kind and (target not in search_identity.OF_A_COMMIT or (tree / f).is_file()))
        return search_targets.listed(tree, self.root, kind, explore=True)

    def _working(self, paths):
        """-> [path from the root] of every working file under the paths given, as they stand."""
        found = set()
        for p in paths:
            base = self.root / p
            found.update([p] if base.is_file() else search_targets.under(base, self.root) if base.is_dir() else [])
        # the search's own index, and its serving process's folder, are no place a search reads
        own = (search_identity.SCRATCH + "/", search_processes.PROCESS + "/")
        return sorted(f for f in found if not f.startswith(own) and (self.cover is None or f in self.cover))

    # -- the index

    def update(self):
        """Bring the index up to date for the search's target, and for the operative files as they stand where a search
        of the working files reads what its places name against them."""
        started = time.perf_counter()
        # the results an earlier version of the search wrote here, which nothing reads now, cleared as stale output
        shutil.rmtree(self.scratch / search_identity.OLD_RESULTS, ignore_errors=True)
        if self.target == search_identity.WORKING:
            self._bring(search_identity.CURRENT_OPERATIVE)
        listed = self._bring(self.target)
        self._codes.clear()
        self.db.commit()
        self.seconds = time.perf_counter() - started
        if not self.quiet:
            if self.built:
                print(f"index: built whole from {self.read_count} files in {self.seconds:.1f} seconds", file=sys.stderr)
            else:
                print(f"index: {listed} files covered, {self.read_count} read again, {self.seconds:.2f} seconds", file=sys.stderr)

    def _selection(self, paths, target, tree):
        base = tree or self.root
        manual = sorted(languages.manual(self.root)) if target == search_identity.CURRENT_OPERATIVE else []
        declared = code_checks.stack_languages(base) if target in (search_identity.CURRENT_OPERATIVE, search_identity.COMMITTED_OPERATIVE) else []
        suffixes = sorted({Path(p).suffix.lower() for p in paths})
        field = "selection:" + target
        prior = self.db.execute("select value from meta where key=?", (field,)).fetchone()
        previous = json.loads(prior[0]) if prior else {}
        names = previous.get("names", {})
        identity = [search_identity.own_reading(), str(runtime.home()), runtime.inventory(), manual, declared]
        if previous.get("identity") != identity or previous.get("suffixes") != suffixes:
            names = {ext: name for ext in suffixes if (name := languages.variant("source" + ext))}
        if target == self.target:
            # The search can index its own tooling without making it an application dependency.
            possible = (path for path in paths if Path(path).suffix.lower() in names)
            observed = {names[Path(path).suffix.lower()] for path in languages.application_paths(base, possible)}
            self.selected_languages = observed | set(manual) | set(declared)
        state = {"identity": identity, "suffixes": suffixes, "names": names}
        cache = languages.pack()
        folder = Path(cache.cache_dir())
        files = []
        for file in sorted(folder.glob("*")):
            try:
                stat = file.stat()
            except FileNotFoundError:
                continue  # Concurrent setup replaced the entry. The next refresh sees its final state.
            files.append([file.name, stat.st_size, stat.st_mtime_ns])
        state["cache"] = files
        state["available"] = cache.downloaded_languages()
        # A permission change need not touch the grammar file. Recheck the bindings
        # actually used by this target, including failures, before reusing answers.
        prior_reads = self.db.execute(
            "select distinct c.language, c.note like '%parser unavailable%' from contents c "
            "join placed f on f.sha=c.sha where f.target=? and c.uses_parser=1", (target,))
        if previous.get("cache") != files:
            search_parsers.compiled_queries.cache_clear()
            search_parsers._PARSERS.clear()
        changed = False
        for language, failed in prior_reads:
            search_parsers._PARSERS.pop(languages.canonical(language), None)
            try:
                search_parsers.tree_sitter_parser(language)
                blocked = False
            except Exception:
                blocked = True
            changed |= bool(failed) != blocked
        if changed:
            search_parsers.compiled_queries.cache_clear()
        state["retry"] = previous.get("retry", 0) + changed
        encoded = json.dumps(state, sort_keys=True)
        if not prior or prior[0] != encoded:
            self.db.execute("insert or replace into meta values(?,?)", (field, encoded))
        digest = hashlib.sha256(encoded.encode()).hexdigest()
        return {ext: name + digest for ext, name in names.items()}

    def _bring(self, target):
        """Bring one target's files up to date -> the count of files it covers. A file as it
        stands is read only where its size or the time it was changed differs from what the index holds, and a
        commit's only where git's own name for its content does. A content is parsed only where it is new to the
        index. A working file the search in hand was not given keeps its content in the index, held apart, so a search
        given it again reads it only where it changed."""
        db, tree = self.db, self.tree if target in search_identity.OF_A_COMMIT else None
        listed, left, read = self.covered(target), set(), 0
        evidence = self._selection(listed, target, tree)
        sources = (search_identity.WORKING, search_identity.HELD) if target == search_identity.WORKING else (target,)
        held = {}
        for source in sources:
            for p, sha, size, mtime, stamp in db.execute("select path, sha, size, mtime_ns, stamp from placed where target=?", (source,)):
                held[p] = (sha, size, mtime, stamp, source)
        code_roots = None
        if self.cover is None:
            stack = code_checks.code_roots(tree or self.root)
            code_roots = stack[0] if stack else []
        # The first 64 characters identify the source. Version every derived row,
        # including Markdown and plain text, independently of the source snapshot.
        reader = search_identity.own_reading()
        for rel in listed:
            was = held.get(rel)
            suffix = Path(rel).suffix.lower()
            variant = "test definition" if suffix in languages.TEST_DEFINITIONS else evidence.get(suffix, "")
            interpretation = rel + "\0" + variant if variant else suffix
            key = hashlib.sha256((reader + "\0" + interpretation).encode()).hexdigest()
            if tree is not None:
                stamp, size, mtime = tree.store["files"][rel], 0, 0
                same = was and was[3] == stamp
            else:
                try:
                    stat = (self.root / rel).stat()
                except OSError:
                    continue
                stamp, size, mtime = "", stat.st_size, stat.st_mtime_ns
                same = was and was[1] == size and was[2] == mtime
                if same and self.verify_contents:
                    data = (self.root / rel).read_bytes()
                    same = hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() == was[0][:64]
            if same and was[0][64:] == key:
                if was[4] != target:
                    db.execute("update placed set target=? where target=? and path=?", (target, was[4], rel))
                continue
            data = ((tree if tree is not None else self.root) / rel).read_bytes()  # a commit's files are held already
            read += 1
            sha = hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest() + key
            if not db.execute("select 1 from contents where sha=?", (sha,)).fetchone():
                index_storage.add_content(db, sha, rel, data, code_roots)
            if was:
                left.add(was[0])
                db.execute("delete from placed where target=? and path=?", (was[4], rel))
            db.execute("insert or replace into placed values(?,?,?,?,?,?)", (target, rel, sha, size, mtime, stamp))
        for p in set(held) - set(listed):
            if target == search_identity.WORKING and (self.root / p).is_file():
                if held[p][4] != search_identity.HELD:
                    db.execute("update placed set target=? where target=? and path=?", (search_identity.HELD, search_identity.WORKING, p))
                continue
            left.add(held[p][0])
            db.execute("delete from placed where target=? and path=?", (held[p][4], p))
        self.read_count += read
        # only the content a changed or removed file held is looked at again, so this costs what changed; no
        # vector is computed here, since only a search by meaning reads one (`embed_missing`)
        for sha in left:
            if not db.execute("select 1 from placed where sha=? limit 1", (sha,)).fetchone():
                index_storage.drop_content(db, sha)
        return len(listed)

    def _vectors(self, texts):
        import sqlite_vec
        if self.embedder is None:
            self.embedder = search_install_model.embedder()
        return [sqlite_vec.serialize_float32([float(x) for x in v]) for v in self.embedder.embed(texts, batch_size=search_identity.EMBED_BATCH)]

    # -- helpers the searches share

    def _narrow(self, narrowed):
        """-> the paths a search is narrowed to, a search of the working files being narrowed to the paths it was given
        where it names none narrower."""
        return [p.replace("\\", "/").strip("/") for p in narrowed or []] or list(getattr(self, "paths", []))

    def _within(self, path, narrowed):
        return not narrowed or any(path == n or path.startswith(n + "/") for n in narrowed)

    def _place(self, path, line, end=None):
        """-> a place to read: a Spec of Record address of the narrowest of a keyed part, a section or a file that holds every line
        from `line` to `end`, with those lines and what they all stand in. Where two headings of a file share a path,
        the path names what both hold, read together: a place under either is named by the path with its own lines, and
        the result notes that the path stands more than once and where, so its reader reads each."""
        end = line if end is None else end
        row = self.db.execute(
            "select h.lineage, f.sha from files f join headings h on h.sha = f.sha where f.path=? and h.line<=? and h.subtree_end>? and h.lineage != '' "
            "order by h.line desc limit 1", (path, line, end)).fetchone()
        lineage, key = (row[0] if row else ""), None
        if row:
            if self.db.execute("select count(*) from headings where sha=? and lineage=?", (row[1], lineage)).fetchone()[0] > 1:
                self.repeated.add((path, lineage))
            part = self.db.execute("select key from parts where sha=? and lineage=? and line_start<=? and line_end>=? order by line_end - line_start, line_start limit 1",
                                   (row[1], lineage, line, end)).fetchone()
            key = part[0] if part else None
        return search_results.Place(path, lineage, key, line, end, self._stands(path, line, end))

    def _stands(self, path, line, end):
        """-> what every line of a place that is not blank stands in, `table`, `heading` or `fenced block`, or '' where
        they stand in running text or in more than one."""
        found = {r[0] for r in self.db.execute("select distinct l.stands from files f join lines l on l.sha=f.sha where f.path=? and l.n between ? and ? and trim(l.text) != ''", (path, line, end))}
        return found.pop() if len(found) == 1 else ""

    def _finish(self, result):
        result.target = self.target
        result.commit, result.last_commit = (self.commit, None) if self.named else (None, self.commit)
        # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
        # with no last commit the files read are the copy's, and the result says so in place of a commit
        result.apply_copy = self.target in search_identity.OF_A_COMMIT and self.commit is None
        result.snapshot = self.snapshot_code()
        result.operative = self.snapshot_code(search_identity.CURRENT_OPERATIVE) if self.target == search_identity.WORKING else None
        for path, lineage in sorted(self.repeated):
            result.notes.append(self._shared(path, lineage))
        self.repeated.clear()
        if self.target == search_identity.WORKING and not result.narrowed:
            result.narrowed = list(self.paths)
        if result.kind == "code structure":
            gaps = self.db.execute("select f.path, c.language, c.note from files f join contents c on c.sha=f.sha "
                                   "where c.kind='code' and c.note != '' order by f.path")
            result.coverage = [[path, lang or "unknown", result.query.split()[0], note,
                                ("check the project language version and inspect source manually" if "syntax version" in note
                                 else "run setup-spec-of-record.py --prepare-languages" if "unavailable" in note
                                 else "inspect source for unsupported syntax or operations")]
                               for path, lang, note in gaps if self._within(path, result.narrowed)
                               and search_references.operation_gap(lang, result.query.split()[0], note)] or "verified"
        result.name = result.key()
        return result

    # -- the state of the files a search answers for, and the answers the search keeps

    def snapshot_code(self, target=None):
        """-> the snapshot code of the files of a target as the index now holds them, the search's own unless another
        is named: built from the path and the content of each file, in the order of their paths, and written as
        sixteen hexadecimal digits. One code for the whole target, whatever paths a search is narrowed to; for the
        working files, the code of the paths the search was given. It is built one way whatever the target, so the
        files a commit held and the files as they stand take one code where each file holds the same."""
        target = target or self.target
        if target not in self._codes:
            held = hashlib.sha256()
            for path, sha in self.db.execute("select path, sha from placed where target=? order by path", (target,)):
                held.update(f"{path}\0{sha[:64]}\n".encode())
            self._codes[target] = held.hexdigest()[:16]
        return self._codes[target]

    def _asked(self, kind, query, narrowed, exact=False):
        """-> the name the search keeps an answer under: the kind of search, what was asked, whether a search by terms
        was asked for exact, the target, with the commit its asker named, and the paths it was narrowed to."""
        key = query if kind == "pattern" else search_models.squeeze(query)
        asked = [kind, key, "exact" if exact else "", self.target, self.commit if self.named else "", "\0".join(narrowed), "\0".join(self.paths)]
        selection = self.db.execute("select value from meta where key=?", ("selection:" + self.target,)).fetchone()
        return hashlib.sha256("\1".join(asked + [selection[0] if selection else ""]).encode()).hexdigest()

    def kept_answer(self, kind, query, narrowed, exact=False):
        """-> the answer the search kept for this question, or None where it kept none that still stands. The question
        is the kind of search, the Query, asking for exact or by default, the Target, with the Commit, and the paths. An
        answer still stands where the snapshot code of the Target's files and the search's own reading
        (`own_reading`) are those it was kept under. `_keeps` says which kinds of search an answer is kept of."""
        if not self._keeps(kind, query):
            return None
        row = self.db.execute("select snapshot, reading, operative, held from answers where asked=?", (self._asked(kind, query, narrowed, exact),)).fetchone()
        if not row or (row[0], row[1], row[2]) != (self.snapshot_code(), search_identity.own_reading(), self._operative()):
            return None
        held = json.loads(row[3])
        places = [search_results.Place(*p) if isinstance(p, list) else p for p in held["places"]]
        result = search_results.Result(kind, held["query"], held["narrowed"], held["run_as"], held["completeness"], places, held["notes"], names_nothing=held["names_nothing"], exact=exact)
        result.kept = True
        return result

    def _keeps(self, kind, query):
        return kind in search_identity.KEPT_KINDS and not (kind == "code structure" and search_models.squeeze(query).split(" ")[0] in search_identity.NOT_KEPT_STRUCTURES)

    def _operative(self):
        """-> the snapshot code of the operative files as they stand, which a search of the working files reads what its
        places name against and so keeps its answer under too, or '' for a search of another target."""
        return self.snapshot_code(search_identity.CURRENT_OPERATIVE) if self.target == search_identity.WORKING else ""

    def _keep(self, result, query, narrowed):
        """Keep an answer the search computed, in place of any it kept for the same question."""
        if not self._keeps(result.kind, query):
            return
        places = [[p.path, p.lineage, p.key, p.first, p.last, p.stands, p.apart] if isinstance(p, search_results.Place) else str(p) for p in result.places]
        held = json.dumps({"query": result.query, "narrowed": result.narrowed, "run_as": result.run_as, "completeness": result.completeness,
                           "places": places, "notes": [str(n) for n in result.notes], "names_nothing": result.names_nothing})
        self.db.execute("insert or replace into answers values(?,?,?,?,?)", (self._asked(result.kind, query, narrowed, result.exact), self.snapshot_code(), search_identity.own_reading(), self._operative(), held))
        self.db.commit()

    def _answer(self, kind, query, narrowed, compute, exact=False):
        """-> the result of a search of a kind the search may keep an answer of: the answer it kept where one still
        stands, and otherwise the answer computed anew, which it then keeps."""
        kept = self.kept_answer(kind, query, narrowed, exact)
        if kept is not None:
            return self._finish(kept)
        self.computed += 1
        self._unread = {}  # each file whose code's comments the search needed and could not read, with why
        result = compute()
        self._nothing_under(result, narrowed)
        result = self._finish(result)
        if not self._unread:  # an answer short for a grammar missing is not given again once the grammar is there
            self._keep(result, query, narrowed)
        return result

    def _nothing_under(self, result, narrowed):
        """Tell the caller of each path the search was narrowed to under which no file of its target stands."""
        for path in narrowed:
            if not self.db.execute("select 1 from files where path=? or (path > ? and path < ?) limit 1", (path, path + "/", path + "0")).fetchone():
                result.notes.append(f"the search was narrowed to `{path}`, and no file of `{self.target}` stands under it, so it asked of nothing there")
                if search_identity.NO_FILE not in result.names_nothing:
                    result.names_nothing.append(search_identity.NO_FILE)

    def _shared(self, path, lineage):
        """-> the note of a path more than one heading of a file holds: how many times it stands and at which lines,
        so a reader of a place under one of them reads each."""
        at = [r[0] for r in self.db.execute("select h.line from files f join headings h on h.sha=f.sha where f.path=? and h.lineage=? order by h.line", (path, lineage))]
        return (f"`{path}`: the path `{lineage}` stands more than once in the file, {len(at)} times, at lines {', '.join(str(n) for n in at)}. "
                f"A Spec of Record address of it names what they hold together, so read each")

    def _rows(self, path, first, last):
        """-> [(line, text, a reference's link set aside)] of a file's lines from `first` up to `last`."""
        return [(n, search_models.strip_links(text)) for n, text in self.db.execute(
            "select l.n, l.text from files f join lines l on l.sha=f.sha where f.path=? and l.n>=? and l.n<? order by l.n", (path, first, last))]

    def _address(self, written):
        """-> (path, lineage, key) of the place a text gives: a Spec of Record address, or a code file at the project
        root by its bare name. None where it gives no place."""
        asked = written.strip().strip("`")
        return search_models.parse_citation(asked) or ((asked, "", None) if asked in self._root_code() else None)

    def _resolve(self, citation, among="files"):
        """-> (path, lineage, key, why): the place an address (_address) names among the target's files, or why it names none.
        With `among` "known", a search of the working files reads it against the operative files as they stand too,
        for the place a working file names."""
        parsed = self._address(citation)
        if not parsed:
            return None, None, None, "it is not in a Spec of Record address's form"
        path, lineage, key = parsed
        if path is None:
            return None, None, None, "it names no file, and a search has no file of its own to read a same-file Spec of Record address against"
        if not self.db.execute(f"select 1 from {among} where path=? or path like ?", (path, path + "/%")).fetchone():
            return path, lineage, key, f"`{path}` is not among the files the search covers"
        if lineage and not self.db.execute(f"select 1 from {among} f join headings h on h.sha=f.sha where f.path=? and h.lineage=?", (path, lineage)).fetchone():
            return path, lineage, key, f"`{path}` holds no section `{lineage}`"
        return path, lineage, key, None

    BY_BARE_NAME = ("a code file at the project root is listed wherever its bare name stands alone in a code span, "
                    "so read each such place for whether it means that file or any file of the name")

    def _root_code(self):
        """-> the code files standing at the project root by the stack's naming, whose address is a bare name."""
        stack = code_checks.code_roots(self.tree or self.root) if self.cover is None else None
        return {p for p in (stack[0] if stack else []) if "/" not in p
                and self.db.execute("select 1 from known where path=?", (p,)).fetchone()}

    def _naming(self, narrowed):
        """-> {(name, file, line)} for each line of the target's Markdown holding, alone in a code span, the bare name of a
        code file at the project root."""
        names, out = self._root_code(), set()
        if not names:
            return out
        for host, sha in self.db.execute("select f.path, f.sha from files f join contents c on c.sha=f.sha where c.kind='markdown'").fetchall():
            if self._within(host, narrowed):
                text = "\n".join(t for _, t in self.db.execute("select n, text from lines where sha=? order by n", (sha,)))
                out |= {(name, host, n) for name in names if name in text for n in search_models.lines_naming(search_models.strip_links(text), name)}
        return out

    # -- who refers to a place

    def citers(self, citation, narrowed=None):
        narrowed = self._narrow(narrowed)
        return self._answer("citers", citation, narrowed, lambda: self._citing(citation, narrowed))

    def _citing(self, citation, narrowed=None):
        """-> the result of a search for the places referring to a place, not yet written as a file. The place asked for is
        one an address names (_address)."""
        narrowed = self._narrow(narrowed)
        path, lineage, key, why = self._resolve(citation, "known")
        if why and path is None:
            return search_results.Result("citers", citation, narrowed, "as asked", "complete", [], [f"the Spec of Record address does not resolve: {why}"], names_nothing=[search_identity.NO_PLACE])
        columns = "select f.path, c.line, c.form, c.fenced, c.written, coalesce(c.path, f.path), c.lineage, c.key, c.unit from citations c join files f on f.sha = c.sha "
        rows = sorted(set(
            self.db.execute(columns + "where c.path = ?", (path,)).fetchall()
            + self.db.execute(columns + "where c.path > ? and c.path < ?", (path + "/", path + "0")).fetchall()
            + self.db.execute(columns + "where c.path is null and c.sha in (select sha from files where path = ?)", (path,)).fetchall()),
            key=lambda r: (r[0], r[1], r[4], r[2]))
        named = sorted((host, line) for name, host, line in self._naming(narrowed) if name == path) if path in self._root_code() and not lineage else []
        places, notes, related = [self._place(host, line) for host, line in named], [], []
        for host, line, form, fenced, written, target, its_lineage, its_key, unit in rows:
            if not self._within(host, narrowed):
                continue
            how = None
            if form == "bare":
                its_lineage, its_key = self._bare(target, its_lineage)
                if its_lineage is None:
                    continue
                written = target + " § " + its_lineage + (f" [{its_key}]" if its_key else "")
            if target == path and its_lineage == lineage and (its_key or None) == key:
                how = "refers to it"
            elif target == path and its_lineage == lineage and key and not its_key:
                how = "refers to the section holding it"
            elif form == "label" and target == path and not lineage:
                how = "refers to it"
            elif target == path and its_lineage == lineage and key is None and its_key:
                how = f"refers to a part of it, `[{its_key}]`"
            elif target == path and lineage and its_lineage.startswith(lineage + " § "):
                how = "refers to a section within it"
            elif target == path and lineage and its_lineage and lineage.startswith(its_lineage + " § "):
                how = "refers to a section above it"
            elif target == path and lineage and not its_lineage:
                how = "refers to its file"
            elif target == path and not lineage and its_lineage:
                how = "refers to a section within it"
            elif target != path and target.startswith(path + "/"):
                how = "refers to a file within it"
            if how is None:
                continue
            place = self._place(host, line)
            marks = [m for m in ("a `technical-specs` label, not a reference" if form == "label" else "",
                                 f"an annotation over the unit `{unit}`" if form == "annotation" and unit else ("an annotation" if form == "annotation" else "")) if m]
            if how == "refers to it":
                places.append(place)
                if marks:
                    notes.append(f"{place}: {', '.join(marks)}")
            else:
                related.append(f"{place}: {how}{', ' + ', '.join(marks) if marks else ''}, as `{written}`")
        if why:
            notes.insert(0, f"the Spec of Record address does not resolve: {why}")
        if named:
            notes.append(self.BY_BARE_NAME)
        if related:
            notes.append("Related places, each told apart from the places referring to it:")
            notes += related
        return search_results.Result("citers", citation, narrowed, "as asked", "complete", places, notes, names_nothing=[search_identity.NO_PLACE] if why else [])

    # -- which sections are referred to, and from where

    def cited_sections(self, narrowed=None):
        """-> every section, keyed part and file the target refers to, each with every place referring to it. The list holds
        the referring places, each saying what it refers to, and is ordered by what is referred to. A code file at the
        project root is referred to by its bare name (_naming). What the list gives for one agrees with the places
        `citers` gives asked of that one alone."""
        narrowed = self._narrow(narrowed)
        return self._answer("cited sections", "every place cited", narrowed, lambda: self._cited_sections(narrowed))

    def _cited_sections(self, narrowed):
        rows = self.db.execute("select f.path, c.line, c.form, c.written, coalesce(c.path, f.path), c.lineage, c.key from citations c join files f on f.sha = c.sha").fetchall()
        found = self._naming(narrowed)
        notes = [self.BY_BARE_NAME] if found else []
        for host, line, form, written, target, lineage, key in rows:
            if not self._within(host, narrowed):
                continue
            if form == "bare":
                lineage, key = self._bare(target, lineage)
                if lineage is None:
                    continue
            cited = target + (" § " + lineage if lineage else "") + (f" [{key}]" if key else "")
            found.add((cited, host, line))
        places = [f"{self._place(host, line)} cites {reading.code_span(cited)}" for cited, host, line in sorted(found)]
        run = ("every reference the target's files hold, each read to the section, the keyed part or the file it names, as written: a reference to a place that does not stand is listed as written, "
               "and a reference to a section within a section is listed under its own and not under the one above it")
        return search_results.Result("cited sections", "every place cited", narrowed, run, "complete", places, notes)

    def _bare(self, path, rest):
        """-> (lineage, key) a Spec of Record address written bare names: the longest heading path of the file it names that the rest
        of its line opens with, and the key standing in brackets right after it, or (None, None) where it opens with
        none."""
        if path not in self._lineages:
            self._lineages[path] = sorted((r[0] for r in self.db.execute(
                "select distinct h.lineage from known f join headings h on h.sha=f.sha where f.path=? and h.lineage != ''", (path,))), key=len, reverse=True)
        for lineage in self._lineages[path]:
            if rest == lineage or (rest.startswith(lineage) and not (rest[len(lineage)].isalnum() or rest[len(lineage):].startswith(" § "))):
                key = re.match(r" \[([^\]]*)\]", rest[len(lineage):])
                return lineage, ("; ".join(search_models.squeeze(p) for p in key.group(1).split(";")) if key else None)
        return None, None

    # -- which lines a Spec of Record address names

    def lines(self, citation, narrowed=None):
        """-> the lines a Spec of Record address names, where they stand within the paths the search is narrowed to."""
        narrowed = self._narrow(narrowed)
        return self._answer("lines", citation, narrowed, lambda: self._lines(citation, narrowed))

    def _lines(self, citation, narrowed):
        path, lineage, key, why = self._resolve(citation)
        if why:
            return search_results.Result("lines", citation, narrowed, "as asked", "complete", [], [f"the Spec of Record address does not resolve: {why}"], names_nothing=[search_identity.NO_PLACE])
        if not self._within(path, narrowed):
            return search_results.Result("lines", citation, narrowed, "as asked", "complete", [], ["the Spec of Record address names a place outside the paths the search was narrowed to"])
        if not self.db.execute("select 1 from files where path=?", (path,)).fetchone():
            return search_results.Result("lines", citation, narrowed, "as asked", "complete", [f"`{path}/`"], ["it names a folder, which holds no lines of its own"])
        heads = self.db.execute("select h.lineage, h.occurrence, h.level, h.line, h.own_end, h.subtree_end from files f join headings h on h.sha=f.sha "
                                "where f.path=? order by h.line", (path,)).fetchall()
        total = self.db.execute("select count(*) from files f join lines l on l.sha=f.sha where f.path=?", (path,)).fetchone()[0]
        if not heads:
            return search_results.Result("lines", citation, narrowed, "as asked", "complete", [search_results.Place(path, "", None, 1, total, self._stands(path, 1, total))])
        # where two headings share the path, a Spec of Record address of it names what both hold together: each one's lines are
        # given, a keyed part being the first of them to hold its key
        mine = [h for h in heads if h[0] == lineage]
        head, notes = mine[0], []
        if len(mine) > 1:
            notes.append(self._shared(path, lineage))
        cite = f"`{path}{' § ' + lineage if lineage else ''}`"
        places = []
        if key:
            head, span = next(((h, found) for h in mine for found in [self._part(path, h, key)] if found), (head, None))
            if not span:
                return search_results.Result("lines", citation, narrowed, "as asked", "complete", [], [f"the Spec of Record address does not resolve: {cite} holds no part `[{key}]`"], names_nothing=[search_identity.NO_PLACE])
            places.append(search_results.Place(path, lineage, key, span[0], span[1], self._stands(path, span[0], span[1])))
            notes.append(f"{cite} lines {head[3]}-{head[5] - 1}: the section holding the part")
        else:
            for h in mine:
                places.append(search_results.Place(path, lineage, None, h[3], h[4] - 1, self._stands(path, h[3], h[4] - 1)))
                if lineage and h[5] != h[4]:
                    notes.append(f"{cite} lines {h[3]}-{h[5] - 1}: its whole subtree")
        segments = lineage.split(" § ") if lineage else []
        for depth in range(len(segments) - 1, -1, -1):
            above = " § ".join(segments[:depth])
            h = next((x for x in heads if x[0] == above), None)
            if h is None:
                continue
            label = f"`{path}{' § ' + above if above else ''}`"
            if depth == len(segments) - 1 and above:
                notes.append(f"{label} lines {h[3]}-{h[5] - 1}: its parent whole")
            if h[4] > h[3]:
                notes.append(f"{label} lines {h[3]}-{h[4] - 1}: " + ("its file's text before its first section" if not above else "an ancestor's text before its first child heading"))
        return search_results.Result("lines", citation, narrowed, "as asked", "complete", places, notes)

    def _part(self, path, head, key):
        """-> (first line, last line) of the keyed part a Spec of Record address names within a section: a record, by its
        identifying fields, or a table's row, by the columns its key names."""
        if head[0] == "Test Fixtures":
            # Consult the complete file's index. A section slice would hide a second heading.
            return self.db.execute("""
                select p.line_start, p.line_end from parts p join files f on f.sha=p.sha
                where f.path=? and p.lineage=? and p.key=?""", (path, head[0], key)).fetchone()
        return search_markdown_keys.find_part(self._rows(path, head[3], head[5]), key)

    # -- where a term is used

    # @canon-spec specs/methodology/glossary/writing-an-entry.md § Writing an Entry
    def other_names(self, term):
        """-> the other names the glossary gives a term: its abbreviation and each name its entry is also called."""
        rows = self.db.execute("select l.text from known f join lines l on l.sha=f.sha where f.path='specs/methodology/glossary/glossary.md' and l.text like '|%'").fetchall()
        wanted = search_models.squeeze(term).lower()
        for (text,) in rows:
            cells = [search_models.squeeze(c) for c in constructs.cells(search_models.strip_links(text))]
            if len(cells) < 3 or cells[0] in ("Term", "") or set(cells[0]) <= set("-: "):
                continue
            names = [cells[0]] + ([cells[1]] if cells[1] else [])
            also = re.search(r"Also called ([^.]*)\.", cells[2])
            names += [search_models.squeeze(n) for n in also.group(1).split(",")] if also else []
            if wanted in [n.lower() for n in names]:
                return [n for n in names if n.lower() != wanted]
        return []

    def terms(self, term, narrowed=None, exact=False):
        """-> every place using a word, a phrase or an identifier, in every form it takes and under every other name the
        glossary gives it: where a form's words stand together, and, unless asked for exact, each sentence of prose
        holding a form's words in their order with other words between, marked `words apart`."""
        narrowed = self._narrow(narrowed)
        return self._answer("terms", term, narrowed, lambda: self._terms_used(term, narrowed, exact), exact)

    def _terms_used(self, term, narrowed, exact=False):
        forms = [search_models.squeeze(term)] + self.other_names(term)
        found = {}
        for form in forms:
            query = search_tokens.phrase(form)
            if not query:
                continue
            alone = set(self.db.execute("select f.path, t.n from terms t join files f on f.sha = t.sha where terms match ?", (query,)))
            # a phrase standing only where a line is read with the line after it is broken across the two
            broken = {(path, n) for path, n in self.db.execute("select f.path, t.n from term_pairs t join files f on f.sha = t.sha where term_pairs match ?", (query,))
                      if (path, n) not in alone and (path, n + 1) not in alone}
            for path, n in alone | broken:
                if self._within(path, narrowed) and self._together_in_prose(path, n, form, (path, n) in broken):
                    found.setdefault((path, n), form)
        places = [self._place(path, n) for path, n in sorted(found)]
        if not exact:
            apart = self._words_apart(forms, narrowed)
            places = sorted(places + [self._place(path, first, last).marked_apart() for path, first, last in apart], key=lambda p: (p.path, p.first, p.apart))
        run = ("each form searched as a phrase, every word reduced to its stem and every identifier split into its words: "
               + ", ".join(f"`{f}`" for f in forms) + (". The glossary gives the term no other name" if len(forms) == 1 else ". The names after the first are the glossary's other names for it")
               + (". Asked for exact, only where a form's words stand together" if exact else
                  ". A form written as more than one word is found too where those words stand in their order within one sentence of prose with other words between them, "
                  "each such place marked `words apart`; an identifier written as one word keeps its words together"))
        result = search_results.Result("terms", term, narrowed, run, "complete", places, exact=exact)
        if not search_tokens.phrase(search_models.squeeze(term)):
            result.notes.append("the term reduces to no word, so the search asked of nothing by it")
            result.names_nothing.append(search_identity.NO_WORD)
        for path, why in sorted(self._unread.items()):
            result.notes.append(f"`{path}`: its code's comments were not all read, so words apart in them are missing here. {why}. "
                                "Run setup-spec-of-record.py --prepare-languages, then search again")
        return result

    # -- which places match a pattern

    def _prose(self, path):
        """-> [(first line, last line, sentence)] of each sentence of prose a file of the target holds, read once for each
        content in a search, as `prose_sentences` reads them."""
        row = self.db.execute("select f.sha, c.kind, c.language from files f join contents c on c.sha = f.sha where f.path=?", (path,)).fetchone()
        if not row:
            return []
        held = self.__dict__.setdefault("_prose_of", {})
        if row[0] not in held:
            text, unread = "\n".join(r[0] for r in self.db.execute("select text from lines where sha=? order by n", (row[0],))), []
            held[row[0]] = search_tokens.prose_sentences(text, row[1], row[2], self.selected_languages, unread), unread
        said, unread = held[row[0]]
        if unread:
            self._unread[path] = unread[0]
        return said

    def _together_in_prose(self, path, n, form, broken=False):
        """Whether a place where the index finds a form's words together holds them together within one sentence: on
        line n alone, or, broken, across line n and the line after it. A form of one word always does, and so do lines
        no sentence of prose covers, since words outside prose, in code or in a heading, are found together alone. Lines
        of prose do only where a sentence covering them holds the form's words together, or, on one line, where the
        line's text outside the sentences standing on it alone, code before a comment, holds them: so words standing
        in two sentences, two cells, two rows or two fields are never found together."""
        wanted = search_tokens.stems(form)
        if len(wanted) < 2:
            return True
        last_line = n + 1 if broken else n
        covering = [(first, last, s) for first, last, s in self._prose(path) if first <= last_line and last >= n]
        if not covering or any(search_tokens.together_in(search_tokens.stems(s), wanted) for _, _, s in covering):
            return True
        if broken:
            return False
        rest = self._line(path, n)
        for first, last, s in covering:
            if first == last == n:
                rest = rest.replace(s, " ")
        return any(search_tokens.together_in(search_tokens.stems(sentence), wanted) for _, _, sentence in search_tokens.run_sentences([(n, rest)]))

    def _line(self, path, n):
        """-> the text of a file's line n, counted from 1, as the index holds it."""
        row = self.db.execute("select l.text from lines l join files f on f.sha = l.sha where f.path=? and l.n=?", (path, n)).fetchone()
        return row[0] if row else ""

    def _words_apart(self, forms, narrowed):
        """-> {(path, first line, last line)} of each sentence of prose holding a form's words in their order with other
        words between them and holding them nowhere together. Each word of a form as its searcher wrote it, apart from
        the next by white space, is one group of stems: an identifier the index splits into several words, `TypeScript`
        or `append_entry`, stays one group, so only the words a searcher wrote apart may stand apart. A file is read
        only where it holds every word of the form somewhere."""
        apart = set()
        for form in forms:
            groups = [g for g in (search_tokens.stems(word) for word in form.split()) if g]
            if len(groups) < 2:
                continue
            holding = None
            for word in set(re.findall(r"[^\W_]+", search_tokens.normalize(form))):
                shas = {r[0] for r in self.db.execute("select sha from terms where terms match ?", (f'"{word}"',))}
                holding = shas if holding is None else holding & shas
                if not holding:
                    break
            for path, in self.db.execute("select path from files where sha in (%s) order by path" % ",".join("?" * len(holding or ())), tuple(holding or ())) if holding else []:
                if not self._within(path, narrowed):
                    continue
                for first, last, sentence in self._prose(path):
                    if search_tokens.words_apart(sentence, groups):
                        apart.add((path, first, last))
        return apart

    def pattern(self, expression, narrowed=None):
        narrowed = self._narrow(narrowed)
        regex = re.compile(expression, re.M)   # a pattern that is no regular expression is refused before anything is read
        return self._answer("pattern", expression, narrowed, lambda: self._pattern(expression, regex, narrowed))

    def _pattern(self, expression, regex, narrowed):
        places = []
        for path, sha in self.db.execute("select path, sha from files order by path").fetchall():
            if not self._within(path, narrowed):
                continue
            lines = [r[0] for r in self.db.execute("select text from lines where sha=? order by n", (sha,))]
            if not lines:
                continue
            text, starts, at = "\n".join(lines), [], 0
            for line in lines:
                starts.append(at)
                at += len(line) + 1
            seen = set()
            for m in regex.finditer(text):
                first = max(i for i, s in enumerate(starts) if s <= m.start()) + 1
                last = max(i for i, s in enumerate(starts) if s <= max(m.start(), m.end() - 1)) + 1
                if (first, last) not in seen:
                    seen.add((first, last))
                    places.append(self._place(path, first, last))
        return search_results.Result("pattern", expression, narrowed, "as asked, in Python's `re` syntax with `^` and `$` matching at each line, over each file's whole text. A pattern is for a flaw in formatting or structure: a term, a citer or a structure has a search of its own",
                      "complete", places)

    # -- which units of code hold a structure

    def code_structure(self, structure, name, narrowed=None):
        narrowed = self._narrow(narrowed)
        if structure not in search_identity.STRUCTURES:
            raise ValueError(f"no structure `{structure}`: a structure is one of {', '.join(search_identity.STRUCTURES)}")
        return self._answer("code structure", f"{structure} {name}", narrowed, lambda: self._code_structure(structure, name, narrowed))

    def _code_structure(self, structure, name, narrowed):
        places, notes = [], []
        if structure == "annotated-with":
            rows = self.db.execute("select f.path, c.line, c.unit, c.written from citations c join files f on f.sha=c.sha where c.form='annotation' and c.fenced=0 "
                                   "and c.written like ? order by f.path, c.line", ("%" + name + "%",)).fetchall()
            for path, line, unit, written in rows:
                if self._within(path, narrowed):
                    places.append(self._place(path, line))
                    covered = f"the unit `{unit}`" if unit else "the statement under it"
                    notes.append(f"`{path}` line {line}: {covered}, annotated with `{written}`")
        else:
            wanted = [structure] + (["calls"] if structure == "constructs" else [])
            classes = {r[0] for r in self.db.execute("select distinct s.name from structures s join units u on u.sha=s.sha and u.name=s.unit "
                                                     "where s.structure='defines' and u.kind in ('class','struct','record')")}
            rows = self.db.execute(f"select f.path, s.line, s.unit, s.structure, c.language from structures s join files f on f.sha=s.sha join contents c on c.sha=s.sha "
                                   f"where s.name=? and s.structure in ({','.join('?' * len(wanted))}) order by f.path, s.line, s.unit", [name] + wanted).fetchall()
            seen = set()
            for path, line, unit, found, language in rows:
                if not self._within(path, narrowed) or (path, line, unit) in seen:
                    continue
                if structure == "constructs" and found == "calls" and not (name in classes or (language == "python" and name[:1].isupper())):
                    continue
                seen.add((path, line, unit))
                places.append(self._place(path, line))
                notes.append(f"`{path}` line {line}: the unit `{unit}`")
            if structure in ("extends", "implements") and any(r[4] == "c_sharp" for r in rows):
                notes.append("C#'s syntax does not tell a class extended from an interface implemented, so each name in a type's base list is listed for both.")
        blind = self.db.execute("select f.path, c.note, c.language from files f join contents c on c.sha=f.sha where c.kind='code' and c.note != '' order by f.path").fetchall()
        blind = [(p, n) for p, n, lang in blind if self._within(p, narrowed) and search_references.operation_gap(lang, structure, n)]
        if blind:
            notes.append("Files no structure was searched in, or not wholly:")
            notes += [f"`{p}`: {n}" for p, n in blind]
        run = "as asked, matched on the name as the code writes it, in no comment and no string. The answer holds what the syntax shows, and is blind to a call made by reflection or by a name built as the code runs"
        return search_results.Result("code structure", f"{structure} {name}", narrowed, run, "complete", places, notes)

    # -- which places say the same as a passage

    def meaning(self, passage, narrowed=None, limit=None, start=None):
        """-> a part of the ranking of the places saying the same as a passage, or as the section a Spec of Record address names:
        `limit` places from the place `start`, the first RANKED where neither is given. What was asked is ranked
        against distinct whole-passage and eligible sentence views. Lexical and vector retrieval propose parents.
        A rare close match carries more weight than a view similar to many other parents. A resolved application
        can receive one hop of evidence from its identifiable provision. The result gives the containing passage.

        Asked by a Spec of Record address, the search gives others and not the one it was given: the ranking holds neither that
        section nor a place whose section refers to it, and those places are listed apart, whole, with every part. Asked
        by a passage, it sets no place apart, and its caller leaves out by their Spec of Record addresses the places it does not want.
        What it ranks is a section's prose: no line of a fenced block, no heading, no front matter, and no passage or
        sentence shorter than SENTENCE.

        Parts asked one after another make up one ranking while the files stand: the first places are ordered from each
        ranking's first CANDIDATES, and a part further on reads each ranking further without reordering what an
        earlier reading gave (TIERS)."""
        limit, start = search_identity.RANKED if limit is None else limit, 1 if start is None else start
        if limit < 1 or start < 1:
            raise ValueError("a ranking's limit and its start are each a whole number from 1")
        asked, own, citing = search_models.squeeze(passage.strip("`")) if passage.strip().startswith("`") else search_models.squeeze(passage), None, set()
        if search_tokens.is_question(asked):
            raise ValueError(search_identity.QUESTION_TURNED_BACK)
        narrowed = self._narrow(narrowed)
        index_storage.embed_missing(self.db, self._vectors)
        texts = [asked]

        def nothing(note, names=()):
            return self._finish(search_results.Result("meaning", passage, narrowed, "as asked", "ranked", [], [note], part=(start, 0), names_nothing=names))

        address = self._address(asked)
        if address and address[0]:
            path, lineage, key, why = self._resolve(asked, "known")
            if why:
                return nothing(f"the Spec of Record address does not resolve: {why}", [search_identity.NO_PLACE])
            own = (path, lineage)
            texts = [r[0] for r in self.db.execute("select p.text from passages p join known f on f.sha=p.sha where f.path=? and p.lineage=? order by p.line_start", (path, lineage))]
            if not texts:
                return nothing("the place it names holds no passage of prose to compare")
            citing = {(p.path, p.lineage) for p in self._citing(f"{own[0]}{' § ' + own[1] if own[1] else ''}").places}
        units = [list(dict.fromkeys([text, *search_references.sentences(text)])) for text in texts]
        vectors = iter(self._vectors([u for group in units for u in group]))
        units = [[(u, next(vectors)) for u in group] for group in units]
        scorer = search_scoring.PassageScores(self, narrowed, units)
        stands = {}

        def where(passage_id):
            """-> the file and the section a passage stands in, or None where it stands in no file of the target or
            outside what the search is narrowed to."""
            if passage_id not in stands:
                rows = self.db.execute("select f.path, p.lineage from passages p join files f on f.sha=p.sha where p.id=? order by f.path", (passage_id,))
                stands[passage_id] = next((tuple(row) for row in rows if self._within(row[0], narrowed) and tuple(row) != own), None)
            return stands[passage_id]

        def rankings(text, vector):
            """-> the rankings of the passages against one text: by its words and by its vector, each against every
            passage and against every sentence. Each takes how many rows to read and gives the rows it read and the
            passages they rank."""
            words = re.findall(r"[^\W_]+", search_tokens.normalize(text))
            query = " OR ".join('"' + w + '"' for w in dict.fromkeys(words))

            def passage_terms(pool):
                rows = [r[0] for r in self.db.execute("select pid from passage_terms where passage_terms match ? order by bm25(passage_terms) limit ?", (query, pool))] if words else []
                return len(rows), rows

            by_passage, by_sentence = scorer.nearest(vector)

            def passage_vectors(pool):
                return len(by_passage[:pool]), by_passage[:pool]

            def sentence_terms(pool):
                rows = [r[0] for r in self.db.execute("select pid from sentence_terms where sentence_terms match ? order by bm25(sentence_terms) limit ?", (query, pool))] if words else []
                return len(rows), list(dict.fromkeys(rows))

            def sentence_vectors(pool):
                return len(by_sentence[:pool]), by_sentence[:pool]

            return passage_terms, passage_vectors, sentence_terms, sentence_vectors

        def candidates(fetch, depth):
            """-> the first `depth` passages of a ranking that stand in the target's files, within what the search is
            narrowed to, and whether the ranking held more. The index holds the passages of each target reading its
            kind of durable file, and of no file of the other kind, so more of the ranking is read until that many of
            the target's own are found or the ranking ends."""
            pool = min(depth * 4, search_identity.DEEPEST)
            while True:
                read, ranking = fetch(pool)
                kept = []
                for passage_id in ranking:
                    if where(passage_id) is None:
                        continue
                    kept.append(passage_id)
                    if len(kept) == depth:
                        return kept, True
                if read < pool or pool >= search_identity.DEEPEST:
                    return kept, False
                pool = min(pool * 4, search_identity.DEEPEST)

        def fused(depth):
            """-> the places in the order the rankings read to `depth` fuse to, and whether any ranking held more."""
            found, more = set(), False
            for group in units:
                for text, vector in group:
                    for fetch in rankings(text, vector):
                        ranking, held = candidates(fetch, depth)
                        found.update(ranking)
                        more = more or held
            order, seen = [], set()
            for passage_id in scorer.order(found, " ".join(texts)):
                for path, first, last in self.db.execute("select f.path, p.line_start, p.line_end from passages p join files f on f.sha=p.sha where p.id=? order by f.path", (passage_id,)):
                    place = self._place(path, first, last)
                    if place not in seen and (path, place.lineage) != own and self._within(path, narrowed):
                        seen.add(place)
                        order.append(place)
            return order, more

        ranking, given, alike = [], set(), None
        for depth, upto in search_identity.TIERS:
            order, more = fused(depth)
            alike = order if alike is None else alike
            for place in order:
                if upto is not None and len(ranking) >= upto:
                    break
                if place not in given and (place.path, place.lineage) not in citing:
                    given.add(place)
                    ranking.append(place)
            if len(ranking) >= start - 1 + limit or not more:
                break
        places, notes = ranking[start - 1:start - 1 + limit], []
        if citing:
            # the places listed apart are every passage of a section referring to the one asked with, the same whatever part
            # is asked for: those most alike first, in the order the first reading ranks them, then the rest
            apart = [p for p in alike if (p.path, p.lineage) in citing]
            held = set(apart)
            for path, lineage in sorted(citing):
                for first, last in self.db.execute("select p.line_start, p.line_end from passages p join files f on f.sha=p.sha where f.path=? and p.lineage=? order by p.line_start", (path, lineage)).fetchall():
                    place = self._place(path, first, last)
                    if place not in held and self._within(path, narrowed):
                        held.add(place)
                        apart.append(place)
            if apart:
                notes.append("Places whose section refers to the passage's own, listed apart, since each may rely on it and not restate it:")
                notes += apart
        run = (f"passages retrieved by words and by the vectors of the local model `{search_identity.MODEL}`, ranked by their distinct passage "
               f"and sentence matches, comparable conditions and resolved applications, and {limit} place{'' if limit == 1 else 's'} "
               f"given from place {start} of the ranking")
        self.computed += 1
        result = search_results.Result("meaning", passage, narrowed, run, "ranked", places, notes, part=(start, len(places)))
        if own is None and not re.findall(r"[^\W_]+", search_tokens.normalize(asked)):
            result.notes.append("the passage reduces to no word, so nothing of it was ranked by its words")
            result.names_nothing.append(search_identity.NO_WORD)
        self._nothing_under(result, narrowed)
        return self._finish(result)

"""SQLite schema, content rows and stored vectors for the search index."""

import languages
from pathlib import Path
from . import _identity as search_identity
from . import _markdown_keys as search_markdown_keys
from . import _models as search_models
from . import _parsers as search_parsers
from . import _references as search_references
from . import _tokens as search_tokens
import ast
import hashlib
import reading
import sqlite3


def open_index(scratch, kind, target):
    """Return the connection and whether the schema or model required a fresh index."""
    import sqlite_vec
    db = sqlite3.connect(scratch / search_identity.INDEX[kind])
    # kept in write-ahead mode, so a process reading the index beside the search writing it, as a comparison's
    # seeding copies it, holds none of its writes back and is held back by none
    db.execute("pragma journal_mode=wal")
    db.enable_load_extension(True)
    sqlite_vec.load(db)
    db.enable_load_extension(False)
    db.execute("create table if not exists meta(key text primary key, value text)")
    row = db.execute("select value from meta where key='schema'").fetchone()
    # Class lookups and text ranking read across targets. A new reader
    # invalidates every derived row, including unopened historical targets.
    generation = "/".join((search_identity.SCHEMA, search_identity.MODEL, search_identity.own_reading()))
    built = not row or row[0] != generation
    if built:
        for (name,) in db.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%' and name != 'meta'").fetchall():
            try:
                db.execute(f"drop table if exists {name}")
            except sqlite3.OperationalError:
                pass
        db.executescript(f"""
            create table placed(target text, path text, sha text, size integer, mtime_ns integer, stamp text, primary key(target, path));
            create table contents(sha text primary key, kind text, language text, note text, uses_parser integer);
            create table lines(sha text, n integer, text text, stands text, primary key(sha, n));
            create table parts(sha text, lineage text, key text, line_start integer, line_end integer);
            create index parts_sha on parts(sha, lineage);
            create virtual table terms using fts5(norm, sha unindexed, n unindexed, tokenize='porter unicode61');
            create virtual table term_pairs using fts5(norm, sha unindexed, n unindexed, tokenize='porter unicode61');
            create table headings(sha text, lineage text, occurrence integer, level integer, line integer, own_end integer, subtree_end integer);
            create table citations(sha text, line integer, host text, form text, fenced integer, written text, path text, lineage text, key text, unit text);
            create table units(sha text, name text, kind text, line_start integer, line_end integer);
            create table structures(sha text, structure text, name text, unit text, line integer);
            create table passages(id integer primary key, sha text, lineage text, line_start integer, line_end integer, text text, text_sha text);
            create virtual table passage_terms using fts5(norm, pid unindexed, tokenize='porter unicode61');
            create table embeddings(text_sha text primary key, vector blob);
            create virtual table passage_vectors using vec0(embedding float[{search_identity.DIMENSIONS}] distance_metric=cosine);
            create table sentences(id integer primary key, sha text, pid integer, text text, text_sha text);
            create virtual table sentence_terms using fts5(norm, pid unindexed, tokenize='porter unicode61');
            create virtual table sentence_vectors using vec0(embedding float[{search_identity.DIMENSIONS}] distance_metric=cosine);
            create index sentences_sha on sentences(sha);
            create index sentences_pid on sentences(pid);
            create index sentences_text on sentences(text_sha);
            create index placed_sha on placed(sha);
            create index headings_sha on headings(sha);
            create index citations_target on citations(path, lineage);
            create index citations_sha on citations(sha);
            create index structures_name on structures(name, structure);
            create index passages_sha on passages(sha);
            create index passages_text on passages(text_sha);
            create table term_rows(sha text, name text, first integer, last integer);
            create index term_rows_sha on term_rows(sha);
            create index units_sha on units(sha);
            create index structures_sha on structures(sha);
        """)
        db.execute("insert or replace into meta values('schema', ?)", (generation,))
        db.commit()
    # the answers the search kept, one to a question: what was asked, the snapshot code of the files it answered
    # over, the code of the search's own reading, and for a search of the working files the code of the operative
    # files as they stand (`kept_answer`)
    db.execute("create table if not exists answers(asked text primary key, snapshot text, reading text, operative text, held text)")
    # the index holds each target's files apart, which content stands at which path in each, and a search reads
    # its own target's alone: `files` is those, and `known` adds the operative files as they stand for a search of
    # the working files, which reads a place a working file names against them and gives no place among them
    known = (target, search_identity.CURRENT_OPERATIVE) if target == search_identity.WORKING else (target,)
    db.execute(f"create temp view files as select path, sha, size, mtime_ns from placed where target = '{target}'")
    db.execute("create temp view known as select path, sha from placed where target in (" + ", ".join(f"'{t}'" for t in known) + ")")
    return db, built


def drop_content(db, sha):
    """Take out of the index what one content gave, no file holding that content any more."""
    passages = db.execute("select id, text_sha from passages where sha=?", (sha,)).fetchall()
    parts = db.execute("select id, text_sha from sentences where sha=?", (sha,)).fetchall()
    db.executemany("delete from passage_vectors where rowid=?", [(pid,) for pid, _ in passages])
    db.executemany("delete from passage_terms where rowid=?", [(pid,) for pid, _ in passages])
    db.executemany("delete from sentence_vectors where rowid=?", [(sid,) for sid, _ in parts])
    db.executemany("delete from sentence_terms where rowid=?", [(sid,) for sid, _ in parts])
    for name, first, last in db.execute("select name, first, last from term_rows where sha=?", (sha,)).fetchall():
        db.execute(f"delete from {name} where rowid between ? and ?", (first, last))
    for table in ("contents", "lines", "parts", "term_rows", "headings", "citations", "units", "structures", "passages", "sentences"):
        db.execute(f"delete from {table} where sha=?", (sha,))
    db.executemany("delete from embeddings where text_sha=? and not exists (select 1 from passages where text_sha=?) and not exists (select 1 from sentences where text_sha=?)",
                   [(ts, ts, ts) for ts in {ts for _, ts in passages + parts}])


def _terms(db, name, sha, rows):
    """Index the words of a content's lines under row numbers of its own run, kept so the rows are found again by
    their numbers when the content leaves the index."""
    first = (db.execute("select value from meta where key=?", (name,)).fetchone() or ("0",))[0]
    first = int(first) + 1
    db.executemany(f"insert into {name}(rowid, norm, sha, n) values(?,?,?,?)", [(first + i, norm, sha, n) for i, (norm, n) in enumerate(rows)])
    if rows:
        db.execute("insert into term_rows values(?,?,?,?)", (sha, name, first, first + len(rows) - 1))
        db.execute("insert or replace into meta values(?,?)", (name, str(first + len(rows) - 1)))


def _is_code(rel, code_roots):
    """An explicit file list has no project stack to classify its paths."""
    if code_roots is None:
        return Path(rel).suffix.lower() not in ("", ".txt")
    return (rel.startswith(".ai/skills/") and "/scripts/" in rel
            or any(rel == root or rel.startswith(root + "/") for root in code_roots))


def add_content(db, sha, rel, data, code_roots):
    """Index one new content hash. The caller owns path placement and the transaction."""
    suffix, stem = Path(rel).suffix.lower(), Path(rel).stem
    try:
        text = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    except UnicodeDecodeError:
        db.execute("insert into contents values(?,?,?,?,0)", (sha, "binary", "", "it is no text, and nothing in it is searched"))
        return
    lines = text.split("\n")
    kind, language, note, stands = "text", "", "", [""] * len(lines)
    uses_parser = False
    if suffix == ".md":
        kind = "markdown"
        plain = search_models.strip_links(text)
        rows = search_models.markdown_lines(plain)
        stands = [search_identity.STANDS.get(ln.stands_in, "") for ln in reading.lines(plain)]
        heads = search_models.markdown_headings(rows)
        db.executemany("insert into headings values(?,?,?,?,?,?,?)", [(sha,) + h for h in heads])
        db.executemany("insert into parts values(?,?,?,?,?)", [(sha,) + p for p in search_markdown_keys.markdown_parts([r[0] for r in rows], [r[1] for r in rows], heads)])
        db.executemany("insert into citations values(?,?,?,?,?,?,?,?,?,'')", [(sha,) + c for c in search_models.markdown_citations(rows, heads)])
        db.executemany("insert into passages(sha, lineage, line_start, line_end, text, text_sha) values(?,?,?,?,?,?)",
                       [(sha, p[0], p[1], p[2], p[3], hashlib.sha256(p[3].encode()).hexdigest()) for p in search_models.markdown_passages(rows, heads)])
    elif suffix in languages.TEST_DEFINITIONS:
        # Step implementations are indexed in their own programming language.
        kind = "text"
    elif suffix in languages.CODE or suffix in search_references.NO_UNITS or _is_code(rel, code_roots) or languages.variant(rel):
        kind, language = "code", search_references.LANGUAGES.get(suffix) or languages.variant(rel) or ""
        comments = None
        if language:
            (units, structures, note, comments), uses_parser = search_parsers.indexed_units(text, stem, language)
        else:
            units, structures = [(stem, "file", 1, len(lines))], []
            note = (f"{search_references.NO_UNITS[suffix]} has no units, so the file is one unit and no structure is searched in it" if suffix in search_references.NO_UNITS
                    else f"the search has no parser for {f'a {suffix} file' if suffix else 'a file of this kind'}, so the file is one unit and no structure is searched in it")
        db.executemany("insert into units values(?,?,?,?,?)", [(sha,) + u for u in units])
        db.executemany("insert into structures values(?,?,?,?,?)", [(sha,) + s for s in structures])
        for line, written, path, lineage, key in search_markdown_keys.comment_annotations(lines):
            if comments is not None and line not in comments:
                continue
            db.execute("insert into citations values(?,?,?,?,?,?,?,?,?,?)", (sha, line, "", "annotation", 0, written, path, lineage, key, search_markdown_keys.unit_covered(units, comments, lines, line)))
        if language == "python":
            try:
                for node in ast.walk(ast.parse(text)):
                    doc = ast.get_docstring(node) if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) else None
                    for piece in search_references.split_passage(search_models.squeeze(doc)) if doc else []:
                        first = getattr(node, "lineno", 1)
                        db.execute("insert into passages(sha, lineage, line_start, line_end, text, text_sha) values(?,?,?,?,?,?)",
                                   (sha, "", first, first + doc.count("\n") + 1, piece, hashlib.sha256(piece.encode()).hexdigest()))
            except (SyntaxError, ValueError):
                pass
    db.execute("insert into contents values(?,?,?,?,?)", (sha, kind, language, note, uses_parser))
    db.executemany("insert into lines values(?,?,?,?)", [(sha, i + 1, line, stands[i] if i < len(stands) else "") for i, line in enumerate(lines)])
    _terms(db, "terms", sha, [(search_tokens.normalize(line), i + 1) for i, line in enumerate(lines) if line.strip()])
    _terms(db, "term_pairs", sha, [(search_tokens.normalize(line + " " + lines[i + 1]), i + 1) for i, line in enumerate(lines[:-1]) if line.strip() and lines[i + 1].strip()])
    held = db.execute("select id, text from passages where sha=?", (sha,)).fetchall()
    db.executemany("insert into passage_terms(rowid, norm, pid) values(?,?,?)", [(pid, search_tokens.normalize(t), pid) for pid, t in held])
    db.executemany("insert into sentences(sha, pid, text, text_sha) values(?,?,?,?)",
                   [(sha, pid, s, hashlib.sha256(s.encode()).hexdigest()) for pid, t in held for s in search_references.sentences(t)])
    db.executemany("insert into sentence_terms(rowid, norm, pid) values(?,?,?)",
                   [(sid, search_tokens.normalize(t), pid) for sid, pid, t in db.execute("select id, pid, text from sentences where sha=?", (sha,)).fetchall()])


def _embed(db, new, vectors):
    """Embed the passages and eligible sentences in new content, reusing each vector by text hash."""
    todo = {}
    for sha in new:
        for table in ("passages", "sentences"):
            for text, text_sha in db.execute(f"select text, text_sha from {table} where sha=? and text_sha not in (select text_sha from embeddings)", (sha,)):
                todo[text_sha] = text
    # the model pads a batch to its longest text, and holds what a batch needs: texts of a like length are run
    # together, a few at a time, and each run's vectors are written before the next, so memory stays level
    ordered = sorted(todo.items(), key=lambda item: len(item[1]))
    for at in range(0, len(ordered), search_identity.EMBED_RUN):
        run = ordered[at:at + search_identity.EMBED_RUN]
        db.executemany("insert or replace into embeddings values(?,?)", list(zip([k for k, _ in run], vectors([v for _, v in run]))))
    for sha in new:
        db.execute("insert into passage_vectors(rowid, embedding) select p.id, e.vector from passages p join embeddings e on e.text_sha = p.text_sha"
                   " where p.sha=? and p.id not in (select rowid from passage_vectors)", (sha,))
        db.execute("insert into sentence_vectors(rowid, embedding) select s.id, e.vector from sentences s join embeddings e on e.text_sha = s.text_sha"
                   " where s.sha=? and s.id not in (select rowid from sentence_vectors)", (sha,))


def embed_missing(db, vectors):
    """Give each passage and each sentence the index holds with no vector yet its vector, through `_embed`, so only
    a search by meaning computes one, and the vectors it writes are kept for every later search."""
    missing = [sha for (sha,) in db.execute(
        "select sha from passages where id not in (select rowid from passage_vectors)"
        " union select sha from sentences where id not in (select rowid from sentence_vectors)")]
    if missing:
        _embed(db, missing, vectors)
        db.commit()

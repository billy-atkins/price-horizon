"""Time the 258-judgment packing cycle and repair checks in isolated processes."""
import json
import subprocess
import time
from types import SimpleNamespace
from unittest.mock import patch

import audit_run
import design_documents
import design_evidence
import spec_checks
import spec_text
from record_checks import _prose
import search
import audit_selection
from support import digest, fixtures

fx = fixtures("audit-run")


def put(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding='utf8', newline='\n')


def project(root, count):
    put(root / audit_run.READING_CHECKS, fx['tide-reading-checks'])
    put(root / 'specs/methodology/semantic-check-methods/finished-style.md', fx['tide-style-method'])
    put(root / 'specs/methodology/design-workflow/audit-assignment.md', fx['tide-limits'].replace('400,000', '26,000'))
    put(root / 'docs/style.md', fx['tide-style'])
    put(root / 'docs/tides.md', ''.join(('## Station %04d\n\nThe flood starts at marker %04d. %s\n\n' % (i, i,
            'Confirm the reading before publishing the tide table. ' * 5) for i in range(count))))


def git(root, *args):
    return subprocess.check_output(['git', '-c', 'core.autocrlf=false', '-c', 'user.name=Test', '-c',
            'user.email=bench@example.invalid', '-c', 'commit.gpgsign=false', *args], cwd=root, text=True).strip()


def init(root):
    git(root, 'init', '-q')
    git(root, 'add', 'docs', 'specs')
    git(root, 'commit', '-qm', 'Synthetic inputs')
    return git(root, 'rev-parse', 'HEAD')


def timed(f, *args, **kw):
    then = time.perf_counter_ns()
    r = f(*args, **kw)
    return ((time.perf_counter_ns() - then) / 1000000.0, r)


def bench(tmp):
    ms = {}
    counts = {}
    proj = tmp / 'project'
    project(proj, 128)
    base = init(proj)
    report = '.ai/tmp/audit-specs/run/report.md'
    args = ['documentation']

    def start(name, **kw):
        return audit_run.start(proj, report.replace('run/', name + '/'), args, **kw)
    ms['cold'], (run, shares) = timed(start, 'cold')
    inventory = sorted(run.data['judgments'])
    assert len(inventory) == 258, len(inventory)
    assert sum((len(s['judgments']) for s in shares)) == len(inventory)
    counts.update(cold=len(inventory), shares=len(shares), inventory=digest(json.dumps(inventory).encode()))
    initial = audit_run.BRIEF_TOKENS + sum((len((proj / p).read_text(encoding='utf8')) // 4 for p in audit_run.ENTRY if (proj / p).exists()))

    def retrieve():
        size = 0
        for s in shares:
            ps = audit_run.share_pieces(proj, s['share'])
            size += initial + ((proj / s['share']).stat().st_size + sum((len(p) for p in ps))) // 4
        return size
    ms['all_pieces'], counts['input_est'] = timed(retrieve)

    def read_one():
        for _ in range(20):
            piece = audit_run.read_piece(proj, shares[0]['share'], 1)[1]
            assert piece
    ms['piece_x20'], _ = timed(read_one)

    def finger():
        texts = audit_run.Texts(proj)
        return len({audit_run.fingerprint(texts, run.held, *row) for row in run.data['judgments'].values()})
    ms['fingerprint'], counts['distinct'] = timed(finger)
    for s in shares:
        files = {(run.data['judgments'][key][0], run.data['judgments'][key][1].split(' § ')[0]) for key,
                _ in s['judgments'].values()}
        answers = [dict(kind='satisfied', check=c, file=f, **{'except': []}) for c, f in sorted(files)]
        answers.extend(dict(kind='candidate', candidate=i, judgment=None, reason='Synthetic control')
                       for i in s['candidates'])
        put(proj / s['answers'], ''.join(json.dumps(row) + '\n' for row in answers))
    ms['join'], rest = timed(run.join)
    assert not rest and len(run.owed()) == 0, (len(rest), len(run.data.get('answered', {})),
            str(run.data.get('refused'))[:230])
    ms['warm'], (_, again) = timed(start, 'warm')
    assert not again
    counts['warm_shares'] = len(again)
    doc = proj / 'docs/tides.md'
    put(doc, doc.read_text(encoding='utf8').replace('marker 0042', 'marker 5678'))
    ms['targeted'], (change, delta) = timed(start, 'local', base=base)
    counts['local'] = len(change.data['judgments'])
    assert counts['local'] == 2 and all(('Station 0042' in k for k in change.data['judgments']))
    ms['changed_tree'], (full, fresh) = timed(start, 'changed')
    counts['reassigned'] = sum((len(s['judgments']) for s in fresh))
    assert counts['reassigned'] == 2
    repeated = tmp / 'rank'
    project(repeated, 12)
    put(repeated / 'docs/repeated.md',
            ''.join(('## Area %d\n\nCount every tide in the same manner.\n\n' % i for i in range(120))))
    calls = []

    class Ranking:

        def meaning(self, query, limit=10, **kw):
            calls.append(query)
            return SimpleNamespace(places=[SimpleNamespace(path='docs/tides.md', lineage='Station %04d' % i,
                    first=1 + i * 4, last=3 + i * 4) for i in range(6)])

        def close(self):
            pass
    with patch.object(search, 'search_of', return_value=Ranking()):
        ms['rank'], pairs = timed(audit_run.same_saying, repeated, audit_run.Texts(repeated),
                ['docs/repeated.md:%d' % (3 + i * 4) for i in range(120)])
    assert len(pairs) == 600, len(pairs)
    counts.update(pairs=len(pairs), ranking_calls=len(calls))
    return (ms, counts)


def verify(tmp):
    proj = tmp / 'project'
    project(proj, 128)
    base = init(proj)
    orig = design_evidence.independent_readings
    inv = []

    def reads(*args, **kw):
        inv.append(1)
        listed = orig(*args, **kw)
        listed[audit_run.RULE_LIVES] = ['docs/tides.md:%d -> meaning' % (3 + 4 * i) for i in range(128)]
        return listed
    calls = []

    class Ranking:

        def meaning(self, query, limit=10, **kw):
            calls.append(query)
            return SimpleNamespace(places=[])

        def close(self):
            pass
    unit = 'docs/tides.md § Station 0042'
    row = ['Finished style', unit, None]
    key = audit_run.key_of(*row)
    prior = dict(preserved=True, issues={'1': dict(key=key, subjects=row)}, scope=['documentation'])
    with (patch.object(design_evidence, 'independent_readings', reads),
          patch.object(search, 'search_of', return_value=Ranking()),
          patch.object(audit_selection, 'report_reference', return_value=(base, prior))):
        ms, (run, shares) = timed(audit_run.start, proj, '.ai/tmp/audit-specs/verify/report.md', ['documentation'],
                verify='previous.md')
    assert list(run.data['judgments']) == [key], list(run.data['judgments'])[:5]
    return ({'verify': ms}, dict(inventories=len(inv), ranking_calls=len(calls), questions=len(run.data['judgments'])))


def citations(tmp):
    proj = tmp / 'project'
    project(proj, 128)
    put(proj / 'docs/repeated.md',
            ''.join(('## Area %d\n\nCount every tide in the same manner.\n\n' % i for i in range(120))))
    pairs = {(file, 'docs/repeated.md:%d' % (3 + i * 4)) for file in ['docs/tides.md',
            'docs/style.md'] for i in range(120)}
    calls = []

    class Ranking:

        def meaning(self, query, limit=10, narrowed=None):
            calls.append((query, limit, *narrowed))
            return SimpleNamespace(places=[SimpleNamespace(first=3, path=narrowed[0])])

        def close(self):
            pass
    with patch.object(search, 'search_of', return_value=Ranking()):
        ms, results = timed(audit_run.cited_parts, proj, audit_run.Texts(proj), pairs)
    assert len(set(results)) == 240
    return ({'cited_parts': ms}, dict(ranking_calls=len(calls), comparisons=len(results),
            inventory=digest(json.dumps(sorted(results)).encode())))


def rule(tmp):
    proj = tmp / 'project'
    project(proj, 1024)
    base = init(proj)
    orig = design_evidence.independent_readings

    def reads(*args, **kw):
        listed = orig(*args, **kw)
        listed[audit_run.RULE_LIVES] = ['docs/tides.md:%d -> meaning' % (3 + 4 * i) for i in range(1024)]
        return listed
    calls = []

    class Ranking:

        def meaning(self, query, limit=10, **kw):
            calls.append(query)
            return SimpleNamespace(places=[SimpleNamespace(path='docs/tides.md', lineage='Station %04d' % i,
                    first=1 + i * 4, last=3 + i * 4) for i in (42, 998)])

        def close(self):
            pass
    row = [audit_run.RULE_LIVES, 'docs/tides.md § Station 0042', 'docs/tides.md § Station 0998']
    key = audit_run.key_of(*row)
    prior = [dict(key=key, subjects=row)]
    with patch.object(design_evidence, 'independent_readings', reads), patch.object(search, 'search_of', return_value=Ranking()):
        ms, result = timed(audit_run.judgments, proj, audit_run.Texts(proj), ['documentation'], base, repairs=prior)
    assert list(result[0]) == [key], list(result[0])[:5]
    assert len(calls) == 2, len(calls)
    return ({'rule': ms}, dict(ranking_calls=len(calls), questions=len(result[0])))


def report_sample(proj, saved, cold):
    assert bool(spec_text.canon_texts.held) != cold
    assert audit_run.prepass_path(proj).exists() == saved
    warnings = []
    with patch.object(spec_checks, 'check', wraps=spec_checks.check) as full, \
            patch.object(spec_checks, 'ignore_rules', wraps=spec_checks.ignore_rules) as ignored, \
            patch.object(_prose, 'ignore_rules', ignored):
        ms, findings = timed(audit_run.report_checks, proj, warnings)
    assert full.call_count == int(not saved) and ignored.call_count == 1
    result = dict(findings=len(findings), warnings=len(warnings),
                  digest=digest(json.dumps([sorted(findings), sorted(warnings)]).encode()),
                  checks=full.call_count, ignore_checks=ignored.call_count)
    return dict(ms=ms, result=result, details={})


def reporting(tmp):
    """Compare a full check with evidence reused in this process and in a fresh one."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context

    proj = tmp / 'project'
    project(proj, 128)
    put(proj / '.gitignore', '.ai/tmp/\n')
    init(proj)
    rows = {'report.cold-checks': report_sample(proj, saved=False, cold=True)}
    audit_run.prepass(proj, [])
    rows['report.saved-checks'] = report_sample(proj, saved=True, cold=False)
    with ProcessPoolExecutor(max_workers=1, mp_context=get_context('spawn')) as fresh:
        rows['report.reopened-checks'] = fresh.submit(report_sample, proj, saved=True, cold=True).result()
    return rows


def context_readings(tmp):
    """Measure a whole comparison and a file with repeated citations."""
    from statistics import median
    import audit_evidence as evidence

    module = "stations.py"
    declarations = [f"def station_{n}(height):\n    return height + {n}\n" for n in range(256)]
    original = "\n".join(declarations)
    edited = original.replace("return height + 125\n", "return height - 125\n")
    place = audit_run.EARLIER + "base" + audit_run.DEPENDING
    measurements = {}
    samples = []
    for _ in range(3):
        texts = audit_run.Texts(tmp)
        texts.held[module] = edited.split("\n")
        earlier = texts.before["base", module] = audit_run.Texts(tmp)
        earlier.held[module] = original.split("\n")
        ms, reading = timed(evidence.comparison, texts, audit_run.HOME_HOLDS, module, place, "base", "pair")
        samples.append(ms)
    _, prior, mapping, note = reading
    work = dict(current=sum(end - start + 1 for start, end in mapping["current"]),
                removed=len(prior), added=mapping["new"], lost=mapping["removed"])
    measurements["context.whole"] = dict(ms=median(samples), result=work, details=dict(map_chars=len(note)))

    refs = ["[`routes.md § " + side + " § Authority`](routes.md#" + side + "-authority)"
            for side in ("sending", "receiving")]
    source = [f"{i}: See {refs[i % 2]} for this station." for i in range(1, 2001)]
    samples = []
    for _ in range(3):
        ms, (key, compact) = timed(evidence.citation_key, source)
        samples.append(ms)
    length = sum(len(s) + 1 for s in compact) + len(evidence.KEY_TITLE) + 1
    length += sum(len(short) + len(full) + 4 for short, full in key.items())
    measurements["context.citations"] = dict(ms=median(samples), result=dict(lines=len(compact), keys=len(key)),
                                             details=dict(display_chars=length))
    return measurements


def run(tmp, name):
    if name == "report":
        return reporting(tmp)
    measure = {"bench": bench, "citations": citations, "rule": rule, "verify": verify}[name]
    reads = {}
    if name in ("citations", "rule"):
        with patch.object(spec_text, "spec_texts", wraps=spec_text.spec_texts) as inventory, \
                patch.object(spec_text, "canon_files", wraps=spec_text.canon_files) as canon, \
                patch.object(design_evidence, "logic_constructs", wraps=design_evidence.logic_constructs) as logic:
            times, counts = measure(tmp)
        reads = {"spec_inventories": inventory.call_count + canon.call_count, "logic_table_reads": logic.call_count}
        if reads != {"spec_inventories": 0, "logic_table_reads": 1}:
            raise ValueError(f"{name} changed Markdown lookup work: {reads}")
    else:
        times, counts = measure(tmp)
    limits = {key: counts.pop(key) for key in ("input_est", "ranking_calls", "inventories") if key in counts}
    limits.update(reads)
    rows = {name + "." + phase: dict(ms=value, result=counts, details=limits) for phase, value in times.items()}
    if name == "bench":
        rows.update(context_readings(tmp))
    return rows

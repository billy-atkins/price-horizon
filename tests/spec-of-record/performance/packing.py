"""Time the 258-judgment packing cycle and repair checks in isolated processes."""
import json
import subprocess
import time
from types import SimpleNamespace
from unittest.mock import patch

import audit_run as ar
import design_documents as dd
import search
from support import digest, fixtures

fx = fixtures("audit-run")


def put(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding='utf8', newline='\n')


def project(root, count):
    put(root / ar.READING_CHECKS, fx['tide-reading-checks'])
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
        return ar.start(proj, report.replace('run/', name + '/'), args, **kw)
    ms['cold'], (run, shares) = timed(start, 'cold')
    inventory = sorted(run.data['judgments'])
    assert len(inventory) == 258, len(inventory)
    assert sum((len(s['judgments']) for s in shares)) == len(inventory)
    counts.update(cold=len(inventory), shares=len(shares), inventory=digest(json.dumps(inventory).encode()))
    initial = ar.BRIEF_TOKENS + sum((len((proj / p).read_text(encoding='utf8')) // 4 for p in ar.ENTRY if (proj / p).exists()))

    def retrieve():
        size = 0
        for s in shares:
            ps = ar.share_pieces(proj, s['share'])
            size += initial + ((proj / s['share']).stat().st_size + sum((len(p) for p in ps))) // 4
        return size
    ms['all_pieces'], counts['input_est'] = timed(retrieve)

    def read_one():
        for _ in range(20):
            piece = ar.read_piece(proj, shares[0]['share'], 1)[1]
            assert piece
    ms['piece_x20'], _ = timed(read_one)

    def finger():
        texts = ar.Texts(proj)
        return len({ar.fingerprint(texts, run.held, *row) for row in run.data['judgments'].values()})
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
        ms['rank'], pairs = timed(ar.same_saying, repeated, ar.Texts(repeated),
                ['docs/repeated.md:%d' % (3 + i * 4) for i in range(120)])
    assert len(pairs) == 600, len(pairs)
    counts.update(pairs=len(pairs), ranking_calls=len(calls))
    return (ms, counts)


def verify(tmp):
    proj = tmp / 'project'
    project(proj, 128)
    base = init(proj)
    orig = dd.independent_readings
    inv = []

    def reads(*args, **kw):
        inv.append(1)
        listed = orig(*args, **kw)
        listed[ar.RULE_LIVES] = ['docs/tides.md:%d -> meaning' % (3 + 4 * i) for i in range(128)]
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
    key = ar.key_of(*row)
    prior = dict(preserved=True, issues={'1': dict(key=key, subjects=row)}, scope=['documentation'])
    with (patch.object(dd, 'independent_readings', reads),
          patch.object(search, 'search_of', return_value=Ranking()),
          patch.object(ar, 'report_reference', return_value=(base, prior))):
        ms, (run, shares) = timed(ar.start, proj, '.ai/tmp/audit-specs/verify/report.md', ['documentation'],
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
        ms, results = timed(ar.cited_parts, proj, ar.Texts(proj), pairs)
    assert len(set(results)) == 240
    return ({'cited_parts': ms}, dict(ranking_calls=len(calls), comparisons=len(results),
            inventory=digest(json.dumps(sorted(results)).encode())))


def rule(tmp):
    proj = tmp / 'project'
    project(proj, 1024)
    base = init(proj)
    orig = dd.independent_readings

    def reads(*args, **kw):
        listed = orig(*args, **kw)
        listed[ar.RULE_LIVES] = ['docs/tides.md:%d -> meaning' % (3 + 4 * i) for i in range(1024)]
        return listed
    calls = []

    class Ranking:

        def meaning(self, query, limit=10, **kw):
            calls.append(query)
            return SimpleNamespace(places=[SimpleNamespace(path='docs/tides.md', lineage='Station %04d' % i,
                    first=1 + i * 4, last=3 + i * 4) for i in (42, 998)])

        def close(self):
            pass
    row = [ar.RULE_LIVES, 'docs/tides.md § Station 0042', 'docs/tides.md § Station 0998']
    key = ar.key_of(*row)
    prior = [dict(key=key, subjects=row)]
    with patch.object(dd, 'independent_readings', reads), patch.object(search, 'search_of', return_value=Ranking()):
        ms, result = timed(ar.judgments, proj, ar.Texts(proj), ['documentation'], base, repairs=prior)
    assert list(result[0]) == [key], list(result[0])[:5]
    assert len(calls) == 2, len(calls)
    return ({'rule': ms}, dict(ranking_calls=len(calls), questions=len(result[0])))


def run(tmp, name):
    times, counts = {"bench": bench, "citations": citations, "rule": rule, "verify": verify}[name](tmp)
    limits = {key: counts.pop(key) for key in ("input_est", "ranking_calls", "inventories") if key in counts}
    return {name + "." + phase: dict(ms=value, result=counts, details=limits) for phase, value in times.items()}

"""Measure group retries and discovery for zero or one follow-up match."""
import statistics
import json
import time
from types import SimpleNamespace
from unittest.mock import patch

import audit_run as ar
import search
from support import fixtures

fx = fixtures("audit-run")


def write(p, body):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body, encoding='utf-8', newline='\n')


def send(p, share, lines):
    write(p / share['answers'], ''.join((json.dumps(row) + '\n' for row in lines)))


def line(j, index):
    return {'kind': 'support', 'judgment': j,
            'places': ['docs/tides.md § ' + ('Spring' if index % 2 == 0 else 'Neap') + ' Tides']}


def satisfied(file):
    return {'kind': 'satisfied', 'check': 'Finished style', 'file': file, 'except': []}


def grouped(p, count, case):
    files = ['docs/copy%03d.md' % i for i in range(count)]
    for path, key in {ar.READING_CHECKS: 'tide-reading-checks-style-alone', ar.LIMITS_HOME: 'tide-limits',
            'docs/tides.md': 'tide-guide', **{file: 'tide-style' for file in files}}.items():
        write(p / path, fx[key])
    t = time.perf_counter()
    r, (share,) = ar.start(p, '.ai/tmp/audit-specs/first.md', ['documentation'])
    prepared = time.perf_counter()
    j, = share['alike']
    group = ar.asked_as(share, j)
    assert len(group) == count and len(r.data['judgments']) == count + 2
    lines = [satisfied('docs/tides.md')]
    if case == 'same':
        lines.append(satisfied(files[0]))
    elif case == 'no-progress':
        lines = [line(j, 0)]
    else:
        for n, key in enumerate(group):
            member = j + '.' + str(n + 1)
            if case == 'partial' and n == count - 1:
                continue
            lines.extend(({'kind': 'answer', 'judgment': member, 'result': 'satisfied'}, line(member, n)))
    send(p, share, lines)
    pending = r.join()
    if pending:
        more, = pending
        if case == 'no-progress':
            send(p, more, [])
        else:
            replies = []
            for ident, (key, _) in more['judgments'].items():
                file = r.data['judgments'][key][1].split(' § ')[0]
                replies.append(satisfied(file))
                if key in group:
                    replies.append(line(ident, group.index(key)))
            send(p, more, replies)
        assert not r.join()
    finished = time.perf_counter()
    assert r.data['ended']
    shares = r.data['shares']
    locations = [(s['pass'], k) for s in shares for jid in s['judgments'] for k in ar.asked_as(s, jid)]
    duplicate = len(locations) - len(set(locations))
    if case == 'no-progress':
        assert len(r.owed()) == count + 2
    else:
        assert not r.owed()
        if case != 'same':
            for n, key in enumerate(group):
                own = r.answers(r.fp(key))[0]
                assert own['support'][0][0] == line('', n)['places'][0]
    assert not duplicate and len(shares) == (2 if case == 'partial' else 1)
    if case == 'partial':
        assert shares[-1]['pass'] == 2 and len(shares[-1]['judgments']) == 1
    timings = dict(prepare_ms=1000 * (prepared - t), return_ms=1000 * (finished - prepared),
                   total_ms=1000 * (finished - t))
    counts = dict(readers=len(shares), scheduled=len(locations), same_pass_repeats=duplicate, owed=len(r.owed()),
                  estimated_input=sum(s['input'] for s in shares),
                  return_bytes=sum((p / s['answers']).stat().st_size for s in shares))
    return timings, counts


guide = 'docs/tides.md'
style = 'docs/zstyle.md'
home = style + ' § Tide Style'


def probe(p, size, matches):
    checks = fx['tide-reading-checks-style-alone'].replace('Finished style', ar.RULE_LIVES)
    stations = ''.join('## Station %04d\n\nThe tide starts at %04d.%s\n\n' %
                       (i, i, ' Special marker.' if matches and i == 1 else '') for i in range(size))
    files = {ar.READING_CHECKS: checks.replace('docs/style.md', style), ar.LIMITS_HOME: fx['tide-limits'],
             style: fx['tide-style'], guide: stations}
    for path, text in files.items():
        (p / path).parent.mkdir(parents=True, exist_ok=True)
        (p / path).write_text(text, encoding='utf-8', newline='\n')
    r = ar.Run(p, p / '.ai/tmp/audit-specs/follow.md')

    def question(i):
        return [ar.RULE_LIVES, guide + ' § Station %04d' % i, home]
    seed = question(0)
    first = ar.key_of(*seed)
    r.data = dict(scope=['documentation'], judgments={first: seed}, initial=[first], comparisons={})
    r.tests = ({}, set())
    r.hold(r.fp(first), [dict(judgment=first, result='satisfied', subjects=seed, share='control', support=[], at=1,
            further=[[ar.RULE_LIVES, [dict(kind='terms', query='Special marker')]]])])
    operations = []

    class Engine:

        def meaning(self, query, **options):
            operations.append('rank')
            return SimpleNamespace(places=[SimpleNamespace(path=style, lineage='Tide Style', first=1, last=3)])

        def terms(self, query, **options):
            operations.append('filter')
            hit = SimpleNamespace(path=guide, first=7, last=7)
            return SimpleNamespace(places=[hit] if matches else [], completeness='complete')

        def close(self):
            pass
    with patch.object(search, 'search_of', return_value=Engine()):
        started = time.perf_counter()
        r.owe_further()
        ms = (time.perf_counter() - started) * 1000
        calls = len(operations)
        r.owe_further()
        assert len(operations) == calls
    expected = {first, ar.key_of(*question(1)), ar.key_of(ar.RULE_LIVES, question(1)[1], None)} if matches else {first}
    assert set(r.data['judgments']) == expected, list(r.data['judgments'])[:3]
    assert operations.count('filter') == 1
    return (ms, dict(ranks=operations.count('rank'), before_filter=operations.index('filter'), added=len(expected) - 1))


def groups(tmp):
    cases = {}
    for count, case in [(2, "same"), (2, "distinct"), (2, "no-progress"), (32, "distinct"), (32, "partial")]:
        name = f"groups.{case}-{count}"
        print(name, flush=True)
        times, counts = grouped(tmp / name, count, case)
        cases[name] = dict(ms=times["total_ms"], result=counts.pop("owed"), details=counts, phases=times)
    return cases


def follow(tmp):
    cases = {}
    for count in (16, 128, 512):
        for hits in (0, 1):
            name = f"follow.{count}-{hits}"
            print(name, flush=True)
            runs = [probe(tmp / f"{name}-{i}", count, hits) for i in range(3)]
            work = runs[0][1]
            assert all(row == work for _, row in runs)
            samples = [ms for ms, _ in runs]
            cases[name] = dict(ms=statistics.median(samples), result=work.pop("added"), details=work, samples=samples)
    return cases

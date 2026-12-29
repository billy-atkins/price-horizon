"""Exercise audit selection, packing, retry, reporting, repair and fixture discovery."""
import json
import os
from pathlib import Path
import subprocess
import time
from types import SimpleNamespace
from unittest.mock import patch

import audit_run
import code_checks
import design_documents
import search
import search._requirements as requirements
from support import fixtures, digest

HOME = Path.cwd()
LIB = Path(".ai/skills/lib/spec-of-record")
fx = fixtures("audit-run", "audit-reader-answers", "audit-targeted-assignment")
CHECK = audit_run.READING_CHECKS
LIMIT = audit_run.LIMITS_HOME
STYLE = "docs/style.md"
GUIDE = "docs/tides.md"
RULE = STYLE+" § Tide Style"
TEST = "tests/spec-of-record/scripts/harbor/test_clock.py"
FIX = "tests/spec-of-record/fixtures/harbor.md"
CLOCK = ".ai/skills/lib/spec-of-record/clock.py"
USER = ".ai/skills/lib/spec-of-record/harbor.py"
METHOD = audit_run.METHODS+"finished-style.md"
REPORT = ".ai/tmp/audit-specs/"
OPTIONS = ["architecture","citation-support","index-descriptions","repeated-rules","skill-scripts","tests-and-fixtures"]
cases = {}


def identity(value):
    return digest(json.dumps(value, sort_keys=True).encode())


def put(root, path, text):
    dest = root / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding='utf-8', newline='\n')


def make(root, checks='tide-reading-checks-style-alone', **extra):
    for path, key in {CHECK: checks, LIMIT: 'tide-limits', STYLE: 'tide-style', **extra}.items():
        put(root, path, fx[key])
    return root


def commit(root):

    def git(*args):
        return subprocess.check_output(['git', '-c', 'core.autocrlf=false', '-c', 'user.name=Benchmark', '-c',
                'user.email=bench@example.invalid', '-c', 'commit.gpgsign=false', *args], cwd=root, text=True).strip()
    git('init', '-q')
    git('add', '-f', '.')
    git('commit', '-qm', 'Synthetic')
    return git('rev-parse', 'HEAD')


def measure(case, func, check):
    print(case, flush=True)
    start = time.perf_counter_ns()
    value = func()
    ms = (time.perf_counter_ns() - start) / 1_000_000
    evidence = check(value)
    assert case not in cases
    cases[case] = dict(result=evidence, ms=ms)
    return value


def batch(count, func):
    return [func() for _ in range(count)]


def shape(items):
    return dict(size=len(items), digest=identity(sorted(items)))


def release_readings(tmp):
    p = make(tmp / 'release', 'tide-reading-checks-of-pairs')
    put(p, 'specs/index.md', fx['tide-product-index-of-a-folder'])
    for name, fixture in [('index.md', 'tide-harbor-folder-index'), ('architecture.md', 'tide-product-overview'),
                          ('posting.md', 'tide-product-harbor')]:
        put(p, 'specs/harbor/' + name, fx[fixture])
    def compare(options):
        choice = audit_run.Selection(p, 'deep' if options else None, options)
        texts = audit_run.Texts(p)
        listed = audit_run.judgments(p, texts, ['core-canon'], selection=choice)[0]
        return set(listed), sorted(texts.subjects)

    cases = {}
    for name, options in [('standard', []), ('architecture', ['architecture']),
                          ('index-descriptions', ['index-descriptions']),
                          ('both', ['architecture', 'index-descriptions'])]:
        cases[name] = measure('release.' + name, lambda: compare(options), lambda result: dict(
            questions=shape(result[0]), files=shape(result[1])))
    assert not cases['standard'][0]
    assert all(files == cases['standard'][1] for _, files in cases.values())
    architecture, indexes = cases['architecture'][0], cases['index-descriptions'][0]
    assert len(architecture) == 2 and len(indexes) == 3 and architecture.isdisjoint(indexes)
    assert cases['both'][0] == architecture | indexes


def choice_matrix(tmp):
    p = make(tmp / 'selection', **{GUIDE: 'tide-guide', 'docs/notes.md': 'tide-notes-citing',
            CLOCK: 'tide-clock-citing-the-style', FIX: 'tide-fixture-file', TEST: 'tide-fixture-tests',
            'tests/spec-of-record/scripts/harbor/conftest.py': 'tide-fixture-tests-set'})
    table = fx['tide-reading-checks'].rstrip() + '\n'
    for key in ('tide-reading-checks-of-pairs', 'tide-reading-checks-of-skill-form'):
        table += '\n'.join(fx[key].splitlines()[4:]) + '\n'
    table += table.splitlines()[4].replace('Finished style', 'Where a rule lives') + '\n'
    put(p, CHECK, table)
    calls = []

    def rank(self, query, *args, **kwargs):
        calls.append(query)
        return SimpleNamespace(places=[SimpleNamespace(path=STYLE, lineage='Tide Style', first=1, last=3)])
    comparisons = links()

    def discover(options):
        calls.clear()
        selection = audit_run.Selection(p, 'deep' if options else None, options if options != 'all' else (), options == 'all')
        t = audit_run.Texts(p)
        listed = audit_run.judgments(p, t, ['documentation', 'skills'], comparisons=comparisons, selection=selection)[0]
        return (set(listed), sorted(t.subjects), len(calls))
    rows = {}
    ordinary = [name for name in OPTIONS if name not in ('architecture', 'index-descriptions')]
    with patch.object(search.Local, 'meaning', rank):
        discover('all')
        for item in ['standard', *ordinary, 'explicit-all', 'all']:
            options = [] if item == 'standard' else OPTIONS if item == 'explicit-all' else 'all' if item == 'all' else [item]
            rows[item] = measure('depth.' + item, lambda: discover(options), lambda v: dict(questions=shape(v[0]),
                    files=shape(v[1]), rankings=v[2]))
    standard, files, _ = rows['standard']
    assert standard and all((r[1] == files for r in rows.values()))
    assert rows['standard'][2] == 0 and rows['repeated-rules'][2] > 0
    assert rows['all'] == rows['explicit-all']
    for name in ordinary:
        assert standard < rows[name][0] <= rows['all'][0], (name, rows)
    assert set.union(*(rows[n][0] for n in ordinary)) == rows['all'][0]
    return rows


def links():
    low = 'test_a_low_tide_follows_a_high_tide'
    users = {'high-tide': ['test_a_high_tide_is_read[summer]', 'test_a_high_tide_is_read[winter]', low],
             'low-tide': [low]}
    return {f'{FIX} [Fixture: {key}] -> scripts.harbor.test_clock::{test}'
            for key, tests in users.items() for test in tests}


def relationships(tmp):
    folder = make(tmp / 'fixtures', 'tide-reading-checks-of-skill-form', **{FIX: 'tide-fixture-file',
            TEST: 'tide-fixture-tests', 'tests/spec-of-record/scripts/harbor/conftest.py': 'tide-fixture-tests-set'})

    def inventory():
        texts = audit_run.Texts(folder)
        data = audit_run.judgments(folder, texts, ['skills'], comparisons=links())[0]
        assert {len(v) for v in texts.readers.values()} == {1, 2}
        return [k for k, v in data.items() if v[1].startswith(FIX)]
    assert len(measure('fixtures.readers', inventory, shape)) == 2
    start = commit(folder)
    put(folder, TEST, fx['harbor-high-reader'])

    def removed():
        data = audit_run.judgments(folder, audit_run.Texts(folder), ['skills'], start, {x for x in links() if 'test_a_high' in x})[0]
        return [(unit, place or '') for _, unit, place in data.values() if unit.startswith(FIX)]
    removed_items = measure('fixtures.removed-consumer', removed, shape)
    assert len(removed_items) == 2 and sorted((v for _, v in removed_items)) == ['', audit_run.READERS]
    p = make(tmp / 'callers', 'tide-reading-checks-of-skill-form', **{CLOCK: 'tide-clock-before',
            USER: 'tide-clock-callers'})
    base = commit(p)
    put(p, CLOCK, fx['tide-clock-after'])

    def current():
        t = audit_run.Texts(p)
        data = audit_run.judgments(p, t, ['skills'], base)[0]
        assert sorted((k for k in t.callers if k.startswith(USER))) == [USER + '::' + name for name in ('light',
                'read_tide', 'ring')], t.callers
        assert USER + '::wind' not in t.callers
        assert CLOCK + '::tide' in {v[1] for v in data.values()}
        assert CLOCK + '::lamp' not in {v[1] for v in data.values()}
        return data
    measure('targeted.changed-added-removed-callers', current, shape)
    p = make(tmp / 'rules', 'tide-reading-checks-of-pairs', **{GUIDE: 'tide-guide', 'docs/notes.md': 'tide-notes-citing'})
    base = commit(p)
    put(p, STYLE, fx['tide-style-revised'])

    def affected():
        data, _, _, deps = audit_run.judgments(p, audit_run.Texts(p), ['documentation'], base)
        assert deps and any(('docs/notes.md' in line[2] for lines in deps.values() for line in lines)), deps
        return (list(data), sorted((line[2] for lines in deps.values() for line in lines)))
    measure('targeted.changed-rule-and-dependents', affected,
            lambda v: dict(keys=shape([k.split(audit_run.EARLIER)[0] for k in v[0]]), dependents=shape(v[1])))


def access(tmp):
    p = make(tmp / 'required', **{GUIDE: 'tide-guide'})
    target = p / GUIDE
    expected = design_documents.evidence_revision(p)
    assert measure('access.normal', lambda: design_documents.evidence_revision(p), lambda v: v == expected) == expected
    original = Path.open

    def blocked(remaining):
        attempts = []

        def busy(path, *args, **kwargs):
            if path == target:
                attempts.append(1)
                if len(attempts) <= remaining:
                    raise PermissionError('busy')
            return original(path, *args, **kwargs)
        with patch.object(Path, 'open', busy):
            try:
                value = design_documents.evidence_revision(p)
            except OSError as error:
                assert remaining == 3 and GUIDE in str(error).replace('\\', '/'), error
            else:
                assert remaining == 1 and value == expected
        assert len(attempts) == min(3, remaining + 1)
        return len(attempts)
    measure('access.busy-once', lambda: blocked(1), int)
    measure('access.unreadable', lambda: blocked(3), int)
    tree = tmp / 'stack'
    exclude = []
    wanted = set()
    for i in range(32):
        sub = 'components/service-%02d/' % i
        put(tree, sub + 'main.tf', 'terraform {}\n')
        put(tree, sub + '.terraform.lock.hcl', 'generated\n')
        exclude.append(sub + '.terraform.lock.hcl')
        wanted.add(sub + 'main.tf')

    def listed(excluded):
        result = {x[1] for x in code_checks.stack_files(tree, ['components'], excluded)}
        assert result == wanted
        return result
    measure('exclusions.literal-32', lambda: listed(exclude), shape)
    measure('exclusions.pattern-32', lambda: listed(['components/**/.terraform.lock.hcl']), shape)


def diagnostic(tmp):
    p = make(tmp / 'tracing', **{GUIDE: 'tide-guide'})

    def request():
        return audit_run.judgments(p, audit_run.Texts(p), ['documentation'])[0]
    expected = request()
    for name in ('off', 'on'):
        log = tmp / 'timings.jsonl'
        options = {'SPEC_OF_RECORD_AUDIT_TIMINGS': str(log)} if name == 'on' else {}
        with patch.dict(os.environ, options):
            rows = measure('timing.' + name, lambda: batch(5, request), lambda v: shape(v[-1]))
        assert all((row == expected for row in rows))
        if name == 'on':
            events = [json.loads(line) for line in log.read_text(encoding='utf-8').splitlines()]
            assert len(events) == 5 and all((e['ok'] and 'judgments' in e['phases'] for e in events))
        else:
            assert not log.exists()


def distribution(tmp):
    p = make(tmp / 'packing', 'tide-reading-checks', **{METHOD: 'tide-style-method'})
    put(p, LIMIT, fx['tide-limits'].replace('400,000', '18,000'))
    put(p, GUIDE, ''.join(('## Station %03d\n\nMeasure station %03d. %s\n\n' % (i, i,
            'Read the tide before publishing it. ' * 9) for i in range(96))))
    run = audit_run.Run(p, p / REPORT / 'plan.md')
    audit_run.listed_run(run, ['documentation'], None)
    expected = shape(run.data['judgments'])
    assert expected['size'] == 194

    def assigned(shares):
        keys = [k for s in shares for k, _ in s['judgments'].values()]
        assert shape(keys) == expected and len(shares) > 1
        assert all((s.get('input', 0) <= s.get('limit', 18000) for s in shares))
        return shape(keys)
    shares = measure('distribution.pack', run.pack, assigned)
    owners = {}
    for index, s in enumerate(shares):
        for key, _ in s['judgments'].values():
            owners.setdefault(run.data['judgments'][key][1], set()).add(index)
    cases['distribution.pack']['details'] = dict(
        shares=len(shares), split_units=sum(len(v) > 1 for v in owners.values()),
        repeated_units=sum(len(v) - 1 for v in owners.values()), estimates=run.data.get('packing costs'))

    def deliver():
        return [[audit_run.read_piece(p, s['share'], n)[1] for n in range(1, s['pieces'] + 1)] for s in shares]
    parts = measure('distribution.retrieve-all', deliver,
            lambda lists: assigned(shares) if all((all(x) for x in lists)) else None)
    assert all(('Station %03d' % i in '\n'.join((x for group in parts for x in group)) for i in range(96)))
    cases['distribution.retrieve-all']['details'] = dict(characters=sum((len(x) for group in parts for x in group)),
            manifest_bytes=sum(((p / s['share']).stat().st_size for s in shares)))
    fresh = make(tmp / 'resume', **{GUIDE: 'tide-guide'})
    r, (part,) = audit_run.start(fresh, REPORT + 'first.md', ['documentation'])

    def resume():
        loaded = audit_run.Run(fresh, r.report)
        return loaded.join()
    pending = measure('retry.interrupted', resume, lambda rows: shape([k for s in rows for k,
            _ in s['judgments'].values()]))
    assert len(pending) == 1 and pending[0]['share'] == part['share']
    put(fresh, part['answers'], fx['tide-answers-satisfied'])
    loaded = audit_run.Run(fresh, r.report)
    assert loaded.join() == [] and (not loaded.owed())

    def report():
        loaded.write_report()
        return loaded.report.read_text(encoding='utf-8')
    text = measure('report.render-and-reconcile', report, lambda value: shape(loaded.data['judgments']))
    assert 'Findings' in text and len(loaded.data['judgments']) == 3
    assert 'Coverage' in text and 'Delivered input' in text and (loaded.data['accounted'] == 3)

    def restart():
        return audit_run.start(fresh, REPORT + 'again.md', ['documentation'], afresh=True)
    restarted, parts = measure('retry.start-again', restart, lambda pair: shape([k for s in pair[1] for k,
            _ in s['judgments'].values()]))
    assert len(parts) == 1 and restarted.owed() == sorted(loaded.data['judgments'])


def repair(tmp):
    p = make(tmp / 'repair', **{GUIDE: 'tide-guide'})
    first, (part,) = audit_run.start(p, REPORT + 'original.md', ['documentation'])
    put(p, part['answers'], fx['tide-answers-finding-and-observation'])
    assert not first.join() and len(first.data['findings']) == 1
    original = first.data['revision']

    def verify(name):
        return audit_run.start(p, REPORT + name + '.md', [], verify=first.report)

    def summary(pair):
        r, shares = pair
        assert r.data['base revision'] == original
        return dict(keys=shape(r.data['judgments']), owed=shape(r.owed()))
    unchanged, shares = measure('repair.outstanding', lambda: verify('unchanged'), summary)
    assert not shares and (not unchanged.join())
    assert list(unchanged.data['repairs'].values()) == ['outstanding']
    put(p, STYLE, fx['tide-style-revised'])
    changed, shares = measure('repair.changed-rule', lambda: verify('changed'), summary)
    assert shares
    for s in shares:
        files = {(changed.data['judgments'][key][0], changed.data['judgments'][key][1].split(' § ')[0]) for key,
                _ in s['judgments'].values()}
        put(p, s['answers'], ''.join((json.dumps(dict(kind='satisfied', check=c, file=f,
                **{'except': []})) + '\n' for c, f in sorted(files))))
    assert not changed.join()
    assert all((x.startswith('resolved') for x in changed.data['repairs'].values())), changed.data['repairs']
    q = make(tmp / 'support', **{GUIDE: 'ferry-time-repaired'})
    r, (share,) = audit_run.start(q, REPORT + 'dependency.md', ['documentation'])
    put(q, share['answers'], fx['tide-answers-satisfied'].rstrip() + '\n' + fx['tide-citation-support'])
    assert not r.join()
    put(q, GUIDE, fx['ferry-guide-two-crossings'])
    result = measure('repair.invalidated-support', lambda: audit_run.start(q, REPORT + 'verify.md', [], verify=r.report),
            lambda pair: shape(pair[0].owed()))
    assert 'Finished style | ' + RULE in result[0].owed(), result[0].owed()


def opening(tmp):
    # Local byte reads only. This measures no agent activity.
    p = tmp / 'opening'
    for path in audit_run.ENTRY:
        put(p, path, fx['tide-style'] * 300)

    def reading():
        return tuple(((p / f).read_bytes() for f in audit_run.ENTRY))

    def outcome(rows):
        assert all((r == rows[0] for r in rows))
        return dict(readers=len(rows), bytes=sum(map(len, rows[0])))
    measure('opening.separate-16', lambda: batch(16, reading), outcome)
    measure('opening.shared-16', lambda: [reading()] * 16, outcome)


def collection(tmp):
    import shutil
    p = make(tmp / 'collect', 'tide-reading-checks-of-skill-form', **{FIX: 'tide-fixture-file',
            TEST: 'tide-fixture-tests', 'tests/spec-of-record/scripts/harbor/conftest.py': 'tide-fixture-tests-set'})
    put(p, TEST, '''import pytest

@pytest.mark.reads("harbor.md","high-tide")
@pytest.mark.parametrize("season",["summer","winter"])
def test_a_high_tide_is_read(season):
    raise AssertionError("collection only")

@pytest.mark.reads("harbor.md","high-tide","low-tide")
def test_a_low_tide_follows_a_high_tide():
    raise AssertionError("collection only")
''')
    for name in ('pytest.ini', 'conftest.py'):
        rel = Path('tests/spec-of-record') / name
        shutil.copyfile(HOME / rel, p / rel)
    shutil.copytree(HOME / LIB, p / LIB, ignore=shutil.ignore_patterns('__pycache__'))

    def collected():
        cases, comparisons = audit_run.script_tests(p, p / REPORT / 'cases.md', ['skills'])
        assert comparisons == links(), comparisons
        return comparisons
    measure('fixtures.collect-pytest', collected, shape)


def pack_timing(tmp):
    for switch in ('off', 'on'):
        p = make(tmp / ('pipeline-' + switch), **{GUIDE: 'tide-guide'})
        log = tmp / 'operation.jsonl'
        with patch.dict(os.environ, {'SPEC_OF_RECORD_AUDIT_TIMINGS': str(log)} if switch == 'on' else {}):
            r, shares = measure('timing.start-' + switch, lambda: audit_run.start(p, REPORT + 'test.md', ['documentation']),
                    lambda pair: shape(pair[0].data['judgments']))
        assert len(shares) == 1
        if switch == 'on':
            event = json.loads(log.read_text(encoding='utf-8'))
            assert event['ok'] and event['counts']['initial_judgments'] == 3
            assert {'judgments', 'Run.pack', 'candidate_groups', 'delivery'} <= set(event['phases'])
            cases['timing.start-on']['trace'] = event


def regroup(tmp):
    p = make(tmp / 'regroup', **{GUIDE: 'tide-guide', 'docs/styles.md': 'tide-style'})
    r, (s,) = audit_run.start(p, REPORT + 'group.md', ['documentation'])

    def locate(share, name):
        return next((j for j, (key, _) in share['judgments'].items() if key.endswith(' | ' + name)))

    def finish():
        first = locate(s, RULE)
        put(p, s['answers'], fx['split-support'].replace('LEFT', first + '.1').replace('RIGHT', first + '.2'))
        assert not r.join() and (not r.data['unanswered'])
        for unit, place in [(RULE, 'Spring'), ('docs/styles.md § Tide Style', 'Neap')]:
            one, = r.answers(r.fp('Finished style | ' + unit))
            assert one['support'][0][0] == GUIDE + ' § ' + place + ' Tides'
        return r.data['judgments']
    measure('retry.split-evidence', finish, shape)
    assert len(r.data['shares']) == 1
    cases['retry.split-evidence']['details'] = dict(readers=len(r.data['shares']), assigned=sum((len(audit_run.asked_as(row,
            j)) for row in r.data['shares'] for j in row['judgments'])))


def oversized(tmp):
    p = make(tmp / 'large', **{GUIDE: 'tide-guide'})
    put(p, LIMIT, fx['tide-limits'].replace('400,000', '5,000'))
    put(p, GUIDE, '## Very large\n\n' + 'Read the complete table for this station. ' * 1500)

    def attempt():
        run, shares = audit_run.start(p, REPORT + 'large.md', ['documentation'])
        keys = {k for s in shares for k, _ in s['judgments'].values()}
        large = set(run.data['oversized'])
        assert any((GUIDE in k for k in large))
        assert not keys & large and keys | large == set(run.data['judgments'])
        return dict(open=shape(large), assigned=shape(keys))
    measure('distribution.oversized', attempt, dict)


def run(tmp):
    model = search.model_folder

    def installed_model():
        with patch.object(requirements, "home", return_value=HOME):
            return model()

    cases.clear()
    with patch.object(requirements, "model_folder", installed_model):
        for check in (diagnostic, pack_timing, choice_matrix, release_readings, relationships, access, collection,
                      distribution, repair, opening, regroup, oversized):
            check(tmp)
    return cases

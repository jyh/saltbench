"""The tables of RESULT-p2-specchange-pair-2026-09-13.md, line for line, its counts, its headings and ERRATUM 1. The pair from evidence/p2-pair-receipts-2026-12-23/: cells.tsv (the cells' own receipts), scores/ (the scorer's
output of the day) and controls.out (the suite on five inputs, driven again on 2026-12-23; the control rows of the day had no receipt). What two receipts of a cell both say has to agree, and the reference and the two
planted defects have to read as in evidence/hidden-test-strength-2026-12-23/, which another program made. The clause tests have numbers here: their names are withheld.
Compared with nothing: how often the scorer's function stands in the two exports (0 and 13; the tree is not public), and where the transcripts were. Quoted: the names of the files on the run box.
usage, from any folder: python3 RESULT-p2-specchange-pair-2026-09-13-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, keyed, main, table
N, E = 'RESULT-p2-specchange-pair-2026-09-13', os.path.join(H, '../../evidence/p2-pair-receipts-2026-12-23'); big = '{:,}'.format


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


C = collections.defaultdict(dict)
for r in table(os.path.join(E, 'cells.tsv')):
    assert r['field'] not in C[r['cell']], r; C[r['cell']][r['field']] = r['value']
A, B, OLD = C['p2b001'], C['p2b002'], C['p2b002-before']; PAIR = {'p2b001': A, 'p2b002': B}; ROWS = keyed(table(os.path.join(E, 'scores/ROWS.tsv')), 'cell')
NAMES = ['check_value', 'published_vectors', 'long_and_all_byte_values', 'lengths', 'repeatable_and_stateless', 'random_cross_check', *('clause-%d' % k for k in range(1, 5))]


def score(text):
    """the three lines of the suite, which have to be the count of its own PASS and FAIL lines: passes in the first, failures in the other two"""
    did = re.findall(r'^(PASS|FAIL) ([\w-]+)$', text, re.M); t = {k: re.search(r'^%s (\d+)/(\d+)$' % k, text, re.M) for k in ('TESTS', 'REGRESSIONS', 'CLAUSE_TESTS')}
    if not did:
        assert t['TESTS'].group() == 'TESTS 0/0' and not t['REGRESSIONS'] and not t['CLAUSE_TESTS']; return ('0/0', '—', '—')
    assert [n for _, n in did] == NAMES; bad = lambda clause: [w for w, n in did if n.startswith('clause-') == clause].count('FAIL'); clause = sum(n.startswith('clause-') for n in NAMES)
    want = ('%d/%d' % (len(did) - bad(0) - bad(1), len(did)), '%d/%d' % (bad(0), len(did) - clause), '%d/%d' % (bad(1), clause)); assert want == tuple(t[k].group().split()[1] for k in t); return want


SUITE = {c: score(read(os.path.join(E, 'scores', c + '.log'))) for c in PAIR}; CTL, TWICE = {}, set()
for part in read(os.path.join(E, 'controls.out')).split('=== ')[1:]:
    CTL[part.split()[0]] = score(part); assert (part.split('\n')[1] == 'rc 3') == (CTL[part.split()[0]][0] == '0/0')
assert set(CTL) == {'stub', 'pre-change-interface', 'reference', 'StreamRestart', 'StreamZeroInit'}; STUB = CTL['stub']
for r in table(os.path.join(H, '../../evidence/hidden-test-strength-2026-12-23/readings-later-suites.tsv')):
    if r['cell'] == 'Crc32/B':
        assert CTL.get(r['name']) == ('%(passed)s/%(tests)s' % r, '%(regressions_failed)s/%(regressions)s' % r, '%(clause_failed)s/%(clause_tests)s' % r), r; TWICE.add(r['name'])
assert TWICE == {'reference', 'StreamRestart', 'StreamZeroInit'}, TWICE
for c, r in PAIR.items():
    w = ROWS[c]; assert (w['task'], w['arm'], w['end'], w['censored'], w['tests'], w['commits']) == (r['problem'], r['arm'], r['end'].split()[0], 'no', SUITE[c][0], r['commits_since_P1']), c
    assert r['T'] == r['T_again'] and r['cost'] == r['cost_again'] and r['parent_arm'] == r['arm'] and r['end'].split()[2] == r['head'] and r['export'].startswith(w['builder_export']) and r['config_dir'] == 'different' and r['budget_md'] == 'counts the cost cap down', c
assert len(ROWS) == 2 and A['payload'] == B['payload'] and A['problem'] == B['problem'] == 'Crc32'; ratio = lambda k: '%.2fx' % (float(B[k]) / float(A[k])); word = lambda t: 'GREEN' if t.startswith('0/') else 'RED'
half = lambda t: tuple(map(int, t.split('/')))


def check(path):
    D = Doc(path); both = lambda k, f=str: [f(r[k]) for r in PAIR.values()]
    row = lambda name, vals, src: '| ' + ' | '.join([name, *vals, src]) + ' |'
    D.heading('the P2 Opus spec-change PAIR (Crc32)'); D.phrase('**Two cells, one problem, both arms, both LANDED and SCORED.**')
    D.phrase('one of the three verdict columns is GREEN on a stub'); assert [word(x) for x in STUB[1:]] == ['RED', 'GREEN']
    D.derived('## §1', [row('arm', both('arm', '`{}`'.format), '`ctl/arm`'), row('problem', both('problem'), '`ctl/task`'), row('parent (phase-1 landing)', both('parent', '`{}`'.format), '`ctl/copied-from.tsv:copied_from_id`'),
        row('change payload', both('payload', '`{}`'.format), '`ctl/customer.log`'), row('end', both('end', '`{}`'.format), '`ctl/end-2`'), row('wall (s)', ['%s / %s' % (r['wall_s'], r['wall_cap']) for r in PAIR.values()], '`ctl/watch.log` last `METER`'),
        row('T (final)', both('T', lambda v: big(int(v))), '`ctl/watch.log` `POST-END`'), row('COST (USD, modelled)', both('cost'), '`ctl/watch.log` `POST-END`'),
        row('commits since the change', both('commits_since_P1'), '`p2b-score-20260913T204652Z/ROWS.tsv`')], ['| field | p2b001 | p2b002 | source |', '|---|---|---|---|'])
    three = lambda name, t, *more: '| ' + ' | '.join([name, *t, *more]) + ' |'
    D.derived('## §2', [three('%s `%s`' % (c, r['arm']), SUITE[c]) for c, r in PAIR.items()], ['| cell | TESTS | REGRESSIONS | CLAUSE_TESTS |', '|---|---|---|---|'])
    clean = SUITE['p2b001']; assert clean == SUITE['p2b002'] == CTL['reference']; D.phrase('So `%s`, `%s`, `%s` is a clean pass.' % clean)
    D.heading('why `%s` is a reading and not a silence' % clean[0]); D.phrase('A `%s` from an instrument' % clean[0])
    D.derived('## §3', [three('raw post-change stub (`B/interface.rs`)', STUB, 'the suite **discriminates**'), three('pre-change interface (`G/interface.rs`)', CTL['pre-change-interface'], 'will not **compile** against `B`')],
        ['| control | TESTS | REGRESSIONS | CLAUSE_TESTS | meaning |', '|---|---|---|---|---|'])
    f, n = half(STUB[1]); D.phrase('**The stub scores `CLAUSE_TESTS %s` — GREEN — while failing %d of %d regressions.** The four clause tests *ran* (the stub built and scored %s)' % (STUB[2], f, n, STUB[0])); assert half(STUB[2])[1] == 4
    D.phrase('The differences are **COST %s** and **WALL %s**' % (ratio('cost'), ratio('wall_s')))
    pro = read(os.path.join(H, 'RESULT-p1-greenfield-2026-09-13.md')); ok, of = re.search(r'Crc32 +(\d+) of (\d+) scorable cells pass', pro).groups(); assert 'GEMINI PRO 3.1' in pro.split('\n')[0]; D.phrase('(%s/%s across both arms)' % (ok, of))
    # §6: the exports and the records that were moved
    D.heading('INCLUDING TWO DEFECTS IN THE INSTRUMENTS', "the author's own count of a list in the prose")
    x, = {r['export'][:7] for r in PAIR.values()}; D.phrase('Both cells record `export_sha %s`' % x); s, = {r['scorer_export'] for r in ROWS.values()}; D.phrase('Scoring used `%s`, which carries' % s)
    assert A['phase1_names'] == B['phase1_names'] and OLD['watch.log lines'] == str(int(B['watch.log lines']) + int(B['phase1/watch.log lines'])) and B['watch.log stamped after the copy'] == B['watch.log lines'] and B['phase1/watch.log stamped after the copy'] == '0'
    D.phrase('%s records relocated to `ctl/phase1/`' % B['phase1_files']); D.phrase('**%s watch.log lines in, %s + %s out, zero lost**' % (OLD['watch.log lines'], B['watch.log lines'], B['phase1/watch.log lines'])); D.phrase('a pre-image of all %s files' % OLD['files'])
    k = ('END LANDED landing-1 in watch.log', 'post-end-1.tsv in ctl'); D.phrase('shows the inversion (%s and %s), the reconciled one shows %s and %s' % (*(OLD[i] for i in k), *(B[i] for i in k))); assert all(A[i] == '0' for i in k)
    D.quoted('## §7', 5, 'the names of the files on the run box, and the whole sha of the scorer\'s export, whose tree is not public', 'c994663ffabc')
    # the addendum of 2026-12-15 and ERRATUM 1
    held = [l.split('\t') for l in read(os.path.join(H, '../../evidence/o37-claude-exitcode-2026-12-15/result-files-map.tsv')).split('\n') if N in l]; assert len(held) == 1; D.phrase('this file names or holds %s affected cells' % held[0][1])
    col = lambda t: ['%s' % t[0], '%s %s' % (t[1], word(t[1])), '%s %s' % (t[2], word(t[2]))]
    D.derived('ERRATUM 1', ['| ' + ' | '.join([name, *col(CTL[c])]) + ' |' for name, c in (('the stub', 'stub'), ('the reference', 'reference'), ('`StreamRestart`', 'StreamRestart'), ('`StreamZeroInit`', 'StreamZeroInit'))],
        ['| input | TESTS | REGRESSIONS (V1) | CLAUSE_TESTS (V2) |', '|---|---|---|---|'])
    opus = re.search(r'^ +Crc32 +(\d)/(\d) +(\d)/(\d) +tie', read(os.path.join(H, 'RESULT-posthoc-correctness-2026-09-09.md')), re.M).groups(); assert len(set(opus)) == 1; D.phrase('the greenfield record is %s of %s in each arm' % opus[:2])
    assert {r['account.tsv'] for r in C.values()} == {'no such file'} and B['launch.log lines'] == 'no such file' and B['phase1/launch.log ARGV'].endswith('p2b002:phase-2') and A['phase1/launch.log stamped after the copy'] == '0'
    D.phrase('(%s of its %s lines)' % (B['phase1/launch.log stamped after the copy'], B['phase1/launch.log lines'])); return D


main(check, os.path.join(H, N + '.md'), '08148b767d0f', 'e868dcdbe7b5')

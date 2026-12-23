"""Every table of RESULT-o90-stage1-rowR-2026-10-28.md (in the root of the repository), line for line, from the tracked copy of the set, rowR-2026-10-28/.
The figures of U1, of U2 and of the theorem options are counted here from the reads, the options and the frozen keys, by a count that shares no code with the
scorer. Then the scorer (o90_rowr_score.py) runs again over the same files: its output has to be score.out, byte for byte, and the lines that only it makes
(the halt, the causes of the unscored reads, the pool readings) are taken from that fresh output. Every file of the copy is held to SHA256SUMS.evidence.
See ../systems-v3/result_blocks.py for what this sees and what it does not. Nobody reads again here: an answer that is wrong in reads.tsv is wrong here.
usage, from any folder: python3 RESULT-o90-stage1-rowR-2026-10-28-tables-verify.py [RESULT.md] [--selftest]"""
import collections, hashlib, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, 'o90-2026-10-23'), os.path.join(H, '../systems-v3')]
from o90_rowr_score import score
from result_blocks import Doc, keyed, main, table
import reason_notes
N, Q = 'RESULT-o90-stage1-rowR-2026-10-28', os.path.join(H, 'o90-2026-10-23/rowR-2026-10-28')


def raw(*path):
    with open(os.path.join(*path), 'rb') as f:
        return f.read()


DRAW, READS, OPT, SPEC, K1, K2 = (table(os.path.join(Q, f + '.tsv')) for f in ('draw', 'reads', 'u2-options', 'frozen-specrec', 'frozen/u1/drawn', 'frozen/u2/items')); SEEN = keyed(READS, 'seq'); ARM = {r['episode']: r['arm'] for r in DRAW}
LISTED = dict(reversed(l.split(None, 1)) for l in raw(Q, 'SHA256SUMS.evidence').decode().splitlines()); FAILED = [f for f in os.listdir(os.path.join(Q, 'out')) if re.fullmatch(r'read-\d+\.FAIL-\d+\.json', f)]
assert {os.path.relpath(os.path.join(d, f), Q) for d, _, fs in os.walk(Q) for f in fs} - {'SHA256SUMS.evidence'} == {k.removeprefix('./').lstrip('*') for k in LISTED} and all(hashlib.sha256(raw(Q, k.lstrip('*'))).hexdigest() == v for k, v in LISTED.items())
FRESH, STATE = score(Q); assert FRESH + '\n' == raw(Q, 'score.out').decode() and STATE == 'HALTED'; FRESH = FRESH.split('\n')
only = lambda start: next(l for l in FRESH if l.startswith(start)); BY = 'by one reader mechanism (Gemini)'
# the count that shares no code with the scorer
KEY1, KEY2, KIND = {r['item']: r['key'] for r in K1}, {(r['item'], r['position']): r['key'].upper() for r in K2}, {r['item']: r['kind'] for r in K2}; IN = [r for r in SPEC if r['in_u1'] == 'yes']; ALL = sorted({r['problem'] for r in IN}, key=int)
NONE = [p for p in ALL if not any(r['problem'] == p and r['spec_recoverable'] == 'yes' for r in IN)]; pct = lambda a, b: '%.1f%%' % (100 * a / b)
assert all((r['kind'], r['item'], r['episode'], r['arm'], r['problem']) == tuple(SEEN[r['seq']][k] for k in ('kind', 'item', 'episode', 'arm', 'problem')) for r in DRAW if r['seq'] in SEEN) and {r['problem'] for r in DRAW if r['kind'] == 'U1'} == set(ALL)


def u1(name, problems):
    out, acc, right = ['U1 %s: %d problems %s' % (name, len(problems), ' '.join(problems))], {}, {}
    for a in ('a0', 'a5'):
        X = [r for r in READS if (r['kind'], r['arm']) == ('U1', a) and r['problem'] in problems]; ok = [r for r in X if r['status'] == 'OK']; assert {r['answer'] for r in ok} <= {'yes', 'no'}      # nobody answered `cannot tell`
        right[a] = {r['item']: r['answer'] == KEY1[r['item']] for r in ok}; good = sum(right[a].values()); acc[a] = 100 * good / len(ok); s = collections.Counter(r['spec_recoverable'] for r in IN if r['arm'] == a and r['problem'] in problems); assert len(right[a]) == len(ok)
        out.append('%s: reads %d · scored %d · correct %d · accuracy %s · cannot-tell 0 (scored wrong) · accuracy over answered %s (%d) · UNSCORED %d · spec_recoverable yes %d partial %d no %d' % (a, len(X), len(ok), good, pct(good, len(ok)), pct(good, len(ok)), len(ok), len(X) - len(ok), s['yes'], s['partial'], s['no']))
    pair = collections.Counter((right['a0'][i], right['a5'][i]) for i in right['a0'].keys() & right['a5'].keys()); out.append('paired items %d: both right %d · a5 only %d · a0 only %d · neither %d' % (sum(pair.values()), pair[True, True], pair[False, True], pair[True, False], pair[False, False]))
    return out + ['a5 − a0 accuracy %+.1f points (%s)' % (acc['a5'] - acc['a0'], BY)]


def u2(a):
    X = [o for o in OPT if ARM[o['episode']] == a]; ok = [o for o in X if o['verdict'] in ('USED', 'NOT-USED')]; art = collections.defaultdict(list)
    for o in ok: art[o['episode']].append(o['verdict'] == KEY2[o['item'], o['position']])
    return len({o['episode'] for o in X}), len(art), len(ok), len(X) - len(ok), sum(map(sum, art.values())), sum(100 * sum(v) / len(v) for v in art.values()) / len(art), sorted({o['episode'] for o in X} - set(art))


def theorem(a):
    """scored, correct, and the options of the reads that ended in a print timeout: ADDENDUM 6 says that every attempt of such a read has the timeout line"""
    X = [o for o in OPT if ARM[o['episode']] == a and KIND[o['item']] == 'theorem']; ok = [o for o in X if o['verdict'] in ('USED', 'NOT-USED')]
    tails = lambda q: ['print timeout' in str(json.loads(raw(Q, 'out', f)).get('stderr_tail')) for f in FAILED if f.startswith('read-%s.' % q)]
    late = {r['seq'] for r in READS if r['kind'] == 'U2' and r['status'] != 'OK' and tails(r['seq']) and all(tails(r['seq']))}
    return len(ok), sum(o['verdict'] == KEY2[o['item'], o['position']] for o in ok), sum(o['seq'] in late for o in X if o not in ok)


def check(path):
    D = Doc(path); n, m = len(READS), len(DRAW); kinds = lambda R: collections.Counter(r['kind'] for r in R); left = [r for r in DRAW if r['seq'] not in SEEN]; blob = raw(H, 'o90-2026-10-23/o90_rowr_score.py')
    D.phrase('(blob %s)' % hashlib.sha1(b'blob %d\0' % len(blob) + blob).hexdigest()[:12]); D.heading('O90 stage 1, row R', 'the name of the stage'); D.heading('HALTED at %d of %d' % (n, m))
    W = '## The set'; D.derived(W, [only('HALTED: %d of %d reads' % (n, m)), 'NOT READ (declared missing): ' + ' · '.join('seq %s U2 %s %s' % (r['seq'], r['item'], r['arm']) for r in left)]); assert only('NOT READ') and {r['kind'] for r in left} == {'U2'} and sorted(r['arm'] for r in left) == ['a0', 'a0', 'a5', 'a5']
    D.phrase('All %d U1 reads ran. %d of %d U2 reads ran.' % (kinds(READS)['U1'], kinds(READS)['U2'], kinds(DRAW)['U2'])); assert kinds(READS)['U1'] == kinds(DRAW)['U1']; D.phrase('every figure below is at n = %d' % n)
    # U1
    lines = u1('ALL', ALL) + u1('NEITHER-YES', NONE); route = only('U1 ROUTE'); D.derived('## U1 ', lines + [route]); assert [' '.join(l.split()) for l in FRESH[FRESH.index(lines[0]):FRESH.index(lines[0]) + 10]] == lines and 'NOT MET' in route
    # U2
    T = {a: u2(a) for a in ('a0', 'a5')}; D.derived('## U2 ', ['U2 %s: artifacts read %d (%d with a scored option) · options scored %d · UNSCORED options %d · POOLED accuracy %s · MEAN of per-artifact accuracy %.1f%% over %d (%s)' % (a, *t[:4], pct(t[4], t[2]), t[5], t[1], BY) for a, t in T.items()])
    D.phrase('Two a0 artifacts (%s and %s) have no scored option' % tuple(T['a0'][6])); assert not T['a5'][6]; P = {a: theorem(a) for a in ('a0', 'a5')}; lo, hi = ({a: f(*p) for a, p in P.items()} for f in (lambda s, c, l: c / (s + l), lambda s, c, l: (c + l) / (s + l))); seen = {a: p[1] / p[0] for a, p in P.items()}
    side = lambda x, y: '<' if x < y else '>'; signs = side(lo['a5'], hi['a0']), side(hi['a5'], lo['a0']); assert signs[0] != signs[1]
    D.derived('## U2 ', ['U2-theorem %s: options scored %d · correct %d · observed %s · timed-out options %d · bound WRONG %.1f%% · bound RIGHT %.1f%% (A6.8)' % (a, *p[:2], pct(p[1], p[0]), p[2], 100 * lo[a], 100 * hi[a]) for a, p in P.items()]
        + ['U2-theorem a5 vs a0: observed a5 %s a0 · a5-worst/a0-best a5 %s a0 · a5-best/a0-worst a5 %s a0 ⇒ UNDECIDED (the two bounds do not share one strict direction), beside the observed figure (A6.8)' % (side(seen['a5'], seen['a0']), *signs)])
    # the unscored reads and the pool: the scorer's lines
    U = only('UNSCORED reads'); D.derived('## UNSCORED', [U, only('Reads with a print-timeout')]); late = {a: sum(map(int, re.findall(r'print timeout U2-\w+ %s (\d+)' % a, U))) for a in ('a0', 'a5')}; D.phrase('print-timeout UNSCORED reads are a0 %d · a5 %d' % (late['a0'], late['a5']))
    assert sum(map(int, re.findall(r' a[05] (\d+)', U))) == sum(r['status'] != 'OK' for r in READS)
    L = only('POOL readings'); D.derived('## Spend', [L, only('A6.5 named reading')]); pool = [int(x) for x in re.findall(r'\d\d:\d\d (?:START|POOL) (\d+)%', L)]; drops = sum(max(0, a - b) for a, b in zip(pool, pool[1:])); D.phrase('The Gemini pool fell from %d %% to %d %% across the set. S, the sum of drops and an upper bound, is %d points. D, the net, is %d.' % (pool[0], pool[-1], drops, pool[0] - pool[-1])); D.phrase('`score.out` lists all %d pool readings' % len(pool))
    # the record
    R = '## The record'; D.derived(R, ['| `reads.tsv` | %d read rows (sha256/16 %s, as `score.out`\'s inputs line prints) |' % (n, hashlib.sha256(raw(Q, 'reads.tsv')).hexdigest()[:16]), '| `out/read-*.FAIL-*.json` | the failed-attempt records (%d), from which the scorer reads UNSCORED causes |' % len(FAILED)], ['| file | what it is |', '|---|---|']); D.quoted(R, 5, 'what each file is, in words', '84d3379ab519')
    D.phrase('**The set is %d U2 reads short** of the %d drawn' % (len(left), m))
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(H, '../..', N + '.md'), '8566bef86d45', 'ec200e2e525e')

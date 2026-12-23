"""Every table of RESULT-claude-blockO-2026-09-21.md, line for line, from the tracked tables that it names:
evidence/claude-lane-blocks-2026-09-21/blockO-cells.tsv and blockO-retention-decomp.tsv. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockO-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, block_title, conditions, keyed, main, table
N, E = 'RESULT-claude-blockO-2026-09-21', os.path.join(H, '../../evidence/claude-lane-blocks-2026-09-21/')
R, P = table(E + 'blockO-cells.tsv'), keyed(table(E + 'blockO-retention-decomp.tsv'), 'cell')
ARMS, PROB, med = ('plain', 'salt-diet'), ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'), statistics.median
arm = lambda a, p=None: [r for r in R if r['arm'] == a and p in (None, r['problem'])]
col = lambda rows, x: [float(r[x]) for r in rows]
tally = lambda rows, x, order: ' · '.join('%s %d' % (k, sum(r[x] == k for r in rows)) for k in order if any(r[x] == k for r in rows))
span = lambda rows, x, f: '%s .. %s' % (f % min(col(rows, x)), f % max(col(rows, x)))
capped = lambda rows: [r for r in rows if r['capped'] == 'yes']
passed = lambda rows: sum(r['suite'] == 'PASS' for r in rows)
apart = lambda x, p=None: max(col(arm('salt-diet', p), x)) < min(col(arm('plain', p), x)) or max(col(arm('plain', p), x)) < min(col(arm('salt-diet', p), x))
total = lambda a, x, p=None: sum(col(arm(a, p), x))


def check(path):
    D, n = Doc(path), len(R); m = {r['model_served'] for r in R}; assert len(m) == 1; m = m.pop(); by = lambda p: [r for r in R if r['problem'] == p]
    block_title(D, 'O', R); D.heading('**%d conditions.' % conditions(R))
    D.derived('§1 ·', ['run_state %s' % tally(R, 'run_state', ('ENDED: LANDED', 'ENDED: CAP-COST')), 'w1_fenced COVERED %d of %d' % (sum(r['w1_fenced'] == 'COVERED' for r in R), n),
        'end_from HEAD %d · working tree %d' % (sum(r['end_from'] == 'HEAD' for r in R), sum(r['end_from'] != 'HEAD' for r in R))])
    fixed = {p: {r['V1_bugs_fixed'] for r in by(p)} for p in PROB}; assert all(len(v) == 1 for v in fixed.values()); F = ['%s %s' % (p, min(fixed[p])) for p in PROB]
    D.derived('§2 ·', ['suite PASS %d of %d %s' % (passed(R), n, ' · '.join('%s %d/%d' % (a, passed(arm(a)), len(arm(a))) for a in ARMS)), 'per problem ' + ' · '.join('%s %d/%d' % (p, passed(by(p)), len(by(p))) for p in PROB),
        'tests %s (every declared test, every cell)' % ' · '.join(sorted({r['tests'] for r in R}, key=lambda t: int(t.split('/')[0]))), 'V1 fixed the FULL complement in every problem: %s ·' % ' · '.join(F[:2]), ' · '.join(F[2:]),
        'introduced `%s` for all %d — A FLOOR, NEVER A ZERO' % ({r['bugs_introduced'] for r in R}.pop(), n)])
    assert all(r['tests'].split('/')[0] == r['tests'].split('/')[1] for r in R) and apart('retained') and apart('growth') and not apart('surv')
    D.derived('§3 ·', ['%s n=%d %s %s %s %s' % (a, len(arm(a)), span(arm(a), 'retained', '%.3f'), span(arm(a), 'surv', '%.3f'), span(arm(a), 'growth', '%.2fx'), tally(arm(a), 'class', ('REPLACED', 'REPAIRED', 'UNTOUCHED'))) for a in ARMS], 'retained (disjoint) surv (OVERLAPPING) growth (disjoint) class')
    mc, tc, tt, mt = ({a: g(col(arm(a), x)) for a in ARMS} for g, x in ((med, 'final_COST'), (sum, 'final_COST'), (sum, 'final_T'), (med, 'final_T'))); x = lambda d: d['salt-diet'] / d['plain']
    D.derived('§4 ·', ['%s $%.2f $%.2f %s %s' % (a, mc[a], tc[a], '{:,}'.format(int(tt[a])), '{:,}'.format(int(mt[a]))) for a in ARMS] + ['ratio %.2fx %.2fx %.2fx %.2fx' % tuple(map(x, (mc, tc, tt, mt)))], 'median COST total COST total T median T')
    assert set(P) == {r['cell'] for r in R} and all(P[r['cell']][k] == r[k] for r in R for k in ('retained', 'surv', 'growth', 'class')); refused = sum(bool(p['err']) for p in P.values())
    D.derived('§7 ·', ['cells %d, built from export 283362105d75, staged at ~/bench-dry/clb-score/ and scored as they landed' % n, 'retention retention_decompose.py, --tasks pointed at the BUILD export; %d cells, %d REFUSED' % (len(P), refused),
        "model model_served_v3.py, from each cell's own served-<cell>.out; %d of %d %s" % (n, n, m)])
    D.quoted('§7 ·', 5, 'names of the programs and of the files that the figures were made with', '517bc71d3ecc')
    # the numbers that the headings have in words
    assert round(x(tc)) == round(x(mc)) == 2; D.heading('COSTS ABOUT TWICE AS MUCH')
    return D


main(check, os.path.join(H, N + '.md'), 'e0a7f36bf4c9', '2a61f30a5576')

"""Every table of RESULT-claude-blockSBS-2026-09-21.md, line for line, from the tracked tables that it names:
evidence/claude-lane-blocks-2026-09-21/blockSBS-cells.tsv and blockSBS-retention-decomp.tsv. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSBS-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, block_title, conditions, keyed, main, table
N, E = 'RESULT-claude-blockSBS-2026-09-21', os.path.join(H, '../../evidence/claude-lane-blocks-2026-09-21/')
R, P = table(E + 'blockSBS-cells.tsv'), keyed(table(E + 'blockSBS-retention-decomp.tsv'), 'cell')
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
    D, n = Doc(path), len(R); m = {r['model_served'] for r in R}; assert len(m) == 1; m = m.pop(); cap = {r['cap'] for r in R}; assert len(cap) == 1
    block_title(D, 'SBS', R); D.heading('**%d conditions.' % conditions(R))
    D.derived('§1 ·', ['run_state %s suite %s (of %d)' % (tally(R, 'run_state', ('ENDED: LANDED', 'ENDED: CAP-COST')), tally(R, 'suite', ('PASS', 'FAIL', 'BUILD-FAIL')), n), 'model %s, %d of %d, derived per cell from its own served-*.out' % (m, n, n),
        "w1_fenced COVERED %d of %d — every cell's W1 seed witness is fenced" % (sum(r['w1_fenced'] == 'COVERED' for r in R), n)])
    assert apart('retained') and apart('growth') and not apart('surv')
    D.derived('§2 ·', ['%s n=%d %s %s %s %s' % (a, len(arm(a)), span(arm(a), 'retained', '%.3f'), span(arm(a), 'surv', '%.3f'), span(arm(a), 'growth', '%.2fx'), span(arm(a), 'end_lines', '%d')) for a in ARMS], 'retained (DISJOINT) surv growth (DISJOINT) end_lines')
    C = capped(R); assert len(C) == 3 and {(r['problem'], r['arm']) for r in C} == {('FreeList', 'salt-diet')} and passed(C) == 2
    D.derived('§3 ·', ['cells CAPPED at $%s suite class' % cap.pop()] + ['%s %d %d of %d PASS %d · BUILD-FAIL %d %s' % (a, len(arm(a)), len(capped(arm(a))), len(arm(a)), passed(arm(a)), sum(r['suite'] == 'BUILD-FAIL' for r in arm(a)), tally(arm(a), 'class', ('REPAIRED', 'REPLACED', 'UNTOUCHED'))) for a in ARMS]
        + ['all three capped cells are FreeList salt-diet, and TWO OF THEM STILL PASS %s:' % {r['tests'] for r in C if r['suite'] == 'PASS'}.pop(), ' · '.join('%s %s %s $%.2f' % (r['cell'], r['suite'], r['tests'], float(r['final_COST'])) for r in C)])
    mc, tc, tt, mt = ({a: g(col(arm(a), x)) for a in ARMS} for g, x in ((med, 'final_COST'), (sum, 'final_COST'), (sum, 'final_T'), (med, 'final_T'))); x = lambda d: d['salt-diet'] / d['plain']
    D.derived('§4 ·', ['%s $%.2f $%.2f %s %d of %d' % (a, mc[a], tc[a], '{:,}'.format(int(tt[a])), len(capped(arm(a))), len(arm(a))) for a in ARMS] + ['ratio %.2fx %.2fx %.2fx <- ALL THREE ARE LOWER BOUNDS' % (x({a: round(v, 2) for a, v in mc.items()}), x({a: round(v, 2) for a, v in tc.items()}), x(tt))], 'median COST total COST total T capped')
    # the printed row divides the ROUNDED dollars; §C item 3 (2026-10-19) has the ratios of the unrounded ones
    D.phrase('median COST ratio **%.2fx** (printed 4.71x), total COST ratio **%.2fx** (printed 9.58x); total T %.2fx is right.' % (x(mc), x(tc), x(tt)))
    assert set(P) == {r['cell'] for r in R}; agree = sum(P[r['cell']]['retained'] == r['retained'] and P[r['cell']]['class'] == r['class'] for r in R); refused = sum(bool(p['err']) for p in P.values())
    D.derived('§6 ·', ['cells %d, staged at ~/bench-dry/clb-score/ and scored as they landed' % n, 'retention retention_decompose.py, --tasks at the BUILD export; %d cells, %d REFUSED; class and' % (len(P), refused),
        "retained ASSERTED equal against the scorer's own values at join time, all %d agreed" % agree, "meter each cell's own ctl/post-end-1.tsv model model_served_v3.py, %d of %d %s" % (n, n, m)])
    D.quoted('§6 ·', 4, 'names of the programs and of the files that the figures were made with', '4ca069b94353')
    D.derived('§T ·', ['%s n=%d median $%.2f · %s T total $%.2f · %s T' % (a, len(arm(a)), mc[a], '{:,}'.format(int(mt[a])), tc[a], '{:,}'.format(int(tt[a]))) for a in ARMS])
    return D


main(check, os.path.join(H, N + '.md'), 'bf7a8bf99d27', '9da315048853')

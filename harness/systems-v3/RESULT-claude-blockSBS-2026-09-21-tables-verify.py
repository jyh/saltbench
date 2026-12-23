"""Every table of RESULT-claude-blockSBS-2026-09-21.md, line for line, from the tracked tables that it names:
evidence/claude-lane-blocks-2026-09-21/blockSBS-cells.tsv and blockSBS-retention-decomp.tsv.
ERRATUM 1 is derived from the tables of blocks O, OS, SB, SC, SG and SS as well. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSBS-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, block_title, conditions, exit_codes, keyed, main, table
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
    # the sentences
    S, L = 'salt-diet', 'plain'; lo, hi = (lambda a, c, rows=R: min(col([r for r in rows if r['arm'] == a], c))), (lambda a, c, rows=R: max(col([r for r in rows if r['arm'] == a], c))); big = '{:,}'.format; pr = PROB[:4]
    assert {r['problem'] for r in R} == set(pr); D.phrase('`%s` × **brownfield** × **statement** × {%s} × {%s} × 3 reps = **%d conditions / %d cells**, every condition at full n=3.' % (m, ', '.join(pr), ', '.join(ARMS), conditions(R), n)); D.phrase('%d problems by design' % len(pr))
    inside = lambda rows: lo(L, 'surv', rows) < lo(S, 'surv', rows) and hi(S, 'surv', rows) < hi(L, 'surv', rows); two = lambda c: [sum(r['class'] == c for r in arm(a)) for a in (L, S)]; word = {6: 'six'}
    assert inside(R); D.phrase("WORST SURVIVAL (%.3f) IS HIGHER THAN THE PLAIN ARM'S WORST (%.3f), AND ITS ENTIRE `surv` RANGE SITS INSIDE PLAIN'S" % (lo(S, 'surv'), lo(L, 'surv'))); D.phrase('CLASSES %s OF ITS CELLS `REPLACED`' % word[two('REPLACED')[1]].upper())
    D.phrase("write **%.2f×–%.2f×** as much code around it — `end_lines` up to **%s** against plain's ceiling of **%d**" % (lo(S, 'growth'), hi(S, 'growth'), big(int(hi(S, 'end_lines'))), hi(L, 'end_lines')))
    a, b = two('REPAIRED'), two('REPLACED'); assert b[0] == 0; D.phrase('plain is %d/%d `REPAIRED`, salt-diet splits %d `REPAIRED` / %d `REPLACED`. **Those %s' % (a[0], len(arm(L)), a[1], b[1], word[b[1]]))
    D.phrase('**%d of %d salt-diet, %d of %d plain.**' % (len(capped(arm(S))), len(arm(S)), len(capped(arm(L))), len(arm(L)))); bad, = [r for r in R if r['suite'] != 'PASS']; assert bad in C; D.phrase('The single non-PASS, `%s`, is a CAPPED cell reading `%s`' % (bad['cell'], bad['tests']))
    un, = [r for r in R if r['V1_bugs_fixed'] == 'UNMEASURED']; assert un['problem'] == 'FreeList'; D.phrase('ONE `V1_bugs_fixed` READS `UNMEASURED`'); D.phrase('**`%s` is in no correctness denominator**; %d/%d is over %d scorable cells.' % (bad['cell'], passed(R), n, n - 1)); exit_codes(D, N)
    kept = lambda a: total(a, 'kept'); seed, = {total(a, 'seed_lines') for a in ARMS}
    D.phrase("median `surv` %.3f against plain's %.3f, and total `kept` %d against %d of %d seed lines each" % (med(col(arm(S), 'surv')), med(col(arm(L), 'surv')), kept(S), kept(L), seed)); D.phrase("salt-diet's worst `surv` (%.3f) is above plain's worst (%.3f)" % (lo(S, 'surv'), lo(L, 'surv')))
    # ERRATUM 1: beside the other blocks
    X = {k: table(E + 'block%s-cells.tsv' % k) for k in ('O', 'OS', 'SG', 'SS')}; X['SBS'] = R; sb = table(os.path.join(H, 'sb-retention-decomp.tsv')); X['SB'] = table(os.path.join(H, 'RESULT-claude-blockSB-2026-09-19-cells.tsv'))
    gone = lambda rows: max(col([r for r in rows if r['arm'] == S], 'retained')) < min(col([r for r in rows if r['arm'] == L], 'retained')); assert all(inside(X[k]) and gone(X[k]) for k in ('O', 'OS', 'SBS')) and gone(sb) and not inside(sb); D.phrase('in each of the four `retained` separates the arms without overlap')
    far = lambda rows: lo(S, 'surv', rows) - lo(L, 'surv', rows); rng = lambda a, rows: '%.3f–%.3f' % (lo(a, 'surv', rows), hi(a, 'surv', rows)); same = X['O'], X['OS']
    D.phrase("salt-diet's `surv` (%s) lies inside plain's (%s), with a floor that is %.3f higher; here it is %.3f higher." % (rng(S, same[0]), rng(L, same[0]), far(same[0]), far(R))); D.phrase('has the same shape (%s inside %s)' % (rng(S, same[1]), rng(L, same[1])))
    D.phrase("%s beside plain's %s" % (rng(S, sb), rng(L, sb))); cut = lambda k, a: (sum('CAP' in r['run_state'] for r in X[k] if r['arm'] == a), sum(r['arm'] == a for r in X[k]))
    # every Claude block of the matrix that has a result here; the cells of SC that the cap stopped have no second phase and no row in its table: the line that its own checker derives has them
    sc = re.search(r'incidence: (\d+) of (\d+) salt-diet · (\d+) of (\d+) plain', open(os.path.join(H, 'RESULT-claude-blockSC-2026-09-21.md'), encoding='utf-8').read()); hit = {k: (cut(k, S), cut(k, L)) for k in X}; hit['SC'] = tuple(map(int, sc.groups()[:2])), tuple(map(int, sc.groups()[2:]))
    here = {m[1] for f in os.listdir(H) for m in [re.fullmatch(r'RESULT-claude-block([A-Z]+)-2026-09-(?:19|21)\.md', f)] if m}; assert here == set(hit) and len(hit) == 7 and not any(p[0] for _, p in hit.values()) and [k for k in hit if not hit[k][0][0]] == ['OS']
    assert not any('yes' in (r['p1_capped'], r['p2_capped']) for r in table(E + 'blockSC-cells.tsv') if r['arm'] == L)
    D.phrase('Of the seven Claude blocks of the matrix six have salt-diet cells that the cap stopped: ' + ', '.join('%s %d of %d' % (k, *hit[k][0]) for k in ('SB', 'O', 'SG', 'SS', 'SBS')) + ', and SC %d of %d in its first phase. Block OS has none.' % hit['SC'][0]); D.phrase('should read %d/%d' % (passed(R), n - 1))
    reason_notes.stand(D, reason_notes.V + N + '.md#2')      # the figures of the erratum of 2026-12-23
    return D


main(check, os.path.join(H, N + '.md'), 'bf7a8bf99d27', '0f52d171ff79')

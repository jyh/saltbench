"""The tables of RESULT-claude-blockOS-2026-09-21.md, line for line: derived from the tracked tables that it names, or held to its published text
(§1's comparison of the two exports and §5; each run prints those lines' count and the reason). The tables:
evidence/claude-lane-blocks-2026-09-21/blockOS-cells.tsv and blockOS-retention-decomp.tsv, and for the ratios of the other blocks that it quotes
blockSG-, blockSS- and blockSBS-cells.tsv beside them. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockOS-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import os, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, block_title, conditions, keyed, main, table
N, E = 'RESULT-claude-blockOS-2026-09-21', os.path.join(H, '../../evidence/claude-lane-blocks-2026-09-21/')
R, P = table(E + 'blockOS-cells.tsv'), keyed(table(E + 'blockOS-retention-decomp.tsv'), 'cell')
ARMS, med, LATE = ('plain', 'salt-diet'), statistics.median, ('clbtcp02', 'clbtcp03')      # §1 names the two cells that came a day later
arm = lambda a, rows=R: [r for r in rows if r['arm'] == a]
col = lambda rows, x: [float(r[x]) for r in rows]
one = lambda x: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (x, len(s))))({r[x] for r in R})
count = lambda x, v: sum(r[x] == v for r in R)
span = lambda rows, x, f: '%s .. %s' % (f % min(col(rows, x)), f % max(col(rows, x)))
capped = lambda rows: sum(r['capped'] == 'yes' for r in rows)
passed = lambda rows: sum(r['suite'] == 'PASS' for r in rows)
apart = lambda x: max(col(arm('salt-diet'), x)) < min(col(arm('plain'), x)) or max(col(arm('plain'), x)) < min(col(arm('salt-diet'), x))
medians = lambda rows: {a: med(col(arm(a, rows), 'final_COST')) for a in ARMS}
cents = lambda d: {a: round(v, 2) for a, v in d.items()}
x = lambda d: d['salt-diet'] / d['plain']


def check(path):
    D, n, m = Doc(path), len(R), one('model_served'); q = {b: table(E + 'block%s-cells.tsv' % b) for b in ('SG', 'SS', 'SBS')}
    block_title(D, 'OS', R); assert one('cap_unit') == 'COST'
    D.heading('ALL %d CONDITIONS DONE.' % conditions(R)); D.heading('`Crc32 × plain` REACHED n=%d AND' % sum((r['problem'], r['arm']) == ('Crc32', 'plain') for r in R))
    late = {(r['suite'], r['tests']) for r in R if r['cell'] in LATE}; assert len(late) == 1; D.phrase('both **LANDED with `%s`**' % ' '.join(late.pop()))
    D.derived('§1 ·', ['run_state ENDED: LANDED %d · ENDED: CAP-COST %d — nothing capped, truncated or refused' % (count('run_state', 'ENDED: LANDED'), count('run_state', 'ENDED: CAP-COST')),
        'suite PASS %d of %d w1_fenced COVERED %d of %d' % (passed(R), n, count('w1_fenced', 'COVERED'), n), 'model %s, %d of %d, derived per cell from its own served-*.out' % (m, n, n)])
    D.quoted('§1 ·', 5, 'a comparison of the two exports, which are not in this repository', '630dc91bd233')
    mc, tc, tt, mt = medians(R), *({a: g(col(arm(a), c)) for a in ARMS} for g, c in ((sum, 'final_COST'), (sum, 'final_T'), (med, 'final_T'))); big = lambda v: '{:,}'.format(int(v))
    assert capped(R) == 0 and all('%.2f' % x(d) == '%.2f' % x(cents(d)) for d in (mc, tc))      # nothing censored, and rounding the dollars first changes no ratio here
    D.derived('§2 ·', ['%s $%.2f $%.2f %s %d of %d %d of %d PASS' % (a, mc[a], tc[a], big(tt[a]), capped(arm(a)), len(arm(a)), passed(arm(a)), len(arm(a))) for a in ARMS] + ['ratio %.2fx %.2fx %.2fx' % (x(mc), x(tc), x(tt))], 'median COST total COST total T capped suite')
    D.phrase('Blocks SG (%d), SS (%d) and SBS (%d) all had the `$%s` COST cap binding on salt-diet and never on plain' % (*(capped(q[b]) for b in q), one('cap'))); assert not any(capped(arm('plain', q[b])) for b in q)
    # the two sentences under the table were not made again when the late cells came; they stay, and ERRATUM 1 has the right figures
    first = [r for r in R if r['cell'] not in LATE]; old = medians(first); assert len(first) == n - 2 and len(arm('plain', first)) == 10; D.heading('still have the figures of %d cells.' % len(first))
    D.phrase('THE MEDIAN COST RATIO IS %.2f× — AGAINST %.2f× (SG), %.2f× (SS) AND %.2f× (SBS)' % (x(cents(old)), *(x(cents(medians(q[b]))) for b in q))); D.phrase("(plain median $%.2f against SBS's $%.2f)" % (old['plain'], medians(q['SBS'])['plain']))
    D.phrase('they are **%.2f× (SG), %.2f× (SS) and %.2f× (SBS)**' % tuple(x(medians(q[b])) for b in q))
    assert apart('retained') and apart('growth') and not apart('surv'); lo, hi = min(col(arm('plain'), 'retained')), max(col(arm('salt-diet'), 'retained'))
    D.derived('§3 ·', ['%s n=%d %s %s %s %d .. %s' % (a, len(arm(a)), span(arm(a), 'retained', '%.3f'), span(arm(a), 'surv', '%.3f'), span(arm(a), 'growth', '%.2fx'), min(col(arm(a), 'end_lines')), big(max(col(arm(a), 'end_lines')))) for a in ARMS], 'retained surv (OVERLAPPING) growth (DISJOINT) end_lines')
    D.phrase("**`retained` is disjoint by %.3f** (plain's floor %.3f against salt-diet's ceiling %.3f)" % (lo - hi, lo, hi)); D.phrase('next to the %.3f margin' % (lo - hi)); k = lambda a, c: sum(r['class'] == c for r in arm(a))
    D.phrase('salt-diet is %d/%d `REPLACED`; **plain carries one `REPLACED` too** (REPAIRED %d · REPLACED %d)' % (k('salt-diet', 'REPLACED'), len(arm('salt-diet')), k('plain', 'REPAIRED'), k('plain', 'REPLACED')))
    D.quoted('§5 ·', 8, 'the state of 2026-09-21, before the two late cells; ERRATUM 1 has the line for all the cells', '86fc10e11410')
    D.derived('§T ·', ['%s n=%d median $%.2f · %s T total $%.2f · %s T' % (a, len(arm(a)), mc[a], big(mt[a]), tc[a], big(tt[a])) for a in ARMS])
    assert set(P) == {r['cell'] for r in R} and all(P[r['cell']][c] == r[c] for r in R for c in ('surv', 'growth', 'seed_lines', 'end_lines', 'kept', 'end_from')); same = sum(all(P[r['cell']][c] == r[c] for c in ('class', 'retained')) for r in R); refused = sum(bool(p['err']) for p in P.values())
    D.derived('ERRATUM 1', ['§2, the headline the median COST ratio is %.2fx (printed %.2f×: the rounded medians of the cells without the two late ones; unrounded, %.2f×)' % (x(mc), x(cents(old)), x(old)),
        "§2, the next line plain's median COST is $%.2f (printed $%.2f: the median of the %d plain cells without them)" % (mc['plain'], old['plain'], len(arm('plain', first))),
        '§5, the cells %d of %d fired and landed; retention %d cells, %d REFUSED, class and retained equal on all %d; %s on %d of %d' % (count('run_state', 'ENDED: LANDED'), n, len(P), refused, same, m, n, n)])
    D.phrase('What the sentences say holds with %.2fx:' % x(mc)); D.phrase('The census has had %.2fx since its ADDENDUM 18' % x(mc))
    # the numbers that the headings have in words
    D.heading('IN THE FIVE BLOCKS', 'the five of RUNBOOK-claude-lane-remaining-blocks-2026-09-21.md: SG, SS, SBS, SC and this one'); D.heading("the two sentences under §2's table", 'the first two lines of the erratum')
    reason_notes.stand(D, reason_notes.V + N + '.md#2')      # the figures of the erratum of 2026-12-23
    return D


main(check, os.path.join(H, N + '.md'), '66c3af4eb381', '936e27332cd2')

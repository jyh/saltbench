"""The tables of RESULT-claude-blockSS-2026-09-21.md, line for line: derived from the tracked table that it names, or held to its published text
(each run prints those lines' count and the reason). The table:
evidence/claude-lane-blocks-2026-09-21/blockSS-cells.tsv, and blockSG-cells.tsv for the one ratio of block SG that it quotes. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSS-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import os, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, block_title, conditions, main, table, gate_cells
import reason_notes
N, E = 'RESULT-claude-blockSS-2026-09-21', os.path.join(H, '../../evidence/claude-lane-blocks-2026-09-21/')
R, ARMS, med = table(E + 'blockSS-cells.tsv'), ('plain', 'salt-diet'), statistics.median
arm = lambda a: [r for r in R if r['arm'] == a]
col = lambda rows, x: [float(r[x]) for r in rows]
one = lambda x: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (x, len(s))))({r[x] for r in R})
state = lambda rows: ' · '.join('%s %d' % (k, sum(r['run_state'] == k for r in rows)) for k in ('ENDED: LANDED', 'ENDED: CAP-COST'))
suite = lambda rows: 'PASS %d · FAIL %d · BUILD-FAIL %d' % tuple(sum(r['suite'] == k for r in rows) for k in ('PASS', 'FAIL', 'BUILD-FAIL'))
capped = lambda rows: [r for r in rows if r['capped'] == 'yes']
passed = lambda rows: sum(r['suite'] == 'PASS' for r in rows)
of = lambda a: '%d of %d' % (len(capped(arm(a))), len(arm(a)))


def check(path):
    D, n, m = Doc(path), len(R), one('model_served'); bad = [r for r in R if r['suite'] != 'PASS']
    assert len(bad) == 2 and all(r['capped'] == 'yes' and r['arm'] == 'salt-diet' for r in bad) and bad == capped(R)      # §2's headline: every non-PASS is a capped cell
    conds = {(r['problem'], r['arm']) for r in R}; assert all(sum((r['problem'], r['arm']) == c for r in R) == 3 for c in conds)
    block_title(D, 'SS', R); D.heading('**%d conditions.' % conditions(R)); assert one('cap_unit') == 'COST'
    reps = n // len(conds); D.phrase('× %d reps = **%d conditions / %d cells**, every condition at full n=%d.' % (reps, len(conds), n, reps)); D.phrase('which is why this block is %d problems and not 5' % len({p for p, _ in conds}))
    D.derived('§1 ·', ['run_state %s model %s, %d of %d, derived per cell' % (state(R), m, n, n), 'suite %s (of %d; see §2 — BOTH non-PASS cells are CAPPED cells)' % (suite(R), n)])
    D.derived('§2 ·', ['cells CAPPED at $%s suite' % one('cap')] + ['%s %d %s %s' % (a, len(arm(a)), of(a), suite(arm(a))) for a in ARMS] + ['the two non-PASS cells, named — AND BOTH ARE CAPPED CELLS:']
        + ['%s %s %s %s %s %s $%.2f CAPPED' % (r['cell'], r['problem'], r['arm'], r['suite'], r['tests'], r['run_state'], float(r['final_COST'])) for r in bad])
    ran = [r for r in bad if r['tests'] != '0/0']; assert len(ran) == 1; p, s = (passed(arm(a)) for a in ARMS)
    D.phrase('So the apparent correctness gap (%d/%d against %d/%d) **coincides exactly with the censoring**' % (p, len(arm('plain')), s, len(arm('salt-diet')))); D.phrase("**salt-diet's %d/%d is a FLOOR and its costs are LOWER BOUNDS.**" % (s, len(arm('salt-diet'))))
    D.phrase('`%s` did run its suite (%s) and is counted.' % (ran[0]['cell'], ran[0]['tests'].replace('/', ' of '))); D.phrase("the block's %d/%d is over %d scorable cells." % (passed(R), n, n - len(bad) + len(ran)))
    mc, tc, tt, mt = ({a: g(col(arm(a), x)) for a in ARMS} for g, x in ((med, 'final_COST'), (sum, 'final_COST'), (sum, 'final_T'), (med, 'final_T'))); x = lambda d: d['salt-diet'] / d['plain']
    cents = lambda d: {a: round(v, 2) for a, v in d.items()}; big = lambda v: '{:,}'.format(int(v))
    # the printed row divides the ROUNDED dollars; §C (2026-10-19) has the ratio of the unrounded medians
    D.derived('§3 ·', ['%s $%.2f $%.2f %s %s' % (a, mc[a], tc[a], big(tt[a]), of(a)) for a in ARMS] + ['ratio %.2fx %.2fx %.2fx <- ALL THREE ARE LOWER BOUNDS' % (x(cents(mc)), x(cents(tc)), x(tt))], 'median COST total COST total T capped')
    g = table(E + 'blockSG-cells.tsv'); sg = {a: med(col([r for r in g if r['arm'] == a], 'final_COST')) for a in ARMS}
    D.phrase('the median ratio is **%.2f×**; here' % x(cents(sg))); D.phrase('quoted block-SG figure (%.2f×) is likewise **%.2f×** unrounded.' % (x(cents(sg)), x(sg)))
    D.phrase('here under `statement` it is **%.2f×**' % x(cents(mc))); D.phrase('it is **%.2fx** (printed %.2fx). The total COST ratio %.2fx and the T ratio %.2fx are right.' % (x(mc), x(cents(mc)), x(tc), x(tt)))
    D.derived('§5 ·', ['cells %d, staged at ~/bench-dry/clb-score/ and scored as they landed' % n, "meter each cell's own ctl/post-end-1.tsv model model_served_v3.py, %d of %d %s" % (n, n, m)])
    D.quoted('§5 ·', 5, 'names of the programs and of the files that the figures were made with', '7f28ff3204aa')
    D.derived('§T ·', ['%s n=%d median $%.2f · %s T total $%.2f · %s T' % (a, len(arm(a)), mc[a], big(mt[a]), tc[a], big(tt[a])) for a in ARMS])
    reason_notes.stand(D, N); reason_notes.stand(D, reason_notes.V + N + '.md#2')      # the figures of the errata of 2026-12-23
    # the numbers that the headings have in words
    D.heading('that the two blocks do not show', 'this block and block SG'); gate_cells(D, N)
    return D


main(check, os.path.join(H, N + '.md'), 'b38e2733a357', '4dde1ec3b769')

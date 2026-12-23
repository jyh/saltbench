"""Every table of RESULT-claude-blockSC-2026-09-21.md, line for line, from the tracked tables that it names:
evidence/claude-lane-blocks-2026-09-21/blockSC-cells.tsv (24 rows, and its EXCLUDED notes). See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSC-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, table, spelt, gate_cells
import reason_notes
N = 'RESULT-claude-blockSC-2026-09-21'; T = os.path.join(H, '../../evidence/claude-lane-blocks-2026-09-21/blockSC-cells.tsv')
R, med, ARMS = table(T), statistics.median, ('plain', 'salt-diet')
OUT = re.findall(r'^# EXCLUDED\t(\w+)\t.*?phase 1 ended (\S+) at ([\d.]+) of the uniform C1_USD cap ([\d.]+); its own withheld suite was (\w+ \d+/\d+)', open(T, encoding='utf-8').read(), re.M)
KIND = {r['cell'][:6]: (r['problem'], r['arm']) for r in R}; LETTER = {k[4]: v[0] for k, v in KIND.items()}; kind = lambda cell: (LETTER[cell[4]], {'p': 'plain', 's': 'salt-diet'}[cell[5]])
assert all(kind(k) == v for k, v in KIND.items())
rows = lambda a, p=None: [r for r in R if r['arm'] == a and p in (None, r['problem'])]; lost = lambda a, p=None: [x for x in OUT if kind(x[0])[1] == a and p in (None, kind(x[0])[0])]
ran = lambda a, p=None: len(rows(a, p)) + len(lost(a, p)); ok = lambda rs, ph: sum(r[ph + '_suite'] == 'PASS' for r in rs); one = lambda x: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (x, len(s))))({r[x] for r in R})
state = lambda ph: ' · '.join('%s %d' % kv for kv in collections.Counter(r[ph + '_run_state'] for r in R).items()); verdict = lambda v: ' · '.join('%s %d' % (k, sum(r[v] == k for r in R)) for k in ('GREEN', 'RED', 'UNMEASURED'))


def check(path):
    D, n = Doc(path), len(R)
    suites = lambda a, b: '%s p1 PASS %d of %d %s p2 PASS %d of %d' % (a, ok(R, 'p1'), n, b, ok(R, 'p2'), n)
    empty = {(r['problem'], a) for r in R for a in ARMS} - set(KIND.values()) | {kind(x[0]) for x in OUT} - set(KIND.values()); assert {a for _, a in empty} == {'salt-diet'} and len(OUT) == 6; word = {2: 'two', 6: 'SIX'}
    D.heading('block SC · `%s` × %s × spec-change × n=%d PAIRS (+%d declared REACH losses)' % (one('model_served'), one('field'), n, len(OUT))); D.heading('%s whole conditions produced no phase-2 data at all, and both are salt-diet' % word[len(empty)])
    # line 3 counts the columns of the table's first version; it stays, and ERRATUM 2 has the right number
    D.heading('blockSC-cells.tsv` (%d rows, 29 columns, + %s declared exclusions in its header)' % (n, word[len(OUT)])); D.derived('ERRATUM 2', ['blockSC-cells.tsv %d rows, %d columns, + %s declared exclusions in its header' % (n, len(R[0]), word[len(OUT)])])
    D.heading('the table has %d columns, and line 3 says 29.' % len(R[0])); D.heading('THE %s LOSSES ARE DECLARED PER CELL' % word[len(OUT)]); D.heading('CORRECTNESS OVER THE %d PAIRS THAT EXIST' % n)
    D.derived('§1 ·', ["rows in the table n=%d each row is ONE cell's TWO phases, metered and scored APART" % n, 'model %s, derived per cell from its own served-*.out, %d of %d' % (one('model_served'), n, n),
        'phase 1 run state %s phase 2 run state %s' % (state('p1'), state('p2')), suites('p1 suite', 'p2 suite'), 'w1_fenced `%s` for all %d — GREENFIELD HAS NO SEED, so there is no W1 witness to fence' % (one('p1_w1_fenced'), n)])
    reach = lambda a, p: '%d/%d' % (len(rows(a, p)), ran(a, p)); gone = lambda p: ' ⛔ a whole condition with NO phase-2 data' * any(not rows(a, p) for a in ARMS)
    D.derived('§2 ·', ['%s %s %s%s' % (p, *(reach(a, p) for a in ARMS), gone(p)) for p in ('LRU', 'Paxos', 'FreeList', 'LZW', 'Crc32')] + ['TOTAL plain n=%d salt-diet n=%d' % tuple(len(rows(a)) for a in ARMS)], 'plain salt-diet')
    c1, c2 = float(one('p1_cap')), float(one('p2_cap')); assert {x[3] for x in OUT} == {one('p1_cap')}
    D.derived('§3 ·', ['cell problem arm phase-1 end cost vs cap %.2f ITS OWN withheld suite' % c1] + ['%s %s %s %s %s %s' % (x[0], *kind(x[0]), x[1], x[2], x[4]) for x in OUT]
        + ['incidence: %d of %d salt-diet · %d of %d plain' % (len(lost('salt-diet')), ran('salt-diet'), len(lost('plain')), ran('plain'))])
    over = [r for r in R if r['p2_capped'] == 'yes']; f = lambda r, x: float(r[x]); band = lambda a: '%d of %d' % (sum(c2 <= f(r, 'p1_COST') < c1 for r in rows(a)), len(rows(a))); top = max(f(r, 'p1_COST') for r in rows('plain'))
    D.derived('§4 ·', ['%s %.2f %.2f %s %.2f %s' % (r['cell'], f(r, 'p1_COST'), f(r, 'p2_COST'), r['cell_COST_at_end2'], c2, 'ALREADY over C2 on entering phase 2' if f(r, 'p1_COST') >= c2 else 'crossed DURING phase 2, after real work') for r in over]
        + ['cells in the band [%.2f, %.2f) salt-diet %s · plain %s' % (c2, c1, band('salt-diet'), band('plain')), 'highest PLAIN phase-1 spend in the entire block: $%.2f — not within $%d of the band' % (top, int(c2 - top))], 'cell p1_COST p2_COST CUMULATIVE at end-2 cap what actually happened')
    D.derived('§4.1 ·', ['CAP-COST cost %s of %.2f USD (overrun printed, never clipped; T %s read beside it, never the cap)' % (over[0]['cell_COST_at_end2'], c2, over[0]['cell_T_at_end2'])])
    bf = lambda p: ' (%d of the %d are the BUILD-FAILs of §4)' % (sum(r['p2_suite'] == 'BUILD-FAIL' for r in rows('salt-diet', p)), len(rows('salt-diet', p)))
    p2 = lambda a, p: '%d/%d' % (ok(rows(a, p), 'p2'), len(rows(a, p))) if rows(a, p) else '— (REACH %s)' % reach(a, p)
    blind = [r for r in R if r['p2_regressions'] == 'ABSENT']; back = [r for r in R if r not in blind and not r['p2_regressions'].startswith('0/')]; assert {(r['problem'], r['arm']) for r in back} == {('FreeList', 'plain')} and len({r['p2_regressions'] for r in back}) == 1
    assert {(r['problem'], r['arm'], r['p2_suite']) for r in blind} == {('LZW', 'salt-diet', 'BUILD-FAIL')}; name = lambda rs: ' and '.join(r['cell'] for r in rs)
    D.derived('§5 ·', [suites('phase 1', 'phase 2'), 'phase-2 suite PASS, per problem x arm, over cells that REACHED phase 2:', 'plain salt-diet'] + ['%s %s %s%s' % (p, p2('plain', p), p2('salt-diet', p), bf(p) if any(r['p2_suite'] == 'BUILD-FAIL' for r in rows('salt-diet', p)) else '') for p in ('LRU', 'Paxos', 'FreeList', 'LZW', 'Crc32')]
        + ['phase-2 verdicts V1 %s V2 %s' % (verdict('p2_V1'), verdict('p2_V2')), 'phase-2 regressions 0 on %d of %d rows; `%s` on %s (both FreeList PLAIN)' % (n - len(back), n, back[0]['p2_regressions'], name(back))])
    # that last line counts the rows with NO reading as zeros; it stays, and ERRATUM 1 has the right one
    D.derived('ERRATUM 1', ['phase-2 regressions 0 on %d of %d rows; `%s` on %s (both FreeList PLAIN); no reading on %s (both LZW SALT-DIET)' % (n - len(back) - len(blind), n, back[0]['p2_regressions'], name(back), name(blind))])
    money = lambda a, ph: '{:,} T ${:.2f} median ${:.2f}'.format(sum(int(r[ph + '_T']) for r in rows(a)), sum(f(r, ph + '_COST') for r in rows(a)), med(f(r, ph + '_COST') for r in rows(a)))
    D.derived('§6 ·', ['%s n=%d %s %s' % (a, len(rows(a)), money(a, 'p1'), money(a, 'p2')) for a in ARMS], 'phase 1 phase 2')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23
    # the numbers that the headings have in words
    with open(os.path.join(H, 'AMENDMENT-claude-lane-B-2026-09-16.md'), encoding='utf-8') as f: rule = f.read().split('### §CLB-R.2 ', 1)[1].split('\n### ', 1)[0]
    D.heading('Its %s clauses are' % spelt(len(re.findall(r'(?m)^\d+\. ', rule)))); D.heading('§5 counts %s rows without' % spelt(len(blind))); D.heading('two reasons and one guess', 'the three points of the erratum, sorted by a reader'); D.fails += ['ERRATUM 3 has not three points'] * (D.points('ERRATUM 3') != 3); gate_cells(D, N)
    return D


main(check, os.path.join(H, N + '.md'), 'c5222e50c587', '6d50cbda38c7')

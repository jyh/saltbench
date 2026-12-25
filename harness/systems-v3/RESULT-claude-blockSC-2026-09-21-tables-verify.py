"""Every table of RESULT-claude-blockSC-2026-09-21.md, line for line, from the tracked tables that it names:
evidence/claude-lane-blocks-2026-09-21/blockSC-cells.tsv (24 rows, and its EXCLUDED notes); the figures of NOTE 1 come from the meter's table by way of reason_notes.py. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSC-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, statistics, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, table, spelt, gate_cells, exit_codes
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
    reason_notes.stand(D, N); reason_notes.stand(D, reason_notes.V + N + '.md#2')      # the figures of ERRATUM 3 and of NOTE 1
    # the numbers that the headings have in words
    with open(os.path.join(H, 'AMENDMENT-claude-lane-B-2026-09-16.md'), encoding='utf-8') as law: rule = law.read().split('### §CLB-R.2 ', 1)[1].split('\n### ', 1)[0]
    D.heading('Its %s clauses are' % spelt(len(re.findall(r'(?m)^\d+\. ', rule)))); D.heading('§5 counts %s rows without' % spelt(len(blind))); D.heading('two reasons and one guess', 'the three points of the erratum, sorted by a reader'); D.fails += ['ERRATUM 3 has not three points'] * (D.points('ERRATUM 3') != 3); gate_cells(D, N); exit_codes(D, N); D.heading('leave out the %s cells that the cap stopped in phase 1' % spelt(len(OUT)))
    # the sentences
    S, L, say = 'salt-diet', 'plain', D.phrase; fired = n + len(OUT); probs = {r['problem'] for r in R}; whole = [p for p in ('LRU', 'LZW', 'Crc32') if len(rows(S, p)) == ran(S, p)]; none = [p for p in ('Paxos', 'FreeList') if not rows(S, p)]; assert set(whole + none) == probs and all(ran(a, p) == 3 for a in ARMS for p in probs)
    say('× {plain, salt-diet} × 3 reps = **%d cells.**' % fired); say('× **%s** × **spec-change** × %d problems ×' % (one('field'), len(probs))); say('⛔ **%d PAIRS OUT OF %d CELLS. THE MISSING %s ARE' % (n, fired, spelt(len(OUT)).upper()))
    say('"salt-diet REACHED %d OF %d" AND' % (len(rows(S)), ran(S))); say('THE ENTIRE LOSS IS %s PROBLEMS.' % spelt(len(none)).upper()); say('%s, %s and %s salt-diet reached 3/3 — **%d of the %d salt-diet pairs that exist come from three problems' % (*whole, sum(len(rows(S, p)) for p in whole), len(rows(S))))
    say('**`%s salt-diet` and `%s salt-diet` ARE REPORTED AT REACH 0 OF %d AND' % (*none, ran(S, none[0])))
    say('**`cap_unit` is `%s`. `C1_USD = %.2f` for every phase-1 cell in this block — ONE distinct value' % (one('p1_cap_unit'), c1)); say('The final figure is **%d of %d**.' % (sum(x[4].startswith('PASS') for x in OUT), len(OUT))); assert not lost(L) and {kind(x[0])[1] for x in OUT} == {S}
    z = rows(S, 'LZW'); assert over == z and {r['p2_capped'] for r in R} == {'yes', 'no'}; say('**`C2_USD = %.2f`, one distinct value across the block. `capped %d` in the table refers to %s `LZW salt-diet` cells and to nothing else.**' % (c2, len(over), spelt(len(z))))
    idle = [r for r in over if f(r, 'p1_COST') >= c2]; last, = [r for r in over if r not in idle]; cents = lambda r: round(100 * f(r, 'p2_COST')); assert [r['p2_suite'] + ' ' + r['p2_tests'] for r in idle] == ['BUILD-FAIL 0/0'] * 2 and idle == blind
    say('`%s` WAS CUT AFTER SPENDING %d CENTS IN PHASE 2, AND `%s` AFTER %d CENTS.' % (idle[0]['cell'], cents(idle[0]), idle[1]['cell'], cents(idle[1]))); say('Their `BUILD-FAIL 0/0` is not a phase-2 outcome'); say('`C2_USD` (%.2f) IS **LOWER** THAN `C1_USD` (%.2f), SO' % (c2, c1)); assert c2 < c1
    about, = {int(float(x[2])) for x in OUT}; say('The %s REACH losses of §3 each spent ≈ $%d at phase 1.' % (spelt(len(OUT)), about)); say('exactly as `%s` and `%s` were' % tuple(r['cell'] for r in idle))
    end = float(last['cell_COST_at_end2']); say('**`%s` IS THE ONE THAT WAS GENUINELY CUT MID-WORK**, its CUMULATIVE cell cost crossing at `%s` against `%.2f` — **%.1f cents over** — and it still returned `%s %s`.' % (last['cell'], last['cell_COST_at_end2'], c2, 100 * (end - c2), last['p2_suite'], last['p2_tests']))
    say("**`%s` is the CELL's cumulative cost. `%.2f` is the PHASE's cap." % (over[0]['cell_COST_at_end2'], c2)); say('PRINTED THOSE THREE CUMULATIVE FIGURES — %s, %s AND %s — IN' % tuple(r['cell_COST_at_end2'] for r in over))
    told = subprocess.run([sys.executable, os.path.join(H, N + '-verify.py')], capture_output=True, text=True, encoding='utf-8'); got = re.search(r'%d PAIR\(s\), (\d+) figure\(s\) re-derived' % n, told.stdout); assert told.returncode == 0 and got, told.stderr[-300:]; say('It asserts the %s figures it derives **from the table**' % got[1])
    red = [r for r in R if r['p2_V1'] == 'RED']; v2, = [r for r in R if r['p2_V2'] == 'RED']; assert red == back; say('they are what carries `V1 RED` ×%d. `%s` is the single `V2 RED` (`%s` clause tests, %s %s).' % (len(red), v2['cell'], v2['p2_clause_tests'], v2['problem'], v2['arm']))
    fl = rows(L, 'FreeList'); assert not any(r[ph + '_capped'] == 'yes' for r in fl for ph in ('p1', 'p2')); say('FreeList plain is `p1 PASS %d/%d` and `p2 PASS %d/%d` *without any cap being involved*' % (ok(fl, 'p1'), len(fl), ok(fl, 'p2'), len(fl))); say("FreeList's REACH %s as" % reach(S, 'FreeList')); assert ok(fl, 'p1') == ok(fl, 'p2'); say('also fails it %d times in %d.' % (len(fl) - ok(fl, 'p2'), len(fl)))
    part = [r for r in R if r['end2_scope'] == 'phase-2-only']; scope = collections.Counter(r['end2_scope'] for r in R); T2 = lambda r, x: int(r[x]); say('**%d of these %d rows (%s) carry a non-cumulative one**' % (len(part), n, ', '.join('`%s`' % r['cell'] for r in part))); say('**`cumulative %d · phase-2-only %d`**' % (scope['cumulative'], scope['phase-2-only'])); assert sum(scope.values()) == n
    assert all((r in part) == (abs(T2(r, 'cell_T_at_end2') - T2(r, 'p2_T')) < abs(T2(r, 'cell_T_at_end2') - T2(r, 'p1_T') - T2(r, 'p2_T'))) for r in R); hit, = [r for r in R if T2(r, 'cell_T_at_end2') < T2(r, 'p1_T')]; miss, = [r for r in part if r is not hit]; assert T2(miss, 'p2_T') > T2(miss, 'p1_T')
    say('it catches `%s` and **misses `%s`**, whose phase-2 pool simply holds the larger share.' % (hit['cell'], miss['cell'])); assert min(float(x[2]) for x in OUT) > max(c1, *(max(f(r, 'cell_COST_at_end2'), f(r, 'p1_COST') + f(r, 'p2_COST')) for r in R))
    say('the plain column is %d cells and the salt-diet column is %d, and the %d missing salt-diet cells are **the %s most expensive cells in the block** — each one spent past $%.2f.' % (len(rows(L)), len(rows(S)), len(OUT), spelt(len(OUT)), c1))
    say('It reports **%d pairs**, names **%d REACH losses** with' % (n, len(OUT))); say('names **%d phase-2 cap hits** with' % len(over)); both = [p for p in whole if not any(r['p2_capped'] == 'yes' for a in ARMS for r in rows(a, p))]; vs = lambda p: '%s %s vs %s' % (p, p2(S, p), p2(L, p)); assert [p2(S, p) for p in both] == [p2(L, p) for p in both]
    say('on the %s problems where both arms reached phase 2 and neither was cut, they are level (%s)' % (spelt(len(both)), ', '.join(map(vs, both)))); say('(LZW %s vs %s, and %s of those %s did no phase-2 work at all)' % (p2(L, 'LZW'), p2(S, 'LZW'), spelt(len(idle)), spelt(len(z))))
    # ERRATUM 2: the version of the table that line 3 was written for had no `end2_scope`
    assert list(R[0])[-1] == 'end2_scope' and len(R[0]) - 1 == 29
    return D


main(check, os.path.join(H, N + '.md'), 'c5222e50c587', '5b352c286c64')

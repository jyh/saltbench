"""Every table of RESULT-matrix-opus-1-2026-09-08.md, line for line, from the tracked prices of the cells (matrix1_prices.py says which files, and
holds them against each other). The scoreboard is the state before the top-up: the matrix root and the three smoke cells.
See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-matrix-opus-1-2026-09-08-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, spelt, gate_cells
import reason_notes
from matrix1_prices import CELL, FLOOR, SIGMA, TASKS, key, med, of, prices, reading, sources, tail
N, LAST = 'RESULT-matrix-opus-1-2026-09-08', 'd6b53ee4'      # the cell that decided the sign test; the file was begun before it landed
PRICE = prices()[0]
arms = lambda C, t: (C[t, 'plain', 'none'], C[t, 'salt-diet', 'none']); up = lambda P: sum(v > 1 for v in P.values())


def check(path):
    D = Doc(path); D.fails += sources(); M, S = of('matrix-root'), of('smoke-SS12'); C, P, gold, sd = reading([r for r in CELL if r['root'] != 'top-up'], PRICE); A, B = (reading([r for r in CELL if r['root'] != x], PRICE)[1] for x in ('', 'smoke-SS12'))
    cost = lambda k: ' '.join('$%.2f' % c for c in C[k]); p5 = 'p = %.4f' % tail(up(P), 5); same = [t for t in TASKS if '%.4f' % A[t] == '%.4f' % B[t]]
    D.derived('THE SCOREBOARD', ['%s $%.2f $%.2f %.4fx' % (t, *map(med, arms(C, t)), P[t]) for t in ('Crc32', 'FreeList', 'LZW', 'Paxos', 'LRU')] + ['GOLD PAIR (LZW only) plain+stmt %s diet+stmt %s' % (cost(('LZW', 'plain', 'statement')), cost(('LZW', 'salt-diet', 'statement'))), 'premium %.4fx · k=1 · p=%.4f · NO VERDICT' % (gold, tail(1, 1))], 'problem plain median diet median premium')
    D.heading('`%s` landed at $%.2f; LRU\'s median is $%.2f and its premium %.4fx.' % (LAST, PRICE[LAST][0], med(C['LRU', 'salt-diet', 'none']), P['LRU'])); D.phrase('**%d of 5 problems show a cost premium for the salt-diet arm, %s.**' % (up(P), p5))
    low = [t for t in TASKS if P[t] < FLOOR]; D.phrase('(G2): Crc32 %.4f and LZW %.4f fall below the registered %.4f× floor' % (P['Crc32'], P['LZW'], FLOOR)); assert low == ['Crc32', 'LRU', 'LZW'] and [t for t in TASKS if A[t] < FLOOR] == [t for t in TASKS if B[t] < FLOOR] == low
    D.phrase('Three of the five premiums fall below the design\'s own resolvable floor of %.4f× under both readings.' % FLOOR); free = C['FreeList', 'plain', 'none']; inside = [PRICE[r['cell']][0] for r in M if key(r) == ('FreeList', 'plain', 'none')]
    assert (min(free), max(free)) == (min(inside), max(inside)); D.phrase('$%.2f–$%.2f within a single arm (FreeList plain), a %.2f× spread' % (min(free), max(free), max(free) / min(free)))
    D.derived('AS SCORED FROM THE ARCHIVE', [' · '.join('%s %.4fx' % (t, P[t]) for t in ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos')), '%d of 5 problems show a premium > 1 %s SIGNIFICANT' % (up(P), p5)]); D.heading('(`score_matrix1.py`, %d cells, census hand-counted)' % len(M))
    D.phrase('**It came in at %.4f.**' % P['LRU']); D.phrase('pooled sd finished at **%.4f** against the registered **%s**' % (sd, SIGMA)); D.phrase('Crc32 (%.4f) and LZW (%.4f) fall below the registered %.4fx floor.' % (P['Crc32'], P['LZW'], FLOOR))
    # two lines of "WHAT IS TRUE UNDER EITHER HEADLINE" are the state before the last cell; they stay, and ERRATUM 1 has the final one
    priced = [r for r in M if r['cell'] in PRICE]; void = [r for r in M if r['cell'] not in PRICE]; before = collections.defaultdict(list)
    for r in M + S:
        if r['cell'] in PRICE and r['cell'] != LAST: before[key(r)].append(r)
    old = reading([r for k, v in before.items() if len(v) > 2 for r in v], PRICE, 11)[3]; D.phrase('* **CENSUS:** %d cells · %d priced · %d VOID · 0 unharvested' % (len(M) - 1, len(priced) - 1, len(void))); D.phrase('pooled sd finished at %.4f. The gate' % old)
    D.derived('ERRATUM 1', ['the census %d cells · %d priced · %d VOID (printed %d · %d · %d)' % (len(M), len(priced), len(void), len(M) - 1, len(priced) - 1, len(void)), 'the pooled sd %.4f (printed %.4f)' % (sd, old)]); D.heading('ERRATUM 1 (2026-12-22, bench): two lines are the state before the last cell')
    D.quoted('LIMITATION FOUND AFTER', 2, 'how many cells ran at a time: the launch receipts of the run box', '1a860d7dc320'); D.heading('CORRECTNESS: **N = 0.**', 'a search of the cells\' own folders, which are not in this repository')
    kind = collections.Counter(r['kind'] for r in M); D.phrase('One cell (`f33c7e65`, $%.2f) was recovered' % PRICE['f33c7e65'][0]); assert {r['cell'] for r in void} == {r['cell'] for r in M if r['kind'] == 'FAILED-BOOTS'}
    D.derived('THE ANSWER, AND THE PATH', ['cells with a ctl/ in ~/cells-matrix1 .................. %d' % len(M), 'PRICED (numeric at_end_COST in ctl/post-end-N.tsv) .... %d' % len(priced)]); D.quoted('THE ANSWER, AND THE PATH', 2, 'a search of the cells\' own folders, which are not in this repository', '556ea8c6e6a7')
    D.derived('DOES **NOT** IMPLY', ['kind (field 1 of ctl/post-end-N.tsv), all %d:' % len(M), '%d LANDED' % kind['LANDED'], '%d CAP-COST ⇐ PRICED AND NOT LANDED' % kind['CAP-COST'], '%d FAILED-BOOTS ⇐ not priced' % kind['FAILED-BOOTS'], '⇒ %d priced = %d LANDED + %d CAP-COST' % (len(priced), kind['LANDED'], kind['CAP-COST'])])
    inroot = collections.Counter(r['task'] for r in M if key(r)[1:] == ('plain', 'none') and r['kind'] == 'LANDED'); assert {r['task'] for r in S} == {t for t in TASKS if inroot[t] < 3}; full = 5 - len(S)
    assert {(r['arm'], r['kind']) for r in S} == {('plain', 'LANDED')}; smoke = sorted(S, key=lambda r: r['task']); assert len({r['task'] for r in S}) == len(S) == 3
    D.derived('RESTS ON CELLS FROM ANOTHER ROOT', ['SMOKE = { %s } ← root `~/cells`, NOT ~/cells-matrix1' % ' , '.join(r['cell'] for r in smoke), 'measured: all three are arm=plain, kind=LANDED, one each for %s' % ' · '.join(r['task'] for r in smoke), 'plain-arm LANDED cells IN THE MATRIX ROOT: ' + ' · '.join('%s %d' % (t, inroot[t]) for t in ('FreeList', 'LRU', 'Paxos')), '⇒ those three problems reach n=3 ONLY by counting one §12 smoke cell each']); D.heading("THE HEADLINE'S n=%d ON THREE PROBLEMS" % min(map(len, C.values())))
    D.phrase('leave the sign test entirely: %d of %d, p = %.2f.' % (full, full, tail(full, full)))
    D.derived('DISCHARGED 2026-09-09', ['READING %s matrix root + top-up %s %d cells %d of 5 p = %.4f' % (n, s, k, up(X), tail(up(X), 5)) for n, s, k, X in (('A', '+ the SS12 smoke cells', len(CELL), A), ('B', 'ONLY', len(CELL) - len(S), B))]
        + (['⇒ IDENTICAL SIGN VERDICT WITHOUT THE BORROWED CELLS.'] if up(A) == up(B) else []))
    D.derived('DISCHARGED 2026-09-09', ['%s %.4f -> %.4f %s' % (t, A[t], B[t], s) for t, s in (('LRU', 'the CHEAPEST plain cell leaves; the plain median RISES'), ('Paxos', 'same direction, same cause'), ('FreeList', 'a mid-range cell leaves; the median falls'))])
    assert same == ['Crc32', 'LZW']; D.phrase("**B's LRU premium, %.4fx, is the closest to 1.0" % B['LRU']); D.phrase('**N = 0 stands at %d priced cells instead of %d.**' % (len(priced) + len(of('top-up')), len(priced)))
    row = lambda n, X, why: '%s %s %s' % (n, ' '.join('%.4f' % X[t] for t in ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos')), why); D.derived('THE SCOREBOARD', [row('HERE', P, 'pre-top-up'), row('READING A', A, 'matrix + top-up + the SS12 smoke cells'), row('READING B', B, 'matrix + top-up ONLY, every cell one run')], 'Crc32 FreeList LRU LZW Paxos')
    # the line about correctness: a pass is a cell that landed and passes the withheld suite, on the bare arms
    ahead = []
    for cells in (CELL, [r for r in CELL if r['root'] != 'smoke-SS12']):
        good = collections.Counter(key(r)[:2] for r in cells if r['extras'] == 'none' and r['kind'] == 'LANDED' and r['class'] == 'PASS'); d = [good[t, 'plain'] - good[t, 'salt-diet'] for t in TASKS]; assert min(d) >= 0; ahead.append(sum(x > 0 for x in d))
    end = collections.Counter((r['kind'], r['class'] == 'PASS') for r in CELL); landed = end['LANDED', True] + end['LANDED', False]; kinds = collections.Counter(r['kind'] for r in CELL); bare = lambda t, a: [r['class'] == 'PASS' for r in CELL if key(r) == (t, a, 'none') and r['kind'] == 'LANDED']
    ties = [t for t in TASKS if all(map(all, (bare(t, 'plain'), bare(t, 'salt-diet'))))]; gold_ = [r for r in CELL if r['extras'] == 'statement']; assert len(ties) == 4 and len(gold_) == 6 and {(r['class'], r['tests']) for r in gold_} == {('PASS', '8/8')} and {r['arm'] for r in gold_} == {'plain', 'salt-diet'}; word = {2: 'two', 3: 'three'}
    D.derived('CORRECTNESS: **N = 0.**', ['PASS %d · FAIL %d · CAP-COST %d · FAILED-BOOT %d of %d LANDED cells, %d pass' % (end['LANDED', True], end['LANDED', False], kinds['CAP-COST'], kinds['FAILED-BOOTS'], landed, end['LANDED', True]),
        'four of five problems TIE at 100%% on both bare arms ⇒ the instrument did not separate them [2026-12-22: these are pass RATES. The registered COUNT is not equal on %s problems (reading A) or %s (B): see the addendum of the reading named below]' % tuple(word[a] for a in ahead), 'all six +stmt cells PASS 8/8, both arms'])
    D.heading('`plain` is ahead of `salt-diet` on %s of five problems under reading A and on %s under reading B, and `salt-diet` on none (one-sided p = %s and %s)' % (*(word[a] for a in ahead), *('%g' % tail(a, a) for a in ahead)))
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23
    # the numbers that the headings have in words
    D.heading('CONTAINS TWO HEADLINES', 'the one that was struck and the one that was kept'); D.heading('%s OF THE PRICED CELLS WERE CAPPED' % spelt(kind['CAP-COST']).upper()); D.heading('%s problems are below the floor' % spelt(len(low))); D.heading('not two', 'what the text above says, twice: Crc32 and LZW'); D.heading('and %s remarks' % spelt(D.points('and two remarks') - 1)); gate_cells(D, N)
    return D


main(check, os.path.join(H, N + '.md'), '552a0a20f9de', 'b18727fb9967')

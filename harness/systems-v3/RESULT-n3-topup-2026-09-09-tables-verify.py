"""Every table of RESULT-n3-topup-2026-09-09.md, line for line, from tracked tables: claude-cost-raw.tsv (price and tokens of each cell),
RESULT-posthoc-correctness-verdicts-2026-09-09.tsv (its problem, arm, extras and root) and RECEIPT-ol-lower-bound-cells-2026-09-16.txt.
The three smoke cells have no row in the first of them. Two of their prices stand in the receipt; the third ($6.68) and the three token counts are read
from this file's own capture, which has to have the sha256 that the file gives for it.
See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-n3-topup-2026-09-09-tables-verify.py [RESULT.md] [--selftest]"""
import collections, hashlib, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main
from matrix1_prices import CELL, FLOOR, LOW, POWER, RAW, SIGMA, TASKS, key, med, of, prices, reading, tail
N = 'RESULT-n3-topup-2026-09-09'

def printed(title, cells, price):
    C, P, gold, sd = reading(cells, price); up = sum(v > 1 for v in P.values()); low, high = (', '.join(t for t in TASKS if (P[t] < FLOOR) == b) for b in (True, False)); n = {k: sum(r['root'] == k for r in cells) for k in ('matrix-root', 'top-up', 'smoke-SS12')}
    void = 'COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)'
    return ['=' * 78, title, 'declared set: %d cells (%d matrix root + %d top-up AMENDMENT 26 + %d smoke SS12)' % (len(cells), *n.values()), 'MATRIX #1 — read from the ARCHIVE, keyed on (task, arm, card_extras)', 'REFUSED (never defaulted):'] + ['%s %s' % (r['cell'], void) for r in cells if r['cell'] not in price] \
        + ['task arm extras n cells'] + ['%s %s %s %d %s' % (*k, len(C[k]), ' '.join('$%.2f' % c for c in C[k])) for k in sorted(C)] + ["(run's OWN pooled sd(ln cost) = %.4f -- REPORTED ONLY, it gates nothing;" % sd, 'substituting it would refit the registered gate to the data it judges)', 'G3 PROVENANCE REGISTERED sd(ln cost)=%.4f n=3 k=%.4f resolvable floor=%.4fx' % (SIGMA, POWER, FLOOR), 'PRIMARY READING — THE CROSS-PROBLEM SIGN TEST (registered before cell 1)'] \
        + ['%s premium %.4fx %s' % (t, P[t], 'above 1' if P[t] > 1 else 'BELOW 1') for t in TASKS] + ['%d of %d problems show a premium > 1 p = %.4f -> %s' % (up, len(P), tail(up, len(P)), 'SIGNIFICANT' if tail(up, len(P)) <= .05 else 'NOT a result'), 'G2 FLOOR %.4fx at n=3 -- PER PROBLEM (SS14: the floor is per-problem and n is not uniform)' % FLOOR,
           'BELOW (magnitude UNRESOLVED) : %s' % low, 'CLEARS (magnitude resolvable) : %s' % high, '=> THE REGISTERED HEADLINE IS THE SIGN ACROSS PROBLEMS, NOT A RATIO.', 'This is a REPORTING RULE. It is NOT a claim that every magnitude', 'fell below: %d of %d premium(s) DO clear the floor, and any prose' % (len(high.split(', ')), len(P)), 'saying otherwise contradicts this table.', 'THE GOLD PAIR — (d) plain+statement vs (e) diet+statement', 'LZW %.4fx' % gold, '1 of 1 p = %.4f -> NO VERDICT at this k' % tail(1, 1), '** k=1: the statement arm exists on 1 problem(s). Four cards lack a `## Statement`',
           'section (SS16), so this pair CANNOT reach .05 and is reported without a verdict. **']


def check(path):
    D = Doc(path); price, name = prices(D.text); low = {c: float(p) for _, _, p, c in LOW}
    if not set(name.values()) <= set(price): D.fails.append('§A3 has no row of four for a problem with a smoke cell'); return D
    borrowed = {t: price[name[t]][0] for t in name}
    for c in set(low) & set(name.values()):
        if low[c] != price[c][0]: D.fails.append('%s has the price %s in the receipt, not %s' % (c, low[c], price[c][0]))
    assert len(set(low) & set(name.values())) == 2
    A, B = CELL, [r for r in CELL if r['root'] != 'smoke-SS12']; (CA, PA, _, _), (CB, PB, _, _) = reading(A, price), reading(B, price); old = [r for r in CELL if r['root'] != 'top-up']; PO = reading(old, price)[1]
    capture = max(re.findall(r'^```\n(.*?)^```', D.text, re.S | re.M), key=len, default=''); sha = hashlib.sha256(capture.encode()).hexdigest()
    if 'capture sha256 ' + sha not in D.flat: D.fails.append('the capture in §3 has the sha256 %s, which is not the one that the file gives' % sha)
    D.quoted('THE n=3 TOP-UP (', 3, 'the commit, the sha256 and the command of the scorer on the day', '233122a71fa0', r'^(instrument|sha256|command)'); D.derived('THE n=3 TOP-UP (', ['capture sha256 ' + sha]); D.quoted('§1b —', 3, 'where the transcripts lie on the run box', '2c5e7922714e')
    grace = {'n301free': 6, 'n302lru': 215, 'n303paxo': 61}; D.notes.append(('§1 —', 'the three grace times, which only the run box has', 3, 3))
    D.derived('§1 —', ['%s $%.2f %.4f %s %d s' % (r['cell'], price[r['cell']][0], float(RAW[r['cell']]['COST']), r['kind'], grace[r['cell']]) for r in of('top-up')], 'cell harvest METER post-end final_COST kind §31 grace')
    D.derived('§2 —', ['READING A matrix root + top-up + the SS12 smoke cells %d cells the continuity reading' % len(A), 'READING B matrix root + top-up ONLY %d cells every cell from this run' % len(B)])
    D.derived('§3 —', printed('READING A -- THE CONTINUITY READING: matrix root + top-up + the SS12 smoke cells', A, price) + printed('READING B -- SMOKE OUT: matrix root + top-up ONLY, every cell from this run', B, price)
        + ['=' * 78, 'A vs B -- DOES THE HEADLINE DEPEND ON THE BORROWED SMOKE CELLS?', 'A: %d of 5 p = %.4f B: %d of 5 p = %.4f' % tuple(x for P in (PA, PB) for x in (sum(v > 1 for v in P.values()), tail(sum(v > 1 for v in P.values()), 5)))] + ['⇒ IDENTICAL SIGN VERDICT WITHOUT THE BORROWED CELLS.', 'The published smoke-cell dependency is DISCHARGED. Report both readings anyway:', 'the reader cannot reconstruct the set from a single number.'])
    assert sum(v > 1 for v in PA.values()) == sum(v > 1 for v in PB.values())
    # AMENDMENT 26 §5: the premium when a fourth price, as low or as high as one likes, joins the three of before
    assert {len(CB[t, a, 'none']) for t in TASKS for a in ('plain', 'salt-diet')} == {3}; D.heading('RESULT — THE n=%d TOP-UP' % len(CB['LRU', 'plain', 'none']))
    span = {}
    for t in name:
        a, b, c = sorted(reading(old, price)[0][t, 'plain', 'none']); salt = med(CA[t, 'salt-diet', 'none']); span[t] = (salt / ((b + c) / 2), salt / ((a + b) / 2))
    end = lambda t: {'%.4f' % span[t][0]: 'LOWER', '%.4f' % span[t][1]: 'UPPER'}['%.4f' % PA[t]]
    D.derived('§4 —', ['%s registered %.4f .. %.4f -> READING A gives %.4f EXACT %s BOUND' % (t, *span[t], PA[t], end(t)) for t in ('FreeList', 'LRU', 'Paxos')])
    assert all(min(span[t]) > 1 for t in name); D.derived('WHAT THIS CANNOT CHANGE', ['%s %.4fx %.4fx .. %.4fx NO' % (t, PO[t], *span[t]) for t in ('FreeList', 'LRU', 'Paxos')], 'problem premium now (n=3) premium range at n=4 can it reach 1?')
    D.phrase("FreeList's worst case (%.4f×) also stays above the registered %.4f× floor, by a margin of %+.4f" % (span['FreeList'][0], FLOOR, round(span['FreeList'][0], 4) - round(FLOOR, 4)))
    move = lambda t: '%s %.4f -> %.4f %+.4f' % (t, PA[t], PB[t], round(PB[t], 4) - round(PA[t], 4)); assert borrowed['LRU'] == min(CA['LRU', 'plain', 'none']) and all('%.4f' % PA[t] == '%.4f' % PB[t] for t in ('Crc32', 'LZW'))
    D.derived('THE DIVERGENCE BETWEEN A AND B', [move('LRU') + ' the CHEAPEST plain cell ($%.2f) leaves; the plain median RISES' % borrowed['LRU'], move('Paxos') + ' same direction, same cause ($%.2f leaves)' % borrowed['Paxos'], move('FreeList') + ' $%.2f sat near the middle; removing it LOWERS the median' % borrowed['FreeList'], 'Crc32 / LZW unchanged — neither problem has a smoke cell'], 'problem A B move cause')
    assert min(PB, key=PB.get) == 'LRU' and PB['LRU'] < min(PA.values()); D.phrase("B's LRU premium, %.4fx, is the closest to 1.0 any premium has come" % PB['LRU'])
    assert max(CA['Paxos', 'plain', 'none']) == price['n303paxo'][0]; D.phrase('`n303paxo` at $%.2f is the dearest Paxos plain observation on record' % price['n303paxo'][0])
    tok = lambda k: ' '.join('$%.2f/%sM' % price[r['cell']] for r in A if key(r) == k and r['cell'] in price)
    D.derived('§A3 ·', ['%s %s %s %d %s' % (*k, len(CA[k]), tok(k)) for k in sorted(CA)], 'task arm extras n cells ($cost / tokens)'); D.quoted('§A1 ·', 3, 'the state of the archive on 2026-09-11, which is not in this repository', '952bf498bb29'); D.quoted('§A2 ·', 3, 'counts of harvest folders in the private archive', '0b4526f2cf39')
    flag = {r['cell'] for r in A if RAW.get(r['cell'], {}).get('void', '-') != '-'} | set(low) & set(name.values()); arm = collections.Counter(r['arm'] for r in A if r['cell'] in flag); D.quoted('§A4 ·', 1, 'superseded: the note above it has the right count', 'ed154af51769')
    D.phrase('does not reproduce (%d over the §A3 table, plain %d · diet %d)' % (len(flag), arm['plain'], arm['salt-diet']))
    return D


main(check, os.path.join(H, N + '.md'), '71965d6ae4a6')

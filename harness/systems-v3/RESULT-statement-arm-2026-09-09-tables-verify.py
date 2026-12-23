"""Every table of RESULT-statement-arm-2026-09-09.md, line for line, from tracked tables: CELLMAP-descriptive-tables-v2-2026-09-27.tsv (which cells have a
statement, their problem, arm and wave), claude-cost-raw.tsv (price, tokens, void and cap of each cell), claude-wall-raw.tsv (how each one ended),
RESULT-statement-arm-verdicts-2026-09-09.tsv (wave 1's verdicts), exitcode-join.tsv, and the bare arms as matrix1_prices.py reads them.
statement_arm.tsv is NOT a source for §3: its dollars were read out of this RESULT. Wave 2's six PASS have no tracked source but this file: they are named, and
the sum of 18 has to agree with them. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-statement-arm-2026-09-09-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); E = os.path.join(H, '../../evidence')
from result_blocks import Doc, main, table
import reason_notes
from matrix1_prices import CELL, FLOOR, RAW, SIGMA, TASKS, key, med, prices, reading, sources, tail
N, ARMS = 'RESULT-statement-arm-2026-09-09', ('plain', 'salt-diet')
MAP = table(os.path.join(H, 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv')); PRICE = prices()[0]
STMT = [r for r in MAP if (r['model'], r['field'], r['extras']) == ('claude-opus-5', 'greenfield', 'statement') and r['problem'] in TASKS and r['cell'] in RAW]
END = {(r['root'], r['cell']): r['end_kind'] for r in table(os.path.join(E, 'v3-cost-tables-2026-09-28/claude-wall-raw.tsv')) if r['phase'] == '1'}
V1 = table(os.path.join(H, N.replace('arm-', 'arm-verdicts-') + '.tsv')); KS = table(os.path.join(E, 'ks-tokens-2026-10-01/statement_arm.tsv'))
HIT = [r for r in table(os.path.join(E, 'o37-claude-exitcode-2026-12-15/exitcode-join.tsv')) if int(r['D_and_exit1'])]
WORD = {2: 'two'}
wave = lambda r: (re.search(r'statement-arm wave (\d)', r['note']) or [0, 'pilot'])[1]
cents = lambda r: round(float(RAW[r['cell']]['COST']), 2); diff = lambda a, b: round(a, 4) - round(b, 4)      # as a reader subtracts the printed figures


def check(path):
    D = Doc(path); D.fails += sources(); C = collections.defaultdict(list); W = collections.defaultdict(list)
    for r in sorted(STMT, key=cents): C[r['problem'], r['arm']].append(r); W[wave(r)].append(r)
    G = {t: med(map(cents, C[t, 'salt-diet'])) / med(map(cents, C[t, 'plain'])) for t in TASKS if (t, 'plain') in C}; new = W['1'] + W['2']; size = collections.Counter(r['problem'] for r in new)
    (CA, A, _, _), (_, B, _, _) = (reading([r for r in CELL if r['root'] != x], PRICE) for x in ('', 'smoke-SS12')); assert {len(v) for v in C.values()} == {3} and len(C) == 2 * len(G); lzw, lru, free = G['LZW'], G['LRU'], G['FreeList']
    names = lambda w: ', '.join(sorted({r['problem'] for r in W[w]})); landed = [r for r in new if END[RAW[r['cell']]['root'], r['cell']] == 'LANDED']; planned = len(new) + len(ARMS) * 3 * len(set(TASKS) - set(G))
    D.heading('COMPLETE: wave 1 (%s) and wave 2 (%s) both landed' % (names('1'), names('2'))); D.heading('%d of %d cells.' % (len(landed), planned))
    D.derived('§1 ·', ['%d of %d cells fired. ' % (len(new), planned) + ' + '.join(' + '.join('%s x%d' % (t, size[t]) for t in names(w).split(', ')) + ' (wave %s)' % w for w in '12') + '.', '%s x%d NEVER FIRE, and that is a RESULT rather than a shortfall:' % ((set(TASKS) - set(G)).pop().upper(), planned - len(new))])
    D.quoted('§1 ·', 4, 'why a statement for Paxos cannot be neutral between the arms: the words of the gate', '97ed34db5769')
    # §2: wave 1 from its verdicts, and the six of wave 2 from their own line
    whole = lambda x: len({*x.split('/')}) == 1 and x[0] != '0'; ok = sum(r['class'] == 'PASS' and r['kind'] == 'LANDED' and whole(r['tests']) for r in V1); assert {r['cell']: (r['task'], r['arm']) for r in V1} == {r['cell']: (r['problem'], r['arm']) for r in W['1']}
    said = re.search(r'^  wave 2 \( *(\d+) cells\): PASS +(\d+) +\(TESTS (\d+/\d+) each', D.text, re.M); ok2 = int(said.group(2)) if said else -1; suite = {r['tests'] for r in CELL if r['task'] == 'FreeList' and r['class'] == 'PASS'}; ends = collections.Counter(END[RAW[r['cell']]['root'], r['cell']] for r in new)
    D.derived('§2 ·', ['wave 1 (%d cells): PASS %d' % (len(W['1']), ok), '-' * 60, '%d of %d LANDED cells PASS · 0 NO-BUILD · 0 MISSING-INPUT · %d CAP-COST' % (ok + ok2, len(landed), ends['CAP-COST'])])
    D.quoted('§2 ·', 1, 'wave 2: that its cells PASS stands in no tracked file but this one', '4e3d52484817', r'^wave 2 ')
    if not said or not int(said.group(1)) == ok2 == len(W['2']) or suite != {said.group(3)}: D.fails.append('the line of wave 2 has another number of cells than the cell map, or another suite than the bare cells of FreeList')
    D.derived('§3 ·', ['%s %s %d %s $%.4f%s' % (t, a, len(C[t, a]), ' '.join('$%.2f' % cents(r) for r in C[t, a]), med(map(cents, C[t, a])), ' (pilot)' * (wave(C[t, a][0]) == 'pilot')) for t in sorted(G) for a in ARMS], 'problem arm n cells median')
    # §4: the pair, the bare premiums of reading A, and the floor
    how = lambda t: 'AMPLIFIED' if G[t] > A[t] else 'attenuated' + ', PAST 1' * (G[t] < 1); up = [t for t in G if G[t] > 1]; clear = lambda P: [t for t in sorted(P) if P[t] >= FLOOR]; top = max(G, key=G.get); assert sum(how(t) == 'AMPLIFIED' for t in G) == 2 == len(G) - 2
    D.derived('§4 ·', ['%s %.4fx %.4fx %+.4f %s' % (t, G[t], A[t], diff(G[t], A[t]), how(t)) for t in sorted(G)] + ['%d of %d above 1 p = %.4f -> NO VERDICT' % (len(up), len(G), tail(len(up), len(G))), 'registered resolvable floor (G3, sd(ln cost)=%.4f, n=3) %.4fx' % (SIGMA, FLOOR),
        'BARE arm CLEARS the floor on %d of %d problems %s' % (len(clear(A)), len(A), ' · '.join('%s %.4fx' % (t, A[t]) for t in clear(A))), 'STATEMENT arm CLEARS the floor on %d of %d problems the largest is %s at %.4fx' % (len(clear(G)), len(G), top, G[top])], 'problem (e)/(d) premium bare premium change')
    D.phrase('**%.4fx reading A, %.4fx reading B.**' % (A['FreeList'], B['FreeList'])); D.phrase('THE BARE ARMS WERE %d OF %d ABOVE 1.' % (sum(v > 1 for v in A.values()), len(A))); D.phrase('`Crc32` comes in **BELOW 1** at %.4fx' % G['Crc32']); assert set(G) - set(up) == {'Crc32'}
    D.phrase('%s attenuated, %s AMPLIFIED' % ((WORD[2],) * 2)); cut = min(G, key=lambda t: G[t] - A[t]); assert cut == max(A, key=A.get) == 'FreeList'; D.phrase('the statement arm cuts most (−%.4f)' % -diff(G[cut], A[cut]))
    # §4b: the prediction, and where the outcome lies
    D.derived('§4b ·', ['the outcome FreeList (e)/(d) = %.4fx' % free, 'the CLAIM "ABOVE %.4fx" -> FALSE. %.4f < %.4f by %.4f' % (lzw, free, lzw, diff(lzw, free)), 'its "refuted" band "at or below %.4fx" -> NOT MET. %.4f > %.4f by %.4f' % (lru, free, lru, diff(free, lru)), 'its "strongly refuted" "below 1" -> NOT MET']); assert max(1, lru) < free < lzw
    D.phrase('ABOVE LZW\'s %.4f× (the selection account).** **Refuted** at or below LRU\'s %.4f×.' % (lzw, lru)); D.phrase('the interval `(%.4fx, %.4fx)` is named by neither branch, and the outcome sits **%.4f inside it**' % (lru, lzw, diff(free, lru)))
    D.derived('§5 ·', ['one-sided sign test, k of k: ' + ' · '.join('k=%d p=%.4f' % (k, tail(k, k)) for k in (3, 4, 5))]); assert tail(5, 5) <= .05 < tail(4, 4)
    D.phrase('With `Crc32` below 1 the best attainable at k = %d was **%d of %d, p = %.4f**' % (len(G), len(G) - 1, len(G), tail(len(G) - 1, len(G)))); D.phrase('**%d of %d is exactly what landed.**' % (len(up), len(G)))
    capped = [r for r in CELL if r['kind'] == 'CAP-COST']; scored = collections.Counter(r['arm'] for r in CELL if r['kind'] == 'LANDED' and r['extras'] == 'none'); assert len(capped) == 3 and {r['arm'] for r in capped} == {'salt-diet'}
    D.phrase('the correctness column scored **%d plain against %d salt**' % (scored['plain'], scored['salt-diet']))
    # §7: the cap, against what the bare cells cost
    cap = {float(RAW[r['cell']]['C1_USD']) for r in new}; assert len(cap) == 1; cap = cap.pop(); diet = sorted(C['FreeList', 'salt-diet'], key=lambda r: r['cell']); bare = CA['FreeList', 'salt-diet', 'none']; worst = max(map(cents, new)); assert worst == max(map(cents, diet)) < cap < med(bare)
    D.derived('§7 ·', [' '.join('%s $%.2f %s' % (r['cell'], cents(r), 'UNDER' if cents(r) < cap else 'OVER') for r in diet), 'the cap was NOT raised. worst cell is %.0f%% of it. %d CAP-COST cells in %d.' % (100 * worst / cap, ends['CAP-COST'], len(new))])
    D.phrase('registered `C1_USD = %.2f`' % cap); D.phrase('(diet-bare median **$%.2f**, max **$%.2f**, both above the cap)' % (med(bare), max(bare))); D.phrase('went from a **bare** median of `$%.2f` to a **statement** median of `$%.2f`' % (med(bare), med(map(cents, diet))))
    D.phrase('The registered reading for FreeList is `§4`\'s **%.4fx**.' % free); D.phrase('The `%.4fx` resolvable floor applies' % FLOOR); D.quoted('§8 ·', 11, 'where the scorer, the cells and the archive were, on the run box', 'b79064ccc26d')
    # §T: the tokens, by the cell and not by the cent
    D.derived('§T ·', ['%s %s $%.2f %s %s T%s' % (t, a, cents(r), r['cell'], format(int(RAW[r['cell']]['T']), ','), ' FLOOR (%s)' % RAW[r['cell']]['void'] if RAW[r['cell']]['void'] != '-' else '') for t in sorted(G) for a in ARMS for r in C[t, a]])
    good = sum(r['cell'] in {x['cell'] for x in STMT} and r['T'] == RAW[r['cell']]['T'] for r in KS); agree = sum(r['cellmap'].startswith('AGREES') for r in KS); D.phrase('**%d of %d match, and all %d agree with CELLMAP.**' % (good, len(STMT), agree))
    two = sorted({r['cell'] for r in STMT if any(x['cell'] == r['cell'] and x['extras'] == 'spec-change' for x in MAP)}); D.phrase('%s LZW ids (%s) also appear in CELLMAP under a spec-change row' % (WORD[len(two)].capitalize() if len(two) in WORD else len(two), ', '.join('`%s`' % c for c in two)))
    D.phrase('this file names or holds %d affected cells' % len({r['cell'] for r in HIT if r['extras'] == 'statement'} & {r['cell'] for r in STMT}))
    # ERRATUM 1: which bare premiums move when the borrowed smoke cells go
    moved = [t for t in sorted(G) if '%.4f' % A[t] != '%.4f' % B[t]]; assert moved == ['FreeList', 'LRU'] and [t for t in sorted(A) if '%.4f' % A[t] != '%.4f' % B[t]] == moved + ['Paxos'] and all((G[t] > A[t]) == (G[t] > B[t]) for t in G) and clear(A) == clear(B)
    D.derived('ERRATUM 1', ['%s %.4fx %.4fx %+.4f %+.4f' % (t, A[t], B[t], diff(G[t], A[t]), diff(G[t], B[t])) for t in moved] + ['Paxos %.4fx %.4fx (no statement pair)' % (A['Paxos'], B['Paxos'])], 'problem bare, reading A bare, reading B change under A change under B'); D.heading('ERRATUM 1 (2026-12-22, bench): three bare premiums move between the readings, not one')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(H, N + '.md'), '6906e8668668', '46511d030acb')

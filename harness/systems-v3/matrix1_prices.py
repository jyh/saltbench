"""matrix1_prices.py: the prices of matrix #1, its three smoke cells and its three top-up cells, and what the registered scorer makes of them. For the
checkers of RESULT-matrix-opus-1-2026-09-08.md and RESULT-n3-topup-2026-09-09.md; it runs nothing by itself.

RAW   claude-cost-raw.tsv and claude-cost-raw-smoke.tsv: price and tokens of each cell. The second has the three smoke cells alone.
CELL  RESULT-posthoc-correctness-verdicts-2026-09-09.tsv: problem, arm, extras, root and end of the 43 cells, in the scorer's order
LOW   the bare cells whose price is a lower bound, in RECEIPT-ol-lower-bound-cells-2026-09-16.txt
sources() holds each of them to a second tracked file. No price and no token count is read out of a RESULT."""
import collections, math, os, re, statistics
from result_blocks import keyed, table
H = os.path.dirname(os.path.abspath(__file__)); med = statistics.median
RAW = keyed([r for n in ('', '-smoke') for r in table(os.path.join(H, '../../evidence/v3-cost-tables-2026-09-28/claude-cost-raw%s.tsv' % n))], 'cell')
ALL = keyed(table(os.path.join(H, '../systems-v3-analysis/RESULT-tokens-table-all-roots-2026-09-10.tsv')), 'root', 'cell')
ROOT = {'matrix-root': 'cells-matrix1', 'top-up': 'cells-n3-topup', 'smoke-SS12': 'cells'}      # an id can stand in two roots
CELL = sorted((r for r in table(os.path.join(H, 'RESULT-posthoc-correctness-verdicts-2026-09-09.tsv')) if r['task']), key=lambda r: r['cell'])
LOW = re.findall(r'^  LB  (\w+) +(\w+) +\$ *([\d.]+)  (\w+)-', open(os.path.join(H, 'RECEIPT-ol-lower-bound-cells-2026-09-16.txt'), encoding='utf-8').read().split('READING B')[0], re.M)
SIGMA, POWER = (float(re.search(p, open(os.path.join(H, 'score_matrix1.py'), encoding='utf-8').read(), re.M).group(1)) for p in (r'REGISTERED_LOGSD = ([\d.]+)', r'^K_POWER = ([\d.]+)'))
TASKS = ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'); key = lambda r: (r['task'], r['arm'], r['extras'])
FLOOR = math.exp(SIGMA * math.sqrt(2 * POWER / 3)); of = lambda root: [r for r in CELL if r['root'] == root]
tail = lambda k, n: sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n      # the one-sided sign test


def sources():
    """what the tracked files say against each other about these 43 cells; [] if nothing"""
    bad = []; say = lambda ok, *what: ok or bad.append(' '.join(map(str, what)))
    for r in CELL:
        c, x = r['cell'], RAW.get(r['cell']); got, all_ = r['tests'].split('/'); say((r['class'] == 'PASS') == (got == all_), c, 'is', r['class'], 'with the tests', r['tests'])
        say({all_} == {q['tests'].split('/')[1] for q in CELL if q['task'] == r['task']}, c, 'has a suite of', all_, 'tests, and', r['task'], 'has another')
        say((x is None) == (r['kind'] == 'FAILED-BOOTS'), c, 'ended as', r['kind'], 'and has', 'no price' if x is None else 'a price')
        if x is None: continue
        o = ALL.get((x['root'], c)); T, cost = (o['T'], o['cost']) if o else (x.get('final_T') or 0, x.get('final_COST') or 0)      # the smoke cells: what the harness wrote when the cell ended
        say(x['root'] == ROOT[r['root']], c, 'is of', r['root'], 'and its price is of', x['root']); say(x['T'] == T, c, 'has', x['T'], 'tokens, and', T, 'in the second source')
        say(abs(float(x['COST']) - float(cost)) < (1e-6 if o else 5.1e-5), c, 'has the price', x['COST'], 'and', cost, 'in the second source'); say(x['void'] in ('-', 'VOID(UNDERSTATED)'), c, 'has the mark', x['void'])
    low = {(r['task'], r['arm'].replace('salt-', ''), '%.2f' % float(RAW[r['cell']]['COST']), r['cell']) for r in CELL if r['extras'] == 'none' and RAW.get(r['cell'], {}).get('void', '-') != '-'}
    say(low == set(LOW) and len(low) == len(LOW), 'the lower bounds of the meter and of the receipt differ:', sorted(low ^ set(LOW))); return bad


def reading(cells, price, conditions=12):
    """conditions, premiums and the rest of one reading, from the prices in cents"""
    C = collections.defaultdict(list)
    for r in cells:
        if r['cell'] in price: C[key(r)].append(price[r['cell']][0])
    P = {t: med(C[t, 'salt-diet', 'none']) / med(C[t, 'plain', 'none']) for t in TASKS if (t, 'plain', 'none') in C and (t, 'salt-diet', 'none') in C}; gold = med(C['LZW', 'salt-diet', 'statement']) / med(C['LZW', 'plain', 'statement'])
    ss = [(len(v) - 1, statistics.variance(map(math.log, v))) for v in C.values()]; assert min(map(len, C.values())) == 3 and len(C) == conditions
    return C, P, gold, math.sqrt(sum(n * s for n, s in ss) / sum(n for n, _ in ss))


def prices():
    """cell -> (price in cents, tokens in millions as printed), and problem -> smoke cell"""
    P = {r['cell']: (round(float(RAW[r['cell']]['COST']), 2), '%.2f' % (int(RAW[r['cell']]['T']) / 1e6)) for r in CELL if r['cell'] in RAW}
    return P, {r['task']: r['cell'] for r in of('smoke-SS12')}

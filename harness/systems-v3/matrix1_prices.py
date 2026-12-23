"""matrix1_prices.py: the prices of matrix #1, its three smoke cells and its three top-up cells, and what the registered scorer makes of them. For the
checkers of RESULT-matrix-opus-1-2026-09-08.md and RESULT-n3-topup-2026-09-09.md; it runs nothing by itself.

RAW   claude-cost-raw.tsv: price and tokens of each cell. The three smoke cells have no row there.
CELL  RESULT-posthoc-correctness-verdicts-2026-09-09.tsv: problem, arm, extras, root and end of the 43 cells, in the scorer's order
LOW   the prices in RECEIPT-ol-lower-bound-cells-2026-09-16.txt: two of the three smoke cells are among them
smoke(text) reads the three smoke cells out of the top-up's RESULT, whose capture has to have the sha256 that it gives (its checker asks)."""
import collections, math, os, re, statistics
from result_blocks import table
H = os.path.dirname(os.path.abspath(__file__)); med = statistics.median
RAW = {r['cell']: r for r in table(os.path.join(H, '../../evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv'))}
CELL = sorted((r for r in table(os.path.join(H, 'RESULT-posthoc-correctness-verdicts-2026-09-09.tsv')) if r['task']), key=lambda r: r['cell'])
LOW = re.findall(r'^  LB  (\w+) +(\w+) +\$ *([\d.]+)  (\w+)-', open(os.path.join(H, 'RECEIPT-ol-lower-bound-cells-2026-09-16.txt'), encoding='utf-8').read().split('READING B')[0], re.M)
SIGMA, POWER = (float(re.search(p, open(os.path.join(H, 'score_matrix1.py'), encoding='utf-8').read(), re.M).group(1)) for p in (r'REGISTERED_LOGSD = ([\d.]+)', r'^K_POWER = ([\d.]+)'))
TASKS = ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'); key = lambda r: (r['task'], r['arm'], r['extras'])
FLOOR = math.exp(SIGMA * math.sqrt(2 * POWER / 3)); of = lambda root: [r for r in CELL if r['root'] == root]
tail = lambda k, n: sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n      # the one-sided sign test


def smoke(text):
    """the price and the tokens of the three smoke cells, as §A3 of the top-up's RESULT has them: the third of the four in each plain row"""
    row = {t: re.search(r'^%s +plain +none +4  (\$[\d.]+/.*)$' % t, text, re.M) for t in ('FreeList', 'LRU', 'Paxos')}
    at = {r['task']: [x['cell'] for x in CELL if key(x) == key(r) and (x['cell'] in RAW or x['root'] == 'smoke-SS12')].index(r['cell']) for r in of('smoke-SS12')}
    return {t: re.findall(r'\$([\d.]+)/([\d.]+)M', row[t].group(1))[at[t]] for t in at if row[t]}


def reading(cells, price, conditions=12):
    """conditions, premiums and the rest of one reading, from the prices in cents"""
    C = collections.defaultdict(list)
    for r in cells:
        if r['cell'] in price: C[key(r)].append(price[r['cell']][0])
    P = {t: med(C[t, 'salt-diet', 'none']) / med(C[t, 'plain', 'none']) for t in TASKS if (t, 'plain', 'none') in C and (t, 'salt-diet', 'none') in C}; gold = med(C['LZW', 'salt-diet', 'statement']) / med(C['LZW', 'plain', 'statement'])
    ss = [(len(v) - 1, statistics.variance(map(math.log, v))) for v in C.values()]; assert min(map(len, C.values())) == 3 and len(C) == conditions
    return C, P, gold, math.sqrt(sum(n * s for n, s in ss) / sum(n for n, _ in ss))


def prices(text):
    """cell -> (price in cents, tokens in millions as printed), and problem -> smoke cell"""
    P = {r['cell']: (round(float(RAW[r['cell']]['COST']), 2), '%.2f' % (int(RAW[r['cell']]['T']) / 1e6)) for r in CELL if r['cell'] in RAW}
    name = {r['task']: r['cell'] for r in of('smoke-SS12')}
    P.update({name[t]: (float(p), m) for t, (p, m) in smoke(text).items()})
    return P, name

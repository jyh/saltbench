#!/usr/bin/env python3
"""The (b-rel) run's price, DERIVED from the O60 result of record's own cells (RESULT-O60-scalar-population-2026-10-13.md §R5), never typed.

Reads, and nothing else:
  ../o60-batch-score-2026-10-13/meter-last.txt   each 10-13 cell's last METER line: id, T, USD (clbpp* plain, clbps* salt-diet)
  ../o60-batch-score-2026-10-13/chain-ended.tsv  each 10-13 cell's end line (LANDED or CAP-COST)
  ../../harness/systems-x86/REGISTRATION-O60-scalar-population-2026-10-01.md   §Z0 row 8, the per-cell cap C1_USD
Prints brel_price.out's lines (python3 brel_price.py > brel_price.out). REFUSES (rc 3) unless both arms have 20 cells and every id has an end.

The rule (O60 plan §3, the systems seat's): in (b-rel) BOTH arms prove, so both are priced from the 10-13 SALT-DIET cells, and the cap
binds. CENTRAL uses the salt-diet median; CEILING is 40 x (cap + the largest overrun any 10-13 cell made past the cap). The CEILING is the
binding number, because the cap stops a cell. No re-priced cap is registered: the plan's "up to 2x" is a judgment, printed as one."""
import os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'o60-batch-score-2026-10-13')
REG = os.path.join(HERE, '..', '..', 'harness', 'systems-x86', 'REGISTRATION-O60-scalar-population-2026-10-01.md')


def die(m):
    print('REFUSE: ' + m)
    sys.exit(3)


EXTRA = None   # python3 brel_price.py --cells N --reruns K adds two lines (ADDENDUM 2); with no argument the output is the signed one
if len(sys.argv) == 5 and sys.argv[1] == '--cells' and sys.argv[3] == '--reruns' and sys.argv[2].isdigit() and sys.argv[4].isdigit():
    EXTRA = (int(sys.argv[2]), int(sys.argv[4]))
elif len(sys.argv) != 1:
    die('usage: brel_price.py [--cells N --reruns K]')
cost = {}
for line in open(os.path.join(SRC, 'meter-last.txt')):
    i, T, usd = line.split()
    if i in cost:
        die('meter-last.txt names %s twice' % i)
    cost[i] = float(usd)
end = {}
for line in open(os.path.join(SRC, 'chain-ended.tsv')):
    f = line.rstrip('\n').split('\t')
    end[f[0]] = 'CAP-COST' if ' CAP-COST ' in ' ' + f[4] + ' ' else ('LANDED' if ' LANDED ' in ' ' + f[4] + ' ' else 'OTHER')
arms = {'plain': sorted(v for i, v in cost.items() if i.startswith('clbpp')), 'salt-diet': sorted(v for i, v in cost.items() if i.startswith('clbps'))}
for a, v in arms.items():
    if len(v) != 20:
        die('%s has %d cells in meter-last.txt, 20 expected' % (a, len(v)))
if set(cost) != set(end):
    die('meter-last.txt and chain-ended.tsv name different cells: %s' % sorted(set(cost) ^ set(end)))
m = re.search(r'C1_USD \$([0-9.]+)', open(REG).read())
if not m:
    die('no C1_USD in the 10-01 registration')
cap = float(m.group(1))
over = max(0.0, max(cost.values()) - cap)
for a, v in arms.items():
    ends = [end[i] for i in cost if i.startswith('clbpp' if a == 'plain' else 'clbps')]
    print('10-13 %s: n %d · min %.2f · median %.2f · mean %.2f · max %.2f · sum %.2f USD · CAP-COST %d of %d' % (
        a, len(v), v[0], statistics.median(v), statistics.mean(v), v[-1], sum(v), ends.count('CAP-COST'), len(ends)))
sd = arms['salt-diet']
print('cap C1_USD %.2f (the 10-01 registration, row 8, unchanged) · largest overrun past it in the 10-13 cells %.4f' % (cap, over))
print('(b-rel) 40 cells, both arms priced from the 10-13 salt-diet cells:')
print('  CENTRAL  40 x median %.2f = %.2f USD' % (statistics.median(sd), 40 * statistics.median(sd)))
print('  MEAN     40 x mean %.2f = %.2f USD' % (statistics.mean(sd), 40 * statistics.mean(sd)))
print('  CEILING  40 x (cap %.2f + overrun %.4f) = %.2f USD   <- the binding number' % (cap, over, 40 * (cap + over)))
print('  + smoke  2 cells inside the same per-cell ceiling: <= %.2f USD' % (2 * (cap + over)))
print('NOT REGISTERED, a judgment printed as one (O60 plan §3): a cap re-priced up to 2x for functions larger than the primitives would put the ceiling at %.2f USD' % (40 * (2 * cap + over)))
print('Dollars are the meter\'s list-price model on a subscription, not invoices (10-13 §R5). Pool points are the PM\'s to convert.')
if EXTRA:   # ADDENDUM 2 (the population after withdrawals, and the re-run cap); the lines above are unchanged by this mode
    n, k = EXTRA
    per = cap + over
    print('(b-rel) after withdrawals: %d cells x %.4f = %.2f USD · smoke 2 x %.4f = %.2f USD · cells and smoke together %.2f USD' % (
        n, per, n * per, per, 2 * per, (n + 2) * per))
    print('  re-runs of voided cells: at most %d x %.4f = %.2f USD · all together at most %.2f USD' % (k, per, k * per, (n + 2 + k) * per))

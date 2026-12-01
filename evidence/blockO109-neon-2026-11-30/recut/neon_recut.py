#!/usr/bin/env python3
"""neon_recut.py (bench r251, 2026-12-01): §N5 (f)'s RE-CUT of the O109 Neon arm's price from the first problem's six Neon cells.

  neon_recut.py --walls <neon_luby_walls.tsv> --ledgers <ledger.tsv ...> --price <neon_price.out> --pool <before%> <after%> <reset ISO>
                --now <ISO> --remaining <cells>
  neon_recut.py --selftest

Inputs, each a file the reader can open: the Neon walls (neon_luby_walls.sh, read on the run box), the chain supervisors' ledgers
(one FIRE and one CONDITION-CLEAN per cell), the argon price (neon_price.out: per condition, "median p1+p2 <s>"), and two pool readings
(percent REMAINING, the instrument's own header) with the window's reset. Rules, each printed beside the figure it governs:
  - a cell's wall = its phase-1 + phase-2 turn-loop walls, and it enters only when BOTH are numeric (UNREAD is never 0);
  - per arm, the Neon median over entering cells against argon's median for the same problem and arm: a RATIO, n stated;
  - a cell's lane time = its CONDITION-CLEAN minus its FIRE (credential waits and gates included), and the gap = the next FIRE minus it;
  - projection A (cell wall): each remaining condition's argon price x its arm's Luby ratio; projection B (lane): the median lane time
    plus the median gap, x the remaining cells. Both are printed; neither is a Neon measurement of the other problems;
  - pool: points per cell = (before - after) / cells between the two readings, integer percent at each end, so the per-cell figure
    carries +/- 1 point / cells; cells before the reset = (reset - now) / lane pace; remaining at the reset is printed against §N0
    row 7's stop (<= 10 % remaining before the reset).
"""
import argparse, datetime as dt, re, statistics, sys


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def ts(s):
    return dt.datetime.strptime(s.strip()[:20], '%Y-%m-%dT%H:%M:%SZ')


def walls(path):
    rows = []
    for l in open(path):
        if l.startswith('#') or not l.strip():
            continue
        f = l.rstrip('\n').split('\t')
        if len(f) < 7:
            rows.append(dict(root=f[0], arm='NO-CELL', p1=None, p2=None)); continue
        rows.append(dict(root=f[0], id=f[1], arm=f[2], end1=f[3], end2=f[4], p1=num(f[5]), p2=num(f[6])))
    return rows


def ledgers(paths):
    """FIRE and CONDITION-CLEAN per root, and each root's CHAIN (the supervisor dir's name before its `-c<N>`): a gap is read only
    between consecutive cells of ONE chain, never across chains (the time between two chains is the lead's read, not lane pace)."""
    import os
    fire, clean, chain = {}, {}, {}
    for p in paths:
        ch = os.path.basename(os.path.dirname(os.path.abspath(p))).rsplit('-c', 1)[0]
        for l in open(p):
            f = l.rstrip('\n').split('\t')
            if len(f) >= 6 and f[5] == 'FIRE':
                fire[f[3]] = ts(f[0]); chain[f[3]] = ch
            elif len(f) >= 6 and f[5] == 'CONDITION-CLEAN':
                clean[f[3]] = ts(f[0])
    return fire, clean, chain


def argon(path, problem):
    out = {}
    for l in open(path):
        m = re.match(r'\s*(NCN|WCN) (\S+) (plain|salt-diet): argon cells read (\d) of 3 · median p1\+p2 (\d+) s', l)
        if m:
            out[(m.group(2), m.group(3))] = (float(m.group(5)), int(m.group(4)))
    return out


def recut(W, fire, clean, chain, A, problem, pool, now, remaining, out=print):
    out('== the first problem (%s), Neon, read from its own cells' % problem)
    med = {}
    for arm in ('plain', 'salt-diet'):
        xs = [r['p1'] + r['p2'] for r in W if r['arm'] == arm and r['p1'] is not None and r['p2'] is not None]
        nr = sum(1 for r in W if r['arm'] == arm)
        a = A.get((problem, arm))
        if not xs or not a:
            out('  %-9s Neon cells entering %d of %d · ratio UNREAD' % (arm, len(xs), nr)); continue
        med[arm] = statistics.median(xs)
        out('  %-9s Neon cells entering %d of %d (both walls numeric) · median p1+p2 %d s · argon median %d s (%d of 3) · ratio %.2f'
            % (arm, len(xs), nr, med[arm], a[0], a[1], med[arm] / a[0]))
    lane = sorted((fire[r], (clean[r] - fire[r]).total_seconds(), r) for r in clean if r in fire)
    gaps = [(lane[i + 1][0] - (lane[i][0] + dt.timedelta(seconds=lane[i][1]))).total_seconds() for i in range(len(lane) - 1)
            if chain.get(lane[i][2]) == chain.get(lane[i + 1][2])]
    for f0, s, r in lane:
        out('  lane %-36s FIRE %sZ · FIRE -> CLEAN %5d s' % (r, f0.strftime('%H:%M:%S'), s))
    if not lane:
        out('  lane: UNREAD (no FIRE/CONDITION-CLEAN pair)'); return 1
    pace = statistics.median([s for _, s, _ in lane]) + (statistics.median(gaps) if gaps else 0)
    out('  lane pace = median FIRE -> CLEAN %d s + median gap %s = %d s per cell (%d cells, %d gaps)'
        % (statistics.median([s for _, s, _ in lane]), ('%d s' % statistics.median(gaps)) if gaps else 'UNREAD (one cell)', pace, len(lane), len(gaps)))
    out('== projection for the %d remaining cells (NOT a Neon measurement of the other problems)' % remaining)
    tot, miss = 0.0, []
    for (p, arm), (a, n) in sorted(A.items()):
        if p == problem:
            continue
        if arm in med:
            tot += 3 * a * med[arm] / A[(problem, arm)][0]
        else:
            miss.append((p, arm))
    out('  A (cell wall: argon price x the Luby ratio of its arm, NCN and WCN): %.1f h%s' % (tot / 3600, ('; UNREAD for %s' % miss) if miss else ''))
    out('  B (lane: pace x cells): %.1f h' % (pace * remaining / 3600))
    before, after, reset, cells_between = pool
    if cells_between:
        ppc = (before - after) / cells_between
        until = (reset - now).total_seconds()
        n_before = min(remaining, int(until // pace)) if pace else 0
        left = after - ppc * n_before
        out('  pool: %d %% -> %d %% remaining over %d cells = %.2f points per cell (+/- %.2f, integer ends)' % (before, after, cells_between, ppc, 1.0 / cells_between))
        out('  cells before the reset %s at the lane pace: %d of %d · projected remaining AT the reset %.1f %% (stop: <= 10 %%) -> %s'
            % (reset.strftime('%Y-%m-%dT%H:%MZ'), n_before, remaining, left, 'ABOVE the stop' if left > 10 else 'AT OR BELOW THE STOP: the wave refuses there'))
    return 0


def selftest():
    import tempfile, os
    ok = True
    def check(what, c):
        nonlocal ok
        ok &= bool(c); print('  %s %s' % ('ok  ' if c else 'FAIL', what))
    d = tempfile.mkdtemp()
    wp = os.path.join(d, 'w.tsv')
    open(wp, 'w').write('#h\nr1\tx1\tplain\tLANDED\tLANDED\t100\t200\nr2\tx2\tplain\tLANDED\tLANDED\tUNREAD\t50\n'
                        'r3\tx3\tplain\tLANDED\tLANDED\t300\t300\nr4\tx4\tsalt-diet\tLANDED\tLANDED\t1000\t1000\n'
                        'r5\tx5\tsalt-diet\tLANDED\tLANDED\t500\t500\nr6\tx6\tsalt-diet\tLANDED\tLANDED\t3000\t3000\n')
    W = walls(wp)
    check('an UNREAD wall is not a zero: the cell does not enter', sum(1 for r in W if r['p1'] is None) == 1)
    lp = os.path.join(d, 'l.tsv')
    open(lp, 'w').write('2026-12-01T01:00:00Z\t1\t1\tr1\tp\tFIRE\tx\n2026-12-01T02:00:00Z\t1\t1\tr1\tp\tCONDITION-CLEAN\tx\n'
                        '2026-12-01T02:10:00Z\t1\t1\tr3\tp\tFIRE\tx\n2026-12-01T03:10:00Z\t1\t1\tr3\tp\tCONDITION-CLEAN\tx\n')
    os.makedirs(os.path.join(d, 'ch-c1')); os.makedirs(os.path.join(d, 'tw-c1'))
    lp1, lp2 = os.path.join(d, 'ch-c1', 'ledger.tsv'), os.path.join(d, 'tw-c1', 'ledger.tsv')
    open(lp1, 'w').write(open(lp).read())
    open(lp2, 'w').write('2026-12-01T05:00:00Z\t1\t1\tr4\tp\tFIRE\tx\n2026-12-01T06:00:00Z\t1\t1\tr4\tp\tCONDITION-CLEAN\tx\n')
    F, C, CH = ledgers([lp1, lp2])
    pp = os.path.join(d, 'p.out')
    open(pp, 'w').write('  NCN Luby plain: argon cells read 3 of 3 · median p1+p2 400 s · x3 = 1200 s\n'
                        '  NCN Luby salt-diet: argon cells read 3 of 3 · median p1+p2 1000 s · x3 = 3000 s\n'
                        '  NCN AES plain: argon cells read 3 of 3 · median p1+p2 1000 s · x3 = 3000 s\n'
                        '  WCN NTT salt-diet: argon cells read 3 of 3 · median p1+p2 500 s · x3 = 1500 s\n')
    A = argon(pp, 'Luby')
    lines = []
    rc = recut(W, F, C, CH, A, 'Luby', (68, 66, dt.datetime(2026, 12, 1, 10), 2), dt.datetime(2026, 12, 1, 4), 10, out=lines.append)
    txt = '\n'.join(lines)
    check('plain enters 2 of 3 and its median is of the ENTERING cells (300 and 600 -> 450), ratio 450/400', 'entering 2 of 3' in txt and 'median p1+p2 450 s' in txt and 'ratio 1.12' in txt)
    check('salt-diet: the MEDIAN of 2000, 1000, 6000 is 2000 (the mean would be 3000), ratio 2.00', 'median p1+p2 2000 s' in txt and 'ratio 2.00' in txt)
    check('lane pace = median FIRE->CLEAN 3600 + the one IN-CHAIN gap 600 = 4200 s (the 1 h 50 m to another chain is no gap)',
          '= 4200 s per cell' in txt and '3 cells, 1 gaps' in txt)
    check('projection A scales AES plain by the plain ratio and WCN NTT salt-diet by the salt ratio (3000 x 1.125 + 1500 x 2 = 6375 s = 1.8 h)',
          'A (cell wall' in txt and '1.8 h' in txt and 'UNREAD for' not in txt)
    check('pool: 2 points over 2 cells = 1.00 per cell; 6 h to the reset at 4200 s -> 5 cells; 66 - 5 = 61 %, ABOVE the stop',
          '1.00 points per cell' in txt and '5 of 10' in txt and '61.0 %' in txt and 'ABOVE the stop' in txt)
    check('recut rc 0', rc == 0)
    print('neon_recut --selftest: %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


def main():
    if sys.argv[1:] == ['--selftest']:
        return selftest()
    ap = argparse.ArgumentParser()
    ap.add_argument('--walls', required=True); ap.add_argument('--ledgers', nargs='+', required=True)
    ap.add_argument('--price', required=True); ap.add_argument('--problem', default='Luby')
    ap.add_argument('--pool', nargs=4, required=True, metavar=('BEFORE', 'AFTER', 'RESET', 'CELLS'))
    ap.add_argument('--now', required=True); ap.add_argument('--remaining', type=int, required=True)
    a = ap.parse_args()
    F, C, CH = ledgers(a.ledgers)
    pool = (int(a.pool[0]), int(a.pool[1]), ts(a.pool[2]), int(a.pool[3]))
    return recut(walls(a.walls), F, C, CH, argon(a.price, a.problem), a.problem, pool, ts(a.now), a.remaining)


if __name__ == '__main__':
    sys.exit(main())

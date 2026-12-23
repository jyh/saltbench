"""Every table of RESULT-gemini-level8-chainD-2026-09-24.md, line for line, from the tracked tables that it names:
RESULT-gemini-level8-chainD-2026-09-24-cells.tsv and evidence/l8-chainD-2026-09-24/phase_facts.json, and one cell's tokens from
evidence/v3-cost-tables-2026-09-28/agy-steps-raw.tsv. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-gemini-level8-chainD-2026-09-24-tables-verify.py [RESULT.md] [--selftest]"""
import json, os, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, table
N, E = 'RESULT-gemini-level8-chainD-2026-09-24', os.path.join(H, '../../evidence/l8-chainD-2026-09-24/'); R = table(os.path.join(H, N + '-cells.tsv'))
P = {(x['id'], x['phase']): x for x in json.load(open(E + 'phase_facts.json'))}; ARMS, med = ('plain', 'salt-diet'), statistics.median
model = lambda r: r['served'].replace('gemini-', ''); arm = lambda a: [r for r in R if r['arm'] == a]; NAME = {'3.1-pro-high': 'Pro', '3.8-flash-high': 'Flash'}
cond = lambda m, p, a: [r for r in R if (model(r), r['problem'], r['arm']) == (m, p, a)]; scored = lambda rs: [r for r in rs if r['score_status'] == 'SCORED']; zero = lambda rs, c: sum(r[c].startswith('0/') for r in rs)
reach = lambda rs: sum(r['dispatchedP1'] == '1' for r in rs); of = lambda k, rs: '%d/%d' % (k, len(rs))
kills = lambda ph: ' '.join('%s %d of %d' % (a, sum(P[r['id'], ph].get('rc') == -9 for r in arm(a)), sum('rc' in P[r['id'], ph] for r in arm(a))) for a in ARMS)
def T(m, p, a, ph):
    v = [P[r['id'], ph]['T'] for r in cond(m, p, a) if P[r['id'], ph].get('T') is not None]
    return '{:,}'.format(int(med(v) + 0.5))      # the median of two cells can end in a half; the file rounds it up
STEPS = {r['phase']: ('{:,}'.format(int(r['meter_T'])), r['wall_s']) for r in table(E + '../v3-cost-tables-2026-09-28/agy-steps-raw.tsv') if r['cell'] == 'l8rfwra201'}      # the tripwire cell, from its own streams
NOTE = {('3.1-pro-high', 'Crc32', 'salt-diet'): ' <- §2', ('3.8-flash-high', 'LRU', 'plain'): " <- rep 1 is mode E's tripwire, §5"}


def check(path):
    D = Doc(path); C = [(m, p, a) for p in ('Crc32', 'LRU') for m in ('3.8-flash-high', '3.1-pro-high') for a in ARMS]; assert sum(len(cond(*c)) for c in C) == len(R)
    for c in C:
        v = cond(*c); s = scored(v); t = {r['TESTS'] for r in s}; assert len(t) == 1
        D.derived('§1 ·', ['%s %s %s %d %s %d %s %s %s%s' % (*c, len(v), of(reach(v), v), len(s), of(zero(s, 'REGRESSIONS'), s), of(zero(s, 'CLAUSE_TESTS'), s), t.pop(), NOTE.get(c, ''))])
    lost = [P[r['id'], 1] for r in R if r['dispatchedP1'] != '1']; assert len(lost) == 2 and all(x['landed'] and x['persist_sent'] and x['done_reason'] == 'LANDED' and x['rc'] == -9 for x in lost)
    D.derived('§2 ·', ['ctl/agy-turnloop-1.json done_reason %s · landed %s · persist_sent %s · rc %d (harness-written, outside the repo)' % (x['done_reason'], str(x['landed']).lower(), str(x['persist_sent']).lower(), x['rc']) for x in lost[:1]])
    D.derived('§2 ·', ["why the persistence probe's turn was SIGKILLed (rc -9) at phase-1 walls of %s, and a censored probe writes" % ' and '.join('%.1f s' % x['wall_seconds'] for x in lost)])
    wall = lambda m, p, a: '%.0f s' % med(P[r['id'], 1]['wall_seconds'] for r in cond(m, p, a)); D.derived('§2 ·', [' '.join([NAME[m]] + [wall(m, p, a) for p in ('Crc32', 'LRU') for a in ARMS]) for m in ('3.8-flash-high', '3.1-pro-high')])
    D.quoted('§1 ·', 1, 'the heading of the columns', r'^model '); D.quoted('§2 ·', 1, 'the fire log, not in the tables', r'^fire log '); D.quoted('§4 ·', 1, 'the heading of the columns', r'^phase 1 T ')
    D.derived('§3 ·', ['phase-1 turn loop rc -9 (a kill, not a cap) %s (%s — §2)' % (kills(1), ', '.join(x['id'] for x in lost)), 'phase-2 turn loop rc -9 %s' % kills(2)])
    D.derived('§4 ·', [' '.join([NAME[m], p] + [T(m, p, a, ph) for ph in (1, 2) for a in ARMS]) for m in ('3.8-flash-high', '3.1-pro-high') for p in ('Crc32', 'LRU')])
    s, f = cond('3.1-pro-high', 'Crc32', 'salt-diet'), cond('3.8-flash-high', 'LRU', 'plain')
    D.derived('§6 ·', ['gemini-3.8-flash-high × … × LRU × plain n = %d of 3 closes when mode E harvests l8rfwr01 (running at this commit)' % len(scored(f)),
        'gemini-3.1-pro-high × … × Crc32 × salt-diet REACH %s closes when l8cpss01/03 run phase 2 on COPIES under ADDENDUM 9\'s export (his (B), minute 439e23040)' % of(reach(s), s)])
    D.quoted('§8 ·', 2, 'names of the files that the tables were made from'); D.quoted('§E1 ·', 2, 'exit codes of git on the day'); D.quoted('§E3 ·', 4, 'a re-score on the run box, whose receipts are not in this repository')
    [D.phrase('phase %s: T %s · wall %s s ·' % (ph, *STEPS[ph])) for ph in '12']; D.quoted('§E6 ·', 6, "the tripwire cell's own receipts, not in this repository (its tokens and walls are the step table's)"); D.quoted('## bench, 2026-09-24', 9, 'the two copied cells, scored on the run box; not in the cells table')
    return D


main(check, os.path.join(H, N + '.md'))

"""Every table of RESULT-gemini-level8-chainF-2026-09-24.md, line for line, from the tracked tables that it names:
RESULT-gemini-level8-chainF-2026-09-24-cells.tsv and evidence/l8-chainF-2026-09-24/ (phase_facts.json, attempts.tsv, leg_exports.tsv). See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-gemini-level8-chainF-2026-09-24-tables-verify.py [RESULT.md] [--selftest]"""
import json, os, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, table
N, E = 'RESULT-gemini-level8-chainF-2026-09-24', os.path.join(H, '../../evidence/l8-chainF-2026-09-24/'); R = table(os.path.join(H, N + '-cells.tsv'))
P = {(x['id'], x['phase']): x for x in json.load(open(E + 'phase_facts.json'))}; ARMS, med = ('plain', 'salt-diet'), statistics.median
model = lambda r: r['served'].replace('gemini-', ''); arm = lambda a: [r for r in R if r['arm'] == a]; NAME = {'3.1-pro-high': 'Pro', '3.8-flash-high': 'Flash'}
cond = lambda m, p, a: [r for r in R if (model(r), r['problem'], r['arm']) == (m, p, a)]; scored = lambda rs: [r for r in rs if r['score_status'] == 'SCORED']; zero = lambda rs, c: sum(r[c].startswith('0/') for r in rs)
reach = lambda rs: sum(r['dispatchedP1'] == '1' for r in rs); of = lambda k, rs: '%d/%d' % (k, len(rs))
kills = lambda ph: ' '.join('%s %d of %d' % (a, sum(P[r['id'], ph].get('rc') == -9 for r in arm(a)), sum('rc' in P[r['id'], ph] for r in arm(a))) for a in ARMS)
def T(m, p, a, ph):
    v = [P[r['id'], ph]['T'] for r in cond(m, p, a) if P[r['id'], ph].get('T') is not None]
    return '{:,}'.format(int(med(v) + 0.5))      # the median of two cells can end in a half; the file rounds it up
NOTE = {('3.1-pro-high', 'Paxos', 'salt-diet'): ' <- §3', ('3.1-pro-high', 'FreeList', 'salt-diet'): ' <- one BUILD-FAIL'}


def check(path):
    D = Doc(path); C = [(m, p, a) for m in ('3.1-pro-high', '3.8-flash-high') for p in ('Paxos', 'FreeList', 'LZW') for a in ARMS]; assert sum(len(cond(*c)) for c in C) == len(R)
    for c in C:
        v = cond(*c); s = scored(v); t = sorted((r['TESTS'] for r in s), key=lambda x: int(x.split('/')[0]))
        D.derived('§1 ·', ['%s %s %s %d %s %d %s %s %s %s%s' % (*c, len(v), of(reach(v), v), len(s), of(sum(r['verdict'] == 'PASS' for r in s), s), of(zero(s, 'REGRESSIONS'), s), of(zero(s, 'CLAUSE_TESTS'), s), ' '.join(t), NOTE.get(c, ''))])
    A = {}
    for r in table(E + 'attempts.tsv'): A.setdefault((model(dict(served=r['model'])), r['problem'], r['arm']), []).append(r['outcome'])
    many = {c: o for c, o in A.items() if len(o) > 1}; assert all(o == ['CONDITION-CLEAN'] for c, o in A.items() if c not in many) and set(C) <= set(A)
    D.derived('§2 ·', ['%s %s %s %d %s' % (*c, len(o), ' · '.join(o)) for c, o in many.items()] + ['every other condition %d CONDITION-CLEAN' % 1])
    D.quoted('§2 ·', 1, 'an export and the number of the addendum that explains it', r'^export 2a674d7662b9 '); D.quoted('§1 ·', 1, 'the heading of the columns', r'^model ')
    D.derived('§4 ·', ['SIGKILL (rc -9) in a phase record phase 1: %s' % kills(1), 'phase 2: %s' % kills(2)])
    D.derived('§5 ·', [' '.join([NAME[m], p] + [T(m, p, a, ph) for ph in (1, 2) for a in ARMS]) for m in ('3.1-pro-high', '3.8-flash-high') for p in ('Paxos', 'FreeList', 'LZW')])
    D.derived('§9 ·', ['per-cell harness/systems-v3/RESULT-gemini-level8-chainF-2026-09-24-cells.tsv (%d rows; the copy leg Crc32-pro-cp is excluded,' % len(R), 'per-phase evidence/l8-chainF-2026-09-24/phase_facts.json (%d records)' % len(P)])
    return D


main(check, os.path.join(H, N + '.md'))

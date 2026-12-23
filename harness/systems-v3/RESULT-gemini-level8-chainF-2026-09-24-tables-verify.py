"""Every table of RESULT-gemini-level8-chainF-2026-09-24.md, line for line, from the tracked tables that it names:
RESULT-gemini-level8-chainF-2026-09-24-cells.tsv and evidence/l8-chainF-2026-09-24/ (phase_facts.json, attempts.tsv, leg_exports.tsv). See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-gemini-level8-chainF-2026-09-24-tables-verify.py [RESULT.md] [--selftest]"""
import json, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, main, spelt, table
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
    lines = []
    for c in C:
        v = cond(*c); s = scored(v); t = sorted((r['TESTS'] for r in s), key=lambda x: int(x.split('/')[0]))
        lines.append('%s %s %s %d %s %d %s %s %s %s%s' % (*c, len(v), of(reach(v), v), len(s), of(sum(r['verdict'] == 'PASS' for r in s), s), of(zero(s, 'REGRESSIONS'), s), of(zero(s, 'CLAUSE_TESTS'), s), ' '.join(t), NOTE.get(c, '')))
    D.derived('§1 ·', lines, 'model × problem × arm fired REACH scored FULL PASS V1 (REGRESSIONS 0) V2 (CLAUSE_TESTS 0) TESTS (per cell)')
    A = {}
    for r in table(E + 'attempts.tsv'): A.setdefault((model(dict(served=r['model'])), r['problem'], r['arm']), []).append(r['outcome'])
    many = {c: o for c, o in A.items() if len(o) > 1}; assert all(o == ['CONDITION-CLEAN'] for c, o in A.items() if c not in many) and set(C) <= set(A)
    D.derived('§2 ·', ['%s %s %s %d %s' % (*c, len(o), ' · '.join(o)) for c, o in many.items()] + ['every other condition %d CONDITION-CLEAN' % 1], 'condition attempts outcome of each, in fire order (attempts.tsv)')
    X = {r['leg']: r for r in table(E + 'leg_exports.tsv') if r['leg'] != 'Crc32-pro-cp'}; assert all(r['ran_on'] == r['scored_on'] and r['verdict'] == 'OK' for r in X.values())
    place = lambda l: (('Paxos', 'FreeList', 'LZW').index(l.split('-')[0]), ('pro', 'flash').index(l.split('-')[1])); legs = lambda sha: ' · '.join(sorted((l for l in X if X[l]['ran_on'] == sha), key=place))
    WHY = {'2a674d7662b9': " (ADDENDUM 11 §A11.3: the delta is the lane remote's treekill and its selftest fixtures only)"}; D.derived('§2 ·', ['export %s %s%s' % (s, legs(s), WHY.get(s, '')) for s in ('2e342dcc02d1', '2a674d7662b9')]); assert len({r['ran_on'] for r in X.values()}) == 2
    D.derived('§4 ·', ['SIGKILL (rc -9) in a phase record phase 1: %s' % kills(1), 'phase 2: %s' % kills(2)])
    D.derived('§5 ·', [' '.join([NAME[m], p] + [T(m, p, a, ph) for ph in (1, 2) for a in ARMS]) for m in ('3.1-pro-high', '3.8-flash-high') for p in ('Paxos', 'FreeList', 'LZW')], 'model problem p1 plain p1 salt-diet p2 plain p2 salt-diet')
    D.derived('§9 ·', ['per-cell harness/systems-v3/RESULT-gemini-level8-chainF-2026-09-24-cells.tsv (%d rows; the copy leg Crc32-pro-cp is excluded,' % len(R), 'it is ADDENDUM A of the chain-D result)', 'per-phase evidence/l8-chainF-2026-09-24/phase_facts.json (%d records)' % len(P)])
    D.quoted('§9 ·', 4, 'names of files, and the times in the end markers of the run', '53705ab6f51f')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23
    # the numbers that the headings have in words
    D.heading('ran in three lanes', 'the start of the chain, from logs of the run box'); D.heading('%s cells reached the limit of a turn' % spelt(int(re.search(r'turns in (\d+) cells', reason_notes.say_chain_f()[0])[1])).capitalize())
    return D


main(check, os.path.join(H, N + '.md'), '5fda9019cf4a', 'd49f70729c74')

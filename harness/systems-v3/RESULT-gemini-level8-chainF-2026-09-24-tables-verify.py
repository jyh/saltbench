"""Every table of RESULT-gemini-level8-chainF-2026-09-24.md, line for line, from the tracked tables that it names:
RESULT-gemini-level8-chainF-2026-09-24-cells.tsv and evidence/l8-chainF-2026-09-24/ (phase_facts.json, attempts.tsv, leg_exports.tsv); the sentences that count also from the census of rc 3, the freeze (section M1) and,
by way of reason_notes.py, the tables of its notes. See result_blocks.py for what this sees and what it does not.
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
    reason_notes.stand(D, reason_notes.V + N + '.md#2'); [D.phrase(s) for s in reason_notes.tmp_claude(N)]      # NOTE 2, and the addendum on /tmp/claude
    # the sentences
    say, S, L = D.phrase, 'salt-diet', 'plain'; full = lambda rs: sum(r['verdict'] == 'PASS' for r in rs); whole = reason_notes.level8(); each, = {len(cond(*c)) for c in C}; fl = lambda p, a: cond('3.8-flash-high', p, a); assert all(reach(cond(*c)) == len(scored(cond(*c))) == each for c in C)
    say('**%d conditions · %d cells · %d reached phase 2 · %d scored · %d FULL PASS.**' % (len(C), len(R), reach(R), len(scored(R)), full(R))); say("halves of level 8's %s conditions (§M1). With chain D's %s (" % (spelt(whole), spelt(whole - len(C)))); say('all %s are now at n = %d reached and scored.' % (spelt(whole), each)); say('⛔ **n = %d PER CONDITION, AND' % each)
    six = fl('Paxos', L) + fl('Paxos', S); assert len({r['payloadsha'] for r in six}) == 1; say('is Flash × Paxos, where plain is %s and salt-diet is %s, all %s on one interface.' % (of(full(fl('Paxos', L)), fl('Paxos', L)), of(full(fl('Paxos', S)), fl('Paxos', S)), spelt(len(six))))
    say('the same arm is %s on Flash × FreeList, where plain is %s.' % tuple(of(full(fl('FreeList', a)), fl('FreeList', a)) for a in (S, L))); lzw = [c for c in C if c[1] == 'LZW']; top, = {of(full(cond(*c)), cond(*c)) for c in lzw}; say('the %s LZW conditions (all %s) say nothing' % (spelt(len(lzw)), top))
    say('**%s conditions needed more than one attempt;' % spelt(len(many)).capitalize()); when = sorted(int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) for r in table(E + 'attempts.tsv') if r['outcome'] == 'DISCARDED' for m in [re.search(r'DISCARDED-503-2026-09-25T(\d\d):(\d\d):(\d\d)Z', r['detail'])]); assert len(when) == 3; say('in the paxos and freelist lanes within %d s, each discarding' % (when[-1] - when[0]))
    cut, = [r for r in R if P[r['id'], 2]['rc'] == -9]; one_, = [r for r in R if P[r['id'], 1]['rc'] == -9]; say('**`%s` (Pro × Paxos × salt-diet) is a FAIL at TESTS %s.**' % (cut['id'], cut['TESTS'])); assert cut in cond('3.1-pro-high', 'Paxos', S) and cut['verdict'] == 'FAIL'; say('phase 2 `rc` -9 after %.1f s)' % P[cut['id'], 2]['wall_seconds'])
    passed, = [r['id'] for r in cond('3.1-pro-high', 'Paxos', S) if r['verdict'] == 'PASS']; say("the condition's one PASS is `%s`." % passed); say('The two are `%s` phase 1 and `%s` phase 2 (§3). Every other phase record ended `rc` 0 with done_reason LANDED.' % (one_['id'], cut['id'])); assert all(x['rc'] == 0 and x['done_reason'] == 'LANDED' for k, x in P.items() if k not in ((one_['id'], 1), (cut['id'], 2)))
    caps, = {r['p2_caps'] for r in R}; cap = {k: int(v.rstrip('s')) for k, v in (x.split(':') for x in caps.split(','))}; most = lambda x: max(v[x] for v in P.values()); assert most('turns_sent') < cap['max_turns'] and most('wall_seconds') < cap['max_wall'] and cap['print_timeout'] == reason_notes.LIMIT
    say('the largest turn count in `phase_facts.json` is %d against `max_turns` %d, and the largest wall is %.1f s against `max_wall` %d.' % (most('turns_sent'), cap['max_turns'], most('wall_seconds'), cap['max_wall'])); say('registers four: {} turns, {:,} s for a phase, {:,} s for a turn'.format(cap['max_turns'], cap['max_wall'], cap['print_timeout'])); say('(%d s for the probe, by' % cap['persist_timeout']); say('The limit of {:,} s ended'.format(cap['print_timeout']))
    mid = lambda m, p, a, ph: med(P[r['id'], ph]['T'] for r in cond(m, p, a)); assert all(mid(m, p, S, ph) > mid(m, p, L, ph) for m, p, _ in C for ph in (1, 2)); say("**Salt-diet's median T exceeds plain's in every condition and both phases.**")
    blank, = [r['id'] for r in R if r['declared_after_P1'] != 'declared-after-P1=yes']; say('is UNREAD for `%s` alone' % blank); say("**%s conditions move OWED → DONE**, each at %d of %d reached and scored. They are the census's %s mode-F rows." % (spelt(len(C)).capitalize(), each, each, spelt(len(C)))); say('n = %d, %s models, %s problems, and the arms go opposite ways' % (each, spelt(len(NAME)), spelt(len({c[1] for c in C}))))
    # ADDENDUM A: the seconds from the two stamps beside each, the class from the census of rc 3
    for k, a, b in re.findall(r'(\d+) s \((\d\d:\d\d:\d\d)Z → (\d\d:\d\d:\d\d)Z\)', D.flat): secs = lambda s: sum(int(x) * y for x, y in zip(s.split(':'), (3600, 60, 1))); say('%d s (%sZ → %sZ)' % (secs(b) - secs(a), a, b))
    pf = cond('3.1-pro-high', 'FreeList', S); late, = [r for r in table(os.path.join(H, '../../evidence/rc3-census-2026-09-30/census.tsv')) if r['cell'] == 'l8fpsr03']; say('Read it as **%s %s**' % (late['class'], late['tests'])); assert pf[2]['id'] == 'l8fpsr03' and pf[2]['verdict'] == 'BUILD-FAIL'
    say('FULL PASS stays %s for 3.1-pro-high × FreeList × salt-diet, §1\'s %d of %d is' % (of(full(pf), pf), full(R), len(R))); say('is `TIMEOUT %s`.' % ' · '.join(sorted(r['TESTS'] for r in pf)))
    D.heading('ran in three lanes', 'the start of the chain, from logs of the run box'); D.heading('%s cells reached the limit of a turn' % spelt(int(re.search(r'turns in (\d+) cells', reason_notes.say_chain_f()[0])[1])).capitalize())
    return D


main(check, os.path.join(H, N + '.md'), '5fda9019cf4a', 'fa58d51181a0')

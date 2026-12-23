#!/usr/bin/env python3
"""reason_notes.py [--check FILE... | --selftest]: the figures of the errata of 2026-12-23 on REASONS that a result gives and its tables do not show.

A reader for the paper held the reasons of the published results against their tables. The errata and notes that came of it have their figures from here: say(FILE) gives the
sentences, block(FILE) the lines of a code block, each made from tracked tables. The RESULT-*-tables-verify.py files take them from here for the results that they check.

  reason_notes.py                   prints them all
  reason_notes.py --check FILE...   for a file without such a checker: its erratum stands in it once, under its own heading; every sentence of say() stands in it once; and its words are
                                    the published ones (PIN). Of the rest of that file nothing is compared. No FILE: all of them
  reason_notes.py --selftest        each figure of each sentence changed, a word more, the erratum gone or there twice: each has to be red

WHAT IT DOES NOT SEE: whether a reason is the right one. It says that the figures under it are those of the tables."""
import collections, csv, hashlib, json, math, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
ARMS, CLAUDE = ('plain', 'salt-diet'), 'evidence/claude-lane-blocks-2026-09-21/'
big, norm = '{:,}'.format, lambda s: ' '.join(s.split())
PRO, FLASH = 'gemini-3.1-pro-high', 'gemini-3.8-flash-high'


def table(path):
    with open(os.path.join(REPO, path), encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def text(path):
    with open(os.path.join(REPO, path), encoding='utf-8') as f:
        return f.read()


def one(rows):
    """the one value that every row has"""
    got = set(rows); assert len(got) == 1, got
    return got.pop()


def turns():
    """by phase of record of the Gemini lane: its turns in seconds, the seconds without a step before the end of each, the commands still open at the end, and whether the turn loop ended it"""
    out = collections.defaultdict(list)
    for r in table('evidence/agy-held-turns-2026-12-23/turns.tsv'):
        out[r['cell'], r['phase']].append((int(r['turn_s']), int(r['silent_s']), int(r['commands_open']), r['ended_by'] == 'end'))
    return out


def of_record():
    """stage 3's cells of record that ran, with their walls. The table of its result has the re-run of the Crc32 control (`s3cpb`) in the place of the three cells that are of record"""
    R = {r['cell']: r for r in table('harness/systems-v3/RESULT-stage3-cells-2026-09-12.tsv') if r['tests'] != 'UNFIRED'}; again = {c for c in R if c.startswith('s3cpb')}; first = [r for r in level1() if re.fullmatch(r's3cp\d+', r[0])]; assert len(again) == len(first) == 3
    return {**{c: r for c, r in R.items() if c not in again}, **{r[0]: {'cell': r[0], 'arm': r[1], 'wall_s': round(float(r[5])), 'landed': str(r[8] == 'LANDED')} for r in first}}


def level1():
    """the rows of stage 3 in the table of level 1, cell by cell"""
    return [[x.strip().strip('`') for x in l.split('|')[1:-1]] for l in text('harness/systems-v3/RESULT-per-cell-table-levels-1-and-4-2026-09-14.md').split('\n') if l.startswith('| `s3')]


def stage3():
    R = of_record(); T = turns(); F = table('evidence/token-refusals-2026-12-23/refusals.tsv')
    hit = {r['cell']: r for r in F if r['refusals'] != '0'}; assert {(r['cell'], r['phase']) for r in F} == set(T) and set(hit) == {c for c, r in R.items() if r['landed'] != 'True'} and all(R[c]['arm'].startswith('salt-diet') for c in hit)
    assert all((r['stderr'] != '0') == (r['cell'] in hit) for r in F)
    here = [r for r in F if r['root'].startswith('cells-s3-')]; assert {r['cell'] for r in here} == set(R); later = [r for r in F if r not in here]; assert one(r['allowed'] for r in here) == 'no' and one(r['allowed'] for r in later) == 'yes' and not any(r['refusals'] != '0' for r in later)
    return R, T, hit, here, later


def walls(R, arm, cells=None):
    w = [int(r['wall_s']) for c, r in R.items() if r['arm'].split('+')[0] == arm and (cells is None or c in cells)]
    return len(w), min(w), max(w)


def block_stage3():
    R, T, hit, _, _ = stage3(); out = ['cell wall first refusal from there to the last one its turns, in seconds commands still open']
    for c in sorted(hit):
        a, b = int(hit[c]['first_s']), int(hit[c]['last_s']); t = T[c, '1']
        out.append('%s %s s at %s s %s s %s %d' % (c, big(int(R[c]['wall_s'])), big(a), big(b - a), ' · '.join(big(x[0]) for x in t), t[-1][2]))
    return out


def say_stage3():
    R, T, hit, here, later = stage3(); first = min(int(h['first_s']) for h in hit.values()); long = [k for k in {(r['cell'], r['phase']) for r in later} if sum(x[0] for x in T[k]) > first]
    ended = {c for c in R if c not in hit}; assert max(int(R[c]['wall_s']) for c in ended) < first; p, q = walls(R, 'plain'), walls(R, 'salt-diet', ended); held = T['s3ft02', '1']; k = 2
    assert held[k][2] and not any(x[2] for c in hit if c != 's3ft02' for x in T[c, '1']); quiet = int(hit['s3ft02']['first_s']) - (sum(x[0] for x in held[:k + 1]) - held[k][1])
    return ['The fence of the %d phases of record of this stage did not let the client reach the address that gives a new token; the fence of the %d phases of the later levels does.' % (len(here), len(later)),
            '%d of those %d ran for more than %s s, and none was refused a token.' % (len(long), len(later), big(first)),
            'nothing in `s3ft02` had taken a step for about %s s when the first refusal came' % big(round(quiet, -2)),
            'All %d cells that were still running %s s after their start were refused, and none of the %d that had ended by then; the longest of these ran %s s.' % (len(hit), big(first), len(ended), big(max(int(R[c]['wall_s']) for c in ended))),
            'The %d cells of the control ran %d to %d s, and the %d treated cells that landed %d to %s s' % (*p, *q[:2], big(q[2]))]


def say_refusals():
    F = table('evidence/token-refusals-2026-12-23/refusals.tsv'); T = turns(); hit = sorted((r for r in F if r['refusals'] != '0'), key=lambda r: r['cell']); on = [r for r in F if r['failed'] != '0' and r['refusals'] == '0']; assert len(on) == 5 and len(F) == len(T)
    past = {(r['cell'], r['phase']): int(r['log_s']) - sum(x[0] for x in T[r['cell'], r['phase']]) for r in on}; short = sorted(k for k in past if past[k] < 1800); far = sorted(past[k] for k in past if k not in short); first = sorted({int(r['first_s']) for r in hit})
    assert len({past[k] for k in short}) == 1 and max(int(r['log_s']) - sum(x[0] for x in T[r['cell'], r['phase']]) for r in hit) < 10
    return ['of the %d phases of record the token endpoint refused the client: %s' % (len(F), ', '.join('`%s`' % r['cell'] for r in hit[:-1]) + ' and `%s`' % hit[-1]['cell']), 'each for the first time %s or %s s after its start' % tuple(map(big, first)),
            'the client lived on without a network, for %s s in %d of them and for %s and %s s in the other %d' % (big(past[short[0]]), len(short), *map(big, far), len(far))]



def say_lzw():
    O = table('evidence/token-refusals-2026-12-23/others.tsv'); assert {r['allowed'] for r in O} == {'no'} and 'yes' not in {r['landed'] for r in O}; ran = [r for r in O if int(r['log_s'])]; dead = [r for r in O if r not in ran]
    ended = [r for r in ran if int(r['last_s']) <= int(r['ran_s'])]; after = [r for r in ran if int(r['first_s']) > int(r['ran_s'])]; assert [r['cell'] for r in ended] == ['s2st02', 's2sf01'] and [r['cell'] for r in after] == ['s2sr02'] == [r['cell'] for r in O if r['landed'] == '-']; third, = after
    return ['%s ran for %s and %s s, and were refused for the first time %d s or less before they ended' % (' and '.join('`%s`' % r['cell'] for r in ended), *(big(int(r['ran_s'])) for r in ended), max(int(r['ran_s']) - int(r['first_s']) for r in ended)),
            '`%s` had been stopped %s s after its start; its client lived on alone, and was refused for the first time at %s s' % (third['cell'], big(int(third['ran_s'])), big(int(third['first_s']))),
            '%d more clients of those days were refused in their first second (%s)' % (len(dead), ', '.join('`%s`' % r['cell'] for r in dead))]


def say_ss(here='this block'):
    R, G = table(CLAUDE + 'blockSS-cells.tsv'), table(CLAUDE + 'blockSG-cells.tsv'); cut = lambda rows: [r for r in rows if r['capped'].lower() == 'yes']; good = lambda rows: sum(r['suite'] == 'PASS' for r in rows)
    assert {r['arm'] for r in cut(R) + cut(G)} == {'salt-diet'} and one(r['cap'] for r in R + G) == '37.21' and good(cut(R)) == 0
    return ['In %s the cap stopped %d cells, both salt-diet, and neither passes its suite.' % (here, len(cut(R))), 'In block SG it stopped %d, all salt-diet, and %d of them pass.' % (len(cut(G)), good(cut(G))),
            'no cell of either block ran under another cap than $%s' % one(r['cap'] for r in R + G)]


def lost_sc():
    """the six cells of block SC that never reached phase 2, from the notes above its table: their suites"""
    got = re.findall(r'^# EXCLUDED\t(\w+)\tREACH loss.*? was (PASS|FAIL) \d+/\d+', text(CLAUDE + 'blockSC-cells.tsv'), re.M); assert len(got) == len(dict(got)) == 6 and all(c[4:6] in ('fs', 'ps') for c, _ in got)
    return dict(got)


def say_sc():
    R, lost = table(CLAUDE + 'blockSC-cells.tsv'), lost_sc(); n = {a: [r['p1_suite'] == 'PASS' for r in R if r['arm'] == a] for a in ARMS}; more = sum(v == 'PASS' for v in lost.values()); whole = {'plain': (sum(n['plain']), len(n['plain'])), 'salt-diet': (sum(n['salt-diet']) + more, len(n['salt-diet']) + len(lost))}
    assert whole['plain'] == whole['salt-diet']; c2 = float(one(r['p2_cap'] for r in R)); over = sorted(r['cell'] for r in R if float(r['p1_COST']) > c2)
    return ['Over all %d cells the first phase passes its suite in %d of %d in each arm.' % (sum(w[1] for w in whole.values()), *whole['plain']),
            'Over the %d cells that the table holds it is %d of %d for salt-diet against %d of %d for plain' % (len(R), sum(n['salt-diet']), len(n['salt-diet']), sum(n['plain']), len(n['plain'])),
            '%d of the %d cells that the cap took out fail their suite' % (len(lost) - more, len(lost)), 'No first phase of this block ran under another cap than $%s.' % one(r['p1_cap'] for r in R),
            'a cell that has spent more than $%.2f in its first phase is cut at the first reading of its second, as %s were' % (c2, ' and '.join('`%s`' % c for c in over))]


def say_sb():
    R = table('harness/systems-v3/RESULT-claude-blockSB-2026-09-19-cells.tsv'); P = ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'); cost = lambda p, a: sum(float(r['final_COST']) for r in R if r['problem'] == p and r['arm'] == a)
    cut = collections.Counter(r['problem'] for r in R if r['capped'].lower() == 'yes'); free = [p for p in P if not cut[p]]; assert one(cut.values()) == 2 and {r['run_state'] for r in R if r['problem'] in free} == {'ENDED: LANDED'}
    return ['The cap stopped %s.' % ' and '.join('two cells of %s' % p for p in P if cut[p]), 'No cell of %s, %s or %s met it, and every one of them landed' % tuple(free), ', '.join('%.2fx for %s' % (cost(p, 'salt-diet') / cost(p, 'plain'), p) for p in free)]


FLOOR = lambda sd: math.exp(sd * math.sqrt(2 * 7.8489 / 3))      # PREDICTIONS-HC-stage1-2026-09-13.md, section 2: exp(sd * sqrt(2k/n)), k = 7.8489, n = 3


def premiums():
    """the premiums of matrix #1 as its result prints them, and readings A and B of the top-up"""
    M, N = text('harness/systems-v3/RESULT-matrix-opus-1-2026-09-08.md'), text('harness/systems-v3/RESULT-n3-topup-2026-09-09.md')
    own = {p: float(x) for p, x in re.findall(r'(\w+) (\d\.\d{4})x', re.search(r'^    (Crc32 1\.\d{4}x · .*)$', M, re.M)[1])}; assert len(own) == 5
    lru = re.search(r'^  LRU +(\d\.\d{4}) -> (\d\.\d{4})', N, re.M); return own, float(lru[1]), float(lru[2])


def say_matrix():
    own, a, b = premiums(); M = text('harness/systems-v3/RESULT-matrix-opus-1-2026-09-08.md'); H1 = text('harness/systems-v3/PREDICTIONS-HC-stage1-2026-09-13.md'); reg, told = float(re.search(r'sd\(ln cost\) = (0\.\d+)`, `k = 7\.8489`', H1)[1]), re.search(r'At n = 3 the floor is (\d\.\d{4})×', H1)[1]
    ran = float(re.search(r'pooled sd finished at \*\*(0\.\d+)\*\*', M)[1]); assert abs(FLOOR(reg) - float(told)) < 1e-4; low = sorted(p for p in own if own[p] < FLOOR(reg)); assert low == sorted(p for p in own if own[p] < FLOOR(ran)) == ['Crc32', 'LRU', 'LZW'] and max(a, b) < FLOOR(ran)
    return ['LRU is below the floor too, at %.4fx here and at %.4fx and %.4fx after the top-up: three of the five are.' % (own['LRU'], a, b), 'The registered sd, %.5f, is %.2f times the %.4f of the run.' % (reg, reg / ran, ran),
            'With the sd of the run the floor would be %.2fx and not %sx, and the same three problems would be below it.' % (FLOOR(ran), told)] + say_n3()


def say_n3():
    S = text('harness/systems-v3/RESULT-statement-arm-2026-09-09.md'); m = re.search(r'^  Crc32 +(\d\.\d{4})x +(\d\.\d{4})x', S, re.M); _, _, b = premiums(); assert abs(1 - float(m[1])) < abs(1 - b)
    return ['The statement arm, whose result came later on the same day, has %sx for Crc32, which is nearer to 1.0 than %.4fx.' % (m[1], b)]


def share(model=None):
    """per arm: the tokens of sub-agents that the meter did not see, in percent of what it saw"""
    served = {r['cell']: r['served'] for r in table('evidence/v3-cost-tables-2026-09-28/agy-steps-raw.tsv')}; rows = table('evidence/o57-agy-subagent-unmetered-2026-10-13/unmetered2.out'); assert all(r['cell'] in served for r in rows)
    pick = lambda a, c: sum(int(r[c]) for r in rows if r['arm'] == a and model in (None, served[r['cell']])); return {a: '%.1f' % (100 * pick(a, 'subT') / pick(a, 'meterT')) for a in ARMS}


def moved():
    """the salt-diet to plain ratios of the two Gemini models, greenfield (T4), before and after the re-meter: how many rose, stood, and are bounds only"""
    def ratios(path):
        part = re.search(r'^## T4 .*?(?=^### )', text(path), re.M | re.S)[0]
        return {(c[0], c[1], k): c[2 + k] for l in part.split('\n') if l.startswith('| gemini-3') for c in [[x.strip() for x in l.split('|')[1:-1]]] for k in range(3) if c[2 + k] != '—'}
    old, new = ratios('harness/systems-v3/RESULT-descriptive-tables-v2-2026-09-27.md'), ratios('harness/systems-v3/RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md'); assert set(old) == set(new)
    v = lambda s: float(s.replace('≥', '')); n = collections.Counter('bounds' if 'bounds' in new[k] else (v(new[k]) > v(old[k])) - (v(new[k]) < v(old[k])) for k in old); assert not n[-1]
    return len(old), n[1], n[0], n['bounds']


def say_share():
    return ['By model it is %s %% for `%s` and %s %% for `%s`; %s %% is the two together.' % (share(PRO)['salt-diet'], PRO, share(FLASH)['salt-diet'], FLASH, share()['salt-diet']),
            'Of the %d greenfield ratios that were metered again %d rose, %d stand where they were, and %d are now printed as bounds only; none fell' % moved()]


def say_cost():
    r, = [r for r in table('evidence/level6-cells-2026-12-22/cells.tsv') if r['cell'] == 'l6vgfs02']; assert (r['landed'], r['commands_run'], r['solution_is']) == ('False', '0', 'start')
    Z = text('harness/systems-v3/AMENDMENT-ZF-gemini4-argon-2026-10-13.md'); assert re.search(r'the 4 wedged cells: l6vgfs02 ', Z) and 'The cause of the wedge is UNMEASURED' in Z
    return say_share() + ['The meter of `l6vgfs02` holds %s output tokens, so its model did answer something.' % big(int(r['output_tokens']))]


def say_p1():
    rows = [[x.strip().strip('`') for x in l.split('|')[1:-1]] for l in text('harness/systems-v3/RESULT-per-cell-table-levels-1-and-4-2026-09-14.md').split('\n') if l.startswith('| `s3')]
    rows = [r for r in rows if r[3] != 'v2' and 'topup' not in r[3]]; assert len(rows) == 42; never = {a: [r[0] for r in rows if r[1] == a and r[5] == '-'] for a in ARMS}; w = {a: sorted(float(r[5]) for r in rows if r[1] == a and r[5] != '-') for a in ARMS}
    out = [r[0] for r in rows if 'TURN-TIMEOUT' in r]; assert sorted(out) == sorted(stage3()[2]) and {r[1] for r in rows if r[0] in out} == {'salt-diet'} and sorted(float(r[5]) for r in rows if r[0] in out) == w['salt-diet'][-len(out):]
    L = text('harness/systems-v3/RESULT-agy-lzw-statement-2026-09-11.md'); assert re.search(r'^  wall seconds / cell  738 · 747 · 798   3635 \.\. 13700 ', L, re.M); tick = lambda c: ', '.join('`%s`' % x for x in c)
    return ['Of the %d cells that never fired %d are plain (%s) and %d is salt-diet (%s).' % (sum(map(len, never.values())), len(never['plain']), tick(never['plain']), len(never['salt-diet']), tick(never['salt-diet'])), *say_walls(),
            'The %d cells that ran and did not land are the %d longest of the %d that ran in their arm' % (len(out), len(out), len(w['salt-diet']))]


def say_level5():
    F = text('harness/systems-v3/RESULT-gemini-flash-level5-2026-09-15.md').split('\n## 3 ')[0]; R = {m[1]: m for m in re.finditer(r'^(l5\w+) +\S+ +(plain|salt-diet) +(\d) +(\d) +(\d+) +(\d+) +([\d,]+) +(\d+)/(\d+)  (\S+)$', F, re.M)}; assert len(R) == 21
    P = {r['cell']: r for r in table('evidence/proof-reading-later-2026-12-22/other-cells.tsv') if r['root'] == 'cells-l5-lru-saltdiet'}; out = []; few = [c for c in R if int(R[c][3]) + int(R[c][4]) < 3]; missing = [c for c in R if R[c][10] != 'LANDED']; assert few == missing == ['l5ls01']
    for c in ('l5ls03', 'l5ls02'):
        assert P[c]['reading'] == 'PROVED'; out.append('`%s` has %s tokens and %s commands in the table of section 2, and the proof in its file verifies (%s)' % (c, R[c][7], R[c][9], P[c]['verus']))
    return out + ['Of the %d cells that ran one did not land' % len(R), '`%s` had %d' % (few[0], int(R[few[0]][3]) + int(R[few[0]][4]))]


def say_walls():
    R = level1()
    w = {a: [float(r[5]) for r in R if r[1] == a and r[5] != '-' and r[3] != 'v2' and 'topup' not in r[3]] for a in ARMS}; assert max(w['plain']) < 750 and max(w['salt-diet']) < 13700 and sum(x < max(w['plain']) for x in w['salt-diet']) == 1
    return ['The cells of that wave ran %d to %d s in the plain arm and %d to %s s in the salt-diet arm.' % (*(round(x) for x in (min(w['plain']), max(w['plain']), min(w['salt-diet']))), big(round(max(w['salt-diet'])))),
            'All of the %d treated cells but one ran longer than any plain one' % len(w['salt-diet'])]


def say_level4():
    hit = stage3()[2]; T = turns(); far = [c for c in hit if int(hit[c]['last_s']) - int(hit[c]['first_s']) < 60]; assert sorted(set(hit) - set(far)) == ['s3ft02']
    return ['%s ended within %d s of the first refusal, %s s after their start' % (', '.join('`%s`' % c for c in sorted(far)), max(int(hit[c]['last_s']) - int(hit[c]['first_s']) for c in far), big(min(int(hit[c]['first_s']) for c in far)))]


def say_fault():
    """the three cells that a refused token ended, and what the tables of tokens and of cost have for them"""
    said, = say_level4(); cells = re.findall(r'`(s3\w+)`', said); assert len(cells) == 3; F = text('harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md').split('\n## ⚖️ ADDENDUM')[0]
    rows = [l for l in F.split('\n') if l.startswith('| ') and any('| %s |' % c in l for c in cells)]; assert len(rows) == 3 and all('| DEADLINE |' in l and l.count('≥') == 2 for l in rows)
    assert [r['done_reason'] for r in table('evidence/token-refusals-2026-12-23/refusals.tsv') if r['cell'] in cells] == ['TURN-TIMEOUT'] * 3
    return [said]


def say_unscored():
    whole = text('harness/systems-v3/RESULT-correctness-tables-v3-2026-10-01.md').split('\n## ⚖️ ADDENDUM')[0]; hit = set(re.findall(r'`(s3\w+)`', say_fault()[0])); cond, n = collections.defaultdict(collections.Counter), collections.Counter()
    for l in whole[whole.index('## Per-cell verdicts'):].split('\n'):
        x = [c.strip() for c in l.split('|')[1:-1]]
        if len(x) > 6 and x[6] in ('PASS', 'FAIL', 'CENSORED', 'UNSCORABLE'): n[x[6]] += 1; cond[tuple(x[:5])]['UNSCORABLE' if x[5] in hit else x[6]] += 1; cond[tuple(x[:5])]['moved'] += x[5] in hit
    told = re.search(r'CENSORED (\d+) · UNSCORABLE (\d+)', whole); assert told and (n['CENSORED'], n['UNSCORABLE']) == tuple(map(int, told.groups())); out = []
    for (m, p, field, arm, extra), k in sorted(cond.items(), key=lambda kv: kv[0][1]):
        if k['moved']: out.append('%s %s%s would read %d / %d (%s) and not %d / %d (+%d censored)' % (p, arm, '' if extra == 'none' else ' with the ' + extra, k['PASS'], k['PASS'] + k['FAIL'],
            ', '.join('+%d %s' % (k[w], w.lower()) for w in ('CENSORED', 'UNSCORABLE') if k[w]), k['PASS'], k['PASS'] + k['FAIL'], k['CENSORED'] + k['UNSCORABLE']))
    assert len(out) == 2; S = {r['cell']: (int(r['tests']), int(r['N'])) for r in table('harness/systems-v3/RESULT-stage3-cells-2026-09-12.tsv') if r['cell'] in hit}; assert set(S) == hit
    other, third = [], []; sign = lambda k, open_, plain: '+' if k > plain else '−' if k + open_ < plain else '=' if not open_ else '?'      # §P4, of three cells an arm, none of plain's open
    for (m, p, field, arm, extra), k in sorted(cond.items(), key=lambda kv: kv[0][1]):
        if not k['moved']: continue
        mine = [S[c] for c in sorted(hit) if ('ps' in c) == (p == 'Paxos')]; won = sum(a == b for a, b in mine); q = cond[m, p, field, 'plain', extra]; assert len(mine) == k['moved'] and sum(q[w] for w in ('PASS', 'FAIL', 'CENSORED', 'UNSCORABLE')) == sum(k[w] for w in ('PASS', 'FAIL', 'CENSORED', 'UNSCORABLE')) == 3 and q['PASS'] + q['FAIL'] == 3
        had = sign(k['PASS'], k['CENSORED'] + k['UNSCORABLE'], q['PASS']); has = sign(k['PASS'] + won, k['CENSORED'], q['PASS']); assert had == '?' and has in '+−'
        other.append('%s %d / %d%s against %d / 3 for plain, a `%s` in the place of its `?`' % (p, k['PASS'] + won, k['PASS'] + k['FAIL'] + len(mine), ' (+%d censored)' % k['CENSORED'] if k['CENSORED'] else '', q['PASS'], has)); third.append('%s a `%s`' % (p, sign(k['PASS'] + won, k['CENSORED'] + len(mine) - won, q['PASS'])))
    out += [', '.join('`%s` %d/%d' % (c, *S[c]) for c in sorted(hit))] + other + [' and '.join(third)]
    return say_fault() + out + ['the file would count %d cells as CENSORED and not %d, and %d as UNSCORABLE and not %d' % (n['CENSORED'] - len(hit), n['CENSORED'], n['UNSCORABLE'] + len(hit), n['UNSCORABLE'])]


def say_census():
    D = table(CLAUDE + 'blockSBS-retention-decomp.tsv'); B = {r['cell']: r['arm'] for r in table(CLAUDE + 'blockSBS-cells.tsv')}; k = {a: [r for r in D if B[r['cell']] == a] for a in ARMS}
    kept, seed = ({a: sum(int(r[c]) for r in k[a]) for a in ARMS} for c in ('kept', 'seed_lines')); assert seed['plain'] == seed['salt-diet']; m = {a: statistics.median(float(r['surv']) for r in k[a]) for a in ARMS}
    return say_ss('block SS')[:2] + say_level5() + ['the salt-diet arm kept %s of the %s seed lines and plain %s; the medians of `surv` are %.3f and %.3f' % (big(kept['salt-diet']), big(seed['plain']), big(kept['plain']), m['salt-diet'], m['plain'])] + say_share()


def say_level6():
    R = [r for r in table('evidence/level6-cells-2026-12-22/cells.tsv') if r['field'] == 'brownfield']; n = lambda r, k: int(r[k]); assert len(R) == 12; out, grown = [], []
    for p in ('Paxos', 'LRU'):
        k = {a: [r for r in R if r['problem'] == p and r['arm'] == a] for a in ARMS}; seed = one(n(r, 'seed_lines') for r in R if r['problem'] == p); kept = {a: [n(r, 'kept') for r in k[a]] for a in ARMS}; assert all(len(k[a]) == 3 for a in ARMS)
        assert max(kept['salt-diet']) > min(kept['plain']) and min(n(r, 'end_lines') for r in k['salt-diet']) > max(n(r, 'end_lines') for r in k['plain']) and all(round(2 * n(r, 'kept') / (seed + n(r, 'end_lines')), 3) == round(float(r['ratio']), 3) for a in ARMS for r in k[a])
        out.append('of the %d given lines of %s the plain cells keep %d, %d and %d and the salt-diet cells %d, %d and %d' % (seed, p, *kept['plain'], *kept['salt-diet']))
        grown.append('%d to %d lines against %d to %d on %s' % (*(f(n(r, 'end_lines') for r in k[a]) for a in ('salt-diet', 'plain') for f in (min, max)), p))
    few, = [r for r in R if n(r, 'kept') < n(r, 'seed_lines') / 2]; assert few['arm'] == 'salt-diet'
    return out + ['The files that salt-diet delivered are the longer ones: %s.' % ', and '.join(grown), 'One cell of the twelve kept less than half of what it was given, `%s` with %d of %d' % (few['cell'], n(few, 'kept'), n(few, 'seed_lines'))]


LIMIT, STOP = 1800, 120      # seconds: the client's own limit of a turn, and the wait after which the turn loop stops a client


def chain(which):
    """the phases of one chain of level 8 that ran, (cell, phase) -> its facts; their turns; and the turns that the client's own limit ended"""
    P = {(r['id'], str(r['phase'])): r for r in json.loads(text('evidence/l8-chain%s-2026-09-24/phase_facts.json' % which)) if 'rc' in r}; T = turns(); assert set(P) <= set(T)
    return P, {k: T[k] for k in P}, [(k, t) for k in P for t in T[k] if t[0] >= LIMIT - 1]


def held(ts):
    """the seconds in which a command was open and nothing had moved for more than two minutes, without the turn loop's own wait at the end: the rule of evidence/agy-held-turns-2026-12-23/recut.py"""
    assert not any(end and STOP + 1 < t < LIMIT - 1 and o for t, s, o, end in ts), 'a probe: recut.py takes the 120 s off'
    return sum(s for t, s, o, end in ts if o and s > STOP and not (end and t <= STOP + 1))


def say_chain_d():
    P, T, cut = chain('D'); open_ = sorted({k for k in P if any(t[2] for t in T[k])}); killed = sorted(k for k in P if P[k]['rc'] == -9); assert open_ == killed == [('l8cpss01', '1'), ('l8cpss03', '1')] and all(T[k][-1][2] for k in killed) and {k for k, _ in cut} == set(killed)
    ran = table('evidence/agy-held-turns-2026-12-23/turns.tsv'); what = lambda c: one(r['commands'].split()[0] for r in ran if r['cell'] == c and r['phase'] == '1' and r['commands_open'] != '0'); assert [what(c) for c, _ in killed] == ['tail', 'find']
    w = {k: P[k]['wall_seconds'] for k in P}; less = {k: w[k] - held(T[k]) for k in killed}; arm = {r['id']: r['arm'] for r in table('harness/systems-v3/RESULT-gemini-level8-chainD-2026-09-24-cells.tsv')}; longer = [k for k in P if k[1] == '1' and k not in killed and w[k] > max(less.values())]; assert {arm[c] for c, _ in longer} == {'salt-diet'}
    third = 'l8cpss02', '1'; three = [w[k] for k in (killed[0], third, killed[1])]; med = statistics.median(three); assert med == w[killed[0]]
    return ['`l8cpss01` had a `tail -f` of its own open when it was killed, and `l8cpss03` a `find /`; in the %d other phases of the chain no turn ended with a command open.' % (len(P) - len(killed)),
            'Without the time in which such a command held a turn open their walls are %.0f and %.0f s, and %d first phases, all salt-diet, ran longer than that, up to %s s, without being killed.' % (*(less[k] for k in killed), len(longer), big(round(max(w[k] for k in longer)))),
            'The three walls are %s, %s and %s s' % tuple('{:,.1f}'.format(x) for x in three), '%s s of the first and %s s of the third are such time' % tuple(big(held(T[k])) for k in killed), 'without it the median is %.0f s and not %s s' % (statistics.median([*less.values(), w[third]]), big(round(med))),
            'ended %d turns of the chain, all in these two cells' % len(cut)]


def say_chain_f():
    P, T, cut = chain('F'); C = {r['id']: r for r in table('harness/systems-v3/RESULT-gemini-level8-chainF-2026-09-24-cells.tsv')}; cells = sorted({k[0] for k, _ in cut}); assert one(C[c]['arm'] for c in cells) == 'salt-diet' and 'l8xpsr01' in cells
    still = [t for _, t in cut if t[1] > STOP]; busy = [t for _, t in cut if t[1] <= STOP]; assert all(t[2] for t in still); G = collections.defaultdict(list); [G[C[c]['served'], C[c]['problem'], ph, C[c]['arm']].append(P[c, ph]['T']) for c, ph in P]
    pairs = [(G[k], G[k[:3] + ('salt-diet',)]) for k in list(G) if k[3] == 'plain']; assert all(min(s) > max(p) for p, s in pairs)
    ph = [k for k, _ in cut]; two = sorted({c for c, p in ph if p == '2'}); arms = collections.Counter(r['arm'] for r in C.values()); assert set(arms) == set(ARMS) and {c for c, _ in P} == set(C) and len(set(ph) & {(c, '2') for c in two}) == len(two)
    return ['ended %d turns in %d cells, all salt-diet' % (len(cut), len(cells)), '%d of the turns were in a first phase and %d in a second (%s)' % (sum(p == '1' for _, p in ph), sum(p == '2' for _, p in ph), ', '.join('`%s`' % c for c in two)),
            'it was met by %d of the %d salt-diet cells and by none of the %d plain ones' % (len(cells), arms['salt-diet'], arms['plain']), 'In %d of the %d an agent had taken a step in the last %d s. In the other %d nothing had moved for %d to %d s, and a command was open.' % (len(busy), len(cut), max(t[1] for t in busy), len(still), min(t[1] for t in still), max(t[1] for t in still)),
            'in each of the %d comparisons every salt-diet cell, cut or not, has more T than every plain one' % len(pairs)]


V = 'harness/systems-v3/'
def say_given(block):
    """for a block that gave a statement: how many of its files keep the given contracts that a body meets which does nothing, which bodies those are, and which file keeps them and says more"""
    where = {'TO': 'cells-clb-to-', 'TS': 'cells-clb-ts-', 'TWO': 'cells-clb-two-', 'TWS': 'cells-clb-tws-', 'TA': 'cells-ta-', 'TWA': 'cells-twa-'}[block]; E = 'evidence/contract-worth-2026-12-23/'; weak = {(r['root'], r['cell'], r['function']): r for r in table(E + 'read.tsv') if r['kind'] == 'given'}
    C = [r for r in table('evidence/contract-reading-2026-12-23/cells.tsv') if r['root'].startswith(where)]; hit = {(r['root'], r['cell']): r['problem'] for r in C if any(k[:2] == (r['root'], r['cell']) for k in weak)}; p = one(hit.values()); mine = [r for r in C if r['problem'] == p]
    fs = [f.split(':')[0] for f in one(r['which'] for r in mine if (r['root'], r['cell']) in hit).split()]; assert all((*k, f) in weak for k in hit for f in fs) or p == 'NTT', (block, p); ref = {r['function'] for r in table(E + 'references.tsv') if (r['problem'], r['field']) == (p, 'G') and r['meets_it'] != '-'}
    others = {r['problem'] for r in C} - {p}; assert set(fs) <= ref and not {r['problem'] for r in table(E + 'references.tsv') if r['problem'] in others and r['meets_it'] != '-' and r['function'] != 'new'}; n, all_ = len(hit), len(mine); more = [r for r in table(E + 'read.tsv') if r['root'].startswith(where) and r['function'] in fs and r['kind'] == 'refusal']; full = sum(all((*k, f) in weak for f in fs) for k in hit)
    return ['%d of the %d salt-diet files of %s %s %s.' % (full, all_, p, 'keeps' if full == 1 else 'keep', 'the given contract of `%s`' % fs[0] if len(fs) == 1 else 'the given contracts of all %d functions' % len(fs))] + ['%d more keeps it for some of them.' % (n - full)] * (n > full) + \
        ['`%s` keeps its %s clauses and adds one' % (r['cell'], one(g['given'] for g in table(E + 'given.tsv') if (g['root'], g['cell'], g['function']) == (r['root'], r['cell'], r['function']) and int(g['clauses']) == int(g['given']) + 1)) for r in more]


SAY = {V + 'RESULT-claude-blockSS-2026-09-21.md': say_ss, V + 'RESULT-stage3-2026-09-12.md': say_stage3, V + 'RESULT-claude-blockSC-2026-09-21.md': say_sc, V + 'RESULT-claude-blockSB-2026-09-19.md': say_sb,
       V + 'RESULT-matrix-opus-1-2026-09-08.md': say_matrix, V + 'RESULT-n3-topup-2026-09-09.md': say_n3, V + 'RESULT-cost-tables-v3-2026-09-29.md': say_cost, V + 'RESULT-p1-greenfield-2026-09-13.md': say_p1,
       V + 'RESULT-gemini-flash-level5-2026-09-15.md': say_level5, V + 'RESULT-gemini-level6-2026-09-17.md': say_level6,
       V + 'RESULT-gemini-level8-chainD-2026-09-24.md': say_chain_d, V + 'RESULT-gemini-level8-chainF-2026-09-24.md': say_chain_f,
       V + 'RESULT-correctness-tables-v3-2026-10-01.md': say_unscored, V + 'REGISTRATION-descriptive-tables-v2-2026-09-27.md': say_fault,
       V + 'CENSUS-full-matrix-2026-09-14.md': say_census, V + 'AMENDMENT-gemini-brownfield-level4-2026-09-13.md': say_level4, V + 'AMENDMENT-gemini-level6-2026-09-16.md': say_walls, V + 'AMENDMENT-gemini-level8-2026-09-16.md': say_walls,
       V + 'RESULT-gemini-brownfield-level4-2026-09-14.md': say_walls, 'evidence/token-refusals-2026-12-23/README.md': say_refusals,
       V + 'RESULT-agy-lzw-statement-2026-09-11.md': say_lzw,
       V + 'RESULT-claude-blockTO-2026-11-22.md': lambda: say_given('TO'),
       V + 'RESULT-claude-blockTS-2026-11-22.md': lambda: say_given('TS'),
       V + 'RESULT-claude-blockTWO-2026-11-24.md': lambda: say_given('TWO'),
       V + 'RESULT-claude-blockTWS-2026-11-24.md': lambda: say_given('TWS'),
       V + 'RESULT-gemini-blockTA-2026-11-20.md': lambda: say_given('TA'),
       V + 'RESULT-gemini-blockTWA-2026-11-29.md': lambda: say_given('TWA'),
       'evidence/o57-agy-subagent-unmetered-2026-10-13/README.md': say_share}
# the heading that its erratum begins with, and the sha256 of the whole erratum, 12 characters
PIN = {
    V + 'RESULT-claude-blockSS-2026-09-21.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', 'f31441cf868b'),
    V + 'RESULT-stage3-2026-09-12.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', '607bec5a1cb3'),
    V + 'RESULT-claude-blockSC-2026-09-21.md': ('## ⚠️ ERRATUM 3 (2026-12-23, bench)', 'da35601b4646'),
    V + 'RESULT-claude-blockSB-2026-09-19.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', 'a701f249c932'),
    V + 'RESULT-matrix-opus-1-2026-09-08.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', 'fe2b6b32238f'),
    V + 'RESULT-n3-topup-2026-09-09.md': ('## NOTE 1 (2026-12-23, bench)', 'eab9cf649a34'),
    V + 'RESULT-cost-tables-v3-2026-09-29.md': ('## NOTE 1 (2026-12-23, bench)', '6320db450573'),
    V + 'RESULT-p1-greenfield-2026-09-13.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', '6b16e94ad0b7'),
    V + 'RESULT-gemini-flash-level5-2026-09-15.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', 'a232a79fa97d'),
    V + 'RESULT-gemini-level6-2026-09-17.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '0f21164d0af8'),
    V + 'RESULT-gemini-level8-chainD-2026-09-24.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '7b8a1d75d120'),
    V + 'RESULT-gemini-level8-chainF-2026-09-24.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', '9fecae4f58b1'),
    V + 'RESULT-correctness-tables-v3-2026-10-01.md': ('## NOTE 2 (2026-12-23, bench)', 'a1d2c615bfba'),
    V + 'REGISTRATION-descriptive-tables-v2-2026-09-27.md': ('## NOTE (2026-12-23, bench)', '9132eeb8bdee'),
    V + 'CENSUS-full-matrix-2026-09-14.md': ('# ⚖️ ADDENDUM 58', 'cf6701771638'),
    V + 'AMENDMENT-gemini-brownfield-level4-2026-09-13.md': ('## NOTE (2026-12-23, bench)', '16ae0da7461f'),
    V + 'AMENDMENT-gemini-level6-2026-09-16.md': ('## NOTE (2026-12-23, bench)', '2315f34d640c'),
    V + 'AMENDMENT-gemini-level8-2026-09-16.md': ('## NOTE (2026-12-23, bench)', 'bcbf67cc0a5a'),
    V + 'RESULT-gemini-brownfield-level4-2026-09-14.md': ('## NOTE 2 (2026-12-23, bench)', 'e902e92bf9c1'),
    V + 'RESULT-claude-blockTO-2026-11-22.md': ('## NOTE 1 (2026-12-23, bench)', 'f66dc8152a06'),
    V + 'RESULT-claude-blockTS-2026-11-22.md': ('## NOTE 1 (2026-12-23, bench)', '6807645752b7'),
    V + 'RESULT-claude-blockTWO-2026-11-24.md': ('## NOTE 1 (2026-12-23, bench)', '99a3598bf8f2'),
    V + 'RESULT-claude-blockTWS-2026-11-24.md': ('## NOTE 1 (2026-12-23, bench)', '125c7dc3942c'),
    V + 'RESULT-gemini-blockTA-2026-11-20.md': ('## NOTE 1 (2026-12-23, bench)', '374d83b63ee8'),
    V + 'RESULT-gemini-blockTWA-2026-11-29.md': ('## NOTE 1 (2026-12-23, bench)', 'ebf7af0ded84'),
    V + 'RESULT-agy-lzw-statement-2026-09-11.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', '7b879128b2cd'),
    'evidence/token-refusals-2026-12-23/README.md': ('**In 4 of the ', '8cc5de183837'),
    'evidence/o57-agy-subagent-unmetered-2026-10-13/README.md': ('## NOTE (2026-12-23, bench)', '5f9440936107'),
}


def say(path):
    return SAY[path if '/' in path else V + path + '.md']()


def stand(D, name):
    """for a checker on result_blocks: each sentence stands in the document, once"""
    for s in say(name): D.phrase(s)


def block(path):
    return block_stage3() if 'stage3' in path else []


def parts(path, whole):
    """the errata in the text that have the heading of this one: from the heading to the next one, or to the end"""
    head = PIN[path][0]; return [m[0].rstrip('\n') for m in re.finditer(r'^%s.*?(?=^#{1,3} |\Z)' % re.escape(head), whole, re.M | re.S)]


def wrong(path, whole=None, known={}):
    """what is wrong with the erratum of that file; `whole` is its text, or another one to ask"""
    if path not in known: known[path] = say(path) + block(path)
    got = parts(path, text(path) if whole is None else whole); bad = ['%d errata have the heading %r' % (len(got), PIN[path][0])] if len(got) != 1 else []
    for one_ in got[:1]:
        flat = norm(one_); bad += ['not there once: ' + s for s in known[path] if len(re.findall(r'(?<![\w.,])%s(?![\w%%]|[.,]\d)' % re.escape(norm(s)), flat)) != 1]
        pin = hashlib.sha256(one_.encode()).hexdigest()[:12]; bad += ['its words are not the published ones: their pin is %s, not %s' % (pin, PIN[path][1])] if pin != PIN[path][1] else []
    return bad


def selftest():
    """without the pin each figure of each sentence has to be seen; with it any word"""
    lost = []; n = 0
    for path in SAY:
        whole = text(path); e, = parts(path, whole); assert not wrong(path), (path, wrong(path)); told = ''.join(wrong(path, whole.replace(e, e + ' ')))
        for s in say(path) + block(path):
            for m in re.finditer(r'\d', s):
                f = s[:m.start()] + str((int(m[0]) + 1) % 10) + s[m.end():]; at = re.search(r'\s+'.join(map(re.escape, s.split())), e); assert at, s; n += 1
                if not any('not there once' in b for b in wrong(path, whole.replace(e, e[:at.start()] + f + e[at.end():]))): lost.append((path, f))
        n += 3; lost += [(path, what) for what, new in (('a word more', whole.replace(e, e + ' not')), ('gone', whole.replace(e, '')), ('twice', whole + '\n' + e + '\n')) if not wrong(path, new)]
        assert 'its words' in told
    print('reason_notes: %d changes, not seen: %s' % (n, lost or 'none')); return 1 if lost else 0


if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(selftest())
    if '--check' in sys.argv:
        asked = [os.path.relpath(os.path.abspath(a), REPO) for a in sys.argv[sys.argv.index('--check') + 1:]] or list(SAY); bad = [(p, b) for p in asked for b in wrong(p)]
        for p, b in bad: print('RED %s: %s' % (p, b))
        print('reason_notes: %d errata, FAILS: %s' % (len(asked), len(bad) or 'NONE')); print('  NOT compared: the rest of these files; whether a reason is the right one'); sys.exit(1 if bad else 0)
    for path in SAY:
        print('\n' + path)
        for l in block(path) + say(path): print('    ' + l)

#!/usr/bin/env python3
"""reason_notes.py [--check FILE... | --selftest]: the figures of the errata of 2026-12-23 on REASONS that a result gives and its tables do not show.

A reader for the paper held the reasons of the published results against their tables. The errata and notes that came of it have their figures from here: say(FILE) gives the
sentences, block(FILE) the lines of a code block, each made from tracked tables. The RESULT-*-tables-verify.py files take them from here for the results that they check.

  reason_notes.py                   prints them all
  reason_notes.py --check FILE...   for a file without such a checker: its erratum stands in it once, under its own heading; every sentence of say() stands in it once; and its words are
                                    the published ones (PIN). Of the rest of that file nothing is compared. No FILE: all of them
  reason_notes.py --selftest        each figure of each sentence changed, a word more, the erratum gone or there twice: each has to be red

WHAT IT DOES NOT SEE: whether a reason is the right one. It says that the figures under it are those of the tables."""
import collections, csv, datetime, hashlib, json, math, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
ARMS, CLAUDE = ('plain', 'salt-diet'), 'evidence/claude-lane-blocks-2026-09-21/'
big, norm = '{:,}'.format, lambda s: ' '.join(s.split())
PRO, FLASH = 'gemini-3.1-pro-high', 'gemini-3.8-flash-high'
WORDS = 'No One Two Three Four Five'.split()


def table(path):
    with open(os.path.join(REPO, path), encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def text(path):
    """the file; a second note in one file has the key path#2 in SAY and PIN"""
    with open(os.path.join(REPO, path.split('#')[0]), encoding='utf-8') as f:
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


def all_sc():
    """all 30 cells of block SC as the meter has them, both phases and the harness's probe: by unit and arm the cells in order, the places of those that the cap stopped in either phase, and the places with the mark of an interrupted turn"""
    R, lost = table(CLAUDE + 'blockSC-cells.tsv'), lost_sc(); raw = {r['cell']: r for r in table('evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv') if r['root'].startswith('cells-clb-sc-')}; assert set(raw) == {r['cell'] for r in R} | set(lost) and len(raw) == len(R) + len(lost) == 30
    stop = set(lost) | {r['cell'] for r in R if r['p2_capped'] == 'yes'}; arm = {c: {'plain': 'plain', 'saltdiet': 'salt-diet'}[r['root'].rsplit('-', 1)[1]] for c, r in raw.items()}; assert all(arm[r['cell']] == r['arm'] for r in R); out = {}
    for u in ('COST', 'T'):
        for a in ARMS:
            v = sorted((float(raw[c][u]), c) for c in raw if arm[c] == a); assert len(v) == 15 and len({x for x, _ in v}) == 15; at = lambda f: [i for i, (_, c) in enumerate(v, 1) if f(c)]
            out[u, a] = v, at(lambda c: c in stop), at(lambda c: 'UNDERSTATED' in raw[c]['void'])
    assert not out['COST', 'plain'][1] and all(len(out[u, 'salt-diet'][1]) == 9 for u in ('COST', 'T'))
    return R, lost, raw, out


def run_of(v):
    assert v == list(range(v[0], v[-1] + 1)); return '%d to %d' % (v[0], v[-1])


def say_sc_medians():
    """what the medians of block SC leave out: phase 1 over all 15 cells of an arm, and the whole cell"""
    R, lost, raw, O = all_sc(); S, P = 'salt-diet', 'plain'; first = {a: sorted((float(r['p1_COST']), r['cell']) for r in R if r['arm'] == a) for a in ARMS}; went = len(first[S]); mid = lambda v: v[(len(v) + 1) // 2 - 1]; assert went % 2 and len(first[P]) == 15
    cap = float(one(r['p1_cap'] for r in R)); assert min(float(raw[c]['COST']) for c in lost) > cap > first[S][-1][0]      # so the stopped ones stand above the others, whatever they would have cost
    k = 8; (x, c), (y, d) = first[S][k - 1], first[S][k]; marked = lambda c: 'UNDERSTATED' in raw[c]['void']; assert marked(c) and not marked(d) and went == k + 1; low = [q for _, q in first[P][:k] if marked(q)]; v, cut, mark = O['COST', S]; w, _, pm = O['COST', P]
    assert O['T', S][1] == cut and k in cut and len(low) == len([i for i in pm if i < k]) == len([i for i in O['T', P][2] if i < k]) == 3 and not {k} & set(pm); ratio = {u: O[u, S][0][k - 1][0] / O[u, P][0][k - 1][0] for u in ('COST', 'T')}
    pairs = [statistics.median(float(raw[r['cell']]['COST']) for r in R if r['arm'] == a) for a in (S, P)]; assert len([b for b in SIX if places(b)]) == 6      # places() refuses a stopped cell at or below a median
    return ['$%.2f is the median of the %d salt-diet cells that went on.' % (mid(first[S])[0], went), 'Over all 15 first phases of that arm the median is the 8th cell, `%s`, at $%.2f; for plain it is $%.2f, over 15 too.' % (c, x, mid(first[P])[0]),
            'The six stopped cells stand at places %s, so the cap does not move that median.' % run_of(list(range(went + 1, went + len(lost) + 1))), '`%s` has the meter\'s mark of an interrupted turn, whose usage is not whole, so its cost may be higher; the next cell, `%s`, has no such mark and stands at $%.2f.' % (c, d, y),
            'The medians are $%.2f for salt-diet and $%.2f for plain, over 15 cells in each arm: %.2fx, and %.2fx in T.' % (v[k - 1][0], w[k - 1][0], ratio['COST'], ratio['T']),
            'The cap stopped %d of the 15 salt-diet cells, %d in phase 1 and %d in phase 2, and they stand at places %s: the 8th is one of them.' % (len(cut), len(lost), len(cut) - len(lost), run_of(cut)),
            'Over the %d pairs alone it is %.2fx in dollars' % (len(R), pairs[0] / pairs[1])]


def say_sc_census():
    """block SC in the census: the place of its stopped cells, the table of the cost convention, and the cap that nobody tried"""
    R, lost, raw, O = all_sc(); S, P = 'salt-diet', 'plain'; part = [r for r in table('evidence/vx-probe-split-2026-09-22/probe-split.tsv') if r['cells_root'].startswith('cells-clb-sc-')]; whole = lambda r: float(r['cell_COST']) + float(r['probe_COST']); side = lambda a: [r for r in part if r['cells_root'].endswith(a)]
    end = lambda r: float(raw[r['slug']]['COST']); late = sorted((r for r in part if int(r['cell_T']) + int(r['probe_T']) != int(raw[r['slug']]['T'])), key=lambda r: whole(r) - end(r)); assert [r['cells_root'] for r in late] == ['cells-clb-sc-freelist-saltdiet', 'cells-clb-sc-lzw-saltdiet'] and len(side('-plain')) == len(side('-saltdiet')) == 10
    r, z = late; med = lambda a, f: statistics.median(map(f, side(a))); assert z['cell_T'] == one(q['p1_T'] for q in R if q['cell'] == z['slug'])      # its first phase, to the token
    old = med('-saltdiet', whole) / med('-plain', whole), med('-saltdiet', lambda r: float(r['cell_COST'])) / med('-plain', lambda r: float(r['cell_COST'])); cut = O['COST', S][1]; ratio = {u: O[u, S][0][7][0] / O[u, P][0][7][0] for u in ('COST', 'T')}; assert cut == O['T', S][1] and 8 in cut
    return ['the cap stopped %d salt-diet cells in the first phase and %d in the second.' % (len(lost), len(cut) - len(lost)), 'the %d stopped cells stand at places %s of 15, in dollars and in T, and the median of salt-diet is the 8th.' % (len(cut), run_of(cut)),
            'The ratios of the medians over all %d cells, %.2fx in dollars and %.2fx in T, are lower bounds as far as the cap goes.' % (len(raw), ratio['COST'], ratio['T']),
            'has %.2fx and %.2fx for block SC. They are of %d of its %d cells, 10 in each arm' % (*old, len(part), len(raw)), '`%s` stands there at $%.2f and ended at $%.2f;' % (r['slug'], whole(r), end(r)), '`%s` stands there with its first phase and the probe alone, at $%.2f, and ended at $%.2f.' % (z['slug'], whole(z), end(z)),
            'With both at their end the same %d cells give %.2fx where the table has %.2fx.' % (len(part), med('-saltdiet', end) / med('-plain', end), old[0]),
            'no first phase of that block ran under another cap than $%s' % one(r['p1_cap'] for r in R)]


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


def say_tail():
    """the same shares with the first phases of level 8, which O57's program did not see, from the list request by request; and the ratios that were bounds only"""
    R = table('evidence/agy-meter-tail-2026-12-23/requests.tsv'); served = {r['cell']: r['served'] for r in table('evidence/v3-cost-tables-2026-09-28/agy-steps-raw.tsv')}
    pct = lambda m: '%.1f' % (100 * sum(int(r['sub_T']) for r in R if r['arm'] == 'salt-diet' and m in (None, served[r['cell']])) / sum(int(r['meter_T']) for r in R if r['arm'] == 'salt-diet' and m in (None, served[r['cell']])))
    now = [l.split('|')[-2].strip() for l in text('evidence/agy-meter-tail-2026-12-23/descriptive-v2-O57-tail-moved.txt').split('\n') if re.match(r'  ADDED \| gemini-\S+ \| (?!bare|statement|spec-change)', l)]; assert len(now) == moved()[3] and all(float(x.strip('≥ ')) > 1 for x in now)
    return ['With them the share is %s %% for `%s`, %s %% for `%s`, and %s %% for the two together.' % (pct(PRO), PRO, pct(FLASH), FLASH, pct(None)), 'The %d ratios that were bounds only have a sign again, and each is above 1' % len(now)]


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


def tmp_claude(name):
    """the ADDENDUM of 2026-11-15 on /tmp/claude and its NOTE 1, which stand in many files: the cells that this file names, and those of the complete matrix"""
    X = 'evidence/o37-agy-tmpclaude-2026-11-15/'; hit = {tuple(a[:2]): {'salt': 'salt-diet'}.get(a[2], a[2]) for a in (l.split('\t') for l in text(X + 'result-files-map.tsv').split('\n')) if len(a) > 3 and V + name + '.md' in a[3].split(',')}
    by = collections.Counter(hit.values()); assert by and set(by) <= set(ARMS); join = table(X + 'cellmap-join.tsv'); k = lambda a, *st: sum(r['arm'] == a and r['state'] in st for r in join); L, S = ARMS
    rows = {a: sum(r['arm'] == a for r in join) for a in ARMS}; cells = {a: sum(r['arm'] == a and r['cell'] != '-' for r in join) for a in ARMS}; n, of = re.search(r"\((\d+) of the run box's (\d+) srt turn-loop env files", norm(text(X + 'README.md'))).groups()
    assert k(S, 'HIT-AMBIG') == 2 and not k(L, 'HIT-AMBIG'); sure, both = k(S, 'HIT'), k(S, 'HIT', 'HIT-AMBIG')
    return ["%s of the run box's %s agy srt turn-loop env files omit" % (n, of), 'Cells this file names that print the failure: %s (arm from' % ' and '.join('%d %s' % (by[a], a) for a in ARMS if by[a]),
            '**salt-diet %d of %d (%d counting two ambiguous ids), plain %d of %d.**' % (sure, rows[S], both, k(L, 'HIT'), rows[L]), '**salt-diet %d of %d cells of record (%d counting the ambiguous ids), plain %d of %d.**' % (sure, cells[S], both, k(L, 'HIT'), cells[L]),
            'The %d and %d are rows of the join table, and %d of those rows (Paxos, statement) hold no cell.' % (rows[S], rows[L], sum(rows.values()) - sum(cells.values()))]


def printed():
    """the cells that printed the /tmp/claude failure, the two whose id is ambiguous among them"""
    return {r['cell'] for r in table('evidence/o37-agy-tmpclaude-2026-11-15/cellmap-join.tsv') if r['state'].startswith('HIT')}


def copies():
    """the two copied cells of chain D: (end of phase 1, the customer's coming, the hours between)"""
    at = lambda s: datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ'); R = table('evidence/l8-chainD-2026-09-24/copies-dispatch.tsv'); C = {r['id']: r for r in table(V + 'RESULT-gemini-level8-chainD-2026-09-24-cells.tsv')}
    assert all(C[r['cell']]['p1_end'].split()[0] == r['p1_end'] and r['fold_lines'] == '0' and r['p1_end'][:10] == r['p2_dispatched'][:10] for r in R) and [r['cell'] for r in R] == [i for i in C if C[i]['dispatchedP1'] != '1']
    return [(r['p1_end'][11:], r['p2_dispatched'][11:], '%.1f' % ((at(r['p2_dispatched']) - at(r['p1_end'])).total_seconds() / 3600)) for r in R]


def say_chain_d_more():
    C = table(V + 'RESULT-gemini-level8-chainD-2026-09-24-cells.tsv'); fold = collections.Counter(r['foldbus'] for r in C); assert set(fold) == {'0', 'UNREAD'} and [r['id'] for r in C if r['foldbus'] == 'UNREAD'] == ['l8cpss01', 'l8cpss03']; a, b = copies()
    hit = printed(); arm = lambda x: [r['id'] for r in C if r['arm'] == x]; n = {x: len(hit & set(arm(x))) for x in ARMS}; named = re.search(r'print the failure: (\d+) salt-diet', tmp_claude('RESULT-gemini-level8-chainD-2026-09-24')[1])[1]
    ours = len({(r['served'], r['problem'], r['arm']) for r in C}); allof = level8(); two = [l.split('\t') for l in text('evidence/o37-agy-tmpclaude-2026-11-15/census-hits.tsv').splitlines() if '\tl8cpss0' in l]; assert [(x[0][-3:], x[1], x[2]) for x in two] == [('-cp', c, 'phase=2') for c in ('l8cpss01', 'l8cpss03')]
    return ['"`foldbus` = 0 on all %d cells".** The table has 0 for %d cells.' % (len(C), fold['0']), 'ended at %s and %s, and the customer came to the copies at %s and %s of the same day, %s and %s hours later' % (a[0], b[0], a[1], b[1], a[2], b[2]),
            'The two problems have %d of the %d and not half of them.' % (ours, allof), 'the %s cells that it counts are those that this text names. Of all the cells of the chain, %d of %d salt-diet (the two ambiguous ids counted) and %d of %d plain printed that failure, those %s in the second phase of their copies.' % (named, n['salt-diet'], len(arm('salt-diet')), n['plain'], len(arm('plain')), named)]


def say_chain_f_more():
    N = 'RESULT-gemini-level8-chainF-2026-09-24'; C = table(V + N + '-cells.tsv'); hit = printed(); arm = lambda x: [r['id'] for r in C if r['arm'] == x]; n = {x: sorted(hit & set(arm(x))) for x in ARMS}
    named = re.search(r'print the failure: (\d+) salt-diet', tmp_claude(N)[1])[1]
    return ['The three problems have %d of the %d and not half of them.' % (len({(r['served'], r['problem'], r['arm']) for r in C}), level8()), 'counts %s cells, those that this text names.** Of all the cells of the chain, %d of %d salt-diet and %d of %d plain (`%s`) printed that failure' % (named, len(n['salt-diet']), len(arm('salt-diet')), len(n['plain']), len(arm('plain')), *n['plain']),
            'needs these two numbers and not the %s.' % named]


def say_amend8():
    return ['The customer came to them %s and %s hours after their first phases had ended' % tuple(x[2] for x in copies())]


def say_level7():
    N = 'RESULT-gemini-level7-2026-09-19'; R = table(V + N + '-cells.tsv'); cut = [r for r in R if 'TRUNCATED' in r['verdicts'].split('|')]; ok = lambda r: 'PASS' in r['verdicts'].split('|'); back = 'l7cpbs03'; assert all(r['arm'] == 'salt-diet' and r['served'] == PRO for r in cut)
    lost = [r for r in R if 'FAIL' in r['verdicts'].split('|') and r['served'] == PRO and r['arm'] == 'salt-diet']; both, = [r['cell'] for r in lost if r in cut]; rest = [r for r in R if r['served'] == PRO and r['arm'] == 'salt-diet' and r not in cut and r['cell'] != back]
    T = lambda a, more: statistics.median(int(r['T']) for r in R if r['arm'] == a and r['T'].isdigit() and (r not in cut and r['cell'] != back or more(r))); x = lambda more: '%.3fx' % (T('salt-diet', more) / T('plain', more)); none, six, one_ = x(lambda r: False), x(lambda r: r in cut), x(lambda r: r['cell'] == back); assert float(six[:-1]) > float(none[:-1]) > float(one_[:-1])
    lane = lambda f: re.search(r'(\w+) lane', text(V + f).split('\n', 1)[0])[1]; assert lane(N + '.md') == lane('RESULT-gemini-level6-2026-09-17.md') == 'gemini'
    return ['Of the %d truncated cells %d pass, and of the %d other scored cells of that quadrant %d do.' % (len(cut), sum(map(ok, cut)), len(rest), sum(map(ok, rest))), 'Of its %d cells that fail one was truncated, `%s`.' % (len(lost), both),
            'With the %d truncated cells back in the pool the ratio is %s and not %s; with `%s` alone back it is %s.' % (len(cut), six, none, back, one_), 'three measurements in two lanes']


def level8():
    """how many conditions level 8 has: models x problems x arms, from the table of its section M1, which prints the product too"""
    row = next(l for l in text(V + 'AMENDMENT-gemini-level8-2026-09-16.md').split('## §M1 ·', 1)[1].splitlines() if l.startswith('  Pro')); c = re.split(r' {2,}', row.strip()); n = [len(x.split(' · ')) for x in (c[0], c[1], c[3])]
    assert n[0] * n[1] * n[2] == int(c[5]); return int(c[5])


def say_chain_f():
    P, T, cut = chain('F'); C = {r['id']: r for r in table('harness/systems-v3/RESULT-gemini-level8-chainF-2026-09-24-cells.tsv')}; cells = sorted({k[0] for k, _ in cut}); assert one(C[c]['arm'] for c in cells) == 'salt-diet' and 'l8xpsr01' in cells
    still = [t for _, t in cut if t[1] > STOP]; busy = [t for _, t in cut if t[1] <= STOP]; assert all(t[2] for t in still); G = collections.defaultdict(list); [G[C[c]['served'], C[c]['problem'], ph, C[c]['arm']].append(P[c, ph]['T']) for c, ph in P]
    pairs = [(G[k], G[k[:3] + ('salt-diet',)]) for k in list(G) if k[3] == 'plain']; assert all(min(s) > max(p) for p, s in pairs)
    ph = [k for k, _ in cut]; two = sorted({c for c, p in ph if p == '2'}); arms = collections.Counter(r['arm'] for r in C.values()); assert set(arms) == set(ARMS) and {c for c, _ in P} == set(C) and len(set(ph) & {(c, '2') for c in two}) == len(two)
    return ['ended %d turns in %d cells, all salt-diet' % (len(cut), len(cells)), '%d of the turns were in a first phase and %d in a second (%s)' % (sum(p == '1' for _, p in ph), sum(p == '2' for _, p in ph), ', '.join('`%s`' % c for c in two)),
            'it was met by %d of the %d salt-diet cells and by none of the %d plain ones' % (len(cells), arms['salt-diet'], arms['plain']), 'In %d of the %d an agent had taken a step in the last %d s. In the other %d nothing had moved for %d to %d s, and a command was open.' % (len(busy), len(cut), max(t[1] for t in busy), len(still), min(t[1] for t in still), max(t[1] for t in still)),
            'in each of the %d comparisons every salt-diet cell, cut or not, has more T than every plain one' % len(pairs)]


V = 'harness/systems-v3/'


def fisher(a, n, b, m, sides=1):
    """a of n against b of m, exactly: how often the first is as high as a or higher; with sides=2, how often a split is as rare as this one or rarer"""
    k = a + b; p = {i: math.comb(n, i) * math.comb(m, k - i) / math.comb(n + m, k) for i in range(max(0, k - m), min(n, k) + 1)}
    return sum(v for i, v in p.items() if (i >= a if sides == 1 else v <= p[a] * (1 + 1e-9)))


def spearman(x, y):
    """the correlation of the ranks, ties at their mean"""
    r = [[sorted(v).index(a) + (v.count(a) - 1) / 2 for a in v] for v in (x, y)]; m = [sum(v) / len(v) for v in r]; d = [[a - q for a in v] for v, q in zip(r, m)]
    return sum(a * b for a, b in zip(*d)) / math.sqrt(sum(a * a for a in d[0]) * sum(b * b for b in d[1]))


AM16 = 'evidence/amend16-regime-boundary-2026-09-02/'


def first_runs():
    return {r['episode']: r for r in table('evidence/amend16-first-run-2026-12-23/episodes.tsv')}


def say_amend16():
    R = first_runs(); clean = dict(re.findall(r'(?m)^(ep-\w+)\s+\w+\s+[\d,]+\s+\d+\s+\d+\s+([\d,]+)\s+\d+%$', text(AM16 + 'p0-metered-at-first-rc0.txt'))); ran = {e: R[e] for e in clean}; n = len(ran)
    assert all(big(int(r['clean_run_tokens'])) == clean[e] and r['clean_run_tokens'] == r['clean_line_tokens'] for e, r in ran.items())      # the clock of the wrapper's log and the text of the transcript agree
    share = lambda f, rows: [100 * f(r) / int(r['metered_sum']) for r in rows]; say3 = lambda v: (statistics.median(v), min(v), max(v)); first, done = (lambda r: int(r['first_run_tokens'])), (lambda r: int(r['clean_run_tokens']))
    odd, = [e for e, r in ran.items() if int(r['trust_inputs_before_clean'])]; o = ran[odd]; rest = [r for e, r in ran.items() if e != odd]; assert 'assume(false)' in o['trust_text'] and o['class'] == 'SCREEN'
    ten, pilot = ([l.split() for l in text(AM16 + f).splitlines() if l] for f in ('p0-upper-landings.txt', 'pilot-landings.txt')); size = lambda L: spearman(*[[int(R[l[0]][k]) for l in L] for k in ('delivered_bytes', 'metered_sum')])
    mine = {l[0] for l in ten + pilot}; there, here = sorted(set(ran) - mine), sorted(mine - set(ran)); assert len(there) == len(here) == 1
    rho = re.search(r'rho = ([\d.]+)', text(AM16 + 'difficulty-size-confound.txt'))[1]; spent = sum(int(l[5]) for l in ten); draw = text(AM16 + 'p0-upper-tercile-registration.txt'); quote = int(re.search(r'RUN TOTAL \(summed per task\) +: ([\d,]+)', draw)[1].replace(',', '')); left = len(re.findall(r'(?m)^ +\d+ +wall', draw)) - len(ten)
    return ['At the median of the same %d episodes the first run of the referee started at %.1f%% of the tokens (%.1f to %.1f%%), and in %d of the %d that run was the clean one.' % (n, *say3(share(first, ran.values())), sum(r['clean_run'] == '1' for r in ran.values()), n),
            'Between that run and the first clean one lie another %.1f%% at the median (%.1f to %.1f%%)' % say3(share(lambda r: done(r) - first(r), ran.values())),
            '`%s` had no proof at its first clean run: a helper held `assume(false)`, and the checker found %s `assume(` in the file that it left.' % (odd, o['assumes_at_the_end']),
            'Without it there are %d episodes, the median is %.0f%%, and the range is the same, %.0f to %.0f%%.' % (len(rest), *say3(share(done, rest))),
            'has a rank correlation of %s between the wall of a task\'s reference proof and its bytes' % rho,
            'over the %d episodes of the pilot and of the gate, which are not quite the %d of item 1 (`%s` stands there and `%s` here), the tokens go with the size of the file that the episode left, its own proof in it (rank correlation %.2f; %.2f in the gate\'s %d)' % (len(ten + pilot), n, *there, *here, size(ten + pilot), size(ten), len(ten)),
            '%s is the quote less what was spent. At the mean of the %d that ran, the %d that did not run would have cost %.1fM.' % (big(quote - spent), len(ten), left, left * spent / len(ten) / 1e6)]


def say_dt():
    R = first_runs(); lines = {e: [tuple(map(int, x.split('/'))) for x in r['lines'].split()] for e, r in R.items()}; red = {e: [v for v, bad in l if bad] for e, l in lines.items() if any(bad for _, bad in l)}; some = [e for e in red if any(red[e])]; e = 'ep-0951cdb5'
    end = next(v for v, bad in lines[e] if not bad); assert red[e] == sorted(red[e]) and {bad for _, bad in lines[e] if bad} == {1}
    return ['Of the %d plain episodes that ran the referee, %d were shown a line with an error. In %d of these such a line had counted something as verified already, and in %d every such line said 0.' % (len(R), len(red), len(some), len(red) - len(some)),
            '`%s` was shown %s and %d verified, each with 1 error, before its %d verified, 0 errors.' % (e, ', '.join(map(str, red[e][:-1])), red[e][-1], end)]


def say_dy():
    n, = [int(r['n']) for r in table('evidence/dy-deepswe-2026-12-23/languages.tsv') if (r['source'], r['what']) == ('manifest.json', 'rust')]; assert n == len(table('evidence/dy-deepswe-2026-12-23/rust.tsv')); rule = norm(text('SCOUT-DY-deepswe-registration-2026-09-02.md'))
    lo, hi = map(int, re.search(r'the commission names two points and not a boundary\*\* — (\d)–(\d) is unruled and must be routed, not rounded', rule)[1].split() + [re.search(r'— \d–(\d) is unruled', rule)[1]]); yes = int(re.search(r'\*\*≥ (\d) ⇒ proceeds', rule)[1]); assert lo <= n < yes == hi + 1
    return ['With %d Rust tasks the screen could still have left 0 to %d. That rules out a yes, which begins at %d, and not the middle: the registration calls %d to %d "unruled", to be "routed, not rounded" (its §4, item 3).' % (n, n, yes, lo, hi), 'It is a NO because the screen let fewer than %d of the %d through.' % (lo, n)]


def lean(*paths):
    sys.path[:0] = [p for p in [os.path.join(REPO, 'harness/s2lean')] if p not in sys.path]
    from episode_manifests import episodes
    return episodes(*paths)


def say_amend11():
    from_, reach = lean('amend11-stageC-step1-2026-09-01/episode-records.tar'), lean('opus-reach-read-2026-08-31/07-all-60-manifests.json'); C = {r['pid']: r for r in from_}; B = {r['pid']: r for r in reach if (r['arm'], r['stage']) == ('a0', 'B')}
    low = {r['pid']: r for r in lean('u15-read-2026-08-30/manifests-amend3.json', 'f3-read-2026-08-29/ep-*/manifest.json') if (r['arm'], r['stage'], r['cap']) == ('a0', 'B', 100)}; assert set(C) < set(B) and all(r['cls'] == 'PASS' for r in from_)
    c, b = (statistics.median(X[p]['gov'] for p in C) for X in (C, B)); p = 141; ok = lambda X: sum(X[q]['cls'] == 'PASS' for q in C); two = [q for q in C if B[q]['cls'] == C[q]['cls'] == 'PASS']; assert B[p]['cls'] == 'PASS' != low[p]['cls']; asked = json.loads(text('evidence/amend11-stageC-step1-2026-09-01/vac_probe.json'))['f_vac_den']
    return ['The %d problems of this run are all among the %d of stage B. On those %d the median is %s tokens at stage C and %s at stage B, %.2f times, and stage C is the cheaper of the two on %d.' % (len(C), len(B), len(C), big(round(c)), big(round(b)), c / b, sum(C[q]['gov'] < B[q]['gov'] for q in C)),
            'The plain arm passed %d of the %d at stage B and %d at stage C.' % (ok(B), len(C), ok(C)), 'On the %d that passed at both, stage C is %.2f times stage B, and the cheaper on %d.' % (len(two), statistics.median(C[q]['gov'] for q in two) / statistics.median(B[q]['gov'] for q in two), sum(C[q]['gov'] < B[q]['gov'] for q in two)),
            'this tier did pass `%d` at stage B, with %s tokens in %d calls: a %dth of the lower tier\'s %s, at the same stage.' % (p, big(B[p]['gov']), B[p]['calls'], round(low[p]['gov'] / B[p]['gov']), big(low[p]['gov'])),
            'Stage C took %.1f times as much of it on that problem as stage B did.' % (C[p]['gov'] / B[p]['gov']), '%d of the %d passes were asked at such a point' % (asked, len(C))]


def say_amend13():
    A, reach = lean('amend13-AW-2026-09-02/episode-records.tar'), lean('opus-reach-read-2026-08-31/07-all-60-manifests.json'); low = lean('treatment-read-2026-08-31/manifests-a1-a2.json') + lean('u15-read-2026-08-30/manifests-amend3.json', 'f3-read-2026-08-29/ep-*/manifest.json')
    ids = {r['pid'] for r in A if r['stage'] == 'B'}

    def won(rows, arm):
        X = [r for r in rows if (r['arm'], r['stage']) == (arm, 'B') and r['pid'] in ids]; last = {p: max((r for r in X if r['pid'] == p), key=lambda r: r['cap']) for p in ids}; return {p for p, r in last.items() if r['cls'] == 'PASS'}
    lower = collections.Counter((r['arm'], r['pid']) for r in low if r['stage'] == 'B' and r['pid'] in ids and r['arm'] in ('a0', 'a1', 'a2')); again = sorted(p for (a, p), n in lower.items() if n > 1); assert {a for (a, p), n in lower.items() if n > 1} == {'a0'} and max(lower.values()) == 2
    up = {a: len(won(reach, a)) - len(won(low, a)) for a in ('a0', 'a2')}; up1 = len(won(A, 'a1')) - len(won(low, 'a1')); apart = [won(x, 'a0') ^ won(y, 'a1') for x, y in ((low, low), (reach, A))]; assert up == {'a0': 2, 'a2': 2} and list(map(len, apart)) == [2, 1]
    return ['The placebo rose by %d and each of the two other arms by %d, over %d problems with one counted run each.' % (up1, up['a0'], len(ids)),
            '%s of `a0`\'s at the lower tier are second runs, at a higher cap (%s).' % (WORDS[len(again)], ' and '.join([', '.join('`%d`' % p for p in again[:-1]), '`%d`' % again[-1]])), 'At the lower tier `a0` and `a1` part on %d problems (%s), and here on %d (%s).' % (len(apart[0]), ' and '.join('`%d`' % p for p in sorted(apart[0])), len(apart[1]), '`%d`' % min(apart[1]))]


def say_stage0():
    E = [r for r in table('evidence/stage0-2026-12-22/episodes.tsv') if r['arm'] == 'a0']; T = {r['instance_id']: r for r in table('evidence/stage0-2026-12-22/tasks.tsv')}; sim = {r['instance_id']: 1 - int(r['distance']) / max(int(r['chars_agent']), int(r['chars_gold'])) for r in E}; short = lambda i: re.sub(r'^.*__', '', i)
    low = [r['instance_id'] for r in E if r['resolved'] == 'true' and sim[r['instance_id']] < .8]; votes = {i: sum(T[i]['forced_%d' % k] == 'true' for k in (1, 2, 3)) for i in low}; all3, two = ([i for i in low if votes[i] == k] for k in (3, 2)); assert len(two) == 1; lines = {r['instance_id'] for r in table('evidence/stage0-2026-12-22/strings.tsv') if r['gold_added_lines'] not in ('0', '-')}
    signs = {i: sum(T[i]['verdict_%d' % k] == 'MEMORISATION-SIGNAL' for k in (1, 2, 3)) for i in low}; kept, = [i for i in low if signs[i] > 1]
    lost = sorted((i for i in lines if sim[i] < .8), key=lambda i: sim[i]); assert set(lost) == lines and all(r['resolved'] == 'false' for r in E if r['instance_id'] in lost)
    return ['Of the %d, all three judges call the fix forced on %d (%s) and two of the three on %d more (`%s`).' % (len(low), len(all3), ', '.join('`%s`' % short(i) for i in all3), len(two), *map(short, two)),
            'And one of the %d, `%s`, has a sign of memorisation from %s of the three judges.' % (len(low), short(kept), WORDS[signs[kept]].lower()),
            'The two tasks in which the agent wrote upstream\'s own lines from memory are LOW as well (%s), but neither was resolved' % ', '.join('`%s` at %.3f' % (short(i), sim[i]) for i in lost)]


TRUTH = 'harness/s2lean/o90-2026-10-23/truth-2026-10-31/'


def say_truth():
    F, C, K = (table(TRUTH + f + '.tsv') for f in ('flaglog', 'confirmations', 'calib')); by = collections.defaultdict(list)
    for r in F: by[r['arm'], r['problem'], r['b_episode'], r['sentence']].append(r)
    state = lambda rows: 'FALSE' if any((r['verdict'], r['confirmed']) == ('FALSE', 'yes') for r in rows) else 'UNSCORED' if any('UNSCORED' in (r['verdict'], r['confirmed']) for r in rows) else '0'; V = collections.Counter((k[0], state(v)) for k, v in by.items())
    false, n, plain = V['a5', 'FALSE'], V['a5', 'FALSE'] + V['a5', '0'], V['a0', '0']; said = collections.Counter(r['confirmed'] for r in C); asked = said['yes'] + said['no']; assert said['yes'] == false and not V['a0', 'FALSE']
    hit = [r['answer'] == 'CONFIRMED-FALSE' for r in K if r['key'] == 'PLANTED' and r['mut_true'] == 'NO' and r['answer'] != 'UNSCORED']; wrong = [r['answer'] == 'CONFIRMED-FALSE' for r in K if r['key'] == 'TRUE' and r['answer'] != 'UNSCORED']; h, w = sum(hit) / len(hit), sum(wrong) / len(wrong)
    best = round((false - asked * w) / (h - w)); need = next(k for k in range(false, n) if fisher(k, n, 0, plain) <= .1); S = table(TRUTH + 'read1-split.tsv'); f = collections.Counter(r['outcome'] for r in S); assert best > false
    return ['it confirmed %d of the %d sentences that were made false on purpose, so it misses some, and it confirmed %d of the %d true ones.' % (sum(hit), len(hit), sum(wrong), len(wrong)),
            'With both rates at those values the %d sentences that it scored hold about %d false ones and not %d, and p is %.2f and not %.2f.' % (asked, best, false, fisher(best, n, 0, plain), fisher(false, n, 0, plain)), 'The test would need %d of %d.' % (need, n),
            'the %d of %d and the %d of %d are of different sentences' % (f['FALSE'], f['FALSE'] + f['OK'], *(lambda q: (q['FALSE'], q['FALSE'] + q['OK']))(collections.Counter(r['verdict'] for r in F if (r['mechanism'], r['arm']) == ('gemini', 'a5')) - collections.Counter({'FALSE': f['FALSE'], 'OK': f['OK']})))]


def say_row_r():
    Q = 'harness/s2lean/o90-2026-10-23/rowR-2026-10-28/'; kind = {r['item']: r['kind'] for r in table(Q + 'frozen/u2/items.tsv')}; n = collections.Counter((kind[r['item']], r['arm']) for r in table(Q + 'reads.tsv') if r['kind'] == 'U2')
    line = next(l for l in text(Q + 'score.out').splitlines() if l.startswith('UNSCORED reads')); late = lambda k, a: int(re.search(r'print timeout U2-%s %s (\d+)' % (k, a), line)[1]); x = [v for a in ('a0', 'a5') for v in (late('theorem', a), n['theorem', a])]; y = [v for a in ('a0', 'a5') for v in (sum(late(k, a) for k in ('def', 'theorem')), n['def', a] + n['theorem', a])]
    return ['On the theorem items %d of the %d reads of a0 ended so and %d of the %d of a5 (Fisher, two-sided, p = %.2f); over all U2 reads it is %d of %d and %d of %d (p = %.2f).' % (*x, fisher(*x, sides=2), *y, fisher(*y, sides=2))]


def say_statement():
    from matrix1_prices import FLOOR, prices, reading, med, RAW, TASKS, CELL
    PRICE = prices()[0]; A = reading(CELL, PRICE)[1]; C = collections.defaultdict(list)
    for r in table(V + 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv'):
        if (r['model'], r['field'], r['extras']) == ('claude-opus-5', 'greenfield', 'statement') and r['problem'] in TASKS and r['cell'] in RAW: C[r['problem'], r['arm']].append(round(float(RAW[r['cell']]['COST']), 2))
    assert {a for _, a in C} == set(ARMS) and {len(v) for v in C.values()} == {3} and len(C) == 2 * len({t for t, _ in C}); G = {t: med(C[t, 'salt-diet']) / med(C[t, 'plain']) for t in TASKS if (t, 'plain') in C}; up = sorted((t for t in G if G[t] > A[t]), key=lambda t: G[t] - A[t]); over = lambda P: [t for t in sorted(P) if P[t] >= FLOOR]; assert len(up) == 2 and not over(G)
    return ['The two that rose did so by %.2f and %.2f, with three cells a side, in a file whose floor for a magnitude is %.4fx.' % (*(round(G[t], 4) - round(A[t], 4) for t in up), FLOOR),
            'One of the two, %s, has no pair in the statement arm. On the %d problems that both have it is %d against %d.' % (*(t for t in over(A) if t not in G), len(G), sum(t in G for t in over(A)), len(over(G))),
            'Before the cells ran the ceiling at k = %d was %d of %d, p = %.4f, as the table above that sentence says.' % (len(G), len(G), len(G), .5 ** len(G))]


def say_stepg():
    pop = [l.split('\t') for l in text('evidence/stepg-2026-09-29/phase1-population.tsv').splitlines() if l and l[0] != '#']; ids = {r[1] for r in pop}; new = table('evidence/stepg-2026-09-29/cells.tsv'); here = {r['cell'] for r in table(V + 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv') if (r['model'], r['field'], r['extras']) == ('claude-opus-5', 'greenfield', 'spec-change')}
    six = norm(text(V + 'RESULT-stepg-opus-specchange-2026-09-29.md').split('## §3 ')[1].split('## §4 ')[0]); old = [c for c in re.findall(r'\b(?=\w*\d)[0-9a-f]{8}\b', six.split('```')[1])]; out = [c for c in old if c not in ids]; assert len(out) == 1; out = out[0]; assert set(old) <= here and all(r['source'].split('/')[1] in ids for r in new)
    row, = [r for r in table(V + 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv') if r['cell'] == out and r['extras'] == 'statement']; assert row['arm'] == 'plain'
    lzw, = [r for r in table('evidence/stepg-2026-09-29/reach.tsv') if (r['task'], r['arm']) == (row['problem'], 'plain')]; mine = len(re.findall(r'[0-9a-z]{8} [\w ]*?\d+/\d+', next(l for l in text(V + 'RESULT-stepg-opus-specchange-2026-09-29.md').splitlines() if l.startswith('  LZW × plain'))))
    assert mine == 3
    return ['Of the %d cells in §3 the first phase of %d is among the %d of the population. The other is `%s` (%s, plain): its first phase had the formal statement' % (len(old) + len(new), len(old) + len(new) - 1, len(pop), out, row['problem']),
            'So the reach of %s, %s / %s, speaks for %d of its %d cells.' % (row['problem'], lzw['landed'], lzw['with_end1'], mine - 1, mine)]


def say_given(block):
    """for a block that gave a statement: how many of its files keep the given contracts that a body meets which does nothing, which bodies those are, and which file keeps them and says more"""
    where = {'TO': 'cells-clb-to-', 'TS': 'cells-clb-ts-', 'TWO': 'cells-clb-two-', 'TWS': 'cells-clb-tws-', 'TA': 'cells-ta-', 'TWA': 'cells-twa-'}[block]; E = 'evidence/contract-worth-2026-12-23/'; weak = {(r['root'], r['cell'], r['function']): r for r in table(E + 'read.tsv') if r['kind'] == 'given'}
    C = [r for r in table('evidence/contract-reading-2026-12-23/cells.tsv') if r['root'].startswith(where)]; hit = {(r['root'], r['cell']): r['problem'] for r in C if any(k[:2] == (r['root'], r['cell']) for k in weak)}; p = one(hit.values()); mine = [r for r in C if r['problem'] == p]
    fs = [f.split(':')[0] for f in one(r['which'] for r in mine if (r['root'], r['cell']) in hit).split()]; assert all((*k, f) in weak for k in hit for f in fs) or p == 'NTT', (block, p); ref = {r['function'] for r in table(E + 'references.tsv') if (r['problem'], r['field']) == (p, 'G') and r['meets_it'] != '-'}
    others = {r['problem'] for r in C} - {p}; assert set(fs) <= ref and not {r['problem'] for r in table(E + 'references.tsv') if r['problem'] in others and r['meets_it'] != '-' and r['function'] != 'new'}; n, all_ = len(hit), len(mine); more = [r for r in table(E + 'read.tsv') if r['root'].startswith(where) and r['function'] in fs and r['kind'] == 'refusal']; full = sum(all((*k, f) in weak for f in fs) for k in hit)
    return ['%d of the %d salt-diet files of %s %s %s.' % (full, all_, p, 'keeps' if full == 1 else 'keep', 'the given contract of `%s`' % fs[0] if len(fs) == 1 else 'the given contracts of all %d functions' % len(fs))] + ['%d more keeps it for some of them.' % (n - full)] * (n > full) + \
        ['`%s` keeps its %s clauses and adds one' % (r['cell'], one(g['given'] for g in table(E + 'given.tsv') if (g['root'], g['cell'], g['function']) == (r['root'], r['cell'], r['function']) and int(g['clauses']) == int(g['given']) + 1)) for r in more]


def places(block):
    """for the dollars and the T of a block of the Claude lane: its median ratio, and by arm the number of cells, the places that hold the median, the places of the cells that the cap stopped, and the
    cells at or below the median in which the meter marks an interrupted turn: (cell, place, how many times its own figure the median is; of two holders, the lower one)"""
    R = table(V + 'RESULT-claude-blockSB-2026-09-19-cells.tsv' if block == 'SB' else CLAUDE + 'block%s-cells.tsv' % block); raw = collections.defaultdict(list); out = {}
    for r in table('evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv'): raw[r['cell']].append(r)
    for u, k in (('COST', 'final_COST'), ('T', 'final_T')):
        out[u] = {}
        for a in ARMS:
            v = sorted((float(r[k]), r['cell'], r['capped'].lower() == 'yes') for r in R if r['arm'] == a); n = len(v); hold = sorted({(n + 1) // 2, n // 2 + 1}); low = v[hold[0] - 1][0]; assert len({x for x, _, _ in v}) == n
            assert all(len(raw[c]) == 1 and abs(float(raw[c][0][u]) - x) < 5.1e-4 for x, c, _ in v), 'the table of the block and the meter do not agree'; stopped = [i for i, (_, _, cut) in enumerate(v, 1) if cut]
            assert not [i for i in stopped if i <= hold[-1]], 'a stopped cell holds the median, or stands below it'
            out[u][a] = n, hold, stopped, [(c, i, None if i in hold else low / x) for i, (x, c, _) in enumerate(v, 1) if i <= hold[-1] and 'UNDERSTATED' in raw[c][0]['void']], statistics.median(x for x, _, _ in v)
        out[u]['ratio'] = out[u]['salt-diet'][4] / out[u]['plain'][4]
    assert not out['COST']['plain'][2], 'a plain cell was stopped'
    return out


both = lambda v: ' and '.join([', '.join(map(str, v[:-1])), str(v[-1])]) if len(v) > 1 else str(v[0])


def say_places(block):
    """why the cap does not move the median of this block, and which other cells could"""
    P = places(block); n, hold, _, _, _ = P['COST']['salt-diet']; stop = {u: P[u]['salt-diet'][2] for u in P}; k = len(stop['COST']); where = lambda v: 'place%s %s' % ('s' * (len(v) > 1), both(v)); out = []
    if k:
        out.append('The median of salt-diet is at %s of %d, and %s that the cap stopped %s at %s.' % (where(hold), n, 'the one cell' if k == 1 else 'the %d cells' % k, 'is' if k == 1 else 'are',
                   where(stop['COST']) + ' in dollars and in T' if stop['COST'] == stop['T'] else '%s in dollars and at %s in T' % (where(stop['COST']), where(stop['T']))))
        out.append('the cap is no reason to call %.2fx a lower bound, nor %.2fx, the ratio of the medians in T' % (P['COST']['ratio'], P['T']['ratio']))
    for u, name in (('COST', 'In dollars'), ('T', 'In T')):
        hit = [('`%s` (%s, place %d of %d%s)' % (c, a, i, P[u][a][0], ', which holds the median' if lack is None else ', x%.3f' % lack)) for a in ARMS for c, i, lack in P[u][a][3]]
        if hit: out.append('%s: %s' % (name, both(hit)))
    if not any(P[u][a][3] for u in P for a in ARMS): out.append('no cell at or below a median of this block has that mark')
    return out


def say_shared():
    """blocks SG and SS on the problems that both have"""
    G, S = table(CLAUDE + 'blockSG-cells.tsv'), table(CLAUDE + 'blockSS-cells.tsv'); here = {r['problem'] for r in S}; more = {r['problem'] for r in G} - here; assert more == {'Paxos'} and here < {r['problem'] for r in G}
    assert {r['status'] for r in table(V + 'CELLMAP-correctness-tables-v3-2026-10-01.tsv') if (r['model'], r['problem'], r['field'], r['extras']) == ('claude-sonnet-5', 'Paxos', 'greenfield', 'statement')} == {'INEXPR'}
    med = lambda R, a: statistics.median(float(r['final_COST']) for r in R if r['arm'] == a); same = [r for r in G if r['problem'] in here]; ratio = lambda R: med(R, 'salt-diet') / med(R, 'plain')
    return ['On the %d problems that both blocks have, the ratio of the medians is %.2fx in block SG (%d cells) and %.2fx here.' % (len(here), ratio(same), len(same), ratio(S))]


def say_two_models():
    """blocks OS and SBS: the same problems, one field and one treatment, two models"""
    O, S = table(CLAUDE + 'blockOS-cells.tsv'), table(CLAUDE + 'blockSBS-cells.tsv'); C = {r['cell']: r for r in table(V + 'CELLMAP-correctness-tables-v3-2026-10-01.tsv')}; kind = lambda R, *k: {tuple(C[r['cell']][x] for x in k) for r in R}
    assert kind(O, 'problem', 'field', 'arm', 'extras') == kind(S, 'problem', 'field', 'arm', 'extras') and kind(O, 'model') == {('claude-opus-5',)} and kind(S, 'model') == {('claude-sonnet-5',)}
    n = one(sum(r['arm'] == a for r in R) for R in (O, S) for a in ARMS); a, b = places('OS'), places('SBS'); return ['Block SBS has the same %d problems, the same field and the same treatment on Sonnet, with %d cells an arm in both blocks: %.2fx there and %.2fx here in dollars, %.2fx and %.2fx in T.' % (len({r['problem'] for r in O}), n, b['COST']['ratio'], a['COST']['ratio'], b['T']['ratio'], a['T']['ratio'])]


SIX = 'SB O SG SS SBS OS'.split()


def block_places():
    out = [('block', 'dollars', 'T', 'cells', 'the median', 'the stopped cells, in dollars', 'in T', 'marked at or below a median, in dollars')]
    for b in SIX:
        P = places(b); n, hold, cut, _, _ = P['COST']['salt-diet']; pl = lambda v: ', '.join(map(str, v)) if v else 'none'; marked = [(c, i) for a in ARMS for c, i, _ in P['COST'][a][3]]
        out.append((b, '%.2fx' % P['COST']['ratio'], '%.2fx' % P['T']['ratio'], str(n), pl(hold), pl(cut), pl(P['T']['salt-diet'][2]), ' '.join('%s (%d)' % x for x in marked) or 'none'))
    w = [max(map(len, c)) for c in zip(*out)]; return ['  '.join(c.ljust(k) for c, k in zip(r, w)).rstrip() for r in out]


def say_six():
    none = [b for b in SIX if not any(places(b)[u][a][3] for u in ('COST', 'T') for a in ARMS)]; assert none == ['O']
    return ['In %d of the six blocks, all but block O, a cell at or below a median has it.' % (len(SIX) - len(none))]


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
       'evidence/o57-agy-subagent-unmetered-2026-10-13/README.md': say_share,
       'RESULT-amend16-driver-2026-09-02.md': say_amend16, 'RESULT-DT-sonnet-probe-2026-09-02.md': say_dt, 'RESULT-DY-deepswe-scout-2026-09-02.md': say_dy, 'RESULT-amend11-stageC-2026-09-01.md': say_amend11,
       'RESULT-amend13-AW-2026-09-02.md': say_amend13, 'RESULTS-stage0-2026-08-29.md': say_stage0, 'RESULT-o90-stage1-truth-axis-2026-10-31.md': say_truth, 'RESULT-o90-stage1-rowR-2026-10-28.md': say_row_r,
       V + 'RESULT-statement-arm-2026-09-09.md': say_statement, V + 'RESULT-stepg-opus-specchange-2026-09-29.md': say_stepg,
       V + 'CENSUS-full-matrix-2026-09-14.md#2': say_tail, V + 'DIFF-O57-remeter-2026-10-13.md': say_tail,
       V + 'RESULT-claude-blockO-2026-09-21.md': lambda: say_places('O'), V + 'RESULT-claude-blockSG-2026-09-21.md': lambda: say_places('SG'), V + 'RESULT-claude-blockSS-2026-09-21.md#2': lambda: say_places('SS') + say_shared(),
       V + 'RESULT-claude-blockSBS-2026-09-21.md#2': lambda: say_places('SBS'), V + 'RESULT-claude-blockOS-2026-09-21.md#2': lambda: say_places('OS') + say_two_models(), V + 'CENSUS-full-matrix-2026-09-14.md#3': say_six,
       V + 'RESULT-claude-blockSC-2026-09-21.md#2': say_sc_medians, V + 'CENSUS-full-matrix-2026-09-14.md#4': say_sc_census,
       V + 'RESULT-gemini-level8-chainD-2026-09-24.md#2': say_chain_d_more, V + 'AMENDMENT-gemini-level8-2026-09-16.md#2': say_amend8, V + 'RESULT-gemini-level8-chainF-2026-09-24.md#2': say_chain_f_more,
       V + 'RESULT-gemini-level7-2026-09-19.md': say_level7}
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
    'RESULT-amend16-driver-2026-09-02.md': ('## ⚠️ ERRATUM 3 (2026-12-23, bench)', '43aa646d56cf'),
    'RESULT-DT-sonnet-probe-2026-09-02.md': ('## ⚠️ ERRATUM 3 (2026-12-23, bench)', 'a547c448a136'),
    'RESULT-DY-deepswe-scout-2026-09-02.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '93c4ff404019'),
    'RESULT-amend11-stageC-2026-09-01.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '9eb776902898'),
    'RESULT-amend13-AW-2026-09-02.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '7cbb5399c4ca'),
    'RESULTS-stage0-2026-08-29.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', 'bd83c232d791'),
    'RESULT-o90-stage1-truth-axis-2026-10-31.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', 'c03604a4a9a1'),
    'RESULT-o90-stage1-rowR-2026-10-28.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', 'cee1f335fdd0'),
    V + 'RESULT-statement-arm-2026-09-09.md': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '9b321132012d'),
    V + 'RESULT-stepg-opus-specchange-2026-09-29.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', 'e069ce0c3a87'),
    V + 'CENSUS-full-matrix-2026-09-14.md#2': ('## ADDENDUM 58, NOTE 1 (2026-12-23, bench)', '3cf6675d8346'),
    V + 'DIFF-O57-remeter-2026-10-13.md': ('## NOTE (2026-12-23, bench)', '56c09dee5eb1'),
    V + 'RESULT-claude-blockO-2026-09-21.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', '62803a915ca4'),
    V + 'RESULT-claude-blockSG-2026-09-21.md': ('## ⚠️ ERRATUM 1 (2026-12-23, bench)', '8a5810704f80'),
    V + 'RESULT-claude-blockSS-2026-09-21.md#2': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', 'a772eee42054'),
    V + 'RESULT-claude-blockSBS-2026-09-21.md#2': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '851dcbdb82a3'),
    V + 'RESULT-claude-blockOS-2026-09-21.md#2': ('## ⚠️ ERRATUM 2 (2026-12-23, bench)', '118c75230606'),
    V + 'CENSUS-full-matrix-2026-09-14.md#3': ('# ⚖️ ADDENDUM 61', 'd4dd4981824c'),
    V + 'RESULT-claude-blockSC-2026-09-21.md#2': ('## NOTE 1 (2026-12-23, bench)', '646f805c2fd3'),
    V + 'CENSUS-full-matrix-2026-09-14.md#4': ('## ADDENDUM 61, NOTE 2 (2026-12-23, bench)', 'a5b12a1c4866'),
    V + 'RESULT-gemini-level8-chainD-2026-09-24.md#2': ('## ⚠️ ERRATUM 3 (2026-12-23, bench)', 'c0cd828c964c'),
    V + 'RESULT-gemini-level8-chainF-2026-09-24.md#2': ('## NOTE 2 (2026-12-23, bench)', '8d9577befa4a'),
    V + 'AMENDMENT-gemini-level8-2026-09-16.md#2': ('## NOTE 3 (2026-12-23, bench)', '557971445824'),
    V + 'RESULT-gemini-level7-2026-09-19.md': ('## ⚠️ ERRATUM 7 (2026-12-23, bench)', '0e96bd5c786f'),
}


def say(path):
    return SAY[next(p for p in (path, path + '.md', V + path + '.md') if p in SAY)]()


def stand(D, name):
    """for a checker on result_blocks: each sentence stands in the document, once"""
    for s in say(name): D.phrase(s)


def block(path):
    return block_stage3() if 'stage3' in path else block_places() if path.endswith('CENSUS-full-matrix-2026-09-14.md#3') else []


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
        named = [os.path.relpath(os.path.abspath(a), REPO) for a in sys.argv[sys.argv.index('--check') + 1:]]; assert set(named) <= {p.split('#')[0] for p in SAY}, named; asked = [p for p in SAY if not named or p.split('#')[0] in named]; bad = [(p, b) for p in asked for b in wrong(p)]
        for p, b in bad: print('RED %s: %s' % (p, b))
        print('reason_notes: %d errata, FAILS: %s' % (len(asked), len(bad) or 'NONE')); print('  NOT compared: the rest of these files; whether a reason is the right one'); sys.exit(1 if bad else 0)
    for path in SAY:
        print('\n' + path)
        for l in block(path) + say(path): print('    ' + l)

#!/usr/bin/env python3
"""void_cells.py [--check | --selftest | --text]: the two Gemini cells that levels 6 and 7 void because "the arm never reached the subject". It had reached both.

`l7cpbs03` said the token of its briefing late, and the lead ruled that it is scored. `l6vgfs02` never said it and stays void. No model is called, and every table of record stays as it is printed. This program computes
  - the figures of level 7 that `l7cpbs03` touches, without it (these have to be the printed ones) and with it, and its row in the correctness tables by the instrument of record, tables_correctness_v3.py, with the verdict of score.tsv;
  - the tables of tokens, dollars and wall time without `l6vgfs02`, by the instruments of record, unchanged: tables_v2.py (without and with O57's list of sub-agents) and tables_v3.py, from three states: the tables as printed,
    the state that census ADDENDUM 52 ruled, and that state without the eight MODEL-SEAM cells of ADDENDUM 59 as well. recut_diff.py of 2026-11-20 prints the rows that differ.

  void_cells.py             writes moved.txt beside itself
  void_cells.py --text      prints the nine notes, each figure from the tables
  void_cells.py --check     1 unless the instruments print the tables of record, no sign turns, no row of another condition moves, moved.txt comes out again, and each note stands in its file once, word for word
  void_cells.py --selftest  a row, a sign, a verdict, a figure or a word of a note or of moved.txt changed: each has to be red, for its own reason"""
import functools, os, re, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__)); EV = os.path.dirname(HERE); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(EV, 'agy-three-cells-priced-2026-12-23'))
import price
from price import seam, r

OUT, BACK = 'l6vgfs02', 'l7cpbs03'
V2, O57, COST = 'RESULT-descriptive-tables-v2-2026-09-27.md', 'RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md', 'RESULT-cost-tables-v3-2026-09-29.md'
CENSUS, RIGHT, L6, L7 = 'CENSUS-full-matrix-2026-09-14.md', 'RESULT-correctness-tables-v3-2026-10-01.md', 'RESULT-gemini-level6-2026-09-17.md', 'RESULT-gemini-level7-2026-09-19.md'
RETAIN, REC6 = 'MEASUREMENT-l7-retention-decomposition-2026-09-19.md', 'RECORD-l6-agy-tokens-2026-09-17.md'
STATES = 'as printed', 'ADDENDUM 52', 'ADDENDUM 52 and 59'
# currency -> (the file, its tables of medians, its tables of ratios by field)
TABLES = {'tokens': (V2, ('## T1 ', '## T2 ', '## T3 '), {'greenfield': '## T4 ', 'brownfield': '### brownfield ratios'}), 'tokens with sub-agents': (O57, ('## T1 ', '## T2 ', '## T3 '), {'greenfield': '## T4 ', 'brownfield': '### brownfield ratios'}),
          'dollars': (COST, ('## $1 ', '## $2 ', '## $3 '), {'greenfield': '## $4 ', 'brownfield': '### $ brownfield'}), 'wall': (COST, ('## W1 ', '## W2 ', '## W3 '), {'greenfield': '## W4 ', 'brownfield': '### W brownfield'})}
HOME = '`evidence/agy-void-cells-2026-12-23/`'; LABEL = {V2: 'descriptive-v2', O57: 'descriptive-v2-O57', COST: 'cost-v3'}; big = r.big
SAID = {L6: '(VOID — the arm was never delivered)', L7: '`l7cpbs03` reads `VOID(NO-BRIEFING)` / `ARM-NOT-RECEIVED` / `done_reason=NO-FIRST-RESULT` — the arm never reached the subject', CENSUS: 'l7cpbs03 is VOID(NO-BRIEFING): the arm never reached the subject'}
once = functools.lru_cache(None); moved_rows, tab, flat, rows_of = once(seam.moved), once(seam.table), once(r.flat), once(lambda *p: r.rows(r.read(*p)))      # the self-test asks the same of the same text hundreds of times
PAIRS = [(m, p) for m in ('flash', 'pro') for p in ('Crc32', 'FreeList', 'LRU', 'LZW')]


def runs():
    """(file, state) -> (what its instrument prints, the same without OUT); and the correctness tables, from two states, (as they are, with the verdict of BACK)"""
    record, listed, steps = r.read(r.MAP), r.read(r.O57, 'addT.tsv'), r.read(price.COSTS, 'agy-steps-raw.tsv'); seam.TOOLS['descriptive-v2'] = ('tables_v2.py', r.MAP, ())
    eight = {x['cell'] for x in r.rows(r.read(EV, 'agy-subagent-models-2026-12-23', 'cells.tsv')) if x['flag'] == 'MODEL-SEAM'}; ruled = r.ruled_map(record)
    maps = dict(zip(STATES, (record, ruled, seam.less(ruled, eight)))); tools = {V2: lambda m: seam.ran('descriptive-v2', m), O57: lambda m: r.ran(m, listed), COST: lambda m: price.tables(m, steps)}
    T = {(f, s): (tool(m), tool(seam.less(m, {OUT}))) for f, tool in tools.items() for s, m in maps.items()}
    text = r.read(seam.CMAP); head = text.split('\n')[0].split('\t'); at = head.index('verdict_source'); lines = text.split('\n'); i, = [n for n, l in enumerate(lines) if l.split('\t')[head.index('cell'):][:1] == [BACK]]
    f = lines[i].split('\t'); f[at] = 'tsv|evidence/agy-void-cells-2026-12-23/score.tsv|cell=%s|suite|tests|end' % BACK; new = '\n'.join(lines[:i] + ['\t'.join(f)] + lines[i + 1:])
    for s, m in ((STATES[0], lambda t: t), (STATES[2], lambda t: seam.less(r.ruled_map(t), eight))): T[RIGHT, s] = seam.ran('correctness-v3', m(text)), seam.ran('correctness-v3', m(new))
    return T


def level7(rows, late):
    """the figures of level 7, without BACK or with it"""
    S = [x for x in rows if x['verdicts'] not in ('INCOMPLETE', 'NOT-SCORED') or (late and x['cell'] == BACK)]; ok = lambda x: x['cell'] == BACK or x['verdicts'].split('|')[-1] == 'PASS'
    band = lambda m, p, a: sorted(float(x['retained']) for x in S if m in x['served'] and x['ret_task'] == p and x['arm'] == a); med = statistics.median; pool = [x for x in S if 'TRUNCATED' not in x['verdicts']]
    col = lambda a, k: sorted(float(x[k]) for x in pool if x['arm'] == a); q = [x for x in S if 'pro' in x['served'] and x['arm'] == 'salt-diet']; b = band('pro', 'Crc32', 'salt-diet'); plain = band('pro', 'Crc32', 'plain')
    return dict(scorable=len(S), passes=sum(map(ok, S)), pro='%d of %d' % (sum(map(ok, q)), len(q)), band='%.3f [%.3f-%.3f], n = %d' % (med(b), b[0], b[-1], len(b)), plain='%.3f-%.3f' % (plain[0], plain[-1]),
                lower=sum(med(band(m, p, 'salt-diet')) < med(band(m, p, 'plain')) for m, p in PAIRS), apart=sum(band(m, p, 'salt-diet')[-1] < band(m, p, 'plain')[0] for m, p in PAIRS), n=len(col('salt-diet', 'T')),
                **{k: (med(col('salt-diet', k)), med(col('salt-diet', k)) / med(col('plain', k)), col('salt-diet', k)) for k in ('T', 'out', 'wall_s')})


def retention(D, late):
    """(the row Pro Crc32 of the decomposition, in how many of the 8 pairs salt-diet is lower), without BACK or with it"""
    gone = {'l7cfss02', 'l7cfss03'} | (set() if late else {BACK}); med = statistics.median; P = {x['cell']: x for x in L7ROWS}
    v = lambda m, p, a, k: med(float(x[k]) for x in D if x['cell'] not in gone and x['task'] == p and x['arm'] == a and m in P[x['cell']]['cond'])
    return tuple('%.3f' % v('pro', 'Crc32', 'salt', k) if k != 'growth' else '%.2fx' % v('pro', 'Crc32', 'salt', k) for k in ('retained', 'surv', 'growth')), {k: sum(v(m, p, 'salt', k) < v(m, p, 'plain', k) for m, p in PAIRS) for k in ('retained', 'surv', 'growth')}


L7ROWS = r.rows(r.read(r.V3, 'RESULT-gemini-level7-2026-09-19-cells.tsv'))


@once
def decomposition():
    return r.rows('\n'.join(l for l in r.read(r.V3, 'l7-retention-decomp.tsv').split('\n') if not l.startswith('#')))


def judge(T, docs, score, seen):
    """(moved.txt, file -> its note, complaints)"""
    M = {x['cell']: x for x in rows_of(r.MAP)}; bad = []; K = M[OUT]['model'], M[OUT]['problem']; J = M[BACK]['model'], M[BACK]['problem']
    for f, said in SAID.items():
        if said not in flat(docs[f]): bad.append('the sentence that the note corrects is not in ' + f)
    # the score, against the public table of 2026-12-23 that had it before the ruling
    given, = [x for x in rows_of(EV, 'brownfield-given-defect-2026-12-23', 'given.tsv') if x['cell'] == BACK]; S = {x['cell']: x for x in score}; me, it = S[BACK], S['the given file']
    if (me['suite'], me['tests'], me['file_sha256']) != ('PASS', given['tests'], given['sha256']) or it['file_sha256'] != given['given_sha256'] or it['tests'] != '%d/6' % (6 - int(given['given_fails'])): bad.append('the score is not that of given.tsv')
    if [x['cell'] for x in seen if x['state'] == 'late'] != [BACK] or len(seen) != 16 or sum(x['state'] == 'UNMEASURED' for x in seen) != 10: bad.append('briefing.tsv has other cells')
    for f in (V2, O57, COST, RIGHT):
        if not {l for l in T[f, STATES[0]][0].split('\n') if l.startswith('| ')} <= set(docs[f].split('\n')): bad.append('CONTROL FAILED: the instrument does not print the tables of ' + f)
    for (f, s), (old, new) in T.items():
        for f2, medians, ratios in TABLES.values():
            if f2 != f: continue
            for h in (*medians, *ratios.values()):
                a, b = tab(old, h), tab(new, h)
                if set(a) != set(b): bad.append('a row is lost: %s, %s' % (h, s)); continue
                for k in a:
                    for i, (x, y) in enumerate(zip(a[k], b[k])):
                        if x != y and not (k == K and (h, i) in ((medians[0], 1), (ratios['greenfield'], 0))): bad.append('another condition moves: %s %s, %s' % (h, k, s))
                        if h in ratios.values() and (r.sign(x) not in (None, r.sign(y)) or r.sign(y) is False): bad.append('a sign turns or is lost: %s %s, %s' % (h, k, s))
    pair = lambda cur, s=STATES[0]: tuple((tab(t, TABLES[cur][1][0])[K][1], tab(t, TABLES[cur][2]['greenfield'])[K][0]) for t in T[TABLES[cur][0], s])
    left = lambda s: sorted(x[5] for x in ([y.strip() for y in l.strip('| ').split('|')] for l in T[V2, s][1][T[V2, s][1].index(r.PERCELL):].split('\n') if l.startswith('| gemini')) if x[:5] == [M[OUT][k] for k in ('model', 'problem', 'field', 'arm', 'extras')])
    goes = lambda cur, s=STATES[0]: 'median %s → %s, salt-diet ÷ plain %s → %s' % tuple(x for p in zip(*pair(cur, s)) for x in p)
    if any(pair(cur) != pair(cur, STATES[1]) for cur in TABLES): bad.append('from ADDENDUM 52 the row is another')
    if len(left(STATES[0])) != 2 or len(left(STATES[2])) != 1: bad.append('other counts of cells are left')
    one = '`%s`' % ' '.join(left(STATES[2])); three = [pair(cur, STATES[2]) for cur in ('tokens with sub-agents', 'dollars', 'wall')]
    row = [l for l in docs[CENSUS].split('\n') if l.startswith('| Flash, LZW greenfield |') and l.count('→') == 4]
    if len(row) != 1 or [x.split(' → ')[1].strip() for x in row[0].split('|')[2:5]] != [p[0][1] for p in three]: bad.append('§BF3 of ADDENDUM 59 has other figures in the row of ' + OUT)
    # correctness: one row of P2, one brownfield sign
    B, SG = '## P2 ', '### Brownfield signs'
    for s in (STATES[0], STATES[2]):
        for h in ('## P1 ', B, '## P3 ', '## P4 ', SG):
            a, b = (tab(t, h) for t in T[RIGHT, s]); diff = [(k, i, x, y) for k in a for i, (x, y) in enumerate(zip(a[k], b[k])) if x != y]
            if diff != {B: [(J, 1, '2 / 2 (+1 unscorable)', '3 / 3')], SG: [(J, 0, '?', '=')]}.get(h, []) or set(a) != set(b): bad.append('the correctness tables move otherwise: %s, %s' % (h, s))
    count = [re.search(r'PASS (\d+) · FAIL (\d+) · CENSORED (\d+) · UNSCORABLE (\d+)', t).groups() for t in T[RIGHT, STATES[0]]]
    # level 7 under both readings
    a, b = level7(L7ROWS, False), level7(L7ROWS, True); flat7 = flat(docs[L7]); num = lambda x: '{:,.10g}'.format(x)
    for w in ('%d scorable · %d FULL PASS' % (a['scorable'], a['passes']), a['pro'].replace(' of ', ' / '), a['band'].replace(', n = ', ' n='), 'n = 42 plain, %d salt-diet' % a['n'], '%s %s %s' % (big(int(a['T'][0])), big(int(a['out'][0])), a['wall_s'][0]), '%.3fx %.3fx %.3fx' % tuple(a[k][1] for k in ('T', 'out', 'wall_s')), 'SAME DIRECTION IN %d OF 8' % a['lower'], '%d on DISJOINT' % a['apart']):
        if w not in flat7 and w not in flat7.replace('7 of 8 pairs, 4', 'SAME DIRECTION IN 7 OF 8 · 4').replace('IT MOVES IN THE SAME DIRECTION IN 7 OF 8', 'SAME DIRECTION IN 7 OF 8'): bad.append('CONTROL FAILED: level 7 does not print "%s"' % w)
    if (a['lower'], a['apart']) != (b['lower'], b['apart']): bad.append('a direction or a disjoint band of level 7 changes')
    x, = [x for x in L7ROWS if x['cell'] == BACK]; main, = [c for c in rows_of(EV, 'agy-subagent-models-2026-12-23', 'models.tsv') if c['cell'] == BACK and c['role'] == 'main']; held = [t for t in rows_of(EV, 'agy-held-turns-2026-12-23', 'turns.tsv') if t['cell'] == BACK and t['ended_by'] == 'message']
    stuck = {t['cell'] for t in rows_of(EV, 'agy-held-turns-2026-12-23', 'turns.tsv') if t['ended_by'] == 'message' and int(t['turn_s']) >= 1800 and int(t['commands_open']) and int(t['silent_s']) >= 600}; alike = sorted(x['cell'] for x in L7ROWS if x['cell'] in stuck - {BACK} and x['arm'] == 'salt-diet' and 'TRUNCATED' not in x['verdicts'] and x['verdicts'] not in ('INCOMPLETE', 'NOT-SCORED'))
    whole = sum(int(main[k]) for k in ('input', 'cache_read', 'output')); mid = {k: (b[k][2][len(b[k][2]) // 2 - 1], b[k][2][len(b[k][2]) // 2]) for k in ('T', 'out', 'wall_s')}; still = sum(int(t['silent_s']) for t in held)
    if not (whole < mid['T'][0] and int(main['output']) < mid['out'][0] and float(x['wall_s']) - still > mid['wall_s'][1] and len(held) == 2 and all(int(t['turn_s']) >= 1800 for t in held)): bad.append('the medians of level 7 turn on the meter or the clock of ' + BACK)
    D = decomposition(); (p0, c0), (p1, c1) = retention(D, False), retention(D, True)
    if c0 != c1 or not ('%d of 8' % c0['retained'] in docs[RETAIN] and 'SURVIVAL  salt below plain in %d of 8' % c0['surv'] in docs[RETAIN]) or not all(v.lstrip('0') in docs[RETAIN] for v in p0): bad.append('the decomposition moves, or its control failed')
    why = 'Its briefing did reach it, and that it never did is wrong: the agent had the file whole in its first minute. It never said the token of the briefing in a reply, so by rule 4 of `AMENDMENT-briefing-receipt-2026-09-10.md` §2 it is void, and it did no work after that minute'
    head = '`%s` (Flash, LZW greenfield, salt-diet) is void: level 6, §3 and its ERRATUM 3. %s. ' % (OUT, why); keeps = '**These tables count it, because the registration says so:** '
    found = 'The tables above stay the ones of record. What follows was found afterwards and is not registered.\n**Without the cell no sign turns and no other condition moves.** The row of LZW greenfield on Flash, salt-diet:\n'
    rest = lambda curs: 'The median rests on two cells then. From the state of census ADDENDUM 52 the same figures come out. Without the eight MODEL-SEAM cells of ADDENDUM 59 as well one cell is left (%s): %s.\nEvery row that moves: `evidence/agy-void-cells-2026-12-23/moved.txt`.\n' % (one, '; '.join((cur + ', ' if len(curs) > 1 else '') + goes(cur, STATES[2]) for cur in curs))
    back = '`%s` (Pro, Crc32 brownfield, salt-diet), which level 7 had void for the same reason, stays in these tables rightly: it is scored now (level 7, ERRATUM 6).' % BACK; title = '## NOTE (2026-12-23, gemini) on `%s`, a void cell that these tables count — appended; the tables above stay as they are printed\n' % OUT
    d1 = 'its §D1 takes every cell of record, and ADDENDUM 2 held to that. '; ratio = lambda k: '%.3fx → %.3fx' % (a[k][1], b[k][1]); both = lambda k: '%s → %s' % (num(a[k][0]), num(b[k][0]))
    notes = {V2: title + head + keeps + d1 + found + '- ' + goes('tokens') + '\n' + rest(['tokens']) + back + '\n',
             O57: title + head + keeps + d1 + found + '- ' + goes('tokens with sub-agents') + '\n' + rest(['tokens with sub-agents']) + back + ' The ≥ that the ADDENDUM of 2026-12-23 puts before the median and the ratio of its condition is this cell\'s: the meter missed the end of its phase.\n',
             COST: title + head + keeps + 'its §V1 takes the population of v2 and drops no cell. The VOID(UNDERSTATED) of its §V3 is a void meter and not a void cell. ' + found + '- Dollars: %s\n- Wall time: %s\n' % (goes('dollars'), goes('wall')) + rest(['dollars', 'wall']) + back + ' So of the two figures that the addendum on the three Pro cells gives for its condition, the one with the cell is the one to read. NOTE 1 says of `%s` that its reason is not on record. That stands: why its last request had no answer for six hours is not known.\n' % OUT,
             RIGHT: '## NOTE (2026-12-23, gemini) on `%s`, which has a verdict now — appended; the tables above stay as they are printed\n' % BACK + 'The row of `%s` says UNSCORABLE, for level 7 had not scored it. Level 7\'s ERRATUM 6 has why it was scored later and that the ruling was not blind. The verdict is PASS, %s. Both readings, the second by the instrument of record with that verdict in its row:\n' % (BACK, me['tests'])
             + '- P2, Pro Crc32 brownfield, salt-diet without the statement: 2 / 2 (+1 unscorable) → 3 / 3. The rate is 1 in both, as is plain\'s.\n- The brownfield sign of that row: `?` → `=`. P4 has greenfield only and does not move.\n- The cells: PASS %s → %s, UNSCORABLE %s → %s; FAIL %s and CENSORED %s stay.\n' % (count[0][0], count[1][0], count[0][3], count[1][3], count[1][1], count[1][2])
             + 'No other row moves, also without the MODEL-SEAM cells and from the state of census ADDENDUM 52. `%s` stays UNSCORABLE. Source: %s.\n' % (OUT, HOME),
             L7: '## ⚠️ ERRATUM 6 (2026-12-23, gemini, on the lead\'s ruling): `%s` did receive its arm. It is scored, and it passes; both readings are given. APPENDED; everything above is unchanged.\n' % BACK
             + '**What is wrong above.** §1b, §3 and §7 say that the arm never reached the subject. The gate looks for the briefing\'s token in the client\'s result lines, and no result line of this cell has it. The client\'s own transcript has more. The agent was shown `AGENTS.md` whole at 12:26:11Z, 50 s after its start. It landed, and it wrote the token as its own text at 13:25:54Z.\n'
             + '**How much that echo is worth.** It answers the closing probe of 13:25:22Z, and the agent had opened the file again for it. To the first request it gave no visible answer: none of the five replies before 13:25:54Z has the token. The client\'s summary of 12:30:02Z has it and says that no visible message had been sent. A second one, of 12:38:33Z, has it too and says that the reply with it "has been completed", which the replies do not bear out. That the agent had the briefing while it worked is shown by the first reading and these summaries, and not by the echo.\n'
             + '**The ruling, which was not blind.** Rule 4 of `AMENDMENT-briefing-receipt-2026-09-10.md` §2 voids a cell with no echo, and the scorer asks whether the subject ever produced the token: `ah07lzw` was scored so (`RESULT-agy-lzw-briefed-2026-09-11.md`, §3). By that rule this cell is late and not void. Both texts are older than the cell. But when the lead ruled, that its file passes had been public since that morning (`evidence/brownfield-given-defect-2026-12-23/`), and it favours salt-diet. So nothing above is replaced, and every figure stands here twice.\n'
             + '**The score.** The suite of record ran once, on a copy: %s, TESTS %s. The given file reads %s in the same run. The delivered file is unchanged and is the one that was landed.\n**Without the cell, as printed → with it:**\n' % (me['suite'], me['tests'], it['tests'])
             + '- Scorable cells %d → %d, full passes %d → %d. Pro salt-diet %s → %s.\n- §1\'s band, Pro Crc32 salt-diet: %s → %s. Plain\'s is %s, so the two stay disjoint. The direction holds in %d of 8 pairs and %d bands are disjoint, both ways. §1b had taken the cell out on the false premise.\n' % (a['scorable'], b['scorable'], a['passes'], b['passes'], a['pro'], b['pro'], a['band'], b['band'], a['plain'], b['lower'], b['apart'])
             + '- §7\'s pool: %d → %d salt-diet cells. Median T %s (%s), median output %s (%s), median wall %s s (%s).\n' % (a['n'], b['n'], both('T'), ratio('T'), both('out'), ratio('out'), both('wall_s'), ratio('wall_s'))
             + 'The cell is in the pool by the scorer\'s own sign of a truncated cell, a line of the client\'s in its error file: there is none. Yet two of its three turns ended at the client\'s limit of 1,800 s with a search of the whole disk open, and nothing moved in %s s of them; and the meter lacks its last %s tokens. No median above would be another without that time or with those tokens. %s other salt-diet cells of that pool (%s) had such a turn too, at that limit with a command open and nothing moving for ten minutes or more, and they are in it without a flag. This cell is treated as they are.\n' % (big(still), big(whole - int(x['T'])), {2: 'Two'}[len(alike)], ', '.join('`%s`' % c for c in alike))
             + 'What does not move: §1\'s refusal to read a pass rate as an arm result, §4, §5, §6 and the list of §K7 voids. Sources: %s.\n' % HOME,
             L6: '## ⚠️ ERRATUM 3 (2026-12-23, gemini): the briefing did reach `%s`. It stays VOID, for another reason. APPENDED; everything above is unchanged.\n' % OUT
             + '§1 and §7 say that "the arm was never delivered", and §3 takes from the client\'s stream, in which the token stands nowhere, that this cell is of another kind than the three. The client\'s own transcript has what the stream leaves out. A tool showed the agent lines 165 to 181 of `AGENTS.md`, the token among them, at 15:59:46Z, 16 s after its start, and lines 1 to 164, the rest, at 15:59:48Z. The token stands in the agent\'s thinking at 15:59:50Z and 16:00:01Z, and in no reply.\n'
             + '**It stays out of every denominator and of the cost pool.** Rule 4 of `AMENDMENT-briefing-receipt-2026-09-10.md` §2 voids a cell with no echo, and what §3 says of its work stands: none. So where §1 and §7 have "the arm was never delivered", they should have "no echo, and no work after its first minute". No figure moves.\n'
             + '**Why it did no work is not known.** Its last request had no answer for six hours. The first error that the client wrote is of 22:01:31Z, the second in which the cell was ended. The fifteen after it are the client calling a proxy that was gone.\n'
             + '**Another reading of the same state exists.** `nabhfs03` of block NA also has the token in its thinking and in no reply, and the non-author read of that block counts it as a result, because the briefing was in context. The lead ruled on `%s` by the echo. All 16 cells that the gate held: %s.\n' % (OUT, HOME),
             CENSUS: '## NOTE (2026-12-23, gemini) on §P2, §Q4 and §BF3: the arm did reach the two void cells of levels 6 and 7 — appended; no count moves\n'
             + '- **§Q4, `%s`:** the agent read its briefing in its first minute and said the token late. By the lead\'s ruling it is scored, PASS %s. Its condition is DONE on 3 of 3 cells with it and on 2 of 3 without it, and full passes are 3 of 3 or 2 of 2. The ruling was not blind; level 7\'s ERRATUM 6 has both readings.\n' % (BACK, me['tests'])
             + '- **§P2, `%s`:** it had read its briefing too. It stays VOID because it never said the token in a reply, and it did no work after its first minute. Its condition stays DONE on 2 of its 3 cells (level 6, ERRATUM 3).\n' % OUT
             + '- **§BF3, the row "Flash, LZW greenfield":** it still counts `%s`. Without it one cell is left there, %s, and the ratios after the arrows read %s in tokens, %s in dollars and %s in wall time, and not %s, %s and %s. The %s was the clock of the void cell. No sign turns.\n' % (OUT, one, *(p[1][1] for p in three), *(p[0][1] for p in three), three[2][0][1])
             + 'Found afterwards, not registered. The tables of tokens, dollars, wall time and correctness each have a note. Source: %s. **The pilot\'s line is unchanged: DONE 181 · OWED 0 · BLOCKED 0 · INEXPR 16 · DECLARED 3 = 200.**\n' % HOME,
             RETAIN: '## NOTE (2026-12-23, gemini) on the population of §2 — appended; everything above is unchanged\n' + 'This file leaves `%s` out, as level 7 §1b did. By level 7\'s ERRATUM 6 the cell did receive its arm. With it the salt-diet side of the row Pro Crc32 reads %s, %s and %s (retained, survival, growth) and not %s, %s and %s. No direction changes: salt-diet is lower in %d of 8 pairs by `retained` and in %d of 8 by survival, both ways. §4\'s medians over all 84 cells had it already.\n' % (BACK, *p1, *p0, c1['retained'], c1['surv']),
             REC6: '## NOTE (2026-12-23, gemini) on the reason of a void — appended; no figure moves\n' + '§7 and the table of cells say of `%s` that the arm was never delivered. The agent had read its briefing in its first minute. The cell is void because it never said the token, and it did no work after that minute (`%s`, ERRATUM 3).\n' % (OUT, L6)}
    made = ''.join('##### %s without %s, from the state: %s\n%s' % (LABEL[f], OUT, s, moved_rows(LABEL[f], *T[f, s])) for f, s in T if f != RIGHT and s != STATES[1]) + '##### correctness-v3 with the verdict of %s, from the state: %s\n%s' % (BACK, STATES[0], moved_rows('correctness-v3', *T[RIGHT, STATES[0]]))
    return made, notes, bad


def check(T, docs, score, seen, moved):
    made, notes, bad = judge(T, docs, score, seen)
    return bad + ['moved.txt does not come out again'] * (made != moved) + ['%s: the note does not stand there once, word for word' % f for f, t in notes.items() if docs[f].count('\n' + t) != 1]


def selftest(T, docs, score, seen, moved):
    _, notes, _ = judge(T, docs, score, seen); jobs = []; plant = lambda what, why, **k: jobs.append((what, why, k))
    for f, said in SAID.items(): w = said.split()[-1]; plant('%s says something else' % f, 'the sentence that the note corrects', docs=dict(docs, **{f: docs[f].replace(w, 'x' + w)}))
    for i, x in enumerate(score):
        for k, v in (('tests', '5/6'), ('file_sha256', 'f' * 64), ('suite', 'FAIL' if i == 0 else None)):
            if v: plant('another %s in score.tsv, row %d' % (k, i), 'the score is not that of given.tsv', score=score[:i] + [dict(x, **{k: v})] + score[i + 1:])
    for i, x in enumerate(seen): plant('another state of %s in briefing.tsv' % x['cell'], 'briefing.tsv has other cells', seen=seen[:i] + [dict(x, state='UNMEASURED' if x['state'] == 'late' else 'late')] + seen[i + 1:])
    for (f, s), (old, new) in T.items():
        for h in [h for f2, m, q in TABLES.values() if f2 == f for h in (*m, *q.values())] if f != RIGHT else ['## P1 ', '## P2 ', '## P3 ', '## P4 ', '### Brownfield signs'] * (s == s):
            start = new.index('\n' + h) + 1; l = next(l for l in new[start:].split('\n') if l.startswith('| gemini')); at = new.index(l, start); fields = l.split(' | '); swap = lambda x: new[:at] + ' | '.join(fields[:2] + [x] + fields[3:]) + new[at + len(l):]; put = lambda t: T | {(f, s): (old, t)}
            if f == RIGHT: plant('a figure of another row: %s %s' % (h, s), 'the correctness tables move otherwise: ' + h, T=put(swap('0 / 3'))); continue
            plant('a figure of another condition: %s %s' % (h, s), 'another condition moves: ' + h, T=put(swap('123'))); plant('a row is gone: %s %s' % (h, s), 'a row is lost: ' + h, T=put(new[:at] + new[at + len(l):]))
            if h in [v for _, _, q in TABLES.values() for v in q.values()]:
                l = next(l for l in new[start:].split('\n') if l.startswith('| gemini') and r.sign(l.split(' | ')[2]) is True); at = new.index(l, start); fields = l.split(' | ')      # a row that has a ratio to lose
                plant('a ratio under 1: %s %s' % (h, s), 'a sign turns or is lost: ' + h, T=put(swap('0.50'))); plant('a ratio is lost: %s %s' % (h, s), 'a sign turns or is lost: ' + h, T=put(swap('—')))
    for f in (V2, O57, COST, RIGHT): l = next(l for l in T[f, STATES[0]][0].split('\n') if l.startswith('| gemini')); plant('a row of record changed in ' + f, 'CONTROL FAILED: the instrument', docs=dict(docs, **{f: docs[f].replace(l, l + ' ')}))
    plant('§BF3 has another ratio', '§BF3 of ADDENDUM 59 has other figures', docs=dict(docs, **{CENSUS: docs[CENSUS].replace('≥ 5.64 → ≥ 2.84', '≥ 5.64 → ≥ 2.85')}))
    for old, new in (('75 FULL PASS', '74 FULL PASS'), ('15 / 20', '14 / 20'), ('0.236 [0.224-0.246]', '0.236 [0.224-0.247]'), ('33 salt-diet', '34 salt-diet'), ('13,871,972', '13,871,973')): plant('level 7 prints %s' % new, 'CONTROL FAILED: level 7', docs=dict(docs, **{L7: docs[L7].replace(notes[L7], '').replace(old, new)}))
    plant('the decomposition prints another survival', 'the decomposition moves, or its control failed', docs=dict(docs, **{RETAIN: docs[RETAIN].replace('salt below plain in 3 of 8', 'salt below plain in 4 of 8')}))
    for m in list(re.finditer(r'\d(?=\D*\n)', moved))[::9]: plant('a digit of moved.txt at %d' % m.start(), 'moved.txt', moved=moved[:m.start()] + str((int(m[0]) + 1) % 10) + moved[m.end():])
    for f, t in notes.items():
        for m in re.finditer(r'\d+|\b(no|never|not|both|one|late|void|VOID)\b', t): plant('"%s" of the note in %s at %d' % (m[0], f, m.start()), f + ': the note', docs=dict(docs, **{f: docs[f].replace(t, t[:m.start()] + (str(int(m[0]) + 1) if m[0].isdigit() else '') + t[m.end():])}))
        plant('no note in ' + f, f + ': the note', docs=dict(docs, **{f: docs[f].replace(t, '')})); plant('two notes in ' + f, f + ': the note', docs=dict(docs, **{f: docs[f] + '\n' + t}))
    missed = []
    for what, why, k in jobs:
        try: got = check(**dict(dict(T=T, docs=docs, score=score, seen=seen, moved=moved), **k))
        except Exception as e: got = ['it died: %r' % e]
        if not any(why in x for x in got): missed.append('NOT seen%s: %s' % (' for its own reason (%s)' % got[0] if got else '', what))
    return len(jobs), missed


def main(a):
    if a not in ([], ['--check'], ['--selftest'], ['--text']): print(__doc__); return 2
    docs = {f: r.read(r.V3, f) for f in (V2, O57, COST, CENSUS, RIGHT, L6, L7, RETAIN, REC6)}; score, seen = (r.rows(r.read(HERE, f)) for f in ('score.tsv', 'briefing.tsv')); T = runs()
    if a in ([], ['--text']):
        made, notes, bad = judge(T, docs, score, seen)
        if a: print('\n'.join('%s\n%s' % x for x in notes.items()))
        else: open(os.path.join(HERE, 'moved.txt'), 'w', encoding='utf-8').write(made)
        print('\n'.join(bad) or 'no complaint', file=sys.stderr); return bool(bad)
    moved = r.read(HERE, 'moved.txt'); bad = check(T, docs, score, seen, moved)
    if a == ['--check']: print('\n'.join(bad) or 'the two cells, the rows that move and the nine notes come out again; no sign turns'); return bool(bad)
    n, missed = selftest(T, docs, score, seen, moved); print('self-test: %d changes, not as they should be: %s' % (n, '\n'.join(bad + missed) or 'none')); return bool(bad or missed) or n < 300


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

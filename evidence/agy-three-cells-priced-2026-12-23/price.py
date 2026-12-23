#!/usr/bin/env python3
"""price.py [--check | --selftest | --text]: dollars for the three Pro cells that the cost tables leave `unmeasured`.

Pro has a second, higher price for a request whose prompt is over 200,000 tokens, so the registration (V2) prices it request by request. In one phase of each of three cells the stream had lost lines, its list of steps was
short (`PARTIAL` in ../v3-cost-tables-2026-09-28/agy-steps-raw.tsv), and the registered figure is `unmeasured`. The client also keeps its own record of every request: ../agy-subagent-models-2026-12-23/models.tsv has its sums for
each conversation, by price step, with the largest prompt. This program puts those sums of the MAIN conversation in the place of the short list in those three rows, and runs the instrument of record, harness/systems-v3/tables_v3.py,
unchanged: over the cell map of record, from the state that census ADDENDUM 52 ruled, and from there without the eight MODEL-SEAM cells of ADDENDUM 59 as well. recut_diff.py of 2026-11-20 prints the rows that differ.

  price.py             writes the three *-moved*.txt beside itself
  price.py --text      prints the addendum, each figure from the tables
  price.py --check     1 unless the lists come out again, the control holds, the record is the meter and its tail in the three phases, a void cell is void in the two files that say so, and the addendum stands in the cost tables word for word
  price.py --selftest  a token, a prompt, a label, a price step, a file, a cell's flag or a figure of the text changed: each has to be red

THE CONTROL. Every other phase of record is priced from models.tsv by the same function and has to come to the dollars that the instrument reads from the stream.

A VOID CELL. The tables of cost count a cell that its level voids for its briefing. Where one of the three is such a cell (the note of the cell map says VOID), the addendum has the median and the ratio without it too.
AFTER THE METER. What came after the last result that the meter took stands in the client's record alone. To see what a loss there could do, those cells are priced once more with 10^9 tokens of output on top."""
import collections, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); EV = os.path.dirname(HERE); sys.dont_write_bytecode = True
sys.path[:0] = [os.path.join(EV, 'agy-subagent-models-2026-12-23'), os.path.join(os.path.dirname(EV), 'harness', 'systems-v3')]
import seam, tables_v3
r = seam.r; COSTS = os.path.join(EV, 'v3-cost-tables-2026-09-28'); KEYS = 'input', 'cache_read', 'output'; TIER = 200000
STATES = {'record': 'cost-v3-moved.txt', 'ruled': 'cost-v3-moved-vs-ruled.txt', 'without the eight': 'cost-v3-moved-vs-ruled-without-the-eight.txt'}
FILE, HEAD = 'RESULT-cost-tables-v3-2026-09-29.md', '## ⚖️ ADDENDUM — O37, 2026-12-23: THE PRO CELLS WITHOUT DOLLARS CAN BE PRICED FROM THE CLIENT\'S OWN RECORD. '
TITLES = {'$1': ('## $1 ', 'greenfield'), '$2': ('## $2 ', 'brownfield'), '$3': ('## $3 ', 'greenfield')}


def tables(map_text, steps, made={}):
    """what the instrument of record prints with this cell map and this list of steps"""
    if (map_text, steps) not in made:
        with tempfile.TemporaryDirectory() as d:
            ev = os.path.join(d, 'ev'); os.mkdir(ev)
            for f in os.listdir(COSTS):
                if f != 'agy-steps-raw.tsv': os.symlink(os.path.join(COSTS, f), os.path.join(ev, f))
            open(os.path.join(ev, 'agy-steps-raw.tsv'), 'w', encoding='utf-8').write(steps); open(os.path.join(d, 'map.tsv'), 'w', encoding='utf-8').write(map_text)
            p = subprocess.run([sys.executable, '-B', 'tables_v3.py', '--map', os.path.join(d, 'map.tsv'), '--ev', ev, '--out', os.path.join(d, 'out.md')], cwd=r.V3, capture_output=True, text=True)
            if not os.path.exists(os.path.join(d, 'out.md')): raise SystemExit('tables_v3.py ended %d: %s' % (p.returncode, p.stderr[-600:]))      # 1 is its own word for an unmeasured condition
            made[map_text, steps] = r.read(d, 'out.md')
    return made[map_text, steps]


def main_record(C):
    """(cell, phase) -> the client's sums for the main conversation"""
    out = collections.defaultdict(lambda: collections.Counter())
    for c in C:
        if c['role'] != 'main': continue
        s = out[c['cell'], c['phase']]
        for k in ('requests', 'empty', 'over_200k', *KEYS, *('hi_' + k for k in KEYS)): s[k] += int(c[k])
        s['max_prompt'] = max(s['max_prompt'], int(c['max_prompt']))
    return out


def filled(row, s):
    """a row of the list of steps with the client's sums in the place of the stream's"""
    over = any(s[k] > int(row['meter_' + k]) for k in KEYS); new = dict(row, coverage='EXCEEDS-METER' if over else 'COMPLETE', steps=str(s['requests'] - s['empty']), max_prompt=str(s['max_prompt']), n_over_200k=str(s['over_200k']))
    for k in KEYS: new['step_' + k], new['hi_' + k], new['lo_' + k] = str(s[k]), str(s['hi_' + k]), str(s[k] - s['hi_' + k])
    return new


def is_void(x):
    """the note of the cell map says of the cell itself, and not of another cell of its condition, that it is void"""
    return re.search(r'\bVOID\b', x['note'].split('cond:')[0]) is not None


def compute(C, R, record=None):
    """(the lists of moved rows, the addendum, complaints)"""
    record = record or r.read(r.MAP); text = r.read(COSTS, 'agy-steps-raw.tsv'); lines = text.split('\n'); head = lines[0].split('\t'); rec = main_record(C); bad = []; M = {x['cell']: x for x in r.rows(record)}
    rates = {}
    for x in r.rows(r.read(COSTS, 'rates-gemini-2026-09-29.tsv')): rates.setdefault(x['lane_label'], {})[x['tier']] = x
    asked = {(x['cell'], x['phase']): x for x in R}; short, control, out, more = {}, collections.Counter(), [lines[0]], {}; usd = lambda row: tables_v3.agy_phase_usd(row, rates)[0]
    for l in lines[1:]:
        row = dict(zip(head, l.split('\t')))
        if row.get('phase', '-') == '-': out.append(l); continue
        k = row['cell'], row['phase']; s = rec.get(k)
        if s is None: bad.append('%s phase %s: no main conversation' % k); out.append(l); continue
        new = filled(row, s)
        if row['coverage'] != 'PARTIAL':
            control[row['served']] += 1
            if usd(new) is None or abs(usd(new) - usd(row)) > 1e-9: bad.append('THE CONTROL: %s phase %s has other dollars from the record than from the stream' % k)
            out.append(l); continue
        q = asked[k]; whole = sum(s[x] for x in KEYS); short[k] = (row, s, q)
        if whole != int(q['meter_T']) + int(q['after_T']) or s['requests'] != int(q['requests']) or any(s[x] < int(row['step_' + x]) for x in KEYS): bad.append('%s phase %s: the record is not the meter and its tail' % k)
        if s['max_prompt'] > TIER or s['over_200k'] or any(s['hi_' + x] for x in KEYS): bad.append('%s phase %s: a request over the price step' % k)
        if int(q['after']): more[len(out)] = '\t'.join(dict(new, **{h: str(int(new[h]) + 10 ** 9) for h in ('step_output', 'lo_output')})[h] for h in head)
        out.append('\t'.join(new[h] for h in head))
    new, high = '\n'.join(out), '\n'.join(more.get(i, l) for i, l in enumerate(out)); void = {c for c, _ in short if is_void(M[c])}
    for c in void:
        for f, said in ('RESULT-gemini-level7-2026-09-19.md', '`%s` reads `VOID(NO-BRIEFING)`'), ('CENSUS-full-matrix-2026-09-14.md', '%s is VOID(NO-BRIEFING)'):
            if said % c not in r.flat(r.read(r.V3, f)): bad.append('%s: void in the cell map, and not in %s' % (c, f))
    eight = {x['cell'] for x in r.rows(r.read(EV, 'agy-subagent-models-2026-12-23', 'cells.tsv')) if x['flag'] == 'MODEL-SEAM'}
    ruled = r.ruled_map(record); maps = {'record': record, 'ruled': ruled, 'without the eight': seam.less(ruled, eight)}
    T = {s: (tables(m, text), tables(m, new)) for s, m in maps.items()}; X = {s: {'no void': tables(seam.less(m, void), new), 'high': tables(m, high)} for s, m in maps.items()}; files = {STATES[s]: seam.moved('cost-v3', *t) for s, t in T.items()}
    was = r.read(r.V3, FILE); row = lambda t: [l for l in t.split('\n') if l.startswith('|')]
    if row(T['record'][0]) != row(was[:was.index('\n## ⚖️ ADDENDUM')]): bad.append('CONTROL FAILED: the instrument does not print the tables of record')
    return files, words(T, X, void, short, control, M, eight, C, usd, rates, [dict(zip(head, l.split('\t'))) for l in lines[1:]]), bad


NOT_BRIEFED = '**Its level voids this cell:** level 7 (§1b, §3, §7) and census §Q4 have it as VOID(NO-BRIEFING), in no pass denominator and in no cost pool, because no result line of the client has the token of the briefing. The client\'s own transcript (`transcript_full.jsonl`, on the run box) shows that the agent did read the briefing, 50 seconds after its start. The tables of this file count the cell, in wall time as here. '


def words(T, X, void, short, control, M, eight, C, usd, rates, steps):
    big, num = r.big, lambda n: r.WORD[n] if n < len(r.WORD) else str(n); cells = sorted({c for c, _ in short}, key=lambda c: ('none', 'statement', 'spec-change').index(M[c]['extras'])); name = lambda c: '%s %s%s' % (M[c]['problem'], M[c]['field'], '' if M[c]['extras'] == 'none' else ', ' + M[c]['extras'])
    per = lambda t: {f[5]: f[6] for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in t[t.index(r.PERCELL):].split('\n') if l.startswith('| gemini'))}; old, new = map(per, T['record']); assert {c for c in new if new[c] != old[c]} == set(cells) and all(old[c] == 'unmeasured' for c in cells), 'other cells move than the three'
    column = {'none': 1, 'statement': 3, 'spec-change': 1}
    def median(c, state, i, t=None): h = '## $2 ' if M[c]['field'] == 'brownfield' else '## $3 ' if M[c]['extras'] == 'spec-change' else '## $1 '; return seam.table(t or T[state][i], h)[r.PRO, M[c]['problem']][column[M[c]['extras']]]
    def ratio(c, state, i, t=None): h = '### $ brownfield' if M[c]['field'] == 'brownfield' else '## $4 '; return seam.table(t or T[state][i], h)[r.PRO, M[c]['problem']][seam.PALE.index(M[c]['extras'])]
    for state in T:
        for h in ('## $4 ', '### $ brownfield'):
            a, b = (seam.table(t, h) for t in T[state])
            for k in a:
                for x, y in zip(a[k], b[k]): assert r.sign(x) in (None, r.sign(y)), 'a sign turned or was lost: %s' % (k,)
        assert all(r.sign(ratio(c, state, 1)) is True for c in cells) and all(r.sign(x) in (None, True) for h in ('## $4 ', '### $ brownfield') for k, v in seam.table(T[state][1], h).items() if k[0] == r.PRO for x in v), 'a ratio of Pro is not above 1'
    both_of = lambda c, state, i=1, t=None: (median(c, state, i, t), ratio(c, state, i, t)); less = {c: both_of(c, 'record', t=X['record']['no void']) for c in void}; tailed = [c for c in cells if any(int(q['after']) for (x, _), (_, _, q) in short.items() if x == c)]
    for state in T:
        assert all(both_of(c, state, t=X[state]['high']) == both_of(c, state) for c in tailed), 'more tokens after the meter would move a median of point 2'
        assert all(both_of(c, state, t=X[state]['no void']) == less[c] and r.sign(less[c][1]) is True for c in void), 'without the void cell the figures are others from another state, or the ratio is not above 1'
    right = {f[5]: f[7] for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in r.read(r.V3, 'RESULT-correctness-tables-v3-2026-10-01.md').split('\n') if l.startswith('| gemini')) if len(f) == 11}
    signs = lambda i, treat: seam.table(T['record'][i], '### $4 sign counts')[r.PRO, treat][0]; check = lambda i: re.search(r'\$ CHECK numbers (\d+) .*?unmeasured (\d+) = 200', T['record'][i]).groups(); assert check(1) == (str(int(check(0)[0]) + 3), '0')
    tail = {c: next(q for (x, _), (_, _, q) in short.items() if x == c) for c in cells}; largest = max(s['max_prompt'] for _, s, _ in short.values()); subs = collections.Counter(c['cell'] for c in C if c['role'] == 'sub' and c['cell'] in cells)
    lost = ', '.join('%d of %d in `%s`' % (s['requests'] - s['empty'] - int(row['steps']), s['requests'] - s['empty'], c) for c in cells for (x, _), (row, s, _) in short.items() if x == c); both = lambda c: '%s, ratio %s' % (median(c, 'without the eight', 1), ratio(c, 'without the eight', 1)); move = [c for c in cells if (median(c, 'without the eight', 1), ratio(c, 'without the eight', 1)) != (median(c, 'record', 1), ratio(c, 'record', 1))]
    alone = {c: sum(usd(x) or sum(int(x['meter_' + k]) * float(rates[r.PRO]['prompt<=200k'][p]) for k, p in zip(KEYS, ('input', 'cache_read', 'output_incl_thinking'))) / 1e6 for x in steps if x['cell'] == c) for c in cells}
    larger = len(re.search(r'\(EXCEEDS-METER, flagged\):\*\* ([^.]*)', T['record'][0])[1].split(', '))
    meter = ' and '.join('$%.4f for `%s`' % (alone[c], c) for c in cells if int(tail[c]['after'])); after = ' and '.join('%s tokens of %s requests in `%s`' % (big(int(q['after_T'])), num(s['requests'] - s['empty'] - int(q['in_meter'])), x) for c in tailed for (x, _), (_, s, q) in short.items() if x == c and int(q['after']))
    return '''%s**FOUND AFTERWARDS, NOT REGISTERED. APPENDED; every table above is unchanged.**
*gemini.* Source: `evidence/agy-three-cells-priced-2026-12-23/` (`price.py --check` makes this text again). No model was called.

**1. Why they had no figure.** Pro costs more for a request whose prompt is over 200,000 tokens, so §V2 prices it request by request. In one phase of each of these cells the stream had lost steps: %s.
§V2 says `unmeasured` there, and §V3 "never hand-recovered". **The registered figure stays `unmeasured`.** What follows stands beside it.

**2. What is known now.** The client keeps a record of its own for each request. Up to the last result that the meter took, it has every token of the meter. What came after that result stands in this record alone: %s.
A request that was cut off in flight leaves no entry, so nothing shows that this last part is whole. If something is missing there, the dollars of the cell are too low; no median and no ratio below would move by 0.01, however much it was. The largest prompt in the record has %s tokens, so no request in it is at the higher price.
Where the record has more than the meter, the record is priced, as the tables do for %s other cells (EXCEEDS-METER). The meter alone would give %s.

The three, all Pro and salt-diet (a list and not a table, because the checkers of this file read each table row as one of record), with the verdict of correctness v3:
%s

**3. The control.** The other %d phases of record were priced from the client's record in the same way, %d of Pro and %d of Flash. Each comes to the dollars that the tables have from the stream.

**4. What moves.** The dollar tables have %s numbers of 200 and not %s, and none is unmeasured. The three new ratios are above 1, as all the others of Pro are%s. Pro's sign counts in $4 read %s with the statement (%s before) and %s for the spec-change (%s before). No sign turns.
From the state that census ADDENDUM 52 ruled, and without the %s MODEL-SEAM cells of ADDENDUM 59, no sign turns either. %s

**5. What this does not show.** These are dollars of the main conversations, as in all the tables above. The three cells also had %s sub-agents (%s), and nobody has priced those. The client is the only source of the requests that the stream lost.
''' % (HEAD, lost, after, big(largest), num(larger), meter, '\n'.join('- `%s`, %s, %s: **%s.** %sThe median of its condition goes from %s to %s, and salt-diet ÷ plain from "%s" to %s.%s' % (c, name(c), right[c], re.sub(r'([\d.]+)', r'$\1', new[c]), NOT_BRIEFED if c in void else '', median(c, 'record', 0), median(c, 'record', 1), ratio(c, 'record', 0), ratio(c, 'record', 1), ' **Without this cell they are %s and %s.**' % less[c] if c in void else '') for c in cells), sum(control.values()), control[r.PRO], control[r.FLASH],
       check(1)[0], check(0)[0], ''.join(', and so is the one without `%s`' % c for c in cells if c in void), signs(1, 'statement'), signs(0, 'statement'), signs(1, 'spec-change'), signs(0, 'spec-change'), num(len(eight)), 'The medians and ratios of point 2 are the same there.' if not move else 'There %s.' % '; '.join('%s reads %s' % (name(c), both(c)) for c in move), sum(subs.values()), ', '.join('%d in `%s`' % (subs[c], c) for c in cells))


def check(C, R, files, doc, record=None):
    made, text, bad = compute(C, R, record)
    return bad + ['%s does not come out again' % f for f in made if made[f] != files[f]] + ['the addendum does not stand in the cost tables once, word for word'] * (doc.count('\n' + text) != 1)


def main(a):
    C, R = r.rows(r.read(EV, 'agy-subagent-models-2026-12-23', 'models.tsv')), r.rows(r.read(r.HERE, 'requests.tsv'))
    if a == ['--text']: print(compute(C, R)[1], end=''); return 0
    if not a:
        made, _, bad = compute(C, R)
        for f, t in made.items(): open(os.path.join(HERE, f), 'w', encoding='utf-8').write(t)
        print('\n'.join(bad) or 'written: ' + ', '.join(made)); return bool(bad)
    if a not in (['--check'], ['--selftest']): print(__doc__); return 2
    files, doc = {f: r.read(HERE, f) for f in STATES.values()}, r.read(r.V3, FILE); bad = check(C, R, files, doc)
    if a == ['--check']: print('\n'.join(bad) or 'the control, the three lists of moved rows and the addendum come out again'); return bool(bad)
    pool, jobs = ThreadPoolExecutor(4), []; text = compute(C, R)[1]; three = [i for i, c in enumerate(C) if c['role'] == 'main' and c['label'] != '-' and (c['cell'], c['phase']) in {('s3ft02', '1'), ('l7cpbs03', '1'), ('l8fpsr02', '1')}]; others = [i for i, c in enumerate(C) if c['role'] == 'main' and c['label'] != '-' and i not in three]
    def planted(what, why, **k):
        try: seen = check(**dict(dict(C=C, R=R, files=files, doc=doc), **k))
        except (Exception, SystemExit) as e: seen = ['it died: %s' % e]
        return None if any(why in s for s in seen) else 'NOT seen%s: %s' % (' for its own reason' if seen else '', what)
    plant = lambda what, why, **k: jobs.append(pool.submit(planted, what, why, **k)); alter = lambda i, **k: C[:i] + [dict(C[i], **k)] + C[i + 1:]
    for i in three:
        c = C[i]
        for k in KEYS: plant('a token more of %s in %s' % (k, c['cell']), 'the meter and its tail', C=alter(i, **{k: str(int(c[k]) + 1)}))
        plant('a request more in ' + c['cell'], 'the meter and its tail', C=alter(i, requests=str(int(c['requests']) + 1)))
        plant('a prompt over the price step in ' + c['cell'], 'over the price step', C=alter(i, max_prompt='200001')); plant('a request at the higher price in ' + c['cell'], 'over the price step', C=alter(i, over_200k='1', hi_input='200001', max_prompt='200001'))
        plant('the main conversation of %s called a sub-agent' % c['cell'], '', C=alter(i, role='sub'))
    for i in others[::25]: plant('a token more in ' + C[i]['cell'], 'THE CONTROL', C=alter(i, output=str(int(C[i]['output']) + 1)))
    cellmap = r.read(r.MAP); noted = lambda c, f: '\n'.join(l.rsplit('\t', 1)[0] + '\t' + f(l.rsplit('\t', 1)[1]) if '\t%s\t' % c in l else l for l in cellmap.split('\n'))
    plant('the void cell without its flag', 'word for word', record=noted('l7cpbs03', lambda n: 'cond:' + n))
    for c in 's3ft02', 'l8fpsr02': plant('%s called void' % c, 'void in the cell map, and not in', record=noted(c, lambda n: 'VOID(NO-BRIEFING); ' + n))
    for i, q in enumerate(R):
        if q['cell'] in ('l7cpbs03', 'l8fpsr02') and int(q['after']): plant('a request less after the meter in ' + q['cell'], 'word for word', R=R[:i] + [dict(q, in_meter=str(int(q['in_meter']) + 1))] + R[i + 1:])
    plant('a phase without its main conversation', 'no main conversation', C=C[:others[7]] + C[others[7] + 1:])
    for f in files: plant('a digit of ' + f, f, files=dict(files, **{f: re.sub(r'\d(?=\D*\Z)', lambda m: str((int(m[0]) + 1) % 10), files[f], count=1)}))
    for m in re.finditer(r'\d+', text): plant('a figure of the text at %d' % m.start(), 'word for word', doc=doc.replace(text, text[:m.start()] + str(int(m[0]) + 1) + text[m.end():]))
    plant('the text is not there', 'word for word', doc=doc.replace(text, '')); plant('the text stands twice', 'word for word', doc=doc + '\n' + text)
    missed = bad + [x for x in (j.result() for j in jobs) if x]; print('self-test: %d changes, not as they should be: %s' % (len(jobs), '\n'.join(missed) or 'none')); return bool(missed) or len(three) != 3 or len(jobs) < 60


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

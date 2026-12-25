#!/usr/bin/env python3
"""recut.py [--check | --selftest]: the token tables of arXiv:2609.11076 v4 and v5 with the first phases of level 8, which O57's program did not see, and with a mark for what the meter missed.

requests.tsv has the 332 phases of record of the Gemini lane, request by request (read_requests.py). addT.tsv is made from it: for each cell the tokens of its sub-agents in all its phases, and a floor where the main
conversation went on after the last result that the meter took (METER-MISSED-TAIL). It has the form of O57's addT.tsv and takes its place behind `--add-T`. The instrument of record, harness/systems-v3/tables_v2.py, runs with O57's list
(OLD) and with this one (NEW), on the cell map of record, and once more without the WEB-SERVED and the CONTENT cells, which is the state that census ADDENDUM 52 ruled. recut_diff.py of the 2026-11-20 re-cut prints the rows that differ.
No instrument is changed; dollars and walls are not touched.

  recut.py              writes addT.tsv, cells-moved.tsv and the two *-moved*.txt beside itself, and prints the sentences that the ADDENDUM and the README have to say
  recut.py --check      1 unless those four come out again, requests.tsv agrees with the second reading (second.tsv) in each phase, and with O57's own output and agy-steps-raw.tsv where they can speak, the five columns that no figure rests on agree with other tables of the tree (columns), each sentence stands in the ADDENDUM, in the README or in NOTE 2 of the cost tables, and no other figure stands in the ADDENDUM's text
  recut.py --selftest   a tail more, a tail less, tokens more or less, a phase less, a floor taken out of the list or put in, each figure of each sentence changed, a figure more: each has to be red; and the self-test of read_requests.py"""
import collections, csv, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); EV = os.path.dirname(HERE); V3 = os.path.join(os.path.dirname(EV), 'harness', 'systems-v3'); O57 = os.path.join(EV, 'o57-agy-subagent-unmetered-2026-10-13'); WEB = os.path.join(EV, 'o37-agy-web-served-2026-11-20')
MAP, RESULT, TITLE = os.path.join(V3, 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv'), os.path.join(V3, 'RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md'), '## ⚖️ ADDENDUM — O37, 2026-12-23: '
COST, NOTE = os.path.join(V3, 'RESULT-cost-tables-v3-2026-09-29.md'), '## NOTE 2 (2026-12-23, gemini)'
RULED = os.path.join(EV, 'o37-agy-other-record-recut-2026-11-25', 'descriptive-v2-O57-moved.txt'); CONTENT = os.path.join(EV, 'o37-agy-ctl-read-census-2026-11-25', 'recut', 'set-content.txt'); LABEL = 'descriptive-v2-O57'
LIST, CELLS, MOVED, MOVED_RULED = MADE = 'addT.tsv', 'cells-moved.tsv', LABEL + '-tail-moved.txt', LABEL + '-tail-moved-ruled.txt'
PRO, FLASH = 'gemini-3.1-pro-high', 'gemini-3.8-flash-high'; WORD = 'zero one two three four five six seven eight nine ten'.split(); big = '{:,}'.format; flat = lambda s: ' '.join(s.split()); num = lambda r, k: int(r[k]) if r[k] not in ('-', '') else 0
read = lambda *p: open(os.path.join(*p), encoding='utf-8').read(); rows = lambda text: list(csv.DictReader((l for l in text.split('\n') if l and not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE)); tick = lambda cells: ', '.join('`%s`' % c for c in cells)
KEY, PERCELL = ('model', 'problem', 'field', 'arm', 'extras'), '## Per-cell figures and their sources'


def ran(map_text, add, made={}):
    """what the instrument of record prints with this cell map and this list of sub-agents; the same two are not read twice in one run"""
    if (map_text, add) not in made:
        with tempfile.TemporaryDirectory() as d:
            m, a, out = (os.path.join(d, x) for x in ('map.tsv', 'add.tsv', 'out.md')); open(m, 'w', encoding='utf-8').write(map_text); open(a, 'w', encoding='utf-8').write(add)
            p = subprocess.run([sys.executable, '-B', 'tables_v2.py', '--map', m, '--add-T', a, '--out', out], cwd=V3, capture_output=True, text=True)      # it returns 1 by registration (§D2): ten conditions have no tracked figure
            if not os.path.exists(out): raise SystemExit('tables_v2.py ended %d: %s' % (p.returncode, p.stderr[-600:]))
            made[map_text, add] = read(out)
    return made[map_text, add]


def moved(old, new, label=LABEL, whole=False):
    """the rows that differ. The section with one row for each cell is left out of them: cells-moved.tsv has what changes in it"""
    with tempfile.TemporaryDirectory() as d:
        for n, t in (('old.md', old), ('new.md', new)): open(os.path.join(d, n), 'w', encoding='utf-8').write(t if whole else t[:t.index(PERCELL)])
        return subprocess.run([sys.executable, '-I', '-B', os.path.join(WEB, 'recut', 'recut_diff.py'), os.path.join(d, 'old.md'), os.path.join(d, 'new.md'), label], capture_output=True, text=True, check=True).stdout


def ruled_map(text):
    out = {r[1] for r in csv.reader(open(os.path.join(WEB, 'join.tsv'), encoding='utf-8'), delimiter='\t') if len(r) > 10 and r[10] == 'WEB-SERVED'} | set(read(CONTENT).split()); lines = text.split('\n'); at = lines[0].split('\t').index('cell')
    return '\n'.join('#EXCLUDED-BY-RECORD ' + l if l and not l.startswith('#') and l.split('\t')[at] in out else l for l in lines)


def cells(text):
    """cell and condition -> (T, its mark), from the instrument's last section"""
    return {(f[5],) + tuple(f[:5]): (f[6], f[8]) for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in text[text.index(PERCELL):].split('\n') if l.startswith('| gemini'))}


def table(text, title):
    """(model, problem) -> the other fields of the row, from one table of the instrument"""
    part = text[text.index('\n## ' + title) + 1:]; part = part[:part.index('\n#', 5)]
    return {(f[0], f[1]): f[2:] for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in part.split('\n') if l.startswith('| gemini'))}


def sign(x):
    """over 1, under it, or None where the marks leave it open: §D4"""
    m = re.fullmatch(r'(≥ |≤ )?([\d.]+)', x)
    return None if not m else (float(m[2]) > 1 if not m[1] else True if m[1] == '≥ ' and float(m[2]) > 1 else False if m[1] == '≤ ' and float(m[2]) <= 1 else None)


def make_list(R):
    sub, tail = collections.Counter(), collections.Counter()
    for r in R: sub[r['cell']] += int(r['sub_T']); tail[r['cell']] += num(r, 'after')
    return '\n'.join(['cell\tsubT\tfloor\twhy'] + ['%s\t%d\t%d\t%s' % (c, sub[c], tail[c] > 0, 'METER-MISSED-TAIL: %d requests after the last result' % tail[c] if tail[c] else '-') for c in (r['cell'] for r in rows(read(O57, 'addT.tsv')))]) + '\n', sub, tail


def sources(R):
    """what the table says against O57's own output and against the client's list of steps in the stream; and the two sums that O57 left open"""
    bad = []; seen = {r['cell']: int(r['subT']) for r in rows(read(O57, 'unmetered2.out'))}; steps = {(r['cell'], r['phase']): r for r in rows(read(EV, 'v3-cost-tables-2026-09-28', 'agy-steps-raw.tsv'))}; key = [(r['cell'], r['phase']) for r in R]; short = []
    if sorted(key) != sorted(steps) or {c for c, _ in key} != set(seen): return ['the phases of requests.tsv are not the 332 of record'], [], 0
    for r in R:
        aside = r['cell'].startswith('l8') and r['phase'] == '1'; s = steps[r['cell'], r['phase']]; own = int(r['meter_T']) + num(r, 'after_T'); listed = sum(num(s, k) for k in ('step_input', 'step_cache_read', 'step_output'))
        if r['in_meter'] in ('NONE', '-') or int(r['requests']) != int(r['in_meter']) + int(r['after']) or (num(r, 'after') > 0) != (num(r, 'after_T') > 0): bad.append('%s phase %s: the meter is no sum of first requests' % (r['cell'], r['phase']))
        if int(s['meter_T']) != int(r['meter_T']): bad.append('%s phase %s: another meter than in agy-steps-raw.tsv' % (r['cell'], r['phase']))
        if listed != own: short.append((r['cell'], r['phase']))
        if (listed != own) != (s['coverage'] == 'PARTIAL') or listed > own: bad.append('%s phase %s: the list of steps has %d tokens, the record %d' % (r['cell'], r['phase'], listed, own))
        if not aside: seen[r['cell']] -= int(r['sub_T'])
    bad += ['%s: O57 has other tokens for its sub-agents' % c for c, t in seen.items() if t]
    for arm, meter, there in re.findall(r'(?m)^# ([\w-]+): cells \d+ · meter T ([\d,]+) · \(B\) db T of metered convs ([\d,]+)', read(O57, 'unmetered2.out')):
        mine = [r for r in R if r['arm'] == arm]; rest = sum(int(r['meter_T']) + num(r, 'after_T') for r in mine if not (r['cell'].startswith('l8') and r['phase'] == '1'))
        if sum(int(r['meter_T']) for r in mine) != int(meter.replace(',', '')) or rest != int(there.replace(',', '')): bad.append("%s: O57's sums do not close" % arm)
    two = {(r['cell'], r['phase']): r for r in rows(read(HERE, 'second.tsv'))}; silent = 0      # the second reading: another author, and the client's other table
    if sorted(two) != sorted(key): bad.append('second.tsv has other phases')
    for r in R:
        o = two.get((r['cell'], r['phase'])); gap = o and num(r, 'after') - (int(o['requests']) - int(o['in_meter']))
        if not o or any(int(o[k]) != num(r, k) for k in ('meter_T', 'after_T', 'subs', 'sub_T')) or gap not in (0, 1): bad.append('%s phase %s: the second reading differs' % (r['cell'], r['phase']))
        else: silent += gap
    return bad, short, silent


def columns(R):
    """the five columns that no figure of the ADDENDUM rests on, each against another table of the tree: (complaints, the sentences of the README)"""
    key = lambda r: (r['cell'], r['phase']); bad = []; asked, empty = collections.Counter(), collections.Counter(); two = {key(r): r for r in rows(read(HERE, 'second.tsv'))}; steps = {key(r): r for r in rows(read(EV, 'v3-cost-tables-2026-09-28', 'agy-steps-raw.tsv'))}; turns = {key(r): int(r['turns']) for r in rows(read(EV, 'agy-held-turns-2026-12-23', 'turns.tsv'))}
    for c in rows(read(EV, 'agy-subagent-models-2026-12-23', 'models.tsv')):
        if c['role'] == 'main': asked[key(c)] += int(c['requests']); empty[key(c)] += int(c['empty'])
    more, fewer = {}, {}
    for r in R:
        k = key(r); at = '%s phase %s: ' % k; gap = int(r['requests']) - int(two[k]['requests']); lost = turns[k] - int(r['results']); tail = num(r, 'after') > 0
        if int(r['requests']) != asked[k] or gap != empty[k]: bad.append(at + 'another number of requests than in models.tsv, or than in the second reading and without tokens together')
        if r['root'] != steps[k]['root']: bad.append(at + 'another root than in agy-steps-raw.tsv')
        if lost < 0 or (tail and not lost) or (lost and not tail and steps[k]['done_reason'] != 'TURN-TIMEOUT'): bad.append(at + '%s results for %d turns' % (r['results'], turns[k]))
        if (num(r, 'late_steps') > 0) != tail: bad.append(at + 'late steps without a tail, or a tail without them')
        if gap: more[k] = gap
        if lost: fewer[k] = lost
    name = lambda ks: tick(sorted(c for c, _ in ks)); one, over = [k for k in fewer if fewer[k] == 1], [k for k in fewer if fewer[k] > 1]; count = lambda n: WORD[n] if n < len(WORD) else str(n)
    return bad, ['The two readings count the same requests in %d of the %d phases' % (len(R) - len(more), len(R)), 'In the other %s this table has more, by one (%s) or by two (%s)' % (count(len(more)), name(k for k in more if more[k] == 1), name(k for k in more if more[k] == 2)), 'Those %d requests have no tokens' % sum(more.values()),
                 'In %d of the %d phases there are as many results as turns' % (len(R) - len(fewer), len(R)), 'In %s there is one result less (%s), and in %s there are two less' % (count(len(one)), name(one), name(over))]


def compute(R):
    """(the four files, the sentences of the ADDENDUM, those of the README, those of the NOTE in the cost tables, complaints, the tables of record)"""
    add, sub, tail = make_list(R); record = read(MAP); before = read(O57, 'addT.tsv'); old, new = ran(record, before), ran(record, add); less = ruled_map(record); old2, new2 = ran(less, before), ran(less, add); bad, short, silent = sources(R)
    if moved(old, old2, whole=True) != read(RULED): bad.append('CONTROL FAILED: the map without the cells that leave does not give ' + os.path.basename(RULED))
    A, B = cells(old), cells(new); go = [k for k in A if A[k] != B[k]]; C = '\n'.join(['\t'.join(('cell',) + KEY + ('T_before', 'mark_before', 'T_now', 'mark_now'))] + ['\t'.join(k + A[k] + B[k]) for k in go]) + '\n'
    arm = {r['cell']: r['arm'] for r in R}; tails = sorted(c for c in tail if tail[c]); low, high = [c for c in tails if not c.startswith('l8')], [c for c in tails if c.startswith('l8')]; sixty = {r['cell'] for r in rows(before) if r['floor'] == '1'}; first = [r for r in R if r['cell'] in sixty and r['phase'] == '1']
    assert {r['cell'] for r in R if r['cell'].startswith('l8')} == sixty and len(first) == len(sixty) and {arm[c] for c in tails} == {'salt-diet'}, 'a tail outside the salt-diet arm, or other cells of level 8'
    total = {a: (sum(sub[c] for c in sub if arm[c] == a), sum(sub[c] > 0 for c in sub if arm[c] == a), sum(arm[c] == a for c in arm), sum(int(r['meter_T']) for r in R if r['arm'] == a)) for a in ('salt-diet', 'plain')}; was = lambda a: total[a][0] - sum(int(r['sub_T']) for r in first if r['arm'] == a)
    T3 = [[table(t, 'T3 ')[k][n] for t in (old, new)] + [k, n] for k in table(old, 'T3 ') for n in (0, 1)]; bound = [x for x in T3 if x[0].startswith('≥')]; figure = [x for x in bound if not x[1].startswith('≥')]; value = lambda s: int(s.strip('≥ ').replace(',', '')); up = [x for x in bound if value(x[1]) > value(x[0])]; (stay,) = [x for x in bound if x not in figure]
    assert all(value(x[1]) >= value(x[0]) for x in bound) and {x[3] for x in up} == {1} and stay[2:] == [(PRO, 'Paxos'), 1] and not any(x[1].startswith('≥') for x in T3 if x not in bound)
    late = next(k for k in B if k[1:] == (PRO, 'Paxos', 'greenfield', 'salt-diet', 'spec-change') and B[k][1] != '-'); assert B[late][1].startswith('DEADLINE; METER-MISSED-TAIL')
    ratios = lambda t: {(k, n): x for title in ('T4 ',) for k, v in table(t, title).items() for n, x in enumerate(v)}; field = lambda t: {k: v for k, v in ((tuple(f[:2]), f[2:]) for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in t[t.index('### brownfield ratios'):t.index('## Per-condition medians')].split('\n')) if f[0].startswith('gemini'))}
    r0, r1 = ratios(old), ratios(new); f0, f1 = field(old), field(new); back = {k: r1[k] for k in r0 if sign(r0[k]) is None and sign(r1[k]) is not None}; count = lambda m, d: '%d of %d' % (sum(sign(d[k]) is True for k in back if k[0][0] == m), sum(k[0][0] == m for k in back))
    assert all(sign(r0[k]) in (None, sign(r1[k])) for k in r0) and all(sign(x) in (None, sign(y)) for k in f0 for x, y in zip(f0[k], f1[k])) and {k[1] for k in back} == {2} and all(map(sign, back.values())), 'a sign turned, or was lost'
    T1, T2, U1, U2 = (table(t, x) for t in (old, new) for x in ('T1 ', 'T2 ')); mark = [(k, f, n, x, y) for f, a, b in (('greenfield', T1, U1), ('brownfield', T2, U2)) for k in a for n, (x, y) in enumerate(zip(a[k], b[k])) if x != y]
    assert [(k, f, n) for k, f, n, _, _ in mark] == [((PRO, 'LZW'), 'greenfield', 1), ((PRO, 'Crc32'), 'brownfield', 1), ((PRO, 'FreeList'), 'brownfield', 1)] and all(y == '≥ ' + x for *_, x, y in mark), 'other medians of T1 and T2 than three: %s' % mark
    whole = '\n'.join(['cell\tsubT\tfloor\twhy'] + ['%s\t%d\t0\t-' % (c, sub[c] + sum(num(r, 'after_T') for r in R if r['cell'] == c)) for c in sub]) + '\n'; W = ran(record, whole); own = [table(W, x)[k][1] for x, k in (('T1 ', mark[0][0]), ('T2 ', mark[1][0]), ('T2 ', mark[2][0]))]; assert own[0] == mark[0][3] and all(value(a) > value(m[3]) for a, m in zip(own[1:], mark[1:])); same = table(W, 'T3 ')[stay[2]][1]
    bare = ratios(ran(record, re.sub(r'(?m)^(\w+\t)\d+', r'\g<1>0', add))); assert all(sign(bare[k]) for k in back), 'a sign rests on the sub-agents'
    ruled = table(new2, 'T2 ')[PRO, 'FreeList'][1], table(old2, 'T2 ')[PRO, 'FreeList'][1]; q0, q1 = ratios(old2), ratios(new2); assert all(sign(q0[k]) in (None, sign(q1[k])) for k in q0); again = [k for k in q0 if sign(q0[k]) is None and sign(q1[k]) is not None]; assert again == list(back) and all(sign(q1[k]) for k in again)
    ratio = lambda t, k, n=2: '%s' % t[k, n]; by = lambda m: 100 * sum(sub[c] for c in sub if arm[c] == 'salt-diet' and model[c] == m) / sum(int(r['meter_T']) for r in R if r['arm'] == 'salt-diet' and model[r['cell']] == m); model = {r['cell']: r['model'] for r in rows(record) if r['cell'] in arm}; assert set(model) == set(arm)
    marked = {k[0] for k, (_, m) in A.items() if m.endswith('left no db')}; assert marked < sixty
    say = ['THE %s LEVEL-8 CELLS HAD THEIR RECORDS, AND THE METER MISSED THE END OF %s PHASES' % ('SIXTY' if len(sixty) == 60 else len(sixty), WORD[len(tails)].upper()),
           'the metered conversation of %d level-8 cells "left no db"' % len(sixty), '%d rows above are marked `SUBAGENT-FLOOR`' % len(marked), 'The other %s (%s) have no tracked figure here' % (WORD[len(sixty - marked)], tick(sorted(sixty - marked))), 'the %d rows that differ in its per-cell section' % len(go),
           'All %d left one' % len(first),
           '%d of the %d plain ones and %d of the %d salt-diet ones had sub-agents' % tuple(f(r) for a in ('plain', 'salt-diet') for f in (lambda _, a=a: sum(int(r['subs']) > 0 for r in first if r['arm'] == a), lambda _, a=a: sum(r['arm'] == a for r in first)) for r in [0]),
           *('%s: %s tokens of sub-agents that no meter saw, and not %s, in %d of %d cells (%.1f %% of the metered)' % (a, big(total[a][0]), big(was(a)), total[a][1], total[a][2], 100 * total[a][0] / total[a][3]) for a in total),
           'In all %d phases of record the meter is the sum of the first requests of that phase\'s main conversation, to the token' % len(R), 'In %d of them the conversation went on after it, for %d requests and %s tokens' % (len(tails), sum(tail.values()), big(sum(num(r, 'after_T') for r in R))),
           '%s of the %d requests have no answer and no tokens' % (WORD[silent].capitalize(), sum(tail.values())), 'gives the same tokens in all %d phases' % len(R), 'With the meter alone, without one sub-agent, all %s are above 1 as well' % WORD[len(back)],
           '%d of the %d salt-diet phases, and %d of the %d plain ones' % tuple(sum(q(r) for r in R if r['arm'] == a) for a in ('salt-diet', 'plain') for q in (lambda r: num(r, 'after') > 0, lambda r: True)), '%s stand below level 8 (%s) and %s in it (%s)' % (WORD[len(low)].capitalize(), tick(low), WORD[len(high)], tick(high)),
           'T3 had %d bounds in the Gemini rows. %d are figures now, and %s of the %d are higher, all salt-diet' % (len(bound), len(figure), WORD[len(up)], len(bound)), 'reads %s, because `%s` was also cut off at a deadline' % (stay[1], late[0]),
           'The %s spec-change ratios that were "bounds only" have a sign again, and all are above 1: Pro %s, Flash %s' % (WORD[len(back)], count(PRO, r1), count(FLASH, r1)), 'Pro LZW greenfield, %s, with its ratio %s' % (mark[0][4], ratio(r1, (PRO, 'LZW'), 0)),
           *('Pro %s brownfield, %s, with its ratio %s' % (m[0][1], m[4], f1[m[0]][0]) for m in mark[1:]), 'LZW\'s median would stay where it is, and the other two would be %s and %s' % (own[1], own[2]),
           'FreeList brownfield reads %s there, and read %s' % ruled, 'the same %s signs come back' % WORD[len(again)], 'In %d of the %d phases the list of steps in the stream' % (len(R) - len(short), len(R)), 'In the other %s (%s) that list is short' % (WORD[len(short)], ', '.join('`%s`' % c for c, _ in sorted(short)))]
    assert same == stay[1].strip('≥ ') or same == stay[1]
    dollars = [x for x in say if ' tokens of sub-agents that no meter saw' in x] + ['By model it is %.1f %% for `%s` and %.1f %% for `%s`' % (by(PRO), PRO, by(FLASH), FLASH), 'the %s ratios that were printed as bounds only have their signs again' % WORD[len(back)]]
    notes = ['the %d phases of record (%d cells)' % (len(R), len(arm)), '%d floors' % len(tails), '%d rows' % len(go), 'agrees in %d of the %d phases' % (len(R) - len(short), len(R))]; worse, held = columns(R); bad += worse; notes += held
    return dict(zip(MADE, (add, C, moved(old, new), moved(old2, new2)))), say, notes, dollars, bad, old


def check(R, files, result, readme, cost):
    made, say, notes, dollars, bad, old = compute(R); i = result.find(TITLE); text = result[i:]; text = text[:(re.search(r'\n## (?=[^\n]*(?:ADDENDUM|NOTE))', text[5:]) or re.search(r'$', text[5:])).start() + 5] if i >= 0 else ''; prose = flat(re.sub(r'(?s)```.*?```', '', text)); bad = list(bad)
    row = lambda t: [l for l in t.split('\n') if l.startswith('|')]; bad += ['CONTROL FAILED: the instrument does not print the tables of record'] * (row(old) != row(result[:result.find('\n## ⚖️ ADDENDUM')])); bad += ['%s does not come out again' % f for f in MADE if made[f] != files[f]]
    for s in sorted(say, key=len, reverse=True):
        if flat(s) not in prose: bad.append('the ADDENDUM does not say: ' + s)
        prose = prose.replace(flat(s), '~', 1)
    left = re.sub(r'`[^`]*`|\d{4}-\d\d-\d\d|\bO\d+\b|\bT[1-4]\b|[Ll]evel[- ]8|§D\d|\bA1\.2\b|ADDENDUM \d+|arXiv:[\d.]+ v\d( to v\d)?|\*\*\d\.|[Ll]ine 2\b|\bpoint 2\b|above 1\b', '', prose); bad += ['a figure that no sentence here makes: ' + x for x in re.findall(r'\S*\d\S*', left)]
    j = cost.find(NOTE); bad += ['the NOTE in the cost tables does not say: ' + s for s in dollars if j < 0 or flat(s) not in flat(cost[j:])]
    return bad + ['the README does not say: ' + s for s in notes if flat(s) not in flat(readme)]


def main(a):
    R = rows(read(HERE, 'requests.tsv'))
    if not a:
        made, say, notes, dollars, bad, _ = compute(R)
        for f, t in made.items(): open(os.path.join(HERE, f), 'w', encoding='utf-8').write(t)
        print('\n'.join(say + ['--'] + notes + ['--'] + dollars + ['--'] + bad)); return 1 if bad else 0
    if a not in (['--check'], ['--selftest']): print(__doc__); return 2
    files, result, readme, cost = {f: read(HERE, f) for f in MADE}, read(RESULT), read(HERE, 'README.md'), read(COST); bad = check(R, files, result, readme, cost)
    if a == ['--check']: print('\n'.join(bad) or 'the list, the moved rows and the %d sentences come out again' % sum(map(len, compute(R)[1:4]))); return 1 if bad else 0
    missed = list(bad); alter = lambda i, **k: R[:i] + [dict(R[i], **k)] + R[i + 1:]; at = {(r['cell'], r['phase']): i for i, r in enumerate(R)}

    pool = ThreadPoolExecutor(4); jobs = []
    def plant(what, **k): jobs.append(pool.submit(planted, what, **k))
    def planted(what, R=R, files=files, result=result, readme=readme, cost=cost, why=''):
        try: seen = check(R, files, result, readme, cost)
        except (Exception, SystemExit) as e: seen = ['it died: %s' % e]      # which ends the program with 1 too
        if not any(why in s for s in seen): missed.append('NOT seen%s: %s' % (' for its own reason' if seen else '', what))
    tails = [i for i, r in enumerate(R) if num(r, 'after')]; free = [at[c, '1'] for c in ('l6vgps03', 's3cp01', 'l8cpps01')]; own = lambda t: dict(files, **{LIST: t})
    for i in tails: plant('no tail in %s' % R[i]['cell'], R=alter(i, after='0', after_T='0', requests=R[i]['in_meter'])); plant('one token more behind %s' % R[i]['cell'], R=alter(i, after_T=str(num(R[i], 'after_T') + 1)))
    for i in free: plant('a tail more, in %s' % R[i]['cell'], R=alter(i, after='1', after_T='1000', requests=str(int(R[i]['requests']) + 1)))
    for i, r in enumerate(R):
        if r['phase'] == '1' and (r['cell'].startswith('l8') or i % 24 == 0): plant('a token more in the sub-agents of %s' % r['cell'], R=alter(i, sub_T=str(int(r['sub_T']) + 1)))
        if i % 24 == 0: plant('a token more in the meter of %s' % r['cell'], R=alter(i, meter_T=str(int(r['meter_T']) + 1)), why='another meter')
    for i in tails[:3] + free + list(range(5, len(R), 60)):      # the five columns that columns() holds
        r = R[i]; what = ' in %s phase %s' % (r['cell'], r['phase']); more = lambda k, n: str(num(r, k) + n)
        for n in (5, 1): plant('%d requests more, all in the meter,' % n + what, R=alter(i, requests=more('requests', n), in_meter=more('in_meter', n)), why='number of requests')
        plant('a result more' + what, R=alter(i, results=more('results', 1)), why='' if num(r, 'after') else 'results for'); plant('a result less' + what, R=alter(i, results=more('results', -1)))
        plant('another root' + what, R=alter(i, root=r['root'] + 'x'), why='another root'); plant('late steps the other way' + what, R=alter(i, late_steps='0' if num(r, 'late_steps') else '1'), why='late steps')
    plant('a phase less', R=R[:9] + R[10:]); plant('a phase whose meter is no sum', R=alter(free[1], in_meter='NONE'), why='no sum of first requests')
    for i in tails: plant('nine floors in the list: %s has none' % R[i]['cell'], files=own(re.sub(r'(?m)^(%s\t\d+)\t1\t.*$' % R[i]['cell'], r'\1\t0\t-', files[LIST])), why=LIST)
    for i in free: plant('eleven floors in the list: %s has one' % R[i]['cell'], files=own(re.sub(r'(?m)^(%s\t\d+)\t0\t-$' % R[i]['cell'], r'\1\t1\tMETER-MISSED-TAIL: 1 requests after the last result', files[LIST])), why=LIST)
    plant("O57's list in the place of this one", files=own(read(O57, 'addT.tsv')), why=LIST)
    for f in MADE[1:]: plant('a digit of ' + f, files=dict(files, **{f: re.sub(r'(\d)(?=\D*\Z)', lambda m: str((int(m[1]) + 1) % 10), files[f], count=1)}), why=f)
    _, say, notes, dollars, _, _ = compute(R); i, j = result.index(TITLE), cost.index(NOTE)
    for s, name, text in [(s, 'result', result[i:]) for s in say] + [(s, 'readme', readme) for s in notes] + [(s, 'cost', cost[j:]) for s in dollars]:
        where = re.compile(r'\s+'.join(map(re.escape, s.split())))
        for m in re.finditer(r'\d|\b(?:%s|Six|SIXTY|TEN)\b' % '|'.join(WORD[2:]), s):
            worse = s[:m.start()] + (str((int(m[0]) + 1) % 10) if m[0].isdigit() else 'seven' if m[0] != 'seven' else 'two') + s[m.end():]; new, k = where.subn(lambda _: worse, text)
            if k != 1: missed.append('%d times, not once: %s' % (k, s))
            plant('%s for %s in: %s' % (worse[m.start():m.start() + 5], m[0], s), **{name: {'result': result[:i], 'cost': cost[:j], 'readme': ''}[name] + new}, why='does not say')
    for more in ('It is 24 times as much.', 'plain won in 3 cells.'): plant('a figure more: ' + more, result=result[:i] + result[i:].replace('\n\n**2.', ' %s\n\n**2.' % more, 1), why='no sentence here makes')
    pool.shutdown(); n = len(jobs) + 1; [j.result() for j in jobs]; reader = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'read_requests.py'), '--selftest'], capture_output=True, text=True); missed += ['read_requests.py --selftest: ' + (reader.stdout + reader.stderr)[-600:]] * (reader.returncode != 0)
    print('self-test: %d changes, not as they should be: %s' % (n, '\n'.join(missed) or 'none')); return 1 if missed or n < 200 else 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

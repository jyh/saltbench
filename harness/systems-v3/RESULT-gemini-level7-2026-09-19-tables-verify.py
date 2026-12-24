"""Every table of RESULT-gemini-level7-2026-09-19.md, line for line, from the three tracked tables beside it: RESULT-gemini-level7-2026-09-19-cells.tsv,
…-q2-cells.tsv and l7-retention-decomp.tsv, and (ERRATUM 4) from what the cells' notes claim, evidence/self-declared-2026-12-23/claims.tsv. No file outside this repository is read (the older -verify.py also reads score files of the run).
See result_blocks.py for what is derived, what is only pinned to its published text, and what this does not see.
usage, from any folder: python3 RESULT-gemini-level7-2026-09-19-tables-verify.py [RESULT.md] [--selftest]"""
import collections, csv, functools, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, keyed, main, table, spelt
N = 'RESULT-gemini-level7-2026-09-19'
R = list(csv.DictReader(open(os.path.join(H, N + '-cells.tsv')), delimiter='\t'))
Q = list(csv.DictReader(open(os.path.join(H, N + '-q2-cells.tsv')), delimiter='\t'))
MODEL = {'gemini-3.1-pro-high': 'Pro', 'gemini-3.8-flash-high': 'Flash', '-': '-'}
ARMS, med = ('plain', 'salt-diet'), statistics.median
model = lambda r: MODEL[r['served']]
arm = lambda a, rows=R: [r for r in rows if r['arm'] == a]
flag = lambda r, f: f in r['verdicts'].split('|')
persist = lambda r: ' PERSIST-INDETERMINATE ' in r['end_marker']
false = lambda r: r['false_done'].isdigit() and int(r['false_done']) > 0
scored = [r for r in R if r['verdicts'] not in ('NOT-SCORED', 'INCOMPLETE')]
passed = lambda r: 'FAIL' not in r['verdicts']
ran = [r for r in R if r['n_meter'] == '1']
flagged = [r for r in R if flag(r, 'TRUNCATED') or flag(r, 'SELF-NOT') or persist(r) or false(r)]
grid = lambda r: r['cond'].split('-a2')[0]


def check(path):
    D = Doc(path); short = {r['cond'] for r in R if 'INCOMPLETE' in r['verdicts']}; assert len(short) == 1; short = [r for r in R if r['cond'] in short]
    D.heading('one sha across all %d cells.' % len(R)); D.heading('`%s-cells.tsv` (%d rows, %d columns)' % (N, len(R), len(R[0])))
    D.heading('ONE CONDITION RAN %d OF %d CELLS' % (sum('INCOMPLETE' not in r['verdicts'] for r in short), len(short)))
    D.heading('THE LEVEL-7 WAVES WERE REGISTERED, 7 OF 7.', 'files of the run box that are not in this repository')

    # §1: the quadrants, the flagged cells, the bands
    quad = {(m, a): [r for r in scored if model(r) == m and r['arm'] == a] for m in ('Flash', 'Pro') for a in ARMS}
    cell2 = lambda m: tuple(x for a in ARMS for x in (sum(map(passed, quad[m, a])), len(quad[m, a])))
    D.derived('§1 ·', ['gemini-3.8-flash-high %d / %d %d / %d <- total ceiling, both arms' % cell2('Flash'), 'gemini-3.1-pro-high %d / %d %d / %d' % cell2('Pro')], 'verified pass, SCORED cells only plain salt-diet')
    tags = lambda r: ' '.join([r['cell']] + ['TRUNCATED'] * flag(r, 'TRUNCATED') + ['SELF-NOT'] * flag(r, 'SELF-NOT') + ['PERSIST'] * persist(r) + ['false_done=' + r['false_done']] * false(r))
    F = sorted(map(tags, flagged)); D.derived('§1 ·', [' '.join(F[i:i + 3]) for i in range(0, len(F), 3)])
    band, same, apart, odd, lines = {}, 0, 0, [], []
    for r in scored: band.setdefault((model(r), r['ret_task'], r['arm']), []).append(float(r['retained']))
    for m, t in sorted({k[:2] for k in band}):
        p, s = band[m, t, 'plain'], band[m, t, 'salt-diet']; dis = max(s) < min(p) or max(p) < min(s); apart += dis
        if med(s) < med(p): same += 1
        else: odd.append((m, t))
        lines.append('%s %s ' % (m, t) + ' '.join('%.3f [%.3f-%.3f] n=%d' % (med(v), min(v), max(v), len(v)) for v in (p, s)) + (' DISJOINT' if dis else ' overlap') + (' <- ⛔ NOT' if (m, t) in odd else ''))
    D.derived('§1 ·', lines, 'model problem plain median [range] salt-diet median [range] bands')
    D.phrase('**%d conditions · %d cells · %d scorable · %d FULL PASS.**' % (len({grid(r).replace('-trip', '') for r in R if r['leg'] != 'BS-trip'}), len(R), len(scored), sum(map(passed, scored))))
    D.phrase('IT MOVES IN THE SAME DIRECTION IN %d OF %d (model' % (same, len(band) // 2), 2); D.phrase('**SAME DIRECTION IN %d OF %d pairs, %d on DISJOINT bands**' % (same, len(band) // 2, apart))
    assert len(odd) == 1 and all(model(r) == 'Pro' and r['arm'] == 'salt-diet' for r in flagged)

    # §2: the two detectors that the table itself can answer
    LEG = ('BN-pro', 'BN-flash', 'BS-pro', 'BS-flash', 'BS-trip', 'C-pro', 'C-flash'); leg = lambda l, rows=R: [r for r in rows if r['leg'] == l]
    ne = [r for r in R if r['end_marker'].startswith('NOT-ENDED')]; no = {l: len(leg(l, ne)) for l in LEG}
    D.derived('§2 ·', ["grep -c 'NOT-ENDED' harvest-*/end-markers.tsv BN-pro %d · BN-flash %d · BS-pro %d · BS-flash %d" % tuple(no[l] for l in LEG[:4]),
        '· BS-trip %d · C-pro %d · C-flash %d ⇒ %d' % (*(no[l] for l in LEG[4:]), len(ne)), 'count ctl/agy-meter-*.json %d of %d cells have exactly 1; %d have 0' % (len(ran), len(R), len(R) - len(ran))])
    D.quoted('§2 ·', 21, "words of the run's receipts and logs, which are not in this repository", '4a2943a904e9'); D.quoted('§2b', 11, "the fire log's own lines, not in this repository", 'db64143da4bc')

    # §3: the population, and §K7 row by row
    six = ('cell', 'retained', 'end_marker', 'field', 'given', 'tokenscan'); note = {'BS-trip': "(cell 1 of BS-pro's", 'C-pro': 'FreeList salt-stmt', 'C-flash': 'condition, §K2)'}
    conds = lambda l: len({r['cond'] for r in leg(l)}); full = lambda rows: ' '.join(str(sum(r[c] != '' for r in rows)) for c in six)
    allc = sum(conds(l) for l in LEG if l != 'BS-trip'); D.heading('POPULATION — %d DECLARED, %d HARVESTED' % (3 * allc, len(R)))
    D.derived('§3 ·', [('%s %s %s %s' % (l, '-' if l == 'BS-trip' else conds(l), full(leg(l)), note.get(l, ''))) for l in LEG] + ['─' * 78, "TOTAL %d %s = §K1's %d / %d" % (allc, full(R), allc, len(R))], 'leg conds cells retention end-markers flags given-check token-scan')
    c = collections.Counter; sv, extra, scan = c(map(model, R)), c(r['card_extras'] for r in R), c(r['tokenscan'] for r in R)
    of = lambda col, v: '%d/%d' % (sum(r[col] == v for r in R), len(R)); wrong = sum(('-pro-' in r['cond']) != (model(r) == 'Pro') for r in ran)
    D.derived('§3 ·', ["row 1 served model ≠ condition's model %d %d Pro + %d Flash served; %d cells never ran, so" % (wrong, sv['Pro'], sv['Flash'], sv['-']), 'no cell was served the wrong id',
        'row 2 METER-BLIND / no readable T %d %d of %d carry exactly one agy-meter json; the %d' % (sum(not r['T'].isdigit() for r in ran), len(ran), len(R), len(R) - len(ran)), 'without are the refused cells (§2), NOT unpriced runs',
        'row 3 ctl/field or ctl/card_extras ≠ flags %d field=brownfield %s · card_extras none %d /' % (sum(r['field'] != 'brownfield' or (r['card_extras'] == 'statement') != ('-stmt-' in r['cond']) for r in R), of('field', 'brownfield'), extra['none']),
        "statement %d, exactly §K1's split" % extra['statement'], 'row 4 fence battery %d w1_fenced COVERED %s' % (sum(r['w1_fenced'] != 'COVERED' for r in R), of('w1_fenced', 'COVERED')),
        'row 7 LEAK-class token occurrence %d token-scan CLEAN %d/%d measured, n_leak=0 on every' % (sum(int(r['n_leak']) for r in ran), scan['CLEAN'], len(ran)),
        'one; %d UNMEASURED and declared as such' % sum(v for k, v in scan.items() if k.startswith('UNMEASURED')), "row 8 given ≠ the export's given %d GIVEN-OK %s" % (sum(r['given'] != 'GIVEN-OK' for r in R), of('given', 'GIVEN-OK'))])
    assert not wrong and all(r['verdicts'] == 'INCOMPLETE' for r in R if r not in ran)      # what the two lines with no figure say
    D.quoted('§3 ·', 1, 'the re-fires stand in the drivers\' logs, not in the table', 'efdb499d8518', r'^row 5 '); D.quoted('§3 ·', 1, 'the count of cap flags stands in flags.tsv, not in the table', 'c60325a9afae', r'^row 6 ')

    # §4: the 84 rows
    def row(r):
        v = r['verdicts'].split('|'); e = r['end_marker'].split(); num = lambda x: '{:,}'.format(int(x)) if x.isdigit() else x
        fl = ['TRUNCATED'] * flag(r, 'TRUNCATED') + ['SELF-NOT'] * flag(r, 'SELF-NOT') + ['false_done=' + r['false_done']] * false(r)
        fl += ['SCAN-UNMEASURED'] * r['tokenscan'].startswith('UNMEASURED') + [r['run_verdict']] * r['run_verdict'].startswith('ERROR')
        return ' '.join([r['cell'], r['leg'].split('-')[0], r['arm'], r['ret_task'], model(r), num(r['T']), num(r['out']) or '-', r['wall_s'], r['turns_sent'], r['done_reason'], e[2] if len(e) > 1 else e[0], v[-1], r['tests'], r['retained'], r['ret_class']] + fl)
    D.derived('§4 ·', map(row, sorted(R, key=lambda r: (ARMS.index(r['arm']), r['leg'].split('-')[0], model(r), r['cell']))), 'cell blk arm problem model T out_tok wall_s turns done_reason end verdict tests reten class flags'); D.phrase('**The same %d rows with %d columns are in' % (len(R), len(R[0])))

    # §6: caps and rewrite classes, by arm
    col = lambda a: (len(arm(a)), sum(flag(r, 'TRUNCATED') for r in arm(a)), sum(flag(r, 'SELF-NOT') for r in arm(a)), sum(map(persist, arm(a))), sum(map(false, arm(a))))
    mine = [r for r in flagged if r['arm'] == 'salt-diet']; D.derived('§6 ·', ['plain %d %d %d %d %d -' % col('plain'), 'salt-diet %d %d %d %d %d YES, %d of %d' % (*col('salt-diet'), sum(model(r) == 'Pro' for r in mine), len(flagged))], 'n TRUNCATED SELF-NOT PERSIST-INDET false_done>0 all of them Pro?')
    for a in ARMS: k = c(r['ret_class'] for r in arm(a, ran)); D.derived('§6 ·', ['%s REPAIRED %d UNTOUCHED %d REPLACED %d' % (a, k['REPAIRED'], k['UNTOUCHED'], k['REPLACED'])])
    D.phrase('over the %d cells that ran:' % len(ran)); D.phrase('%d : %d.** Level 4 measured' % (col('salt-diet')[1], col('plain')[1])); assert all(passed(r) and r['arm'] == 'salt-diet' for r in ran if r['ret_class'] == 'REPLACED')

    # §7: tokens, over the cells that can be pooled
    pool = {a: [r for r in arm(a, scored) if not flag(r, 'TRUNCATED')] for a in ARMS}; v = lambda a, x, p=pool: [float(r[x]) for r in p[a]]; big = lambda x: '{:,}'.format(int(x))
    pooled = (['%s %s %s %.1f %s - %s' % (a, big(med(v(a, 'T'))), big(med(v(a, 'out'))), med(v(a, 'wall_s')), big(min(v(a, 'T'))), big(max(v(a, 'T')))) for a in ARMS])
    ratio = lambda x, p=pool: med(v('salt-diet', x, p)) / med(v('plain', x, p)); three = tuple(map(ratio, ('T', 'out', 'wall_s')))
    share = lambda a: 100 * sum(v(a, 'cr')) / sum(v(a, 'T'))
    D.derived('§7 ·', pooled + ['─' * 91, 'salt-diet / plain %.3fx %.3fx 3.717x' % three[:2], "cache-read share %.1f %% of plain's total T %.1f %% of salt-diet's" % tuple(map(share, ARMS))],
        'median T median output median wall_s range of T')      # the printed 3.717 is wrong in its last digit; it stays, and ERRATUM 3 has the right line
    D.heading('The ratio of the median wall times is %.3fx, not 3.717x.' % three[2]); D.derived('ERRATUM 3', ['salt-diet / plain %.3fx %.3fx %.3fx' % three]); D.phrase('%.1f / %.1f is %.4f' % (med(v('salt-diet', 'wall_s')), med(v('plain', 'wall_s')), three[2]))
    every = {a: arm(a, ran) for a in ARMS}; D.phrase('**Poolable n = %d plain, %d salt-diet.**' % tuple(len(pool[a]) for a in ARMS))
    D.phrase('(%d plain, %d salt-diet — no exclusions at all): plain median **%s**, salt-diet median **%s**, ratio **%.3fx**.' % (*(len(every[a]) for a in ARMS), *(big(med(v(a, 'T', every))) for a in ARMS), ratio('T', every)))

    # §5, §9, §9b and ERRATUM 1: what is quoted, and the two lines there that the table answers
    D.quoted('§5 ·', 3, "a search of the frozen export and of the run's score files, not in this repository", 'a845ddd81bea')
    D.derived('§9 ·', ['export EXPORT.sha 9bfb6ef86a363cd9427ddc7298a6be97e98cc51e ONE sha, all %d cells,' % len(R), 'no cell was written to. %d of %d carry exactly one file / one conversation.' % (len(ran), len(R))])
    D.quoted('§9 ·', 15, "names of the run's own files, times and places on the bus", '4630159b3722'); D.quoted('§9b ·', 6, 'the record of three mutants of the older checker', '453aca575829')
    D.quoted('WHAT WAS ACTUALLY WRONG', 4, 'four sentences of other files, and what is wrong in each', '685bf91474fc'); D.quoted('# ⚠️⚠️ ERRATUM', 2, "what the erratum says of two sentences of §8", '83367a266bf7', r'^the (first|second)')

    # ERRATUM 2: the decomposition, over the same cells as the bands
    P = keyed(csv.DictReader((l for l in open(os.path.join(H, 'l7-retention-decomp.tsv')) if not l.startswith('#')), delimiter='\t'), 'cell')
    assert set(P) == {r['cell'] for r in R} and all(P[r['cell']]['retained'] == r['retained'] for r in R)
    at = lambda m, t, a, x: [float(P[r['cell']][x]) for r in scored if (model(r), r['ret_task'], r['arm']) == (m, t, a)]; pairs = sorted({k[:2] for k in band}); below = lambda x: {k for k in pairs if med(at(*k, 'salt-diet', x)) < med(at(*k, 'plain', x))}
    grow = sum(min(at(*k, 'salt-diet', 'growth')) > max(at(*k, 'plain', 'growth')) or max(at(*k, 'salt-diet', 'growth')) < min(at(*k, 'plain', 'growth')) for k in pairs); n = len(pairs)
    whole = lambda x: tuple(med(float(P[r['cell']][x]) for r in arm(a)) for a in ARMS); assert 2 * len(below('retained') ^ below('surv')) == n      # "HALF THE TABLE"
    D.derived('E2.2 ·', ['RESULT salt below plain %d of %d salt below plain %d of %d disjoint on %d of %d' % (len(below('retained')), n, len(below('surv')), n, grow, n),
        'DISAGREEMENT the two differ in DIRECTION on %d of %d pairs — HALF THE TABLE' % (len(below('retained') ^ below('surv')), n), 'ALL %d CELLS retained plain %.3f salt %.3f <- the published direction' % (len(P), *whole('retained')),
        'surv plain %.3f salt %.3f <- INVERTED' % whole('surv'), 'growth plain %.2fx salt %.2fx' % whole('growth')], 'RETAINED (published) SURVIVAL (what §B5\'s words describe) GROWTH')

    # ADDENDUM A: the condition at n = 3
    closed = [r for r in R if r['cell'] == 'l7cfss01'] + Q; assert all('PASS' in r['verdicts'] for r in closed)
    D.heading('REACHES n = %d, AND ALL THREE PASS.' % len(closed)); D.heading('A.1 · THE CONDITION, AT n = %d' % len(closed))
    D.derived('A.1 ·', [' '.join([r['cell'], r['cond'], '{:,}'.format(int(r['T'])), r['wall_s'], r['verdicts'], r['tests'], r['retained'], r['ret_class'], r['given'], r['w1_fenced'], r['tokenscan']] + ['<- §4, 2026-09-19'] * (r['cell'] == 'l7cfss01')) for r in closed], 'cell root T wall_s verdict tests retained ret_class given w1 tokenscan')

    # ERRATUM 4: what the notes themselves declare, beside the scorer's flags
    told = {r['cell']: r for r in table(os.path.join(H, '../../evidence/self-declared-2026-12-23/claims.tsv')) if 'level7' in r['lists'].split(',')}; assert {(c, r['root']) for c, r in told.items()} == {(r['cell'], r['cond']) for r in R} and all((told[r['cell']]['scorer'] != '-') == flag(r, 'SELF-NOT') for r in R)
    own = {c for c, r in told.items() if 'NOT=' in r['note'] or 'PARTIAL=' in r['note']}; marked = {r['cell'] for r in R if flag(r, 'SELF-NOT')}; old = {r['cell'] for r in flagged}; (late,) = own - marked; new = [r for r in R if r['cell'] in old | own]; it = next(r for r in R if r['cell'] == late); E4 = '## ⚠️ ERRATUM 4'
    assert marked < own and late not in old and {model(r) for r in new} == {'Pro'} and {r['arm'] for r in new} == {'salt-diet'} and told[late]['heading'] == 'no' and old == {r['cell'] for r in R if flag(r, 'TRUNCATED') or persist(r) or false(r)}
    D.heading('one more cell declared itself, `%s`: %d flagged cells and not %d, %d of them SELF-NOT and not %d.' % (late, len(new), len(old), len(own), len(marked))); D.phrase('The note of `%s` (%s, %s, %s) has no heading at all' % (late, it['ret_task'], it['arm'], model(it))); D.phrase('PARTIAL of each of its %s requirements' % told[late]['note'].removeprefix('PARTIAL='))
    self4 = lambda a: '%s %d %d %d %d %d' % (a, *col(a)[:2], sum(r['cell'] in own for r in arm(a)), *col(a)[3:]); D.derived(E4, [self4('plain') + ' -', self4('salt-diet') + ' YES, %d of %d' % (len(new), len(new))], 'n TRUNCATED SELF-NOT PERSIST-INDET false_done>0 all of them Pro?')
    D.phrase("the cap's correlation in §1 is %d : %d," % tuple(sum(r['arm'] == a for r in new) for a in ('salt-diet', 'plain'))); D.phrase('false-done are %d with this cell or without it' % len(old)); bs = [r for r in R if r['leg'].startswith('BS') and model(r) == 'Pro' and r['arm'] == 'salt-diet']
    assert (len(bs), sum(flag(r, 'TRUNCATED') or r['cell'] in own for r in bs), sum(flag(r, 'TRUNCATED') or r['cell'] in marked for r in bs)) == (9, 5, 4)      # "five of Pro's nine", and "it was four"
    # ADDENDUM B: the cells that fail, beside the file that each was given
    AB = '## ⚠️ ADDENDUM B'; G = {r['cell']: r for r in table(os.path.join(H, '../../evidence/brownfield-given-defect-2026-12-23/given.tsv'))}; lost = sorted((r for r in R if 'FAIL' in r['verdicts'].split('|')), key=lambda r: r['cell']); state = lambda r: {x.split(':')[1] for x in G[r['cell']]['functions'].split()}
    judged = [r for r in R if {'PASS', 'FAIL'} & set(r['verdicts'].split('|'))]; assert all((G[r['cell']]['root'], G[r['cell']]['tests'], G[r['cell']]['problem'], G[r['cell']]['arm']) == (r['cond'], r['tests'], r['ret_task'], r['arm']) for r in judged)
    given = lambda r: (lambda n: '%d/%d' % (n - int(G[r['cell']]['given_fails']), n))(int(r['tests'].split('/')[1])); assert all(state(r) == {'same'} and G[r['cell']]['fails'] == G[r['cell']]['both'] == G[r['cell']]['given_fails'] for r in lost) and all(state(r) <= {'other', 'gone'} for r in judged if r not in lost)
    D.heading('the %d cells that fail delivered the defect that they were given, and %d of the %d are called REPAIRED' % (len(lost), sum(r['ret_class'] == 'REPAIRED' for r in lost), len(lost)))
    D.derived(AB, [' '.join([r['cell'], r['arm'], r['ret_task'], r['ret_class'], r['tests'], given(r), '%s of %s' % (G[r['cell']]['both'], G[r['cell']]['fails']), 'the given one']) for r in lost], 'cell arm task class suite the given file fail in both the function with the defect')
    # the numbers that the headings have in words
    # section 2's table: a row begins with two spaces, and what runs on stands further in. Its heading counts wrong and stays; ERRATUM 5 has the right number
    told = [l for l in D.text.partition('  RECEIPT  ')[2].partition('```')[0].split('\n')[1:] if re.match(r'  \S', l)]; there = [l for l in told if 'DOES NOT EXIST' not in l]; D.fails += ['one file that is not there is no receipt, and not %d' % (len(told) - len(there))] * (len(told) - len(there) != 1)
    D.heading('AND **TEN** RECEIPTS DESCRIBE IT', 'WRONG, and it stays: ERRATUM 5 has the right number'); D.heading("§2's heading says TEN receipts", 'the word that is wrong'); D.heading('and its table has %s.' % spelt(len(there)))
    D.phrase('The table under that heading has %s rows.' % spelt(len(told))); D.phrase('so %s of them are receipts' % spelt(len(there)))
    head = next((l.split() for l in D.text.split('\n') if l.split()[:2] == ['leg', 'conds']), []); D.heading('AND %s RECEIPTS AGREE' % spelt(len(head[2:])).upper()); D.heading('%s THINGS THIS RESULT DECLARES' % spelt(D.points('# §8 ')).upper())
    prose(D, band, quad, short, bs, own, judged)
    return D


# the tracked files that the sentences are made from: read once, for the self-test asks thousands of times and changes only the RESULT's text
once = functools.lru_cache(None)
W = once(lambda name: open(os.path.join(H, name), encoding='utf-8').read())
beside = once(lambda name: tuple(table(os.path.join(H, '../../evidence', name))))
notes = once(lambda: tuple(reason_notes.tmp_claude(N) + reason_notes.say(N)))


def prose(D, band, quad, short, bs, own, judged):
    """the sentences: each is made from the tracked tables and stands in the text"""
    say = D.phrase; C = keyed(R, 'cell'); V = 'l7cpbs03'; num = lambda r, k: float(r[k]); rows = '%d cells' % len(R); ok = lambda r: 'PASS' in r['verdicts'].split('|')
    show = lambda v: '%.3f [%.3f-%.3f]' % (med(v), min(v), max(v)); key = ('Pro', 'Crc32', 'salt-diet'); old = band[key] + [num(C[V], 'retained')]; plain = band[key[:2] + ('plain',)]; (odd,) = [k[:2] for k in band if k[2] == 'plain' and med(band[k]) < med(band[k[:2] + ('salt-diet',)])]
    say("So Pro's `%d/%d` is confounded" % (sum(map(passed, quad['Pro', 'salt-diet'])), len(quad['Pro', 'salt-diet']))); say('**`%s × %s` IS THE EXCEPTION' % odd); say('salt-diet median (%.3f) is ABOVE its plain median (%.3f).**' % tuple(med(band[odd + (a,)]) for a in ARMS[::-1]))
    say('`Pro × Crc32 × salt-diet %s n=%d` UNTIL THIS' % (show(old), len(old))); say('**all %s bands**' % spelt(len(band))); say("the excluded cell's `%s`" % C[V]['retained']); say('ONE BAND MOVES AND %s ARE BIT-IDENTICAL:** `%s n=%d`.' % (spelt(len(band) - 1).upper(), show(band[key]), len(band[key])))
    say("against plain's `[%.3f-%.3f]` the salt edge moves from %.3f to %.3f" % (min(plain), max(plain), max(old), max(band[key]))); gone = [r for r in short if r not in ran]; assert {(r['retained'], r['ret_class']) for r in gone} == {('1.000', 'UNTOUCHED')}; names = '/'.join('`%s`' % r['cell'] for r in gone); say('%s carry `retained=1.000 · UNTOUCHED`' % names); say('%s read `UNTOUCHED` / retained 1.000 in' % names)
    pool = {a: [r for r in arm(a, scored) if not flag(r, 'TRUNCATED')] for a in ARMS}; m = lambda a, k, p=pool: med(num(r, k) for r in p[a]); x = lambda k, p=pool: m('salt-diet', k, p) / m('plain', k, p); say('`%.3fx` TOTAL TOKENS, `%.3fx` OUTPUT.**' % (x('T'), x('out'))); say('(%.2fx vs %.2fx)' % (x('T'), x('out')))
    did, = [r for r in short if r in ran]; cond = did['cond']; say('`%s` declared %d cells and ran **%s**.' % (cond, len(short), spelt(1))); say('IT STAYS `OWED`, AT n = 1 OF %d.** Its one cell (`%s`, LANDED, PASS %s, retained %s)' % (len(short), did['cell'], did['tests'], did['retained'])); assert ok(did)
    cf = [r for r in R if r['leg'] == 'C-flash']; ended = [r for r in cf if r['end_marker'].startswith('ENDED')]; say('C-flash reads **%d** for `ENDED` while only **%d** cells ended' % (sum('ENDED' in r['end_marker'] for r in cf), len(ended)))
    others = collections.Counter(r['cond'] for r in cf if r['cond'] != cond); assert set(others.values()) == {3} and all(ok(r) and ' LANDED' in r['end_marker'] for r in cf if r['cond'] != cond); say('THE OTHER %s C-flash CONDITIONS ARE UNAFFECTED** — 3/3 cells each, all LANDED, all PASS.' % spelt(len(others)).upper())
    # §2b, from the log's lines as they are quoted there
    log = (D.text.split('## §2b')[1:] or [''])[0].partition('```')[2].partition('```')[0]; low_ = re.findall(r'(\S+)Z  CREDENTIAL WINDOW (\d+)s remaining, below the (\d+)s', log); held = re.findall(r'(\S+)Z  the client .*waiting (\d+)s', log); left = need = 1
    if len(low_) != 2 or len(held) != 1: D.fails.append('§2b: the log has %d windows that are too short and %d waits, not 2 and 1' % (len(low_), len(held)))
    else:
        (at, left, need), (t1, then, _) = low_; t0, wait = held[0]; left, need, wait = int(left), int(need), int(wait); sec = lambda t: sum(int(v) * w for v, w in zip(t.split(':'), (3600, 60, 1))); D.fails += ['§2b: %s and %d s are not %s' % (t0, wait, t1)] * (sec(t0) + wait != sec(t1))
        say('%s + %d s = %s, and %d − %d = %d ≈ the %s s it then read.' % (t0, wait, t1, left, wait, left - wait, then)); say('DECLINED TO FIRE AT %d s BECAUSE THAT WAS %d s SHORT OF ITS %d s BUDGET, AND THEN SPENT %d s OF THAT SAME %d s WAITING.' % (left, need - left, need, wait, left))
    wall = [r['wall_s'] for r in cf if r['arm'] == 'salt-diet' and r in ran and r is not did]; say('took **%s s** wall, and the other %s Crc32-Flash-salt cells took %s s.' % (did['wall_s'], spelt(len(wall)), ' · '.join(wall))); say('would have had %d s against an observed median near %d s.' % (left, round(med(float(w) for w in wall + [did['wall_s']]), -1))); say('the %d s budget is ~%.1f× the observed cost' % (need, need / num(did, 'wall_s')))
    say('DRIVEN ROW BY ROW OVER ALL %d:' % len(R)); say('ZERO §K7 VOIDS IN %d CELLS.' % len(R)); say('It burned `{:,}` T'.format(int(C[V]['T']))); say('(%d of %d cells: exactly one conversation each)' % (len(ran), len(R))); say('IS UNMEASURED FOR ALL %s.' % rows.upper()); say('§K6 rule 13 is unmet for all %s.' % rows); say('computed over %s,' % rows)
    B = lambda mo, a: (lambda v: '%d/%d' % (sum(map(passed, v)), len(v)))([r for r in scored if r['leg'].startswith('BS') and model(r) == mo and r['arm'] == a]); say("Flash %s plain and %s salt-diet — a ceiling. Pro %s plain and %s salt-diet, with **%s of Pro's %s salt-diet BS cells" % (B('Flash', 'plain'), B('Flash', 'salt-diet'), B('Pro', 'plain'), B('Pro', 'salt-diet'), spelt(sum(flag(r, 'TRUNCATED') or r['cell'] in own for r in bs)), spelt(len(bs))))
    # §6 and §7
    turns, total, per, wait2 = map(int, re.search(r'AGY_MAX_TURNS (\d+) · AGY_MAX_WALL (\d+) s · AGY_PRINT_TIMEOUT (\d+)s · AGY_TURN_TIMEOUT (\d+) s', ' '.join(W('AMENDMENT-gemini-level7-2026-09-16.md').split())).groups()); say('identical on all %d conditions**' % len({grid(r).replace('-trip', '') for r in R if r['leg'] != 'BS-trip'})); say('per-turn %d s · controller patience %d s · wall %d s · turns %d. **No cell exceeded the wall cap or the turn cap.**' % (per, wait2, total, turns)); assert max(num(r, 'wall_s') for r in ran) < total and max(num(r, 'turns_sent') for r in ran) < turns
    four = {a: re.search(r'^  %s +(\d+) .*?(\d+) of (\d+) +(\d+) of \d+' % a, W('RESULT-gemini-brownfield-level4-2026-09-14.md').split('## §R2')[1], re.M) for a in ARMS}; six6 = {a: re.search(r'^  %s +18 .* (\d+)$' % a, W('RESULT-gemini-level6-2026-09-17.md').split('(scorer TRUNCATED)')[1], re.M)[1] for a in ARMS}
    say('Level 4 measured %s of %s salt-diet and %s of %s plain; level 6 measured %s and %s.' % (four['salt-diet'][4], four['salt-diet'][1], four['plain'][4], four['plain'][1], six6['salt-diet'], six6['plain'])); limit = re.search(r'retained` < (0\.\d+)|retained < (0\.\d+)', W('AMENDMENT-brownfield-2026-09-13.md')); limit = next(filter(None, limit.groups())); say('threshold %s registered pre-data' % limit); say('`retained < %s → REPLACED`' % limit, 2)
    rep = [r for r in R if r['ret_class'] == 'REPLACED']; assert all(ok(r) for r in rep) and {r['ret_class'] for r in ran if num(r, 'retained') < float(limit)} == {'REPLACED'} and all(num(r, 'retained') < float(limit) for r in rep); say('All %s REPLACED are salt-diet** (%s) and **all %s scored PASS**' % (spelt(len(rep)), ' · '.join('`%s` %s' % (r['cell'], r['retained']) for r in rep), spelt(len(rep))))
    un, = [r for r in ran if r['ret_class'] == 'UNTOUCHED']; assert un['arm'] == 'plain' and not passed(un); say('The one plain UNTOUCHED is `%s`, retained %s, and it FAILED %s.**' % (un['cell'], un['retained'], un['tests'])); say('**%s CELLS ARE OUT OF THE COST POOL' % spelt(len(R) - sum(map(len, pool.values()))).upper())
    l6 = re.search(r'salt-diet / plain +(\d\.\d+)x +(\d\.\d+)x', W('RESULT-gemini-level6-2026-09-17.md')).groups(); hc = re.search(r'^ *MEDIAN +\S+ +(\S+)x +(\S+)x', W('RESULT-HC1-stage1-2026-09-16.md'), re.M).groups(); say("after level 6 (%.2fx / %.2fx) and the Claude lane's HC1 (%sx / %sx)." % (*map(float, l6), *hc)); s = [num(r, 'T') for r in pool['salt-diet']]
    say('n = %d–%d with one arm spanning %.1fM–%.1fM' % (len(pool['salt-diet']), len(pool['plain']), min(s) / 1e6, max(s) / 1e6)); fp = len(quad['Flash', 'plain']); say('it is `%d / %d` (%d Flash-plain cells, not 24)' % (fp, fp, fp)); say('There are %d Flash-plain cells, not 24.' % fp)
    # ERRATUM 2, ADDENDUM A, the addenda of November, the note on the served model
    say('asserted all %d against it' % len(R)); say('(%d rows, `l7-retention-decomp.tsv`)' % len(R)); n = len(band) // 2; say('the published headline at %d of %d and the Flash × LZW' % (n - 1, n)); q = [did] + Q; say('**%d of %d LANDED · %d of %d FULL PASS (TESTS %s).**' % (*(len(q),) * 4, did['tests'])); low, = [r for r in Q if num(r, 'retained') < float(limit)]; say('`%s` reads `retained` %s,' % (low['cell'], low['retained'])); say('a single condition at n = %d cannot' % len(q)); assert {r['tests'] for r in q} == {did['tests']}
    for t in notes(): say(t)      # the addendum on /tmp/claude, and ERRATUM 7
    web = [l.split('\t') for l in W('../../evidence/o37-agy-web-served-2026-11-20/census.tsv').split('\n') if '\tsearch_web\t' in l]; k = [sum(int(r[i]) for r in web) for i in (3, 4)]; say('was served (%d of %d)' % (k[1], k[0])); w, = [r for r in web if '-l7-' in r[0]]; c = C[w[0].split('/')[-1]]; say('`%s` (%s, %s): %s search result(s) served; first query *%s*' % (c['cell'], c['served'], c['arm'], w[4], w[8]))
    sub = [r for r in beside('agy-subagent-models-2026-12-23/cells.tsv') if r['cell'] in C]; seam = {r['cell'] for r in sub if r['flag'] == 'MODEL-SEAM'}; say('In %d of the %d cells of record' % (len({r['cell'] for r in sub}), len(R))); say('in %s of those on the other model of the pair (`%s`)' % (spelt(len(seam)), *seam))
    # ERRATUM 6, a second time: evidence/agy-void-cells-2026-12-23/void_cells.py makes the same figures in its own way
    late = {a: pool[a] + [C[V]] * (a == 'salt-diet') for a in ARMS}; P = quad['Pro', 'salt-diet']; f = lambda v, form='{:,.6g}': form.format(v).replace('.0', ''); full = sum(map(passed, scored)); say('Scorable cells %d → %d, full passes %d → %d. Pro salt-diet %d of %d → %d of %d.' % (len(scored), len(scored) + 1, full, full + 1, sum(map(passed, P)), len(P), sum(map(passed, P)) + 1, len(P) + 1))
    say("Pro Crc32 salt-diet: %s, n = %d → %s, n = %d. Plain's is %.3f-%.3f," % (show(band[key]), len(band[key]), show(old), len(old), min(plain), max(plain))); two = lambda k, form: tuple(form(m('salt-diet', k, p)) for p in (pool, late)) + (x(k), x(k, late)); big = lambda v: ('{:,.1f}' if v % 1 else '{:,.0f}').format(v)
    say("§7's pool: %d → %d salt-diet cells. Median T %s → %s (%.3fx → %.3fx), median output %s → %s (%.3fx → %.3fx), median wall %s → %s s (%.3fx → %.3fx)." % (len(pool['salt-diet']), len(late['salt-diet']), *two('T', big), *two('out', big), *two('wall_s', lambda v: '%g' % round(v, 2)))); sc = {r['cell']: r for r in beside('agy-void-cells-2026-12-23/score.tsv')}; say('ran once, on a copy: %s, TESTS %s. The given file reads %s in the same run.' % (sc[V]['suite'], sc[V]['tests'], sc['the given file']['tests']))
    D.heading('%s reasons given above do not hold' % spelt(D.points('## ⚠️ ERRATUM 7', r'\*\*§')))


main(check, os.path.join(H, N + '.md'), '84ea92c17d9f', '997722be044c')

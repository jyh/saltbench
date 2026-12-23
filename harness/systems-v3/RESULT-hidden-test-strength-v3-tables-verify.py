"""Both tables of RESULT-hidden-test-strength-v3.md, its ERRATUM and its ADDENDUM, line for line, and the figures of its prose that name a mutant or a count, from evidence/hidden-test-strength-2026-12-23/: readings.tsv is
the packet of 2026-09-04, readings-later-suites.tsv and one-test-kills.tsv the suites that came after it. The greenfield counts of the later ones are compared with evidence/arm-coverage-2026-12-23/matrix.tsv, a second instrument.
The counts of the greenfield mutants are compared with ADDENDUM 3 of AMENDMENT-brownfield-2026-09-13.md too; that was cut from the same readings, so it is a second copy and no second measurement.
Compared with nothing: that a mutant is a real fault, and the instrument itself, which runs withheld tests and is in no public tree. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-hidden-test-strength-v3-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, table, spelt
N = 'RESULT-hidden-test-strength-v3'; tracked = lambda name: table(os.path.join(H, '../../evidence', name)); ROWS, LATER = (tracked('hidden-test-strength-2026-12-23/%s.tsv' % x) for x in ('readings', 'readings-later-suites')); TASKS = ('Crc32', 'LRU', 'LZW', 'FreeList', 'Paxos')
CELLS = [t + '/' + r for t in TASKS for r in 'GB']; REF = {r['cell']: r for r in ROWS if r['kind'] == 'reference'}; MUT = {c: [r for r in ROWS if r['cell'] == c and r['kind'] == 'mutant'] for c in CELLS}
WORD = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 7: 'seven', 24: 'twenty-four'}; ALL = [m for c in CELLS for m in MUT[c]]; num = lambda r, k: int(r[k]); left = lambda r: num(r, 'tests') - num(r, 'passed')
for rows in (ROWS, LATER):
    assert [r['cell'] for r in rows if r['kind'] == 'reference'] == CELLS and {r['kind'] for r in rows} == {'reference', 'mutant'} and len({(r['cell'], r['name']) for r in rows}) == len(rows)
for r in ROWS + LATER:      # no card got a test more, so both tables have the references' totals of the first
    assert num(r, 'tests') == num(REF[r['cell']], 'tests') and (r['rc'] == '0') == (left(r) == 0) and r['reading'] in ('measured', 'KILLED', 'SURVIVED', 'NOT MEASURED') and (r['reading'] == 'KILLED') == (r['rc'] == '1'), r
    if r['cell'].endswith('/G'):
        assert {r[k] for k in ('regressions_failed', 'regressions', 'clause_failed', 'clause_tests')} == {'-'}, r
    else:      # the two counters of a B card count what failed
        assert left(r) == num(r, 'regressions_failed') + num(r, 'clause_failed') and num(r, 'tests') == num(r, 'regressions') + num(r, 'clause_tests') and all(r[k] == REF[r['cell']][k] for k in ('regressions', 'clause_tests')), r
kinds = lambda c: [sum(m['reading'] == k for m in MUT[c]) for k in ('KILLED', 'SURVIVED', 'NOT MEASURED')]; score = lambda c: kinds(c)[0] / len(MUT[c]); LEAST = {c: min(map(left, MUT[c])) for c in CELLS}
at = lambda c, k: sorted(m['name'] for m in MUT[c] if left(m) == k); B = [r for r in ROWS if r['cell'].endswith('/B')]

with open(os.path.join(H, 'AMENDMENT-brownfield-2026-09-13.md'), encoding='utf-8') as f:
    block = f.read().split('# ADDENDUM 3 ', 1)[1].split('```')[1]
SECOND, cell = {}, None
for l in block.strip('\n').split('\n'):
    cell = (re.match(r' *(\w+/G)', l) or [0, cell])[1]
    for a, b, names in re.findall(r'(\d+)/(\d+) +((?:ALL FIVE.*)|\w+)', l):
        for n in (re.findall(r'[A-Z][a-z]\w+', names) if names.startswith('ALL') else [names]):
            SECOND[cell, n] = (int(a), int(b))
FIRST = {(m['cell'], m['name']): (left(m), num(m, 'tests')) for m in ALL if m['cell'].endswith('/G')}; short = lambda k: k if k in FIRST else next((x for x in FIRST if x[0] == k[0] and x[1].startswith(k[1] + '_')), None)      # it cuts two names short
assert {short(k): v for k, v in SECOND.items()} == FIRST and len(SECOND) == len(FIRST), 'ADDENDUM 3 has other counts'

# the later suites, the test behind each mutant that fails one, and the count of tests per mutant in the other instrument's matrix
SINCE = [r for r in LATER if r['kind'] == 'mutant']; ONE = tracked('hidden-test-strength-2026-12-23/one-test-kills.tsv'); at1 = lambda rows: [(m['cell'], m['name']) for m in rows if left(m) == 1]; assert [(o['cell'], o['mutant']) for o in ONE] == at1(SINCE)
ARMS = collections.Counter((r['task'] + '/G', m) for r in tracked('arm-coverage-2026-12-23/matrix.tsv') if r['arm'] != 'the mutants' for m in r['kills'].split() if m != '-')


def check(path):
    D = Doc(path); total = [sum(kinds(c)[i] for c in CELLS) for i in range(3)]; most = lambda c: '%.3f' % score(c); D.heading('AND A UNIFORM %s IS' % most(CELLS[0])); assert len({most(c) for c in CELLS}) == 1
    ref = lambda c: 'TESTS %s/%s' % (REF[c]['passed'], REF[c]['tests']) + (' REGRESSIONS %s/%s CLAUSE_TESTS %s/%s' % tuple(REF[c][k] for k in ('regressions_failed', 'regressions', 'clause_failed', 'clause_tests')) if c.endswith('/B') else '')
    D.derived('## 1. The table', ['%s %s %s %d %d %d %s' % (c, REF[c]['reading'], most(c), *kinds(c), ref(c)) for c in CELLS], 'cell reading score KILLED SURVIVED NOT MEASURED reference'); D.words('## 1. The table', ['── ── ──'])
    D.derived('## 1. The table', ['%d cells %d %d %d score %.3f over the measured' % (len(CELLS), *total, total[0] / len(ALL))]); D.phrase('every one of the %d withheld mutants was measured' % len(ALL)); assert total == [len(ALL), 0, 0] and all(r['rc'] == '0' for r in REF.values())
    # the margins, in the order of the file: from the widest to the narrowest
    order = ['Crc32/G', 'LRU/G', 'LRU/B', 'LZW/G', 'Crc32/B', 'FreeList/B', 'FreeList/G', 'LZW/B', 'Paxos/G', 'Paxos/B']; assert sorted(order) == sorted(CELLS) and [LEAST[c] for c in order] == sorted(LEAST.values(), reverse=True)
    whole = lambda c: 'all %s (%d of %s tests fail)' % (WORD[len(MUT[c])], LEAST[c], REF[c]['tests']); names = lambda c: whole(c) if len(at(c, LEAST[c])) == len(MUT[c]) > 2 else ', '.join(at(c, LEAST[c]))
    D.derived('## 2.', ['%s %s %d %s' % (c, most(c), LEAST[c], names(c)) for c in order], 'cell score min margin the mutants at that margin')
    single = [m for m in ALL if left(m) == 1]; thin = {m['cell'] for m in single}; paxos = [m for m in single if m['cell'] == 'Paxos/B']; rest = {c: at(c, 1) for c in thin if c != 'Paxos/B'}
    D.phrase('%s MUTANTS ACROSS %s CELLS ARE KILLED BY A SINGLE TEST.' % (WORD[len(single)].upper(), WORD[len(thin)].upper())); D.phrase('%s of them are Paxos/B, where **one test out of %s**' % (WORD[len(paxos)].capitalize(), WORD[num(paxos[0], 'tests')]))
    D.phrase('The same holds for `Paxos/G %s`, `FreeList/G %s` and two LZW/B mutants.' % (*rest['Paxos/G'], *rest['FreeList/G'])); assert set(rest) == {'Paxos/G', 'FreeList/G', 'LZW/B'} and len(rest['LZW/B']) == 2 and len(rest['Paxos/G']) == len(rest['FreeList/G']) == 1
    # the sentences that say a verdict or repeat a score, each from the table
    clause, = {r['clause_failed'] for r in REF.values() if r['cell'].endswith('/B')}; assert {r['reading'] for r in ROWS} == {'measured', 'KILLED'} and list(REF) == CELLS; D.phrase('no cell is ABSENT, VACUOUS, INVALID or NOT MEASURED, and every one')
    D.phrase('`CLAUSE_TESTS %s/N` on every B reference is' % clause); D.phrase('A KILL RATE OF %s SAYS THE SUITE CAN TELL' % most(CELLS[0])); D.phrase('license reading %s as "the hidden tests are strong"' % most(CELLS[0])); D.phrase('so no reader takes %s for robustness' % most(CELLS[0]))
    assert {m['cell'] for m in ALL if m['passed'] == '0'} == {'FreeList/G', 'FreeList/B', 'LZW/G'}      # the two of FreeList on both of its cards
    loud = sorted({(m['cell'].split('/')[0], m['name']) for m in ALL if m['passed'] == '0'}); D.phrase('failing **every** test (`FreeList %s` and `%s`, `LZW/G %s`)' % tuple(n for _, n in loud)); assert [t for t, _ in loud] == ['FreeList', 'FreeList', 'LZW'] and [m['cell'] for m in ALL if m['passed'] == '0' and m['cell'][:3] == 'LZW'] == ['LZW/G']
    D.phrase('the instrument reads `measured` on %d of %d with zero NOT MEASURED' % (sum(r['reading'] == 'measured' for r in REF.values()), len(CELLS))); D.phrase('the margins say the evidence is thin in %s cells' % WORD[len(thin)])
    first = REF['Crc32/B']; D.phrase('the Crc32/B reference as **`%s/%s`** when its real reading is **`TESTS %s/%s`**' % tuple(first[k] for k in ('clause_failed', 'clause_tests', 'passed', 'tests')))
    for text in ('1. The table', '2. ⛔', '3. What this does', '4. One defect'):
        D.heading(text, 'the number of a section')
    D.heading("row 2's deliverable", "a row of the seat's queue of that day"); D.heading('`CLAUSE_TESTS 0/N` says', 'a reading named, and no count')
    # ERRATUM 1
    Z = '## ⚠️ ERRATUM 1'; b = [REF[t + '/B'] for t in TASKS]; killers = [(m['regressions_failed'] != '0', m['clause_failed'] != '0') for m in ALL if m['cell'].endswith('/B')]
    D.words(Z, ['TESTS counts what passed; REGRESSIONS and CLAUSE_TESTS count what FAILED'])
    D.derived(Z, ['tests not passed = the two failed counts added in each of the %d readings of the %s B cards' % (len(B), WORD[len(b)]), 'clause tests that the %s references pass %s (%s)' % (WORD[len(b)], ' · '.join('%d/%s' % (num(r, 'clause_tests') - num(r, 'clause_failed'), r['clause_tests']) for r in b), ', '.join(TASKS)),
        'what fails on the %d mutants of the B cards clause tests alone %d · regressions alone %d · both %d' % (len(killers), *map(killers.count, ((False, True), (True, False), (True, True))))])
    unnamed = [m for m in ALL if m['name'].startswith('unnamed-')]; D.phrase('%s mutants of %s stand there without their names' % (WORD[len(unnamed)].capitalize(), *{m['cell'] for m in unnamed})); assert all(left(m) > LEAST[m['cell']] for m in unnamed); D.phrase('which were never public; none of them is at a margin that this file prints')
    D.phrase('What does not move: the %d, every reading, score, margin and verdict' % len(ALL)); assert clause == '0'; D.phrase('and the base does not implement it". That is wrong.'); D.phrase('None of the clause tests fails: the reference of a B card implements the change')
    # ADDENDUM 1
    Z = '## ADDENDUM 1'; old = {(m['cell'], m['name']): m for m in ALL}; new = {(m['cell'], m['name']): m for m in SINCE}; assert set(old) <= set(new) and all(r['rc'] == '0' for r in LATER if r['kind'] == 'reference'); of = lambda m: '%d of %s' % (left(m), m['tests']) if m else 'no such mutant'
    kills = [sum(m['reading'] == k for m in SINCE) for k in ('KILLED', 'SURVIVED', 'NOT MEASURED')]; moved = [k for k in new if new[k] != old.get(k)]; came = [k for k in moved if k not in old]; many = lambda rows: '%d mutants in %d cells' % (len(at1(rows)), len({c for c, _ in at1(rows)}))
    tests = sorted({o['test'] for o in ONE}, key=lambda t: (-sum(o['test'] == t for o in ONE), t)); per = {t: sum(o['test'] == t for o in ONE) for t in tests}; same = lambda rows: '%d of %d' % (sum(left(m) == ARMS[m['cell'], m['name']] for m in rows if m['cell'].endswith('/G')), len(ARMS))
    D.derived(Z, ['the later suites, run on 2026-12-23 %d cells %d KILLED %d SURVIVED %d NOT MEASURED score %.3f' % (len({m['cell'] for m in SINCE}), *kills, kills[0] / len(SINCE))])
    D.derived(Z, ['%s %s %s %s' % (*k, of(old.get(k)), of(new[k])) for k in moved], 'cell mutant tests that fail: the packet the later suites')
    D.derived(Z, ['killed by a single test %s %s' % (many(ALL), many(SINCE)), 'the test behind these %d of the later suites %s' % (len(ONE), ' · '.join('%s %d' % (t, per[t]) for t in tests)),
        'greenfield mutants whose count is that of the arm-coverage matrix, a second instrument %s, now %s' % (same(ALL), same(SINCE))])
    least = lambda rows: {c: min(left(m) for m in rows if m['cell'] == c) for c in CELLS}; assert least(SINCE) == LEAST and set(ARMS) == {k for k in new if k[0].endswith('/G')} and len(came) == 1 and came[0] in at1(SINCE)
    gone = set(at1(ALL)) - set(at1(SINCE)); (cell, name), = gone; top = [o for o in ONE if o['test'] == tests[0]]; assert set(at1(SINCE)) - set(at1(ALL)) == set(came) and {o['cell'][:5] for o in top} == {'Paxos'} and came[0][1] in {o['mutant'] for o in top}
    D.phrase('`%s` fails %s tests now, so %s has %s mutant at a single test and not %s; the mutant that came to %s is at a single test too' % (name, WORD[left(new[cell, name])], cell, *(WORD[sum(c == cell for c, _ in at1(rows))] for rows in (SINCE, ALL)), came[0][0]))
    D.phrase('**%s of the %s rest on one test**' % (WORD[len(top)].capitalize(), WORD[len(ONE)])); D.phrase('than it does in the %s others' % WORD[len(ONE) - len(top)])
    D.heading('72 minutes younger', 'the time between two commits that are in no public tree')
    # the numbers that the headings have in words
    D.heading('over the %s cards' % spelt(len(TASKS)))
    return D


main(check, os.path.join(H, N + '.md'), '4b0774f2ad0b', 'a3ac8c17db45')

"""Both tables of RESULT-hidden-test-strength-v3.md and its ERRATUM, line for line, and the figures of its prose that name a mutant or a count, from evidence/hidden-test-strength-2026-12-23/readings.tsv.
The counts of the greenfield mutants are compared with ADDENDUM 3 of AMENDMENT-brownfield-2026-09-13.md too; that was cut from the same readings, so it is a second copy and no second measurement.
Compared with nothing: that a mutant is a real fault, and the instrument itself, which runs withheld tests and is in no public tree. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-hidden-test-strength-v3-tables-verify.py [RESULT.md] [--selftest]"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, table
N = 'RESULT-hidden-test-strength-v3'; ROWS = table(os.path.join(H, '../../evidence/hidden-test-strength-2026-12-23/readings.tsv')); TASKS = ('Crc32', 'LRU', 'LZW', 'FreeList', 'Paxos')
CELLS = [t + '/' + r for t in TASKS for r in 'GB']; REF = {r['cell']: r for r in ROWS if r['kind'] == 'reference'}; MUT = {c: [r for r in ROWS if r['cell'] == c and r['kind'] == 'mutant'] for c in CELLS}
WORD = {1: 'one', 3: 'three', 4: 'four', 5: 'five', 7: 'seven', 24: 'twenty-four'}; ALL = [m for c in CELLS for m in MUT[c]]; num = lambda r, k: int(r[k]); left = lambda r: num(r, 'tests') - num(r, 'passed')
assert list(REF) == CELLS and len(ROWS) == len(CELLS) + len(ALL) and len({(r['cell'], r['name']) for r in ROWS}) == len(ROWS)
for r in ROWS:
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
    D.phrase('What does not move: the %d, every reading, score, margin and verdict' % len(ALL)); assert clause == '0'; D.phrase('and the base does not implement it". That is wrong.'); D.phrase('None of the clause tests fails: the reference of a B card implements the change'); return D


main(check, os.path.join(H, N + '.md'), '23b59b4fe231')

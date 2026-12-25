"""The table of RESULT-arm-coverage-2026-09-10.md, its lists of dead arms, margins and survivors, and the counts of §6. The RESULT was printed by arm_coverage_report.py from the raw matrix; here that
program runs again on evidence/arm-coverage-2026-12-23/matrix.tsv, and what it prints of §1 to §4 has to stand there. How many arms fail on each mutant is compared with a second instrument's run of another
day, evidence/hidden-test-strength-2026-12-23/readings.tsv: tests not passed. Where the two differ is ADDENDUM 1.
Quoted, and not made again: the provenance block of §8. Compared with nothing: the figures of §7, of a first sweep that nobody kept. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-arm-coverage-2026-09-10-tables-verify.py [RESULT.md] [--selftest]"""
import contextlib, io, json, os, re, sys, tempfile
from unittest import mock
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import arm_coverage_report
from result_blocks import Doc, main, table, spelt
N, E = 'RESULT-arm-coverage-2026-09-10', os.path.join(H, '../../evidence'); ROWS = table(os.path.join(E, 'arm-coverage-2026-12-23/matrix.tsv')); WORD = {5: 'five'}
TASKS = list(dict.fromkeys(r['task'] for r in ROWS)); MUT = {r['task']: r['kills'].split() for r in ROWS if r['arm'] == 'the mutants'}; ARMS = {t: [r for r in ROWS if r['task'] == t and r['arm'] != 'the mutants'] for t in TASKS}
kills = lambda r: [] if r['kills'] == '-' else r['kills'].split(); RAW = []
assert set(MUT) == set(TASKS) and len(ROWS) == len(TASKS) + sum(map(len, ARMS.values()))
def sound(A, mutants):
    """an arm stands once, names mutants of its task alone, each once, and is a refusal by its name; a numbered arm has no name to ask"""
    return len({r['arm'] for r in A}) == len(A) and all(set(kills(r)) <= set(mutants) and len(set(kills(r))) == len(kills(r)) and (r['arm'].startswith('arm-') or (r['refusal'] == 'yes') == r['arm'].startswith('neg_')) for r in A)


for t in TASKS:
    A = ARMS[t]; assert sound(A, MUT[t]), t
    for i, r in enumerate(A):      # each arm of the table, a numbered one too: a mutant that does not exist, one named twice, the arm twice
        for bad in ({'kills': ' '.join(kills(r) + ['no_such_mutant'])}, {'kills': ' '.join(kills(r) + [MUT[t][0]] * 2)}, None):
            assert not sound(A[:i] + ([dict(r, **bad)] if bad else [r, r]) + A[i + 1:], MUT[t]), 'not seen in the row of %s: %s' % (r['arm'], bad)
    by = {m: [r['arm'] for r in A if m in kills(r)] for m in MUT[t]}
    RAW.append({'task': t, 'reading': 'MEASURED', 'arms': [r['arm'] for r in A], 'mutants_measured': MUT[t], 'mutants_unmeasured': [], 'killers_by_mutant': by,
                'dead_arms': [r['arm'] for r in A if not kills(r)], 'survivors': [m for m in by if not by[m]], 'margin_1': [m for m in by if len(by[m]) == 1]})
OTHER = {(r['cell'], r['name']): (int(r['tests']) - int(r['passed']), int(r['tests'])) for r in table(os.path.join(E, 'hidden-test-strength-2026-12-23/readings.tsv')) if r['kind'] == 'mutant' and r['cell'].endswith('/G')}
HERE = {(r['task'] + '/G', m): (len(k), len(r['arms'])) for r in RAW for m, k in r['killers_by_mutant'].items()}; MOVED = [k for k in HERE if HERE[k] != OTHER.get(k)]; NEWER = 'arm-2'      # the test of LZW that was made stronger between the two runs
assert set(HERE) == set(OTHER) and all(c == 'LZW/G' and HERE[c, m] == (OTHER[c, m][0] + 1, OTHER[c, m][1]) and NEWER in RAW[TASKS.index('LZW')]['killers_by_mutant'][m] for c, m in MOVED), 'the two instruments do not agree'


def printed():
    """what arm_coverage_report.py prints for the matrix: its sections by their heading"""
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'matrix.json')
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(RAW, f)
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['arm_coverage_report.py', p]), contextlib.redirect_stdout(out):
            arm_coverage_report.main()
    return {s.split('\n', 1)[0]: s.split('\n', 1)[1] for s in re.split(r'(?m)^## ', out.getvalue()) if s}


def check(path):
    D = Doc(path); S = printed(); part = lambda k: next(v for h, v in S.items() if h.startswith(k))
    head, *lines = [l for l in part('§1').split('\n') if l and not l.startswith('```')]; D.derived('## §1', lines, head)
    for k in ('§2', '§3'):
        for l in part(k).split('\n'):
            if l.startswith('* '):
                D.phrase(l)
    D.phrase([l for l in part('§4').split('\n') if l][0]); dead = [(t, r) for t in TASKS for r in ARMS[t] if not kills(r)]; D.phrase('It is "%d arms are UNEXERCISED' % len(dead)); D.phrase('The reading is not "%d arms are useless."' % len(dead))
    P = ARMS['Paxos']; no = [r for r in P if r['refusal'] == 'yes']; gone = [r for r in no if not kills(r)]; rest = [r for r in P if r['refusal'] == 'no']; assert {t for t in TASKS for r in ARMS[t] if r['refusal'] == 'yes'} == {'Paxos'}
    D.phrase('**%d of its %d refusal arms are dead, against %d of its %d others.**' % (len(gone), len(no), sum(not kills(r) for r in rest), len(rest))); D.phrase('**This is one task and %s arms.**' % WORD[len(no)]); D.phrase('AT n = %d, ON ONE TASK' % len(no))
    D.quoted('## §8', 7, "the tool's self-test, the sources and the wrecked reference of that day", '3f6b3978f24e')
    Z = '## ADDENDUM 1'; least = lambda X: min((v[0], m) for (c, m), v in X.items() if c == 'LZW/G'); assert least(HERE) == least(OTHER)
    D.derived(Z, ['%d of the %d mutants the same number' % (len(HERE) - len(MOVED), len(HERE)), *('%s / %s %d of %d, then %d of %d' % (c.split('/')[0], m, *OTHER[c, m], *HERE[c, m]) for c, m in MOVED)], 'the withheld tests that fail on a mutant, 2026-09-04 and 2026-09-09')
    D.phrase('(`%s` in `matrix.tsv`)' % NEWER); D.phrase('the smallest one, %d at `%s`, is the same in both' % least(HERE))
    # the numbers that the headings have in words
    D.heading('WITHHELD SUITES, %s PRICING TASKS' % spelt(len(TASKS)).upper()); D.heading('on the %s pricing tasks' % spelt(len(TASKS))); D.heading('the same counts but for %s.' % spelt(len(MOVED)))
    return D


main(check, os.path.join(H, N + '.md'), '00df0e235650', 'b188f35c0d34')

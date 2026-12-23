"""make_table.py: made readings.tsv from the instrument's own output of 2026-09-04 (JSON), which is in no public tree, and readings-later-suites.tsv from that of 2026-12-23. A mutant whose name none of
the four files of NAMED has is written as `unnamed-1`, `unnamed-2` ...: the mutants are withheld. These four print names of mutants and of withheld tests as such; a word that stands somewhere else in the repository
makes no name public. Beside the table it prints, for each name that it lets through, the file and the line where that name stands: read them before the table is published.
usage, from the root of the repository: python3 evidence/hidden-test-strength-2026-12-23/make_table.py READINGS.json > evidence/hidden-test-strength-2026-12-23/readings.tsv
with DATE OUTPUTS ONE_TEST.tsv behind it: that date in the header, and from OUTPUTS, the folder of the runner's own outputs, the test behind each mutant that fails exactly one.
A test whose name none of the four files of NAMED has is written as `test-1`, `test-2` ..."""
import hashlib, json, os, re, subprocess, sys
if len(sys.argv) not in (2, 5):
    sys.exit(__doc__)
with open(sys.argv[1], 'rb') as f:
    raw = f.read()
D, hidden, tests_hidden, ones = json.loads(raw), [], [], []; DATE, OUT, ONE = sys.argv[2:5] if sys.argv[2:] else ('2026-09-04', None, None)


NAMED = ['harness/systems-v3/' + f for f in ('RESULT-hidden-test-strength-v3.md', 'AMENDMENT-brownfield-2026-09-13.md', 'BROWNFIELD-PLANTS.tsv', 'DESIGN-v3-brownfield-form-2026-09-09.md')]


def public(name):
    r = subprocess.run(['git', 'grep', '-nwF', '-e', name, '--', *NAMED], capture_output=True, text=True)
    assert r.returncode in (0, 1) and (name or r.returncode), r.stderr
    if r.returncode == 0:
        f, n, line = r.stdout.split('\n')[0].split(':', 2); at = line.index(name); print('%s: %s:%s: %s' % (name, f.split('/')[-1], n, ' '.join(line[max(0, at - 40):at + len(name) + 20].split())), file=sys.stderr)
    return r.returncode == 0


def one_test(cell, mutant, name, r):
    with open(os.path.join(OUT, '%s-m-%s.txt' % (cell.replace('/', '-'), mutant)), encoding='utf-8') as f:
        failed = re.findall(r'(?m)^FAIL (\w+)', f.read())
    passed, tests = map(int, r['counters']['TESTS'].split('/')); assert len(set(failed)) == len(failed) == tests - passed, (cell, mutant, failed)      # its lines say what its counter says
    if len(failed) == 1:
        t = failed[0]
        if not public(t):
            tests_hidden.extend([] if t in tests_hidden else [t]); t = 'test-%d' % (tests_hidden.index(t) + 1)
        ones.append((cell, name, t))


def row(cell, name, kind, reading, r):
    pairs = [(r['counters'][k] or '-/-').split('/') for k in ('TESTS', 'REGRESSIONS', 'CLAUSE_TESTS')]
    print(cell, name, kind, reading, r['rc'], *(x for p in pairs for x in p), sep='\t')


print('# The withheld tests against the withheld mutants, %s, no model called: the readings of hidden_test_strength_table_v3.py, sha256 of its JSON\n# %s' % (DATE, hashlib.sha256(raw).hexdigest()))
print('# passed, tests: the counter TESTS. The two others count what FAILED, by the driver\'s own header. `-`: a greenfield card has no such counter.')
print('cell\tname\tkind\treading\trc\tpassed\ttests\tregressions_failed\tregressions\tclause_failed\tclause_tests')
for cell in (p + '/' + r for p in ('Crc32', 'LRU', 'LZW', 'FreeList', 'Paxos') for r in 'GB'):
    c = D.pop(cell); row(cell, 'reference', 'reference', c['reading'], c['reference'])
    for m, r in c['mutants'].items():
        name = m.removesuffix('.rs')
        if not public(name):
            hidden.append(name); name = 'unnamed-%d' % len(hidden)
        row(cell, name, 'mutant', r['reading'], r)
        if OUT:
            one_test(cell, m, name, r)
    k = [r['reading'] for r in c['mutants'].values()]
    assert (c['killed'], c['survived'], c['not_measured']) == tuple(map(k.count, ('KILLED', 'SURVIVED', 'NOT MEASURED'))) and c['score'] == c['killed'] / len(k), cell
assert not D
if ONE:
    with open(ONE, 'w', encoding='utf-8') as f:
        f.write('# The mutants that fail exactly one withheld test, and that test, from the outputs of the runner itself, %s. `test-1`: a withheld test without its name.\ncell\tmutant\ttest\n' % DATE)
        f.writelines('\t'.join(o) + '\n' for o in ones)
print('names left out: %d of mutants, %d of tests' % (len(hidden), len(tests_hidden)), file=sys.stderr)

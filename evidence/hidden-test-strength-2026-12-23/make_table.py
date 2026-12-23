"""make_table.py: made readings.tsv from the instrument's own output of 2026-09-04 (JSON), which is in no public tree. A mutant whose name none of
the four files of NAMED has is written as `unnamed-1`, `unnamed-2` ...: the mutants are withheld. These four print names of mutants and of withheld tests as such; a word that stands somewhere else in the repository
makes no name public. Beside the table it prints, for each name that it lets through, the file and the line where that name stands: read them before the table is published.
usage, from the root of the repository: python3 evidence/hidden-test-strength-2026-12-23/make_table.py READINGS.json > evidence/hidden-test-strength-2026-12-23/readings.tsv"""
import hashlib, json, subprocess, sys
with open(sys.argv[1], 'rb') as f:
    raw = f.read()
D, hidden = json.loads(raw), []


NAMED = ['harness/systems-v3/' + f for f in ('RESULT-hidden-test-strength-v3.md', 'AMENDMENT-brownfield-2026-09-13.md', 'BROWNFIELD-PLANTS.tsv', 'DESIGN-v3-brownfield-form-2026-09-09.md')]


def public(name):
    r = subprocess.run(['git', 'grep', '-nwF', '-e', name, '--', *NAMED], capture_output=True, text=True)
    assert r.returncode in (0, 1) and (name or r.returncode), r.stderr
    if r.returncode == 0:
        f, n, line = r.stdout.split('\n')[0].split(':', 2); at = line.index(name); print('%s: %s:%s: %s' % (name, f.split('/')[-1], n, ' '.join(line[max(0, at - 40):at + len(name) + 20].split())), file=sys.stderr)
    return r.returncode == 0


def row(cell, name, kind, reading, r):
    pairs = [(r['counters'][k] or '-/-').split('/') for k in ('TESTS', 'REGRESSIONS', 'CLAUSE_TESTS')]
    print(cell, name, kind, reading, r['rc'], *(x for p in pairs for x in p), sep='\t')


print('# The withheld tests against the withheld mutants, 2026-09-04, no model called: the readings of hidden_test_strength_table_v3.py, sha256 of its JSON\n# %s' % hashlib.sha256(raw).hexdigest())
print('# passed, tests: the counter TESTS. The two others count what FAILED, by the driver\'s own header. `-`: a greenfield card has no such counter.')
print('cell\tname\tkind\treading\trc\tpassed\ttests\tregressions_failed\tregressions\tclause_failed\tclause_tests')
for cell in (p + '/' + r for p in ('Crc32', 'LRU', 'LZW', 'FreeList', 'Paxos') for r in 'GB'):
    c = D.pop(cell); row(cell, 'reference', 'reference', c['reading'], c['reference'])
    for m, r in c['mutants'].items():
        name = m.removesuffix('.rs')
        if not public(name):
            hidden.append(name); name = 'unnamed-%d' % len(hidden)
        row(cell, name, 'mutant', r['reading'], r)
    k = [r['reading'] for r in c['mutants'].values()]
    assert (c['killed'], c['survived'], c['not_measured']) == tuple(map(k.count, ('KILLED', 'SURVIVED', 'NOT MEASURED'))) and c['score'] == c['killed'] / len(k), cell
assert not D
print('%d names left out' % len(hidden), file=sys.stderr)

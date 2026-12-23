"""make_table.py: made matrix.tsv from the raw matrix of 2026-09-09 (the JSON of ../../harness/systems-v3/arm_coverage.py, kept on the run box). The arms are withheld tests: an arm
that RESULT-arm-coverage-2026-09-10.md does not name is written as `arm-1`, `arm-2` ... within its task.
usage, from the root of the repository: python3 evidence/arm-coverage-2026-12-23/make_table.py arm-coverage-2026-09-09.json > evidence/arm-coverage-2026-12-23/matrix.tsv"""
import hashlib, json, re, sys
with open(sys.argv[1], 'rb') as f:
    raw = f.read()
with open('harness/systems-v3/RESULT-arm-coverage-2026-09-10.md', encoding='utf-8') as f:
    named = set(re.findall(r'`(\w+)`', f.read()))
print('# Which withheld arms fail on which withheld mutant, 2026-09-09, no model called. sha256 of the raw matrix:\n# %s' % hashlib.sha256(raw).hexdigest())
print('# refusal: the arm\'s name begins with `neg_`. kills: the mutants that the arm fails on, `-` for none. An arm that the RESULT does not name has a number for a name.')
print('task\tarm\trefusal\tkills')
for t in json.loads(raw):
    assert t['reading'] == 'MEASURED' and not t['mutants_unmeasured'] and t['reference_tests'] == [len(t['arms'])] * 2 and list(t['kills_by_arm']) == t['arms'], t['task']
    assert all((a in t['killers_by_mutant'][m]) == (m in k) for a, k in t['kills_by_arm'].items() for m in t['mutants_measured']) and list(t['killers_by_mutant']) == t['mutants_measured']
    print('%s\tthe mutants\t-\t%s' % (t['task'], ' '.join(t['mutants_measured']))); n = 0
    for a, k in t['kills_by_arm'].items():
        if a not in named:
            n += 1
        print(t['task'], a if a in named else 'arm-%d' % n, 'yes' if a.startswith('neg_') else 'no', ' '.join(k) or '-', sep='\t')

"""Every table of RESULT-posthoc-correctness-2026-09-09.md, line for line, from the verdicts table beside it: the rates of section 2, which are not the
registered measure, and the registered counts of the addendum (posthoc_registered_count.py prints those). See result_blocks.py for what this sees and
what it does not.
usage, from any folder: python3 RESULT-posthoc-correctness-2026-09-09-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, sys
from fractions import Fraction
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, spelt
import posthoc_registered_count as reg
N = 'RESULT-posthoc-correctness-2026-09-09'
R = reg.load(); BARE = [r for r in R if r['extras'] == 'none']; B = [r for r in BARE if r['root'] != reg.SMOKE]
word = lambda n: ('none', 'one', 'two', 'three', 'four', 'five')[n]
of = lambda rows: '%d/%d' % (sum(r['class'] == 'PASS' for r in rows), len(rows))
cell = lambda p, a, rows: [r for r in rows if r['task'] == p and r['arm'] == a]


def check(path):
    D, secs = Doc(path), sum(int(r['secs']) for r in R)
    D.quoted('## PROVENANCE', 5, 'the programs of the run, and how it was kept blind', '4b1cd6bc2624', r'^(?!spend)')
    D.derived('## PROVENANCE', ['spend ZERO model tokens. %d cells, %ds total, mean %.1fs/cell.' % (len(R), secs, secs / len(R))])
    kinds = collections.Counter(r['reg'] for r in R); D.derived('§1 ·', ['%s %d' % k for k in kinds.most_common()])
    D.phrase('the raw tally read **%d FAIL**; the registered rule gives **%d**.' % (sum(r['class'] == 'FAIL' for r in R), kinds['FAIL']))
    landed = [r for r in BARE if r['kind'] == 'LANDED']; rates = [[of(cell(p, a, landed)) for a in reg.ARMS] for p in reg.PROBLEMS]
    same = [Fraction(a) == Fraction(b) for a, b in rates]
    D.derived('§2 ·', ['%s %s %s %s' % (p, *x, 'tie' if s else 'differs') for p, x, s in zip(reg.PROBLEMS, rates, same)], 'problem plain salt-diet')
    D.phrase('⇒ **%d ties, %d informative pair.' % (sum(same), len(same) - sum(same)))
    D.derived('§3 ·', ['%s %s' % (a, ' '.join('%s %d' % k for k in sorted(collections.Counter(r['kind'] for r in BARE if r['arm'] == a).items()))) for a in reg.ARMS])
    free = cell('FreeList', 'salt-diet', BARE); by = lambda k: [r for r in free if r['kind'] == k]; (last,), (_,) = by('LANDED'), by('FAILED-BOOTS')
    assert len({r['tests'] for r in by('CAP-COST')}) == 1 and len(by('CAP-COST')) == 2 and all(r['class'] == 'PASS' for r in by('CAP-COST'))
    D.phrase('both capped FreeList salt cells scored **%s**. Reporting `FreeList salt-diet %s` alone would mislead: of its priced cells, **%s passed completely**, one landed at %s, one never booted.'
             % (by('CAP-COST')[0]['tests'], of(by('LANDED')), word(len(by('CAP-COST'))), last['tests']))
    A = 'ADDENDUM, 2026-12-22'; D.derived(A, reg.block().split('\n'))
    passed = lambda rows, a: sum(r['reg'] == 'PASS' for r in rows if r['arm'] == a); lead = lambda rows: passed(rows, 'plain') - passed(rows, 'salt-diet')
    ahead = [[sum((lambda d: d * s > 0)(passed(cell(p, 'plain', rows), 'plain') - passed(cell(p, 'salt-diet', rows), 'salt-diet')) for p in reg.PROBLEMS) for s in (1, -1)] for rows in (BARE, B)]
    assert ahead[0][1] == ahead[1][1] == 0
    D.phrase('by it `plain` is ahead on %s problems under reading A and on %s under reading B, `salt-diet` on none; no verdict.' % (word(ahead[0][0]), word(ahead[1][0])))
    D.phrase('`plain` is ahead on %s problems under A and on %s under B, and `salt-diet` is ahead on none.' % (word(ahead[0][0]), word(ahead[1][0])))
    smoke = [r for r in BARE if r['root'] == reg.SMOKE]; capped = [r for r in BARE if r['kind'] == 'CAP-COST']; failed = [r for r in BARE if r['reg'] == 'FAIL']
    assert {r['arm'] for r in smoke} == {'plain'} and {r['arm'] for r in capped} == {'salt-diet'} and len(failed) == 1 and lead(BARE) == len(smoke) + len(capped) + len(failed) and lead(B) == len(capped) + len(failed)
    D.phrase('A is all %d cells, B is the %d without the %s smoke cells.' % (len(R), sum(r['root'] != reg.SMOKE for r in R), word(len(smoke))))
    D.phrase('With %s problems that differ, the smallest one-sided p possible is %s.' % (word(ahead[0][0]), float(reg.tail(ahead[0][0], ahead[0][0]))))
    f = failed[0]; D.phrase('`plain` is ahead by %d passes under A: %d are the smoke cells, %d are the capped cells, and %d is the one failed cell (`%s`, %s, %s tests). Under B it is ahead by %d: the %d capped cells and that same failure.'
                            % (lead(BARE), len(smoke), len(capped), len(failed), f['cell'], f['task'], f['tests'].replace('/', ' of '), lead(B), len(capped)))
    salt = [r for r in landed if r['arm'] == 'salt-diet']; assert all(r['class'] == 'PASS' for r in capped)
    D.phrase('leaving them out LOWERS the `salt-diet` rate, %s in place of %s.' % tuple(of(x).replace('/', ' of ') for x in (salt, salt + capped)))
    # the numbers that the headings have in words
    D.heading('ahead on %s problems under reading A and on %s under reading B' % tuple(spelt(a[0]) for a in ahead))
    return D


main(check, os.path.join(H, N + '.md'), '800da28ce231', '338638abb400')

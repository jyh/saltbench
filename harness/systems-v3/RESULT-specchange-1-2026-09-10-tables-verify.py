"""Every table of RESULT-specchange-1-2026-09-10.md, line for line: the claims, the tokens and the dollars from RESULT-specchange-1-verdicts-2026-09-10.tsv,
which is held to the token table of all roots, cell by cell; the cap, the served models and the price of each token from evidence/specchange-1-meter-2026-12-23.
The amendment has the same cap. The suite's four results have no tracked table: they are compared with ADDENDUM 10 of AMENDMENT-specchange-taskshape-2026-09-09.md, the other place where the same run was written down.
See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-specchange-1-2026-09-10-tables-verify.py [RESULT.md] [--selftest]"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, keyed, main, table, spelt
N, ARMS = 'RESULT-specchange-1-2026-09-10', ('plain', 'salt-diet')
R = sorted(table(os.path.join(H, 'RESULT-specchange-1-verdicts-2026-09-10.tsv')), key=lambda r: (r['arm'], float(r['cost_usd']))); big = lambda v: '{:,}'.format(int(v))
ROOTS = keyed([r for r in table(os.path.join(H, '../systems-v3-analysis/RESULT-tokens-table-all-roots-2026-09-10.tsv')) if r['root'] == 'cells-specchange-1'], 'cell')
METER, RATE = (table(os.path.join(H, '../../evidence/specchange-1-meter-2026-12-23', n + '.tsv')) for n in ('meter', 'rates')); RATE = keyed(RATE, 'model'); KINDS = ('input', 'cache_write_5m', 'cache_write_1h', 'cache_read', 'output')
WORD = ('none', 'one', 'two', 'three', 'four')
with open(os.path.join(H, 'AMENDMENT-specchange-taskshape-2026-09-09.md'), encoding='utf-8') as f:
    said = f.read(); SUITE = {c: (a, t) for c, a, t in re.findall(r'(\w{8})  (plain|salt-diet) +(\d+/\d+)', said)}
CAP = {r[k] for r in METER for k in ('C2_USD', 'armed_cap')} | set(re.findall(r'C2_USD = ([\d.]+\d)', said)) | {c for i, c in re.findall(r'^  (\w{8})  .* cap \$([\d.]+\d)', said, re.M) if i in ROOTS}
for r in R:                                 # the two tables were made by two programs from the same transcripts
    o = ROOTS[r['cell']]; assert (r['arm'], r['T'], r['input'], r['cache_read'], r['output']) == (o['arm'], o['T'], o['input'], o['cache_read'], o['output']), r
    assert int(r['cache_write']) == int(o['cache_write_5m']) + int(o['cache_write_1h']) and r['cost_usd'] == '%.2f' % float(o['cost']) and int(r['T']) == sum(int(r[k]) for k in ('input', 'cache_write', 'cache_read', 'output')), r
    own = [m for m in METER if m['cell'] == r['cell']]; assert own and {m['end'] for m in own} == {r['end']} and '+'.join(sorted({m['model'] for m in own})) == o['models'] and [m['sessions'] for m in own if m['lane'] == 'head'] == ['1'], own
    assert all(sum(int(m[k]) for m in own) == int(o[k]) for k in KINDS + ('records', 'T')) and abs(sum(float(m['cost']) for m in own) - float(o['cost'])) < 1e-6, own      # a third program, by lane and model
for m in METER:
    assert m['cell'] in ROOTS and m['lane'] in ('head', 'exec') and int(m['T']) == sum(int(m[k]) for k in KINDS) and abs(sum(int(m[k]) * float(RATE[m['model']][k]) for k in KINDS) / 1e6 - float(m['cost'])) < 1e-7, m
keyed(METER, 'cell', 'lane', 'model')


def check(path):
    D = Doc(path); (cut,) = [r for r in R if r['censored'] == 'yes']; (cap,) = CAP; assert len(R) == len(ROOTS) == 4 and cut['end'] == 'CAP-COST' and all(r['end'] == 'LANDED' for r in R if r is not cut)
    of = lambda a: [r for r in R if r['arm'] == a]; landed = {a: '%d/%d' % (sum(r['end'] == 'LANDED' for r in of(a)), len(of(a))) for a in ARMS}; n, = {len(of(a)) for a in ARMS}
    D.derived('§1 ·', ['%s %s %s %s$%s %s %s%s' % (r['cell'], r['arm'], r['end'], '>= ' * (r is cut), r['cost_usd'], big(r['T']), r['commits'], ' CENSORED' * (r is cut)) for r in R], 'cell arm end cost T commits')
    D.phrase('`plain %s · salt-diet %s`.' % tuple(landed[a] for a in ARMS)); D.phrase('It passed a cap armed at $%s before the first model call' % cap); D.phrase('so the floor is the metered $%s' % cut['cost_usd'])
    D.phrase('**`%s`\'s cost is a FLOOR, not a price.**' % cut['cell']); D.phrase('reporting `>= $%s` would have discarded' % cap); assert float(cut['cost_usd']) > float(cap)
    part = lambda r, k: 100 * int(r[k]) / int(r['T']); per = lambda r, k: 1e6 * float(r['cost_usd']) / int(r[k])
    D.derived('§2 ·', ['%s %s %s %s %.1f %% %.2f %% %.4f %.2f' % (r['cell'], r['arm'], big(r['output']), big(r['cache_read']), part(r, 'cache_read'), part(r, 'output'), per(r, 'T'), per(r, 'output')) for r in R],
              'cell arm output cache_read cache_read% output% $/M-T $/M-output')
    ends = lambda k: (min(int(r[k]) for r in R), max(int(r[k]) for r in R)); (o1, o2), (t1, t2), (c1, c2) = map(ends, ('output', 'T', 'commits'))
    D.phrase('**OUTPUT IS NEARLY FLAT ACROSS ALL FOUR CELLS (%dk–%dk, a %.2fx spread) WHILE `T` VARIES %.0fx (%.1fM–%.1fM).**' % (o1 // 1000, o2 // 1000, o2 / o1, t2 / t1, t1 / 1e6, t2 / 1e6))
    assert max(per(r, 'T') for r in of('salt-diet')) < min(per(r, 'T') for r in of('plain')) and min(per(r, 'output') for r in of('salt-diet')) > max(per(r, 'output') for r in of('plain'))      # "cheaper per token of traffic, dearer per token produced"
    D.phrase('the treatment is CHEAPER per token of total traffic and DEARER per token produced.'); D.phrase('**n = %d per arm, one task (LZW), one model (`claude-opus-5`,' % n); D.phrase('each produced %d–%d commits against its customer commit, and three reached a declared' % (c1, c2))
    assert {c: a for c, (a, _) in SUITE.items()} == {r['cell']: r['arm'] for r in R}; whole = sum(t.split('/')[0] == t.split('/')[1] for _, t in SUITE.values())
    D.derived('THIS RESULT REPORTED CLAIMS', [' · '.join('%s %s %s' % (r['cell'], *SUITE[r['cell']]) for r in R), 'VERIFIED %d/%d in BOTH arms. The LANDING rate above was plain %s, salt-diet %s.' % (whole, len(R), *(landed[a] for a in ARMS))])
    D.phrase('The correctness result is %d/%d both arms.**' % (whole, len(R)))
    two = [r['cell'] for r in R if ROOTS[r['cell']]['models'] != 'claude-opus-5']; assert two == [cut['cell']] and ROOTS[two[0]]['models'] == 'claude-opus-5+claude-sonnet-5'
    subs = [m for m in METER if (m['cell'], m['lane']) == (two[0], 'exec')]; (other,) = [m for m in subs if m['model'] == 'claude-sonnet-5']
    D.phrase('In `%s` %s of the %s sub-agents ran on `%s`: %s of the cell\'s %s served messages.' % (two[0], WORD[int(other['sessions'])], WORD[sum(int(m['sessions']) for m in subs)], other['model'], other['records'], ROOTS[two[0]]['records']))
    # the numbers that the headings have in words
    D.heading('the %s-cell LZW' % spelt(len(R))); D.heading('THE %s PRIOR RUNS' % spelt(D.points('PRIOR RUNS', r'- \*\*Run \d\*\*') - 1).upper())
    return D


main(check, os.path.join(H, N + '.md'), '7a758cd8d32d', '6c4a4ef6ca0b')

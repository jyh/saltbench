"""Every table of RESULT-p1-specchange-2026-09-10.md, line for line, from tracked tables: its own RESULT-p1-specchange-2026-09-10.tsv (one row a cell),
census.tsv of 09-30 (the one cell that was scored again) and exitcode-join.tsv.
See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-p1-specchange-2026-09-10-tables-verify.py [RESULT.md] [--selftest]"""
import os, sys
from statistics import median as med
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); E = os.path.join(H, '../../evidence')
from result_blocks import Doc, main, table
N, ARMS, AGAIN = 'RESULT-p1-specchange-2026-09-10', ('plain', 'salt-diet'), 'b22d1000'
R = table(os.path.join(H, N + '.tsv')); RC3 = [r for r in table(os.path.join(E, 'rc3-census-2026-09-30/census.tsv')) if (r['cell'], r['published_in']) == (AGAIN, N)]
JOIN = [r for r in table(os.path.join(E, 'o37-claude-exitcode-2026-12-15/exitcode-join.tsv')) if r['extras'] == 'spec-change' and int(r['D_and_exit1'])]      # each cell has a row for its first phase too
usd = lambda r: float(r['cost_usd']); held = lambda r: r['censored'] == 'yes'; landed = lambda r: r['end'] == 'LANDED'


def full(r, tests=None):
    a, b = map(int, (tests or r['tests']).split('/')); return a == b > 0


def check(path):
    D = Doc(path); by = {a: [r for r in R if r['arm'] == a] for a in ARMS}; tasks = sorted({r['task'] for r in R}); again = RC3[0] if len(RC3) == 1 else {}; assert len({r['cell'] for r in R}) == len(R) and all(held(r) == (r['end'] == 'CAP-COST') for r in R)
    new = lambda r: full(r, again['tests'] if r['cell'] == AGAIN else None); of = lambda f, X: '%d/%d' % (sum(map(f, X)), len(X)); both = (sum(map(landed, R)), sum(map(full, R))); assert both[0] == both[1]
    D.heading('P1 spec-change across the pilot five at Opus, %d cells, phase 2' % len(R)); assert len(tasks) == 5
    D.derived('§1 ·', ['%d cells · %d tasks · %d arms · claude-opus-5 verified at message.model in every transcript' % (len(R), len(tasks), len(by)), 'LANDED %s FULL PASS %s <- the SAME number' % (of(landed, R), of(full, R))] + ['%s landed %s full pass %s' % (a, of(landed, by[a]), of(full, by[a])) for a in ARMS]
        + ['%s %s %s %s %s %s' % (w, r['cell'], r['task'], r['arm'], r['end'], r['tests']) for w, f in (('landed but NOT a full pass', lambda r: landed(r) and not full(r)), ('full pass but NOT landed', lambda r: full(r) and not landed(r))) for r in R if f(r)])
    D.derived('§2 ·', ['%s %s %s %s %s %s' % (r['cell'], r['task'], r['arm'], r['end'], r['tests'], '>= $%.2f CENSORED%s' % (usd(r), ' does not build' * (r['tests'] == '0/0')) if held(r) else '$%.2f' % usd(r)) for r in sorted(R, key=lambda r: (r['end'], r['cell'])) if not full(r)])
    cell = lambda t, f=full: ' '.join('%s %s' % (a, of(f, [r for r in by[a] if r['task'] == t])) for a in ARMS if any(r['task'] == t for r in by[a]))
    D.derived('§3 ·', ['Crc32 %s LRU %s' % (cell('Crc32'), cell('LRU')), 'FreeList %s LZW %s' % (cell('FreeList'), cell('LZW')), 'Paxos ' + cell('Paxos')]); D.phrase('`FreeList salt-diet` is **n=%d** here' % sum(r['task'] == 'FreeList' for r in by['salt-diet'])); D.phrase('**A %s is not a rate.**' % of(full, [r for r in by['salt-diet'] if r['task'] == 'FreeList']))
    D.notes.append(('§1', 'that every transcript names the model claude-opus-5: the transcripts are on the run box', 0, 1))
    # §4: medians without the cells that the cap stopped, rates with them
    total = lambda k, X: sum(int(r[k]) for r in X); T, out = total('T', R), total('output', R); rate = lambda a, k: 1e6 * sum(map(usd, by[a])) / total(k, by[a]); free = {a: [r for r in by[a] if not held(r)] for a in ARMS}
    D.derived('§4 ·', ['%s %d %.2f %s %s %.3f %.2f' % (a, len(free[a]), med(map(usd, free[a])), *(format(int(med(int(r[k]) for r in free[a])), ',') for k in ('T', 'output')), rate(a, 'T'), rate(a, 'output')) for a in ARMS]
        + ['wave totals: T %s · cache_read %s (%.1f %%) · output %s (%.2f %%) · $%.2f' % (format(T, ','), format(total('cache_read', R), ','), 100 * total('cache_read', R) / T, format(out, ','), 100 * out / T, sum(map(usd, R)))], 'arm n median $ median T median output $/M-T $/M-output')
    assert rate('salt-diet', 'T') < rate('plain', 'T') and rate('salt-diet', 'output') > rate('plain', 'output') and {r['cell'] for r in sorted(R, key=usd)[-3:]} == {r['cell'] for r in R if held(r)}
    D.phrase('%d of %d salt-diet against %d of %d plain' % tuple(x for a in reversed(ARMS) for x in (sum(map(held, by[a])), len(by[a]))))
    D.phrase('n = %d and %d, five tasks, **one model**' % tuple(len(by[a]) for a in ARMS)); D.phrase('the two arms are %s and %s,' % tuple(of(full, by[a]) for a in ARMS)); D.phrase('declarations across all %d cells**' % len(R))
    # ADDENDUM A: one verdict changed
    if not again or not full({}, again['tests']) or again['rc'] != '0': D.fails.append('census.tsv has no PASS for %s in this wave' % AGAIN); return D
    D.heading('`%s` RE-SCORED: %s %s, NOT "%s, does not build"' % (AGAIN, again['class'], again['tests'], *(r['tests'] for r in R if r['cell'] == AGAIN))); paxos = lambda f: cell('Paxos', f).replace(' salt', ' · salt')
    D.derived('ADDENDUM A', ['FULL PASS %s %s' % (of(full, R), of(new, R))] + ['%s %s %s' % (a, of(full, by[a]), of(new, by[a])) for a in ARMS] + ['Paxos %s %s' % (paxos(full), paxos(new)), 'LANDED %s %s (%s stays CAP-COST: the cap is the selector, not the verdict)' % (of(landed, R), of(landed, R), AGAIN)], 'as published (§1–§3) with %s re-scored' % AGAIN)
    two = [r['cell'] for r in R if new(r) and not landed(r)]; assert len(two) == 2; D.phrase('There are now TWO cells at full pass that did not land (`%s` and `%s`, both CAP-COST at %s)' % (*two, again['tests'])); D.phrase('reads **PASS %s, rc %s**' % (again['tests'], again['rc'])); D.phrase('(sha256/16 `%s`' % again['sol_sha16'])
    D.phrase('now reads: Paxos %s.' % cell('Paxos', new).replace(' salt', ', salt')); D.phrase('this file names or holds %d affected cells' % len({r['cell'] for r in JOIN if r['cell'] in {x['cell'] for x in R} and r['cell'] in D.text}))
    # the numbers that the headings have in words
    D.heading('THE TWO HEADLINE NUMBERS', 'landed and full pass'); D.heading('THREE RUNS, AND THE TWO THAT WERE DISCARDED', 'no file that is left counts the starts: the text under it names two refusals, both as run 1, and the log of the run box begins with the run of record')
    return D


main(check, os.path.join(H, N + '.md'), 'a112cbbe877b', '733528757b55')

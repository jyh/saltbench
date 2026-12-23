"""Every table of RESULT-claude-blockSB-2026-09-19.md, line for line, from the tracked tables that it names:
RESULT-claude-blockSB-2026-09-19-cells.tsv, sb-retention-decomp.tsv and sb-score1-pinned-tree.tsv, and the export's sha from AMENDMENT-claude-lane-B-2026-09-16.md. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSB-2026-09-19-tables-verify.py [RESULT.md] [--selftest]"""
import collections, csv, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, conditions, keyed, main, table, spelt, gate_cells
import reason_notes
N = 'RESULT-claude-blockSB-2026-09-19'; R, P = table(os.path.join(H, N + '-cells.tsv')), keyed(table(os.path.join(H, 'sb-retention-decomp.tsv')), 'cell')
ARMS, PROB, med = ('plain', 'salt-diet'), ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'), statistics.median
arm = lambda a, p=None: [r for r in R if r['arm'] == a and p in (None, r['problem'])]
col = lambda rows, x: [float(r[x]) for r in rows]
tally = lambda rows, x, order: ' · '.join('%s %d' % (k, sum(r[x] == k for r in rows)) for k in order if any(r[x] == k for r in rows))
span = lambda rows, x, f: '%s .. %s' % (f % min(col(rows, x)), f % max(col(rows, x)))
capped = lambda rows: [r for r in rows if r['capped'] == 'YES']
passed = lambda rows: sum(r['suite'] == 'PASS' for r in rows)
apart = lambda x, p=None: max(col(arm('salt-diet', p), x)) < min(col(arm('plain', p), x)) or max(col(arm('plain', p), x)) < min(col(arm('salt-diet', p), x))
total = lambda a, x, p=None: sum(col(arm(a, p), x))
WORD = {4: 'four', 10: 'ten'}


def check(path):
    D, n = Doc(path), len(R); C = capped(R); cap = {r['cap'] for r in R}; assert len(cap) == 1; x = lambda c, p=None: total('salt-diet', c, p) / total('plain', c, p); full = sum(len(set(r['V1_bugs_fixed'].split(' of '))) == 1 for r in R)
    k, whole = conditions(R), sum(not {'', '?', 'ABSENT', 'UNMEASURED', 'REFUSED'} & set(r.values()) for r in R)
    first = open(os.path.join(H, 'sb-score1-pinned-tree.tsv'), encoding='utf-8').read(); short, = set(re.findall(r'^score_claude: tools from \S+ \(export (\w{12}) ', first, re.M))      # the export that scored them, by its first twelve digits
    sha, = set(re.findall(r'\b%s[0-9a-f]{28}\b' % short, open(os.path.join(H, 'AMENDMENT-claude-lane-B-2026-09-16.md'), encoding='utf-8').read()))      # and whole, where it was registered
    D.heading('%d conditions · %d cells · %d of %d scorable on EVERY column.' % (k, n, whole, n)); D.heading('Cells built from export `%s` ("%s"), one sha across all %d.' % (sha, sha[:7], n))
    D.heading('`%s-cells.tsv` (%d rows, %d columns)' % (N, n, len(R[0]))); D.heading('POPULATION — %d CONDITIONS, %d CELLS, %d OF %d EVERYWHERE' % (k, n, n / k, n / k))
    first = list(csv.DictReader(first[first.index('cell\t'):].split('\n'), delimiter='\t')); first = {r['cell']: r['class'] or '' for r in first}; assert set(first) >= {r['cell'] for r in R}
    D.heading('%d OF %d CELLS WERE FIRST SCORED AGAINST THE WRONG SEED TREE' % (sum(first[r['cell']].startswith('REFUSED') for r in R), n))
    cond = {(r['problem'], r['arm']): 0 for r in R}
    for r in R: cond[r['problem'], r['arm']] += r['suite'] == 'PASS'
    each = {len(arm(a, p)) for p, a in cond}; assert each == {3} and set(cond.values()) == {3}; k = collections.Counter(r['V1_bugs_fixed'] for r in R); dis = lambda c: sum(apart(c, p) for p in PROB)
    D.derived('§1 ·', ['① PASS RATE IS A TOTAL CEILING. suite PASS %d/%d — %s of ten conditions at 3/3, both arms' % (passed(R), n, WORD[len(cond)]), 'identical on every problem. V1 bugs_fixed is ALSO at ceiling: %d of %d cells fixed every' % (full, n),
        'seeded bug (%s). ⇒ NEITHER CAN DISCRIMINATE THE ARMS.' % ' · '.join('%s ×%d' % (v, k[v]) for v in sorted(k)), '② THE REGISTERED BROWNFIELD PRIMARY SEPARATOR (§B5 `retained`) SEPARATES THEM PERFECTLY —', 'DISJOINT ON %d OF %d PROBLEMS — AND §5 SHOWS IT IS READING **GROWTH**, NOT REWRITING.' % (dis('retained'), len(PROB)),
        '③ COST IS THE ONE UNAMBIGUOUS SEPARATION. salt-diet / plain = %.2fx TOTAL TOKENS,' % x('final_T'), '%.2fx SPEND, AND BOTH ARE **LOWER BOUNDS**: %d salt cells were censored at the cost cap' % (x('final_COST'), len(capped(arm('salt-diet')))),
        'and %d plain cells were (§6).' % len(capped(arm('plain')))])
    D.words('§2a ·', ["(a) the rung's run_tests.sh — the SUITE (b) W1, the external SEED WITNESS of the rewrite classifier"])
    D.quoted('§2a ·', 2, 'counts of files in two exports that are not in this repository', '52cee772a493', r' of 5 seeds '); D.quoted('§2a ·', 5, 'hashes of the seeds in those two exports', '5277f8595998', r'^\w+ 2833621 '); D.quoted('§2c ·', 6, 'the controls of a second scoring pass, whose raw tables are not in this repository', '6b26c28aa886')
    assert len({(r['field'], r['extras']) for r in R}) == 1
    D.derived('§3 ·', ['conditions claude-opus-5 x %s x {%s} x {%s} x extras=%s' % (R[0]['field'], ','.join(p for p in PROB if any(r['problem'] == p for r in R)), ','.join(a for a in ARMS if arm(a)), R[0]['extras']),
        'cells %d declared, %d harvested, %d scored. Cells per condition: 3 of 3, on every one of the %s.' % (n, n, n, WORD[len(cond)]), 'run state %s — %d of %d TERMINAL' % (tally(R, 'run_state', ('ENDED: LANDED', 'ENDED: CAP-COST', 'ENDED: DIALOG')), sum(r['run_state'].startswith('ENDED') for r in R), n),
        'w1_fenced COVERED %d/%d suite PASS %d/%d class %d/%d V1 %d/%d' % (sum(r['w1_fenced'] == 'COVERED' for r in R), n, passed(R), n, sum(r['class'] in ('REPAIRED', 'REPLACED') for r in R), n, sum(' of ' in r['V1_bugs_fixed'] for r in R), n)])
    line = lambda a: '%s n=%d %s %s %s %d of %d' % (a, len(arm(a)), span(arm(a), 'retained', '%.3f'), span(arm(a), 'surv', '%.3f'), span(arm(a), 'growth', '%.2fx'), sum(r['class'] == 'REPLACED' for r in arm(a)), len(arm(a)))
    gap = min(col(arm('salt-diet'), 'growth')) / max(col(arm('plain'), 'growth')); hi = max(R, key=lambda r: float(r['surv'])); lo = min(arm('plain'), key=lambda r: float(r['surv']))
    D.derived('§5 ·', list(map(line, ARMS)) + ['DISJOINT %d of %d DISJOINT %d of %d DISJOINT, %.1fx apart' % (dis('retained'), len(PROB), dis('surv'), len(PROB), gap),
        '%s %s %s survival %s (%s of %s seed lines kept — HIGHEST in the block) retained %s' % tuple(hi[c] for c in ('cell', 'problem', 'arm', 'surv', 'kept', 'seed_lines', 'retained')),
        '%s %s %s survival %s ( %s of %s seed lines kept — lowest of the %d PLAIN) retained %s' % (*(lo[c] for c in ('cell', 'problem', 'arm', 'surv', 'kept', 'seed_lines')), len(arm('plain')), lo['retained'])], 'retained SURVIVAL GROWTH REPLACED')
    D.derived('§6 ·', ['cap COST %s per cell, identical for both arms by construction' % cap.pop(), 'hit ' + ' · '.join('%s %d of %d' % (a, len(capped(arm(a))), len(arm(a))) for a in reversed(ARMS)), 'the %s: %s' % (WORD[len(C)], ' · '.join('%s %s' % (r['cell'], r['final_COST']) for r in C))])
    big = lambda a, p=None: '{:,}'.format(int(total(a, 'final_T', p))); row = lambda name, p=None: '%s %s %s %.2fx %.4f %.4f %.2fx' % (name, big('plain', p), big('salt-diet', p), x('final_T', p), total('plain', 'final_COST', p), total('salt-diet', 'final_COST', p), x('final_COST', p))
    D.derived('§7 ·', [row(p, p) for p in PROB] + ['-' * 90, row('TOTAL')], ['TOTAL TOKENS (final_T) SPEND (final_COST)', 'problem plain salt-diet x plain salt-diet x'])
    assert set(P) == {r['cell'] for r in R} and all(P[r['cell']][c] == r[c] for r in R for c in ('retained', 'surv', 'growth', 'class'))
    D.derived('§9 ·', ['cells %d, built from export %s, on the run box' % (n, sha), '--tasks pointed at the composed export (§2b), --declared a %d-line file, never a glob,' % n, 'receipts RESULT-claude-blockSB-2026-09-19-cells.tsv the table of record, %d rows' % n])
    D.quoted('§9 ·', 14, 'names of passes and of files of the run', 'ba9f241d1ab6'); D.quoted('§E1.1 ·', 10, 'counts over the served files of the run and over an amendment, taken on the day', '7155b1d0b96b'); D.quoted('§E1.4 ·', 5, 'a census of this repository on the day of the erratum', 'ba2aa477a4c4')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23
    # the numbers that the headings have in words
    D.heading('IT IS %s THINGS: %s CEILINGS' % (spelt(D.points('# §1 ·', r'  [①②③④]')).upper(), spelt((passed(R) == n) + (full == n)).upper()))
    D.heading('THE TWO EXPORTS ARE', 'files of two exports that are not in this repository'); D.heading('ALL %s PASSED' % spelt(D.points('ALL THREE PASSED', r' +\d  \S')).upper()); gate_cells(D)
    return D


main(check, os.path.join(H, N + '.md'), '607a31f9fb3b', '793cfd85e546')

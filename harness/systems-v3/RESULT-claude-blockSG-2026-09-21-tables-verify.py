"""The tables of RESULT-claude-blockSG-2026-09-21.md, line for line: derived from the tracked tables that it names, or held to its published text
(each run prints those lines' count and the reason). The tables: blockSG-cells.tsv in
evidence/claude-lane-blocks-2026-09-21/ (29 rows), and for ADDENDUM A's one cell the receipts in addendumA-clbglp01-2026-09-29/ beside it;
blockO-cells.tsv for the one ratio of block O that it quotes.
See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-blockSG-2026-09-21-tables-verify.py [RESULT.md] [--selftest]"""
import os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, block_title, main, table, gate_cells
N, E = 'RESULT-claude-blockSG-2026-09-21', os.path.join(H, '../../evidence/claude-lane-blocks-2026-09-21/'); A = E + 'addendumA-clbglp01-2026-09-29/'
R, ARMS, PROB, med = table(E + 'blockSG-cells.tsv'), ('plain', 'salt-diet'), ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'), statistics.median
OUT = re.findall(r'^# EXCLUDED\t(\w+)\t', open(E + 'blockSG-cells.tsv', encoding='utf-8').read(), re.M)
arm = lambda a: [r for r in R if r['arm'] == a]; by = lambda p: [r for r in R if r['problem'] == p]
col = lambda rows, x: [float(r[x]) for r in rows]
one = lambda x: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (x, len(s))))({r[x] for r in R})
tally = lambda rows, x, order: ' · '.join('%s %d' % (k, sum(r[x] == k for r in rows)) for k in order if any(r[x] == k for r in rows))
SUITE, STATE = ('PASS', 'FAIL', 'BUILD-FAIL'), ('ENDED: LANDED', 'ENDED: CAP-COST')
capped = lambda rows: [r for r in rows if r['capped'] == 'yes']
passed = lambda rows: sum(r['suite'] == 'PASS' for r in rows)
read = lambda f: open(A + f, encoding='utf-8').read()


def late(D):
    """ADDENDUM A: the one cell that the table does not have, and its control"""
    got = read('score-clbglp01-with-control.out').split('\n'); head = next(l for l in got if l.startswith('cell\t')).split('\t')
    score = {l.split('\t')[0]: dict(zip(head, l.split('\t'))) for l in got if l.startswith('clbglp')}; assert set(score) == {'clbglp01', 'clbglp02'} and OUT == ['clbglp01']
    served = {c: read(f) for c, f in (('clbglp01', 'served-clbglp01.out'), ('clbglp02', 'served-clbglp02-control.out'))}; sha = {re.search(r'sha256/16=(\w+)', s).group(1) for s in served.values()}; assert len(sha) == 1
    who = dict(re.findall(r'^  served (head|sidechain) +(\S+=\d+)$', served['clbglp01'], re.M)); (m,), s = table(A + 'post-end-1-clbglp01.tsv'), score['clbglp01']; assert m['kind'] == 'LANDED'
    twin, c = next(r for r in R if r['cell'] == 'clbglp02'), score['clbglp02']; assert (twin['suite'], twin['tests']) == (c['suite'], c['tests'])
    assert set(re.findall(r'^  served (?:head|sidechain) +(\S+)=\d+$', served['clbglp02'], re.M)) == {twin['model_served']}
    D.derived('ADDENDUM A', ['clbglp01 %s / %s %s %s %s %s %s %s %s %s' % (who['head'], who['sidechain'], re.match(r'served_models: (\w+)', served['clbglp01']).group(1), s['suite'], s['tests'], m['final_T'], m['final_COST'], m['cap_unit'], m['cap'], 'yes' if float(m['final_COST']) >= float(m['cap']) else 'no')], 'cell served (head / sidechain) verdict suite tests final_T final_COST cap_unit cap capped')
    own = "%s is identical); its re-score reproduces the table's %s %s." % (sha.pop(), c['suite'], c['tests'])
    if own not in [x[2] for x in D.under('ADDENDUM A')]: D.fails.append('ADDENDUM A: the sha and the score of the control are not those of its tracked receipts: %s' % own)
    D.quoted('ADDENDUM A', 2, "the harvest's own receipt of the control is not in this repository; the sha, the score and the served model are compared with what is", 'a46b026698c8', "equals the harvest's receipt|is identical")
    reps = [r for r in R if (r['problem'], r['arm']) == (s['problem'], s['arm'])]; assert {(r['suite'], r['tests']) for r in reps} == {(s['suite'], s['tests'])}
    D.phrase('now stands at n = %d of record:** `clbglp01` · %s, all %s %s.' % (len(reps) + 1, ' · '.join('`%s`' % r['cell'] for r in reps), s['suite'], s['tests']))


def check(path):
    D, n, m = Doc(path), len(R), one('model_served'); bad, C = [r for r in R if r['suite'] != 'PASS'], capped(R); conds = {(r['problem'], r['arm']) for r in R}
    assert len(bad) == 2 and {r['arm'] for r in C} == {'salt-diet'} and [r['cell'] for r in C if r in bad] == ['clbgfs02'] and one('w1_fenced') == '-'
    assert len(OUT) == 1; block_title(D, 'SG', R, ' (+%d declared)' % len(OUT), ', + a declared exclusion in its header'); D.heading('**%d conditions.' % len(conds)); assert one('cap_unit') == 'COST'
    assert (n + len(OUT)) % len(conds) == 0; D.phrase('%d problems × {plain, salt-diet} × %d reps = **%d conditions.**' % (len({p for p, _ in conds}), (n + len(OUT)) // len(conds), len(conds)))
    D.derived('§1 ·', ['rows in the table %d run_state %s' % (n, tally(R, 'run_state', STATE)), 'model %s, derived per cell from its own served-*.out, %d of %d' % (m, n, n),
        'w1_fenced `%s` for all %d — GREENFIELD HAS NO SEED, so there is no W1 witness to fence' % (one('w1_fenced'), n)])
    D.phrase('`cap_unit` is `%s` and the cap is `$%s` for every' % (one('cap_unit'), one('cap')))
    of = lambda a: '%d of %d' % (len(capped(arm(a))), len(arm(a)))
    D.derived('§2 ·', ['cells CAPPED at $%s suite' % one('cap')] + ['%s %d %s %s' % (a, len(arm(a)), of(a), tally(arm(a), 'suite', SUITE)) for a in ARMS]); D.phrase('it cuts %d salt-diet cells and %d plain ones.' % tuple(len(capped(arm(a))) for a in reversed(ARMS)))
    D.derived('§3 ·', ['suite %s (of %d)' % (tally(R, 'suite', SUITE), n), 'per problem ' + ' · '.join('%s %d/%d' % (p, passed(by(p)), len(by(p))) for p in PROB), 'the two non-PASS cells, named:']
        + ['%s %s %s %s %s %s $%.2f %s' % (r['cell'], r['problem'], r['arm'], r['suite'], r['tests'], r['run_state'], float(r['final_COST']), 'CAPPED' if r in C else 'not capped') for r in bad])
    ran = [r for r in bad if r['tests'] != '0/0']; assert [r['cell'] for r in ran] == ['clbgfp03']; D.phrase('it LANDED, was not capped, spent $%.2f, and its suite ran and returned **%s**' % (float(ran[0]['final_COST']), ran[0]['tests'].replace('/', ' of ')))
    D.phrase("the block's %d/%d is therefore over %d scorable cells, not %d." % (passed(R), n, n - len(bad) + len(ran), n)); D.phrase('n is %d in the table and %d in the run.' % (n, n + len(OUT)))
    mc, tc, tt = ({a: g(col(arm(a), x)) for a in ARMS} for g, x in ((med, 'final_COST'), (sum, 'final_COST'), (sum, 'final_T'))); x = lambda d: d['salt-diet'] / d['plain']; cents = lambda d: {a: round(v, 2) for a, v in d.items()}
    # the printed row divides the ROUNDED dollars; §C (2026-10-19) has the ratio of the unrounded medians
    D.derived('§4 ·', ['%s $%.2f $%.2f %s %d of %d' % (a, mc[a], tc[a], '{:,}'.format(int(tt[a])), passed(arm(a)), len(arm(a))) for a in ARMS] + ['ratio %.2fx %.2fx %.2fx' % (x(cents(mc)), x(cents(tc)), x(tt))], 'median COST total COST total T suite PASS')
    o = table(E + 'blockO-cells.tsv'); D.phrase('on `brownfield × none` at Opus the median cost ratio is **%.2f×**' % x({a: med(col([r for r in o if r['arm'] == a], 'final_COST')) for a in ARMS}))
    D.phrase('here on `greenfield × none` at Sonnet it is **%.2f×**' % x(cents(mc))); D.phrase('the unrounded ratio is **%.2fx** (printed %.2fx). The total COST ratio %.2fx and the T ratio %.2fx are right.' % (x(mc), x(cents(mc)), x(tc), x(tt)))
    D.derived('§6 ·', ['cells %d fired; %d with a derivable served model, staged at ~/bench-dry/clb-score/, scored as they landed' % (n + len(OUT), n), "model model_served_v3.py, from each cell's own served-<cell>.out; %d of %d %s" % (n, n, m)])
    D.quoted('§6 ·', 6, 'names of the programs and of the files that the figures were made with', '2a11b2c8d194')
    late(D)
    # the numbers that the headings have in words
    gate_cells(D, N)
    reason_notes.stand(D, reason_notes.V + N + '.md')      # the figures of the erratum of 2026-12-23
    return D


main(check, os.path.join(H, N + '.md'), 'eea6d022f5f0', '14da20b107e7')

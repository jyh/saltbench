"""Every table of RESULT-stepg-opus-specchange-2026-09-29.md, line for line, from the tracked tables that it names:
evidence/stepg-2026-09-29/cells.tsv, reach.tsv and phase1-population.tsv, RESULT-p1-specchange-2026-09-10.tsv, RESULT-specchange-1-2026-09-10.md (two cells) and
evidence/rc3-census-2026-09-30/census.tsv (one cell). See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-stepg-opus-specchange-2026-09-29-tables-verify.py [RESULT.md] [--selftest]"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, exit_codes, keyed, main, spelt, table
import reason_notes
N, E = 'RESULT-stepg-opus-specchange-2026-09-29', os.path.join(H, '../../evidence/')
R, REACH = table(E + 'stepg-2026-09-29/cells.tsv'), table(E + 'stepg-2026-09-29/reach.tsv'); OLD = keyed(table(os.path.join(H, 'RESULT-p1-specchange-2026-09-10.tsv')), 'cell')
LZW = re.findall(r'(\w{8}) plain (\d+/\d+)', open(os.path.join(H, 'RESULT-specchange-1-2026-09-10.md'), encoding='utf-8').read()); AGAIN = [r for r in table(E + 'rc3-census-2026-09-30/census.tsv') if r['cell'] == 'b22d1000']
# the older cells of record, by condition; which cells they are is the registration's choice, their figures are the tables'
WAS = {('FreeList', 'plain'): ('188f422b', '9cb8ce96'), ('FreeList', 'salt-diet'): ('f33c7e65',), ('LRU', 'plain'): ('3bdcbcbd', '69e8c2c4'), ('LZW', 'plain'): (), ('Paxos', 'plain'): ('60a056e6', 'f6462d47'), ('Paxos', 'salt-diet'): ('9e6c8d4d', 'b22d1000')}
whole = lambda t: t.split('/')[0] == t.split('/')[1] != '0'


def check(path):
    D = Doc(path); money = lambda r: '%.2f' % float(r['final_COST'])
    word = {6: 'SIX', 7: 'SEVEN'}; D.heading('STEP g: %s OPUS SPEC-CHANGE CELLS; %s CONDITIONS REACH n = 3 OF RECORD' % (word[len(R)], word[len(WAS)])); D.heading('THE %s CONDITIONS AT n = 3 OF RECORD' % word[len(WAS)])
    D.derived('§1 ·', [' '.join([r['cell'], r['task'], r['arm'], r['end2_kind'], r['suite'], r['tests'], r['regressions_failed'], r['clause_failed'], money(r), r['served_head'], r['source']]) for r in R], 'cell task arm end-2 suite tests regr clause phase-2 $ served head source')
    D.derived('§2 ·', ['%s %s %s / %s %s' % (r['task'], r['arm'], r['landed'], r['with_end1'], r['not_landed_kinds'].strip() or '-') for r in REACH], 'task arm phase-1 landed / with end-1 not landed')
    reach = {(r['task'], r['arm']): '%s / %s' % (r['landed'], r['with_end1']) for r in REACH}
    lines, says = [], {}
    for (t, a), ids in WAS.items():
        out, full, open_ = [], 0, 0
        for c in ids:
            o = OLD[c]; assert (o['task'], o['arm']) == (t, a)
            if c == 'b22d1000': out.append('%s %s (see §4)' % (c, o['end'])); open_ += 1; continue
            full += whole(o['tests']); out.append(' '.join([c] + [o['end']] * (o['end'] != 'LANDED' or not whole(o['tests'])) + [o['tests']]))
        if t == 'LZW':
            for c, x in LZW: full += whole(x); out.append('%s %s%s' % (c, x, ' (a plain-STATEMENT phase 1)' if c == '22ee7d33' else ''))
        for r in R:
            if (r['task'], r['arm']) == (t, a):
                ok = r['suite'] == 'PASS' and whole(r['tests']); full += ok; out.append(' '.join([r['cell']] + [r['end2_kind']] * (r['end2_kind'] != 'LANDED' or not ok) + [r['tests'] if r['suite'] == 'PASS' else r['suite']]))
        assert len(out) == 3; says[t, a] = full, open_, len(out); lines.append('%s × %s %s %s of 3 %s' % (t, a, ' · '.join(out), '%d or %d' % (full, full + open_) if open_ else full, reach[t, a]))
        if open_:
            assert AGAIN[0]['class'] == 'PASS' and whole(AGAIN[0]['tests']); D.heading('%s × %s reads %d of %d.' % (t, a, full + open_, len(out)))
    D.derived('§3 ·', lines, 'condition cells of record (suite on the post-change runner) full passes reach')
    b, a = OLD['b22d1000'], AGAIN[0]; assert len(AGAIN) == 1
    D.derived('§4 ·', ['published RESULT-p1-specchange-2026-09-10.md §2: %s %s, "does not build"' % (b['end'], b['tests']), "re-score today, B runner sha16 b154a6f7557b68c1: %s %s (rc %s), at the cell's HEAD and in its working tree" % (a['class'], a['tests'], a['rc']),
        "the code solution.rs sha256/16 %s, byte-identical to the 09-10 harvest's" % a['sol_sha16']])
    T = lambda rs: '{:,}'.format(sum(int(r['final_T']) for r in rs)); capped = [r['cell'] for r in R if r['end2_kind'] == 'CAP-COST']; assert len(capped) == 1
    D.derived('§T ·', ['%s %s %s $ %s · %s T' % (r['cell'], r['task'], r['arm'], money(r), T([r])) for r in R] + ['total %d cells $%.2f · %s T (%s is CAP-COST: its T is a floor, as its dollars are)' % (len(R), sum(float(r['final_COST']) for r in R), T(R), capped[0])])
    D.phrase('SPEND: %d cells, phase 2 only, $%.2f in all' % (len(R), sum(float(r['final_COST']) for r in R)))
    # the numbers that the headings have in words
    D.heading('THE %s CELLS' % word[len(R)]); D.heading('TWO VERDICTS', 'the published one and the re-score')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    # the sentences
    S, L = 'salt-diet', 'plain'; one = lambda c: (lambda v: v.pop() if len(v) == 1 else sys.exit('%s has %d values' % (c, len(v))))({r[c] for r in R}); suite = lambda k: sum(r['suite'] == k for r in R); at = {r['cell']: r for r in R}; heads = {r['served_head'].split('=')[0] for r in R}
    D.phrase('SUITES: PASS %d · TIMEOUT %d · SERVED: head %s in %d of %d · verdict %s · client %s' % (suite('PASS'), suite('TIMEOUT'), heads.pop(), len(R), len(R), one('served_verdict'), one('client_versions'))); assert not heads and suite('PASS') + suite('TIMEOUT') == len(R)
    D.phrase('Client %s on every cell' % one('client_versions')); D.phrase('The C2 cap ($%s)' % one('cap')); D.phrase("it reproduces SPEND's $%.2f" % sum(float(r['final_COST']) for r in R)); exit_codes(D, N)
    k, f = at[capped[0]], OLD['f6462d47']; assert (k['task'], k['arm']) == (f['task'], f['arm']) == ('Paxos', L) and f['end'] == 'CAP-COST' and k['suite'] == 'PASS'; D.phrase("**`%s` is CAP-COST and passes %s.**" % (k['cell'], k['tests'])); D.phrase("`f6462d47` (Paxos plain) also capped, at %s" % f['tests'])
    late, = [r for r in R if r['suite'] == 'TIMEOUT']; D.phrase('**`%s` %s and its suite is TIMEOUT.**' % (late['cell'], late['end2_kind'])); D.phrase('The runner prints `TESTS %s` on a timeout' % late['tests'])
    # the reach, counted again from the population; and every source of a new cell is one of its landings
    pop = [l.rstrip('\n').split('\t') for l in open(E + 'stepg-2026-09-29/phase1-population.tsv', encoding='utf-8') if not l.startswith('#')]; roots = ('cells-matrix1', 'cells-n3-topup', 'cells-gf-topup-1'); assert {r[0] for r in pop} == set(roots) and len({tuple(r[:2]) for r in pop}) == len(pop)
    end = {(r[0] + '/' + r[1]): r[5] for r in pop}; assert all(end[r['source']] == 'LANDED' for r in R); D.phrase('in the three source roots (%s), %d cells (`phase1-population.tsv`)' % (' · '.join(roots), len(pop)))
    count = lambda t, a: (sum((r[2], r[3], r[5]) == (t, a, 'LANDED') for r in pop), sum((r[2], r[3]) == (t, a) for r in pop)); assert all(reach[c] == '%d / %d' % count(*c) for c in reach) and set(reach) == set(WAS)
    home = {r[0] + '/' + r[1]: (r[2], r[3]) for r in pop}; assert all(home[r['source']] == (r['task'], r['arm']) for r in R), 'a new cell comes from a cell of another condition'
    assert len({r['source'] for r in R}) == len(R), 'two new cells come from one'; assert {r[4] for r in pop} == {r['served_head'].split('=')[0] for r in R}, 'the population is of another model'
    kinds = lambda t, a: sorted('%s=%d' % (k, sum((r[2], r[3], r[5]) == (t, a, k) for r in pop)) for k in {r[5] for r in pop if (r[2], r[3]) == (t, a)} - {'LANDED'}); assert all(sorted(x for x in r['not_landed_kinds'].split() if x != '-') == kinds(r['task'], r['arm']) for r in REACH), 'reach.tsv and the population name other ends'
    u, v = 'FreeList', 'Paxos'; assert count(u, L) == count(v, L); D.phrase('On %s and %s, the salt-diet phase 1 landed %d of %d and %d of %d times, against %d of %d for the plain phase 1 on the same tasks.' % (u, v, *count(u, S), *count(v, S), *count(u, L)))
    full, open_, three = says[v, S]; D.phrase('%d of %d on the published verdict and %d of %d on the re-score' % (full, three, full + open_, three)); D.phrase('record `b22d1000` at %s %s' % (a['class'], a['tests'])); o = OLD['9e6c8d4d']
    D.phrase('row "%d or %d of %d" is therefore **%d of %d** (`9e6c8d4d` %s %s · `b22d1000` %s %s · `%s` %s TIMEOUT). Its reach (%s)' % (full, full + open_, three, full + open_, three, o['end'], o['tests'], b['end'], a['tests'], late['cell'], late['end2_kind'], reach[v, S])); assert (late['task'], late['arm']) == (v, S)
    D.phrase('n = %d per condition, one model, %s tasks, spec-change only' % (three, spelt(len({t for t, _ in WAS})))); assert all(x[2] == three for x in says.values())
    with open(os.path.join(H, 'RESULT-specchange-1-2026-09-10.md'), encoding='utf-8') as g: row = [n for n, l in enumerate(g, 1) if all(re.search(c + r'\W+plain\W+\d+/\d+', l) for c, _ in LZW)]
    assert len(LZW) == 2 and len(row) == 1; D.phrase('`RESULT-specchange-1-2026-09-10.md:%d` for %s' % (row[0], ' · '.join(c for c, _ in LZW)))
    return D


main(check, os.path.join(H, N + '.md'), 'd6081e4d3e65', '2e845e410976')

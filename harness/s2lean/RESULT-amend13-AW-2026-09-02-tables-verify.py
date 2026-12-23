"""Every table of RESULT-amend13-AW-2026-09-02.md (in the root of the repository), line for line, its read, its pairs and its price, from
evidence/amend13-AW-2026-09-02/ (thirty manifests in episode-records.tar, the landing log, the two clocks); the plain arm at the same tier from
evidence/opus-reach-read-2026-08-31/, the two arms at the lower tier from treatment-read-2026-08-31/, u15-read-2026-08-30/ and f3-read-2026-08-29/.
See ../systems-v3/result_blocks.py for what this sees and what it does not. It does not run Lean: a class that is wrong in a manifest is wrong here,
and section 3's account of the altered statement is prose, corrected in the file by amendment 14.
usage, from any folder: python3 RESULT-amend13-AW-2026-09-02-tables-verify.py [RESULT.md] [--selftest]"""
import hashlib, os, re, sys
from collections import Counter
from datetime import datetime, timezone
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '../systems-v3')]
from episode_manifests import EVIDENCE, episodes, floor90, pick
from result_blocks import Doc, main, spelt
import reason_notes
N, E = 'RESULT-amend13-AW-2026-09-02', os.path.join(EVIDENCE, 'amend13-AW-2026-09-02')


def rd(*path):
    with open(os.path.join(*path), encoding='utf-8') as f:
        return f.read()


ROWS = episodes('amend13-AW-2026-09-02/episode-records.tar'); A, B = pick(ROWS, 'a1', 'A'), pick(ROWS, 'a1', 'B'); assert len(A) + len(B) == len(ROWS)
OPUS = episodes('opus-reach-read-2026-08-31/07-all-60-manifests.json'); LOWER = episodes('treatment-read-2026-08-31/manifests-a1-a2.json')
LOG, WATCH, LAND = rd(E, 'logs-run_s2_stage0.log'), rd(E, 'logs-halt_watch.log'), [l.split() for l in rd(E, 'logs-s2-landings.log').splitlines()]
# the fifteen in the order of the draw: the driver's list, the landing log and the manifests name the same ones, in both stages
IDS = [int(x) for x in re.findall(r'problem_(\d+)', re.search(r'ONLY_IDS .*', LOG).group())]; n = len(IDS); EP = {r['ep']: r for r in ROWS}; drawn = int(re.search(r'S2 STAGE B DRIVER DONE k=(\d+)', LOG).group(1))
assert [(int(l[1][8:]), l[2]) for l in LAND] == [(p, s) for s in 'AB' for p in IDS] and all((l[2], l[4], int(l[5])) == (EP[l[0]]['stage'], EP[l[0]]['term'], EP[l[0]]['gov']) and int(l[1][8:]) == EP[l[0]]['pid'] for l in LAND)
assert {r['regime'] for r in ROWS} == {(100, 10800, 30000000, 'claude-opus-5', 'high')} and all(r['models'] == {'claude-opus-5'} for r in ROWS) and {r['cls'] for r in A} == {'PASS'}
won = lambda rows: {r['pid'] for r in rows if r['cls'] == 'PASS'}; P1, P0, P2 = won(B), won(pick(OPUS, 'a0', 'B')), won(pick(OPUS, 'a2', 'B'))
# at the lower tier the run with 100 calls counts; three plain cells ran with 40 and were not repeated
cap = lambda rows: {p: max((r for r in rows if r['pid'] == p), key=lambda r: r['cap']) for p in IDS}; low = lambda rows, arm: won(cap([r for r in rows if (r['arm'], r['stage']) == (arm, 'B')]).values())
Q1, Q2, Q0 = low(LOWER, 'a1'), low(LOWER, 'a2'), low(episodes('u15-read-2026-08-30/manifests-amend3.json', 'f3-read-2026-08-29/ep-*/manifest.json'), 'a0')
big, m = '{:,}'.format, lambda x: x / 1e6; TA, TB = (sorted(r['gov'] for r in X) for X in (A, B)); sa, sb = sum(TA), sum(TB); one = max(B, key=lambda r: r['gov'])
at = lambda word: datetime.strptime(next(l for l in LOG.splitlines() if word in l)[:20], '%Y-%m-%dT%H:%M:%SZ'); starts = [datetime.strptime(l[:20], '%Y-%m-%dT%H:%M:%SZ') for l in LOG.splitlines() if 'SMOKE GATE OK' in l]
mins = [(at('S2 STAGE %s DRIVER DONE' % s) - t).total_seconds() / 60 for s, t in zip('AB', starts)]; POLL = [int(x) for x, _ in re.findall(r'POLL tok=(\d+)/(\d+)', WATCH)]; assert {x for x in re.findall(r'POLL tok=\d+/(\d+)', WATCH)} == {'35000000'} and len(POLL) == WATCH.count('POLL ')


def check(path):
    D = Doc(path); G = '## §1 '; c, t = Counter(r['cls'] for r in B), Counter(r['term'] for r in B); d1 = len(P1) - len(Q1)
    D.heading('`P1 = %d/%d` ⇒ `Δ1 = +%d`' % (len(P1), n, d1)); assert 9 <= len(P1) <= 11; order = [p for p in IDS if p in P1]
    D.derived(G, ['stage B ISOMORPHISM PROVEN: a1 proven %d/%d (counted rows %d, resolved %d)' % (len(P1), drawn, len(B), len(B)), "classes={'PASS': %d, 'AXIOMS_FAIL': %d, 'STATEMENT_ALTERED': %d} terms={'DONE': %d, 'ROUNDS_EXHAUSTED': %d}" % (c['PASS'], c['AXIOMS_FAIL'], c['STATEMENT_ALTERED'], t['DONE'], t['ROUNDS_EXHAUSTED']), 'proven: %s' % order]); assert sum(c.values()) == sum(t.values()) == c['PASS'] + c['AXIOMS_FAIL'] + c['STATEMENT_ALTERED'] == t['DONE'] + t['ROUNDS_EXHAUSTED']
    D.phrase("`a1`'s Sonnet baseline is **%d**, so **`Δ1 = +%d`**" % (len(Q1), d1)); assert len(P0) - len(Q0) == len(P2) - len(Q2) == 2; D.phrase('Both content arms moved **+%d** at this tier; the placebo moved **+%d**' % (len(P0) - len(Q0), d1))
    D.phrase('stage A 2026-09-01T%sZ · stage B %sZ · **DRIVER DONE** 2026-09-02T%sZ' % (*(s.strftime('%X') for s in starts), at('S2 STAGE B DRIVER DONE').strftime('%X')))
    # the pairs
    W = '## §2 '; s = lambda x: '{%s}' % ', '.join(map(str, sorted(x))); b, cc = P0 - P1, P1 - P0
    D.derived(W, ['%s @ Opus %s %d/%d' % (a, s(x), len(x), n) for a, x in (('a0', P0), ('a1', P1))] + ['b (a0-only) = %s = %d c (a1-only) = %s = %d |b − c| = %d n_d = %d' % (s(b), len(b), s(cc), len(cc), abs(len(b) - len(cc)), len(b | cc))]); assert abs(len(b) - len(cc)) < 5
    D.words(W, ["⇒ INDISTINGUISHABLE (|b − c| < 5), on the campaign's standing rule. No p-value."]); D.phrase('`b(a0 only)=0 c(a1 only)=%d`' % len(P1)); assert P1 < P0 and b == {112} and (Q1 - Q0, Q0 - Q1) == ({73}, {4}); D.phrase('(`a1` won `73`, lost `4`)')
    # the altered statement: the file that was kept, and the class that the episode has without it
    with open(os.path.join(E, 'p112_canonical_STATEMENT_ALTERED.lean'), 'rb') as f:
        kept = f.read()
    assert b'start_def' not in kept and b'end_def' not in kept and hashlib.sha256(kept).hexdigest().startswith('d1a3d677411de26e'); D.phrase('(`grep` count 0 across %d lines)' % kept.count(b'\n')); lost = [r for r in B if r['cls'] == 'STATEMENT_ALTERED']; assert [r['pid'] for r in lost] == [112]; D.heading('`STATEMENT_ALTERED` ON `%d` IS A' % lost[0]['pid'])
    D.phrase('**`{PASS %d, AXIOMS_FAIL %d}`**, not `{PASS %d, AXIOMS_FAIL %d, STATEMENT_ALTERED %d}`' % (c['PASS'], c['AXIOMS_FAIL'] + len(lost), c['PASS'], c['AXIOMS_FAIL'], len(lost))); assert all('sorryAx' in r['axioms']['spec_isomorphism'] for r in B if r['cls'] != 'PASS'); assert c['AXIOMS_FAIL'] == 5
    # the predictions
    assert P1 - Q1 == {141} and not Q1 - P1 and not {0, 96, 112, 127, 18} & P1; D.phrase('**`a1` gains `{141}` specifically. — HELD EXACTLY.**'); D.phrase('HELD (%d losses).' % len(Q1 - P1)); D.phrase('— FAILED. Actual %s.**' % big(sa + sb))
    # the price, on the governing meter
    row = lambda v: 'p50 %s · p90 %s · ' % (big(median(v)), big(floor90(v)))
    D.derived('## §5 ', ['| stage A | ≈4M | **%s** (%smax %s) |' % (big(sa), row(TA), big(TA[-1])), '| stage B | ≈11M | **%s** (%s**max %s**) |' % (big(sb), row(TB), big(TB[-1])), '| **total** | **≈15M, predicted to come in UNDER** | **%s — OVER by %.1f %%** |' % (big(sa + sb), 100 * (sa + sb) / 15e6 - 100),
        '| wall | — | ~%.0f min (A %.0f · B %.0f) |' % (sum(mins), *mins)], ['| | registered | actual |', '|---|---|---|'])
    D.phrase('Stage A came in at **%.0f %%** of estimate' % (100 * sa / 4e6)); corner = int(re.search(r'p90\(a2@Opus, ([\d,]+)\)', rd(H, '../../AMENDMENT-13-AW-2026-09-01.md')).group(1).replace(',', '')); assert corner == sorted(r['gov'] for r in pick(OPUS, 'a2', 'B'))[13]
    D.phrase("`problem_%d` at **%s tokens, %.0f %% of stage B's entire total, and %.1f× the p90" % (one['pid'], big(one['gov']), 100 * one['gov'] / sb, one['gov'] / corner)); D.phrase('Excluding it, stage B is %.2fM and the run lands at %.1fM' % (m(sb - one['gov']), m(sa + sb - one['gov'])))
    # the integrity section
    D.phrase('**%d manifests considered, %d scored, 0 dropped**' % (len(ROWS), len(ROWS))); D.phrase('**Recall instrument, `a1`: %d passes, suspect 0.** Stage A **%d/%d PASS**' % (len(P1), len(A), n)); assert '(arm a1 [placebo], for information: passes %d, suspect 0)' % len(P1) in rd(E, 'morning_line_AW_READ.txt')
    # ERRATUM 1: the enforcer's highest reading, and when the kept receipt of the content gate was made
    X = '## ⚠️ ERRATUM 1'; D.phrase('peak `tok=%s / 35,000,000` = **%.0f %%**' % (big(POLL[-2]), 100 * POLL[-2] / 35e6)); assert POLL[-1] == max(POLL) == sum(r['tok'] for r in B)
    gate = re.findall(r'green problem_(\d+)/a1 +(ep-\w+) +end_utc=(\d+) \(([\d.]+) h ago\)', rd(E, 'bc_gate_PASS.txt')); assert [int(g[0]) for g in gate] == IDS and all(EP[g[1]]['end'] == int(g[2]) for g in gate); ages = [float(g[3]) for g in gate]
    lo, hi = max(int(g[2]) + 3600 * (float(g[3]) - .05) for g in gate), min(int(g[2]) + 3600 * (float(g[3]) + .05) for g in gate); done = at('S2 STAGE B DRIVER DONE').replace(tzinfo=timezone.utc).timestamp(); assert done < lo < hi
    D.derived(X, ['the highest reading of the enforcer %s of 35,000,000, %.0f %% (printed %s, %.0f %%)' % (big(POLL[-1]), 100 * POLL[-1] / 35e6, big(POLL[-2]), 100 * POLL[-2] / 35e6), "the ages of stage A's cells in the kept receipt %.1f to %.1f h (printed 0.0 to 0.5 h)" % (min(ages), max(ages))])
    D.phrase('every cell 0.0–0.5 h old'); D.phrase('with every cell 0.0 to 0.5 h old')      # what section 6 printed, and the ERRATUM's quote of it
    D.phrase('made between %s and %s UTC on 2026-09-02, after stage B had ended at %s' % (*(datetime.fromtimestamp(x, timezone.utc).strftime('%H:%M') for x in (lo, hi)), at('S2 STAGE B DRIVER DONE').strftime('%X')))
    # the numbers that the headings have in words
    D.heading('**%s HELD, ONE FAILED**' % spelt(D.points('## §4 ') - 1).upper()); D.fails += ['not one failed'] * (D.points('## §4 ', r'\d+\. ⛔') != 1)
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(H, '../..', N + '.md'), '1b5165c49fd8', 'd2da21d9215f')

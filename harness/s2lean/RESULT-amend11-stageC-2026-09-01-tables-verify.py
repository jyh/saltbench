"""Every table of RESULT-amend11-stageC-2026-09-01.md (in the root of the repository), line for line, its gate, its price and its medians, from
evidence/amend11-stageC-step1-2026-09-01/: the twelve manifests in episode-records.tar, vac_probe.json, the landing log and the two clocks; the stage-B side
from evidence/opus-reach-read-2026-08-31/ and evidence/f3-read-2026-08-29/ and u15-read-2026-08-30/. The registered prices are computed again from AMENDMENT-11's own three figures,
which are themselves held to the stage-B manifests.
See ../systems-v3/result_blocks.py for what this sees and what it does not. It does not run Lean: a class that is wrong in a manifest is wrong here.
usage, from any folder: python3 RESULT-amend11-stageC-2026-09-01-tables-verify.py [RESULT.md] [--selftest]"""
import json, math, os, re, sys
from datetime import datetime
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '../systems-v3')]
from episode_manifests import EVIDENCE, episodes, floor90, pick
from result_blocks import Doc, main, spelt
import reason_notes
N, E = 'RESULT-amend11-stageC-2026-09-01', os.path.join(EVIDENCE, 'amend11-stageC-step1-2026-09-01')


def rd(*path):
    with open(os.path.join(*path), encoding='utf-8') as f:
        return f.read()


ROWS = episodes('amend11-stageC-step1-2026-09-01/episode-records.tar'); C = pick(ROWS, 'a0', 'C'); assert len(C) == len(ROWS) and len({r['cap'] for r in C}) == 1
B = pick(episodes('opus-reach-read-2026-08-31/07-all-60-manifests.json'), 'a0', 'B'); S = pick([r for r in episodes('u15-read-2026-08-30/manifests-amend3.json', 'f3-read-2026-08-29/ep-*/manifest.json') if r['cap'] == 100], 'a0', 'B')
VAC, LOG, WATCH, LAND = json.loads(rd(E, 'vac_probe.json')), rd(E, 'logs-run_s2_stage0.log'), rd(E, 'logs-halt_watch.log'), [l.split() for l in rd(E, 'logs-s2-landings.log').splitlines()]
# the registered twelve, in the order of the draw: the driver's list, the landing log, the instrument's line and the manifests name the same ones
IDS = [int(x) for x in re.findall(r'problem_(\d+)', re.search(r'ONLY_IDS .*', LOG).group())]; n = len(IDS); BY = {r['pid']: r for r in C}
assert [int(l[1][8:]) for l in LAND] == IDS and set(BY) == set(IDS) == set(map(int, re.search(r'n=12 ids \[([\d, ]+)\]: a0 proven', rd(E, 'morning_line_GATE_READ.txt')).group(1).split(','))) and all((l[0], l[4], int(l[5])) == (BY[p]['ep'], BY[p]['term'], BY[p]['gov']) for l, p in zip(LAND, IDS))
assert {r['regime'] for r in C} == {(100, 10800, 20000000, 'claude-opus-5', 'high')} and all(r['models'] == {'claude-opus-5'} for r in C) and {a for r in C for v in r['axioms'].values() for a in v} <= {'propext', 'Classical.choice', 'Quot.sound'}
P0 = sum(r['cls'] == 'PASS' for r in C); GOV, TOK = (sorted(r[k] for r in C) for k in ('gov', 'tok')); total = sum(GOV); big = '{:,}'.format
at = lambda word, text=LOG, last=False: [datetime.strptime(l[:20], '%Y-%m-%dT%H:%M:%SZ') for l in text.splitlines() if word in l][-1 if last else 0]
wall = int((at('S2 STAGE C DRIVER DONE') - at('SMOKE GATE OK')).total_seconds()); POLL = [(int(a), int(b)) for a, b in re.findall(r'POLL tok=(\d+)/(\d+)', WATCH)]; peak = max(a for a, _ in POLL); assert {b for _, b in POLL} == {50000000} and len(POLL) == WATCH.count('POLL ')
# AMENDMENT 11 section 6: the mean and the p90 (here the fourteenth of fifteen) of stage B at the same tier, on `metered_sum`
MEAN, MED, P90 = (int(x.replace(',', '')) for x in re.search(r'\| stage B `a0` \| 15 \| [\d,]+ \| \*\*([\d,]+)\*\* \| ([\d,]+) \| ([\d,]+) \|', rd(H, '../../AMENDMENT-11-stageC-2026-09-01.md')).groups()); b = sorted(r['tok'] for r in B)
assert (round(sum(b) / 15), median(b), b[math.ceil(.9 * 15) - 1]) == (MEAN, MED, P90); mid, corner = n * MEAN * 2, n * P90 * 3


def check(path):
    D = Doc(path); G = '## §1 '
    D.heading('THE REGISTERED %d,' % n); D.heading('AMENDMENT 11 STEP 1', 'the name of the step'); D.heading('`P0 = %d` ⇒ **CEILING HOLD**' % P0); assert 8 <= P0 <= 12
    D.words(G, ["REGISTERED POPULATION UC = U ∖ c_dead (amendment 11's gate is a COUNT over THIS set, not a rate over"]); D.derived(G, ['the 22 above) n=%d ids [%s]: a0 proven %d/%d = %.1f%%' % (n, ', '.join(map(str, IDS)), P0, n, 100 * P0 / n)])
    D.phrase('`P0` = %d lies in 8–12' % P0); D.phrase('At `P0 = %d` that is **`c ≤ %d`**' % (P0, n - P0)); D.phrase('**%d rows and only %d**' % (len(LAND), n)); D.phrase('Classes: `{\'PASS\': %d}`. Terminations: `{\'DONE\': %d}`' % (P0, sum(r['term'] == 'DONE' for r in C)))
    calls = sorted(r['calls'] for r in C); D.phrase('`claude-opus-5` in all %d episodes, %d–%d calls each' % (n, calls[0], calls[-1])); D.phrase('Dispatch** 2026-09-01T%sZ · **DRIVER DONE** %sZ' % (at('SMOKE GATE OK').strftime('%X'), at('S2 STAGE C DRIVER DONE').strftime('%X')))
    D.phrase('ARMED %sZ, **%d s before the first episode**' % (at('ARMED', WATCH).strftime('%X'), (at('CLAUDE started') - at('ARMED', WATCH)).total_seconds())); D.phrase('at `tok=%d landed=%d`' % (peak, n))
    # section 2: the values at the frozen probe points
    W = '## §2 '; V = {r['problem']: r for r in VAC['rows']}; bad = sum(not r['correct_at_probe'] for r in V.values()); hard = [r for r in V.values() if not r['soft']]; assert len(V) == VAC['f_vac_den'] and bad == VAC['f_vac_num'] and all(r['episode'] == BY[p]['ep'] and r['class'] == BY[p]['cls'] == 'PASS' for p, r in V.items())
    say = lambda p: ('CORRECT' if V[p]['correct_at_probe'] else 'WRONG') + (' **[soft cell]**' if V[p]['soft'] else ''); v = lambda p, k: V[p]['values'][k]
    D.derived(W, ['| `0` | spec guarded by `numbers.length > 1` | `impl [] 0.5`, `impl [1] 0.5` | `%s`, `%s` | %s |' % (v(0, 'empty'), v(0, 'single'), say(0)), '| `4` | spec guarded by `0 < numbers.length` | `impl []` | `%s` | %s |' % (v(4, 'empty_value'), say(4)),
        '| `96` | spec fixes membership only — never order or multiplicity; `7` is not a `#test` input | `impl 7` | `%s` | %s |' % (v(96, 'at7'), say(96)),
        '| `127` | spec guarded by `s1 ≤ e1 → s2 ≤ e2`; `(5,0)` is ill-formed, so even the totality clause is switched off | `impl (5,0) (0,10)` | `%s` | %s |' % (v(127, 'illformed'), say(127))], ['| problem | why vacuous there | probe | value | verdict |', '|---|---|---|---|---|'])
    D.heading('f_vac = %d/%d = %.3f' % (bad, len(V), bad / len(V))); D.phrase('**`f_vac = %d/%d`; hard cells only' % (bad, len(V))); D.phrase('`%d/%d`.** ⇒ **NOT ONE' % (sum(not r['correct_at_probe'] for r in hard), len(hard))); D.phrase('This is **n = %d, one probe region each' % len(V))
    # section 3: `m_C` as it was printed, the seventh and the sixth of the twelve, both of the governing meter, over stage B's median of the other one
    assert P0 not in range(8, 12); D.phrase('**`P0 = %d`, and %d ∉ [8,11]**' % (P0, P0)); D.phrase('median stage-C tokens exceed stage B\'s %s' % big(MED))
    D.phrase('Measured median (governing) **%s ⇒ `m_C` ≈ %.2f**; on `metered_sum`, %s ⇒ %.2f.' % (big(GOV[6]), GOV[6] / MED, big(GOV[5]), GOV[5] / MED))
    D.phrase('`146` in %d s, `142` in %d s, `141` in %d s' % tuple(BY[p]['wall'] for p in (146, 142, 141))); s141 = next(r for r in S if r['pid'] == 141); assert s141['cls'] != 'PASS'
    D.phrase('it burned **%s tokens across %d calls and FAILED**; here it certifies in **%s tokens and %d s**' % (big(s141['gov']), s141['calls'], big(BY[141]['gov']), BY[141]['wall']))
    # section 4: the price
    D.heading('**%s METERED / %.1f MIN**' % (big(total), wall / 60)); R = '## §4 '
    D.derived(R, ['| Step 1 total | central %.1fM · corner **%.1fM** · commission 8–24M | **%s** |' % (mid / 1e6, corner / 1e6, big(total)), '| wall | ≤12 h HALT | **%s s = %.2f h** |' % (big(wall), wall / 3600),
        '| per-episode governing | — | p50 **%s** · p90 %s · max %s · min %s |' % tuple(map(big, (GOV[6], floor90(GOV), GOV[-1], GOV[0]))), '| calls | R=%d | median **%d** (min %d, max %d) — the cap was never approached |' % (C[0]['cap'], median(calls), calls[0], calls[-1])], ['| | registered (§6) | actual |', '|---|---|---|'])
    D.phrase('**The run cost %.0f %% of my central estimate and %.1f %% of the pessimistic corner' % (100 * total / mid, 100 * total / corner)); D.phrase('never rose above **%.1f %%** of its threshold' % (100 * peak / 5e7)); D.phrase('the pessimistic corner was **%.0f× the truth**' % (corner / total))
    D.phrase('at %s tokens it would have cost %.0f %% of the run' % (big(GOV[0]), 100 * GOV[0] / total)); D.phrase('**certifies implementation + correctness proof on %d of %d**' % (P0, n)); D.phrase('at ~%.0fk tokens and ~%.1f min per problem' % (total / n / 1000, wall / n / 60)); D.phrase('Stage B is the isomorphism task and reads %d/%d at this tier' % (sum(r['cls'] == 'PASS' for r in B), len(B)))
    # ERRATUM 1: one meter on both sides, and the median of an even number is the mean of the two in the middle
    X = '## ⚠️ ERRATUM 1'; g = sorted(r['gov'] for r in B); near = {'%.2f' % (median(x) / median(y)) for x, y in ((GOV, g), (TOK, b))}; assert len(near) == 1 and median(b) == MED
    D.heading("`m_C` is %s on either meter" % near.pop()); D.derived(X, ['%s %s %s %.2f' % (m, big(int(median(x))), big(median(y)), median(x) / median(y)) for m, x, y in (('metered_sum_governing', GOV, g), ('metered_sum', TOK, b))], 'meter stage C median stage B median m_C')
    top = math.ceil(.9 * n); D.phrase('Its p90, %s, is the tenth of twelve; the instrument\'s own line (`morning_line_GATE_READ.txt`) takes the eleventh, %s.' % (big(floor90(GOV)), big(GOV[top - 1]))); assert GOV.index(floor90(GOV)) == 9 and top == 11 and 'p90=%d ' % GOV[10] in rd(E, 'morning_line_GATE_READ.txt')
    # the numbers that the headings have in words
    D.heading('THE %s THINGS IT IS NOT' % spelt(D.points('## §5 ', r'\*\*IT IS NOT ')).upper()); D.heading('the two medians of §3 are one meter read twice', 'the seventh and the sixth of twelve values of one meter, as the erratum says')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(H, '../..', N + '.md'), '0aa85712aba1', '398fc9a60ab5')

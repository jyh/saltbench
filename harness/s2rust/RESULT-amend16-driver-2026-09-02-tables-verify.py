"""Every table of RESULT-amend16-driver-2026-09-02.md (in the root of the repository), line for line, its prices and its gate, from
evidence/amend16-regime-boundary-2026-09-02/: run-box-manifests-2026-12-22.tsv (the manifests of the pilot's, the gate's and the two blind episodes), the two landing logs,
p0-metered-at-first-rc0.txt, p0-turns-to-first-rc0.txt, the registration of the draw and the re-scored check; and the lower tier's S2-Lean episodes for section 4.
See ../systems-v3/result_blocks.py for what this sees and what it does not. The tokens before the first clean run were counted from transcripts that are not
in this repository: here the printed count is divided again, not made again.
usage, from any folder: python3 RESULT-amend16-driver-2026-09-02-tables-verify.py [RESULT.md] [--selftest]"""
import json, os, re, sys
from statistics import mean, median
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '../s2lean'), os.path.join(H, '../systems-v3')]
from episode_manifests import EVIDENCE, episodes
from result_blocks import Doc, keyed, main, table, spelt
import reason_notes
N, E = 'RESULT-amend16-driver-2026-09-02', os.path.join(EVIDENCE, 'amend16-regime-boundary-2026-09-02')


def rd(name):
    with open(os.path.join(E, name), encoding='utf-8') as f:
        return f.read()


M = keyed(table(os.path.join(E, 'run-box-manifests-2026-12-22.tsv')), 'episode'); num = lambda ep, k: int(M[ep][k]); big, m = '{:,}'.format, lambda x: '%.1fM' % (x / 1e6)
PILOT, GATE = ([l.split() for l in rd(f).splitlines() if l] for f in ('pilot-landings.txt', 'p0-upper-landings.txt')); CHECK = json.loads(rd('rescored-ep-ef8d8dbb-check.json'))
for l in PILOT + GATE:                      # the landing logs and the manifests are two records of the same episodes
    r = M[l[0]]; assert (r['task_id'], r['termination'], r['class'], r['metered_sum']) == (l[1], l[3], l[4], l[5]) and (r['kept'], r['model']) == ('state', 'claude-opus-5'), l
FIRST = {e: (c, int(t.replace(',', '')), int(n), None if a == 'NEVER' else int(a), None if k == '-' else int(k.replace(',', ''))) for e, c, t, n, a, k in re.findall(r'(?m)^(ep-\w+)\s+(\w+)\s+([\d,]+)\s+(\d+)\s+(\d+|NEVER)\s+([\d,]+|-)', rd('p0-metered-at-first-rc0.txt'))}
assert all((M[e]['class'], num(e, 'metered_sum')) == v[:2] for e, v in FIRST.items()); CLEAN = {e: 100 * v[4] / v[1] for e, v in FIRST.items() if v[4]}
CALLS = {e: (int(n), None if a == 'NEVER' else int(a)) for e, n, a in re.findall(r'(?m)^  (ep-\w+)\s+referee calls\s+(\d+)\s+first rc=0 at call (\w+)', rd('p0-turns-to-first-rc0.txt'))}; TEN = [l[0] for l in GATE]; NINE = TEN[1:]; ref = lambda e: M[e]['rt_calls'] if num(e, 'rt_calls') < 2 else '≥1'; never = lambda a: 'NEVER' if a is None else str(a)
assert list(CALLS) == TEN and all(num(e, 'rt_calls') == CALLS[e][0] and FIRST[e][2] <= CALLS[e][0] for e in TEN) and all((FIRST[e][3] is None) == (CALLS[e][1] is None) == (FIRST[e][4] is None) for e in TEN)
QUOTE = int(re.search(r'RUN TOTAL \(summed per task\) +: ([\d,]+)', rd('p0-upper-tercile-registration.txt')).group(1).replace(',', '')); suite = lambda n: sum(map(int, re.findall(r'(\d+)(?: arms, 0 failed| passed, 0 FAILED)', rd('suite-%d-arms.txt' % n))))
LEAN = [r for r in episodes('u15-read-2026-08-30/manifests-amend3.json', 'f3-read-2026-08-29/ep-*/manifest.json') if (r['arm'], r['stage']) == ('a0', 'B')]
B1, B2, SEEN = 'ep-b5e58301', 'ep-3fba0475', 'ep-b115dc91'


def check(path):
    D = Doc(path); assert suite(97) == 97 and suite(113) == 113; D.phrase('**Suite: %d → %d arms, 0 failed.**' % (suite(97), suite(113))); t = lambda e: num(e, 'metered_sum')
    D.heading('`s2lean/episode_s2.sh:297-311`', 'the lines of a program')
    # the two blind episodes
    assert all((M[e]['kept'], M[e]['termination'], M[e]['class'], M[e]['rt_calls'], M[e]['task_id']) == ('specimen', 'DONE', 'PASS', '0', M[SEEN]['task_id']) for e in (B1, B2)); D.phrase('**`PASS`** · %s metered · %s s · %s calls.' % (big(t(B1)), M[B1]['wall_s'], M[B1]['calls'])); D.phrase('Twice** (%s and %s tokens)' % (big(t(B1)), big(t(B2))))
    D.words('### What the port had dropped', ['| dropped | what it is for |', '|---|---|', '| `cp "$JSONL" "$ST/session.jsonl"` | the transcript — the only record of what the agent did |', '| escape/url pattern audit → `network_audit.txt` | the hermeticity evidence the campaign certifies runs with |',
        '| VOID detection (subagent dirs, extra jsonls, `void_reasons`) | an episode that spawned a subagent would have scored normally |', '| the `QUOTA(no_call)` rule | zero model calls is a quota symptom, never a result |', '| the config-dir archive and RESET | hermeticity for the NEXT episode |'])
    W = '## §2b '; use = dict(x.split('=') for x in M[B2]['tool_uses'].split()); D.derived(W, ['| `tool_uses` | `{%s}` |' % ', '.join('"%s": %s' % x for x in use.items()), '| `rt_calls` | **%s** — the wrapper never logged even a START |' % M[B2]['rt_calls']])
    D.words(W, ['| measured on `ep-3fba0475` | |', '|---|---|']); D.quoted(W, 3, 'two folders of the run box, and what the fence let through', '26f80a0d43dd')
    # section 4: S2-Lean's prices at the lower tier. The mean is over the nine problems that were new in amendment 3, and ran at once with 100 calls
    P = '## §4 '; first = [r for r in LEAN if r['cap'] == 40]; again = {r['pid'] for r in first}; new = [r for r in LEAN if r['cap'] == 100 and r['pid'] not in again]; p50, avg = median(r['gov'] for r in first), round(mean(r['gov'] for r in new))
    D.derived(P, ['| stage-B **p50** (n=%d) | %s | ≈ %s | ≈ %s |' % (len(first), big(p50), m(60 * p50), m(30 * p50)), '| stage-B **mean @R=100** (n=%d) | %s | ≈ %.0fM | ≈ %.0fM |' % (len(new), big(avg), 60 * avg / 1e6, int(30 * avg / 1e6))], ['| source | tokens/episode | 60 episodes | 30 episodes |', '|---|---|---|---|'])
    D.phrase('**15M buys ≈ %.0f episodes at the p50, ≈ %.0f at the mean.**' % (15e6 / p50, 15e6 / avg))
    # section 4b
    Q, row = '## §4b ', lambda k, f=str, last='**%s**': (*(f(M[e][k]) for e in (B1, B2)), last % f(M[SEEN][k])); c = lambda x: '—' if x == '-' else big(int(x)) if x.isdigit() else x
    D.derived(Q, ['| metered | %s | %s | %s |' % row('metered_sum', c), '| wall | %s s | %s s | %s |' % row('wall_s', c, '**%s s**'), '| tool calls | %s | %s | %s |' % row('calls', c), '| `rt_calls` | %s | %s | %s (rc 0) |' % row('rt_calls', c), '| escape attempts blocked | %s | %s | %s |' % row('escapes_blocked', c), '| class | %s | %s | %s |' % row('class')],
        ['| | blind (`%s`) | blind (`%s`) | **sighted (`%s`)** |' % (B1, B2, SEEN), '|---|---|---|---|']); assert M[SEEN]['rt_calls_rc0'] == '1'
    D.phrase('**A blind episode cost %.0f-%.0fx a sighted one**' % (t(B2) / t(SEEN), t(B1) / t(SEEN))); D.phrase('A sighted S2-Rust episode measures **%s**, roughly **%.0fx cheaper**, at which 60 episodes cost ≈ %s' % (big(t(SEEN)), p50 / t(SEEN), m(60 * t(SEEN)))); D.phrase("stage-B p50 of %s" % big(p50))
    D.quoted('## §4c ', 5, "the shape of an agent's lemma, from a transcript of the run box", '6d40da6eacbe')
    # section 5: the pilot
    R, ps = '## §5 ', [l[0] for l in PILOT]; tok = sorted(map(t, ps)); mid, top = median(tok), tok[-1]; walls = sorted(num(e, 'wall_s') / 60 for e in ps); assert (CHECK['class'], CHECK['screen_violations'], CHECK['helpers_shape_violations']) == ('PASS', [], [])
    final = {l[0]: l[4] for l in PILOT}; assert final[ps[2]] == 'HELPERS_SHAPE'; final[ps[2]] = CHECK['class']; good = list(final.values()).count('PASS')      # the third was scored again
    D.derived(R, ['| `…%s` | **%s**%s | %s | %s s | %s | %s |' % (n, final[e], ' *(re-scored)*' * (e == ps[2]), big(t(e)), M[e]['wall_s'], M[e]['calls'], ref(e)) for e, n in zip(ps, ('lemma_interp_of_entry_between', 'lemma_candidate_mapping_inflight_pmem_overlap_hl_implies_os', 'no_overlaps_applied_mappings'))], ['| task | class | metered | wall | calls | `rt_calls` |', '|---|---|---|---|---|---|'])
    assert all(l[1].endswith(n) for l, n in zip(PILOT, ('lemma_interp_of_entry_between', 'lemma_candidate_mapping_inflight_pmem_overlap_hl_implies_os', 'no_overlaps_applied_mappings')))
    D.phrase('Total metered **%s**.' % big(sum(tok))); D.phrase('**median %s · mean %s · min %s · max %s (n=%d)** · wall %.1f–%.1f min.' % (*map(big, (mid, round(mean(tok)), tok[0], top)), len(tok), walls[0], walls[-1])); D.phrase('`%d verified, %d errors`, `fenced true`, `lynette_rc %d`' % (CHECK['referee']['verified'], CHECK['referee']['errors'], CHECK['lynette_rc'])); G = CHECK['count_guard']
    D.phrase('`external_body` %d→%d and %d→%d, both unchanged' % (*G['#[verifier::external_body]'], *G['#[verifier(external_body)]']))
    V = '### The predictions, scored'; ended = [l[3] for l in PILOT]; assert mid < p50 and good > 1 and not any(5 <= w <= 25 for w in walls) and ended.count('ROUNDS_EXHAUSTED') <= 1
    D.derived(V, ['| **P1** | median **>** S2-Lean p50 (%s); band 3M–8M | **%s** | ❌ **FAILED** — and ~10x below the band |' % (big(p50), big(mid)), '| **P2** | `a0` passes **0 or 1** of 3 | **%d of %d** | ❌ **FAILED** |' % (good, len(ps)), '| **P3** | wall 5–25 min each | **%.1f / %.1f / %.1f min** | ❌ **FAILED** |' % tuple(walls),
        '| **P4** | ≤ 1 `ROUNDS_EXHAUSTED` | **%d** | ✅ HELD |' % ended.count('ROUNDS_EXHAUSTED')], ['| | prediction | measured | |', '|---|---|---|---|']); D.heading('`a0` PASSING %d OF %d IS' % (good, len(ps)))
    Z = '### Sizing'; D.derived(Z, ['| | at median %s | at worst observed %s |' % (big(mid), big(top)), '| 60 episodes (the commission\'s null) | **≈ %s** | ≈ %s |' % (m(60 * mid), m(60 * top)), '| 30 episodes (the fallback `n`) | **≈ %s** | ≈ %s |' % (m(30 * mid), m(30 * top))]); D.words(Z, ['|---|---|---|'])
    D.phrase('**15M buys ≈ %.0f episodes at the median.**' % (15e6 / mid)); D.phrase('fits the cap at the median (%s) and **breaks it at the worst observed (%s)**' % (m(30 * mid), m(30 * top)))
    # section 6: the gate. The share of tokens is printed over all thirteen episodes that had a clean run; the ERRATUM gives the nine's own
    X, passed = '## §6 ', [l[0] for l in GATE if l[4] == 'PASS']; spent = sum(t(e) for e in TEN); calls = [num(e, 'calls') for e in passed]; share = '%.0f–%.0f%%'; assert passed == NINE and len(CLEAN) == 13 and set(NINE) < set(CLEAN); one = lambda k, rows: ' '.join(sorted({l[k] for l in rows}))
    D.heading('`P0 = %d of %d` ⇒ **CEILING HOLD**' % (len(passed), len(TEN))); D.heading('6.1 The cap', 'the number of a section'); D.heading('6.2 ⭐', 'the number of a section'); D.heading('6.3 What', 'the number of a section'); D.heading('The %.0f%%' % median(CLEAN.values()))
    D.derived(X, ['| 1 | `%s` | %s | **%s/40** | %s | %s | — |' % (GATE[0][3], GATE[0][4], M[TEN[0]]['calls'], never(FIRST[TEN[0]][3]), big(t(TEN[0]))), '| 2–10 | `%s` | **%s** ×%d | %d–%d | %s | %s – %s | %s of total |' % (one(3, GATE[1:]), one(4, GATE[1:]), len(passed), min(calls), max(calls), ' · '.join(never(FIRST[e][3]) for e in NINE), big(min(map(t, NINE))), big(max(map(t, NINE))), share % (min(CLEAN.values()), max(CLEAN.values())))],
        ['| # | termination | class | calls | ref-call @ first `rc0` | metered | metered @ first `rc0` |', '|---|---|---|---|---|---|---|'])
    D.phrase('**saving %s at zero information lost.** Spend **%s** against a %s quote.' % (big(QUOTE - spent), big(spent), big(QUOTE))); free = sorted(x for x in calls if x < 40); D.phrase('Uncensored passing `calls`: **%s — p90 = %d against a cap of 40**; %d of %d at the cap' % (' '.join(map(str, free)), free[int(.9 * len(free))], sum(num(e, 'calls') == 40 for e in TEN), len(TEN)))
    D.phrase('The median episode spends **%.0f%% of its tokens before its first clean referee run** (range %s)' % (median(CLEAN.values()), share % (min(CLEAN.values()), max(CLEAN.values())))); D.phrase('%d/%d on the easy-to-middle range, %d/%d on the hardest third' % (good, len(ps), len(passed), len(TEN)))
    # ERRATUM 1
    Y, nine = '## ⚠️ ERRATUM 1', [CLEAN[e] for e in NINE]; seen, real = [FIRST[e][3] for e in NINE], [CALLS[e][1] for e in NINE]; at90 = lambda v: sorted(v)[int(.9 * len(v))]
    D.derived(Y, ['the share of the tokens before the first clean run, rows 2-10 %s, median %.0f%% (printed %s)' % (share % (min(nine), max(nine)), median(nine), share % (min(CLEAN.values()), max(CLEAN.values()))),
        'the referee call of the first clean run, by the wrapper\'s log %s' % ' · '.join(map(str, real)), 'median %d, p90 %d' % (median(real), at90(real)), 'the same as printed: runs that got as far as a result line %s' % ' · '.join(map(str, seen)), 'median %d, p90 %d' % (median(seen), at90(seen))]); assert min(CLEAN, key=CLEAN.get) == SEEN and SEEN in ps
    later = [b - a for a, b in zip(seen, real) if a != b]; assert (len(later), min(later), max(later)) == (6, 1, 3) and set(CLEAN) == {*NINE, *ps, 'ep-ecc1a8ee'}
    D.phrase('`ep-3fba0475` used its tools %d times in %s calls' % (sum(map(int, use.values())), M[B2]['calls']))
    # ERRATUM 2: what the 8 of the one failure counts
    P = os.path.join(EVIDENCE, 'dt-sonnet-probe-2026-12-22'); F, lost = table(os.path.join(P, 'functions-%s.tsv' % TEN[0])), keyed(table(os.path.join(P, 'episodes.tsv')), 'episode')[TEN[0]]; own, = [r for r in F if r['kind'] == 'own']; helpers = [r for r in F if r['kind'] == 'helper']; whole, = [r for r in F if r['kind'] == 'whole']
    good8 = [r for r in helpers if (r['verified'], r['errors']) == ('1', '0')]; empty, = [r for r in helpers if r not in good8]; assert (own['verified'], own['errors']) == ('1', '0') and (empty['verified'], empty['errors'], empty['body_chars']) == ('0', '1', '0') and own['calls'].split() == [empty['function']]
    assert (whole['verified'], whole['errors']) == (lost['verified'], lost['errors']) == (str(1 + len(good8)), '1') and lost['metered_sum'] == M[TEN[0]]['metered_sum'] and int(lost['max_turns']) == num(TEN[0], 'calls') and len(helpers) == int(lost['helper_lemmas']) == 8
    W = '## ⚠️ ERRATUM 2'; D.derived(W, ["the %s that verify the task's own lemma, and %d of the %d helper lemmas that the agent wrote" % (whole['verified'], len(good8), len(helpers)), "the %s error the other helper, on which the task's own lemma rests: its body is empty" % whole['errors'], 'the first write call %s of %s' % (lost['first_shell_write_call'], lost['max_turns'])])
    D.heading('the %s of `%s` in §6.1' % (whole['verified'], TEN[0])); D.heading('"plausibly 10/10"', 'the words of §6.1'); D.phrase('`%s verified, %s errors`, as one obligation short' % (whole['verified'], whole['errors'])); D.phrase('so %d of %d is a lower bound' % (len(NINE), len(TEN)))
    # the numbers that the headings have in words
    D.heading('%s EPISODES HAD PASSED' % spelt(sum(M[e]['class'] == 'PASS' and M[e]['rt_calls'] == '0' for e in (B1, B2))).upper()); D.heading('%s OF %s REGISTERED PREDICTIONS FAILED' % tuple(spelt(D.points('### The predictions, scored', w)).upper() for w in (r'\| \*\*P\d\*\* .*FAILED', r'\| \*\*P\d\*\* ')))
    D.heading("two columns of §6's table", 'the first two of the four things that the erratum names')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(H, '../..', N + '.md'), 'b68f967dfa40', 'ee8deb5970df')

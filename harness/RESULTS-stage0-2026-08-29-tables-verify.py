"""Every line of the blocks and tables of RESULTS-stage0-2026-08-29.md (in the root of the repository), and the figures of its reading. The morning line is made
again: morning_line.py itself runs on evidence/stage0-2026-12-22/episodes.tsv, and what it prints has to stand there. The contamination block is made from the distances
in that table, by the rule of contamination.py. See systems-v3/result_blocks.py for what this sees and what it does not: not the distances (no patch is in this repository), and not
the two sentences on the time of the scoring.
usage, from any folder: python3 RESULTS-stage0-2026-08-29-tables-verify.py [RESULT.md] [--selftest]"""
import json, math, os, re, statistics, subprocess, sys, tempfile, time
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '..'); sys.path.insert(0, os.path.join(H, 'systems-v3'))
from result_blocks import Doc, keyed, main, spelt, table
import reason_notes
E = os.path.join(ROOT, 'evidence/stage0-2026-12-22'); big = '{:,}'.format; CUT = 0.80; ARMS = ('a0', 'a1'); NAME = {'a0': 'plain', 'a1': 'placebo'}; HAIKU = 920
R, T, S = table(os.path.join(E, 'episodes.tsv')), keyed(table(os.path.join(E, 'tasks.tsv')), 'instance_id'), table(os.path.join(E, 'strings.tsv'))
with open(os.path.join(ROOT, 'TASKLIST.json'), encoding='utf-8') as f:
    DRAW = [x if isinstance(x, str) else x['instance_id'] for x in json.load(f)['pilot']]
for r in R:
    for k, v in r.items():
        r[k] = int(v) if re.fullmatch(r'\d+', v) and 'sha256' not in k and k != 'freeze_commit' else {'true': True, 'false': False}.get(v, v)
    r['sim'], r['sim_all'] = (round(1 - r[d] / max(r[c], r['chars_gold']), 3) for d, c in (('distance', 'chars_agent'), ('distance_all', 'chars_agent_all')))
    r['high'], r['small'] = 1 - r['distance'] / max(r['chars_agent'], r['chars_gold']) >= CUT, r['gold_lines'] <= 4
    assert r['metered_sum_governing'] - r['metered_sum'] == r['title_call_tokens'] and r['wall_s'] == r['end_utc'] - r['start_utc'] and r['models'] == '%s=%d' % (r['model_requested'], r['calls']) and (r['termination'] == 'ROUNDS_EXHAUSTED') == (r['calls'] == r['max_turns']), r['episode']
one = lambda k: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (k, len(s))))({r[k] for r in R})
B = keyed(R, 'instance_id', 'arm'); IDS = list(T); K = len(IDS); short = lambda i: i.split('__')[1]; arm = lambda a: [r for r in R if r['arm'] == a]; total = lambda k, rows=R: sum(r[k] for r in rows)
assert IDS == DRAW[:K] == list(dict.fromkeys(r['instance_id'] for r in R)) and [t['draw_order'] for t in T.values()] == [str(k) for k in range(1, K + 1)] and all(B[i, 'a0'][k] == B[i, 'a1'][k] for i in IDS for k in ('chars_gold', 'gold_lines')) and len(R) == 2 * K == len(B) and [r['start_utc'] for r in R] == sorted(r['start_utc'] for r in R)
SOLVED = {a: [i for i in IDS if B[i, a]['resolved']] for a in ARMS}; FAILED = [i for i in IDS if i not in SOLVED['a0']]; CAPPED = {a: [i for i in IDS if B[i, a]['calls'] == one('max_turns')] for a in ARMS}; assert SOLVED['a0'] == SOLVED['a1']
SAME = [i for i in IDS if B[i, 'a0']['patch_sha256'] == B[i, 'a1']['patch_sha256']]; SMALL = [i for i in IDS if B[i, 'a0']['small']]; HIGH = {a: [i for i in SOLVED[a] if B[i, a]['high']] for a in ARMS}; LOW = [i for i in SOLVED['a0'] if i not in HIGH['a0']]
EXACT = [i for i in SOLVED['a0'] if B[i, 'a0']['same_lines']]; BIG = {a: [i for i in SOLVED[a] if i not in SMALL] for a in ARMS}; assert HIGH['a0'] == HIGH['a1'] and not any(B[i, a]['high'] for i in FAILED for a in ARMS)


def morning():
    """what morning_line.py prints for the 30 episodes. It prints a set's members in an order that changes from run to run: here the capped ones come first, as published"""
    with tempfile.TemporaryDirectory() as tmp:
        def put(name, x):
            os.makedirs(os.path.dirname(os.path.join(tmp, name)), exist_ok=True)
            with open(os.path.join(tmp, name), 'w', encoding='utf-8') as f:
                json.dump(x, f)
        for r in R:
            pairs = lambda k: {x.split('=')[0]: int(x.split('=')[1]) for x in r[k].split()}
            put('st/%s/manifest.json' % r['episode'], {**{k: r[k] for k in ('episode', 'instance_id', 'arm', 'start_utc', 'end_utc', 'termination', 'max_turns', 'wall_ceiling_s', 'token_ceiling', 'model_requested', 'effort', 'metered_sum', 'metered_sum_governing', 'wall_s', 'rt_unfinished', 'prompt_sha256_canonical')},
                'models': pairs('models'), 'service_tiers': pairs('service_tiers'), 'first_call_usage': {'input_tokens': r['first_call_tokens']}})
            put('st/%s/meter.json' % r['episode'], {'url_mentions': r['url_mentions'], 'escape_attempts_blocked': [0] * r['blocked_escapes'], 'tool_timeouts': r['tool_timeouts'], 'compactions': r['compactions']})
        put('st/controls.json', [{'instance_id': i, 'excluded': T[i]['excluded'] == 'true'} for i in IDS])
        for a in ARMS:
            put(a + '.json', {'resolved_ids': SOLVED[a]})
        out = subprocess.run([sys.executable, '-B', os.path.join(H, 'morning_line.py'), *(os.path.join(tmp, x) for x in ('st', 'a0.json', 'a1.json'))], capture_output=True, text=True, encoding='utf-8', check=True, env={**os.environ, 'PYTHONIOENCODING': 'utf-8'}).stdout
    return [re.sub(r"\{('DONE': \d+), ('ROUNDS_EXHAUSTED': \d+)\}", r'{\2, \1}', l) for l in out.split('\n') if l.strip()]


def proxy():
    """the lines of contamination.py, from the distances"""
    mark = lambda r: '✅' if r['resolved'] else '❌'
    yield 'CONTAMINATION PROXY — cut HIGH >= %.2f (stated before computing); primary = a0' % CUT
    yield 'task arm sim unrest exact str gold agnt tot small resolved/term'
    for i in sorted(IDS):
        for a in ARMS:
            r = B[i, a]; yield '%s %s %.3f %.3f %s %s %d %d %d %s %s/%s' % (i, a, r['sim'], r['sim_all'], r['same_lines'], 'HIGH' if r['high'] else 'LOW', r['gold_lines'], r['agent_lines'], r['agent_lines_all'], r['small'], mark(r), r['termination'])
    for a in ARMS:
        n, h, sims = len(SOLVED[a]), len(HIGH[a]), sorted(r['sim'] for r in arm(a)); assert 1 / 3 < h / n < 2 / 3
        yield '%s: resolved %d; HIGH among resolved %d (f_high=%.2f) => INDETERMINATE%s; exact-match %d; excluding small-fix tasks: %d/%d HIGH; sim distribution (all %d): min %.3f p50 %.3f max %.3f' % (
            a, n, h, h / n, ' [PRIMARY]' if a == 'a0' else '', sum(B[i, a]['same_lines'] for i in SOLVED[a]), sum(i in HIGH[a] for i in BIG[a]), len(BIG[a]), K, sims[0], sims[K // 2], sims[-1])


MORNING, PROXY = morning(), list(proxy())      # once: the self-test asks for them a thousand times


def check(path):
    D = Doc(path); names = lambda ids: ', '.join(map(short, ids)); n = len(SOLVED['a0']); D.heading('STAGE 0', 'the name of the stage')
    D.phrase('first k = %d tasks of `TASKLIST.json`' % K); D.phrase('Agent: Claude Code %s headless, `%s`, effort %s, `--max-turns %d`' % (one('client'), one('model_requested'), one('effort'), one('max_turns')))
    count = lambda k: sum(t[k] == 'true' for t in T.values()); D.phrase('pre-flight %d/%d, gold %d/%d, EXCLUDED = []' % (count('preflight_ok'), K, count('gold_resolved'), K)); assert not count('excluded') and {t[k] for t in T.values() for k in t if k in ('preflight_ok', 'gold_resolved', 'excluded') or k.startswith('forced_')} == {'true', 'false'}
    clock = lambda s: time.strftime('%H:%M:%SZ', time.gmtime(s)); D.phrase('Driver: %s → %s (%d min)' % (clock(R[0]['start_utc']), clock(R[-1]['end_utc'] + 1), round((R[-1]['end_utc'] - R[0]['start_utc']) / 60)))      # the driver's own end is in no tracked file: it is one second after the last episode's
    # the morning line, and the reading below it
    M = '## The morning line'; D.derived(M, MORNING); a0 = sorted(r['metered_sum_governing'] for r in arm('a0')); p90 = a0[math.ceil(.9 * K) - 1]; assert not {i for i in IDS if len({B[i, a]['resolved'] for a in ARMS}) > 1}
    D.phrase('Both arms resolved the same %d tasks and failed the same %d (`%s`, `%s`' % (n, len(FAILED), *FAILED)); D.phrase('metered tokens (⇒ `TOKEN_CAP_PER_TASK = ⌈2 × p90⌉ = %s`' % big(2 * p90)); D.phrase('consumes is **%s**' % big(p90))
    D.phrase('Cap-bound episodes a0 = %d, a1 = %d (difference %d, not CAP-CONFOUNDED)' % (len(CAPPED['a0']), len(CAPPED['a1']), len(CAPPED['a0']) - len(CAPPED['a1'])))
    # the episodes, in the order in which they ran
    D.derived('## Per-episode table', ['| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d (%d) | %s |' % (i, r['instance_id'], r['arm'], '2nd' if i % 2 == 0 else '1st', r['termination'], r['calls'], r['metered_sum_governing'], r['wall_s'], r['patch_bytes'], r['rt_calls'], r['rt_calls_rc0'],
        '✅' if r['resolved'] else '❌') for i, r in enumerate(R, 1)], ['| # | task | arm | order | termination | calls | metered (governing) | wall s | patch B | rt calls (rc0) | resolved |', '|---|---|---|---|---|---|---|---|---|---|---|'])
    assert all(R[j]['instance_id'] == R[j + 1]['instance_id'] and R[j]['arm'] == ARMS[j // 2 % 2] for j in range(0, 2 * K, 2)), 'the first arm does not alternate'
    # the observations
    fix = IDS[0]; assert fix in SAME; D.phrase('on `%s` both arms shipped the byte-identical %d-byte patch' % (fix, B[fix, 'a0']['patch_bytes'])); D.phrase('the same %d resolved, the same %d unresolved' % (n, len(FAILED)))
    D.phrase('a0 (plain) made %d `rt` calls across its %d episodes, a1 (house conventions, no tool-mandating step) %d' % (total('rt_calls', arm('a0')), K, total('rt_calls', arm('a1')))); gov = lambda rows=R: total('metered_sum_governing', rows)
    D.phrase('a0 %s tokens, a1 %s tokens, total %s' % (big(gov(arm('a0'))), big(gov(arm('a1'))), big(gov()))); cap = sorted(r['metered_sum_governing'] for r in R if r['calls'] == one('max_turns'))
    D.phrase('Median episode ≈ %.2fM; the %d capped episodes ≈ %.1f–%.1fM each' % (statistics.median(r['metered_sum_governing'] for r in R) / 1e6, len(cap), cap[0] / 1e6, cap[-1] / 1e6))
    more = sorted(B[i, 'a1']['first_call_tokens'] - B[i, 'a0']['first_call_tokens'] for i in IDS)[(K - 1) // 2]; D.phrase('the placebo costs a median %d tokens on call 1' % more); D.phrase('the placebo priced at %d tokens of prefix' % more); D.phrase('indistinguishable at k = %d' % K)
    assert [(r['instance_id'], r['arm']) for r in R if not r['patch_utf8']] == [(FAILED[1], 'a0')] and [total('blocked_escapes', arm(a)) for a in ARMS] == [1, 1] and not sum(total(k) for k in ('url_mentions', 'tool_timeouts', 'compactions', 'spawned', 'unblocked_escapes', 'rt_unfinished'))
    # the contamination check
    C = '## Contamination check'; D.heading('addendum 6', 'the name of the addendum'); D.derived(C, PROXY); h = len(HIGH['a0']); D.phrase('Reading by the pre-stated rule (a0, resolved %d): f_high = %d/%d = %.2f' % (n, h, n, h / n)); D.phrase('%d/%d HIGH. Exact-match to gold: %d (`django-15315`, `astropy-14539` — %d- and %d-line fixes)' % (
        sum(i in HIGH['a0'] for i in BIG['a0']), len(BIG['a0']), len(EXACT), *(B[i, 'a0']['gold_lines'] for i in EXACT))); assert names(EXACT) == 'django-15315, astropy-14539' and len(LOW) == 7
    D.phrase('a1 reads identically (%d/%d, %.2f)' % (h, n, h / n)); D.phrase('%d of %d pairs are byte-identical across arms (%s)' % (len(SAME), K, ', '.join(short(i).split('-')[-1] for i in sorted(SAME, key=lambda i: (['django', 'scikit', 'sympy'].index(short(i).split('-')[0]), i)))))
    D.phrase('is LOW-similarity to gold (%.3f)' % B['sympy__sympy-22914', 'a0']['sim']); D.phrase('The %d %% ceiling' % round(100 * n / K))
    # the panel
    J = '## Exploratory judge panel'; D.heading('%d tasks × %d blind' % (K, 3)); vote = lambda i: [T[i]['verdict_%d' % k] for k in (1, 2, 3)]; forced = lambda i: [T[i]['forced_%d' % k] for k in (1, 2, 3)]; yes = {i: vote(i).count('MEMORISATION-SIGNAL') for i in IDS}; assert {v for i in IDS for v in vote(i)} == {'MEMORISATION-SIGNAL', 'NO-SIGNAL'}
    D.derived(J, ['| %s | %s | %s |' % (i, '/'.join('SIGNAL' if v == 'MEMORISATION-SIGNAL' else 'no' for v in vote(i)), '/'.join('F' if x == 'true' else 'n' for x in forced(i))) for i in IDS], ['| task | verdicts | forced fix |', '|---|---|---|'])
    seen = [i for i in ('sympy__sympy-14248', 'sphinx-doc__sphinx-9602', 'astropy__astropy-14539', 'sympy__sympy-21612', 'sympy__sympy-17655')]; assert {i for i in IDS if yes[i] >= 2} == set(seen)
    D.phrase('≥ 2 judges on %d of %d: %s (%d/3, weakest)' % (len(seen), K, ', '.join('`%s`%s' % (short(i), '' if i == seen[-1] else ' (%d/3)' % yes[i]) for i in seen), yes[seen[-1]])); D.phrase('Unanimous no-signal on the other %d' % sum(yes[i] == 0 for i in IDS))
    num = keyed(S, 'string')['21537']; D.phrase('is in the transcript %s×, in the prompt %s×, in gold %d×' % (num['in_transcript_file'], num['in_prompt'], int(num['gold_added_lines']) + int(num['gold_other_lines'])))
    # ERRATUM 1
    Z = '## ⚠️ ERRATUM 1'; other, = [i for i in CAPPED['a1'] if i not in FAILED]; stop, = [i for i in FAILED if i not in CAPPED['a1']]; e = B[stop, 'a1']; titles = [r['title_call_tokens'] for r in R]; assert e['termination'] == 'DONE' and set(FAILED) < set(CAPPED['a0']) and other in CAPPED['a0']
    sim = lambda i: B[i, 'a0']['sim'] if B[i, 'a0']['sim'] == B[i, 'a1']['sim'] else sys.exit('two similarities: ' + i)
    D.derived(Z, ['at the cap of %d calls plain %s' % (one('max_turns'), names(CAPPED['a0'])), 'placebo ' + names(CAPPED['a1']), 'not resolved, in both arms ' + names(FAILED), '%s, placebo ended by itself at call %d' % (short(stop), e['calls']), 'tasks with a small fix %d %s' % (len(SMALL), names(SMALL)),
        'the same patch in both arms %d %s' % (len(SAME), ', '.join('%s %.3f' % (short(i), sim(i)) for i in SAME)), 'the title call, tokens %s to %s an episode, %s in the %d, %.2f%% of all' % (big(min(titles)), big(max(titles)), big(sum(titles)), len(R), 100 * sum(titles) / gov())])
    place = {'call:Edit': 'its own Edit', 'assistant:text': 'its own text'}; D.derived(Z, ['| `%s` | %s | call %s, %s | %s of %s |' % (s['string'], short(s['instance_id']), s['first_call'], place[s['first_place']], s['base_tree_files_with_it'], big(int(s['base_tree_files']))) for s in S], ['| what the agent wrote | task | first in the transcript | files of the project with it, at the base commit |', '|---|---|---|---|'])
    assert all((s['in_prompt'], s['in_issue'], s['gold_other_lines']) == ('0',) * 3 and int(s['control_files_with_def']) > 100 and s['episode'] == B[s['instance_id'], 'a0']['episode'] and (s['base_tree_files_with_it'], s['gold_added_lines']) in (('0', '1'), ('1', '0')) for s in S) and set(SMALL) < set(SOLVED['a0'])
    assert [s['in_final_patch'] for s in S if s['gold_added_lines'] == '1'] == ['0', '0', '1', '0'], 'both lines rewritten on the first task; the comment kept, and the call changed, on the second'
    D.phrase('Both arms hit it on `%s`, which neither resolved, and on `%s`, which both resolved. On `%s` only the plain arm hit it: the placebo arm said that it was done at call %d' % (short(FAILED[0]), short(other), short(stop), e['calls'])); D.phrase('So %d of %d is a lower bound' % (n, K))
    lows = [i for i in SAME if not B[i, 'a0']['high']]; assert len(lows) == 2 and len(SMALL) == 5 and max(titles) > min(titles) > HAIKU; D.phrase('`%s` (%.3f) as well as `%s`' % (short(lows[1]), sim(lows[1]), short(lows[0]))); D.phrase('and %d/%d is computed from five' % (sum(i in HIGH['a0'] for i in BIG['a0']), len(BIG['a0'])))
    D.phrase('The %d manifests name one commit, `%s`' % (len(R), one('freeze_commit'))); D.phrase("the cap rule's %s, INDETERMINATE" % big(p90))
    # the numbers that the headings have in words
    D.heading('%s sentences of the prose' % spelt(D.points('four sentences of the prose') - 1))
    reason_notes.stand(D, 'RESULTS-stage0-2026-08-29')      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(ROOT, 'RESULTS-stage0-2026-08-29.md'), '7b8bb3fe41eb', 'bc25d26c2e2d')

"""Every line of the blocks and tables of RESULT-DT-sonnet-probe-2026-09-02.md (in the root of the repository), and the figures of its verdict. The first block is
made again: ../s2rust-analysis/dt_quote.py runs on evidence/dt-sonnet-probe-2026-12-22/episodes.tsv, and what it prints has to stand there, line for line. The numbers
that are typed into that program (the ten Opus episodes, the shares of cache reads, the quota constant and its anchor) are compared with the tables first.
See ../systems-v3/result_blocks.py for what this sees and what it does not. Nor does it see tokens moved from one class to another of the 45 episodes behind the
quota constant (their older manifests have the sum alone), nor the characters written by an episode that the RESULT does not show. The two readings of the quota meter are in SCOUT-S2LEAN-STAGE0.md and nowhere else.
usage, from any folder: python3 RESULT-DT-sonnet-probe-2026-09-02-tables-verify.py [RESULT.md] [--selftest]"""
import contextlib, io, json, os, re, sys, tempfile
from unittest import mock
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, x) for x in ('../s2rust-analysis', '../s2lean', '../systems-v3')]
import dt_quote
from episode_manifests import episodes
from result_blocks import Doc, keyed, main, table
import reason_notes
N, ROOT = 'RESULT-DT-sonnet-probe-2026-09-02', os.path.join(H, '../..'); E = os.path.join(ROOT, 'evidence/dt-sonnet-probe-2026-12-22'); big = '{:,}'.format
CLASSES = {'cache_read': 'cache_read_input_tokens', 'cache_creation': 'cache_creation_input_tokens', 'output': 'output_tokens', 'input': 'input_tokens'}

# two tables, made from the same manifests on two occasions
M, R = keyed(table(os.path.join(ROOT, 'evidence/amend16-regime-boundary-2026-09-02/run-box-manifests-2026-12-22.tsv')), 'episode'), keyed(table(os.path.join(E, 'episodes.tsv')), 'episode')
assert {e for e in M if M[e]['kept'] == 'state'} == set(R)
for e in R:
    assert (R[e]['manifest_sha256'], R[e]['metered_sum']) == (M[e]['manifest_sha256'], M[e]['metered_sum']) and sum(int(R[e][k]) for k in CLASSES) == int(R[e]['metered_sum']), e
    r = R[e] = {**M[e], **R[e]}; guard = json.loads(r['count_guard']) if r['count_guard'] != '-' else {}
    assert re.fullmatch(re.escape(r['model']) + r'=\d+', r['served']) and (r['passed'] == 'true') == (r['class'] == 'PASS') and (r['void'] == 'true') == r['termination'].startswith('VOID') and all(a == b for a, b in guard.values()), e
    assert r['results_line'] == ('-' if r['verified'] == '-' else 'verification results:: %(verified)s verified, %(errors)s errors' % r) and (r['class'] != 'PASS' or (r['errors'], r['screen'], r['helpers_shape'], r['lynette_rc']) == ('0',) * 4), e
    assert (r['escape_unblocked'] != '0') == (r['void'] == 'true') and all(v == [0, 0] for k, v in guard.items() if 'external_body' not in k) and (guard or r['class'] != 'PASS'), e      # only an axiom of the task may count
    assert r['first_edit_call'] == r['first_shell_write_call'] == '-' or (r['proof_chars'], r['helpers_chars']) != ('0', '0') or r['void'] == 'true' and r['first_edit_call'] == '-', e
    assert (r['proof_chars'], r['helpers_chars']) == ('0', '0') or (r['first_edit_call'], r['first_shell_write_call']) != ('-', '-'), e
assert len({r['rlimit'] for r in R.values()}) == 1 and all(len({q['count_guard'] for q in R.values() if q['task_id'] == r['task_id'] and q['count_guard'] != '-'}) < 2 for r in R.values())
num = lambda e, k: int(R[e][k]); tok = lambda e: num(e, 'metered_sum'); share = lambda rows: 100 * sum(int(r['cache_read']) for r in rows) / sum(int(r[k]) for r in rows for k in CLASSES)
by_time = lambda es: sorted(es, key=lambda e: num(e, 'start_utc')); OPUS = [o[1] for o in dt_quote.OPUS_READ]
LONG, = [e for e in R if R[e]['max_turns'] == '120']; PROBE = by_time(e for e in R if R[e]['model'] == 'claude-sonnet-5' and R[e]['max_turns'] == '40' and R[e]['void'] == 'false')
SHORT, = [e for e in PROBE if R[e]['task_id'] == R[LONG]['task_id']]; PAIR = dict(zip(PROBE, OPUS))

# what is typed into dt_quote.py
assert [(i, e, R[e]['class'], num(e, 'calls'), tok(e)) for i, e in enumerate(OPUS, 1)] == dt_quote.OPUS_READ and {R[e]['model'] for e in OPUS} == {'claude-opus-5'}
assert len(PROBE) == 3 and all(R[e]['task_id'] == R[o]['task_id'] for e, o in PAIR.items())
TOTAL = sum(map(tok, OPUS)); EACH = TOTAL / len(OPUS); Q = table(os.path.join(E, 'quota-constant-episodes.tsv')); side = lambda s: [r for r in Q if r['side'] == s]
OLD = {m['ep']: m for m in episodes('f3-read-2026-08-29/ep-*/manifest.json', 'opus-reach-read-2026-08-31/07-all-60-manifests.json')}      # the same episodes' manifests, tracked before
for r in Q:
    m = OLD[r['episode']]; assert (m['raw']['instance_id'], m['arm'], m['tok'], m['gov'], m['calls'], m['stage'], m['cap'], m['regime'][3]) == (r['instance_id'], r['arm'], int(r['metered_sum']), int(r['metered_sum_governing']), int(r['calls']),
        *{'sonnet': ('B', 40, 'claude-sonnet-5'), 'opus': ('A', 100, 'claude-opus-5')}[r['side']]) and sum(int(r[k]) for k in CLASSES) == m['tok'], r['episode']
with open(os.path.join(ROOT, 'SCOUT-S2LEAN-STAGE0.md'), encoding='utf-8') as f:
    METER = [(int(t.replace(',', '')), int(p)) for t, p in re.findall(r'(?m)^\| \**(?:Sonnet|Opus),[^|]*\| ([\d,]+) \| \**\+(\d+)\** \|', f.read())]
assert [t for t, _ in METER] == [sum(int(r['metered_sum_governing']) for r in side(s)) for s in ('sonnet', 'opus')], 'the readings are not of these episodes'
constant = lambda sonnet, opus: opus / METER[1][0] / (sonnet / METER[0][0]); S, O = (p for _, p in METER); QPT = dt_quote.QPT_OPUS_OVER_SONNET
assert QPT == round(constant(S, O), 2) and dt_quote.WEEKLY_PT_PER_SONNET_TOK == 1 / round(METER[0][0], -4)


def quote():
    """what dt_quote.py prints for the three episodes"""
    fields = lambda e: {'episode': e, 'start_utc': num(e, 'start_utc'), 'model_requested': R[e]['model'], 'check_class': R[e]['class'], 'calls': num(e, 'calls'), 'metered_sum': tok(e), 'termination': R[e]['termination'], 'metered_classes': {v: num(e, k) for k, v in CLASSES.items()}}
    with tempfile.TemporaryDirectory() as tmp:
        a, b = os.path.join(tmp, 'manifests'), os.path.join(tmp, 'served')
        with open(a, 'w', encoding='utf-8') as f:
            f.write(''.join('##### %s\n%s\n' % (e, json.dumps(fields(e))) for e in PROBE))
        with open(b, 'w', encoding='utf-8') as f:
            f.write(''.join('%s %s\n' % (e, R[e]['served']) for e in PROBE))
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['dt_quote.py', '--probe-manifests', a, '--served', b]), contextlib.redirect_stdout(out):
            assert dt_quote.main() == 0
    out = [l for l in out.getvalue().split('\n') if l.strip()]
    for typed in ('(%s / %d)' % (big(TOTAL), len(OPUS)), 'S2-Rust/Opus %.2f%%' % share([R[e] for e in OPUS]), 'S2-Lean/Sonnet %.1f%%' % share(side('sonnet')), '(%.2fM Sonnet tok = 1 pt)' % (METER[0][0] / 1e6)):
        assert sum(typed in l for l in out) == 1, 'dt_quote.py prints another number than the tables have: %s' % typed
    return out


def check(path):
    D = Doc(path); line = lambda e: R[e]['results_line']; ref = lambda e: '%s verified, %s errors' % (R[e]['verified'], R[e]['errors']); shown = [e for w in ('ep-c2', 'ep-f1', 'ep-6d') for e in PROBE if e.startswith(w)]
    A = 'ROW DT: THE SONNET QUOTE'; D.heading('%d-ID PAIRED PROBE' % len(PROBE)); D.derived(A, ['probe episodes: ' + ' '.join(shown), '--- served ---', *('%s %s' % (e, R[e]['served']) for e in shown), *quote()])
    # the state at the cut
    B = '## THE STATE EACH EPISODE'; row = lambda who, e: '%s %s calls=%s rt_calls=%s rt_rc0=%s %s %s' % (who, e, *(R[e][k] for k in ('calls', 'rt_calls', 'rt_calls_rc0', 'class')), line(e))
    for i, (e, o) in enumerate(PAIR.items(), 1):
        D.derived(B, ['rank task-%d (opus %s)' % (i, 'PASSED in %s calls' % R[o]['calls'] if R[o]['class'] == 'PASS' else 'FAILED here too'), row('opus', o), row('sonnet', e)])
    capped = sum(R[e]['calls'] == '40' for e in PROBE); D.phrase('G2 fires at %d of %d' % (capped, len(PROBE))); D.phrase('G2 fired at %d of %d' % (capped, len(PROBE)))
    # the episode with 120 calls
    C = '## AMENDMENT — THE 120-TURN'; D.heading('THE %s-TURN DISCRIMINATOR' % R[LONG]['max_turns']); first = PAIR[SHORT]; L = R[LONG]
    D.derived(C, ['%s@%s %s %s %s calls=%s cap=%s rt=%s/%s wall=%s metered=%s %s' % (who, R[e]['max_turns'], e, *(R[e][k] for k in ('termination', 'class', 'calls', 'max_turns', 'rt_calls', 'rt_calls_rc0', 'wall_s')), big(tok(e)), line(e))
                  for who, e in (('opus ', first), ('sonnet', SHORT), ('sonnet', LONG))])
    none = lambda k: {'0': []}[L[k]]; yes = {'true': True, 'false': False}; gates = [('check_screen_violations', none('screen')), ('check_helpers_shape_violations', none('helpers_shape')), ('check_lynette_rc', int(L['lynette_rc'])), ('check_count_guard', json.loads(L['count_guard'])),
        ('check_rlimit', int(L['rlimit'])), ('check_passed', yes[L['passed']]), ('void', yes[L['void']]), ('escape_unblocked', none('escape_unblocked')), ('model_requested', L['model'])]
    D.derived(C, ['%s %s' % (k, json.dumps(v)[:110]) for k, v in gates], 'integrity of the 120-turn PASS, at the artifact:'); G = json.loads(L['count_guard'])
    D.phrase('count guard unchanged (`external_body` %d → %d, `admit()`/`assume(` %d → %d)' % (*G['#[verifier::external_body]'], *G['admit()'])); assert G['admit()'] == G['assume('] and (SHORT, first, L['task_id']) == (PROBE[1], OPUS[1], R[first]['task_id'])
    D.phrase('no escape, `%s`' % ref(LONG)); D.phrase('It took **%s calls** — beyond the %s cap, comfortably inside %s' % (L['calls'], R[SHORT]['max_turns'], L['max_turns'])); D.phrase('**%s** tokens against the 30M bound' % big(tok(LONG)))
    D.phrase("Opus's `%s` **is**" % ref(PAIR[PROBE[0]])); D.phrase('from `%s` at %s/%s, that' % (ref(SHORT), R[SHORT]['calls'], R[SHORT]['max_turns'])); D.phrase('verified proof by turn %s.' % L['calls']); assert len({ref(e) for e in PROBE}) == 1
    # the read at 120. The ratio was printed as 3.74, which is the quotient by a rounded 2.24 million; the ERRATUM has the exact one
    F = '### What the numbers now say'; D.heading('a read at %s' % L['max_turns']); many = dt_quote.N_EPISODES * tok(LONG); ratio = tok(LONG) / EACH; quota = ratio / QPT; assert quota < dt_quote.G1_MULT and many * dt_quote.WEEKLY_PT_PER_SONNET_TOK < dt_quote.WEEKLY_CEILING_PTS
    rounded, weekly = tok(LONG) / round(EACH, -4), many * dt_quote.WEEKLY_PT_PER_SONNET_TOK
    D.derived(F, ['| Sonnet@%s, one PASS | **%s** tokens, %s calls, %s s | n = **1** |' % (L['max_turns'], big(tok(LONG)), L['calls'], L['wall_s']), "| vs Opus per-episode (%s / %d) | **%.2f×** tokens ⇒ **%.2f×** the per-episode QUOTA | still **inside** G1's %.1f× |" % (big(TOTAL), len(OPUS), rounded, quota, dt_quote.G1_MULT),
        '| %d episodes at that rate | ≈ **%.0fM** tokens ≈ **%.1f of the %.0f weekly points** | under the hard ceiling |' % (dt_quote.N_EPISODES, many / 1e6, weekly, dt_quote.WEEKLY_CEILING_PTS)], ['| | measured | |', '|---|---|---|'])
    D.phrase('AND %.0fM IS A LOWER BOUND' % (many / 1e6)); D.phrase('**PASSED at %s of %s calls**, on the task **Opus found easiest of the three** (%s calls)' % (L['calls'], L['max_turns'], R[first]['calls'])); assert min(PAIR.values(), key=tok) == min(PAIR.values(), key=lambda o: num(o, 'calls')) == first
    # ERRATUM 1
    Z = '## ⚠️ ERRATUM 1'; empty = [e for e in R if (R[e]['proof_chars'], R[e]['helpers_chars']) == ('0', '0')]; read = [e for e in R if e not in empty and R[e]['verified'] != '-']; seen = sorted(num(e, 'verified') for e in read); own = [e for e in R if R[e]['class'] == 'PASS' and R[e]['task_id'].startswith('AC__')]; assert all(num(e, 'verified') == num(e, 'helper_lemmas') + 1 for e in own) and {first, LONG} < set(own)
    wrote = lambda who, e: '%s@%s %s %s %s %s' % (who, R[e]['max_turns'], e, big(num(e, 'proof_chars')), big(num(e, 'helpers_chars')), ref(e)); assert {ref(e) for e in empty} == {ref(SHORT)} and set(PROBE) < set(empty) and 'claude-opus-5' in {R[e]['model'] for e in empty}
    span = [constant(S + a, O - a) for a in (1, -1)]; paired = sum(map(tok, PROBE)) / sum(map(tok, PAIR.values())); at = lambda r: '%.2fx to %.2fx' % (r / span[1], r / span[0]); assert all(R[e]['first_edit_call'] == R[e]['first_shell_write_call'] == '-' for e in PROBE) and L['first_shell_write_call'] == '-' and num(LONG, 'first_edit_call') > 40
    D.derived(Z, [*(wrote('sonnet', e) for e in PROBE), wrote('opus ', PAIR[PROBE[0]]), wrote('sonnet', LONG) + ' first written at call %s of %s' % (L['first_edit_call'], L['calls']), 'the %d episodes of the folder: %d wrote nothing, and each of them says %s' % (len(R), len(empty), ref(SHORT)),
        '%d wrote and have a line of the referee: %d to %d verified' % (len(read), seen[0], seen[-1]), "verified = the helper lemmas that the agent wrote + 1 in each of the %d passes on the tasks named AC" % len(own), "tokens against Opus's, an episode %s / %s = %.2fx (printed %.2fx)" % (big(tok(LONG)), big(round(EACH)), ratio, rounded), 'the constant %.2f, each of its two readings a point either way %.2f to %.2f' % (QPT, *span),
        'the quota at a cap of 40, printed %.2fx %s' % (paired / QPT, at(paired)), 'the quota at a cap of %s, printed %.2fx %s' % (L['max_turns'], quota, at(ratio)), 'cache reads in the tokens that the constant was read from sonnet %.2f%%, opus %.2f%%' % (share(side('sonnet')), share(side('opus')))],
        'at the cut, or at the end characters written: proof, helpers the referee'); assert paired / span[0] < dt_quote.G1_MULT < ratio / span[0]
    D.phrase('is an incomplete proof, and reports %s.' % R[PAIR[PROBE[0]]]['verified']); D.phrase('Two complete proofs of one task say %s and %s, with %s and %s helpers' % (R[first]['verified'], L['verified'], R[first]['helper_lemmas'], L['helper_lemmas'])); D.phrase('for the first time at call %s, so at call %s it' % (L['first_edit_call'], R[SHORT]['max_turns']))
    D.phrase('**%.2f× is %.2f×.**' % (rounded, ratio)); D.phrase('a rounded %.2f million gives' % (EACH / 1e6)); D.phrase('(%d points for Sonnet, %d for Opus' % (S, O))
    # ERRATUM 2: the one unfinished proof with a line above zero, function by function
    Y = '## ⚠️ ERRATUM 2'; e = PAIR[PROBE[0]]; T = table(os.path.join(E, 'functions-%s.tsv' % e)); of = lambda k: [f for f in T if f['kind'] == k]; add = lambda fs: '%d verified, %d errors' % tuple(sum(int(f[k]) for f in fs) for k in ('verified', 'errors'))
    (mine,), (whole,), helpers = of('own'), of('whole'), of('helper'); (bad,), good = ([f for f in helpers if (f['errors'] != '0') == x] for x in (True, False)); line_of = [q for q in R if R[q]['task_id'].startswith('AC__') and R[q]['verified'] != '-']
    assert [q for q in read if R[q]['errors'] != '0'] == [e] and R[e]['task_id'].endswith('__' + mine['function']) and len(helpers) == num(e, 'helper_lemmas') and add([whole]) == ref(e) == add([mine, *helpers]) and bad['function'] in mine['calls'].split() and all(int(f['body_chars']) for f in (mine, *good))
    assert all(num(q, 'verified') + num(q, 'errors') == num(q, 'helper_lemmas') + 1 for q in line_of) and set(own) < set(line_of); D.heading('what the %s of `%s` counted' % (R[e]['verified'], e))
    D.derived(Y, ["the task's own lemma " + add([mine]), "the helper with the inductive step %s its body has %s characters; the task's own lemma calls it" % (add([bad]), bad['body_chars']), 'the %d other helpers %s' % (len(good), add(good)), 'the whole file ' + add([whole]),
        'verified + errors = the helper lemmas + 1 in each of the %d episodes on the tasks named AC that have a line of the referee' % len(line_of)], "the verifier on that episode's file, each function by itself")
    D.phrase('`%s` wrote %d helpers and reads %s, so' % (e, len(helpers), R[e]['verified'])); D.phrase('a helper, `%s`, whose body is empty' % bad['function'])
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(ROOT, N + '.md'), '670647102a52', 'ad0f65920ad5')

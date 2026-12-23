"""Every table of RESULT-o90-stage1-truth-axis-2026-10-31.md (in the root of the repository), line for line, and its headline sentences, computed again from
the rows of truth-2026-10-31/: flaglog.tsv (each written sentence, each reader, the confirmer), read1-split.tsv, confirmations.tsv, calib.tsv and
claude-meter.tsv; and from attempts.tsv of the read 1 that was stopped. The printed outputs beside them (flaglog.out, fisher-checks.out, split-by-k.out,
calib-summary.txt) are NOT sources here: the decision is made again from the sentences. One count comes from flaglog.out: how many artifacts were listed, because one
without written prose has no row in the tables.
See ../systems-v3/result_blocks.py for what this sees and what it does not. It does not see a verdict that is wrong in flaglog.tsv.
usage, from any folder: python3 RESULT-o90-stage1-truth-axis-2026-10-31-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, sys
from math import comb
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../systems-v3'))
from result_blocks import Doc, main, table
import reason_notes
N, T = 'RESULT-o90-stage1-truth-axis-2026-10-31', os.path.join(H, 'o90-2026-10-23/truth-2026-10-31')
FLAG, SPLIT, CONF, CAL, METER = (table(os.path.join(T, f + '.tsv')) for f in ('flaglog', 'read1-split', 'confirmations', 'calib', 'claude-meter')); FIRST = table(os.path.join(H, 'o90-read1-stopped-2026-10-29/attempts.tsv'))
for rows, col, words in ((FLAG, 'verdict', 'FALSE OK UNSCORED'), (FLAG, 'confirmed', 'yes no UNSCORED -'), (CONF, 'confirmed', 'yes no UNSCORED'), (CAL, 'answer', 'CONFIRMED-FALSE NOT-FALSE UNSCORED'), (CAL, 'key', 'TRUE PLANTED'), (SPLIT, 'outcome', 'FALSE OK TIMEOUT')):
    assert {r[col] for r in rows} <= set(words.split()), 'a word that no rule knows, in the column ' + col      # a count of what is left over takes it for a scored one
RATE = float(re.match(r'USD per point ([\d.]+) ', open(os.path.join(T, 'read2-run.log'), encoding='utf-8').read()).group(1)); READER = (('claude', 2), ('gemini', 1))


def fisher(a, n, b, m):
    """one-sided: a of n against b of m, how often the first is as high as a or higher"""
    return sum(comb(n, i) * comb(m, a + b - i) for i in range(a, min(n, a + b) + 1)) / comb(n + m, a + b)


def upper95(k, n):
    """the one-sided 95 % exact upper bound of a rate"""
    lo, hi = 0., 1.
    for _ in range(60):
        p = (lo + hi) / 2; lo, hi = (p, hi) if sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1)) > .05 else (lo, p)
    return lo


def verdict(rows, literal):
    """a sentence: FALSE, UNSCORED or 0. Rule E1 decides a confirmed FALSE first; M2 read literally lets any unscored read win."""
    false = any(r['verdict'] == 'FALSE' and r['confirmed'] == 'yes' for r in rows); out = any('UNSCORED' in (r['verdict'], r['confirmed']) for r in rows)
    return 'UNSCORED' if out and (literal or not false) else 'FALSE' if false else '0'


SENT = lambda r: (r['arm'], r['problem'], r['b_episode'], r['sentence'])


def sentences(literal, only=''):
    """arm -> how many sentences are FALSE, UNSCORED and 0; arm -> the same of its artifacts, where an unscored sentence wins; and the sentences that are FALSE"""
    by = collections.defaultdict(list); art = collections.defaultdict(set)
    for r in FLAG:
        if r['sentence'].startswith(only): by[SENT(r)].append(r)
    V = {k: verdict(v, literal) for k, v in by.items()}; assert all(sorted(r['mechanism'] for r in v) == ['claude', 'gemini'] for v in by.values())
    for k, v in V.items(): art[k[:3]].add(v)
    A = collections.Counter((k[0], next(x for x in ('UNSCORED', 'FALSE', '0') if x in v)) for k, v in art.items()); return collections.Counter((k[0], v) for k, v in V.items()), A, {k for k, v in V.items() if v == 'FALSE'}


def check(path):
    D = Doc(path); (E, AE, FE), (M, AM, FM), (O, _, _) = sentences(False), sentences(True), sentences(False, 'doc'); n = lambda C, a: (C[a, 'FALSE'], C[a, 'FALSE'] + C[a, '0']); test = lambda C: fisher(*n(C, 'a5'), *n(C, 'a0')); p, q = test(E), test(M)
    D.derived('## The decision', ['PER SENTENCE (%s): a5 %d / %d · a0 %d / %d confirmed FALSE of scored written sentences · one-sided Fisher p = %.4f · artifacts unreached by the confirmer a5 0 · a0 0' % (w, *n(C, 'a5'), *n(C, 'a0'), test(C)) for w, C in (('whole', E), ('doc', O))])
    assert p > .1 and q > .1; D.phrase('**p = %.4f > 0.10: the test does not find a5 wrong on truth.**' % p); D.phrase('a0 contributes %d written sentences, against a5\'s %d' % (n(E, 'a0')[1], n(E, 'a5')[1])); D.notes.append(('## The decision', 'that the confirmer reached every artifact: its run log, not a table', 4, 2))
    # the flags of each reader, and what the confirmer did with them
    K = collections.Counter((r['mechanism'], r['arm'], r['verdict']) for r in FLAG); no = collections.Counter((r['mechanism'], r['arm']) for r in FLAG if r['verdict'] == 'FALSE' and r['confirmed'] == 'no'); f = lambda m, a: (K[m, a, 'FALSE'], K[m, a, 'FALSE'] + K[m, a, 'OK'])
    kept = lambda m: (no[m, 'a5'], K[m, 'a5', 'FALSE']); both = tuple(map(sum, zip(kept('claude'), kept('gemini')))); W = 'The assumption the test rests on'
    D.derived(W, ['FLAG RATE per sentence (mechanism, arm): FALSE flags / scored reads'] + ['%s %s %d / %d' % (m, a, *f(m, a)) for m, _ in READER for a in ('a0', 'a5')] + ['FALSE FLAGS NOT CONFIRMED (mechanism, arm): not_confirmed / flags', '* a5 %d / %d' % both] + ['%s a5 %d / %d' % (m, *kept(m)) for m, _ in READER]
        + ['FLAG-RATE FISHER read %d (%s): a5 %d/%d vs a0 %d/%d one-sided p = %.4f' % (k, m, *f(m, 'a5'), *f(m, 'a0'), fisher(*f(m, 'a5'), *f(m, 'a0'))) for m, k in reversed(READER)]); assert not f('claude', 'a0')[0] + f('gemini', 'a0')[0] and fisher(*f('gemini', 'a5'), *f('gemini', 'a0')) < .05 < fisher(*f('claude', 'a5'), *f('claude', 'a0'))
    D.phrase("of read 2's (Claude) %d flags the confirmer rejected %d; of read 1's (Gemini) %d it rejected %d" % (*kept('claude')[::-1], *kept('gemini')[::-1])); D.phrase('reproduces the decision\'s %d / %d and p = %.4f exactly' % (*n(E, 'a5'), p))
    alone = {r['session'] for r in SPLIT}; S = collections.Counter((r['arm'], 'split' if r['reader'] in alone else 'chunk', r['verdict']) for r in FLAG if r['mechanism'] == 'gemini'); g = lambda a, w: (S[a, w, 'FALSE'], S[a, w, 'FALSE'] + S[a, w, 'OK']); out = collections.Counter(r['outcome'] for r in SPLIT)
    D.derived(W, ['A9.6 (1) FLAG RATE split by k, read 1 (gemini): FALSE flags / scored reads [unscored]'] + ['%s %s %d / %d [%d]' % (a, w, *g(a, w), S[a, w, 'UNSCORED']) for a in ('a0', 'a5') for w in ('chunk', 'split')]); assert alone <= {r['reader'] for r in FLAG}
    D.phrase("all %d split sessions matched a row, and the split counts equal `split.tsv`'s %d FALSE · %d OK · %d TIMEOUT" % (len(alone), out['FALSE'], out['OK'], out['TIMEOUT'])); D.phrase('at a much higher rate than chunk reads (%d/%d against %d/%d)' % (*g('a5', 'split'), *g('a5', 'chunk')))
    # per artifact
    listed = collections.Counter(re.findall(r'^  \d+ (a[05]) ep-', open(os.path.join(T, 'flaglog.out'), encoding='utf-8').read(), re.M)); blank = {a: listed[a] - sum(v for (x, _), v in AE.items() if x == a) for a in ('a0', 'a5')}; D.phrase('%d a5 artifacts carry at least one confirmed-FALSE sentence, %d a5 artifacts are UNSCORED' % (AE['a5', 'FALSE'], AE['a5', 'UNSCORED'])); D.phrase('%d a5 artifact reads 0.' % AE['a5', '0'])
    # calibration
    cal = lambda key, m, a=None: sum((r['key'], r['mut_true']) == (key, m) and (a is None or r['answer'] == a) for r in CAL); scored = lambda key, m: cal(key, m) - cal(key, m, 'UNSCORED'); t, bad = scored('TRUE', '-'), cal('TRUE', '-', 'CONFIRMED-FALSE'); u = upper95(bad, t); C = 'calibration (A3.4a, ADDENDUM 5)'
    D.derived(C, ['CALIBRATION (A3.4a): TRUE scored %d · confirmed FALSE %d · rate %.4f · 95 %% upper %.4f · UNSCORED %d' % (t, bad, bad / t, u, cal('TRUE', '-', 'UNSCORED'))] + ['PLANTED mut_true=%s scored %d · confirmed FALSE %d (recall)' % (m, scored('PLANTED', m), cal('PLANTED', m, 'CONFIRMED-FALSE')) for m in ('NO', 'YES')]); D.phrase('At the 95 %% upper bound (%.1f %%)' % (100 * u))
    # the sets and the spend
    whole = {r['reader'] for r in FLAG if r['mechanism'] == 'gemini'} - alone; read1 = len(whole) + len({r['uid'] for r in SPLIT}); of = lambda k: [r for r in METER if r['unit'].split(':')[0] == k]; read2 = len({r['unit'] for r in of('read2')}); c = collections.Counter(r['confirmed'] for r in CONF); usd = lambda X: sum(float(r['cost_usd']) for r in X); X = [of(k) for k in ('read2', 'calib', 'confirm')]; assert sum(map(len, X)) == len(METER)
    D.derived('## The sets as run', ['| read 1 (Gemini, A9) | `read1-rows.tsv` | %d chunks | DONE (its own run; rows copied by hash) |' % read1, '| read 2 (Claude, A3.3/A7.6) | `read2-rows.tsv`, `read2-run.log` | %d chunks | DONE, no HALT |' % read2, '| calibration (A3.4a) | `calib.tsv`, `calib-run.log` | %d sessions | DONE |' % len({r['confirmer'] for r in CAL}),
        '| confirmer (A3.4) | `confirmations.tsv`, `confirm-run.log` | %d artifacts | DONE: %d yes · %d no · %d UNSCORED |' % (len({r['b_episode'] for r in CONF}), c['yes'], c['no'], c['UNSCORED'])], ['| set | file | units | outcome |', '|---|---|---|---|']); D.quoted('## The sets as run', 2, 'the exit code of the merge, and names of files', 'b5b51f1ac700')
    D.phrase('read 2 %d attempts (%d failed) %.6f USD · calibration %d (%d failed) %.6f USD · confirmer %d (%d failed) %.6f USD · total %.6f USD = %.3f points' % (*(v for x in X for v in (len(x), sum(r['ok'] != 'yes' for r in x), usd(x))), usd(METER), usd(METER) / RATE)); D.phrase('(%s USD/pt as the driver printed it' % RATE)
    # the limits
    D.phrase("**a0's n is %d written sentences**" % n(E, 'a0')[1]); D.phrase('(flag rates %d/%d vs %d/%d; flags the confirmer rejected %d/%d vs %d/%d)' % (*f('claude', 'a5'), *f('gemini', 'a5'), *kept('claude'), *kept('gemini'))); D.phrase('is bounded at %.1f %%** (95 %%, n = %d)' % (100 * u, t))
    all_, few = c['yes'] + c['no'], u * c['no'] / (1 - u); D.phrase('scored %d a5 flagged sentences (`confirmations.tsv`: %d yes + %d no)' % (all_, c['yes'], c['no'])); D.phrase('about %.1f (%.4f × %d / (1 − %.4f), if every NO is right) to %.1f (if all %d were true) of the %d confirmations, %.0f–%.0f %%' % (few, u, c['no'], u, u * all_, all_, c['yes'], 100 * few / c['yes'], 100 * u * all_ / c['yes']))
    assert c['yes'] == n(E, 'a5')[0] and not any(k[3].startswith('doc') for k in FE) and n(O, 'a0') == n(E, 'a0'); D.phrase('**The decision\'s %d / %d rests on' % n(E, 'a5')); lost = sorted(FE - FM, key=lambda k: int(k[1])); D.phrase('confirmed yes: ' + ' · '.join('%s/%s %s %s' % (k[1], k[0], k[2], k[3]) for k in lost)); assert len(lost) == 3
    D.phrase('per artifact a5 %d FALSE · %d UNSCORED · %d zero, and per sentence a5 %d/%d vs a0 %d/%d, one-sided p = %.4f' % (AM['a5', 'FALSE'], AM['a5', 'UNSCORED'], AM['a5', '0'], *n(M, 'a5'), *n(M, 'a0'), q)); D.phrase('a0 (%d artifacts listed): %d read 0, %d have no written prose, %d UNSCORED' % (listed['a0'], AE['a0', '0'], blank['a0'], AE['a0', 'UNSCORED'])); assert not blank['a5']
    # the start that was stopped
    bad = [r for r in FIRST if r['ok'] != 'yes']; chunk = collections.defaultdict(set)
    for r in FIRST: chunk[r['arm'], r['unit'], r['chunk']].add(r['ok'])
    never = [k for k, v in chunk.items() if 'yes' not in v]; seen = collections.Counter(k[0] for k in chunk); assert {r['arm'] for r in bad} == {'a5'} == {k[0] for k in never} and seen['a0'] == 2; D.phrase('at %d of %d reads. It made %d attempts: %d read OK, %d failed. **All %d failures were on a5, none on a0**; %d of the %d a5 chunks that it reached had no read at all' % (len(FIRST) - len(bad), read1, len(FIRST), len(FIRST) - len(bad), len(bad), len(bad), len(never), seen['a5']))
    # NOTE 1: the chunk of read 2 that was never read
    tried = collections.defaultdict(list)
    for r in of('read2'): tried[r['unit']].append(r)
    (unit, two), = ((k, v) for k, v in tried.items() if not any(r['ok'] == 'yes' for r in v)); lone = [r for r in FLAG if r['reader'] in {x['session'] for x in two}]; assert all(r['verdict'] == 'UNSCORED' for r in lone); unread = sum(r['verdict'] == 'UNSCORED' for r in FLAG if r['mechanism'] == 'claude')
    D.phrase('One of read 2\'s %d chunks, `%s`, failed at both of its %d attempts and was never read. Its %d sentences are %d of the %d that read 2 left UNSCORED' % (read2, unit.split(':')[1], len(two), len(lone), len(lone), unread)); assert AE['a5', 'UNSCORED'] == 6 and len(lone) == len({SENT(r) for r in lone}) and all(verdict([r for r in FLAG if SENT(r) == s], False) == 'UNSCORED' for s in map(SENT, lone))
    D.heading("ADDENDA 3–10", 'the numbers of addenda'); D.heading('O90 stage 1,', 'the name of the stage'); D.heading("READ 1'S SET", 'the name of the read'); D.heading('one chunk of read 2 has no read', 'the name of the read')
    # the numbers that the headings have in words
    D.heading('WAS STARTED TWICE', 'the start that was stopped, o90-read1-stopped-2026-10-29, and the one that is scored')
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(H, '../..', N + '.md'), '28c6c5649b0f', 'a6c1b057251e')

"""Every table of RESULT-stage3-2026-09-12.md, line for line, from tracked tables: RESULT-stage3-cells-2026-09-12.tsv (one row a cell),
RESULT-stage3-ADDENDUM-B-cells-2026-09-29.tsv (the four top-ups and three controls), and rescore.tsv and client-split.tsv of evidence/hd-a-freelist-2026-09-17.
The exit codes in §② and §③ stand in no tracked table: they are named. gemini's column in §R2 is compared with its receipt of 09-29, not with its reading of 09-13.
See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-stage3-2026-09-12-tables-verify.py [RESULT.md] [--selftest]"""
import csv, os, sys
from statistics import median as med
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); E = os.path.join(H, '../../evidence/hd-a-freelist-2026-09-17')
from result_blocks import Doc, main, table, spelt
import reason_notes
N, TASKS = 'RESULT-stage3-2026-09-12', ('Crc32', 'LRU', 'FreeList', 'Paxos'); ARMS = ('plain', 'plain+stmt', 'salt-diet', 'salt-diet+stmt')
S = table(os.path.join(H, 'RESULT-stage3-cells-2026-09-12.tsv')); B = table(os.path.join(H, 'RESULT-stage3-ADDENDUM-B-cells-2026-09-29.tsv')); AGAIN = table(os.path.join(E, 'rescore.tsv'))
SPLIT = {r[0]: r[2] for r in csv.reader(open(os.path.join(E, 'client-split.tsv'), encoding='utf-8'), delimiter='\t')}
fired = lambda r: r['tests'] != 'UNFIRED'; score = lambda r: '%s/%s' % (r['tests'], r['N']); full = lambda r: fired(r) and r['tests'] == r['N']; control = lambda r: r['arm'].startswith('plain'); cut = lambda r: r['done_reason'] == 'TURN-TIMEOUT'
num = lambda x: format(int(x), ','); some = lambda f, X: '%d of %d' % (sum(map(f, X)), len(X)); names = lambda X: ' · '.join(r['cell'] for r in X)
WORD = {2: 'two', 3: 'three', 4: 'four'}


def check(path):
    D = Doc(path); F = [r for r in S if fired(r)]; of = lambda t, a, X=F: [r for r in X if (r['task'], r['arm']) == (t, a)]; conds = [(t, a) for t in TASKS for a in ARMS if of(t, a, S)]; assert len({r['cell'] for r in S}) == len(S) and all(len(of(*c, S)) == 3 for c in conds) and set(S[0]) <= set(B[0])
    D.heading('STAGE ❸, ALL %d CONDITIONS' % len(conds)); D.phrase('%d cells, %d fired, **%d at full marks and %d short.**' % (len(S), len(F), sum(map(full, F)), len(F) - sum(map(full, F))))
    D.derived('① ', ['%s/%s %d %s %d %s %d %d%s' % (t, a, len(X), ', '.join(map(score, X)), sum(map(full, X)), num(med(int(r['T']) for r in X)), sum(int(r['trunc']) for r in X), sum(map(cut, X)), ' (%d unfired)' % (3 - len(X)) * (len(X) < 3)) for t, a in conds for X in [of(t, a)]], 'condition n withheld suite full T median trunc cut off')
    D.quoted('⑥ ', 3, 'the fences of the cells as they were rendered, on the run box', 'f7c8c9a5c11e')
    # ②: the two problems at the ceiling, the deficit, the split
    flat = [r for r in F if r['task'] in ('Crc32', 'LRU')]; assert all(map(full, flat)); D.phrase('All %d fired cells pass in full in both arms.' % len(flat)); fl = lambda f, X=F: [r for r in X if r['task'] == 'FreeList' and f(r)]; treated = lambda r: not control(r); clean = of('FreeList', 'salt-diet')
    D.phrase('in full in every cell it fired (%s, across two conditions). The treatment passes in full in **%s**.' % (some(full, fl(control)), some(full, fl(treated)))); assert len({r['arm'] for r in fl(control)}) == 2
    assert all(r['results'] == r['turns_sent'] and r['cred_fault'] == '0' for r in clean); D.derived('② ', ['%s %s trunc %s results %s/%s turns %s, landed=%s, rc 0 wall %ss of %s' % (r['cell'], score(r), r['trunc'], r['results'], r['turns_sent'], r['done_reason'], r['landed'], num(r['wall_s']), num(r['max_wall'])) for r in clean])
    turns = sorted(int(r['turns_sent']) for r in clean); wall = max(int(r['wall_s']) for r in clean); limit = int(clean[0]['max_wall']); assert len({(r['max_turns'], r['max_wall']) for r in clean}) == 1 and 6 * wall < limit and not any(int(r['trunc']) for r in clean)
    D.phrase('%d–%d turns of a %s-turn cap, under a sixth of the wall (the longest is %ss of %s)' % (turns[0], turns[-1], clean[0]['max_turns'], num(wall), num(limit))); pc, pt = of('Paxos', 'plain'), of('Paxos', 'salt-diet'); low = lambda X: [score(r) for r in X if not full(r)]
    D.phrase('Control %s at full marks, treatment %s.' % (some(full, pc), some(full, pt))); D.phrase("the control's two misses are %s, the treatment's single miss is %s, and %s of the three treated cells were cut off" % (*set(low(pc)), *low(pt), WORD[sum(map(cut, pt))])); assert len(low(pc)) == 2
    # ③: the cells that the client stopped
    dead = [r for r in F if cut(r)]; assert {r['landed'] for r in dead} == {'False'} and all(r['landed'] == 'True' and r['done_reason'] == 'LANDED' for r in F if not cut(r)); D.derived('③ ', ['%s done_reason %s landed %s rc 1 results %s of %s turns wall %ss' % (r['cell'], r['done_reason'], r['landed'], r['results'], r['turns_sent'], num(r['wall_s'])) for r in dead])
    D.notes.append(('② and ③', 'the exit codes, which only the run box has', len(clean) + len(dead), len(clean) + len(dead))); D.phrase('The other %d fired cells all carry `done_reason LANDED`' % (len(F) - len(dead)))
    D.phrase('%s are salt-diet, %s control cells' % (some(treated, dead), some(cut, [r for r in F if control(r)]))); W = lambda f: sorted(int(r['wall_s']) for r in F if f(r)); w, x = W(control), W(treated); D.phrase('The control cells finish in %d–%ds and never straddle' % (w[0], w[-1])); D.phrase('the treated cells run %d–%ss and do' % (x[0], num(x[-1])))
    assert all(full(r) for r in dead if r['task'] == 'Paxos'); D.phrase('Paxos cells that were cut off scored **%s**' % score(pt[1]))
    never = [r for r in S if not fired(r)]; D.derived('④ ', ['%s %s/%s %s' % (r['cell'], r['task'], r['arm'], 'CONTROL' if control(r) else 'treatment') for r in never]); assert [control(r) for r in never].count(True) == 3 and all(r['task'] == 'FreeList' for r in never if control(r))
    D.phrase('%s control cells at full marks against %s treated cells short' % (some(full, fl(control)), some(lambda r: not full(r), fl(treated)))); D.phrase('`FreeList/plain` is **n=%d**' % len(of('FreeList', 'plain'))); D.phrase('`Crc32/salt-diet+stmt` is n=%d for the same reason' % len(of('Crc32', 'salt-diet+stmt'))); D.phrase('a one-sided p of %.4f at four-of-four' % .5 ** len(TASKS))
    D.phrase('at **n=%d** against a control of **n=%d+%d**' % (len(clean), len(of('FreeList', 'plain')), len(of('FreeList', 'plain+stmt')))); D.phrase('Crc32 (N=%s) and LRU (N=%s) are at ceiling in all %d fired cells' % (of('Crc32', 'plain')[0]['N'], of('LRU', 'plain')[0]['N'], len(flat)))
    odd = [r for r in F if r['false_done'] != '0']; D.phrase('both salt-diet: ' + ' and '.join('`%s` (%s, scored %s)' % (r['cell'], r['false_done'], score(r)) for r in odd)); assert not any(map(control, odd)); one = {r['cell']: r for r in S}
    D.derived('⑨ ', ['%s s3ps02%s end=%s phase-1 the s trunc=%s' % (w, x, one['s3ps02']['end_marker'], one['s3ps02']['trunc']) for w, x in (('BEFORE', ''), ('AFTER', ' done=%s landed=%s' % (one['s3ps02']['done_reason'], one['s3ps02']['landed'])))]
        + ['%s cell %s done=%s landed=%s' % (w, ', '.join(c), one[c[0]]['done_reason'], one[c[0]]['landed']) for w, c in (('landed', ('s3fs01', 's3fp01')), ('killed', ('s3ps02', 's3ps03')))]); D.quoted('⑨ ', 1, 'a drive of the repaired chain script, on the run box', 'ec4aec12ac79', r'^never-fired')
    # ADDENDUM 1: the four top-ups
    P = {r['cell']: r for r in B}; tree = {(r['cell'], r['tree']): r for r in AGAIN}; bare = lambda r: r['tests'].replace('TESTS ', ''); ids = ('s3fp01', 's3fq01', 's3fpk01', 's3fpk02'); assert len(tree) == 2 * len(ids) and all(r['verdict'] == P[r['cell']]['verdict'] and bare(r) == score(P[r['cell']]) for r in AGAIN)
    D.derived('§R2 ·', ['%s %s %s %s %s' % (c, tree[c, 's2k']['verdict'], bare(tree[c, 's2k']), '(control) — PASS %s ✅' % score(one[c]) if c in one else '%s %s (unscored)' % (P[c]['verdict'], score(P[c])), ' '.join(bare(tree[c, t]) for t in ('s2g', 's2k'))) for c in ids], 'cell this addendum gemini published tree s2g tree s2k')
    top = [r for r in B if r['role'] == 'TARGET']; ALL = F + top; now = {a: of('FreeList', a, ALL) for a in ARMS}; label = dict(zip(ARMS, ('plain (bare)', 'plain + statement', 'salt-diet (bare)', 'salt-diet + statement'))); FC, FT = ([r for r in ALL if r['task'] == 'FreeList' and control(r) == b] for b in (True, False))
    D.derived('§R3 ·', ['%s %s %s <- was %s' % (label[a], ' · '.join('%s %s' % (r['cell'], score(r)) for r in now[a]), some(full, now[a]), some(full, of('FreeList', a))) for a in ARMS[:2]] + ['%s %s %s' % (label[a], ' · '.join(map(score, now[a])), some(full, now[a])) for a in ARMS[2:]]
        + ['-' * 80, 'CONTROL %s (not %s) TREATMENT %s (unchanged)' % (some(full, FC), some(full, fl(control)), some(full, FT))], 'FreeList condition cells full passes')
    gone = lambda t, a: ([r for r in never if (r['task'], r['arm']) == (t, a)], of(t, a, top)); swaps = []
    for (t, a), who in ((('FreeList', 'plain'), '(CONTROL)'), (('FreeList', 'plain+stmt'), '(CONTROL)'), (('Crc32', 'salt-diet+stmt'), '(treatment)')):
        old, new = gone(t, a); assert len(old) == len(new) and len({score(r) for r in new}) == 1; swaps.append('%s %s %s %s%s %s' % (names(old), who, names(new), 'BOTH ' * (len(new) == 2), new[0]['verdict'], score(new[0])))
    D.derived('§R3 ·', swaps, "§④'s never-fired cell the top-up that replaced it outcome")
    D.heading('THE CONTROL IS NOT %s; IT IS %s' % tuple(some(full, X).upper() for X in (fl(control), FC))); D.phrase('is %s against %s, not %s against %s' % tuple(some(full, X).replace(' of ', '/') for X in (FC, FT, fl(control), FT))); D.phrase('**Both plain top-ups FAILED at %s.**' % score(top[0]))
    D.heading("clause (3)'s scores", 'a clause of desk row HD'); D.heading('the 09-12 record', 'a date')
    # which client each FreeList cell ran on
    assert set(SPLIT) == {r['cell'] for r in FC + FT} and all(P[c]['client_sha'] == SPLIT[c] for c in P if c in SPLIT); most = max(set(SPLIT.values()), key=list(SPLIT.values()).count); same = {a: [r for r in now[a] if SPLIT[r['cell']] == most] for a in ARMS}; s = [some(full, same[a]) for a in ARMS]; assert [c for c in SPLIT if SPLIT[c] != most] == ['s3fp01'] and len(SPLIT) == 12
    D.derived('§R4 ·', ['on %s only' % most, '%s %s %s %s' % (label['plain'], s[0], label['salt-diet'], s[2]), '%s %s %s %s' % (label['plain+stmt'], s[1], label['salt-diet+stmt'], s[3])]); D.derived('§R5 ·', ['BARE plain %s vs salt-diet %s NO ARM DIFFERENCE' % (s[0], s[2]), 'STATEMENT plain %s vs salt-diet %s AN ARM DIFFERENCE' % (s[1], s[3])])
    k = lambda a: sum(map(full, now[a])); D.derived('EVERY CROSS-REFERENCE', ['fired (%s, across two conditions). The treatment passes in full in %s." ✅' % (some(full, fl(control)), some(full, FT)), '4 the tables close: control %d + %d = %s · treatment %d + %d = %s · and on `cabadc15`' % (k('plain'), k('plain+stmt'), some(full, FC), k('salt-diet'), k('salt-diet+stmt'), some(full, FT)),
        'alone, bare %s against %s, statement %s against %s ✅' % (s[0], s[2], s[1], s[3])]); D.quoted('EVERY CROSS-REFERENCE', 6, 'the items of a list, and the words of two other documents', '480e916ce966'); D.quoted('### ⛔ THE FINDING', 3, 'what the forge had on 2026-09-17', 'bc40a389250b')
    # ADDENDUM B: the receipt of 09-29
    D.derived('§B3 ·', ['%s %s %s %s %s %s %s %s %s' % (r['role'], r['cell'], r['task'], r['arm'], r['verdict'], score(r), r['served_model'], r['export_sha'][:7], r['client_sha']) for r in B], 'role cell condition verdict tests served model export client'); keep = [c for c in S[0] if c not in ('cell', 'task', 'arm')]; assert all(r[c] == one[r['cell']][c] for r in B if r['role'] == 'CONTROL' for c in keep); D.phrase('**all %d columns' % len(keep))
    assert all((r['done_reason'], r['landed'], r['trunc'], r['cred_fault'], r['false_done'], r['served_model']) == ('LANDED', 'True', '0', '0', '0', r['requested_model']) for r in B) and len({(r['max_turns'], r['max_wall']) for r in B}) == 1; D.phrase('trunc 0, cred_fault 0, false_done 0, caps %s turns / %s s' % (B[0]['max_turns'], num(B[0]['max_wall'])))
    D.derived('ERRATUM 1 (2026-12-23', reason_notes.block(N)[1:], reason_notes.block(N)[0]); reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23
    # the numbers that the headings have in words
    D.heading('THE %s PROBLEMS READ' % spelt(len(TASKS)).upper()); D.heading('supersedes %s figures' % spelt(D.text.count('<- was '))); D.heading('THE %s TOP-UPS, SCORED' % spelt(len(top)).upper()); D.heading('THE THREE THAT CARRY', 'items 1 to 3 of the list below it')
    D.heading('FOR THE %s TOP-UPS, WITH THREE PUBLISHED CONTROLS' % spelt(len(top)).upper()); ran, _, hit, *_ = reason_notes.stage3(); soon = [c for c in hit if int(ran[c]['wall_s']) - int(hit[c]['first_s']) < 60]; D.heading('why %s cells did not land.' % spelt(len(hit))); D.heading('it ended %s of the %s.' % (spelt(len(soon)), spelt(len(hit))))
    return D


main(check, os.path.join(H, N + '.md'), 'e2df8812f556', '5ac9bfb69fbf')

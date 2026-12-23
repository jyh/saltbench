"""words.py: census ADDENDUM 60 and the notes of the eight results, from the tables of later.py (which imports it)"""
import collections, re


def texts(cells, F, P, I, reach, L):
    num, big, ARMS = L.num, L.big, L.ARMS; flagged = [c for c in cells if c['other']]; named = [c for c in cells if c['names'] and not c['other']]; ids = {c['cell'] for c in flagged}
    blocks = list(dict.fromkeys(c['block'] for c in cells)); of = lambda b, arm=None: [c for c in cells if c['block'] == b and arm in (None, c['arm'])]; passes = lambda C: '%d of %d' % (sum(c['verdict'] == 'PASS' for c in C), len(C)); left = lambda b, arm: [c for c in of(b, arm) if not c['other']]
    who = lambda c, bare=False: '; '.join('%d on `%s` (%s tokens)' % (n, k, big(t)) for k, (n, t) in (c['other'] if bare else c['names']).items()); cap = lambda s: s[0].upper() + s[1:]
    def sums(b, what, i): got = [re.search(r'salt-diet > plain in (\d+) of (\d+) pairs', x[i]) for x in P[b] if 'phase-2 %s by rep' % what in x[0]]; return '%d of %d' % tuple(sum(int(g[k]) for g in got) for k in (1, 2))
    none = lambda b: [re.search(r'(\w+) phase-2 T', x)[1] for x, y in P[b] if 'phase-2 T by rep' in x and ' of 0 pairs' in y and ' of 0 pairs' not in x]
    line = lambda b, what: next(x for x in P[b] if what in x[0]); full = lambda b, i: re.search(r'in comparisons (.*)', line(b, 'FULL PASS salt-diet')[i])[1]
    ta = [dict(re.findall(r'(\w+) salt-diet (\d+)', x)) for x in line('TA Flash', 'comparison n per condition')]; tp = [re.search(r': (.*)', x)[1] for x in line('TA Flash', 'salt-diet PASS')]; gone = [p for p in ta[0] if ta[1][p] == '0' and ta[0][p] != '0']; na = [re.search(r'FULL PASS (\d+ of \d+) scored', x)[1] for x in line('NA Pro', 'gemini-3.1-pro-high salt-diet FULL PASS')]
    assert not line('TA Flash', 'comparison n per condition')[1].count('plain 0') and all(x == y for b in ('TWA Flash',) for x, y in P[b]) and all(c['cut'] for b in ('TWA Flash', 'WA argon') for c in F[b])
    for b in 'NCN neon', 'NCA Flash', 'NCA argon', 'WCA argon': assert all(int(x) * 2 >= int(y) for w in ('T', 'wall_s') for i in (0, 1) for x, y in [sums(b, w, i).split(' of ')]), 'a sign turned'
    side = [('TA Flash', 'salt-diet cells in comparisons, by problem', *(' · '.join('%s %s' % x for x in t.items()) for t in ta)), ('TA Flash', 'full passes of salt-diet cells, truncated ones with them', *tp), ('NCN neon', 'pairs in which salt-diet used more tokens', *(sums('NCN neon', 'T', i) for i in (0, 1))), ('NCN neon', 'pairs in which it took longer', *(sums('NCN neon', 'wall_s', i) for i in (0, 1)))]
    for b in 'NCA Flash', 'NCA argon', 'WCA argon': side += [(b, 'full passes of salt-diet in comparisons', full(b, 0), full(b, 1)), (b, 'pairs in which salt-diet used more tokens', sums(b, 'T', 0), sums(b, 'T', 1)), (b, 'pairs in which it took longer', sums(b, 'wall_s', 0), sums(b, 'wall_s', 1))]
    side += [('NA Pro', 'full passes of salt-diet, of the scored cells', *na)]
    head = collections.Counter(c['arm'] for c in flagged); T = lambda R: '\n'.join('| ' + ' | '.join(map(str, r)) + ' |' for r in R); per = lambda b: tuple(sum(c['arm'] == a for c in F[b]) for a in ARMS)
    helped = collections.Counter(); asks = collections.defaultdict(collections.Counter)
    for c in flagged:
        for k, (n, _) in c['other'].items(): helped[L.family(k)] += n; asks[L.family(k)].update(c['asked'][k])
    assert set(asks['hydrogen']) <= {'pro', 'flash'} and {c['block'] for c in flagged if any(L.family(k) == 'Claude' for k in c['other'])} == {'TA Flash'}
    claude = [c['cell'] for c in F['TA Flash'] if any(L.family(k) == 'Claude' for k in c['other'])]; fresh = [c for c in F['TA Flash'] if c['cell'] not in claude]; tick = lambda C: ', '.join('`%s`' % (c if isinstance(c, str) else c['cell']) for c in C)
    p = lambda b, i, s=True: ('%s of %s' % (I[b][i]['holds'], I[b][i]['can'])) + (', strictly in %s' % num(I[b][i]['strict']) if s else ''); n1 = [c for c in cells if c['block'] == 'NCN neon']; r = lambda C, a: '%d of %d' % (sum(c['row']['reach'] == 'yes' for c in C if c['arm'] == a), sum(c['arm'] == a for c in C)); n2 = [c for c in n1 if not c['other']]; eq = lambda C: '%d of %d' % (sum(c['row']['end_state'] == 'EQUAL' for c in C), len(C))
    assert reach['NCA Flash'] == reach['NCA argon'] == (['lower'] * 2,) * 2 and reach['WCA argon'] == (['not lower'] * 2,) * 2 and all(x[1]['holds'] == x[1]['can'] for x in I.values()) and r(n2, 'plain').split(' of ')[0] == r(n2, 'plain').split(' of ')[1]
    pred = [('TA Flash (i), cuts at least as often in salt-diet', p('TA Flash', 0), p('TA Flash', 1), 'the same; %s can not be read' % ' and '.join(I['TA Flash'][1]['lost'])), ('TWA Flash (i), the same question', p('TWA Flash', 0), p('TWA Flash', 1), 'the same'), ('WA argon, the same question', p('WA argon', 0), p('WA argon', 1), 'the same'), ('NA Pro (i), the same question', p('NA Pro', 0), p('NA Pro', 1), 'the same'),
            ('NCN neon (i), reach', 'plain %s, salt-diet %s' % (r(n1, 'plain'), r(n1, 'salt-diet')), 'plain %s, salt-diet %s' % (r(n2, 'plain'), r(n2, 'salt-diet')), 'missed, the same'), ('NCN neon (ii), cuts', p('NCN neon', 0), p('NCN neon', 1), 'the same'), ('NCN neon (iv), the end state equal', eq(n1), eq(n2), 'the same'),
            *((b + ' (i), eligible and reached lower in salt-diet', *('holds' if x[0] == 'lower' else 'missed' for x in reach[b]), 'the same') for b in reach), *((b + ' (ii), cuts', p(b, 0, False), p(b, 1, False), 'the same') for b in reach)]
    strict = [(b, *(passes(of(b, a)) for a in ARMS), *(passes(left(b, a)) for a in ARMS), *(passes([c for c in of(b, a) if not c['names']]) for a in ARMS)) for b in blocks if b != 'WCN neon' and any(c['names'] for c in of(b))]
    two = lambda c: c['block'].split()[0] in ('NCA', 'WCA', 'NCN', 'WCN'); when = lambda c: sorted({x for k in c['other'] for x in c['phases'][k]}); also = lambda c: ' · '.join(x for x in ('phase%s %s' % ('s' if len(when(c)) > 1 else '', ' and '.join(when(c))) if two(c) else '', 'truncated' if c['cut'] else '', 'known since 2026-11-19' if c['cell'] in claude else '', 'its block is not complete' if c['block'] == 'WCN neon' else '') if x) or '-'
    uncalled = [(c['cell'], *v) for c in cells for k, v in c['names'].items() if c['asked'][k] == {'no call'} and L.family(k) != 'Claude']; silent = [c['cell'] for c in cells for _ in c['silent']]; argon_d = [c for c in cells if 'gemini-4-argon-d' in c['main']]; flash_n = [c['cell'] for c in cells if 'gemini-3.8-flash-n' in c['main']]
    count = lambda b: tuple(sum(c['subs'] for c in of(b, a)) for a in ARMS); all_ = [b for b in blocks if b in L.RESULT and all(c['subs'] for c in of(b)) and count(b)[0] > count(b)[1]]; aes = re.search(r'in (\d+) of (\d+) pairs', next(y for _, y in P['NCN phase 2'] if 'NCN AES phase-2 T' in y))[2]
    assert len(uncalled) == len(silent) == len(flash_n) == 1 and uncalled[0][2] == max(t for c in flagged for _, t in c['other'].values()) and {c['block'] for c in argon_d} == {'ZF argon'} and {k for c in cells for k in c['main']} == {'gemini-3.8-flash', 'gemini-3.8-flash-n', 'gemini-4-argon', 'gemini-4-argon-d', 'gemini-4-neon', 'gemini-pro-default'}
    assert all(c['row']['cut_turns'] == '0' for c in F['NA Pro']) and head['salt-diet'] > head['plain'] and int(aes) > 0
    census = L.HEAD + '''**O37: THE LATER GEMINI BLOCKS. IN %d CELLS A SUB-AGENT RAN ON ANOTHER MODEL THAN THE CELL: THOSE LEAVE EVERY COMPARISON (MODEL-SEAM). NO REGISTERED VERDICT TURNS; NOTHING IS VOIDED; NO COUNT OF THE MATRIX MOVES.**
## gemini, 2026-12-23, on the lead's ruling of the same day. Source: `evidence/agy-subagent-models-later-2026-12-23/` (README, the tables, the program; `later.py --check`). No model call.

## §BG1 · WHAT WAS READ
ADDENDUM 59 asked the cells of the matrix under which model their sub-agents ran. This one asks the later blocks: %d places of record. A cell of NA or WA whose copy ran on in NCA or WCA has a place in both blocks. In each the main conversation ran as the model of its condition.
**In %d places, %d cells, a sub-agent ran on another model.** %s of the places are salt-diet, %s plain. In %d more places the sub-agents ran on the cell's own model under another name (`gemini-3.8-flash-tiered`, `gemini-3.1-pro-low`), as in 42 cells of the matrix. The rule moves none of those, and `places.tsv` names them.

| block | places, plain and salt-diet | with sub-agents | another name | another model |
|---|---|---|---|---|
%s

**The subject chose the word, and the client chose the model.** Each of the %d helpers on hydrogen had been asked for in a call of `invoke_subagent` with `Model: pro` or `Model: flash`. In the cells of the matrix those two words had given 3.1 Pro (low) and 3.8 Flash (tiered). No call of that tool names the %s Claude workers of TA: they came through the client's tool `swarm` (ADDENDUM 50). Nor does one name the %s helpers of `%s` on 3.8 Flash, with %s tokens the most in the list; how they came is not known.
**The names are read by their first letters.** So the main conversation of %d ZF cells, `gemini-4-argon-d`, is argon, and one request in that of `%s`, `gemini-3.8-flash-n`, is 3.8 Flash. One helper (`%s`) never answered: it has no name and is not counted.

## §BG2 · THE RULE, AND WHAT ITS WORDS WOULD DO
**The lead's ruling is the one of ADDENDUM 59:** such a cell stays a cell of record with its verdict, is flagged MODEL-SEAM, and leaves every comparison that is read as what one model did.
The registrations say more than that by their bare words: "a served-model mismatch VOIDS". It stands so, or in like words, in NA, WA, TA, NCA, TWA and O109, and WCA and ZF carry it from an older one. **Each block asked this of the main conversation, from the client's stream, and there it holds in every cell. Of the sub-agents nobody had asked it, but for the four cells of TA (ADDENDUM 50).** The row of O109 says more: a mismatch "VOIDS the cell and HOLDS the arm for the lead", and NCN has %d of the %d places. The lead reads that row of the main conversation too (2026-12-23). We chose this reading when the results were known, so here is the other one too: the passes and cells of record if each cell of the kind were void.

| block | plain | salt-diet | plain, without another model | salt-diet, without another model | plain, without another name | salt-diet, without another name |
|---|---|---|---|---|---|---|
%s

(In the last two columns the setting counts as well: a helper of Pro at low, in a cell that was registered at high.) From the next registration on the row asks the sub-agents by name, with MODEL-SEAM as its consequence.

## §BG3 · THE %d PLACES
ADDENDUM 50 prints `MODEL-SEAM flagged 4` for TA Flash; with this list it is %d. In the blocks with two phases the column before the last has the phase in which the helper ran.

| cell | block and condition | verdict of record | what else is known of it | sub-agents on another model |
|---|---|---|---|---|
%s

## §BG4 · THE COMPARISONS, BOTH READINGS
The figures of each block stay as they are printed. The right column was **found afterwards**: the block's own generator, run again without the flagged cells (`moved.txt` has each line). No sign turns.

| block | what is compared | as registered, all cells | without the flagged cells |
|---|---|---|---|
%s

- **Not comparable without them, and no tie:** TA Flash in %s (no salt-diet cell is left), and NCN in %s (no pair is left). TA Flash BinomialHeap had none before either.
- TWA Flash and WA argon: nothing moves, for `%s` and `%s` had left the comparisons already, as truncated.
- **The whole cell leaves, whichever phase the helper ran in,** because phase 2 starts from what phase 1 left. If only a helper in phase 2 counted, salt-diet would have used more tokens in %s pairs of NCN and not in %s, and AES could still be compared (%s pairs).
- WCN is one cell (`%s`) of a block that is not complete. The lead writes the rule into its registration before the block's cells of record run.

## §BG5 · THE REGISTERED PREDICTIONS, BOTH READINGS
No registered prediction names the model of a helper. **No verdict turns.**

| prediction | all cells | without the flagged cells | verdict |
|---|---|---|---|
%s

Prediction (iii), that no cell is killed outside a declared 503 episode, holds in each of the %s results that have a note, and it can not turn when cells leave. NA's (ii), the order of the problems by size, was missed and stays missed: its two flagged cells had no cut turn, so the counts by problem do not move. ZF has no cell with a helper on another model.

## §BG6 · WHAT THIS ADDENDUM DOES NOT ESTABLISH
**The cut selects.** A cell with a helper on another model is more often a salt-diet one: %d of the %d places (TA Flash %d and %d plain, NCN %d and %d). That is not the number of helpers: in %s every cell of both arms had some, and the plain cells had more (%s, plain first). So the cells that are left were chosen by something that the arm itself moves. What is left is a reading and no estimate.
Whether a helper on another model made a result better or worse was not measured. The names are the client's own word; no answer of the server was read (ADDENDUM 59, §BF1).
**The pilot's line is unchanged: DONE 181 · OWED 0 · BLOCKED 0 · INEXPR 16 · DECLARED 3 = 200.**
''' % (len(ids), len(cells), len(flagged), len(ids), cap(num(head['salt-diet'])), num(head['plain']), len(named), T((b, ' and '.join(str(len(of(b, a))) for a in ARMS), sum(c['subs'] > 0 for c in of(b)), sum(bool(c['names']) for c in of(b)), len(F[b])) for b in blocks), helped['hydrogen'], num(helped['Claude']), num(uncalled[0][1]), uncalled[0][0], big(uncalled[0][2]), len(argon_d), flash_n[0], silent[0], len(F['NCN neon']), len(flagged), T(strict), len(flagged), len(F['TA Flash']),
       T(('`%s`' % c['cell'], '%s, %s, %s' % (c['block'], c['problem'], c['arm']), c['verdict'].lower(), also(c), who(c, True)) for c in flagged), T(side), ' and '.join(gone), ' and '.join(none('NCN neon')), F['TWA Flash'][0]['cell'], F['WA argon'][0]['cell'], sums('NCN phase 2', 'T', 1), sums('NCN neon', 'T', 1), num(int(aes)), F['WCN neon'][0]['cell'], T(pred), num(len(L.RESULT)), head['salt-diet'], len(flagged), *per('TA Flash')[::-1], *per('NCN neon')[::-1], ' and '.join((', '.join(all_[:-1]), all_[-1])), ', '.join('%d and %d' % count(b) for b in all_))
    assert not [x for b in ('NCA Flash', 'NCA argon', 'WCA argon') for x in none(b)] and ta[0]['BinomialHeap'] == '0' and all(c['verdict'] == 'PASS' for b in ('TA Flash', 'NCN neon', 'NCA Flash', 'NCA argon') for c in F[b])
    tell = 'By the rule of census ADDENDUM 60 such a cell stays a cell of record with its verdict, is flagged MODEL-SEAM and leaves every comparison. The figures without it were found afterwards. '; end = 'The cut selects, for a helper on another model is more often in a salt-diet cell (%d of the %d places of census ADDENDUM 60): what is left is a reading and no estimate. Table, both readings and method: census ADDENDUM 60, `evidence/agy-subagent-models-later-2026-12-23/`.\n' % (head['salt-diet'], len(flagged))
    each = lambda b: '\n'.join('- `%s` (%s, %s, %s%s): %s' % (c['cell'], c['problem'], c['arm'], c['verdict'].lower(), (', truncated' if c['cut'] else '') + (', helper in phase %s' % ' and '.join(when(c)) if two(c) else ''), who(c, True)) for c in F[b]) + '\n'; own = lambda b: 'In %s more, %s, the helpers ran on the cell\'s own model under another name. This rule moves none of those.\n' % (num(len(o)), tick(o)) if (o := [c for c in of(b) if c['names'] and not c['other']]) else ''
    pair = lambda b: '**In comparisons, as printed and without %s:** full passes of salt-diet %s and %s; pairs in which salt-diet used more tokens %s and %s; pairs in which it took longer %s and %s. ' % ('it' if len(F[b]) == 1 else 'them', full(b, 0), full(b, 1), sums(b, 'T', 0), sums(b, 'T', 1), sums(b, 'wall_s', 0), sums(b, 'wall_s', 1))
    cells_ = lambda b: '%s cell%s of this block had a sub-agent on another model than the cell' % (cap(num(len(F[b]))), '' if len(F[b]) == 1 else 's'); say = {
        'TA Flash': '**In %s Flash cells and not in four a sub-agent ran on another model than the cell.** The four of §1.4 had Claude workers. These %s had helpers on hydrogen, which nobody had looked for:\n%s%s\n**Salt-diet cells in comparisons, as printed and without them:** %s. So Flash can not be compared any more in %s. Full passes of salt-diet cells, the truncated ones with them: %s and %s. Prediction (i) holds in %s, and without all %s flagged cells in %s. Of argon\'s 36 cells none is of this kind.\n' % (num(len(F['TA Flash'])), num(len(fresh)), '\n'.join(l for l in each('TA Flash').split('\n') if not any(c in l for c in claude)), tell.rstrip(), ' · '.join('%s %s and %s' % (q, ta[0][q], ta[1][q]) for q in ta[0]), ' and '.join(gone), *tp, p('TA Flash', 0), num(len(F['TA Flash'])), p('TA Flash', 1)),
        'TWA Flash': '%s:\n%s%sNothing moves: it had left the comparisons already, as truncated. Prediction (i) holds in %s, with it and without it.\n' % (cells_('TWA Flash'), each('TWA Flash'), tell, p('TWA Flash', 1)),
        'WA argon': '%s:\n%s%sNothing moves: it had left the comparisons already, as truncated. Its copy in WCA is flagged too.\n' % (cells_('WA argon'), each('WA argon'), tell),
        'WCA argon': '%s:\n%s%s%sEach prediction verdict stays.\n' % (cells_('WCA argon'), each('WCA argon'), tell + "The helper ran in the phase that the copy took over from WA. ", pair('WCA argon')),
        'NCA Flash': '%s:\n%s%s%s%sEach prediction verdict stays.\n' % (cells_('NCA Flash'), each('NCA Flash'), own('NCA Flash'), tell, pair('NCA Flash')), 'NCA argon': '%s:\n%s%s%sEach prediction verdict stays.\n' % (cells_('NCA argon'), each('NCA argon'), tell, pair('NCA argon')),
        'NA Pro': '%s:\n%s%s%sFull passes of Pro salt-diet, as printed and without them: %s and %s of the scored cells. Prediction (i) holds in %s, before and after, and (ii) stays missed, for neither cell had a cut turn. No Flash cell had a helper on another model; %s had one under another name (%s).\n' % (cells_('NA Pro'), each('NA Pro'), own('NA Pro'), tell, *na, p('NA Pro', 1), num(len(o := [c for c in of('NA Flash') if c['names']])), tick(o)),
        'NCN neon': '**%s of the %d cells had a sub-agent on another model, hydrogen: %s salt-diet and %s plain.** The helpers of the other %d ran as neon.\n%s%s**Pairs in comparisons, as printed and without them:** salt-diet used more tokens in %s and %s, and took longer in %s and %s. %s has no pair left and can not be compared any more. No prediction verdict turns: reach is missed in both readings, cuts are at least as frequent in salt-diet in %s and then %s, and the end state is equal in %s and then %s.\n' % (cap(num(len(F['NCN neon']))), len(n1), *map(num, per('NCN neon')[::-1]), len(n2), each('NCN neon'), tell, sums('NCN neon', 'T', 0), sums('NCN neon', 'T', 1), sums('NCN neon', 'wall_s', 0), sums('NCN neon', 'wall_s', 1), ' and '.join(none('NCN neon')), p('NCN neon', 0), p('NCN neon', 1), eq(n1), eq(n2))}
    assert when(F['WCA argon'][0]) == ['1'] and set(say) == set(L.RESULT) and na[0] != na[1]
    return {L.CENSUS: census, **{L.RESULT[b]: '%s\n%s%s' % (L.NOTE, t, end) for b, t in say.items()}}

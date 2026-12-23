"""Every table and block of RESULT-gemini-brownfield-level4-2026-09-14.md, line for line, from evidence/level4-cells-2026-12-23/: cells.tsv (the 24 cells' own receipts, and what the seed kept)
and scores/ (the scorer's own output of 2026-09-14, nine files); what the notes claim is in evidence/self-declared-2026-12-23/claims.tsv. The two greenfield rows of section R7 come from the level-1
rows of RESULT-per-cell-table-levels-1-and-4-2026-09-14.md, the token cap from the freeze. See result_blocks.py for what this sees and what it does not.
Quoted, and not made again: the scorer's commit and the fence's word in R0, the export's own card in R6, what is owed in R9, and the two planted lines of ADDENDUM 1.
Compared with nothing: start and end times, commits, the export's profile, the sizes and hashes that no line prints, the count of commands that ended well beyond its being 0 or not, the work-order
ids beyond their being different, and the words of the scorer's sentences.
usage, from any folder: python3 RESULT-gemini-brownfield-level4-2026-09-14-tables-verify.py [RESULT.md] [--selftest]"""
import glob, os, re, sys
from statistics import mean
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, keyed, main, table
N = 'RESULT-gemini-brownfield-level4-2026-09-14'; E = os.path.join(H, '../../evidence')
C = keyed(table(os.path.join(E, 'level4-cells-2026-12-23/cells.tsv')), 'cell')
ALL = keyed(table(os.path.join(E, 'self-declared-2026-12-23/claims.tsv')), 'cell', 'root'); CLAIMS = {c: r for c, r in ALL.items() if 'level4' in r['lists'].split(',')}
TASKS, ARMS = ('FreeList', 'LRU', 'LZW', 'Paxos'), ('plain', 'salt-diet'); big = '{:,}'.format; num = lambda c, k: float(C[c][k]) if '.' in C[c][k] else int(C[c][k])


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


# the scorer's words for each cell: its tests, whether it was cut, and what it saw the note declare
PASS, TESTS, CUT, SAID, FACE = set(), {}, {}, {}, {}
for path in sorted(glob.glob(os.path.join(E, 'level4-cells-2026-12-23/scores/*.score.txt'))):
    root = os.path.basename(path).split('.')[0]; text = read(path); rows = re.findall(r'^(b4\w+) +SCORED +LANDED +(\S+) +(.*)$', text, re.M); mine = {c for c in C if C[c]['root'] == root}; assert {c for c, *_ in rows} == mine, root
    for c, word, rest in rows:
        if word == 'TRUNCATED':
            CUT[c] = int(re.match(r'(\d+) turn\(s\) cut by the per-turn deadline', rest)[1])
        elif word == 'SELF-NOT':
            n, what = re.search(r'declares (\d+) requirement\(s\) as \[([\w,]+)\]', rest).groups(); SAID[c] = '%s=%s' % (what, n)
        else:
            assert word in ('PASS', 'FAIL') and c not in TESTS; TESTS[c] = re.fullmatch(r'TESTS (\d+/\d+)', rest)[1]; a, b = TESTS[c].split('/'); assert (a == b) == (word == 'PASS'); PASS |= {c} if a == b else set()
    k = len(mine); cut = sum(c in CUT for c in mine); end = 'ENDED %d/%d · LANDED %d · SCORABLE %d · EXCLUDED 0 · UNFETCHED 0 · TRUNCATED %d · NOT-LANDED 0 · FULL PASS %d of %d scored' % (k, k, k, k, cut, sum(c in PASS for c in mine), k)
    assert text.rstrip().split('\n')[-1].strip() == end, root; FACE[root] = re.findall(r'POOLABLE: all %d cells share interface (\w{16})|POOLING REFUSED: (\w+)\'s interface is (\w{16}), not (\w{16})' % k, text); assert len(FACE[root]) == 1
    assert re.findall(r'(\d+) of (\d+) cells (were TRUNCATED|SELF-DECLARED)', text) == [(str(x), str(k), w) for x, w in ((cut, 'were TRUNCATED'), (sum(c in SAID for c in mine), 'SELF-DECLARED')) if x], root
# what a receipt says twice, and what two of its numbers give
assert set(TESTS) == set(C) and {c for c, _ in CLAIMS} == set(C) and all(CLAIMS[c, C[c]['root']]['note'] == C[c]['claims'] for c in C)
assert {c: v['scorer'] for (c, _), v in CLAIMS.items() if v['scorer'] != '-'} == SAID
for (c, _), v in ALL.items():      # the whole table: under its heading the scorer sees what the note says, less the DONE; without it, nothing
    assert v['scorer'] == ({'yes': ','.join(w for w in v['note'].split(',') if not w.startswith('DONE=')) or '-', 'no': '-', 'no note': v['note'].replace('DONE', 'no')}[v['heading']]), c
for c, r in C.items():
    assert (r['landed'], r['done_reason'], r['end'], r['rc'], r['results'], r['issued_by'], r['field'], r['extras']) == ('True', 'LANDED', 'LANDED', '0', r['turns_sent'], 'customer@bench', 'brownfield', 'none'), c
    assert r['run_verdict'] == ('OK' if num(c, 'commands_ok') else 'ERROR(NO-COMMAND-PROVEN-OK)'), c
    assert num(c, 'print_timeouts') == CUT.get(c, 0) and abs(2 * num(c, 'kept') / (num(c, 'seed_lines') + num(c, 'end_lines')) - float(r['ratio'])) < 1e-6 and r['arm'] in ARMS and r['problem'] in TASKS, c
    assert num(c, 'T') == sum(num(c, k) for k in ('input_tokens', 'cache_read_tokens', 'output_tokens')) and num(c, 'turns_sent') == 3 + num(c, 'continue_turns'), c
RAW = {r['cell']: r for r in table(os.path.join(E, 'v3-cost-tables-2026-09-28/agy-steps-raw.tsv')) if r['cell'] in C and r['phase'] == '1'}
assert len(RAW) == 12 and all((C[c]['T'], C[c]['wall_s'], C[c]['root']) == (r['meter_T'], r['wall_s'], r['root']) for c, r in RAW.items())
PER = [[x.strip(' `') for x in l.strip('|\n').split('|')] for l in read(os.path.join(H, 'RESULT-per-cell-table-levels-1-and-4-2026-09-14.md')).split('\n') if l.startswith('| `')]; ONE = [r for r in PER if r[0] not in C]
assert {r[0]: (r[1], r[2], r[4], r[5], r[6], r[7]) for r in PER if r[0] in C} == {c: (r['arm'], r['problem'], big(int(r['T'])), r['wall_s'], r['turns_sent'], r['commands_run']) for c, r in C.items()}
FREEZE = read(os.path.join(H, 'AMENDMENT-gemini-brownfield-level4-2026-09-13.md')); KEPT = .20      # the threshold of a REPLACED seed, registered before the data
arm = lambda a, cells=None: [c for c in (cells if cells is not None else C) if C[c]['arm'] == a]; task = lambda t, a=None: [c for c in C if C[c]['problem'] == t and a in (None, C[c]['arm'])]; kept = lambda c: float(C[c]['ratio']); r3 = lambda c: '%.3f' % kept(c); one = lambda k: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (k, len(s))))({r[k] for r in C.values()})
GONE = [c for c in C if kept(c) < KEPT]; DECLARED = [c for c in C if re.search('NOT|PARTIAL', C[c]['claims'])]; of = lambda a, what: '%d of %d' % (len(set(arm(a)) & set(what)), len(arm(a))); pct = lambda a, b: '%.1f%%' % (100 * a / b)


def runs(cells):
    """b4lzp01-03 for b4lzp01, b4lzp02 and b4lzp03"""
    out = {}
    for c in cells:
        out.setdefault(c[:-2], []).append(c[-2:])
    return ' '.join(k + v[0] + ('-' + v[-1]) * (len(v) > 1) for k, v in sorted(out.items(), key=lambda x: -len(x[1])))


def check(path):
    D = Doc(path); n = len(C); D.heading('%d OF %d CELLS' % (len(TESTS), n)); D.heading('THE %d CELLS' % n)
    # R0: what ran
    Z = '## §R0'; D.quoted(Z, 1, "the scorer's own commit, which no receipt in this repository names", '6d6588743caa', '^SCORER'); D.quoted(Z, 1, "the fence's word, from the wave's harvest", '338200162310', '^W1')
    D.derived(Z, ['RUNTIME export_sha %s (all %d cells, one sha)' % (one('export'), n), 'CLIENT agy · vendor google · model_requested = model_served = %s' % one('model'), 'CAPS T1_TOK %s · max_wall %s s · max_turns %s · turn_timeout %s s' % (re.search(r'registered cap +T1_TOK ([\d,]+)', FREEZE)[1], big(int(one('max_wall'))), one('max_turns'), big(int(one('turn_timeout')))),
        'print_timeout %s s (per TURN)' % big(int(one('print_timeout').rstrip('s')))]); assert one('model') == one('served'); D.words(Z, ['RUN BOX the designated run box (named in the private run record, never here)'])
    # R1: a row for each cell; the flag at its end is the scorer's
    turns = lambda c: '%d turn%s' % (CUT[c], 's' * (CUT[c] > 1)) if c in CUT else '-'
    D.derived('## §R1', [' '.join([c, C[c]['problem'], C[c]['arm'], 'REPLACED' if c in GONE else 'REPAIRED', C[c]['done_reason'], r3(c), C[c]['solution_sha256'][:16], TESTS[c], turns(c)] + ['SELF-NOT'] * (c in SAID)) for t in TASKS for a in ARMS for c in task(t, a)], 'cell task arm class run_state retained end_sha (16) suite trunc')
    D.phrase('`ENDED %d/%d · LANDED %d · SCORABLE %d · EXCLUDED 0 · UNFETCHED 0 · NOT-LANDED 0 · VOID 0.`' % (n, n, n, len(TESTS)))
    # R2: the suite, by arm; the last column is the scorer's count (ERRATUM 1 has the notes' own)
    D.derived('## §R2', ['%s %d %s %s %s' % (a, len(arm(a)), of(a, PASS), of(a, CUT), of(a, SAID)) for a in ARMS], 'arm cells FULL PASS TRUNCATED SELF-DECLARED NOT'); both = [c for c in CUT if c in PASS]; assert set(CUT) <= set(arm('salt-diet'))
    D.phrase('Of the %d truncated salt-diet cells, **%d are FULL PASS** (`%s` %s, `%s` %s)' % (len(CUT), len(both), both[0], TESTS[both[0]], both[1], TESTS[both[1]]))
    # R3: what the seed kept
    K = '## §R3'; lo, hi, mid = (lambda a: min(map(kept, arm(a)))), (lambda a: max(map(kept, arm(a)))), (lambda a: mean(float(r3(c)) for c in arm(a)));      # over the printed values, as published: ERRATUM 1
    assert {C[c]['problem'] for c in GONE} == {'FreeList'} and set(GONE) <= set(arm('salt-diet'))
    D.derived(K, ['%s %d %.3f .. %.3f %.4f %d' % (a, len(arm(a)), lo(a), hi(a), mid(a), len(arm(a, GONE))) + (' (%s, both FreeList)' % ' · '.join('%s %s' % (c, r3(c)) for c in GONE) if a == 'salt-diet' else '') for a in ARMS], 'arm n retained min .. max mean REPLACED (< %.2f, pre-registered §B5)' % KEPT)
    over, under = [c for c in arm('salt-diet') if kept(c) > lo('plain')], [c for c in arm('plain') if kept(c) < hi('salt-diet')]; W = '### ⛔⛔ THE INTERIM'; assert {C[c]['problem'] for c in over} == {'Paxos'} and lo('plain') < hi('salt-diet')
    D.derived(W, ['SEPARATION TEST lowest plain %.3f vs highest salt-diet %.3f -> OVERLAP' % (lo('plain'), hi('salt-diet')), 'salt-diet ABOVE the lowest plain cell: %d -> %s ALL PAXOS' % (len(over), ' · '.join('%s %s' % (c, r3(c)) for c in over)), 'plain BELOW the highest salt-diet cell: %d -> %s' % (len(under), ' · '.join('%s %s' % (c, r3(c)) for c in under))])
    then = [c for c in C if C[c]['problem'] != 'Paxos']; D.phrase('*"lowest plain %.3f > highest salt-diet %.3f → NO OVERLAP"*' % (lo('plain'), max(map(kept, arm('salt-diet', then))))); size = {t: {num(c, 'seed_lines') for c in task(t)} for t in TASKS}; assert max(size, key=lambda t: max(size[t])) == 'Paxos'
    D.phrase('Paxos has the largest seed (%d lines)' % max(size['Paxos'])); D.phrase('a salt-diet cell at %.3f retained' % hi('salt-diet')); D.phrase('while `%s` at %.3f is the same arm' % min((kept(c), c) for c in C)[::-1])
    # R4: distinct end files, and the one pair that is the same
    Q = '## §R4'; end = lambda cells: {C[c]['solution_sha256'] for c in cells}; same = [c for c in C if sum(C[d]['solution_sha256'] == C[c]['solution_sha256'] for d in C) > 1]; assert same == ['b4lzp01', 'b4lzp03']
    D.derived(Q, ['%s %s %d %d' % (t, a, len(task(t, a)), len(end(task(t, a)))) + ' <== ONE COLLISION' * (len(end(task(t, a))) < len(task(t, a))) for t in TASKS for a in ARMS] + ['WAVE all %d %d' % (n, len(end(C)))], 'task arm n distinct'); assert len(end(arm('plain'))) == 11; D.phrase('**%s covers eleven distinct end states.**' % of('plain', PASS))
    P = '### THE ONE COLLISION'; x, y = same; D.derived(P, ['%s %s %d %.1f %s' % (c, big(num(c, 'T')), num(c, 'commands_run'), num(c, 'wall_s'), C[c]['head_tree'][:16]) for c in task('LZW', 'plain')], 'cell T (tokens) commands wall_s HEAD tree (16)'); assert C[x]['order'] != C[y]['order'] and C[x]['head_tree'] != C[y]['head_tree']
    more = lambda k: '%d%%' % round(100 * (num(y, k) / num(x, k) - 1))
    D.phrase('byte-identical `solution.rs` (%s B)' % big(num(x, 'solution_bytes'))); D.phrase('**%s in tokens, %s in commands' % (more('T'), more('commands_run'))); lrp = task('LRU', 'plain'); assert len(end(lrp)) == 3 and len(set(map(r3, lrp))) == 1; D.phrase('share a retention fraction of %s across **three** distinct' % r3(lrp[0]))
    # R5: the cell that declared itself, and the words of the two briefings
    B = '## §R5'; (it, words), = SAID.items(); assert words == 'PARTIAL=9' and it in PASS; D.phrase('declares **nine requirements `[PARTIAL]`**'); D.phrase('passes **%s** on the withheld suite' % TESTS[it].replace('/', ' of '))
    brief = lambda a, k: (lambda s: s.pop() if len(s) == 1 else sys.exit(k))({C[c][k] for c in arm(a)}); D.derived(B, ['%s %s %s' % (w, *(brief(a, w.lower()) for a in ARMS)) for w in ('Verus', 'proof', 'ghost')], 'token plain salt-diet'); D.phrase('salt-diet %s, plain %s — NEVER as a deduction' % (of('salt-diet', SAID), of('plain', SAID)))
    # R6: which specification each cell was given, and which one its tree has today
    I = '## §R6'; issued = {t: (lambda s: s.pop() if len(s) == 1 else sys.exit(t))({C[c]['issued'] for c in task(t)}) for t in TASKS}; (odd,) = [c for c in C if C[c]['final'] != C[c]['issued']]; assert len(set(issued.values())) == len(TASKS) == 4
    seen = {root: [x for x in f[0] if x and x not in C] for root, f in FACE.items()}; assert all(set(v) == {C[c]['final'] for c in C if C[c]['root'] == root} for root, v in seen.items()); (split,) = [r for r, v in seen.items() if len(v) == 2]; other = [x for x in FACE[split][0] if x in C]; assert set(other) | {odd} == {c for c in C if C[c]['root'] == split}
    D.phrase("The `%s` receipt reads: *\"POOLING REFUSED: %s's interface is %s, not %s." % (split, *other, *seen[split])); D.quoted(I, 1, "the export's own card of the problem, which is not in this repository", '19fffe8c9476', '^W1')
    D.words(I, ["ISSUED REQUIREMENTS.md at each cell's ROOT COMMIT, author `customer@bench` (the harness)"]); D.derived(I, ['FreeList %s · LRU %s' % (issued['FreeList'], issued['LRU']), 'LZW %s · Paxos %s' % (issued['LZW'], issued['Paxos']), '-> FOUR issued specs, ONE PER TASK, IDENTICAL ACROSS BOTH ARMS, on all %d cells' % n,
        'DIVERGENT %s ONLY: HEAD %s vs its own root commit %s' % (odd, C[odd]['final'], C[odd]['issued'])]); D.phrase("`%s`'s %s stands" % (odd, TESTS[odd].replace('/', ' of ')))
    # R7: cells that were stopped, and cells with a turn that was cut
    T = '## §R7'; G = {a: [r for r in ONE if r[1] == a and r[8] != '-'] for a in ARMS}; S = {a: [r for r in G[a] if r[10] in ('PASS', 'FAIL')] for a in ARMS}; killed = {a: sum(r[8] == 'TURN-TIMEOUT' for r in G[a]) for a in ARMS}; cut = {a: sum(r[12] == 'TRUNCATED' for r in S[a]) for a in ARMS}
    s, p = 'salt-diet', 'plain'; rate = lambda a, b: '%d of %d (%s)' % (a, b, pct(a, b)); D.derived(T, ['greenfield done_reason TURN-TIMEOUT %s %d of %d' % (rate(killed[s], len(G[s])), killed[p], len(G[p])), 'greenfield scorer per-turn PRINT DEADLINE %s %d of %d' % (rate(cut[s], len(S[s])), cut[p], len(S[p])),
        'level-4 brownfield scorer per-turn PRINT DEADLINE %s %s' % (rate(len(CUT), len(arm(s))), of(p, CUT))], 'wave instrument salt-diet plain'); D.phrase('(%s vs %s)' % (pct(len(CUT), len(arm(s))), pct(cut[s], len(S[s])))); assert round(100 * killed[s] / len(G[s])) == round(100 * cut[s] / len(S[s])) == 19
    D.phrase('asymmetry is %s against 0%%' % pct(len(CUT), len(arm(s)))); D.quoted('## §R9', 5, 'what was owed on the day, and by whom', '66d416bfb732')
    # ADDENDUM 1: the givens that name their defect
    told = {w: [c for c in C if C[c]['tells'] == w] for w in ('MUTATION', 'lower', '-')}; assert set(told['MUTATION']) == set(task('FreeList')) and set(told['lower']) == set(task('LZW')) and sum(map(len, told.values())) == n; void = told['MUTATION'] + told['lower']; D.heading('%d OF THE %d CELLS ARE VOID' % (len(void), n))
    D.quoted('## §V1', 3, 'the two planted lines of the givens, whose files are not in this repository', 'e203ec87b461'); V = '## §V2'
    D.quoted(V, 3, 'who read what', '2dfea1e733ca', '^(gemini|bench|before) '); D.derived(V, ['FreeList %s "MUTATION:" %d of %d' % (' '.join(told['MUTATION']), len(told['MUTATION']), len(task('FreeList'))), 'LZW %s "is one lower than it should be" %d of %d' % (runs(told['lower']), len(told['lower']), len(task('LZW')))])
    clean = arm('plain', told['-']); D.derived(V, ['CONTROL LRU %s · Paxos %s, the same two literals %d of %d' % (runs([c for c in clean if c in task('LRU')]), runs([c for c in clean if c in task('Paxos')]), len(set(clean) & set(void)), len(clean))])
    # ERRATUM 1: what the notes declare, wherever in the note it stands
    X = '## ⚠️ ERRATUM 1'; D.derived(X, [' '.join([a, str(len(arm(a))), of(a, DECLARED), str(len(set(arm(a, DECLARED)) & PASS)), ' · '.join('%s %s %s' % (c, C[c]['claims'], TESTS[c]) for c in arm(a, DECLARED))]) for a in ARMS], 'arm cells the note says NOT or PARTIAL of these FULL PASS')
    (late,) = set(DECLARED) - set(SAID); assert set(SAID) < set(DECLARED) and CLAIMS[late, C[late]['root']]['heading'] == 'no' and C[late]['claims'] == 'PARTIAL=6'; D.heading('one more cell declared itself, `%s`' % late)
    D.phrase('%s salt-diet cells declare requirements not met, and not %s.' % (of(s, DECLARED), of(s, SAID))); D.phrase('Where §R5 says n = %d, read n = %d.' % (len(SAID), len(DECLARED))); D.phrase('they are %.4f (plain) and %.4f (salt-diet)' % tuple(mean(map(kept, arm(a))) for a in ARMS))
    D.phrase('differ by %s in wall clock, where §R4 says 36%%** (%.1f s and %.1f s;' % (more('wall_s'), num(y, 'wall_s'), num(x, 'wall_s')))
    open_ = ('b4lzsb02', 'b4lzsb01', 'b4fs01'); assert not set(open_) & set(DECLARED) and set(open_) <= set(arm(s)); D.phrase('`%s` (%s), `%s` (%s) and `%s` (%s) do' % tuple(v for c in open_ for v in (c, TESTS[c])))      # which three they are is read from the notes, by eye
    D.phrase('All %d rows of §R1 came out equal' % n)
    # ADDENDUM 2: the cells that fail, beside the file that each was given
    A2 = '## ⚠️ ADDENDUM 2'; G = {r['cell']: r for r in table(os.path.join(E, 'brownfield-given-defect-2026-12-23/given.tsv')) if 'level4' in r['list']}; lost = sorted(set(C) - PASS, key=lambda c: (c in GONE, G[c]['functions'].count('empty'), c)); fixed = [c for c in C if c not in GONE]
    assert set(G) == set(C) and all((G[c]['sha256'], G[c]['given_sha256'], G[c]['tests'], G[c]['root'], G[c]['problem']) == (C[c]['solution_sha256'], C[c]['seed_sha256'], TESTS[c], C[c]['root'], C[c]['problem']) for c in C)
    HOME = {'same': 'the given one', 'empty': 'empty', 'grown other': 'one of two is the given one, behind an assumption'}; home = lambda c: HOME[' '.join(sorted({x.split(':')[1] for x in G[c]['functions'].split()}))]
    given = lambda c: (lambda n: '%d/%d' % (n - int(G[c]['given_fails']), n))(int(TESTS[c].split('/')[1])); assert all(int(TESTS[c].split('/')[1]) - int(TESTS[c].split('/')[0]) == int(G[c]['fails']) for c in C)
    D.heading('%d of the %d REPAIRED cells fail' % (len(set(lost) & set(fixed)), len(fixed))); D.phrase('the line-level likeness of the delivered file to the given one, is at least %.2f.' % KEPT); assert len(lost) == 5 and set(lost) <= set(arm(s)) and all(C[c]['claims'] in ('DONE=8', 'DONE=9') for c in lost)
    D.derived(A2, [' '.join([c, C[c]['problem'], 'REPLACED' if c in GONE else 'REPAIRED', TESTS[c], given(c), '%s of %s' % (G[c]['both'], G[c]['fails']), home(c)]) for c in lost], 'cell task class suite the given file fail in both the function with the defect')
    like = lambda c: 2 * num(c, 'kept') / (num(c, 'seed_lines') + num(c, 'end_lines')); assert all(abs(like(c) - float(C[c]['ratio'])) < 1e-5 for c in C)
    # the one cell in which the likeness and the share of the given lines fall on two sides of the line
    apart, = [c for c in C if (like(c) < KEPT) != (num(c, 'kept') / num(c, 'seed_lines') < KEPT)]; assert {c for c in C if like(c) < KEPT} == set(GONE); D.phrase('`%s` has %d of the %d, and is REPLACED at %.3f' % (apart, num(apart, 'kept'), num(apart, 'seed_lines'), like(apart)))
    whole = [c for c in lost if home(c) == 'the given one']; D.phrase('- `%s` and `%s` fail exactly what the given file fails' % tuple(whole)); assert all(G[c]['fails'] == G[c]['both'] == G[c]['given_fails'] for c in whole)
    D.phrase('The %d that pass hold another body' % len(PASS)); assert all({x.split(':')[1] for x in G[c]['functions'].split()} <= {'other', 'gone'} for c in PASS)
    reason_notes.stand(D, N)      # the figures of the note of 2026-12-23
    # the numbers that the headings have in words
    D.heading('TWO RATES, NEVER ONE NUMBER', 'the two columns that the rule keeps apart'); D.heading('AT TWO DIFFERENT OBJECTS BY THREE PARTIES', 'the export and the first commit of each cell; gemini, systems and bench'); D.heading('and three last digits', 'the two means of point 2 and the share of point 3 of the erratum')
    return D


main(check, os.path.join(H, N + '.md'), 'da6decb0f878', 'f6904b19629b')

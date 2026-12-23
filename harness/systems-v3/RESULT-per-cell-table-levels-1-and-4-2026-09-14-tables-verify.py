"""Both tables of RESULT-per-cell-table-levels-1-and-4-2026-09-14.md, line for line, its counts, its provenance, its two notes and ERRATUM 1. Level 4 from evidence/level4-cells-2026-12-23/, level 1 from
evidence/level1-cells-2026-12-23/: in each, cells.tsv (the cells' own receipts) and scores/ (the scorer's own output of the day). What other tracked tables say of the same cells has to agree: the two
stage-3 cell tables (tokens, turns, end, wall to the second), agy-steps-raw.tsv (tokens, wall, reason), and for the notes the evidence of 2026-11-15. See result_blocks.py for what this sees and what it does not.
The columns END, verdict and tests are the scorer's words as the table's program cut them: the end to six letters (PERSIS is PERSIST-FAILED or PERSIST-INDETERMINATE), of the first line for a cell that does not
speak of a cut turn its verdict and two words more. So `b4ps02` reads SELF-NOT and "the subject's" here, though the scorer's next line for it is PASS, 17/17.
Compared with nothing: the counts of commands of level 1 have one source, cells.tsv. Quoted: the reading rules but for two counts, and four lines of section T1 that hold no measurement.
usage, from any folder: python3 RESULT-per-cell-table-levels-1-and-4-2026-09-14-tables-verify.py [RESULT.md] [--selftest]"""
import collections, glob, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, keyed, main, table
N, E = 'RESULT-per-cell-table-levels-1-and-4-2026-09-14', os.path.join(H, '../../evidence')
ARMS, WORD = ('plain', 'salt-diet'), 'zero one two three four five six seven eight nine'.split(); big = '{:,}'.format
GROUPS = {4: ('level4-cells-2026-12-23', 'b4', {'freelist': 'FreeList', 'lru': 'LRU', 'lzw': 'LZW', 'paxos': 'Paxos'}), 1: ('level1-cells-2026-12-23', 's3', {'crc32': 'Crc32', 'freelist': 'FreeList', 'lru': 'LRU', 'paxos': 'Paxos'})}


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def level(k):
    """the cells of a level by name: each with its receipts' row, the words of its root, and the scorer's lines for it"""
    folder, stem, names = GROUPS[k]; C = keyed(table(os.path.join(E, folder, 'cells.tsv')), 'cell'); files = sorted(glob.glob(os.path.join(E, folder, 'scores/*.score.txt')))
    for c, r in C.items():
        m = re.fullmatch(r'cells-%s-([a-z0-9]+)-(plain|saltdiet)(?:-(.+))?' % stem, r['root']); r.update(task=names[m[1]], side=m[2].replace('saltdiet', 'salt-diet'), variant=m[3] or '-', score=[], receipt='(not in any score receipt)')
        assert r.get('fired') == 'no' or (r['arm'], r['problem']) == (r['side'], r['task']), c
    for path in files:
        root, body = os.path.basename(path).split('.')[0], read(path); rows = re.findall(r'^(%s\w+) +(SCORED|\(pending\)) +(\S+) +(\S+) +(.*)$' % stem, body, re.M); mine = {c for c in C if C[c]['root'] == root}
        assert mine and {r[0] for r in rows} == mine, root
        for c, what, end, word, rest in rows:
            assert (what == 'SCORED') == (C[c].get('fired') != 'no'), c
            if what == 'SCORED':
                C[c]['score'].append((end, word, rest)); C[c]['receipt'] = os.path.basename(path)
        ended = [c for c in mine if C[c]['score']]; cut = sum(any(w == 'TRUNCATED' for _, w, _ in C[c]['score']) for c in mine); out = [c for c in ended if any(w == 'NOT-LANDED' for _, w, _ in C[c]['score'])]
        full = sum(any(w == 'PASS' for _, w, _ in C[c]['score']) for c in mine); n = len(ended) - len(out)
        assert re.search(r'ENDED %d/%d · LANDED \d+ · SCORABLE %d · EXCLUDED 0 · UNFETCHED 0 · TRUNCATED %d · NOT-LANDED %d · FULL PASS %d of %d scored' % (len(ended), len(mine), n, cut, len(out), full, n), body), root
    assert len(files) == len({r['root'] for r in C.values() if r['score']}); return C


FOUR, ONE = level(4), level(1); RAN = {c: r for c, r in ONE.items() if r['fired'] == 'yes'}; assert {r['fired'] for r in ONE.values()} == {'yes', 'no'}
METERED = {**FOUR, **RAN}
for c, r in METERED.items():
    cut = [re.match(r'(\d+) turn\(s\) cut by the per-turn deadline', t)[1] for _, w, t in r['score'] if w == 'TRUNCATED']; r['cut'] = bool(cut)
    assert int(r['T']) == sum(int(r[k]) for k in ('input_tokens', 'cache_read_tokens', 'output_tokens')) and cut in ([], [r['print_timeouts']]) and r['model'] == r['served'], c
    for end, word, rest in r['score']:
        t = re.match(r'TESTS (\d+)/(\d+)$', rest); assert end == r['end'][:6] and bool(t) == (word in ('PASS', 'FAIL')) and (not t or (t[1] == t[2]) == (word == 'PASS')), c
# the client's line for a cut turn, and the scorer's word for it: they part where the scorer stops at NOT-LANDED
TOLD = {c for c, r in METERED.items() if int(r['print_timeouts'])}; UNSAID = sorted(c for c in TOLD if not METERED[c]['cut']); assert UNSAID and all(any(w == 'NOT-LANDED' for _, w, _ in METERED[c]['score']) for c in UNSAID)
# the same cells in the other tracked tables
STAGE = [r for f in ('RESULT-stage3-cells-2026-09-12.tsv', 'RESULT-stage3-ADDENDUM-B-cells-2026-09-29.tsv') for r in table(os.path.join(H, f)) if r['cell'] in ONE]; seen = set()
for r in STAGE:
    c = ONE[r['cell']]
    if r['end_marker'] == 'NEVER-FIRED':
        assert c['fired'] == 'no', r['cell']; continue
    seen.add(r['cell']); assert (r['T'], r['turns_sent'], r['done_reason'], r['end_marker'], r['landed'], r['trunc']) == tuple(c[k] for k in ('T', 'turns_sent', 'done_reason', 'end', 'landed', 'print_timeouts')) and int(r['wall_s']) == round(float(c['wall_s'])), r['cell']
STEPS = [r for r in table(os.path.join(E, 'v3-cost-tables-2026-09-28/agy-steps-raw.tsv')) if r['cell'] in METERED and r['phase'] == '1' and r['root'] == METERED[r['cell']]['root']]
for r in STEPS:
    assert (r['meter_T'], r['wall_s'], r['done_reason']) == tuple(METERED[r['cell']][k] for k in ('T', 'wall_s', 'done_reason')), r['cell']; seen.add(r['cell'])
assert seen >= set(RAN), 'a cell of level 1 that no other table has: %s' % sorted(set(RAN) - seen)
split = lambda C: [sum(r['side'] == a for r in C.values()) for a in ARMS]; cuts = lambda C: [sum(r['side'] == a and r['cut'] for r in C.values()) for a in ARMS]


def line(c, r):
    """the row of a cell"""
    ran = r in METERED.values(); left = ['`%s`' % c, r['side'], r['task'], r['variant']]
    if not ran:
        return '| ' + ' | '.join(left + ['-'] * 9 + ['`%s`' % r['receipt']]) + ' |'
    end, word, rest = next((x for x in r['score'] if x[1] != 'TRUNCATED'), ('-', '-', '-'))
    return '| ' + ' | '.join(left + [big(int(r['T'])), r['wall_s'], r['turns_sent'], r['commands_run'], r['done_reason'], end, word, ' '.join(rest.split()[:2]).replace('TESTS ', ''), 'TRUNCATED' if r['cut'] else '-', '`%s`' % r['receipt']]) + ' |'


def check(path):
    D = Doc(path); L = D.text.split('\n')      # under each table a rule stands close below the line of its receipts, which makes a heading of that line: these two, and no other
    D.fails = [f for f in D.fails if not ((m := re.fullmatch(r'line (\d+) is of a heading in a form that this check does not read: ---', f)) and re.fullmatch(r'Receipts: `~/[\w./-]+/`', L[int(m[1]) - 2]))]
    four, one, ran = len(FOUR), len(ONE), len(RAN); gone = {c: r for c, r in ONE.items() if c not in RAN}; (p, s), (p4, s4), (gp, gs) = split(RAN), split(FOUR), split(gone); (cp, cs), (cp4, cs4) = cuts(RAN), cuts(FOUR); assert cp == cp4 == 0
    order = lambda C: sorted(C, key=lambda c: (ARMS.index(C[c]['side']), c)); head = ['| cell | arm | problem | variant | T (tokens) | wall_s | turns | commands | done_reason | end | verdict | tests | TRUNCATED | source receipt |', '|' + '---|' * 14]
    D.heading('LEVELS 1 AND 4'); D.heading('BROWNFIELD: %d CELLS' % four); D.heading('GREENFIELD: %d CELL DIRECTORIES, %d METERED' % (one, ran))
    D.derived('### LEVEL 4', [line(c, FOUR[c]) for c in order(FOUR)], head); D.derived('### LEVEL 1', [line(c, ONE[c]) for c in order(ONE)], head)
    # the reading rules: two of them count
    R = 'THE READING RULES'; D.derived(R, ["4 AN UNMETERED CELL IS NOT AN ABSENT ONE. Level 1's %s unmetered directories are listed as rows" % WORD[len(gone)], 'in level 4 %s cells do exactly that.' % WORD[sum(r['cut'] and r['done_reason'] == 'LANDED' for r in FOUR.values())]])
    D.quoted(R, 13, 'the rules by which the tables are to be read; they hold no count', '9350dd6be621')
    Z = '## §T0'; D.derived(Z, ['LEVEL 1 (P1 greenfield) %d cell DIRECTORIES · %d METERED · %d UNMETERED' % (one, ran, len(gone)), 'metered by arm: plain %d · salt-diet %d' % (p, s), 'TRUNCATED: %d (all salt-diet; %d of the plain cells)' % (cs, cp),
        'LEVEL 4 (brownfield) %d cells · %d metered · %d unmetered' % (four, four, 0), 'by arm: plain %d · salt-diet %d' % (p4, s4), 'TRUNCATED: %d (all salt-diet; %d of the plain cells)' % (cs4, cp4)])
    D.phrase('There are %d DIRECTORIES and %d METERED CELLS.**' % (one, ran)); D.phrase('The %d is right about cells and wrong about dirs — and %d is also' % (ran, ran)); D.phrase('**All %d rows are below.**' % one)
    D.phrase('(`plain n=%d · salt-diet n=%d`)' % (p, s)); D.phrase('reproduces §L0\'s `plain %d / salt-diet %d` independently' % (p, s)); freeze = re.sub(' +', ' ', read(os.path.join(H, 'AMENDMENT-gemini-brownfield-level4-2026-09-13.md')))
    assert 'plain n=%d ' % p in freeze and 'salt-diet n=%d ' % s in freeze; D.phrase('The %s unmetered cells never produced a meter or a turnloop file; %s are plain and %s is salt-diet' % (WORD[len(gone)], WORD[gp], WORD[gs]))
    # T1: where it comes from
    P = '## §T1'; sha, = {r['export'] for r in FOUR.values()}; model, = {r['model'] for r in METERED.values()}; D.derived(P, ['level 4 export_sha %s (all %d, one sha)' % (sha, four), 'client agy · vendor google · %s (both levels)' % model])
    D.quoted(P, 7, 'the names of the receipts and of the result of record, and the day of the scoring', 'ba2920d33644'); t = FOUR['b4lzs01']; D.phrase("level 4's `b4lzs01` reproduces the §L7 tripwire's banked `T=%s · wall %s · commands %s`" % (big(int(t['T'])), t['wall_s'], t['commands_run']))
    D.phrase('per-receipt as %d + %d = %d.' % (cs, cs4, cs + cs4))
    # the note of 2026-11-15 and the note on it
    X = os.path.join(E, 'o37-agy-tmpclaude-2026-11-15'); hits = {(a[0], a[1]): a[2] for a in (l.split('\t') for l in read(os.path.join(X, 'result-files-map.tsv')).split('\n')) if len(a) > 3 and N in a[3]}
    assert all(METERED[c]['root'] == root and METERED[c]['side'].startswith(arm) for (root, c), arm in hits.items()); by = collections.Counter(hits.values()); join = table(os.path.join(X, 'cellmap-join.tsv')); k = lambda a, st: sum(r['arm'] == a and r['state'] in st for r in join)
    rows = {a: sum(r['arm'] == a for r in join) for a in ARMS}; cells = {a: sum(r['arm'] == a and r['cell'] != '-' for r in join) for a in ARMS}; sh, sa, ph = k(ARMS[1], ['HIT']), k(ARMS[1], ['HIT', 'HIT-AMBIG']), k(ARMS[0], ['HIT'])
    n, of = map(int, re.search(r'\((\d+) of the run box\'s (\d+) srt turn-loop env files', ' '.join(read(os.path.join(X, 'README.md')).split())).groups()); D.phrase("%d of the run box's %d agy srt turn-loop env files omit" % (n, of))
    D.phrase('Cells this file names that print the failure: %d plain and %d salt-diet' % (by['plain'], by['salt'])); D.phrase('**salt-diet %d of %d (%d counting two ambiguous ids), plain %d of %d.**' % (sh, rows[ARMS[1]], sa, ph, rows[ARMS[0]])); assert sa - sh == 2
    D.phrase('**salt-diet %d of %d cells of record (%d counting the ambiguous ids), plain %d of %d.**' % (sh, cells[ARMS[1]], sa, ph, cells[ARMS[0]])); D.phrase('The %d and %d are rows of the join table, and %d of those rows' % (rows[ARMS[1]], rows[ARMS[0]], sum(rows.values()) - sum(cells.values())))
    # ERRATUM 1
    held = [r for r in table(os.path.join(E, 'agy-held-turns-2026-12-23/turns.tsv')) if r['cell'] in RAN and r['root'] == RAN[r['cell']]['root']]; limit = {r['cell'] for r in held if 1800 <= float(r['turn_s']) < 1802}; told = {c for c in TOLD if c in RAN}
    assert told <= limit and {RAN[c]['side'] for c in limit | told} == {'salt-diet'} and [c for c in UNSAID] == ['s3ft03']; D.phrase('with `%s` they are %d, and %d + %d = %d.**' % (UNSAID[0], len(told), len(told), cs4, len(told) + cs4))
    D.phrase('in %d of the %d cells of level 1 that' % (len(limit), len({r['cell'] for r in held}))); D.phrase('all salt-diet, and the client wrote its line for %d of them.' % len(told))
    lost = [c for c, r in RAN.items() if r['landed'] != 'True']; assert {RAN[c]['side'] for c in lost} == {'salt-diet'}; D.phrase('true of the %d cells that ran and did not land' % len(lost)); D.phrase('Of the %d that never fired %d are plain' % (len(gone), gp))
    two = FOUR['b4ps02']['score']; assert [w for _, w, _ in two] == ['SELF-NOT', 'PASS']; D.phrase('the verdict of the suite: PASS, %s, and' % two[1][2].split()[1]); assert [w for _, w, _ in FOUR['b4lzs01']['score']] == ['TRUNCATED', 'PASS']; D.phrase('`b4lzs01` did too, and its row says PASS'); assert 's3ft02' in lost; D.phrase('ended %s of the %d that ran' % (WORD[len(lost) - 1], len(lost))); return D


main(check, os.path.join(H, N + '.md'), '803996b9659f', '07798de42d43')

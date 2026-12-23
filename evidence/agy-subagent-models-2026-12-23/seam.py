#!/usr/bin/env python3
"""seam.py [--check | --selftest | --text]: the Gemini cells of the matrix whose sub-agents ran on another model name than the cell itself, and the three tables without the eight of them where it was the other model.

models.tsv and calls.tsv are read_models.py's, from the run box. A sub-agent is OFF when its label is not the label of the main conversation of its own phase; it is on the OTHER MODEL when the one label is of the Pro family and the
other of the Flash family. The three instruments of record (tables_v2.py with the sub-agent list of ../agy-meter-tail-2026-12-23, tables_v3.py, tables_correctness_v3.py) run on their maps of record and on the same maps without the
eight, and once more from the state that census ADDENDUM 52 ruled (without the WEB-SERVED and the CONTENT cells). recut_diff.py of 2026-11-20 prints the rows that differ. No instrument is changed.

  seam.py             writes cells.tsv and the six *-moved*.txt beside itself
  seam.py --text      prints the census addendum and the notes, each figure from the tables
  seam.py --check     1 unless the files come out again, models.tsv has the tokens of ../agy-meter-tail-2026-12-23/requests.tsv in each phase, and the addendum and each note stand in their files word for word
  seam.py --selftest  a label, a token, a row, a call, a file or a word of the text changed: each has to be red; and the self-test of read_models.py"""
import collections, csv, io, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'agy-meter-tail-2026-12-23')); import recut as r
V3, EV, PRO, FLASH = r.V3, r.EV, r.PRO, r.FLASH; NAME = {PRO: 'Pro', FLASH: 'Flash'}; CMAP = os.path.join(V3, 'CELLMAP-correctness-tables-v3-2026-10-01.tsv'); family = lambda s: 'pro' if 'pro' in s else 'flash'; big = r.big; PALE = ('none', 'statement', 'spec-change')
TOOLS = {'descriptive-v2-O57': ('tables_v2.py', r.MAP, ('--add-T', os.path.join(r.HERE, 'addT.tsv'))), 'cost-v3': ('tables_v3.py', r.MAP, ('--ev', os.path.join(EV, 'v3-cost-tables-2026-09-28'))), 'correctness-v3': ('tables_correctness_v3.py', CMAP, ())}
MADE = ['cells.tsv'] + ['%s-moved%s.txt' % (t, x) for t in TOOLS for x in ('', '-vs-ruled')]; CENSUS = 'CENSUS-full-matrix-2026-09-14.md'; HEAD = '# ⚖️ ADDENDUM 59 — '
LEVELS = {'1': ('s3', 'AMENDMENT-gemini-greenfield-wave-2026-09-13.md', '§G5'), '4': ('b4', 'AMENDMENT-gemini-brownfield-level4-2026-09-13.md', '§L6'), '5': ('l5', 'AMENDMENT-gemini-flash-level5-2026-09-14.md', '§F5'),
          '6': ('l6', 'AMENDMENT-gemini-level6-2026-09-16.md', '§H6'), '7': ('l7', 'AMENDMENT-gemini-level7-2026-09-16.md', '§K7'), '8': ('l8', 'AMENDMENT-gemini-level8-2026-09-16.md', '§M8')}
SAID = {'RESULT-p1-greenfield-2026-09-13.md': ('1', 'section 1, "ZERO substitution"'), 'RESULT-gemini-brownfield-level4-2026-09-14.md': ('4', 'the line "model_requested = model_served"'), 'RESULT-gemini-flash-level5-2026-09-15.md': ('5', 'section 1, "ZERO substitutions"'),
        'RESULT-gemini-level6-2026-09-17.md': ('6', 'the model of its cells'), 'RESULT-gemini-level7-2026-09-19.md': ('7', 'the served model in the list of voids'), 'RESULT-gemini-level8-chainF-2026-09-24.md': ('8', '"One served model per leg"')}
TABLES = {'RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md': 'descriptive-v2-O57', 'RESULT-cost-tables-v3-2026-09-29.md': 'cost-v3', 'RESULT-correctness-tables-v3-2026-10-01.md': 'correctness-v3'}


def ran(tool, text, made={}):
    if (tool, text) not in made:
        prog, _, extra = TOOLS[tool]
        with tempfile.TemporaryDirectory() as d:
            m, out = os.path.join(d, 'map.tsv'), os.path.join(d, 'out.md'); open(m, 'w', encoding='utf-8').write(text); p = subprocess.run([sys.executable, '-B', prog, '--map', m, *extra, '--out', out], cwd=V3, capture_output=True, text=True)
            if not os.path.exists(out): raise SystemExit('%s ended %d: %s' % (prog, p.returncode, p.stderr[-600:]))      # 1 is the instruments' own word for an unmeasured condition
            made[tool, text] = re.sub(r'from (the cell map )?`[^`]*map\.tsv`', 'from the map', r.read(out))
    return made[tool, text]


def moved(tool, old, new):
    with tempfile.TemporaryDirectory() as d:
        for n, t in (('old.md', old), ('new.md', new)): open(os.path.join(d, n), 'w', encoding='utf-8').write(t)
        return subprocess.run([sys.executable, '-I', '-B', os.path.join(r.WEB, 'recut', 'recut_diff.py'), d + '/old.md', d + '/new.md', tool], capture_output=True, text=True, check=True).stdout


def less(text, out):
    lines = text.split('\n'); at = lines[0].split('\t').index('cell'); return '\n'.join('#EXCLUDED-BY-RECORD ' + l if l and l[0] != '#' and l.split('\t')[at] in out else l for l in lines)


def table(text, title):
    """(model, problem) -> the other fields, Gemini rows of the table under this heading"""
    part = text[text.index('\n' + title) + 1:]; part = part[:re.search(r'\n#|$', part[5:]).start() + 5]; return {tuple(f[:2]): f[2:] for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in part.split('\n') if l.startswith('| gemini'))}


def compute(C, A, R):
    """(the files, file -> the text it has to hold, complaints)"""
    M = {x['cell']: x for x in r.rows(r.read(r.MAP))}; bad = []; n = lambda x, k: int(x[k]); tok = lambda x: n(x, 'input') + n(x, 'cache_read') + n(x, 'output')
    main, subs = collections.defaultdict(set), [c for c in C if c['role'] == 'sub' and c['label'] != '-']
    for c in C:
        if c['role'] == 'main' and c['label'] != '-': main[c['cell'], c['phase']].add(c['label'])
    phase = collections.defaultdict(lambda: [0, 0])
    for c in C: phase[c['cell'], c['phase']][c['role'] == 'sub'] += tok(c)
    if {(x['cell'], x['phase']): [n(x, 'meter_T') + r.num(x, 'after_T'), n(x, 'sub_T')] for x in R} != dict(phase): bad.append('models.tsv has other phases or tokens than requests.tsv')
    cells = sorted({c['cell'] for c in C}); own = {m: {l for (c, _), s in main.items() if M[c]['model'] == m for l in s} for m in (PRO, FLASH)}; assert set(main) == set(phase) and all(len(s) == 1 for s in main.values()) and all(len(s) == 1 and family(m) == family(*s) for m, s in own.items()), 'row 1 of the void list: a main conversation on another name'
    home = lambda c: next(iter(main[c['cell'], c['phase']])); offs = [c for c in subs if c['label'] != home(c)]; off = {c['cell'] for c in offs}; pair = {c['cell'] for c in offs if family(c['label']) != family(home(c))}; stay = off - pair
    want = collections.defaultdict(list); turns = {'inherit': None, '-': None}
    for a in A: want[a['cell'], a['phase'], a['sub']].append(a['model'])
    asks = {c['label']: w for c in offs for w in want[c['cell'], c['phase'], c['conversation']] if family(w) == family(c['label']) and w not in ('?', 'inherit', '-')}; gives = lambda w, c: home(c) if w in turns else next((l for l, x in asks.items() if x == w), None); one = [c for c in subs if len(set(want[c['cell'], c['phase'], c['conversation']])) == 1]
    fits = lambda c: c['label'] in {gives(w, c) for w in want[c['cell'], c['phase'], c['conversation']]}
    if not all(map(fits, subs)): bad.append('a sub-agent on another name than any call asked for: ' + ', '.join(c['cell'] for c in subs if not fits(c)))
    per = ran('correctness-v3', r.read(CMAP)); V = {f[5]: f[6] for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in per[per.index('\n## Per-cell verdicts'):].split('\n') if l.startswith('| gemini'))}
    cond = lambda c: '%s, %s %s%s' % (NAME[M[c]['model']], M[c]['problem'], M[c]['field'], '' if M[c]['extras'] == 'none' else ', ' + M[c]['extras']); key = lambda c: (M[c]['model'], M[c]['problem'], M[c]['field'], M[c]['arm'], M[c]['extras'])
    P = collections.defaultdict(set); [P[key(c)].add(c) for c in cells]; F = io.StringIO(); w = csv.writer(F, delimiter='\t', lineterminator='\n'); w.writerow('cell model problem field arm extras flag verdict own_label sub_label conversations tokens'.split())
    for c in sorted(off):
        for l in sorted({x['label'] for x in subs if x['cell'] == c}): q = [x for x in subs if x['cell'] == c and x['label'] == l]; w.writerow((c,) + key(c) + ('MODEL-SEAM' if c in pair else 'OTHER-SETTING', V[c], *own[M[c]['model']], l, len(q), sum(map(tok, q))))
    files = {'cells.tsv': F.getvalue()}; T = {}
    for t, (_, mp, _) in TOOLS.items():
        rec = r.read(mp); rul = r.ruled_map(rec); T[t] = {b: [ran(t, less(x, o)) for o in (set(), pair, off)] for b, x in (('', rec), ('-vs-ruled', rul))}
        for b in T[t]: files['%s-moved%s.txt' % (t, b)] = moved(t, *T[t][b][:2])
    D = {k: {b: [table(x, h) for x in T[t][b]] for b in T[t]} for k, (t, h) in {'T4': ('descriptive-v2-O57', '## T4 '), 'T4 brownfield': ('descriptive-v2-O57', '### brownfield ratios'), '$4': ('cost-v3', '## $4 '), '$ brownfield': ('cost-v3', '### $ brownfield'),
         'W4': ('cost-v3', '## W4 '), 'W brownfield': ('cost-v3', '### W brownfield')}.items()}; seen = collections.Counter()
    for k, by in D.items():
        for b, (o, a, z) in by.items():
            for x in o:
                for i, v in enumerate(o[x]):
                    s = r.sign(v); seen[k, b] += s is not None; assert s in (None, True) and (s is None or r.sign(a[x][i]) is True), 'a sign turned or was lost without the eight: %s %s' % (k, x); assert r.sign(z[x][i]) in (None, True), 'a sign turned without the fifty'
    for h in ('## P4 ', '### Brownfield signs'):
        for b in ('', '-vs-ruled'): o, a, _ = (table(x, h) for x in T['correctness-v3'][b]); assert o == a, 'a sign of the correctness table moved'
    empty = [k for k, v in P.items() if v <= off]; assert {k[3] for k in empty} == {'salt-diet'} and not any(v <= pair for v in P.values())
    num = lambda k: r.WORD[k] if k < len(r.WORD) else str(k); arm = lambda m, a, s: sum(M[c]['model'] == m and M[c]['arm'] == a for c in s); hit = sorted({key(c) for c in pair}, key=lambda k: (k[0], k[2], PALE.index(k[4]), k[1])); salt = sum(M[c]['arm'] == 'salt-diet' for c in off); at = V.get
    where = {'greenfield': [('T4', '$4', 'W4'), PALE], 'brownfield': [('T4 brownfield', '$ brownfield', 'W brownfield'), PALE[:2]]}; H = {'P1': '## P1 ', 'P2': '## P2 ', 'P3': '## P3 '}
    def ratio(k): (cols, treat), i = where[k[2]], PALE.index(k[4]); return [' → '.join(D[c][''][j][k[0], k[1]][i] for j in (0, 1)) for c in cols]
    def count(k): h = 'P2' if k[2] == 'brownfield' else 'P3' if k[4] == 'spec-change' else 'P1'; i = 1 + 2 * (k[4] == 'statement'); return ' → '.join(table(x, H[h])[k[0], k[1]][i].replace(' / ', ' of ') for x in T['correctness-v3'][''][:2])
    helpers = lambda c: '; '.join('%d on `%s` (%s tokens)' % (len(q), l, big(sum(map(tok, q)))) for l in sorted({x['label'] for x in offs if x['cell'] == c}) for q in [[x for x in offs if x['cell'] == c and x['label'] == l]]); group = collections.defaultdict(list); [group[M[c]['arm'], cond(c)].append(c) for c in sorted(stay)]
    v = collections.Counter(map(at, pair)); lows = [k for k in hit for a, b in [ratio(k)[0].split(' → ')] if float(a.strip('≥ ')) > float(b.strip('≥ '))]; assert sorted(k[1] for k in lows) == ['FreeList'] + ['LZW'] * 4 and {k[1] for k in hit if k not in lows} == {'Paxos'}
    wall = {f[5]: f[7] for f in ([x.strip() for x in l.strip().strip('|').split('|')] for l in T['cost-v3'][''][1].split('\n') if l.startswith('| %s | LZW | greenfield | salt-diet | none |' % FLASH))}; slow = max(wall, key=lambda c: float(wall[c].strip('≥ '))); assert len(wall) == 2 and float(wall[slow].strip('≥ ')) > 20000
    ruled_out = {l.split('\t')[6] for l in r.ruled_map(r.read(r.MAP)).split('\n') if l.startswith('#EXCLUDED-BY-RECORD ')}; both = sorted(off & ruled_out); assert not pair & ruled_out
    share = lambda m: 100 * sum(tok(c) for c in offs if M[c['cell']]['model'] == m and M[c['cell']]['arm'] == 'salt-diet') / sum(tok(c) for c in subs if M[c['cell']]['model'] == m and M[c['cell']]['arm'] == 'salt-diet')
    text = '''%s**O37: IN %d OF THE %d GEMINI CELLS OF THE MATRIX, SUB-AGENTS RAN UNDER ANOTHER MODEL NAME THAN THE CELL. IN %d IT WAS THE OTHER MODEL OF THE PAIR: THOSE LEAVE EVERY COMPARISON (MODEL-SEAM). THE OTHER %d STAY, NAMED. NO COUNT MOVES; NOTHING IS VOIDED.**
## gemini, 2026-12-23, on the lead's ruling of the same day. Source: `evidence/agy-subagent-models-2026-12-23/` (README, the tables, the programs; `seam.py --check`). No model call.

## §BF1 · WHAT NOBODY HAD LOOKED AT
Each of the six Gemini amendments voids a cell whose served model is not the condition's: row 1 of its list. **Row 1 was read of the main conversation only.** It had not been asked of the sub-agents. O57 had counted their tokens and not their names.
The client writes the name of the model beside each request. In all %d phases of record the main conversation ran under one name, `%s` in the Pro cells and `%s` in the Flash cells. So row 1 voids nothing.
%d sub-agents answered at least once, in %d cells. %d of them ran under another name than the conversation that had started the cell, and those stand in %d cells:

| model | arm | cells of record | with sub-agents | under another name | on the other model |
|---|---|---|---|---|---|
%s

**%d of the %d are salt-diet cells, so this is no neutral fact.** Of the tokens of sub-agents in the salt-diet arm, %.1f %% ran under another name in the Pro cells and %.1f %% in the Flash cells.
**The subject chooses.** The client's tool `invoke_subagent` has an argument `Model`. %s, in the cells of either model, and `inherit` or no word gave the cell's own name.
For %d of the %d sub-agents the transcript shows one call that started them, and each ran under the name that it asked for. For the other %d it shows more than one, and one of those asked for that name.

## §BF2 · THE RULE
No cell is voided. A condition's model is the HEAD model (ADDENDUM 13 §S2). The lead ruled on 2026-11-19, for four cells of block TA that had Claude workers, that such a cell stays a cell of record, is flagged MODEL-SEAM, and leaves every comparison that is read as what one model did.
**The same rule holds for these %d, in both directions,** Pro helped by Flash and Flash helped by Pro, because nobody can show whose work the solution is:

| cell | condition (all salt-diet) | verdict of record | sub-agents under another name |
|---|---|---|---|
%s

**The other %d stay in every comparison, and are named here.** Their sub-agents ran on the same model of the pair under another name: `gemini-3.1-pro-low` in the Pro cells, by its name the low setting, and `gemini-3.8-flash-tiered` in the Flash cells, whose name does not say its setting.
%s
Without all %d, %s conditions would have no cell, all of them salt-diet: %s.

## §BF3 · WHAT MOVES WITHOUT THE %d
The tables of record stay as they are printed. The three instruments of record ran again without the %d. **No sign turns and none is lost:** not in tokens, dollars or wall time, greenfield or brownfield, and not in the correctness table (P4). The same holds from the state that ADDENDUM 52 ruled.
Salt-diet ÷ plain, before → without them, and the full passes of the salt-diet condition:

| condition | tokens | dollars | wall time | full passes |
|---|---|---|---|---|
%s

- **In %s of the %s conditions the token ratio that is printed is lower without the cells that leave,** the four LZW ones and FreeList, and in the two Paxos ones it is higher. A figure with ≥ is a bound, and the true ratio can be higher.
- %s of the %d passed, %s failed and %s was cut off, so %s passes leave the salt-diet arm. No plain cell leaves.
- A ratio with one or two cells behind it is a weaker figure than the one it replaces. Flash Paxos spec-change has one cell left.
- The dollars are of the main conversations: no sub-agent has been priced. The wall time of Flash LZW rests on two cells now, and one of them (`%s`) ran for %s s.
- **Without all %d no sign turns either.** Where a condition is empty there is no ratio.

## §BF4 · WHAT THIS ADDENDUM DOES NOT ESTABLISH
No direction is claimed. A lower setting can cost quality and can save tokens, and neither was measured. The name is the client's own word, and there is no second source for it. One of the %d (`%s`) had left the comparisons already, under ADDENDUM %s.
The later Gemini blocks (NA, NCA, WA, WCA, TA, TWA, ZF and neon) are not in this table; an addendum for them follows. **The pilot's line is unchanged: DONE 181 · OWED 0 · BLOCKED 0 · INEXPR 16 · DECLARED 3 = 200.**
''' % (HEAD, len(off), len(cells), len(pair), len(stay), len(phase), *own[PRO], *own[FLASH], len(subs), len({c['cell'] for c in subs}), len(offs), len(off),
       '\n'.join('| `%s` | %s | %d | %d | %d | %d |' % (m, a, arm(m, a, cells), arm(m, a, {c['cell'] for c in subs}), arm(m, a, off), arm(m, a, pair)) for m in (PRO, FLASH) for a in ('plain', 'salt-diet')), salt, len(off), share(PRO), share(FLASH),
       ' and '.join('`%s` gave `%s`' % (x, l) for l, x in sorted(asks.items())), len(one), len(subs), len(subs) - len(one), len(pair),
       '\n'.join('| `%s` | %s | %s | %s |' % (c, cond(c), {'PASS': 'pass', 'FAIL': 'fail', 'CENSORED': 'cut off at a deadline'}[at(c)], helpers(c)) for c in sorted(pair)), len(stay),
       '\n'.join('- %s%s: %s' % (k[1], ' (**plain**)' if k[0] == 'plain' else '', r.tick(g)) for k, g in sorted(group.items(), key=lambda x: (x[0][0] != 'plain', x[0][1]))), len(off), num(len(empty)), '; '.join(sorted(cond(min(P[k])) for k in empty)), len(pair), len(pair),
       '\n'.join('| %s | %s | %s |' % (cond(min(P[k])), ' | '.join(ratio(k)), count(k)) for k in hit), num(len(lows)), num(len(hit)), num(v['PASS']).capitalize(), len(pair), num(v['FAIL']), num(v['CENSORED']), num(v['PASS']), slow, wall[slow], len(off), len(stay), both[0], '52' if both[0] in r.read(r.CONTENT).split() else '47'); assert len(both) == 1 and len(P[hit[-1]] - pair) == 1 and hit[-1][:2] == (FLASH, 'Paxos') and {c['label'] for c in offs if c['cell'] in stay} == set(asks)
    say = {CENSUS: text}; mine = lambda l, s: sorted(c for c in s if c.startswith(LEVELS[l][0]))
    def words(l): a, b = mine(l, off), mine(l, pair); return 'In %d of the %d cells of record of this level sub-agents, which the subject had started, ran under another model name than the cell, and %s' % (len(a), len(mine(l, cells)), 'in none of them on the other model of the pair. They stay in every comparison.' if not b else 'in %s of those on the other model of the pair (%s). By the lead\'s ruling those are flagged MODEL-SEAM and leave every comparison; the others stay.' % (num(len(b)), r.tick(b)))
    for l, (_, f, s) in LEVELS.items(): say[f] = '## NOTE (2026-12-23, gemini) on row 1 of %s, the served model — appended; nothing registered moves\nRow 1 was read of the main conversation of each cell, and there it holds for all of them. It had not been asked of the sub-agents. %s No cell is void. `%s`, ADDENDUM 59, has the cells and the rule.\n' % (s, words(l), CENSUS) + ('ADDENDUM 4\'s heading, "one model, asserted at the object", is to be read the same way.\n' if l == '5' else '')
    for f, (l, q) in SAID.items(): say[f] = '## NOTE (2026-12-23, gemini) on %s — appended; no figure above moves\nWhat is said of the model holds for the main conversation of each cell. It had not been asked of the sub-agents. %s No cell is void and no verdict moves. `%s`, ADDENDUM 59, has the cells and the rule.\n' % (q, words(l), CENSUS)
    for f, t in TABLES.items(): say[f] = '## NOTE (2026-12-23, gemini) on the MODEL-SEAM cells, whose sub-agents ran on the other model — appended; the tables above stay as they are printed\n%s are flagged MODEL-SEAM and leave every comparison (`%s`, ADDENDUM 59). Without them no sign of these tables turns and none is lost. The rows that move are in `evidence/agy-subagent-models-2026-12-23/%s-moved.txt`, and in `%s-moved-vs-ruled.txt` from the state of ADDENDUM 52.\n' % (r.tick(sorted(pair)), CENSUS, t, t)
    return files, say, bad


def check(C, A, R, files, docs):
    made, say, bad = compute(C, A, R); return bad + ['%s does not come out again' % f for f in MADE if made[f] != files[f]] + ['%s does not hold its text once, word for word' % f for f, t in say.items() if docs[f].count('\n' + t) != 1]


def main(a):
    C, A, R = (r.rows(r.read(p)) for p in (HERE + '/models.tsv', HERE + '/calls.tsv', os.path.join(r.HERE, 'requests.tsv')))
    if a == ['--text']: print('\n'.join('=== %s\n%s' % x for x in compute(C, A, R)[1].items())); return 0
    if not a:
        made, _, bad = compute(C, A, R); [open(os.path.join(HERE, f), 'w', encoding='utf-8').write(t) for f, t in made.items()]; print('\n'.join(bad) or 'written: ' + ', '.join(made)); return bool(bad)
    if a not in (['--check'], ['--selftest']): print(__doc__); return 2
    files = {f: r.read(HERE, f) for f in MADE}; docs = {f: r.read(V3, f) for f in [CENSUS] + [x[1] for x in LEVELS.values()] + list(SAID) + list(TABLES)}; bad = check(C, A, R, files, docs)
    if a == ['--check']: print('\n'.join(bad) or 'the cells, the moved rows, the addendum and its %d notes come out again' % (len(docs) - 1)); return bool(bad)
    pool = ThreadPoolExecutor(4); jobs = []; say = compute(C, A, R)[1]; alter = lambda X, i, **k: X[:i] + [dict(X[i], **k)] + X[i + 1:]
    def planted(what, why='', **k):
        try: seen = check(**dict(dict(C=C, A=A, R=R, files=files, docs=docs), **k))
        except (Exception, SystemExit) as e: seen = ['it died: %s' % e]
        return None if any(why in s for s in seen) else 'NOT seen%s: %s' % (' for its own reason' if seen else '', what)
    plant = lambda *a, **k: jobs.append(pool.submit(planted, *a, **k)); subs = [i for i, c in enumerate(C) if c['role'] == 'sub' and c['label'] != '-']; heads = [i for i, c in enumerate(C) if c['role'] == 'main' and c['label'] != '-']; swap = {'gemini-3.8-flash': 'gemini-3.1-pro-low'}
    for i in subs[::6]: plant('another label in ' + C[i]['cell'], C=alter(C, i, label=swap.get(C[i]['label'], 'gemini-3.8-flash')))
    for i in heads[::40]: plant('another main label in ' + C[i]['cell'], C=alter(C, i, label=swap.get(C[i]['label'], 'gemini-3.8-flash')), why='row 1')
    for i in (subs + heads)[::40]: plant('a token more in ' + C[i]['cell'], C=alter(C, i, output=str(int(C[i]['output']) + 1)), why='requests.tsv')
    plant('a conversation less', C=C[:subs[5]] + C[subs[5] + 1:]); plant('a phase less', C=[c for c in C if c['cell'] != 's3cp01']); plant('a sub-agent called the main one', C=alter(C, subs[3], role='main'))
    lone = [i for i, x in enumerate(A) if x['model'] in ('pro', 'flash', 'inherit') and x['sub'] != '-' and sum((y['cell'], y['phase'], y['sub']) == (x['cell'], x['phase'], x['sub']) for y in A) == 1]
    for i in lone[::25]: plant('another model asked for in ' + A[i]['cell'], A=alter(A, i, model='pro' if A[i]['model'] != 'pro' else 'inherit'))
    for f in MADE: plant('a digit of ' + f, files=dict(files, **{f: re.sub(r'\d(?=\D*\Z)', lambda m: str((int(m[0]) + 1) % 10), files[f], count=1)}), why=f)
    for f, t in say.items():
        for m in list(re.finditer(r'\d+(?=\D)', t))[::9 if f == CENSUS else 3]: plant('%s: a figure at %d' % (f, m.start()), docs=dict(docs, **{f: docs[f].replace(t, t[:m.start()] + str(int(m[0]) + 1) + t[m.end():])}), why=f)
        plant(f + ': its text is not there', docs=dict(docs, **{f: docs[f].replace(t, '')}), why=f); plant(f + ': its text stands twice', docs=dict(docs, **{f: docs[f] + '\n' + t}), why=f)
    missed = bad + [x for x in (j.result() for j in jobs) if x]; p = subprocess.run([sys.executable, '-B', HERE + '/read_models.py', '--selftest'], capture_output=True, text=True); missed += [p.stdout + p.stderr] * (p.returncode != 0)
    print('self-test: %d changes, not as they should be: %s' % (len(jobs) + 1, '\n'.join(missed) or 'none')); return bool(missed) or len(jobs) < 120


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

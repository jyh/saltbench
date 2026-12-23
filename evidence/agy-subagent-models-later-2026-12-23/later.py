#!/usr/bin/env python3
"""later.py [--check | --selftest | --text]: the sub-agents of the later Gemini blocks (NA, WA, TA, NCA, WCA, TWA, ZF, O109's neon) that ran under another model name than their cell.

  later.py             writes places.tsv, moved.txt and predictions.txt beside itself
  later.py --text      prints census ADDENDUM 60 and the notes, each figure from the tables
  later.py --check     1 unless the three files come out again, the controls hold, and the addendum and each note stand in their file once, word for word
  later.py --selftest  a label, a cell, a verdict, a file or a figure of a text changed: each has to be red

THE RULE is the lead's (2026-12-23), the one of census ADDENDUM 59: a cell with a sub-agent on ANOTHER MODEL stays a cell of record, is flagged MODEL-SEAM and leaves every comparison; a sub-agent of the cell's own model under
another name is only named. The registered figure of a block stays as it is printed; the figure without the flagged cells stands beside it and was found afterwards.
HOW THE LINES ARE MADE. The generators of record run unchanged over a folder of links in which ONE input says that the cell leaves. THE CONTROL: with the input as it is, each line that they print stands in the block's RESULT.
No generator sees a home folder, so a clone gives what the author's box gives. Neon's score receipts are in the repository. Those of NCA and WCA are not: there the block's own cells.tsv stands in for them, and its whole table has to come out again.
models.tsv and calls.tsv were read on the run box by ../agy-subagent-models-2026-12-23/read_models.py; its header says what the columns are."""
import collections, csv, io, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); EV = os.path.dirname(HERE); TREE = os.path.dirname(EV); V3 = os.path.join(TREE, 'harness', 'systems-v3')
CENSUS, HEAD, NOTE = 'CENSUS-full-matrix-2026-09-14.md', '# ⚖️ ADDENDUM 60 — ', '## NOTE (2026-12-23, gemini) on the models of the sub-agents — appended; every figure above stays as printed'
RESULT = {'TA Flash': 'RESULT-gemini-blockTA-2026-11-20.md', 'TWA Flash': 'RESULT-gemini-blockTWA-2026-11-29.md', 'NCA Flash': 'RESULT-gemini-blockNCA-flash-2026-11-28.md', 'NCA argon': 'RESULT-gemini-blockNCA-argon-2026-11-28.md',
          'WCA argon': 'RESULT-gemini-blockWCA-argon-2026-11-28.md', 'WA argon': 'RESULT-gemini-blockWA-pro-2026-11-15.md', 'NA Pro': 'RESULT-gemini-blockNA-2026-09-28.md', 'NCN neon': 'RESULT-gemini-blockNCN-neon-2026-12-03.md'}
MADE = 'places.tsv', 'moved.txt', 'predictions.txt'; ARMS = 'plain', 'salt-diet'; NA = 'RESULT-gemini-blockNA-2026-09-28'
WORD = 'no one two three four five six seven eight nine ten eleven twelve'.split(); num = lambda n: WORD[n] if n < len(WORD) else str(n); big = '{:,}'.format; flat = lambda s: ' '.join(s.split())


def read(*p):
    with open(os.path.join(*p), encoding='utf-8') as f: return f.read()


def rows(text): return list(csv.DictReader((l for l in text.split('\n') if l and not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def of_record():
    """the cells of record of the later blocks, from each block's own table: block, cell, root (None: not in the table), problem, arm, verdict, cut (left the comparisons as truncated), and the row"""
    out = []; add = lambda block, r, cell, root, verdict, cut: out.append(dict(block=block, cell=cell, root=root, problem=r['problem'], arm='salt-diet' if r['arm'].startswith('salt') else 'plain', verdict=verdict, cut=cut == 'yes', row=r))
    who = lambda s: {'gemini-3.8-flash-high': 'Flash', 'gemini-3.1-pro-high': 'Pro', 'gemini-4-argon-high': 'argon', 'flash': 'Flash', 'argon': 'argon'}[s]
    for r in rows(read(EV, 'blockTA-result-2026-11-20', 'cells.tsv')): add('TA ' + who(r['requested_model']), r, r['id'], r['root'], r['verdict'], r['truncated'])
    for r in rows(read(EV, 'blockTWA-result-2026-11-28', 'cells.tsv')): add('TWA ' + who(r['requested_model']), r, r['id'], r['root'], r['verdict'], r['truncated'])
    for r in rows(read(EV, 'blockNCA-WCA-result-2026-11-24', 'cells.tsv')): add(r['block'].replace('-', ' ').replace('flash', 'Flash'), r, r['id'], r['root'], r['verdict'], r['truncated'])
    for d in 'blockWA-2026-11-14', 'blockWA-pro-2026-11-15':
        for r in rows(read(EV, d, 'cells.tsv')): add('WA ' + who(r['requested_model']), r, r['id'], r['root'], r['verdict'], r['truncated'])
    for r in rows(read(V3, NA + '-cells.tsv')):
        if r['in_registered_n'] != 'no': add('NA ' + who(r['served']), r, r['id'], r['root'], r['verdict'], r['truncated'])
    for r in rows(read(EV, 'blockO109-neon-2026-11-30', 'result', 'cells.tsv')):
        if r['state'] != 'NOT-RUN': add(r['block'] + ' neon', r, r['id'], r['root'], r['verdict'], r['truncated'])
    for r in rows(read(EV, 'zf-result', 'zf-cells.tsv')): add('ZF ' + who(r['model']), r, r['cid'], None, r['verdict'], '')
    return out


def family(label):
    for start, name in ('gemini-3.8-flash', 'Flash'), ('gemini-pro-default', 'Pro'), ('gemini-3.1-pro', 'Pro'), ('gemini-4-argon', 'argon'), ('gemini-4-neon', 'neon'), ('gemini-4-hydrogen', 'hydrogen'), ('claude-', 'Claude'):
        if label.startswith(start): return name
    return label


def join(cells, M, K):
    """puts into each cell its sub-agents: subs, names (another name than the main conversation: label -> [conversations, tokens]), other (those of another model), asked; returns the complaints"""
    bad = []; at = collections.defaultdict(list); roots = collections.defaultdict(set); asked = collections.defaultdict(set)
    for m in M: at[m['cell'], m['root']].append(m); roots[m['cell']].add(m['root'])
    for k in K: asked[k['cell'], k['phase'], k['sub']].add(k['model'])
    for c in cells:
        R = [c['root']] if c['root'] in roots[c['cell']] else sorted(x for x in roots[c['cell']] if c['root'] is None or x.startswith(c['root'] + '-a'))
        if len(R) != 1: bad.append('%s %s: %d roots in models.tsv, not one' % (c['block'], c['cell'], len(R))); c.update(subs=0, names={}, phases={}, other={}, asked={}, main=set(), silent=[]); continue
        c['root'] = R[0]; every = at[c['cell'], R[0]]; mine = [m for m in every if m['label'] != '-']; main = {m['label'] for m in mine if m['role'] == 'main'}; names = collections.defaultdict(lambda: [set(), 0]); ask = collections.defaultdict(set)
        if {family(x) for x in main} != {c['block'].split()[1]}: bad.append('%s %s: the main conversation ran as %s' % (c['block'], c['cell'], sorted(main)))
        for m in mine:
            if m['role'] == 'sub' and m['label'] not in main:
                n = names[m['label']]; n[0].add((m['phase'], m['conversation'])); n[1] += sum(int(m[k]) for k in ('input', 'cache_read', 'output')); ask[m['label']] |= asked[m['cell'], m['phase'], m['conversation']] or {'no call'}
        spoke = {(m['phase'], m['conversation']) for m in mine}; c.update(main=main, silent=sorted({m['conversation'] for m in every if m['role'] == 'sub' and (m['phase'], m['conversation']) not in spoke}))
        c.update(subs=len({(m['phase'], m['conversation']) for m in mine if m['role'] == 'sub'}), names={k: (len(v[0]), v[1]) for k, v in sorted(names.items())}, phases={k: sorted({x[0] for x in v[0]}) for k, v in names.items()}, asked=ask)
        c['other'] = {k: v for k, v in c['names'].items() if family(k) != c['block'].split()[1]}
    return bad


# ---- the generators of record, with one input changed
def links(src, dst, but):
    os.mkdir(dst)
    for f in os.listdir(src):
        if f not in but: os.symlink(os.path.join(src, f), os.path.join(dst, f))


TWA = """import sys; sys.dont_write_bytecode = True; sys.path.insert(0, %r); import twa_result_gen as g; T, FLAG = g.table, %r
def table(*a, **k):
    r = T(*a, **k); hit = [x for x in (r[0] if isinstance(r, tuple) else r) if x['id'] in FLAG]; assert len(hit) == len(FLAG)
    for x in hit: x['truncated'] = 'yes'
    return r
g.table = table; sys.argv = ['x', '--summary']; g.main()"""


NCA_ = """import csv, sys; sys.dont_write_bytecode = True; sys.path.insert(0, %r); import nca_cells_gen as g; LEVER = %r
with open(g.HERE + '/cells.tsv', encoding='utf-8') as f: R = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\\t', quoting=csv.QUOTE_NONE))
S = 'verdict TESTS REGRESSIONS CLAUSE truncated interface score_receipt'.split()
g.receipts = lambda: {r['root'] + ('-a' + r['attempt'] if int(r['attempt']) > 1 else ''): dict({k: r[k] for k in S}, cell=r['id']) for r in R if r['score_receipt'] != 'UNSCORED'}
g.g_receipts = lambda: {(r['id'], r['g_sha12']): (r['g_tests'] + ' ' + r['g_verdict'], r['g_receipt']) for r in R if r['g_receipt'] not in ('COPY', 'NONE')}
T = g.table(); off = [(a['root'], k) for a, b in zip(T, R) for k in g.COLS if k not in LEVER and str(a[k]) != b[k]]
if off or len(T) != len(R): sys.exit('cells.tsv does not come out again: %%s' %% off[:5])
print('\\n'.join(g.summary(T)))"""
LEVER = 'ctl_reads', 'flag', 'briefing', 'persist'      # the columns that the census of control reads sets


def generated(folder, script, name=None, text=None, flagged=None, made={}):
    """what the generator of record prints; with the input `name` replaced by `text`, or (TWA, which has no such input) with the cells of `flagged` marked as truncated"""
    key = folder, script, name, text, flagged
    if key not in made:
        with tempfile.TemporaryDirectory() as d:
            t = os.path.join(d, 't'); os.makedirs(t + '/evidence'); parts = folder.split('/'); src, dst = EV, t + '/evidence'
            for f in os.listdir(TREE):
                if f not in ('evidence', '.git'): os.symlink(os.path.join(TREE, f), os.path.join(t, f))
            for f in os.listdir(EV):
                if f != parts[0]: os.symlink(os.path.join(EV, f), os.path.join(dst, f))
            for i, p in enumerate(parts): src += '/' + p; dst += '/' + p; links(src, dst, (parts[i + 1],) if i + 1 < len(parts) else (name,))
            if name:
                with open(os.path.join(dst, name), 'w', encoding='utf-8') as f: f.write(text)
            run = ('-c', TWA % (dst, list(flagged))) if flagged is not None else ('-c', NCA_ % (dst, LEVER if name else ())) if script == 'nca_cells_gen.py' else (os.path.join(dst, script), '--summary')
            p = subprocess.run([sys.executable, '-B', *run], cwd=dst, capture_output=True, text=True, env=dict(os.environ, HOME='/nonexistent', NEON_RUNS='receipts'))
            if p.returncode: raise SystemExit('%s/%s ended %d: %s' % (folder, script, p.returncode, p.stderr[-500:]))
            made[key] = p.stdout.split('\n')
    return made[key]


def altered(text, key, put, cells):
    """the table with the columns of `put` (number -> what of the cell) set in the one row of each cell"""
    lines = text.split('\n')
    for c in cells:
        hit = [i for i, l in enumerate(lines) if not l.startswith('#') and l.split('\t')[:len(key)] == [c[k] for k in key]]
        if len(hit) != 1: raise SystemExit('%s stands in %d rows' % (c['cell'], len(hit)))
        f = lines[hit[0]].split('\t'); [f.__setitem__(n, v(c)) for n, v in put.items()]; lines[hit[0]] = '\t'.join(f)
    return '\n'.join(lines)


def na_lines(cells):
    out = []
    for drop in (), {c['cell'] for c in cells}:
        with tempfile.TemporaryDirectory() as d:
            for f in NA + '-prose-verify.py', NA + '.md': shutil.copy(os.path.join(V3, f), d)
            T = read(V3, NA + '-cells.tsv').split('\n'); kept = [l for l in T if l.split('\t')[0] not in drop]
            if len(T) - len(kept) != len(drop): raise SystemExit('NA: %d rows taken out for %d cells' % (len(T) - len(kept), len(drop)))
            with open(os.path.join(d, NA + '-cells.tsv'), 'w', encoding='utf-8') as f: f.write('\n'.join(kept))
            p = subprocess.run([sys.executable, '-B', '-I', os.path.join(d, NA + '-prose-verify.py'), '--print'], capture_output=True, text=True)
            if not p.stdout: raise SystemExit('NA: the verifier printed nothing: ' + p.stderr[-500:])
            out.append(p.stdout.split('\n'))
    return out


VOIDS = ['AMENDMENT-O37-%s.md' % x for x in ('nine-greenfield-agy-2026-09-25', 'wht-ntt-greenfield-agy-2026-11-13', 'statement-six-agy-2026-11-17', 'blockNCA-specchange-agy-2026-11-23', 'statement-wht-ntt-agy-2026-11-23')] + ['AMENDMENT-O109-neon-arm-agy-2026-11-30.md']
NCA, CTL = ('blockNCA-WCA-result-2026-11-24', 'nca_cells_gen.py'), 'ctl_census.tsv'; O109 = ('blockO109-neon-2026-11-30/result', 'neon_cells_gen.py'); label = lambda c: ','.join(c['other'])
SPEAKS = r'comparison|swarm cells OUT|prediction|§N5'      # the lines that compare the arms, or speak of a registered prediction


def pairs(F):
    """block -> [(line as it is printed, line without the flagged cells)]; F: block -> its flagged cells"""
    out = {}; bad = []; say = lambda c: '1'
    def both(blocks, old, new, start, docs):
        a, b = ([l for l in x if re.match(start, l) and re.search(SPEAKS, l)] for x in (old, new))
        if len(a) != len(b) or not a: raise SystemExit('%s: %d lines and %d' % (blocks, len(a), len(b)))
        text = ''.join(read(V3, d) for d in docs); lost = [l for l in a if l not in text]
        if lost: bad.append('THE CONTROL: %d lines of %s do not stand in the RESULT: %s' % (len(lost), blocks, lost[0][:120]))
        return [(x, re.sub(r'CTL-READ \d+ of', re.search(r'CTL-READ \d+ of', x)[0], y) if 'CTL-READ' in x else y) for x, y in zip(a, b)]      # the ctl census is only the lever here
    ta = 'blockTA-result-2026-11-20', 'ta_result_gen.py'; new = [c for c in F['TA Flash'] if c['row']['swarm_added_models'] == '-']
    out['TA Flash'] = both('TA', generated(*ta), generated(*ta, 'swarm.tsv', altered(read(EV, ta[0], 'swarm.tsv'), ('cell', 'root'), {3: label}, new)), 'flash ', [RESULT['TA Flash']])
    out['NCN neon'] = both('NCN', generated(*O109), generated(*O109, CTL, altered(read(EV, O109[0], CTL), ('root',), {1: say, 2: label}, F['NCN neon'])), 'NCN ', [RESULT['NCN neon']])
    out['NCN phase 2'] = both('NCN', generated(*O109), generated(*O109, CTL, altered(read(EV, O109[0], CTL), ('root',), {1: say, 2: label}, [c for c in F['NCN neon'] if any('2' in c['phases'][k] for k in c['other'])])), 'NCN ', [RESULT['NCN neon']])      # what hangs on the whole cell
    four = generated(*NCA), generated(*NCA, CTL, altered(read(EV, NCA[0], CTL), ('root',), {1: say, 2: label}, F['NCA Flash'] + F['NCA argon'] + F['WCA argon']))
    for b in 'NCA Flash', 'NCA argon', 'WCA argon': out[b] = both(b, *four, b.replace(' ', '-').replace('Flash', 'flash') + ' ', [RESULT[b]])
    tw = 'blockTWA-result-2026-11-28', 'twa_result_gen.py'; out['TWA Flash'] = both('TWA', generated(*tw), generated(*tw, flagged=tuple(c['cell'] for c in F['TWA Flash'])), 'flash ', [RESULT['TWA Flash']])
    a, b = na_lines(F['NA Pro']); mine = lambda T: [l.strip() for l in T[next(i for i, l in enumerate(T) if l.startswith('== gemini-3.1-pro-high')):next(i for i, l in enumerate(T) if l.startswith('== gemini-3.8-flash-high'))] if ' plain ' in l or 'salt-diet' in l]
    a, b = mine(a), mine(b)
    if len(a) != len(b): raise SystemExit('NA: %d lines and %d' % (len(a), len(b)))
    told = re.findall(r'gemini-3.1-pro-high (?:plain|salt-diet) FULL PASS (\d+) of', '\n'.join(a))
    if [int(x) for x in told] != [sum(c['verdict'] == 'PASS' for c in F['*'] if (c['block'], c['arm']) == ('NA Pro', arm)) for arm in ARMS]: bad.append('THE CONTROL: the verifier of NA counts other passes than its table')
    out['NA Pro'] = list(zip(a, b)); return out, bad


# ---- the registered predictions
def incidence(cells, column):
    """cells with a cut turn, of the cells that ran, per problem and arm; holds, strictly, not readable"""
    c = collections.defaultdict(lambda: [0, 0])
    for x in cells:
        v = x['row'][column]
        if v.isdigit(): c[x['problem'], x['arm']][1] += 1; c[x['problem'], x['arm']][0] += int(v) > 0
    P = sorted({p for p, _ in c}); f = {p: (c[p, 'plain'], c[p, 'salt-diet']) for p in P}; can = [p for p in P if f[p][0][1] and f[p][1][1]]
    more = lambda p: (f[p][1][0] * f[p][0][1], f[p][0][0] * f[p][1][1])
    return dict(line=' · '.join('%s %d/%d and %d/%d' % (p, *f[p][0], *f[p][1]) for p in P), can=len(can), holds=sum(more(p)[0] >= more(p)[1] for p in can), strict=sum(more(p)[0] > more(p)[1] for p in can), lost=[p for p in P if p not in can])


CUT = {'TA Flash': 'print_timeout_lines', 'TWA Flash': 'print_timeout_lines', 'WA argon': 'cut_turns_all', 'NA Pro': 'cut_turns', 'NCN neon': 'cut_turns_all'}


def predictions(cells, P):
    """[(block, what was registered, all cells, without the flagged)] and the figures"""
    I = {b: [incidence([c for c in cells if c['block'] == b and (all_ or not c['other'])], col) for all_ in (True, False)] for b, col in CUT.items()}; out = [('%s: a cut turn in salt-diet at least as often as in plain' % b, *('%s: holds in %d of %d, strictly in %d%s' % (x['line'], x['holds'], x['can'], x['strict'], '; not readable: ' + ', '.join(x['lost']) if x['lost'] else '') for x in I[b])) for b in CUT]
    reach = {}
    for b in 'NCA Flash', 'NCA argon', 'WCA argon':
        old = next(x for x, _ in P[b] if 'predictions:' in x); f = list(map(int, re.search(r'ELIGIBLE plain (\d+)/(\d+) salt-diet (\d+)/(\d+) · REACHED plain (\d+)/(\d+) salt-diet (\d+)/(\d+)', old).groups())); gone = [c for c in cells if c['block'] == b and c['other']]
        if any(c['row']['counted'] != 'yes' or c['arm'] != 'salt-diet' for c in gone): raise SystemExit('%s: a flagged cell that did not reach phase 2, or a plain one' % b)
        n = len(gone); g = f[:2] + [f[2] - n, f[3] - n] + f[4:6] + [f[6] - n, f[7] - n]; low = lambda x: ['lower' if x[i + 2] * x[i + 1] < x[i] * x[i + 3] else 'not lower' for i in (0, 4)]; reach[b] = low(f), low(g)
        out.append(('%s: (i) eligible, and reached, lower in salt-diet' % b, *('eligible plain %d/%d, salt-diet %d/%d; reached plain %d/%d, salt-diet %d/%d: ' % tuple(x) + ' and '.join(low(x)) for x in (f, g)))); two = [re.search(r'\(ii\) (.*?) · \(iii\)', next(z[i] for z in P[b] if 'predictions:' in z[0]))[1] for i in (0, 1)]
        J = [[(q, int(s) * int(m), int(p) * int(t), int(m) * int(t)) for q, p, m, s, t in re.findall(r'(\w+) (\d+)/(\d+) vs (\d+)/(\d+)', x)] for x in two]; I[b] = [dict(can=sum(k[3] > 0 for k in j), holds=sum(k[1] >= k[2] for k in j if k[3]), lost=[k[0] for k in j if not k[3]]) for j in J]
        out.append(('%s: (ii) a cut turn in salt-diet at least as often as in plain' % b, *('%s: holds in %d of %d%s' % (re.sub(r'(\d+/\d+) vs ', r'\1 and ', x.split(': ', 1)[1]), i['holds'], i['can'], '; not readable: ' + ', '.join(i['lost']) if i['lost'] else '') for x, i in zip(two, I[b]))))
    N = [c for c in cells if c['block'] == 'NCN neon']; state = lambda S: ', '.join('%s %d of %d' % (arm, sum(c['row']['reach'] == 'yes' for c in S if c['arm'] == arm), sum(c['arm'] == arm for c in S)) for arm in ARMS) + '; end state equal in %d of %d' % (sum(c['row']['end_state'] == 'EQUAL' for c in S), len(S))
    out.append(('NCN neon: (i) phase 2 reached, and the end state', state(N), state([c for c in N if not c['other']]))); return out, I, reach


def compute(M, K, cells=None):
    """(the three files, the texts by file, the complaints)"""
    cells = cells or of_record(); bad = join(cells, M, K); F = collections.defaultdict(list); F['*'] = cells
    for c in cells:
        if c['other']: F[c['block']].append(c)
    bad += ['%s does not say that a mismatch VOIDS' % f for f in VOIDS if 'mismatch VOIDS' not in flat(read(V3, f))]
    bad += ['O109 does not say what it does beside the void'] * ('mismatch VOIDS the cell and HOLDS the arm for the lead' not in flat(read(V3, VOIDS[-1])))
    bad += ['%s does not say that (iii) holds' % f for f in RESULT.values() if not re.search(r'\(iii\).{0,90}?\b(HELD|[Hh]olds)\b', flat(read(V3, f)).replace('*', ''))]
    f = io.StringIO(); w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow('block cell root problem arm verdict truncated sub_agents flag label phases conversations tokens asked_for'.split())
    for c in cells:
        for k, (n, t) in c['names'].items(): w.writerow((c['block'], c['cell'], c['root'], c['problem'], c['arm'], c['verdict'], 'yes' if c['cut'] else 'no', c['subs'], 'MODEL-SEAM' if c['other'] else '-', k, ','.join(c['phases'][k]), n, t, ','.join(sorted(c['asked'][k]))))
    files, texts = {'places.tsv': f.getvalue(), 'moved.txt': '', 'predictions.txt': ''}, {}
    try:
        P, more = pairs(F); bad += more; Q, I, reach = predictions(cells, P)
        move = []
        for b, L in P.items():
            if b not in RESULT: continue
            d = [x for x in L if x[0] != x[1]]; move.append('== %s: %d flagged, %d lines, %d move' % (b, len(F[b]), len(L), len(d))); move += [s for x, y in d for s in ('-' + x, '+' + y)]
        files.update({'moved.txt': '\n'.join(move) + '\n', 'predictions.txt': ''.join('== %s\n   all cells: %s\n   without the flagged: %s\n' % q for q in Q)})
        import words; texts = words.texts(cells, F, P, I, reach, sys.modules[__name__])
    except (Exception, SystemExit) as e: bad.append('A SENTENCE OF THE TEXTS RESTS ON WHAT IS NOT SO ANY MORE: %s %s' % (type(e).__name__, e))
    return files, texts, bad


def check(made, texts, bad, files, docs):
    return bad + ['%s does not come out again' % f for f in MADE if made[f] != files[f]] + ['%s does not have its text once, word for word' % f for f in docs if f not in texts or docs[f].count('\n' + texts[f]) != 1 or docs[f].count(texts[f].split('\n')[0]) != 1]


def main(a):
    M, K = rows(read(HERE, 'models.tsv')), rows(read(HERE, 'calls.tsv')); made, texts, bad = compute(M, K)
    if a == ['--text']: print('\n'.join('>>> %s\n%s' % x for x in texts.items()), end=''); return 0
    if not a:
        for f in MADE:
            with open(os.path.join(HERE, f), 'w', encoding='utf-8') as g: g.write(made[f])
        print('\n'.join(bad) or 'written: ' + ', '.join(MADE)); return bool(bad)
    if a not in (['--check'], ['--selftest']): print(__doc__); return 2
    files, docs = {f: read(HERE, f) for f in MADE}, {f: read(V3, f) for f in (CENSUS, *RESULT.values())}; bad = check(made, texts, bad, files, docs)
    if a == ['--check']: print('\n'.join(bad) or 'the controls hold; the three files, the addendum and the %d notes come out again' % (len(texts) - 1)); return bool(bad)
    jobs, pool = [], ThreadPoolExecutor(4)
    def planted(what, why, f):
        try: seen = f()
        except (Exception, SystemExit) as e: seen = ['it died: %s' % e]
        return None if any(why in s for s in seen) else 'NOT seen%s: %s' % (' for its own reason: ' + seen[0][:120] if seen else '', what)
    plant = lambda what, why, f: jobs.append(pool.submit(planted, what, why, f)); again = lambda M=M, K=K, cells=None: check(*compute(M, K, cells), files, docs); alter = lambda T, i, **k: T[:i] + [dict(T[i], **k)] + T[i + 1:]
    cells = of_record(); join(cells, M, K); place = {(c['cell'], c['root']): c for c in cells}; subs = [i for i, m in enumerate(M) if m['role'] == 'sub' and m['label'] != '-' and (m['cell'], m['root']) in place]; far = [i for i in subs if m_other(place, M[i])]; near = [i for i in subs if i not in far]
    for i in far: plant('a helper of %s under the name of its cell' % M[i]['cell'], 'places.tsv does not come out', lambda i=i: again(alter(M, i, label=next(m['label'] for m in M if (m['cell'], m['root'], m['role']) == (M[i]['cell'], M[i]['root'], 'main') and m['label'] != '-'))))
    for i in far[::4]: plant('a token more in ' + M[i]['cell'], 'places.tsv does not come out', lambda i=i: again(alter(M, i, output=str(int(M[i]['output']) + 1))))
    for i in near[::40]: plant('a helper of %s on hydrogen' % M[i]['cell'], 'places.tsv does not come out', lambda i=i: again(alter(M, i, label='gemini-4-hydrogen-tiered-high')))
    for i in [i for i, m in enumerate(M) if m['role'] == 'main' and (m['cell'], m['root']) in place][::90]: plant('the main conversation of %s on another model' % M[i]['cell'], 'the main conversation ran as', lambda i=i: again(alter(M, i, label='claude-opus-5-5-high')))
    gone = M[far[0]]['cell']; plant('a cell that was not read', 'roots in models.tsv, not one', lambda: again([m for m in M if m['cell'] != gone]))
    for i in [i for i, k in enumerate(K) if (k['cell'], k['phase'], k['sub']) in {(M[j]['cell'], M[j]['phase'], M[j]['conversation']) for j in far}][::5]: plant('another model asked for in ' + K[i]['cell'], 'places.tsv does not come out', lambda i=i: again(K=alter(K, i, model='inherit')))
    for b in RESULT:
        def turned(b=b): C = of_record(); c = next(c for c in C if (c['block'], c['arm']) == (b, 'salt-diet') and c['verdict'] == 'PASS'); c['verdict'] = 'FAIL'; return again(cells=C)
        plant('a pass of %s called a fail' % b, CENSUS + ' does not have its text', turned)
    for b in 'NCA-flash', 'WCA-argon':
        c = next(r for r in rows(read(EV, NCA[0], 'cells.tsv')) if r['block'] == b and r['counted'] == 'yes'); plant('a token in the cells.tsv of ' + b, 'cells.tsv does not come out again', lambda c=c: generated(*NCA, 'cells.tsv', altered(read(EV, NCA[0], 'cells.tsv'), ('block', 'root'), {6: lambda x: str(int(x['T']) + 1)}, [dict(c, cell=c['id'])])))
    for f in MADE: plant('a digit of ' + f, f + ' does not come out', lambda f=f: check(made, texts, [], dict(files, **{f: re.sub(r'\d(?=\D*\Z)', lambda m: str((int(m[0]) + 1) % 10), files[f], count=1)}), docs))
    for f, t in texts.items():
        for m in re.finditer(r'\d+', t): plant('a figure of the text in %s at %d' % (f, m.start()), f + ' does not have its text', lambda f=f, t=t, m=m: check(made, texts, [], files, dict(docs, **{f: docs[f].replace(t, t[:m.start()] + str(int(m[0]) + 1) + t[m.end():])})))
        plant('the text twice in ' + f, f + ' does not have its text', lambda f=f, t=t: check(made, texts, [], files, dict(docs, **{f: docs[f] + '\n' + t}))); plant('no text in ' + f, f + ' does not have its text', lambda f=f, t=t: check(made, texts, [], files, dict(docs, **{f: docs[f].replace(t, '')})))
    missed = bad + [x for x in (j.result() for j in jobs) if x]; print('self-test: %d changes, not as they should be: %s' % (len(jobs), '\n'.join(missed) or 'none')); return bool(missed) or len(far) < 40 or len(jobs) < 300


def m_other(place, m): return m['label'] in place[m['cell'], m['root']]['other']


if __name__ == '__main__': sys.modules['later'] = sys.modules['__main__']; sys.exit(main(sys.argv[1:]))

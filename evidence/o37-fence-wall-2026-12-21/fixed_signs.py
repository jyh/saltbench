"""fixed_signs.py REPO REF SHELL.tsv : the paper's rule for a FIXED sign, on the Claude lane's wall ratios, as printed and
with shell time taken out of both arms (row 720).

Walls and their >= marks come from the per-cell rows of RESULT-cost-tables-v3-2026-09-29.md at REF; the median, ratio and
sign rules are imported from tables_v2.py at REF. SHELL.tsv is bench's reading (root, cell, sessions, calls, shell_s,
quick_median). 23 cells have two rows there: phase 1 in the cell's own root, phase 2 in a copy. In the spec-change condition
both are summed (the registration's A3.1 takes the wall over both phases); the same cells also stand in a one-phase
condition, and there only the root that claude-wall-raw-allroots.tsv shows with phase 1 alone is used. DECLARED conditions
are read from the cell map and left out, as the paper prints them.

Three columns: as printed; minus calls x that cell's median do-nothing command (the fence's own share, an estimate); minus
ALL time inside shell commands (a bound: it takes out the commands' own work too).
It REFUSES to print unless its first column reproduces the published W4 sign counts and every published W ratio, mark (≥, ≤, bounds only) included.
Limits: sub-agents' shell commands are not in SHELL.tsv; the Gemini lane is not in it; a >= mark is kept as it is when time
is taken out."""
import atexit, collections, importlib.util, os, re, shutil, statistics as st, subprocess, sys, tempfile

REPO, REF, SHELL = sys.argv[1:4]
RES = 'harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md'
show = lambda p: subprocess.run(['git', '-C', REPO, 'show', f'{REF}:{p}'], capture_output=True, check=True).stdout.decode('utf-8')
d = tempfile.mkdtemp(); atexit.register(shutil.rmtree, d); f = os.path.join(d, 'tables_v2.py'); open(f, 'w', encoding='utf-8').write(show('harness/systems-v3/tables_v2.py'))
spec = importlib.util.spec_from_file_location('tables_v2', f); v2 = importlib.util.module_from_spec(spec); sys.path.insert(0, d); spec.loader.exec_module(v2)

T = show(RES); body = T.split('## Per-cell figures and their sources', 1)[1].split('\n## ', 1)[0]
cells = []
for l in body.split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 9 and c[0].startswith('claude-'):
        w = c[7]; m = re.fullmatch(r'(≥ )?([\d,.]+)', w)
        cells.append((tuple(c[:5]), c[5], float(m.group(2).replace(',', '')) if m else None, bool(m and m.group(1)), w))
sh = collections.defaultdict(list)
for l in open(SHELL).read().split('\n')[1:]:
    if l:
        root, cell, ses, calls, secs, q = l.split('\t'); sh[cell].append((root, int(ses), int(calls), float(secs), 0.0 if q == '-' else float(q)))
phases = collections.defaultdict(lambda: collections.defaultdict(set))
for l in show('evidence/v3-cost-tables-2026-09-28/claude-wall-raw-allroots.tsv').split('\n')[1:]:
    if l: r = l.split('\t'); phases[r[0]][r[5]].add(r[1])
declared = set()
for l in show('harness/systems-v3/CELLMAP-descriptive-tables-v2-2026-09-27.tsv').split('\n')[1:]:
    r = l.split('\t')
    if len(r) > 5 and r[5] == 'DECLARED': declared.add(tuple(r[:5]))
conds = collections.defaultdict(list); miss = []; neg = 0; two = 0
for k, cell, w, b, raw in cells:
    if w is None: miss.append((k, cell, raw)); continue
    R = sh.get(cell)
    if not R: miss.append((k, cell, 'no shell row')); continue
    if len(R) > 1:
        if k[4] != 'spec-change': R = [r for r in R if phases[cell][r[0]] == {'1'}]; assert len(R) == 1, (k, cell, R)
        else: two += 1; assert sorted(len(phases[cell][r[0]]) for r in R) == [1, 2] and all(r[1] == 1 for r in R), (k, cell, R)
    S = sum(r[3] for r in R); Q = sum(r[2] * r[4] for r in R); neg += S > w
    conds[k].append((w, w - Q, w - S, b))
print(f'cells with a wall and shell rows {sum(map(len, conds.values()))} · two-root cells summed {two} · left out {len(miss)} · shell above wall {neg}')
for m in miss: print('  left out:', *m[0], m[1], m[2])

def table(i):
    """{(model, field, treatment): {problem: (ratio, mark)}}"""
    o = collections.defaultdict(dict)
    for (mo, p, fi, a, x), L in conds.items():
        if a != 'plain' or (mo, p, fi, 'salt-diet', x) not in conds or declared & {(mo, p, fi, 'salt-diet', x), (mo, p, fi, a, x)}: continue
        s = lambda L: v2.median_mark([(t[i], t[3]) for t in L]) + ('',)
        o[(mo, fi, x)][p] = v2.ratio(s(conds[(mo, p, fi, 'salt-diet', x)]), s(L))
    return o
A = [table(i) for i in range(3)]

# --- the control: the first column against the published tables -------------------------------------------------------
bad = []; name = {'none': 'bare'}
pub = T.split('### W4 sign counts', 1)[1].split('\n### ', 1)[0]
for l in pub.split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) == 6 and c[0].startswith('claude-'):
        x = {v: k for k, v in name.items()}.get(c[1], c[1]); R = A[0][(c[0], 'greenfield', x)]
        S = [v2.sign(r) for r in R.values()]; got = f'{sum(s is True for s in S)} of {sum(s is not None for s in S)}'; md = f'{st.median(r[0] for r in R.values()):.2f}'
        if (got, md) != (c[2], c[4]): bad.append((c[0], c[1], got, md, 'published', c[2], c[4]))
def rat(title, fi, cols):
    n = 0
    for l in T.split(title, 1)[1].split('\n#', 1)[0].split('\n'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) == len(cols) + 2 and c[0].startswith('claude-'):
            for x, t in zip(cols, c[2:]):
                r = A[0].get((c[0], fi, x), {}).get(c[1])
                if re.search(r'\d+\.\d+', t):   # the WHOLE printed cell is compared, its mark included: '2.57', '≥ 2.57', 'bounds only (2.57)'
                    n += 1; g = None if r is None else f'{r[1]} ({r[0]:.2f})' if r[1] == 'bounds only' else f'{r[1]} {r[0]:.2f}'.strip()
                    if g != t: bad.append((c[0], c[1], fi, x, g, 'published', t))
                elif r is not None: bad.append((c[0], c[1], fi, x, 'a ratio here', 'published', t))
    return n
n = rat('## W4 ·', 'greenfield', ['none', 'statement', 'spec-change']) + rat('### W brownfield ratios', 'brownfield', ['none', 'statement'])
print(f'CONTROL: {n} published Claude ratios compared, {len(bad)} differ')
if bad or n == 0:
    for b in bad: print('  DIFFERS', *b)
    sys.exit('REFUSED: the first column is not the published one')

word = lambda r: {True: '>1', False: '<1', None: 'open'}[v2.sign(r)]
print('\nmodel    field       treatment    problem   | printed        | minus fence est. | minus all shell')
moved = []; fixed = [collections.Counter() for _ in A]; meds = [[] for _ in A]
for k in sorted(A[0]):
    for p in sorted(A[0][k]):
        r = [a[k][p] for a in A]; w = [word(x) for x in r]
        for i in range(3): fixed[i][(k[0], w[i])] += 1; meds[i].append(r[i][0])
        side = [x[0] > 1 for x in r]
        tag = ('  SIGN ' + ' / '.join(w) if len(set(w)) > 1 else '') + ('  SIDE OF 1 MOVES' if len(set(side)) > 1 else '')
        if tag: moved.append((*k, p, tag.strip()))
        print(f'{k[0][7:]:8} {k[1]:11} {k[2]:12} {p:9} | ' + ' | '.join(f'{x[1]:>11} {x[0]:5.2f} {z:4}' for x, z in zip(r, w)) + tag)
print('\npairs', len(meds[0]), '· median ratio', ' -> '.join(f'{st.median(m):.2f}' for m in meds), '(printed, minus fence estimate, minus all shell)')
for i, t in enumerate(('printed', 'minus fence est.', 'minus all shell')):
    print(f'  fixed signs, {t:17}', '; '.join(f'{m[7:]} {fixed[i][(m, ">1")]} above, {fixed[i][(m, "<1")]} below, {fixed[i][(m, "open")]} open' for m in sorted({k[0] for k in A[0]})))
print('pairs whose sign or side changes:', len(moved))
for m in moved: print('  ', *m)

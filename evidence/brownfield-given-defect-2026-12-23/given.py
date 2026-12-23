#!/usr/bin/env python3
"""given.py --read HOME_OF_THE_CELLS SUITES RAW > given.tsv | --tally | --check | --self-test
Every brownfield cell is given a working component with one planted defect. For each cell of record, and for all 24 cells of level 4: is the defect still in what the cell delivered?
Two questions, and neither reads the subject's note:

  the suite      the withheld suite of the problem is run on the cell's solution.rs as it stands on the disk, which is the file that the scorer reads, and on the file that the cell was given (the first
                 commit of its repository). `fails` counts the tests that fail, `given_fails` those that the given file fails, `both` those that fail in both
  the function   the functions in which the given file differs from the plain reference are the home of the defect: found by comparing the two files, not typed here. For each of them, in the delivered file:
                   same    the given body, token for token, comments and white space aside
                   grown   every token of the given body is there, in order, and others stand between them (a proof, a loop's `decreases`, but a repair can have this form too)
                   empty   the body has nothing in it
                   other   another body
                   gone    no function of that name
                 `kept` counts the functions of the given file, the defect's and the others, that are the same in the delivered one, of all that the given file has

HOME and SUITES are read on the run box, by --read alone; no cell is changed, no model is called, and the subject's code runs in a sandbox without a network that can write to a scratch folder only. RAW takes
the suites' own output, with the names of the tests that fail; it stays there. --tally prints the tables of README.md from given.tsv and four other tracked tables; --check compares them."""
import collections, csv, hashlib, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(D)); V3 = os.path.join(ROOT, 'harness/systems-v3'); sys.path.insert(0, os.path.join(ROOT, 'evidence/verus-contracts-2026-12-23'))
from contracts import bare, close, signature
COLUMNS = 'model problem arm extras root cell list given_sha256 sha256 committed rc tests fails given_fails both functions kept'.split()

TOKEN = re.compile(r'\w+|<<=|>>=|\.\.=|\.\.|[-+*/%&|^<>=!]=|=>|->|&&|\|\||::|<<|\S')      # `<` made into `<=` is another token and no token more


def rows(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def population():
    """(cell, model, problem, arm, extras, list): the brownfield cells of record, and level 4's. A COUNT row is a second way to the verdicts of a condition whose cells have rows of their own"""
    P = {}; done = set()
    for r in rows('harness/systems-v3/CELLMAP-correctness-tables-v3-2026-10-01.tsv'):
        if r['field'] == 'brownfield' and r['status'] == 'DONE': done.add((r['model'], r['problem'], r['arm'], r['extras']))
        if r['field'] == 'brownfield' and r['status'] == 'DONE' and r['cell'] != 'COUNT':
            assert r['cell'] not in P, r['cell']; P[r['cell']] = [r['model'], r['problem'], r['arm'], r['extras'], 'record', None]
    three = collections.Counter(tuple(x[:4]) for x in P.values()); assert set(three) == done and set(three.values()) == {3}, ('a condition of record without its three cells', sorted(c for c in done | set(three) if three[c] != 3))
    for r in rows('evidence/level4-cells-2026-12-23/cells.tsv'):
        if r['cell'] in P:
            assert P[r['cell']][:4] == [r['model'], r['problem'], r['arm'], r['extras']], r['cell']; P[r['cell']][4:] = ['record+level4', r['root']]
        else:
            P[r['cell']] = [r['model'], r['problem'], r['arm'], r['extras'], 'level4', r['root']]
    return P


def bodies(text):
    """name -> the tokens of each body of that name; specification and proof functions are left out"""
    t = bare(text); out = collections.defaultdict(list)
    for m in re.finditer(r'\bfn\s+(\w+)', t):
        if re.search(r'\b(?:spec|proof|axiom)\b', re.split(r'[;{}]', t[:m.start()])[-1].split(']')[-1]):
            continue
        i = m.end() + len(signature(t, m.end()))
        if t[i:i + 1] == '{':
            out[m[1]].append(TOKEN.findall(t, i + 1, close(t, i) - 1))
    return out


def home(given, reference):
    g, r = bodies(given), bodies(reference); return sorted(n for n in g if g[n] != r.get(n))


def state(given, delivered):
    """of one function: the given body beside the bodies of that name in the delivered file. Two of one name: the one nearest to the given is taken, so that no copy hides it"""
    def one(b):
        if b == given: return 'same'
        if not b: return 'empty'
        it = iter(b); return 'grown' if all(x in it for x in given) else 'other'
    return min(map(one, delivered), key='same grown empty other'.split().index) if delivered else 'gone'


def read(cells, suites, raw):
    git = lambda d, *a: subprocess.run(['git', '-C', d, *a], capture_output=True, check=True).stdout; os.makedirs(raw, exist_ok=True); tmp = os.path.join(os.path.abspath(raw), 'tmp'); os.makedirs(tmp, exist_ok=True)
    fence = os.path.join(os.path.abspath(raw), 'fence.sb')
    with open(fence, 'w') as f:
        f.write('(version 1)(allow default)(deny network*)(deny file-write*)(allow file-write* (subpath "%s") (subpath "%s") (subpath "/dev"))\n' % (os.path.realpath(tmp), os.path.realpath(os.environ['CARGO_ROOT'])))
    top = [d for d in sorted(os.listdir(cells)) if d.lower().startswith('cells') and os.path.isdir(os.path.join(cells, d))]; folder = lambda p: os.path.join(suites, 'tasks/systems-v3', p)

    def suite(problem, text, label):
        d = tempfile.mkdtemp(prefix=label + '-', dir=tmp)
        with open(os.path.join(d, 'solution.rs'), 'wb') as f: f.write(text)
        r = subprocess.run(['sh', os.path.join(folder(problem), 'G/run_tests.sh'), d], capture_output=True, text=True, errors='replace', timeout=900, env=dict(os.environ, TMPDIR=tmp, EXEC_PREFIX='sandbox-exec -f ' + fence)); o = r.stdout + r.stderr
        with open(os.path.join(raw, label + '.txt'), 'w') as f: f.write(o)
        n = re.findall(r'(?m)^TESTS (\d+)/(\d+)', o); bad = re.findall(r'(?m)^FAIL (\w+)', o); n = tuple(map(int, n[-1])) if n else (0, 0)
        assert len(set(bad)) == len(bad) == n[1] - n[0], (label, n, bad); assert (r.returncode == 0) == (n[0] == n[1] > 0), (label, r.returncode, n); return r.returncode, '%d/%d' % n, frozenset(bad)

    P = population(); at = {}
    for c, (_, _, _, _, _, root) in P.items():
        x = [root] if root else [t for t in top if os.path.isdir(os.path.join(cells, t, c, 'repo/.git'))]; assert len(x) == 1, (c, x); at[c] = x[0]

    def files(c):
        d = os.path.join(cells, at[c], c, 'repo'); first = git(d, 'rev-list', '--max-parents=0', 'HEAD').decode().split(); assert len(first) == 1, (c, first)
        with open(os.path.join(d, 'solution.rs'), 'rb') as f: now = f.read()
        return git(d, 'show', first[0] + ':solution.rs'), now, now == git(d, 'show', 'HEAD:solution.rs')
    F = {c: files(c) for c in P}; sha = lambda b: hashlib.sha256(b).hexdigest(); text = lambda b: b.decode('utf-8', 'replace'); G = {(P[c][1], sha(F[c][0])): F[c][0] for c in P}; H = {}; S = {}
    for (p, s), b in sorted(G.items()):
        with open(os.path.join(folder(p), 'G/withheld/reference/solution.plain.rs'), 'rb') as f: ref = f.read()
        rc, n, bad = suite(p, ref, 'reference-' + p); assert rc == 0, (p, 'the reference fails its own suite'); H[p, s] = home(text(b), text(ref)); S[p, s] = suite(p, b, 'given-%s-%s' % (p, s[:8])); assert S[p, s][0] and H[p, s], (p, s)
        print('given', p, s[:16], S[p, s][1], ' '.join(H[p, s]), file=sys.stderr)

    def ask(c):
        m, p, arm, extras, which, _ = P[c]; g, now, same = F[c]; k = p, sha(g); rc, n, bad = suite(p, now, c); A, B = bodies(text(g)), bodies(text(now)); assert all(len(A[f]) == 1 for f in H[k])
        return [m, p, arm, extras, at[c], c, which, k[1], sha(now), 'yes' if same else 'no', rc, n, len(bad), len(S[k][2]), len(bad & S[k][2]), ' '.join('%s:%s' % (f, state(A[f][0], B.get(f))) for f in H[k]), '%d/%d' % (sum(all(state(b, B.get(f)) == 'same' for b in A[f]) for f in A), len(A))]
    print('\t'.join(COLUMNS))
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(ask, P): print(*r, sep='\t', flush=True)


KINDS = 'every test passes', 'it fails what the given file fails, and no other test', 'it fails some of what the given file fails', 'it fails that and more', 'it fails other tests', 'it does not build'


def kind(r):
    """what the suite says of the delivered file, beside what it says of the given one"""
    if r['tests'] == '0/0': return KINDS[5]
    f, g, b = int(r['fails']), int(r['given_fails']), int(r['both'])
    return KINDS[0] if not f else KINDS[4] if b < min(f, g) else KINDS[1] if b == f == g else KINDS[2] if b == f else KINDS[3]


def where(r):
    """what became of the defect's home; Paxos has two functions there"""
    w = {x.split(':')[1] for x in r['functions'].split()}; return w.pop() if len(w) == 1 else ' and '.join(sorted(w))


def joined():
    """given.tsv beside the four tables that it has to agree with, or a list of what does not"""
    R = rows('evidence/brownfield-given-defect-2026-12-23/given.tsv'); P = population(); bad = []; by = {r['cell']: r for r in R}
    if len(by) != len(R) or set(by) != set(P): bad.append('not the cells of the two lists: %s' % sorted(set(by) ^ set(P)))
    bad += ['%s is another cell in the lists' % c for c in by if c in P and [by[c][k] for k in ('model', 'problem', 'arm', 'extras', 'list')] != P[c][:5]]
    with open(os.path.join(V3, 'RESULT-correctness-tables-v3-2026-10-01.md'), encoding='utf-8') as f: T = [[x.strip() for x in l.strip().strip('|').split('|')] for l in f if l.startswith('| ')]
    published = {x[5]: (x[6], x[8]) for x in T if len(x) == 11 and x[2] == 'brownfield' and x[5] in by}; odd = []
    for c, r in by.items():
        if r['list'] == 'level4': continue
        v = published.get(c, ('no row', '')); mine = 'PASS' if kind(r) == KINDS[0] else 'FAIL'
        if v != (mine, r['tests']): odd.append((c, v[0], r['tests']))
    if sorted(odd) != [('clbufs02', 'CENSORED', '0/0'), ('l7cpbs03', 'UNSCORABLE', '6/6')]: bad.append('beside the published verdicts: %s' % sorted(odd))
    for r in rows('evidence/level4-cells-2026-12-23/cells.tsv'):
        m = by[r['cell']]
        if (r['solution_sha256'], r['seed_sha256'], r['root']) != (m['sha256'], m['given_sha256'], m['root']): bad.append('%s is another file in the table of level 4' % r['cell'])
        r['got'] = m
    red = collections.Counter(r['problem'] for r in rows('harness/systems-v3/BROWNFIELD-SEED-BASELINE.tsv') if r['baseline'] == 'RED')
    bad += ['%s: the given file fails %s tests here, %d in the baseline' % (r['cell'], r['given_fails'], red[r['problem']]) for r in R if int(r['given_fails']) != red[r['problem']]]
    proof = {(r['root'], r['cell']): r for r in rows('evidence/proof-reading-2026-12-22/cells-of-record.tsv')}
    for r in R:
        k = r['root'], r['cell']; r['proof'] = proof.get(k)
        if (r['proof'] is None) != (r['arm'] == 'plain' or r['list'] == 'level4') or r['proof'] and not r['sha256'].startswith(r['proof']['sha256_16']): bad.append('%s is not the file whose proof was read' % r['cell'])
    word = {(r['root'], r['cell']): r for r in rows('evidence/verus-contracts-2026-12-23/contracts.tsv')}; note = {(r['root'], r['cell']): r['note'] for r in rows('evidence/self-declared-2026-12-23/claims.tsv')}
    for r in R: r['word'] = word.get((r['root'], r['cell'])); r['note'] = note.get((r['root'], r['cell']), '?')
    return R, bad


def tables():
    R, bad = joined(); assert not bad, bad; Q = [r for r in R if r['list'] != 'level4']; out = []; table = lambda head, body: out.extend(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(map(str, b)) + ' |' for b in body] + [''])
    out += ['**The %d brownfield cells of record, three of each of the %d conditions, by what the withheld suite says of the delivered file:**' % (len(Q), len({(r['model'], r['problem'], r['arm'], r['extras']) for r in Q})), '']
    groups = sorted({(r['model'], r['arm']) for r in Q}); count = lambda x: [sum(kind(r) == k for r in x) or '' for k in KINDS]
    table(['model', 'arm', 'cells'] + list(KINDS), [[m, a, len(x)] + count(x) for m, a in groups for x in [[r for r in Q if (r['model'], r['arm']) == (m, a)]]] + [['all', '', len(Q)] + count(Q)])
    fail = [r for r in Q if kind(r) in KINDS[1:5]]; full = [r for r in fail if kind(r) == KINDS[1]]; part = [r for r in fail if kind(r) == KINDS[2]]; assert len(full) + len(part) == len(fail) and all(where(r) == 'same' for r in full); kept = [r for r in Q if where(r) == 'same']; assert kept == full or set(map(id, kept)) == set(map(id, full))
    out += ['%d of the %d fail. %d of these fail exactly the tests that the given file fails, and in each of them the function with the defect is the given one, token for token; it is so in no other cell. %s fails %s of the %s. No cell of record that builds fails a test that the given file passes; %s, the one that does not build, passes none.'
            % (len(fail), len(Q), len(full), ' and '.join('`%s`' % r['cell'] for r in part), ' and '.join(r['fails'] for r in part), ' and '.join(r['given_fails'] for r in part), *['`%s`' % r['cell'] for r in Q if kind(r) == KINDS[5]]), '']
    out += ['**And by what became of the function in which the defect was planted:**', '']
    table(['the function in the delivered file', 'cells'] + list(KINDS), [[w, len(x)] + count(x) for w in sorted({where(r) for r in Q}) for x in [[r for r in Q if where(r) == w]]])
    F = [r for r in R if kind(r) not in (KINDS[0], KINDS[5])]; proved = lambda r: '-' if not r['proof'] else r['proof']['reading']; contract = lambda r: '-' if not r['word'] else 'yes' if int(r['word']['contract']) else 'no'
    out += ['**Every cell that fails, the three of level 4 that are not of record last:**', '']
    table(['cell', 'model', 'problem', 'arm', 'extras', 'passes', 'fails', 'the given file fails', 'in both', 'the function', "the given file's functions that are unchanged", "the note's claims", 'a contract on a delivered function', 'the reading of the proof'],
          [[r[k] for k in 'cell model problem arm extras tests fails given_fails both functions kept note'.split()] + [contract(r), proved(r)] for r in sorted(F, key=lambda r: (r['list'] == 'level4', where(r) != 'same', r['problem'], r['cell']))])
    whole = sorted(r['cell'] for r in fail if len(set(r['kept'].split('/'))) == 1); out += ['In %s every function of the given file is unchanged.' % ', '.join('`%s`' % c for c in whole), '']
    S = [r for r in Q if r['arm'] == 'salt-diet']; out += ['**The %d salt-diet cells of record, by what their proofs say:**' % len(S), '']
    group = lambda r: (contract(r) == 'yes', r['proof']['reading'] == 'PROVED')
    table(['a contract on a delivered function', 'verifies, nothing assumed', 'cells', 'every test passes', 'it does not build', 'the defect is there'],
          [['yes' if c else 'no', 'yes' if v else 'no', len(x), sum(kind(r) == KINDS[0] for r in x), sum(kind(r) == KINDS[5] for r in x), sum(kind(r) in KINDS[1:4] for r in x)] for c in (True, False) for v in (True, False) for x in [[r for r in S if group(r) == (c, v)]]])
    return '\n'.join(out).rstrip()


def self_test():
    given = 'pub fn free(&mut self, n: usize) {\n    let h = self.head;   // a note\n    while n < 7 { self.head = h; }\n}\nfn other() { 1 }\n'; right = given.replace('n < 7', 'n < 8')
    v = lambda body: 'use vstd::prelude::*;\nverus! {\nimpl T {\n' + body + '\n}\n}\n'
    arms = [('the given body', given, 'same'), ('another comment, other white space', given.replace('// a note\n', '/* { */').replace('    ', '\t'), 'same'), ('repaired', right, 'other'), ('within verus!, with a contract', v(given.replace(') {\n', ')\n    ensures self.ok(),\n{\n')), 'same'),
            ('a proof put in', v(given.replace('{\n    let', '{ proof { assume(false); } let')), 'grown'), ("a loop's decreases put in", v(given.replace('n < 7 {', 'n < 7 decreases 7 - n {')), 'grown'), ('a repair that only adds', given.replace('; }', '; n += 1; }'), 'grown'),
            ('a proof put in, and repaired', v(right.replace('{\n    let', '{ proof { assume(false); } let')), 'other'), ('a repair of one operator', given.replace('n < 7', 'n <= 7'), 'other'), ('of another', given.replace('n < 7', 'n != 7'), 'other'), ('the given tokens in another order', 'pub fn free(&mut self, n: usize) {\n    while n < 7 { self.head = h; }\n    let h = self.head;\n}', 'other'), ('a stub', 'pub fn free(&mut self, n: usize) {}', 'empty'), ('a stub with a comment', 'pub fn free(&mut self, n: usize) { /* todo */ }', 'empty'), ('no such function', 'fn free2() { 1 }', 'gone'),
            ('a specification of that name', v('spec fn free(n: int) -> int { n }'), 'gone'), ('a specification beside it', v('spec fn free(n: int) -> int { n }') + given, 'same'), ('a repaired copy beside the given one', v(right) + given, 'same'), ('the given text in a comment', right + '/* ' + given.replace('// a note', '') + ' */', 'other'),
            ('the body in a string', right + 'const S: &str = "fn free() { 1 }";', 'other'), ('a brace in a string within', given.replace('let h', 'let s = "}"; let h'), 'grown')]
    A = bodies(given)['free'][0]; bad = [(what, state(A, bodies(t).get('free')), want) for what, t, want in arms if state(A, bodies(t).get('free')) != want]
    if home(given, right) != ['free']: bad.append(('the home of the defect', home(given, right)))
    if home(given, given): bad.append(('no defect, and a home', home(given, given)))
    if home(given, right.replace('fn other() { 1 }', '')) != ['free', 'other']: bad.append(('a function that the reference has not', home(given, right.replace('fn other() { 1 }', ''))))
    more = population_arms(); bad += [x for x in more if x[1] != x[2]]
    print('self-test: %d arms, not as they should be: %s' % (len(arms) + 3 + len(more), bad or 'none')); return not bad


def population_arms():
    """(what, what population() says, what it should say) for the list of cells as it stands and with one fault in a table"""
    real = globals()['rows']; M, L4 = 'harness/systems-v3/CELLMAP-correctness-tables-v3-2026-10-01.tsv', 'evidence/level4-cells-2026-12-23/cells.tsv'; out = []; key = lambda r: (r['model'], r['problem'], r['arm'], r['extras'])
    B, F = real(M), real(L4); mine = [r for r in B if r['field'] == 'brownfield' and r['status'] == 'DONE']; one = next(r for r in mine if r['cell'] != 'COUNT'); both = next(r for r in mine if r['cell'] == 'COUNT'); named = {r['cell'] for r in mine}; four = next(r for r in F if r['cell'] in named)
    three = 'a condition of record without its three cells'
    for what, table, want in (('as it stands', {}, 'accepted'), ('a cell of record gone', {M: [r for r in B if r is not one]}, three), ('a condition with its COUNT row alone', {M: [r for r in B if r not in mine or r['cell'] == 'COUNT' or key(r) != key(both)]}, three),
                              ('a fourth cell', {M: B + [dict(one, cell='x')]}, three), ('a cell twice', {M: B + [one]}, one['cell']), ('level 4 has a cell in another arm', {L4: [dict(r, arm='x') if r is four else r for r in F]}, four['cell'])):
        globals()['rows'] = lambda p, table=table: table[p] if p in table else real(p)
        try: population(); got = 'accepted'
        except AssertionError as e: got = e.args[0][0] if isinstance(e.args[0], tuple) else e.args[0]
        finally: globals()['rows'] = real
        out.append((what, got, want))
    return out


if __name__ == '__main__':
    if '--self-test' in sys.argv or '--selftest' in sys.argv:      # the second word is the one that scripts/run_selftests.py says
        sys.exit(0 if self_test() else 1)
    if '--read' in sys.argv:
        read(*sys.argv[2:5]); sys.exit(0)
    if '--tally' in sys.argv:
        print(tables()); sys.exit(0)
    if '--check' in sys.argv:
        with open(os.path.join(D, 'README.md'), encoding='utf-8') as f: ok = tables() in f.read()
        print('the tables of README.md are those of given.tsv' if ok else 'RED: the tables of README.md are not those of given.tsv'); sys.exit(0 if ok else 1)
    sys.exit(__doc__)

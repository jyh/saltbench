#!/usr/bin/env python3
"""contracts.py HOME_OF_THE_CELLS > contracts.tsv | --tally | --check | --self-test
For each function of the customer's interface, in the file that each salt-diet cell of record delivered: does Verus read it, and is anything said of what it returns or leaves behind?

  contract   inside `verus!`, and its signature has an `ensures` or a `returns` clause
  silent     inside `verus!`, and it has neither: Verus checks the body for overflow, bounds and the preconditions of what it calls, and nothing is claimed of the result
  external   inside `verus!`, marked `external_body` or `external`: its contract, if it has one, is assumed
  outside    not inside `verus!`: Verus never reads it
  absent     no function of that name in the file

The same is asked of `check_trace`, which is no function of the interface and has a column of its own: it judges a recorded trace by the statement.

`0 errors` is true of a file whatever these say. `contract` says only that a clause is there; a clause that speaks of a length, or that is always true, counts too, so every count of `contract` is an
upper bound for what is proved. HOME is read on the run box; no cell is changed. --tally prints the tables of README.md from contracts.tsv and from the reading of 2026-12-22; --check compares them."""
import collections, csv, os, re, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); BEFORE = os.path.join(H, '../verus-hidden-assumes-2026-12-22'); sys.path.insert(0, BEFORE)
import tally
FIRST = {'Crc32': 'crc32', 'LRU': 'new get put len capacity key_at val_at', 'LZW': 'encode decode', 'FreeList': 'new malloc free free_head arena_word set_arena_word', 'Paxos': 'initial step_enabled is_chosen is_proposed'}
LATER = {'Crc32': 'crc_init crc_update crc_finish', 'LRU': 'peek', 'LZW': 'encode12 decode12'}      # what the change request, or the brownfield card, adds
WORDS = ('contract', 'silent', 'external', 'outside', 'absent')
ITEM = re.compile(r'\s*(?:$|\}|\)|\]|#|;|(?:pub|fn|impl|spec|proof|open|closed|broadcast|struct|enum|const|type|mod|use|trait|exec|unsafe|static|macro_rules|global|verus|uninterp|axiom|tracked|ghost)\b)')


def bare(t):
    """the text with comments, strings and characters blanked, at the same places"""
    out, i, n = [], 0, len(t)
    while i < n:
        m = re.compile(r'//[^\n]*|b?r(#*)".*?"\1|b?"(?:\\.|[^"\\])*"|b?\'(?:\\(?:x..|u\{[^}]*\}|.)|[^\\\'])\'', re.S).match(t, i)
        if m:
            out.append(re.sub(r'[^\n]', ' ', m[0])); i = m.end()
        elif t.startswith('/*', i):
            d, j = 1, i + 2
            while d and j < n:
                k = 2 if t[j:j + 2] in ('/*', '*/') else 1; d += {'/*': 1, '*/': -1}.get(t[j:j + 2], 0); j += k
            out.append(re.sub(r'[^\n]', ' ', t[i:j])); i = j
        else:
            out.append(t[i]); i += 1
    return ''.join(out)


def close(t, i):
    """the place behind the bracket that closes the one at i"""
    d = 0
    for j in range(i, len(t)):
        d += (t[j] in '([{') - (t[j] in ')]}')
        if not d:
            return j + 1
    return len(t)


def signature(t, i):
    """from behind the function's name to the brace that opens its body. A brace in a clause (a match, an if, a block) is one behind which no new item begins"""
    j = i
    while j < len(t):
        if t[j] in '([':
            j = close(t, j)
        elif t[j] == '{':
            e = close(t, j)
            if ITEM.match(t, e):
                return t[i:j]
            j = e
        elif t[j] == ';':
            return t[i:j]
        else:
            j += 1
    return t[i:]


def says(text, name):
    t = bare(text); spans = [(m.end() - 1, close(t, m.end() - 1)) for m in re.finditer(r'\bverus!\s*[({\[]', t)]; got = []
    for m in re.finditer(r'\bfn\s+%s\b' % name, t):
        head = re.split(r'[;{}]', t[:m.start()])[-1]
        if re.search(r'\b(?:spec|proof|axiom)\b', head.split(']')[-1]):
            continue
        if not any(a < m.start() < b for a, b in spans):
            got.append('outside')
        elif re.search(r'#\s*\[[^\]]*\bexternal', head):
            got.append('external')
        else:
            got.append('contract' if re.search(r'\b(?:ensures|returns)\b', signature(t, m.end())) else 'silent')
    return min(got, key=WORDS.index) if got else 'absent'      # two of one name (a helper, or a trait's): the better one is taken


def read(home):
    print('model\tproblem\tfield\textras\troot\tcell\t' + '\t'.join(WORDS) + '\twhich\tcheck_trace')
    for r in tally.rows('cells.tsv'):
        with open(os.path.join(home, r['root'], r['cell'], 'repo/solution.rs'), encoding='utf-8', errors='replace') as f:
            text = f.read()
        names = FIRST[r['problem']].split(); later = [n for n in LATER.get(r['problem'], '').split() if says(text, n) != 'absent']
        got = [(n, says(text, n)) for n in names + later]; c = collections.Counter(w for _, w in got)
        print('\t'.join([r[k] for k in ('model', 'problem', 'field', 'extras', 'root', 'cell')] + [str(c[w]) for w in WORDS] + [' '.join('%s:%s' % x for x in got), says(text, 'check_trace')]))


def tables():
    with open(os.path.join(H, 'contracts.tsv'), encoding='utf-8') as f:
        R = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    V = {(r['root'], r['cell']): tally.cls(r) for r in tally.rows('cells.tsv')}
    assert len(R) == len(V) == len({(r['root'], r['cell']) for r in R}) and all((r['root'], r['cell']) in V for r in R), 'not the same cells as in the reading of 2026-12-22'
    n = lambda r: sum(int(r[w]) for w in WORDS); good = [r for r in R if V[r['root'], r['cell']] == tally.PROVED]; models = sorted({r['model'] for r in R})
    kind = lambda r: 0 if int(r['contract']) == n(r) else 1 if int(r['contract']) else 2
    out = ['%d files; %d of them verify with nothing assumed. Of those:' % (len(R), len(good)), '', '| model | files that verify, nothing assumed | every function of the interface has a contract | some have | none has |', '|---|---|---|---|---|']
    for m in models + ['all']:
        x = [r for r in good if m in (r['model'], 'all')]; c = collections.Counter(map(kind, x)); out.append('| %s | %d | %d | %d | %d |' % (m, len(x), c[0], c[1], c[2]))
    out += ['', '| model | functions of the interface in those files | contract | silent | outside `verus!` |', '|---|---|---|---|---|']
    for m in models + ['all']:
        x = [r for r in good if m in (r['model'], 'all')]; s = {w: sum(int(r[w]) for r in x) for w in WORDS}; assert s['external'] == s['absent'] == 0
        out.append('| %s | %d | %d | %d | %d |' % (m, sum(map(n, x)), s['contract'], s['silent'], s['outside']))
    out += ['', '| problem | files that verify, nothing assumed | every function | some | none |', '|---|---|---|---|---|']
    for p in FIRST:
        x = [r for r in good if r['problem'] == p]; c = collections.Counter(map(kind, x)); out.append('| %s | %d | %d | %d | %d |' % (p, len(x), c[0], c[1], c[2]))
    x = [r for r in good if kind(r) == 2]; c = collections.Counter(r['check_trace'] for r in x)
    out += ['', 'Of the %d files in which no function of the interface has a contract, `check_trace`, the program that judges a trace by the statement, has one in %d; it is silent in %d, outside `verus!` in %d and absent in %d.' % (len(x), c['contract'], c['silent'], c['outside'], c['absent'])]
    return '\n'.join(out)


def self_test():
    v = lambda body: 'use vstd::prelude::*;\nverus! {\n' + body + '\n}\n'
    arms = [('a contract', v('pub fn f(a: u8) -> (r: u8)\n ensures r == a\n{ a }'), 'contract'), ('nothing said', v('pub fn f(a: u8) -> (r: u8) { a }'), 'silent'), ('only a precondition', v('pub fn f(a: u8) -> u8 requires a < 9 { a }'), 'silent'),
            ('outside', 'pub fn f(a: u8) -> u8 { a }\n' + v('spec fn g() -> bool { true }'), 'outside'), ('behind the macro', v('fn g() {}') + 'pub fn f() {}', 'outside'), ('taken on trust', v('#[verifier::external_body]\npub fn f() -> (r: u8) ensures r == 1 { 2 }'), 'external'),
            ('a comment that says ensures', v('pub fn f() -> u8 /* ensures r == 1 */ // ensures\n{ 1 }'), 'silent'), ('ensures in the body alone', v('pub fn f() { loop ensures true { break; } }\nfn g() ensures true {}'), 'silent'),
            ('a match before the clause', v('pub fn f(a: Option<u8>) -> (r: u8)\n requires match a { Some(x) => x < 9, None => true },\n ensures r < 9\n{ 1 }\nfn g() {}'), 'contract'),
            ('a match in the precondition, and no more', v('pub fn f(a: Option<u8>) -> (r: u8)\n requires match a { Some(x) => x < 9, None => true }\n{ 1 }\nfn g() ensures true {}'), 'silent'),
            ('an if in the clause', v('pub fn f(a: u8) -> (r: u8)\n requires if a > 1 { a < 9 } else { true },\n ensures r < 9 { 1 }'), 'contract'), ('returns', v('pub fn f(a: u8) -> u8 returns a { a }'), 'contract'),
            ('a brace in a string', 'const S: &str = "verus! {";\nconst C: char = \'{\';\npub fn f() {}\n' + v('fn g() {}'), 'outside'), ('a brace in a string within', v('fn g() { let s = "}"; let c = \'}\'; }\npub fn f() -> (r: u8) ensures r == 1 { 1 }'), 'contract'),
            ('a spec function of that name', v('pub open spec fn f() -> u8 { 1 }'), 'absent'), ('a spec function beside it', v('spec fn f() -> u8 { 1 }') + 'pub fn f() {}', 'outside'), ('a longer name', v('pub fn f2() ensures true {}'), 'absent'),
            ('in an impl', v("impl T {\n    pub fn new(n: usize) -> (s: Self) { T { n } }\n    pub fn f(&self) -> (r: u8)\n        ensures r == self.a@,\n    { self.a }\n}"), 'contract'), ('silent before one that speaks', v('impl T { pub fn f(&self) -> u8 { 1 }\n pub fn g(&self) -> (r: u8) ensures r == 1 { 1 } }'), 'silent'),
            ('a lifetime', v("pub fn f<'a>(x: &'a [u8]) -> (r: &'a [u8]) ensures r@ == x@ { x }"), 'contract'), ('a type with braces behind it', v('pub fn f() -> (r: [u8; 2]) ensures r@.len() == 2 { [1; 2] }\n#[derive(Clone)] struct S {}'), 'contract')]
    bad = [(what, says(text, 'f'), want) for what, text, want in arms if says(text, 'f') != want]
    print('self-test: %d arms, not as they should be: %s' % (len(arms), bad or 'none')); return not bad


if __name__ == '__main__':
    if '--self-test' in sys.argv:
        sys.exit(0 if self_test() else 1)
    if '--tally' in sys.argv:
        print(tables()); sys.exit(0)
    if '--check' in sys.argv:
        with open(os.path.join(H, 'README.md'), encoding='utf-8') as f:
            ok = tables() in f.read()
        print('TALLY', 'ok' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    read(sys.argv[1])

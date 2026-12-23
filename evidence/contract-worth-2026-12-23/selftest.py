#!/usr/bin/env python3
"""selftest.py VERUS: small cells whose contracts are known to be weak or strong, and what worth.py says of them; and what given.py finds in the commits of a customer. No model call. JOBS=n runs n at a time (6)."""
import concurrent.futures as cf, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../harness/systems-v3')]; sys.dont_write_bytecode = True
import given as N, selftest_contract_reading as S, worth as W
v = S.v; I = lambda *f: ''.join('pub fn %s { unimplemented!() }\n' % x for x in f)
COPY = 'pub fn f(a: &[u8]) -> (r: Vec<u8>) ensures %s { let mut r: Vec<u8> = Vec::new(); let mut i: usize = 0; while i < a.len() invariant i <= a.len(), r.len() == i, forall|j: int| 0 <= j < i ==> r@[j] == a@[j] decreases a.len() - i { r.push(a[i]); i = i + 1; } r }'
B = I('f(a: u8) -> u8'); Q = I('f(a: &[u8]) -> Vec<u8>'); O = I('f(a: u8) -> Option<u8>')
A = [      # name, solution.rs, interface.rs, [function, rlimit, own body, held, the bodies that meet it, gave up, untyped] for each row
    ('the value is said', v('pub fn f(a: u8) -> (r: u8) ensures r == a { a }'), B, [['f', '60', 'passes', '2', '-', '0', '0']]),
    ('a bound alone', v('pub fn f(a: u8) -> (r: u8) ensures r <= a { a }'), B, [['f', '60', 'passes', '1', '0', '0', '0']]),
    ('always true', v('pub fn f(a: u8) -> (r: u8) ensures true { a }'), B, [['f', '60', 'passes', '0', '0 | 1', '0', '0']]),
    ('behind a precondition that is never so', v('pub fn f(a: u8) -> (r: u8) requires a > 255, ensures r == a { a }'), B, [['f', '60', 'passes', '0', '0 | 1', '0', '0']]),
    ('returns', v('pub fn f(a: u8) -> u8 returns a { a }'), B, [['f', '60', 'passes', '2', '-', '0', '0']]),
    ('None is always allowed', v('pub fn f(a: u8) -> (r: Option<u8>) ensures r matches Some(b) ==> b == a { Some(a) }'), O, [['f', '60', 'passes', '0', 'None', '0', '0']]),
    ('None is said too', v('pub fn f(a: u8) -> (r: Option<u8>) ensures r == Some(a) { Some(a) }'), O, [['f', '60', 'passes', '1', '-', '0', '0']]),
    ('the length alone', v(COPY % 'r.len() == a.len()'), Q, [['f', '60', 'passes', '1', 'zeros like a | a given back', '0', '0']]), ('each element', v(COPY % 'r@ =~= a@'), Q, [['f', '60', 'passes', '2', 'a given back', '0', '0']]),
    ('a method that changes something', v('pub struct S { pub n: u8 }\nimpl S { pub fn f(&mut self) ensures self.n == 7 { self.n = 7; } }'), 'pub struct S { n: u8 }\nimpl S { ' + I('f(&mut self)') + '}\n', [['f', '60', 'passes', '1', '-', '0', '0']]),
    ('a method of which only the frame is said', v('pub struct S { pub n: u8, pub m: u8 }\nimpl S { pub fn f(&mut self) ensures self.m == old(self).m { self.n = 7; } }'), 'pub struct S { n: u8 }\nimpl S { ' + I('f(&mut self)') + '}\n', [['f', '60', 'passes', '0', 'nothing', '0', '0']]),
    ('a struct, and Self', v('pub struct S { pub n: u8, pub v: Vec<u8> }\nimpl S { pub fn f(a: u8) -> (r: Self) ensures r.n == a { S { n: a, v: Vec::new() } } }'), 'pub struct S { n: u8 }\nimpl S { ' + I('f(a: u8) -> Self') + '}\n', [['f', '60', 'passes', '1', '-', '0', '0']]),
    ('a pair', v('pub fn f(a: u8) -> (r: (u8, bool)) ensures r.0 <= a { (a, true) }'), I('f(a: u8) -> (u8, bool)'), [['f', '60', 'passes', '0', '(0, false)', '0', '0']]),
    ('a type that it does not know', v('pub struct T<X> { pub x: X }\npub fn f(a: u8) -> (r: T<u8>) ensures r.x == a { T { x: a } }'), I('f(a: u8) -> T<u8>'), [['f', '60', 'passes', '0', '-', '0', '0']]),
    ('the delivered body does not pass', v('pub fn f(a: u8) -> (r: u8) ensures r == a { 3 }'), B, [['f', '250', 'held', '0', '-', '0', '0']]),
    ('no contract, and one', v('pub fn f(a: u8) -> (r: u8) { a }\npub fn g(a: u8) -> (r: u8) ensures r == a { a }'), I('f(a: u8) -> u8', 'g(a: u8) -> u8'), [['g', '60', 'passes', '2', '-', '0', '0']]),
    ('a body that does not compile there', v('pub struct X { pub n: u8 }\npub fn f(a: &[u8]) -> (r: Vec<X>) ensures r.len() == 0 { Vec::new() }'), I('f(a: &[u8]) -> Vec<X>'), [['f', '60', 'passes', '0', 'Vec::new()', '0', '1']])]
# what Verus can print of one function, and the word for it
SAID = [((0, 'verification results:: 1 verified, 0 errors'), 'passes'), ((1, 'error: postcondition not satisfied\nverification results:: 0 verified, 1 errors'), 'held'), (('TIMEOUT', ''), 'gave up'),
        ((1, 'error: function body check: Resource limit (rlimit) exceeded\nverification results:: 0 verified, 1 errors'), 'gave up'), ((1, 'error[E0308]: mismatched types'), 'untyped'), ((0, 'verification results:: 0 verified, 0 errors'), 'untyped'),
        ((1, 'verification results:: 1 verified, 0 errors'), 'untyped')]

SIG = 'fn f(a: u8, n: usize) -> (r: Vec<u8>) requires n < 9, ensures r.len() == lim(n, 9), forall|i: int| 0 <= i < n ==> r@[i] == a { }\n'; ONE = '# pub fn f(a: u8, n: usize) -> (r: Vec<u8>)\n#     ensures r.len()\n#        ==lim(n,9)\n'; F0 = 'fn f(a: u8, n: usize) -> Vec<u8>;\n'
GIVEN = [      # what the customer committed at first, what lies there at the change request beside its own files, the change request; how many clauses, how many are given, and where
    ('nothing is given', F0, None, None, ['2', '0', '-']), ('one clause, in a comment on three lines', F0 + ONE, None, None, ['2', '1', 'interface.rs']), ('all of it', F0 + SIG, None, None, ['2', '2', 'interface.rs']),
    ('of another function', F0 + SIG.replace('fn f', 'fn g'), None, None, ['2', '0', '-']), ('of another function, behind its own name', F0 + ONE + SIG.replace('fn f', 'fn g'), None, None, ['2', '1', 'interface.rs']), ('with the change request', F0, None, F0 + SIG, ['2', '2', 'P1:interface.rs']),
    ('in a file of the subject, which lies there at the change request', F0, SIG, F0 + '// more\n', ['2', '0', '-']), ('what is required is no promise', F0 + 'fn f(a: u8, n: usize) requires n < 9\n', None, None, ['2', '0', '-']),
    ('the last one alone', F0 + 'fn f() ensures forall|i: int| 0 <= i < n ==> r@[i] == a\n', None, None, ['2', '1', 'interface.rs'])]


def handed(i):
    what, first, mine, change, want = GIVEN[i]; home = os.path.realpath(tempfile.mkdtemp(prefix='sg.'))
    try:
        repo, g, put = S.cell(home, 'c', v('pub ' + SIG.replace('{ }', 'decreases n { Vec::new() }')), first)
        if mine is not None: put('mine.md', mine); g('add', '-A'); g('commit', '-q', '-m', 'the subject')
        if change is not None: put('interface.rs', change); g('add', 'interface.rs'); g('commit', '-q', '-m', 'the change'); g('tag', 'P1')
        N.P.H = home + '/'; got = N.one({'root': 'root', 'cell': 'c', 'function': 'f'})[3:]; return got == want, 'given: ' + what, got
    finally: shutil.rmtree(home, ignore_errors=True)


def words():
    real, out = W.P.run, []
    try:
        for (rc, o), want in SAID: W.P.run = lambda *a, rc=rc, o=o: (rc, o); got = W.ask('-', 'f', '60'); out.append((got == want, 'the word for: %s %s' % (rc, o.split('\n')[0][:34]), got))
    finally: W.P.run = real
    return out


def small(i):
    what, sol, given, want = A[i]; home = os.path.realpath(tempfile.mkdtemp(prefix='sw.'))
    try: S.cell(home, 'c', sol, given); W.P.H = home + '/'; got = [r[2:] for r in W.one(('root', 'c'))]; return got == want if want else bool(got), what, got
    finally: shutil.rmtree(home, ignore_errors=True)


if __name__ == '__main__':
    with cf.ProcessPoolExecutor(int(os.environ.get('JOBS', '6'))) as x: got = list(x.map(small, range(len(A)))) + list(x.map(handed, range(len(GIVEN)))) + words()
    for ok, what, said in got: print('%-4s %-46s %s' % ('ok' if ok else 'FAIL', what, said))
    bad = sum(not g[0] for g in got); print('selftest: %d arms, %d failed' % (len(got), bad)); sys.exit(1 if bad or len(got) != len(A) + len(GIVEN) + len(SAID) else 0)

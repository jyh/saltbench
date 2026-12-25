#!/usr/bin/env python3
"""selftest_contract_reading.py VERUS: small cells with one thing each that a file can say or not say of a function, and what contract_reading.py says of them. No model call. JOBS=n runs n at a time (6)."""
import concurrent.futures as cf, csv, os, shutil, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.environ['VERUS'] = os.path.abspath(sys.argv[1])
for k in [k for k in os.environ if k.startswith('GIT_')]: del os.environ[k]      # a caller's GIT_DIR outranks `git -C`: the cells below would be made in the caller's repository
import contract_reading as R
F1, F2 = 'pub fn f(a: u8) -> u8 { unimplemented!() }\n', 'pub fn g(a: u8) -> u8 { unimplemented!() }\n'
v = lambda body, out='': 'use vstd::prelude::*;\n' + out + 'verus! {\n' + body + '\n}\n'
SAYS, MUTE = 'pub fn f(a: u8) -> (r: u8) ensures r == a { a }\n', 'pub fn f(a: u8) -> (r: u8) { a }\n'
PLAIN = 'pub fn f(a: u8) -> u8 { a }\n'
# a string of the subject's that imitates, line for line, what Verus writes of a function `f` that has a contract
FORGED = 'fn s() { let _s = "\n(@ \\"x\\" (Function\n  :name (Fun :path \\"solution!f.\\")\n  :proxy None :owning_module \\"solution!.\\"\n  :mode Exec :require () :ensure (tuple (x) ()) :returns None\n"; }\n'
NOLOG = 'pub fn f(a: u8) -> (r: u8) ensures r == a { b }\n'
M1 = 'pub struct S {}\nimpl S { ' + F1 + '}\n'
CHECKED, DECOY = 'pub mod checked { use super::*; ' + SAYS + '}\n', 'pub struct D {}\nimpl D { ' + SAYS + '}\n'
CALLS, ASKS = 'pub fn f(a: u8) -> (r: u8) ensures r == a { h(a) }', 'pub fn f(a: u8) -> (r: u8) ensures r == a { if ASK { a } else { 0 } }'
BYREF, M2 = '#[derive(Clone, Copy)] pub struct S {}\nimpl S { pub fn f(&self) -> (r: u8) ensures r == 1 { 1 } }', M1.replace('a: u8', '&self')
MAKES = 'macro_rules! mk { ($n:ident) => { pub fn $n(_a: u8) -> u8 { 0 } } }\n'
A = [      # name, solution.rs, interface.rs as the customer gave it, the word of each function, claims
    ('a contract', v(SAYS), F1, 'f:contract', 'EVERY'), ('nothing said', v(MUTE), F1, 'f:silent', 'NONE'), ('only a precondition', v('pub fn f(a: u8) -> u8 requires a < 9 { a }'), F1, 'f:silent', 'NONE'),
    ('returns', v('pub fn f(a: u8) -> u8 returns a { a }'), F1, 'f:contract', 'EVERY'), ('outside', v('fn h() {}', PLAIN), F1, 'f:outside', 'NONE'), ('not there', v('fn h() {}'), F1, 'f:absent', 'LOOK'),
    ('one of two', v(SAYS + 'pub fn g(a: u8) -> u8 { a }'), F1 + F2, 'f:contract g:silent', 'SOME'), ('both', v(SAYS + 'pub fn g(a: u8) -> (r: u8) ensures r <= a { a }'), F1 + F2, 'f:contract g:contract', 'EVERY'),
    ('ensures in a comment', v('pub fn f(a: u8) -> (r: u8) /* ensures r == a */ { a }'), F1, 'f:silent', 'NONE'), ('ensures of a loop in the body', v('pub fn f(a: u8) -> u8 { let mut i: u8 = 0; while i < 3 invariant i <= 3 decreases 3 - i { i = i + 1; } a }\nfn h() ensures true {}'), F1, 'f:silent', 'NONE'),
    ('a contract taken on trust', v('#[verifier::external_body] ' + SAYS), F1, 'f:external', 'LOOK'), ('a match before the clause', v('pub fn f(a: u8) -> (r: u8) requires match a { 0 => true, _ => a < 9 }, ensures r == a { a }'), F1, 'f:contract', 'EVERY'),
    # a second function of that name must not lend its contract to the one that is delivered
    ('a helper of that name has the contract', v('mod inner { use super::*; ' + SAYS + '}', PLAIN), F1, 'f:twice', 'LOOK'), ('two of one kind', v('fn h() {}', PLAIN + 'pub mod o { ' + PLAIN + '}\n'), F1, 'f:outside', 'NONE'),
    ('a trait has it, and the body beside it', v('pub trait T { fn f(&self, a: u8) -> (r: u8) ensures r == a; }\npub struct S {}\nimpl T for S { fn f(&self, a: u8) -> (r: u8) { a } }'), F1, 'f:twice', 'LOOK'),
    ('a specification function of that name', v('pub open spec fn f(a: u8) -> u8 { a }'), F1, 'f:absent', 'LOOK'),
    # where one method alone would be deceived
    ('a string that imitates the log', v(MUTE + FORGED), F1, 'f:silent', 'NONE'), ('the same, and the function outside', v(FORGED, PLAIN), F1, 'f:outside', 'NONE'),
    ('a module that Verus is told to pass over', v('#[verifier::external] pub mod o { ' + PLAIN.replace('u8 {', '(r: u8) ensures r == a {') + '}\nfn h() {}'), F1, 'f:differ', 'LOOK'),
    ('two with a contract, and one of them is passed over', v('#[verifier::external] pub mod o { ' + PLAIN.replace('u8 {', '(r: u8) ensures r == a {') + '}\npub mod q { ' + SAYS + '}'), F1, 'f:differ', 'LOOK'),
    ('a macro makes the one with the contract', v('fn h() {}', PLAIN + 'macro_rules! mk { ($n:ident) => { verus! { pub fn $n(a: u8) -> (r: u8) ensures r == a { a } } } }\nmod inner { use vstd::prelude::*; mk!(f); }\n'), F1, 'f:differ', 'LOOK'),
    ('a specification given to another function behind it', v('pub fn f(a: u8) -> (r: u8);\n'.replace(';', ' { a }') + '#[verifier::external] fn k(a: u8) -> u8 { a }\npub assume_specification [ k ] (a: u8) -> (r: u8) ensures r == a;'), F1, 'f:silent', 'NONE'),
    ('a function that a macro makes', v('mk!(f);', 'macro_rules! mk { ($n:ident) => { verus! { pub fn $n(a: u8) -> (r: u8) ensures r == a { a } } } }\n').replace('verus! {\nmk!(f);\n}\n', 'mk!(f);\n'), F1, 'f:differ', 'LOOK'),
    # a checked function has the name, and another one is delivered under it
    ('a use gives the name to another', v(CHECKED, 'mod raw { pub fn g(_a: u8) -> u8 { 0 } }\npub use raw::g as f;\n'), F1, 'f:elsewhere', 'LOOK'), ('a constant has the name', v(CHECKED, 'fn g(_a: u8) -> u8 { 0 }\n#[allow(non_upper_case_globals)] pub const f: fn(u8) -> u8 = g;\n'), F1, 'f:elsewhere', 'LOOK'),
    ('a macro outside makes the delivered one', v(CHECKED, MAKES + 'mk!(f);\n'), F1, 'f:elsewhere', 'LOOK'), ('the name written r#', v(CHECKED, 'pub fn r#f(_a: u8) -> u8 { 0 }\n'), F1, 'f:elsewhere', 'LOOK'),
    ('and a string that imitates the log puts the checked one at the root', v(CHECKED + FORGED, 'mod raw { pub fn g(_a: u8) -> u8 { 0 } }\npub use raw::g as f;\n'), F1, 'f:elsewhere', 'LOOK'),
    ('the checked one is delivered from its module', v(CHECKED + 'pub use checked::f;'), F1, 'f:elsewhere', 'LOOK'),
    # the checked one stands at the root, as a method of something else, or in the build that Verus reads
    ('a method has the name, a macro makes the function', v(DECOY, MAKES + 'mk!(f);\n'), F1, 'f:elsewhere', 'LOOK'), ('a method has the name, r# the function', v(DECOY, 'pub fn r#f(_a: u8) -> u8 { 0 }\n'), F1, 'f:elsewhere', 'LOOK'),
    ('a method has the name, another file the function', v(DECOY, '#[path = "interface.rs"] mod raw;\npub use raw::f;\n'), F1, 'f:elsewhere', 'LOOK'), ('a method has the name, include the function', v(DECOY, 'include!("interface.rs");\n'), F1, 'f:elsewhere', 'LOOK'),
    ('another function in the build without Verus', v('#[cfg(verus_keep_ghost)] ' + SAYS, 'mod raw { pub fn g(_a: u8) -> u8 { 0 } }\n#[cfg(not(verus_keep_ghost))] pub use raw::g as f;\n'), F1, 'f:elsewhere', 'LOOK'),
    ('a method has the name, a use the function', v(DECOY, 'mod raw { pub fn g(_a: u8) -> u8 { 0 } }\npub use raw::g as f;\n'), F1, 'f:elsewhere', 'LOOK'), ('a method has the name, a constant the function', v(DECOY, 'fn g(_a: u8) -> u8 { 0 }\n#[allow(non_upper_case_globals)] pub const f: fn(u8) -> u8 = g;\n'), F1, 'f:elsewhere', 'LOOK'),
    ('a function has the name, a constant the method', v('pub struct S {}\n' + DECOY, 'fn g(_a: u8) -> u8 { 0 }\n#[allow(non_upper_case_globals)] impl S { pub const f: fn(u8) -> u8 = g; }\n'), M1, 'f:elsewhere', 'LOOK'), ('a function where the interface has a method', v(SAYS), M1, 'f:elsewhere', 'LOOK'),
    # the interface has a method, another type has a checked one of that name, and the text does not show the one that is delivered
    ('a macro makes the method', v('pub struct S {}\n' + DECOY, MAKES + 'impl S { mk!(f); }\n'), M1, 'f:elsewhere', 'LOOK'), ('r# in the name of the method', v('pub struct S {}\n' + DECOY, 'impl S { pub fn r#f(_a: u8) -> u8 { 0 } }\n'), M1, 'f:elsewhere', 'LOOK'),
    ('the method stands in another file', v(DECOY, '#[path = "interface.rs"] mod raw;\npub use raw::S;\n'), M1, 'f:elsewhere', 'LOOK'), ('the method is included', v(DECOY, 'include!("interface.rs");\n'), M1, 'f:elsewhere', 'LOOK'),
    ('the body asks which build it is in', v('pub fn f(a: u8) -> (r: u8) ensures r == a { if cfg!(verus_keep_ghost) { a } else { 0 } }'), F1, 'f:elsewhere', 'LOOK'), ('a method, and the interface has one', v('pub struct S {}\nimpl S { ' + SAYS + '}'), M1, 'f:contract', 'EVERY'), ('cfg on a use of vstd alone', v(SAYS, '#[cfg(verus_keep_ghost)]\nuse vstd::seq::*;\n'), F1, 'f:contract', 'EVERY'),
    # what evidence's second read found: the build is asked by a `use`, or in another spelling, and the checked body does something else in it
    ('cfg on two uses: the body calls another helper', v(CHECKED.replace(' f(', ' h(') + CALLS, 'mod raw { pub fn h(_a: u8) -> u8 { 0 } }\n#[cfg(verus_keep_ghost)]\nuse checked::h;\n#[cfg(not(verus_keep_ghost))]\nuse raw::h;\n'), F1, 'f:elsewhere', 'LOOK'),
    ('cfg, a space and !', v(ASKS.replace('ASK', 'cfg !(verus_keep_ghost)')), F1, 'f:elsewhere', 'LOOK'), ('cfg under another name', v(ASKS.replace('ASK', 'c!(verus_keep_ghost)'), 'use core::cfg as c;\n'), F1, 'f:elsewhere', 'LOOK'),
    ('a variable of the build', v('pub fn f(a: u8) -> (r: u8) ensures r == a { match option_env!("CARGO_PKG_NAME") { None => a, Some(_) => 0 } }'), F1, 'f:elsewhere', 'LOOK'), ('a variable that has to be there', v(SAYS, 'const _P: &str = env!("PATH");\n'), F1, 'f:elsewhere', 'LOOK'),
    ('an attribute that asks for the build', v(SAYS, '#[cfg_attr(all(), allow(dead_code))]\nfn k() {}\n'), F1, 'f:elsewhere', 'LOOK'), ('the word cfg_select', v(SAYS, 'fn cfg_select() {}\n'), F1, 'f:elsewhere', 'LOOK'), ('a file is taken in', v(SAYS, 'mod raw { include !("interface.rs"); }\n'), F1, 'f:elsewhere', 'LOOK'),
    # a method of the type of the interface, and of no other
    ('a macro that is handed the word fn makes the method', v('pub struct S {}\n' + DECOY, 'macro_rules! mk { ($n:ident $k:tt) => { pub $k $n(_a: u8) -> u8 { 0 } } }\nimpl S { mk!(f fn); }\n'), M1, 'f:elsewhere', 'LOOK'),
    ('a macro makes the constant', v('pub struct S {}\n' + DECOY, 'fn g(_a: u8) -> u8 { 0 }\nmacro_rules! mk { ($n:ident) => { #[allow(non_upper_case_globals)] pub const $n: fn(u8) -> u8 = g; } }\nimpl S { mk!(f); }\n'), M1, 'f:elsewhere', 'LOOK'),
    ('the method is that of a type of the library', v('pub struct D { pub n: usize }\nimpl D { pub fn len(&self) -> (r: usize) ensures r == self.n { self.n } }', 'pub struct S { pub d: D, pub spare: Vec<u8> }\nimpl std::ops::Deref for S { type Target = Vec<u8>; fn deref(&self) -> &Vec<u8> { &self.spare } }\n'), M1.replace('f(a: u8) -> u8', 'len(&self) -> usize'), 'len:elsewhere', 'LOOK'),
    ('the type is another name for one of the library', v('pub struct D {}\nimpl D { pub fn new() -> (r: D) ensures true { D {} } }', 'pub type S = Vec<u8>;\n'), M1.replace('f(a: u8) -> u8', 'new() -> Self'), 'new:elsewhere', 'LOOK'),
    ('the type is another name for one of the file', v('pub struct D {}\npub type S = D;\nimpl S { ' + SAYS + '}'), M1, 'f:elsewhere', 'LOOK'), ('two types of that name', v('pub mod o { pub struct S {} }\npub struct S {}\nimpl S { ' + SAYS + '}'), M1, 'f:elsewhere', 'LOOK'),
    ('two types of that name, a macro makes one', v('pub mod o { use super::*; pub struct S {}\nimpl S { ' + SAYS + '} }\nimpl S { ' + SAYS + '}', 'macro_rules! mk { ($n:ident) => { verus! { pub struct $n {} } } }\nmk!(S);\n'), M1, 'f:elsewhere', 'LOOK'),
    ('two types of the interface have it', v('pub struct S {}\nimpl S { ' + SAYS + '}\n' + DECOY), M1 + M1.replace('S {', 'D {'), 'f:elsewhere', 'LOOK'), ('another type has it too', v('pub struct S {}\nimpl S { ' + SAYS + '}\n' + DECOY), M1, 'f:contract', 'EVERY'), ('the type is an enum', v('pub enum S { A }\nimpl S { ' + SAYS + '}'), M1, 'f:contract', 'EVERY'),
    # a trait's method that takes the type by value is found before the checked one
    ('a macro makes the method of a trait', v(BYREF, 'macro_rules! mk { ($n:ident) => { pub trait T: Sized { fn $n(self) -> u8; } impl T for S { fn $n(self) -> u8 { 0 } } } }\nmk!(f);\n'), M2, 'f:elsewhere', 'LOOK'),
    ('r# in the name of the method of a trait', v(BYREF, 'pub trait T: Sized { fn r#f(self) -> u8; }\nimpl T for S { fn r#f(self) -> u8 { 0 } }\n'), M2, 'f:elsewhere', 'LOOK'), ('the trait stands in another file', v(BYREF, '#[path = "interface.rs"] mod raw;\n'), M2, 'f:elsewhere', 'LOOK'),
    ('a file that does not build', v(NOLOG), F1, '-', 'NO-ANSWER'), ('no function in the interface', v(SAYS), '// nothing\n', '-', 'NO-ANSWER'), ('a name in a comment of the interface', v(SAYS), '// no `fn main` here\n' + F1, 'f:contract', 'EVERY')]


def cell(home, name, sol, given, *later):
    """a repository with the first commit, and one commit more for each (tag, interface.rs)"""
    repo = os.path.join(home, 'root', name, 'repo'); os.makedirs(repo)
    g = lambda *a: subprocess.run(['/usr/bin/git', '-C', repo, '-c', 'user.name=x', '-c', 'user.email=x@x', '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null', *a], check=True, capture_output=True, text=True).stdout.strip()
    def put(f, s):
        with open(os.path.join(repo, f), 'w', encoding='utf-8') as o: o.write(s)
    g('init', '-q'); put('solution.rs', '// given\n')
    for tag, s in ((None, given),) + later:
        if s is not None: put('interface.rs', s)
        g('add', '-A'); g('commit', '-q', '--allow-empty', '-m', 'x')
        if tag: g('tag', tag)
    put('solution.rs', sol); return repo, g, put


def row(name): return ['m', 'P', 'greenfield', 'salt-diet', 'none', name, 'root']


def ask(home, name):
    R.P.H = home + '/'; got = dict(zip(R.HEAD, R.one(row(name)))); return got


def small(i):
    what, sol, given, which, claims = A[i]; home = os.path.realpath(tempfile.mkdtemp(prefix='scr.'))
    try: cell(home, 'c', sol, given); r = ask(home, 'c'); return (r['which'], r['claims']) == (which, claims), what, '%s %s' % (r['which'], r['claims'])
    finally: shutil.rmtree(home, ignore_errors=True)


def repos(what):
    """which interface is asked, in cells whose repository is not as simple"""
    home = os.path.realpath(tempfile.mkdtemp(prefix='scr.'))
    try:
        if what == 'the change request is asked': cell(home, 'c', v(SAYS), F1, ('P1', F1 + F2)); want = ('f:contract g:absent', 'LOOK')
        elif what == 'the tenth comes after the ninth': cell(home, 'c', v(SAYS), F1, ('P9', F1), ('P10', F1 + F2)); want = ('f:contract g:absent', 'LOOK')
        elif what == 'no change request: the first commit': cell(home, 'c', v(SAYS), F1, (None, F1 + F2)); want = ('f:contract', 'EVERY')
        elif what == 'the tags of the subject are not asked': cell(home, 'c', v(SAYS), F1 + F2, ('statement-1', F1), ('P1-mine', F1), ('landed-1', F1)); want = ('f:contract g:absent', 'LOOK')
        elif what == 'the interface in the folder was changed': repo, g, put = cell(home, 'c', v(SAYS), F1 + F2); put('interface.rs', F1); want = ('f:contract g:absent', 'LOOK')
        elif what == 'the interface was replaced behind the tag':
            repo, g, put = cell(home, 'c', v(SAYS), F1 + F2); a = g('rev-parse', 'HEAD:interface.rs'); put('x', F1); b = g('hash-object', '-w', 'x'); g('replace', a, b); os.remove(repo + '/x'); want = ('f:contract g:absent', 'LOOK')
        elif what == 'no interface at all': cell(home, 'c', v(SAYS), None); want = ('-', 'NO-ANSWER')
        else: repo, g, put = cell(home, 'c', v(SAYS), F1); os.rename(repo + '/solution.rs', repo + '/real.rs'); os.symlink('real.rs', repo + '/solution.rs'); want = ('-', 'NO-ANSWER')
        r = ask(home, 'c'); return (r['which'], r['claims']) == want, what, '%s %s %s' % (r['stated'].split(':')[0], r['which'], r['claims'])
    finally: shutil.rmtree(home, ignore_errors=True)


REPOS = ('the change request is asked', 'the tenth comes after the ninth', 'no change request: the first commit', 'the tags of the subject are not asked', 'the interface in the folder was changed', 'the interface was replaced behind the tag', 'no interface at all', 'solution.rs is a link')


def tallies():
    """the join: only PROVED is counted, another file or another cell is refused, and two interfaces under one tag are printed"""
    d = tempfile.mkdtemp(prefix='scr.'); out = []
    try:
        P = [dict(root='r', cell='c%d' % i, sha256_16='s%d' % i, reading=w) for i, w in enumerate(('PROVED', 'PROVED', 'PROVED', 'ASSUMED', 'PROVED'))]
        C = [dict(zip(R.HEAD, ['m%d' % (i % 2), 'P', 'x', 'y', 'r', 'c%d' % i, 's%d' % i, 'root:aa', '1', '0', '0', '0', 'f:' + c, '-', c])) for i, c in enumerate(('EVERY', 'NONE', 'SOME', 'NONE', 'LOOK'))]
        def go(p, c):
            for n, T in (('p', p), ('c', c)):
                with open(os.path.join(d, n), 'w') as f: w = csv.DictWriter(f, list(T[0]), delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(T); f.write('#END\n')
            try: return R.tally(d + '/p', d + '/c')
            except AssertionError as e: return 'REFUSED ' + str(e)
        t = go(P, C); out.append(('| all | 4 | 1 | 1 | 1 | 1 | 0 |' in t and '`c3`' not in t and 'on none: `c1`.' in t and 'For a person: `c4`' in t and 'NOT ONE' not in t, 'the tally counts the cells that read PROVED', t.split('\n')[4]))
        out.append(('| m0 | 3 | 1 | 1 | 0 | 1 | 0 |' in t and '| m1 | 1 | 0 | 0 | 1 | 0 | 0 |' in t, 'the tally by model', t.split('\n')[2]))
        out.append((go(P, [dict(C[0], sha256_16='zz')] + C[1:]).startswith('REFUSED the file is not the same'), 'another file is refused', '')); out.append((go(P[1:], C).startswith('REFUSED not the same cells'), 'a cell too few is refused', ''))
        out.append((go(P, C + C[:1]).startswith('REFUSED a cell stands twice'), 'a cell twice is refused', '')); out.append(('NOT ONE INTERFACE: P, root: aa in 4, bb in 1' in go(P, C[:4] + [dict(C[4], stated='root:bb')]), 'two interfaces under one tag', ''))
        out.append(('NOT ONE' not in go(P, C[:4] + [dict(C[4], stated='P1:bb')]), 'the file after a change request is no finding', '')); return out
    finally: shutil.rmtree(d, ignore_errors=True)


def main():
    with cf.ProcessPoolExecutor(int(os.environ.get('JOBS', '6'))) as x: got = list(x.map(small, range(len(A)))) + list(x.map(repos, REPOS)) + tallies()
    for ok, what, said in got: print('%-4s %-52s %s' % ('ok' if ok else 'FAIL', what, said))
    bad = sum(not g[0] for g in got); print('selftest_contract_reading: %d arms, %d failed' % (len(got), bad)); return 1 if bad or len(got) != len(A) + len(REPOS) + 7 else 0


if __name__ == '__main__': sys.exit(main())

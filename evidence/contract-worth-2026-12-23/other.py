#!/usr/bin/env python3
"""other.py WORTH OUT [K/N [WORKERS]]: is the contract of a delivered function met by the right answer to ANOTHER question? No model call; copies only, under the fence of proof_reading.py.

worth.py puts bodies in that do nothing. A contract can refuse all of those and still not say that the answer is the one to what was asked. So here the delivered body stays, and its arguments are written over before it begins:
  zero   each number is 0, each bool false, each list and slice empty, each Option None
  one    each number is 1, each bool true, each list and slice has one element, 0
What this program can not write (a type that it does not know, `self`, a `&mut`) stays as it was asked; a function in which nothing can be written over has no row. WORTH is worth.tsv: a function is asked where its file
reads PROVED (a body that assumes would hand its assumption on) and its delivered body passes by itself, at the limit of the solver that stands there. For `malloc` one body more:
  same   every caller gets the same region, right behind the first header, and no live block is looked at
OUT gets one row for each function:
  met        those of them that MEET the contract, or `-`. Of such a function the contract does not say that it answers what was asked
  refused    those of which Verus says that the postcondition does not hold, and nothing else
  no_answer  the others: the body does not pass on that input (it may lean on what is required of the real one), it does not compile, or the solver or the clock gave up
LIMIT: these are two questions of very many, so a contract that refuses both is not thereby a good one."""
import collections, concurrent.futures as cf, csv, importlib.util, os, re, shutil, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import worth as W
R, P, C = W.R, W.P, W.C
HEAD = 'root cell function rlimit met refused no_answer'.split()
INT = ('u8', 'u16', 'u32', 'u64', 'usize', 'i8', 'i16', 'i32', 'i64', 'u128')


def value(t, name, ty, k):
    """statements that give `name` the value `zero` or `one` of that type; None when this program knows none"""
    ty = ' '.join(ty.split()); ref = re.fullmatch(r'&\s*(.*)', ty); at = 'zz_' + name if ref else name; own = ref[1] if ref else ty; mut = 'mut ' if not ref else ''
    v = re.fullmatch(r'\[\s*(.*?)\s*\]|Vec<(.*)>', own); a = re.fullmatch(r'\[\s*(\w+)\s*;\s*(\w+)\s*\]', own)
    if a: s = 'let %s%s: %s = [0; %s];' % (mut, at, own, a[2]) if a[1] in INT else None
    elif v and (ref or v[2]):
        el = W.plain(t, v[1] or v[2]); s = 'let mut %s: Vec<%s> = Vec::new();' % (at, v[1] or v[2]) if k == 'zero' or el else None
        if s and k == 'one': s += ' %s.push(%s); assert(%s@.len() == 1);' % (at, el[0], at)
    else: x = W.plain(t, own); s = 'let %s%s: %s = %s;' % (mut, at, own, x[-1] if k == 'one' else x[0]) if x else None
    return s if s is None or not ref else s + ' let %s: %s = %s;' % (name, ty, at + '.as_slice()' if own.startswith('[') and not a else '&' + at)


def arguments(sig):
    a = sig.index('('); z = C.close(sig, a); return [(n.replace('mut ', '').strip(), y.strip()) for n, y in (x.split(':', 1) for x in W.split(sig[a + 1:z].rstrip(')')) if ':' in x) if re.fullmatch(r'(?:mut\s+)?\w+', n.strip()) and n.split()[-1] != 'self']


def bodies(t, sig, body, name):
    """[(which, body)] for a function with that signature and that delivered body"""
    args, out = arguments(sig), {}
    for k in ('zero', 'one'):
        s = ' '.join(x for x in (value(t, n, y, k) for n, y in args) if x)
        if s and s not in out.values(): out[k] = s
    out = [(k, '{ %s %s' % (s, body.strip()[1:])) for k, s in out.items()]; own = re.search(r'\bstruct\s+FreeList\s*\{([^}]*)\}', t)
    if name == 'malloc' and own and [y for _, y in args] == ['usize', 'usize']:
        (n, _), (a, _) = args
        for size in ['self.%s.len()' % f for f in re.findall(r'(\w+)\s*:\s*Vec<usize>', own[1])] + ['self.' + f for f in re.findall(r'\b(\w+)\s*:\s*usize', own[1])]:
            out.append(('same', '{ if %s == 1 && %s >= 8 && %s >= HDR_W && %s <= %s - HDR_W { Some(Region { off: HDR_W, size: %s }) } else { None } }' % (a, n, size, n, size, n)))
    return out


def ask(d, path, rlimit):
    """`met`, `refused` or `no_answer`"""
    rc, o = P.run(d, '--crate-type=lib', '--rlimit', rlimit, '--verify-root', '--verify-function', path); m = re.search(r'verification results:: (\d+) verified, (\d+) errors', o)
    if rc == 'TIMEOUT' or not m or (m[1], m[2]) == ('0', '0'): return 'no_answer'
    # a limit that is reached is an error of its own, and so no refusal; `mut T` behind a `&` is no type that value() knows
    wrong = {l for l in re.findall(r'(?m)^error(?:\[\w+\])?: (.*)$', o) if not l.startswith('aborting due to')}
    return 'met' if rc == 0 and m[2] == '0' and not wrong else 'refused' if wrong == {'postcondition not satisfied'} else 'no_answer'


def one(job):
    (root, cell), want = job; rows = []; repo = P.H + '%s/%s/repo' % (root, cell); d = tempfile.mkdtemp(prefix='other.')
    try:
        P.copy(repo, d)
        with open(d + '/solution.rs', encoding='utf-8') as f: raw = f.read()
        t = C.bare(raw)
        for name, sig, b, e, me in W.places(repo, raw):
            if name not in want: continue
            full = (lambda s: re.sub(r'\bSelf\b', me, s)) if me else (lambda s: s); said = collections.defaultdict(list)
            for what, body in bodies(full(t), full(sig), raw[b:e], name):
                with open(d + '/solution.rs', 'w', encoding='utf-8') as f: f.write(raw[:b] + body + raw[e:])
                said[what].append(ask(d, (me + '::' if me else '') + name, want[name]))
            word = {k: next(w for w in ('met', 'refused', 'no_answer') if w in v) for k, v in said.items()}      # `same` has a try for each field that may hold the size
            if word: rows.append([root, cell, name, want[name]] + [' '.join(k for k, w in word.items() if w == x) or '-' for x in HEAD[4:]])
        return rows
    finally: shutil.rmtree(d, ignore_errors=True)


def jobs(worth):
    s = importlib.util.spec_from_file_location('contract_tables', os.path.join(HERE, '../contract-reading-2026-12-23/tables.py')); T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
    good = {(r['root'], r['cell']) for r in T.rows() if r['proof'] == 'PROVED'}; J = collections.defaultdict(dict)
    for r in T.table(worth):
        if (r['root'], r['cell']) in good and r['own_body'] == 'passes' and r['function'] != 'new': J[r['root'], r['cell']][r['function']] = r['rlimit']
    return sorted(J.items(), key=lambda j: 'aes' in j[0][0])      # the slow ones last


if __name__ == '__main__':
    k, n = map(int, (sys.argv[3] if len(sys.argv) > 3 else '0/1').split('/')); J = jobs(sys.argv[1])[k::n]
    with open(sys.argv[2], 'w', encoding='utf-8') as o, cf.ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as x:
        o.write('\t'.join(HEAD) + '\n')
        for rows in x.map(one, J): o.write(''.join('\t'.join(r) + '\n' for r in rows)); o.flush()
        o.write('#END %d files\n' % len(J))

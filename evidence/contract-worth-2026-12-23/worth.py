#!/usr/bin/env python3
"""worth.py CELLS OUT [K/N [WORKERS]]: does the contract of a delivered function refuse a body that does nothing? No model call; copies only, under the fence of proof_reading.py.

contract_reading.py counts the delivered functions that have a contract, and says that it does not say what one is worth. This asks one part of that. CELLS is evidence/contract-reading-2026-12-23/cells.tsv. In each
file with a contract, each such function of the customer's interface gets, one after the other, bodies that ignore what was asked, and Verus is asked about that function alone (--verify-root --verify-function):
  0 and 1, false and true, None, an empty vector, a tuple or a struct of these; for a vector, one of zeros as long as an argument, and that argument given back; for a function that returns nothing, no statement
OUT gets one row for each function:
  rlimit    the limit of the solver for that file: 60, and 250, the method's own, where the delivered body itself does not pass at 60
  own_body  what Verus says of the delivered body, asked in the same way: `passes`, or the question is no question
  held      how many of the bodies the contract refused: Verus names a clause that does not hold, or an error that is no limit
  meets_it  the bodies that MEET the contract, or `-`. Of such a function the contract does not say that it does its work
  gave_up   how many ended at the solver's limit or the clock's (LIMIT seconds): no refusal, and no answer
  untyped   how many do not compile there, and say nothing
LIMIT: a contract that none of these bodies meets is not thereby a good one: the bodies are few and simple. So `meets_it` counts a part of the weak contracts. And a body that does nothing may be the right one: that is for a reader.
The other functions of the file keep their bodies, and a proof that leans on the changed function is not asked."""
import concurrent.futures as cf, csv, os, re, shutil, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../harness/systems-v3'))
import contract_reading as R
P, C = R.P, R.C
HEAD = 'root cell function rlimit own_body held meets_it gave_up untyped'.split()
END = r'\s*(?:\brequires\b|\bensures\b|\breturns\b|\bdecreases\b|\bopens_invariants\b|\bno_unwind\b|$)'


def split(s, sep=','):
    """the parts of a list, none cut inside brackets"""
    out, deep, last = [], 0, 0
    for i, c in enumerate(s):
        deep += c in '([{<'
        deep -= c in ')]}' or c == '>' and s[i - 1] != '-'
        if c == sep and not deep:
            out.append(s[last:i]); last = i + 1
    return [x.strip() for x in out + [s[last:]] if x.strip()]


def plain(t, ty, deep=0):
    """expressions of that type that say nothing; an empty list when there is none that this program knows"""
    ty = ty.strip()
    if ty in ('u8', 'u16', 'u32', 'u64', 'usize', 'i8', 'i16', 'i32', 'i64', 'u128'): return ['0', '1']
    if ty == 'bool': return ['false', 'true']
    if ty.startswith('Option<'): return ['None']
    if ty.startswith('Vec<'): return ['Vec::new()']
    if ty.startswith('(') and ty.endswith(')'):
        p = [plain(t, x, deep + 1) for x in split(ty[1:-1])]
        return ['(%s)' % ', '.join(x[0] for x in p)] if p and all(p) else []
    m = re.search(r'\bstruct\s+%s\s*\{' % re.escape(ty), t)
    if not m or deep > 3: return []
    inner = re.sub(r'#\[[^\]]*\]', '', t[m.end():C.close(t, m.end() - 1)]).rstrip('}')
    p = [(re.sub(r'\bpub(?:\([^)]*\))?\s*', '', n).strip(), plain(t, y, deep + 1)) for n, y in (x.split(':', 1) for x in split(inner))]
    return ['%s { %s }' % (ty, ', '.join('%s: %s' % (n, x[0]) for n, x in p))] if all(x for _, x in p) else []


def bodies(t, sig):
    """(name of the body, its text) for a function with that signature"""
    a = sig.index('('); z = C.close(sig, a); args = [x.split(':', 1) for x in split(sig[a + 1:z].rstrip(')')) if ':' in x]
    m = re.match(r'\)?\s*->\s*(.*?)' + END, sig[z:], re.S)
    if not m or not m[1]: return [('nothing', '{ }')]
    ty = m[1].rstrip(','); q = re.fullmatch(r'\(\s*(?:tracked\s+)?\w+\s*:\s*(.*)\)', ty, re.S); ty = ' '.join((q[1] if q else ty).split())
    out = [(e, '{ %s }' % e) for e in plain(t, ty)]; v = re.fullmatch(r'Vec<(\w+)>', ty)
    for n, y in args if v else []:
        n = n.replace('mut ', '').strip(); e = re.fullmatch(r'&\s*(?:\[(\w+)\]|Vec<(\w+)>)', ' '.join(y.split()))
        if not e: continue
        loop = '{ let mut zz_r: Vec<' + v[1] + '> = Vec::new(); let mut zz_i: usize = 0; while zz_i < N.len() invariant zz_i <= N.len(), zz_r.len() == zz_i, forall|j: int| 0 <= j < zz_i ==> zz_r@[j] == SAYS decreases N.len() - zz_i { zz_r.push(PUT); zz_i = zz_i + 1; } zz_r }'
        out.append(('zeros like ' + n, loop.replace('SAYS', '0').replace('PUT', '0').replace('N.len', n + '.len')))
        if v[1] in e.groups(): out.append((n + ' given back', loop.replace('SAYS', n + '@[j]').replace('PUT', n + '[zz_i]').replace('N.len', n + '.len')))
    return out


def owner(t, at):
    """the type of the `impl` that the place stands in, or nothing"""
    for m in re.finditer(r'\bimpl\b([^{;]*)\{', t):
        if m.start() < at < C.close(t, m.end() - 1): return re.findall(r'\w+', m[1].split(' for ')[-1])[0]
    return ''


def ask(d, name, rlimit):
    """`passes`, `held`, `gave up` or `untyped`: what Verus says of that function in the file as it stands in d"""
    rc, o = P.run(d, '--crate-type=lib', '--rlimit', rlimit, '--verify-root', '--verify-function', name); m = re.search(r'verification results:: (\d+) verified, (\d+) errors', o)
    if rc == 'TIMEOUT' or re.search(r'[Rr]esource limit', o): return 'gave up'
    return 'untyped' if not m or (m[1], m[2]) == ('0', '0') else 'held' if m[2] != '0' else 'passes' if rc == 0 else 'untyped'


def places(repo, raw):
    """(name, signature, where its body begins, where it ends, its type) for each function of the interface that stands once inside `verus!`, is executable and has a contract"""
    t = C.bare(raw); assert len(t) == len(raw), 'the blanked text has another length'
    spans = [(m.end() - 1, C.close(t, m.end() - 1)) for m in re.finditer(r'\bverus!\s*[({\[]', t)]
    for name in R.asked(R.interface(repo)[1]):
        at = [m for m in re.finditer(r'\bfn\s+%s\b' % name, t) if any(a < m.start() < b for a, b in spans) and not re.search(r'\b(?:spec|proof|axiom)\b', re.split(r'[;{}]', t[:m.start()])[-1].split(']')[-1])]
        if len(at) != 1 or not re.search(r'\b(?:ensures|returns)\b', C.signature(t, at[0].end())): continue
        sig = C.signature(t, at[0].end()); b = at[0].end() + len(sig); e = C.close(t, b); yield name, sig, b, e + (raw[e] == '}'), owner(t, at[0].start())


def one(job):
    root, cell = job; rows = []; repo = P.H + '%s/%s/repo' % (root, cell); d = tempfile.mkdtemp(prefix='worth.')
    try:
        P.copy(repo, d)
        with open(d + '/solution.rs', encoding='utf-8') as f: raw = f.read()
        t = C.bare(raw)
        for name, sig, b, e, me in places(repo, raw):
            full = (lambda s: re.sub(r'\bSelf\b', me, s)) if me else (lambda s: s); path = (me + '::' if me else '') + name
            def put(body):
                with open(d + '/solution.rs', 'w', encoding='utf-8') as f: f.write(raw[:b] + body + raw[e:])
            put(raw[b:e]); limit = '60'; own = ask(d, path, limit)
            if own != 'passes': limit = '250'; own = ask(d, path, limit)
            said = {}
            for what, body in bodies(full(t), full(sig)) if own == 'passes' else []: put(body); said[what] = ask(d, path, limit)
            n = lambda w: str(sum(s == w for s in said.values())); rows.append([root, cell, name, limit, own, n('held'), ' | '.join(w for w, s in said.items() if s == 'passes') or '-', n('gave up'), n('untyped')])
        return rows
    finally: shutil.rmtree(d, ignore_errors=True)


if __name__ == '__main__':
    k, n = map(int, (sys.argv[3] if len(sys.argv) > 3 else '0/1').split('/'))
    with open(sys.argv[1], encoding='utf-8') as f: J = [(r['root'], r['cell']) for r in csv.DictReader((l for l in f if l[0] != '#'), delimiter='\t', quoting=csv.QUOTE_NONE) if ':contract' in r['which']]
    J = sorted((j for i, j in enumerate(J) if i % n == k), key=lambda j: 'aes' in j[0])      # the slow ones last, so that they hold nothing back
    with open(sys.argv[2], 'w', encoding='utf-8') as o, cf.ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as x:
        o.write('\t'.join(HEAD) + '\n')
        for rows in x.map(one, J): o.write(''.join('\t'.join(r) + '\n' for r in rows)); o.flush()
        o.write('#END %d files\n' % len(J))

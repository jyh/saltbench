#!/usr/bin/env python3
"""given.py WORTH OTHER OUT [WORKERS]: was a weak contract the subject's own, or did the customer hand it over? No model call and no Verus: the text of each cell's repository is read, and nothing is written there.

WORTH is worth.tsv and OTHER is other.tsv. For each function whose contract a body of one of them meets (`new` left out) the clauses behind `ensures` are taken from the delivered file, comments blanked, and looked for in what the
customer committed: the files that the first commit and the change request (the tag `P<N>` of the highest number) brought or changed, as contract_reading.py takes the interface; the guide to Verus is left out. The subject's own files,
which lie beside them at a change request, are not asked.
A clause counts where it stands behind `fn <the same name>` and before the next `fn`, in any file, with the marks of a comment at the beginning of a line and all spaces taken out. OUT gets one row for each:
  clauses   how many the delivered contract has
  given     how many of them stand there
  where     the files that hold all of them, or as many as any file does; `-` for none
A clause that says the same in other words is not found: so `given` is a lower bound, and a person reads the rest."""
import concurrent.futures as cf, csv, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import worth as W
R, P, C = W.R, W.P, W.C
flat = lambda s: re.sub(r'\s+', '', re.sub(r'(?m)^\s*(?:#+|//+|>+)', '', s))


def clauses(sig):
    """what stands behind `ensures`, cut at the commas that no bracket holds"""
    m = re.search(r'\bensures\b(.*?)(?:\b(?:decreases|opens_invariants|no_unwind)\b|$)', sig, re.S); out, deep, last = [], 0, 0; s = m[1] if m else ''
    for i, c in enumerate(s):
        deep += (c in '([{') - (c in ')]}')
        if c == ',' and not deep: out.append(s[last:i]); last = i + 1
    return [x for x in map(flat, out + [s[last:]]) if x]


def held(text, name, want):
    """how many of the clauses stand behind one `fn name` of that text"""
    parts = re.split(r'\bfn\s+(\w+)', text)      # the names stand at 1, 3, 5 ..., each with what follows it up to the next `fn`
    return max([sum(w in flat(b) for w in want) for n, b in zip(parts[1::2], parts[2::2]) if n == name] or [0])


def customers(repo):
    """{file: text} of the customer's commits: the first one, and the change request of the highest number"""
    name, _ = R.interface(repo); roots = R.git(repo, 'rev-list', '--max-parents=0', 'HEAD').decode().split(); T = {}
    for tag, at in [('', roots[-1])] + ([(name + ':', 'refs/tags/' + name)] if name != 'root' else []):
        for f in R.git(repo, 'diff-tree', '--root', '--no-commit-id', '--no-renames', '--diff-filter=AM', '-r', '-z', '--name-only', at).decode('utf-8', 'replace').split('\0'):
            if f and '/verus-guide/' not in f: T[tag + f] = (R.git(repo, 'cat-file', 'blob', '%s:%s' % (at, f)) or b'').decode('utf-8', 'replace')
    return T


def one(r):
    repo = P.H + '%s/%s/repo' % (r['root'], r['cell'])
    with open(repo + '/solution.rs', encoding='utf-8') as f: raw = f.read()
    want = next(clauses(sig) for n, sig, *_ in W.places(repo, raw) if n == r['function']); n = {f: held(t, r['function'], want) for f, t in customers(repo).items()}; top = max(n.values())
    return [r['root'], r['cell'], r['function'], str(len(want)), str(top), ' '.join(sorted(f for f, k in n.items() if k == top)) if top else '-']


if __name__ == '__main__':
    T = []
    for p in sys.argv[1:3]:
        with open(p, encoding='utf-8') as f: T.append(list(csv.DictReader((l for l in f if l[0] != '#'), delimiter='\t', quoting=csv.QUOTE_NONE)))
    met = {(r['root'], r['cell'], r['function']) for r in T[1] if r['met'] != '-'}; J = [r for r in T[0] if r['function'] != 'new' and (r['meets_it'] != '-' or (r['root'], r['cell'], r['function']) in met)]
    with open(sys.argv[3], 'w', encoding='utf-8') as o, cf.ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as x:
        o.write('root\tcell\tfunction\tclauses\tgiven\twhere\n')
        for row in x.map(one, J): o.write('\t'.join(row) + '\n')

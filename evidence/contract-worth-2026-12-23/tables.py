#!/usr/bin/env python3
"""tables.py [--check]: the tables of README.md, counted from worth.tsv (what worth.py wrote), other.tsv (other.py), given.tsv (what given.py found in the customer's commits), references.tsv (references.py), read.tsv (what a person read in each contract that one of their bodies meets) and the readings of evidence/contract-reading-2026-12-23.
--check: they stand in README.md as they are counted, and every such contract has its reading."""
import collections, csv, importlib.util, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
s = importlib.util.spec_from_file_location('contract_tables', os.path.join(H, '../contract-reading-2026-12-23/tables.py')); T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
KINDS = ('refusal', 'shape', 'hole', 'given', 'right'); EYE = {'l8xfs201'}      # EYE: given, and in other words


def rows():
    """each function of worth.tsv that is asked about, with its cell and the reading of its contract. `new` is left out: an empty object is what it has to give"""
    C = {(r['root'], r['cell']): r for r in T.rows()}; W = T.table(os.path.join(H, 'worth.tsv')); R = {(r['root'], r['cell'], r['function']): r['kind'] for r in T.table(os.path.join(H, 'read.tsv'))}
    want = {(r['root'], r['cell'], f.split(':')[0]) for r in C.values() if r['which'] != '-' for f in r['which'].split() if f.endswith(':contract')}; key = lambda r: (r['root'], r['cell'], r['function']); got = [key(r) for r in W]; assert len(set(got)) == len(got) and set(got) <= want, 'a row twice, or of another function'
    X = {key(r): r for r in T.table(os.path.join(H, 'other.tsv'))}; could = {key(r) for r in W if r['own_body'] == 'passes' and r['function'] != 'new' and C[key(r)[:2]]['proof'] == 'PROVED'}; assert set(X) <= could, 'other.tsv has a function that is not asked'
    weak = {key(r) for r in W if r['function'] != 'new' and (r['meets_it'] != '-' or key(r) in X and X[key(r)]['met'] != '-')}; assert weak == set(R), ('the readings are not of these contracts', sorted(weak ^ set(R))[:4]); assert set(R.values()) <= set(KINDS)
    N = {(r['root'], r['cell'], r['function']): r['given'] == r['clauses'] for r in T.table(os.path.join(H, 'given.tsv'))}; assert set(N) == weak, ('given.tsv is not of these contracts', sorted(set(N) ^ weak)[:4])
    assert {k for k in N if N[k]} <= {k for k in R if R[k] == 'given'} and {k[1] for k in R if R[k] == 'given' and not N[k]} <= EYE, 'read.tsv calls another contract given than given.tsv does'
    return C, [dict(r, c=C[r['root'], r['cell']], kind=R.get(key(r), ''), other=X.get(key(r), {'met': '-', 'refused': '-', 'no_answer': '-'})) for r in W]


def lines():
    C, W = rows(); N = [r for r in W if r['function'] != 'new']; first = lambda r: int(r['held']) or r['meets_it'] != '-'; second = lambda r: r['other']['met'] != '-' or r['other']['refused'] != '-'; [r.update(answer=bool(first(r) or second(r))) for r in N]; ask = [r for r in N if r['answer']]; weak = lambda x: [r for r in x if r['kind'] and r['kind'] != 'right']
    out = ['%d functions with a contract in %d files were asked about, and %d more are `new`. For %d of them neither program has an answer; `worth.py` has one for %d and `other.py` for %d.' % (len(N), len({(r['root'], r['cell']) for r in N}), len(W) - len(N), len(N) - len(ask), sum(bool(first(r)) for r in N), sum(second(r) for r in N)),
           'One of the bodies meets the contract of %d of the other %d, and in %d of these it is the right body. In %d of the rest it is a body that does nothing, and in %d only the answer to another question.' % (len(weak(ask)) + sum(r['kind'] == 'right' for r in ask), len(ask), sum(r['kind'] == 'right' for r in ask), sum(r['meets_it'] != '-' for r in weak(ask)), sum(r['meets_it'] == '-' for r in weak(ask))), '',
           '| problem | function | contracts asked | met by a body that does nothing | met only by the answer to another question | refusal | shape | hole | given |', '|---' * 9 + '|']
    G = collections.defaultdict(list); [G[r['c']['problem'], r['function']].append(r) for r in ask]
    for k, x in sorted(G.items()):
        if weak(x): out.append('| %s | `%s` | %d | %d | %d | %s |' % (*k, len(x), sum(r['meets_it'] != '-' for r in weak(x)), sum(r['meets_it'] == '-' for r in weak(x)), ' | '.join(str(sum(r['kind'] == w for r in x)) for w in KINDS[:4])))
    out += ['', 'No such body meets a contract of the other functions: %s.' % ', '.join('%s `%s` (%d)' % (*k, len(x)) for k, x in sorted(G.items()) if not weak(x)), '',
            '| blocks | model | files that read PROVED by `harness/systems-v3/proof_reading.py`, with a contract on every function | one contract at least is met | every one is | of the files with one: each such contract was given | none is met, and each function has an answer |', '|---' * 7 + '|']
    F = collections.defaultdict(list); [F[r['root'], r['cell']].append(r) for r in N]; B = collections.defaultdict(list)
    for k, x in F.items():
        c = C[k]
        if c['proof'] == 'PROVED' and c['claims'] == 'EVERY': B[c['blocks'], c['by']].append(x)
    def line(what, X): return '| %s | %d | %d | %d | %d | %d |' % (what, len(X), sum(bool(weak(x)) for x in X), sum(len(weak(x)) == len(x) for x in X), sum(bool(weak(x)) and all(r['kind'] == 'given' for r in weak(x)) for x in X), sum(not weak(x) and all(r['answer'] for r in x) for x in X))
    out += [line('%s | %s' % k, X) for k, X in sorted(B.items())] + [line('**all** |', [x for X in B.values() for x in X])]
    mute = sorted((x[0]['cell'], [r['function'] for r in x if not r['answer']], len(x)) for X in B.values() for x in X if not weak(x) and any(not r['answer'] for r in x))
    out += ['', 'In %d of the files none is met, and some function has no answer: %s.' % (len(mute), '; '.join('`%s` (%s)' % (c, 'none of its functions has one' if len(f) == n else ', '.join('`%s`' % y for y in f)) for c, f, n in mute) or 'none')]
    with open(os.path.join(H, 'references.tsv'), encoding='utf-8') as f: X = [r for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE)]
    bad = collections.defaultdict(set); [bad[r['problem'], r['function']].add(r['field']) for r in X if (r['meets_it'] != '-' or r['other'] not in ('-', 'no row')) and r['function'] != 'new']; k = [r for r in X if r['function'] != 'new' and (int(r['held'] if r['held'] != '-' else 0) or r['meets_it'] != '-' or r['other'] not in ('-', 'no row'))]
    out += ['', 'Of our own %d reference solutions %d functions were asked about, each with a contract. One of the bodies meets %d of them: %s.' % (len({(r['problem'], r['field']) for r in X}), len(k), sum(map(len, bad.values())),
            ', '.join('%s `%s`%s' % (*q, '' if len(v) == 2 else ' (after the change request)') for q, v in sorted(bad.items())))]; assert all(r['word'] == 'contract' for r in X)
    late = [r for r in N if not r['answer']]; slow = [r for r in N if r['gave_up'] != '0']
    return out + ['', 'No question: %s.' % ('; '.join('`%s` `%s` (%s)' % (r['cell'], r['function'], 'the delivered body does not pass by itself' if r['own_body'] != 'passes' else 'no body of its type is known, or none compiles') for r in late) or 'none'),
                  'The solver or the clock gave up on %d of the bodies of `worth.py`, in %s.' % (sum(int(r['gave_up']) for r in slow), ', '.join('`%s` `%s`' % (r['cell'], r['function']) for r in slow) or 'no function')]


if __name__ == '__main__':
    t = '\n'.join(lines())
    if '--check' not in sys.argv: print(t); sys.exit(0)
    with open(os.path.join(H, 'README.md'), encoding='utf-8') as f: ok = t in f.read()
    print('TABLES', 'ok' if ok else 'DIFFER'); sys.exit(0 if ok else 1)

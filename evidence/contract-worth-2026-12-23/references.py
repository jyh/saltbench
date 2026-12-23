#!/usr/bin/env python3
"""references.py REFS OUT [WORKERS]: the question of worth.py, asked of our own reference solutions. No model call; copies only, under the same fence.

REFS is a folder below the home folder with one folder for each problem, and in it `G` (the task as first given) and `B` (after its change request), each with repo/solution.rs, the reference, and repo/interface.rs, the
customer's. The references are the answers of the withheld suites, so they are not in this repository: what comes out names functions of the interface and no line of theirs.
OUT gets one row for each function of the interface: word (contract, silent or outside, as contract_reading.py gives it), and the columns of worth.py for those with a contract."""
import concurrent.futures as cf, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import worth as W
R, P = W.R, W.P


def interface(repo):
    with open(repo + '/interface.rs', 'rb') as f: return 'reference', f.read()


def one(j):
    root, k = j; said = R.one(['-', '-', '-', '-', '-', k, root]); assert len(said) == len(R.HEAD) and said[12] != '-', (j, 'no answer'); rows = {r[2]: r[3:] for r in W.one(j)}
    return [[os.path.basename(root), k, *w.split(':')] + rows.get(w.split(':')[0], ['-'] * 6) for w in said[12].split()]


if __name__ == '__main__':
    R.interface = interface; top = os.path.realpath(sys.argv[1]); rel = os.path.relpath(top, os.path.realpath(P.H)); assert not rel.startswith('..'), 'REFS is not below the home folder'
    J = sorted(((os.path.join(rel, p), k) for p in os.listdir(top) for k in ('G', 'B') if os.path.isdir(os.path.join(top, p, k, 'repo'))), key=lambda j: ('AES' in j[0], j[0], j[1] == 'B'))
    with open(sys.argv[2], 'w', encoding='utf-8') as o, cf.ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 4) as x:
        o.write('problem\tfield\tfunction\tword\trlimit\town_body\theld\tmeets_it\tgave_up\tuntyped\n')
        for rows in x.map(one, J): o.write(''.join('\t'.join(r) + '\n' for r in rows)); o.flush()
        o.write('#END %d references\n' % len(J))

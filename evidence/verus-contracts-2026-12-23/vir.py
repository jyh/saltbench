#!/usr/bin/env python3
"""vir.py HOME_OF_THE_CELLS > vir.tsv | --compare
The second method: the same question put to Verus itself, ON THE RUN BOX, on a copy of each file. `--no-verify --log vir` makes it write down every function as it understood it; a function that claims
nothing stands there with `:ensure (tuple () ())` and `:returns None`. A function that Verus was not given, or was told to pass over, is in its list of `external_fn`, or nowhere.
--compare: vir.tsv beside contracts.tsv, function by function."""
import concurrent.futures as cf, csv, os, re, shutil, subprocess, sys, tempfile
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import contracts
from contracts import tally, FIRST, LATER
PIN = os.path.expanduser('~/verus-pin/verus-arm64-macos/verus')
NOTHING = re.compile(r':ensure\s*\(\s*tuple\s*\(\)\s*\(\)\s*\)\s*:returns\s+None\b')


def functions(log):
    """name -> what Verus holds of each executable function of the file"""
    out = {}
    for block in re.split(r'^(?=\(@ "[^"]*" \(Function$)', log, flags=re.M)[1:]:
        m = re.match(r'[^\n]*\n\s*:name \(Fun :path "solution!(?:[\w&%]+\.)*?(\w+)\."\)', block)
        mode = re.search(r'"\s*:mode (\w+)', block)
        if m and mode and mode[1] == 'Exec':
            assert re.search(r':ensure\s*\(', block), m[1]
            out.setdefault(m[1], []).append('external' if re.search(r':is_external_body true', block) else 'silent' if NOTHING.search(block) else 'contract')
    return out


def one(home, r):
    d = tempfile.mkdtemp(prefix='vir.')
    try:
        shutil.copy(os.path.join(home, r['root'], r['cell'], 'repo/solution.rs'), d)
        subprocess.run([PIN, '--crate-type=lib', '--no-verify', '--log', 'vir', '--log-dir', 'log', 'solution.rs'], cwd=d, capture_output=True, timeout=110, env=dict(os.environ, PATH=os.path.expanduser('~/.cargo/bin:') + os.environ['PATH']))
        log = os.path.join(d, 'log/crate.vir')
        if not os.path.exists(log):
            return r['root'], r['cell'], 'no log'
        with open(log, encoding='utf-8') as f:
            got = functions(f.read())
        return r['root'], r['cell'], ' '.join('%s:%s' % (n, min(got[n], key=contracts.WORDS.index) if n in got else 'not-read') for n in (FIRST[r['problem']] + ' ' + LATER.get(r['problem'], '') + ' check_trace').split())
    finally:
        shutil.rmtree(d, ignore_errors=True)


def compare():
    read = lambda name: list(csv.DictReader(open(os.path.join(H, name), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    A, B = ({(r['root'], r['cell']): r['which'] + (' check_trace:' + r['check_trace'] if 'check_trace' in r else '') for r in read(n)} for n in ('contracts.tsv', 'vir.tsv')); assert A.keys() == B.keys()
    nolog = [k for k in A if B[k] == 'no log']; same = n = 0; differ = []
    for k in A:
        if B[k] != 'no log':
            b = dict(x.split(':') for x in B[k].split())
            for name, w in (x.split(':') for x in A[k].split()):
                n += 1; ok = b[name] == (w if w in ('contract', 'silent') else 'not-read' if w in ('outside', 'absent') else 'external'); same += ok; differ += [] if ok else ['%s %s: %s, Verus: %s' % (k[1], name, w, b[name])]
    proved = {(r['root'], r['cell']) for r in tally.rows('cells.tsv') if tally.cls(r) == tally.PROVED}
    print('%d files, Verus wrote no log for %d (%d of them among those that verify); %d functions compared, the same %d; not the same: %s' % (len(A), len(nolog), len(set(nolog) & proved), n, same, differ or 'none'))
    return not differ and not set(nolog) & proved


if __name__ == '__main__':
    if '--compare' in sys.argv:
        sys.exit(0 if compare() else 1)
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print('root\tcell\twhich')
    with cf.ThreadPoolExecutor(8) as x:
        for row in x.map(lambda r: one(sys.argv[1], r), tally.rows('cells.tsv')):
            print('\t'.join(row))

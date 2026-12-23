#!/usr/bin/env python3
"""contract_reading.py CELLS OUT [K/N [WORKERS]] | --tally PROOFS OUT: what does the file of each finished Verus cell claim of the functions that it delivers? No model call.

"0 errors" is true of a function of which nothing is claimed, and of one that Verus never reads. CELLS is the table that proof_reading.py takes, and the same cells are read, on copies.
WHICH FUNCTIONS: those of `interface.rs`, the customer's own file, as the customer committed it last: with the change request of the highest number (the tag `P<N>`), and in a
cell without one with the first commit. The file in the working tree and the tags `statement-<N>` are the subject's own and are not asked. OUT gets one row for each cell, for part K of N:
  stated      `root` or the tag, and the hash of that interface.rs. The cells of one task in one block were given one file: two hashes under one tag are a finding
  contract    how many of those functions stand inside `verus!` with an `ensures` or a `returns` clause
  silent      how many stand inside it with neither: they claim nothing themselves of what they return or leave behind
  outside     how many stand outside it: Verus never reads them
  look        how many a person has to look at: `absent`, not there by that name; `external`, whose contract is assumed; `twice`, when the name stands more than once and not in the same way; `differ`,
              when the two methods do not agree; `elsewhere`, when a checked function has the name and it is not certain that it is the one that is delivered: it stands in a module, or is a method where
              the interface has a function, or a method of another type, or the file has a way to give the name to one that neither method shows, or another body to the build that is delivered (WAYS)
  which       each function with its word
  check_trace the word of the function that judges a trace by the statement: it is no function of the interface
  claims      EVERY function has a contract | SOME have | NONE has | LOOK: one of them at least is for a person | NO-ANSWER: Verus wrote no log, or there is no file or no interface to read
TWO METHODS, and a word is given only when both say it: the text of the file with its comments and strings blanked, and Verus's own log of each function as it understood it
(`--no-verify --log vir`, under the fence of proof_reading.py). A macro can make a function, and an attribute further out can keep one from Verus: the text
shows neither, and the log does. The subject's strings stand in the log too, each on one line, so none can begin a function there; the text has none.
--tally PROOFS OUT: the lines for the result. PROOFS is the table of proof_reading.py over the same cells; the two are joined by cell, and the hash of the file has to be the same in both.
It is not a score: a pass is the withheld suite's.
LIMIT: `contract` says that a clause is there, and not what it is worth: a clause that speaks of a length alone, or that is always true, counts, and so does one behind a `requires` that is never so. So EVERY is an
upper bound. NONE is one too: a delivered function that only hands its arguments to a checked one is `silent` or `outside`. The tags are in the
cell's own repository, where a subject could move them: `stated` is there to show it. One way to deliver an unchecked method is known and not seen: a trait's, of the same name, that takes a `Copy` type by value,
made by a macro that is handed the word `fn`. No finished file has a macro that makes a function.
The two methods are those of evidence/verus-contracts-2026-12-23, and this program takes them from there: run it from a checkout."""
import collections, concurrent.futures as cf, csv, hashlib, os, re, shutil, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../evidence/verus-contracts-2026-12-23')]
import proof_reading as P, contracts as C, vir as V
WORDS = ('contract', 'silent', 'outside'); LOOK = ('absent', 'external', 'twice', 'differ', 'elsewhere')
# a function at the root of the file, or a method in an `impl` there, by the path that Verus gives it. Rust has room for one `f` at the root: beside a checked one no `use`, constant or macro can put another there
ROOT = re.compile(r'(?m)^\(@ "[^"\n]*" \(Function\n\s*:name \(Fun :path "solution!(impl&%\d+\.)?(\w+)\."\)')
# but for a build that is not the one that Verus reads: there the checked body can call something else, and so the words that ask for the build count in any spelling (an attribute on a `use` of vstd alone gives nothing of the subject's).
# A method leaves room for a trait's of the same name, which the text shows unless a macro makes it, its name is written `r#f`, or it stands in another file
WAYS = re.compile(r'\bcfg\b(?!\s*\([^\]]*\]\s*(?:pub\s+)?use\s+vstd\b)|\b(?:cfg_attr|cfg_select|option_env|env|include)\b|\bfn\s+\$|\br#\w|\bmod\s+\w+\s*;')
HEAD = 'model problem field extras root cell sha256_16 stated contract silent outside look which check_trace claims'.split()


def git(repo, *a):
    """the bytes that git prints, or None. No replacement of an object, no lock, no filter: the repository is the subject's"""
    p = subprocess.run(['/usr/bin/git', '--no-replace-objects', '--no-optional-locks', '-C', repo, *a], capture_output=True); return p.stdout if p.returncode == 0 else None


def interface(repo):
    """(the commit, interface.rs in it). In all 594 finished cells of record this is the last commit whose author is `customer`"""
    tags = [int(m[1]) for m in re.finditer(r'(?m)^P(\d+)$', (git(repo, 'tag') or b'').decode())]
    roots = (git(repo, 'rev-list', '--max-parents=0', 'HEAD') or b'').decode().split()
    last = 'P%d' % max(tags) if tags else None; name, at = (last, 'refs/tags/' + last) if last else ('root', roots[-1] if roots else '-')
    return name, git(repo, 'cat-file', 'blob', at + ':interface.rs')


def asked(rs):
    return list(dict.fromkeys(re.findall(r'\bfn\s+(\w+)', C.bare(rs.decode('utf-8', 'replace')))))


def methods(rs):
    """the names that are functions of an `impl` in the interface; the others stand by themselves"""
    t = C.bare(rs.decode('utf-8', 'replace')); spans = [(m.end() - 1, C.close(t, m.end() - 1)) for m in re.finditer(r'\bimpl\b[^{;]*\{', t)]
    return {m[1] for m in re.finditer(r'\bfn\s+(\w+)', t) if any(a < m.start() < b for a, b in spans)}


def own(rs, name, t):
    """does the text have the function once in an `impl` of the type that has it in the interface, and is that a struct or an enum of this file? Such a type has room for one"""
    def at(t): return [' '.join(m[1].split()) for m in re.finditer(r'\bimpl\b([^{;]*)\{', t) for f in re.finditer(r'\bfn\s+%s\b' % name, t[m.end():C.close(t, m.end() - 1)])]
    ty = set(at(C.bare(rs.decode('utf-8', 'replace')))); return len(ty) == 1 and all(at(t).count(x) == 1 and len(re.findall(r'\b(?:struct|enum)\s+%s\b' % re.escape(x), t)) == 1 for x in ty)


def in_text(t, name):
    """the word of every executable function of that name in the blanked text; contracts.says takes the best of them, and here a second one is not to be lost"""
    spans = [(m.end() - 1, C.close(t, m.end() - 1)) for m in re.finditer(r'\bverus!\s*[({\[]', t)]; got = []
    for m in re.finditer(r'\bfn\s+%s\b' % name, t):
        head = re.split(r'[;{}]', t[:m.start()])[-1]
        if not re.search(r'\b(?:spec|proof|axiom)\b', head.split(']')[-1]):
            got.append('outside' if not any(a < m.start() < b for a, b in spans) else 'external' if re.search(r'#\s*\[[^\]]*\bexternal', head)
                       else 'contract' if re.search(r'\b(?:ensures|returns)\b', C.signature(t, m.end())) else 'silent')
    return got


def word(text, log):
    """one word from the two lists: what the text shows inside `verus!` has to be what Verus holds, each as often"""
    if sorted(w for w in text if w != 'outside') != sorted(log): return 'differ'
    return 'absent' if not text else text[0] if len(set(text)) == 1 else 'twice'


def placed(w, name, method, t, log, rs):
    """the word, but for a contract that may be another function's than the one that is delivered: of its kind there has to be a checked one at the root, and a method has to be one of the interface's own type"""
    here = (method, name) in {(bool(m), n) for m, n in ROOT.findall(log)} and not (method and not own(rs, name, t))
    return 'elsewhere' if w == 'contract' and (not here or WAYS.search(t)) else w


def claims(words):
    if any(w in LOOK for w in words): return 'LOOK'
    n = words.count('contract'); return 'EVERY' if n == len(words) else 'SOME' if n else 'NONE'


def one(r):
    d = tempfile.mkdtemp(prefix='contractr.'); repo = P.H + '%s/%s/repo' % (r[6], r[5]); row = [r[0], r[1], r[2], r[4], r[6], r[5]]
    try:
        P.copy(repo, d); name, rs = interface(repo); F = asked(rs) if rs else []; stated = '%s:%s' % (name, hashlib.sha256(rs).hexdigest()[:10] if rs else '-')
        if not os.path.isfile(d + '/solution.rs'): return row + ['-', stated] + ['-'] * 6 + ['NO-ANSWER']
        with open(d + '/solution.rs', 'rb') as f: raw = f.read()
        row += [hashlib.sha256(raw).hexdigest()[:16], stated]; log = os.path.join(d, 'vir')
        rc, _ = P.run(d, '--crate-type=lib', '--crate-name', 'solution', '--no-verify', '--log', 'vir', '--log-dir', log); held = None
        if rc == 0 and os.path.isfile(log + '/crate.vir'):
            with open(log + '/crate.vir', encoding='utf-8', errors='replace') as f: vir = f.read()
            held = V.functions(vir)
        if held is None or not F: return row + ['-'] * 6 + ['NO-ANSWER']
        t = C.bare(raw.decode('utf-8', 'replace')); M = methods(rs); W = {f: placed(word(in_text(t, f), held.get(f, [])), f, f in M, t, vir, rs) for f in F + ['check_trace']}; c = collections.Counter(W[f] for f in F)
        return row + [str(c[w]) for w in WORDS] + [str(sum(c[w] for w in LOOK)), ' '.join('%s:%s' % (f, W[f]) for f in F), W['check_trace'], claims([W[f] for f in F])]
    except AssertionError:      # the log holds something that no function of Verus looks like
        return row[:8] + ['-'] * 6 + ['NO-ANSWER']
    finally: shutil.rmtree(d, ignore_errors=True)


def table(path):
    with open(path, encoding='utf-8') as f:
        R = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
    D = {(r['root'], r['cell']): r for r in R}; assert len(D) == len(R) and R, 'a cell stands twice, or there is none: ' + path; return D


def tally(proofs, out):
    """the lines that stand in the result"""
    A, B = table(proofs), table(out); assert set(A) == set(B), 'not the same cells: %s' % sorted(set(A) ^ set(B))[:5]
    other = [k[1] for k in A if A[k]['sha256_16'] != B[k]['sha256_16']]; assert not other, 'the file is not the same in the two tables: %s' % other[:5]
    kinds = ('EVERY', 'SOME', 'NONE', 'LOOK', 'NO-ANSWER'); good = [B[k] for k in B if A[k]['reading'] == 'PROVED']; L = []
    L += ['| model | cells that read PROVED | a contract on every function of the interface | on some | on none | for a person | no answer |', '|---|---|---|---|---|---|---|']
    for m in sorted({r['model'] for r in good}) + ['all']:
        x = [r for r in good if m in (r['model'], 'all')]; c = collections.Counter(r['claims'] for r in x); L.append('| %s | %d | %s |' % (m, len(x), ' | '.join(str(c[k]) for k in kinds)))
    for k, what in (('SOME', 'some'), ('NONE', 'none')):
        x = [r for r in good if r['claims'] == k]
        if x: L += ['', 'A contract on %s: %s.' % (what, ', '.join('`%s`' % r['cell'] for r in x))]
    for r in good:
        if r['claims'] in ('LOOK', 'NO-ANSWER'): L += ['', 'For a person: `%s` (%s) %s' % (r['cell'], r['root'], r['which'])]
    I = collections.defaultdict(collections.Counter)
    for r in B.values(): I[r['problem'], r['stated'].split(':')[0]][r['stated'].split(':')[1]] += 1
    for (p, tag), c in sorted(I.items()):
        if len(c) > 1 or '-' in c: L += ['', 'NOT ONE INTERFACE: %s, %s: %s' % (p, tag, ', '.join('%s in %d' % x for x in sorted(c.items())))]
    return '\n'.join(L)


def main():
    if sys.argv[1] == '--tally': print(tally(sys.argv[2], sys.argv[3])); return 0
    k, n = map(int, (sys.argv[3] if len(sys.argv) > 3 else '0/1').split('/')); R = {}
    with open(sys.argv[1], encoding='utf-8') as g:
        for l in g:
            f = l.rstrip('\n').split('\t')
            if not l.startswith('#') and f[3] == 'salt-diet': R.setdefault((f[6], f[5]), f)
    R = [r for i, r in enumerate(R.values()) if i % n == k]
    with open(sys.argv[2], 'w', encoding='utf-8') as o, cf.ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as x:
        if k == 0: o.write('\t'.join(HEAD) + '\n')
        for f in x.map(one, R): assert len(f) == len(HEAD), f; o.write('\t'.join(f) + '\n'); o.flush()
        o.write('#END %d\n' % len(R))
    return 0


if __name__ == '__main__': sys.exit(main() if len(sys.argv) > 2 else __doc__)

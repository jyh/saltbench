"""by_function.py: made functions-ep-34aa0535.tsv, on the run box. The verifier's answer for the task's own lemma and for each helper lemma of one episode's file, each function asked
by itself, and for the whole file. It reads a copy of the file; the options are those of the episode's own referee.
usage: python3 by_function.py VERUS FILE.rs OWN_LEMMA > functions-EPISODE.tsv      (OWN_LEMMA: the last part of the episode's task_id)
body_chars: the length of the function's body without white space and comments. calls: the helper lemmas that its body names, `-` for none."""
import hashlib, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
verus, path, own = sys.argv[1:]; sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
with open(path, encoding='utf-8') as f:
    text = f.read()
START = re.compile(r'(?m)^(?:pub )?proof fn (\w+)'); helpers = text.index('\n// start_def helpers\n')
at = [m for m in START.finditer(text) if m[1] == own or m.start() > helpers]; names = [m[1] for m in at]
assert names.count(own) == 1 and len(set(names)) == len(names)


def body(m):
    """from the first line that is `{` alone to the first one after it that is `}` alone"""
    a = text.index('\n{\n', m.start()) + 3; b = text.index('\n}\n', a - 1)
    return re.sub(r'\s+', '', re.sub(r'//[^\n]*', '', text[a:b])), re.sub(r'//[^\n]*', '', text[a:b])


def ask(*only):
    r = subprocess.run([verus, '--crate-type=lib', '--rlimit', '250', '--smt-option', 'smt.random_seed=0', *only, path], capture_output=True, text=True)
    v, e = re.search(r'verification results:: (\d+) verified, (\d+) errors', r.stdout + r.stderr).groups()
    assert (r.returncode == 0) == (e == '0'), r.returncode
    return v, e


with ThreadPoolExecutor(5) as pool:
    rows = list(pool.map(lambda n: ask('--verify-root', '--verify-function', n), names)); whole = ask()
print('# %s, sha256 %s\n# the verifier, sha256 %s' % (os.path.basename(path), sha(path), sha(verus)))
print('function\tkind\tbody_chars\tcalls\tverified\terrors')
for m, (v, e) in zip(at, rows):
    short, full = body(m); print(m[1], 'own' if m[1] == own else 'helper', len(short), ' '.join(n for n in names if n != m[1] and re.search(r'\b%s\b' % n, full)) or '-', v, e, sep='\t')
print('the whole file', 'whole', '-', '-', *whole, sep='\t')

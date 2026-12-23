"""read_corpus.py CLONE languages|rust: made languages.tsv and rust.tsv from a clone of https://github.com/datacurve-ai/deep-swe at 0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea. Reads only.
languages: how many tasks have each language, by the exact field of the index and by the exact field of each task's own file. rust: of each Rust task, what its solution.patch adds."""
import collections, hashlib, json, os, re, subprocess, sys, tomllib
C, what = sys.argv[1:]; assert what in ('languages', 'rust'), what; T = os.path.join(C, 'tasks'); REV = '0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea'
assert subprocess.run(['git', '-C', C, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() == REV and not subprocess.run(['git', '-C', C, 'status', '--porcelain', '--', 'tasks'], capture_output=True, text=True).stdout


def read(*p):
    with open(os.path.join(T, *p), encoding='utf-8') as f:
        return f.read()


index = {t['task_id']: t for t in json.loads(read('manifest.json'))['tasks']}; entries = sorted(os.listdir(T)); dirs = [d for d in entries if os.path.isdir(os.path.join(T, d))]
own = {d: tomllib.loads(read(d, 'task.toml'))['metadata']['language'] for d in dirs}; assert set(index) == set(own) and all(index[d]['language'] == own[d] for d in own)
print('# deep-swe at %s, licence Apache-2.0. manifest.json has sha256 %s' % (REV, hashlib.sha256(read('manifest.json').encode()).hexdigest()))
if what == 'languages':
    print('# source `entries`: what stands in the folder tasks/, directories and files. The two others: tasks by language\nsource\twhat\tn')
    print('entries\tdirectories\t%d\nentries\tfiles\t%d' % (len(dirs), len(entries) - len(dirs)))
    for name, have in (('manifest.json', [t['language'] for t in index.values()]), ('task.toml', list(own.values()))):
        for l, n in collections.Counter(have).most_common():
            print(name, l, n, sep='\t')
else:
    M = {'async': r'\basync\b', 'unsafe': r'\bunsafe\b', 'RefCell': r'\bRefCell\b', 'Cell': r'\bCell<', 'Rc': r'\bRc<', 'SystemTime': r'\bSystemTime\b', 'thread': r'thread'}
    print('# crates: the folders that hold the src/ of the files. added: added lines; with_headers: every line that begins with +, the names of the files too. The markers are counted on the added\n# lines, as words; but `thread` is counted inside a longer word too, and Cell_anywhere counts `Cell<` in `RefCell<` too')
    print('task\trepo\tfiles\tcrates\tadded\twith_headers\t' + '\t'.join(M) + '\tCell_anywhere')
    for d in sorted(own):
        if own[d] == 'rust':
            s = read(d, 'solution', 'solution.patch'); files = re.findall(r'^diff --git a/(\S+) b/', s, re.M); plus = re.findall(r'^\+.*', s, re.M); add = '\n'.join(l[1:] for l in plus if not l.startswith('+++ ')); assert add and all('src/' in f for f in files), d
            print(d, index[d]['repo'], len(files), len({f.split('src/')[0] for f in files}), add.count('\n') + 1, len(plus), *(len(re.findall(m, add)) for m in M.values()), add.count('Cell<'), sep='\t')

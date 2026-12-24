"""closure.py SYSTEMS-REPO REF [PROBLEM ...] : is each card's statement section closed over itself and the interface? Prints closure.tsv.

For every card with a `## Statement` section: the names the section USES that the withheld reference DEFINES and that neither the section nor
the interface defines: constants, types, and functions or methods where they are called. For a PROBLEM on the command line the names are
left out and only counted. The systems tree is not public, so a clone can not run this.
LIMIT: a name the reference does not define either is not reported; the names of the language's and the verifier's libraries are such names."""
import re, subprocess, sys

REPO, REF, COUNT_ONLY = sys.argv[1], sys.argv[2], set(sys.argv[3:])
ROOT = 'tasks/systems-v3'
DEF = re.compile(r'\b(fn|struct|enum|union|trait|type|const|static)\s+([A-Za-z_]\w*)')


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, check=True).stdout.decode()


def strip(t):
    return re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?\*/', '', t, flags=re.S))


def defined(t):
    return {name: kind for kind, name in reversed(DEF.findall(t))}


cards = [p for p in git('ls-tree', '-r', '--name-only', REF, ROOT).split() if re.fullmatch(ROOT + r'/[^/]+/card\.md', p)]
if not cards:
    raise SystemExit('REFUSED: no card at this commit')
print('problem\tsection_bytes\titems\tverdict\tconstants\ttypes\tfunctions')
sections = 0
for card in sorted(cards):
    problem = card.split('/')[-2]
    m = re.search(r'^## Statement.*?^```rust\n(.*?)^```', git('show', f'{REF}:{card}'), re.S | re.M)
    if not m:
        continue
    sections += 1
    section = strip(m.group(1))
    have = defined(section) | defined(strip(git('show', f'{REF}:{ROOT}/{problem}/G/interface.rs')))
    miss = {'const': [], 'type': [], 'fn': []}
    for name, kind in sorted(defined(strip(git('show', f'{REF}:{ROOT}/{problem}/G/withheld/reference/solution.rs'))).items()):
        if name in have:
            continue
        if kind == 'fn':
            used = re.search(r'\b' + name + r'\s*(?:::<[^>]*>)?\(', section)
        else:
            used = re.search(r'\b' + name + r'\b', section)
        if used:
            miss['fn' if kind == 'fn' else 'const' if kind in ('const', 'static') else 'type'].append(name)
    cells = [(str(len(v)) if problem in COUNT_ONLY else ' '.join(v)) if v else '-' for v in miss.values()]
    print('\t'.join([problem, str(len(m.group(1).encode())), str(len(DEF.findall(section))), 'NOT-CLOSED' if any(miss.values()) else 'closed', *cells]))
if not sections:
    raise SystemExit('REFUSED: no section at this commit')

#!/usr/bin/env python3
"""Every result verifier can still go red: each program with a --selftest is run with it, and the programs are the ones that harness/SELF-TESTS.txt names, both ways.

  run_selftests.py               compare the list, then run every program that is found, side by side: each has to return 0
  run_selftests.py --check       compare the list only
  run_selftests.py --found       the programs that are found, one a line, sorted: what the list has to hold
  run_selftests.py --share K/N   as the first, for the K-th of N shares of the programs; the N shares together are all of them
  run_selftests.py --self-test   in a small repository: a program lost, new, twice or out of order on the list, an empty list, no list, a red program, one that does not end, one
                                 that is not there, and a program list that cannot be read are each refused; the list as it stands is accepted;
                                 and the repository that a caller names in GIT_DIR keeps every byte, under this test and under the others that make a repository

FOUND is a tracked harness/*verify*.py, or a program that harness/RESULT-CHECKERS.tsv runs in a clone, that has the word --selftest in it.
WHY A LIST AND NOT A NUMBER: two changes that each add a program both wrote the next number, and git joined them without a conflict to a number that was wrong. Two new lines
join to a list that is right, or they stand side by side and git asks.
Exit 0: the list is right and every program green. 1: one of the two is not so. 2: could not look."""
import contextlib, io, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST, WORD = 'harness/SELF-TESTS.txt', '--selftest'
LIMIT = 600                            # seconds for one program; the slowest took 75 on the day this was written, on a busy machine


def drop_git_env():
    """git gives a hook GIT_DIR and GIT_INDEX_FILE, any caller can export them, and neither `cwd` nor `git -C` outranks them."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:
        del os.environ[k]


class CannotLook(Exception):
    pass


def ask(root, *command):
    p = subprocess.run(command, cwd=root, capture_output=True)
    if p.returncode:
        raise CannotLook('%s: exit %d: %s' % (' '.join(command[-2:]), p.returncode, p.stderr.decode('utf-8', 'replace').strip()[-200:]))
    return p.stdout.decode('utf-8')


def found(root):
    names = set(ask(root, 'git', 'ls-files', '-z', 'harness/*verify*.py').split('\0')) | set(ask(root, sys.executable, 'scripts/check_result_files.py', '--programs').split('\n'))
    out = []
    for n in sorted(names - {''}):
        with open(os.path.join(root, n), encoding='utf-8') as f:
            if WORD in f.read():
                out.append(n)
    return out


def listed(root):
    with open(os.path.join(root, LIST), encoding='utf-8', newline='') as f:
        return [l for l in f.read().removesuffix('\n').split('\n') if not l.startswith('#')]


def findings(have, want):
    """what is wrong with the list `want`, where the programs `have` are found"""
    bad = ['%s is new: add its line to %s' % (n, LIST) for n in have if n not in want]
    bad += ['%r is on the list and is not found: the file is gone, or has no %s in it, or no row of RESULT-CHECKERS.tsv runs it now' % (n, WORD) for n in sorted(set(want) - set(have))]
    bad += ['%r is on the list %d times' % (n, want.count(n)) for n in sorted(set(want)) if want.count(n) > 1]
    if want != sorted(want):
        bad.append('the list is not in order: `run_selftests.py --found` prints it')
    if not have:
        bad.append('no program is found: this looked at nothing')
    return bad


def one(root, name, limit):
    """None if the self-test of `name` is green, or what it said"""
    try:
        p = subprocess.run([sys.executable, name, WORD], cwd=root, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=limit)
    except subprocess.TimeoutExpired:
        return 'no end after %s s' % limit
    return None if p.returncode == 0 else 'exit %d\n%s' % (p.returncode, p.stdout.decode('utf-8', 'replace')[-4000:])


def main(root, argv, limit=LIMIT):
    share = (1, 1)
    if argv[:1] == ['--share'] and len(argv) == 2:
        k, _, n = argv[1].partition('/')
        if not (k.isdecimal() and n.isdecimal() and 1 <= int(k) <= int(n)):
            print('--share wants K/N'); return 2
        share = int(k), int(n)
    elif argv not in ([], ['--check'], ['--found']):
        print(__doc__); return 2
    try:
        have = found(root)
        if argv == ['--found']:
            print('\n'.join(have)); return 0
        bad = findings(have, listed(root))
    except (CannotLook, OSError, UnicodeDecodeError) as e:
        print('COULD NOT LOOK: %s' % e); return 2
    for b in bad:
        print('FAIL: ' + b)
    if argv == ['--check']:
        print('the list of self-tests: %d programs found, %s' % (len(have), 'as listed' if not bad else 'NOT as listed')); return 1 if bad else 0
    mine = have[share[0] - 1::share[1]]
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        said = list(pool.map(lambda n: one(root, n, limit), mine))
    for n, s in zip(mine, said):
        if s is not None:
            print('FAIL: %s %s: %s' % (n, WORD, s))
    green = said.count(None)
    print('self-tests: %d of %d green%s, %s' % (green, len(mine), '' if share == (1, 1) else ' in share %d/%d of %d' % (*share, len(have)), 'as listed' if not bad else 'NOT as listed'))
    return 0 if green == len(mine) and not bad else 1


def held(folder):
    """every file under it, and its bytes"""
    out = {}
    for at, _, files in os.walk(folder):
        for f in files:
            with open(os.path.join(at, f), 'rb') as h:
                out[os.path.relpath(os.path.join(at, f), folder)] = h.read()
    return out


# The self-tests outside of scripts/ and .githooks/ that make a repository. Two get a program that does nothing in the place of the client and of
# the verifier: they end red, behind the call that makes the repository. Only what they wrote is asked here.
MAKERS = (['bash', 'harness/check2b.selftest.sh'], [sys.executable, 'harness/selftest_agent_fence.py', '/usr/bin/true'],
          [sys.executable, 'harness/systems-v3/selftest_contract_reading.py', '/usr/bin/true'], ['bash', 'harness/systems-v3/bin/gate_x_x3_drive.sh'])


def self_test():
    """the arms of the list, and every maker, each under a caller that names its own repository"""
    drop_git_env()
    wrote = []
    with tempfile.TemporaryDirectory() as t:
        def caller(name):
            """a repository, and what names it. Its `description` is gone, so that a bare `git init` writes there too"""
            at = os.path.join(t, name)
            subprocess.run(['git', 'init', '-q', at], check=True)
            with contextlib.suppress(FileNotFoundError):
                os.remove(os.path.join(at, '.git', 'description'))
            return at, held(at), {'GIT_DIR': os.path.join(at, '.git'), 'GIT_INDEX_FILE': os.path.join(at, '.git', 'index')}

        def ask(k):
            at, before, named = caller('m%d' % k)
            home = os.path.join(t, 'home%d' % k); os.mkdir(home)
            subprocess.run(MAKERS[k], cwd=HERE, env=dict(os.environ, HOME=home, TMPDIR=home, JOBS='2', **named), stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=LIMIT)
            return held(at) == before

        with ThreadPoolExecutor(len(MAKERS)) as pool:
            wrote += [' '.join(m[1:]) for m, kept in zip(MAKERS, pool.map(ask, range(len(MAKERS)))) if not kept]
        at, before, named = caller('own')
        astray = subprocess.run([sys.executable, 'scripts/check_result_files.py', '--self-test'], cwd=HERE, env=dict(os.environ, **named), capture_output=True).returncode
        os.environ.update(named)
        drop_git_env()
        rc = arms_of_the_list()
        if held(at) != before:
            wrote.append('this self-test')
    if astray:
        print('FAIL: check_result_files.py asks the repository that its caller names in GIT_DIR, and not its own: exit %d' % astray)
    for w in wrote:
        print('FAIL: %s wrote into the repository that its caller names in GIT_DIR' % w)
    print("run_selftests self-test: %d of %d programs that make a repository leave the caller's alone" % (1 + len(MAKERS) - len(wrote), 1 + len(MAKERS)))
    return 1 if rc or wrote or astray else 0


def arms_of_the_list():
    GREEN, RED, SLOW = 'import sys\n# --selftest\nsys.exit(0)\n', 'import sys\n# --selftest\nprint("the planted word")\nsys.exit("and the other one")\n', 'import time\n# --selftest\ntime.sleep(20)\n'
    base = {'harness/a-verify.py': GREEN, 'harness/b-verify.py': GREEN, 'harness/c.py': GREEN, 'harness/d-verify.py': 'import sys\nsys.exit(1)\n', 'harness/e.py': RED,
            'harness/RESULT-CHECKERS.tsv': 'result\tcommand\nharness/RESULT-c.md\tpython3 harness/c.py --check\nharness/RESULT-l.md\tLOCAL python3 harness/e.py\n'}
    right = '# a comment\nharness/a-verify.py\nharness/b-verify.py\nharness/c.py\n'
    arms = []

    def arm(name, want, words, listing=right, argv=(), change=None, limit=60):
        with tempfile.TemporaryDirectory() as t:
            files = {**base, **(change or {})}
            if listing is not None:
                files[LIST] = listing
            os.makedirs(os.path.join(t, 'scripts')); os.makedirs(os.path.join(t, 'harness'))
            shutil.copy(os.path.join(HERE, 'scripts', 'check_result_files.py'), os.path.join(t, 'scripts'))
            for f, text in files.items():
                with open(os.path.join(t, f), 'wb') as h:
                    h.write(text if isinstance(text, bytes) else text.encode('utf-8'))
            for c in (['init', '-q'], ['add', '-A']):
                subprocess.run(['git', *c], cwd=t, check=True, capture_output=True)
            for f in [f for f, text in files.items() if text == 'GONE']:
                os.remove(os.path.join(t, f))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(t, list(argv), limit)
            said = out.getvalue()
            missing = [w for w in words if w not in said]
            arms.append((name, rc == want and not missing, 'exit %d for %d, not said: %s; it said: %s' % (rc, want, missing, said[-300:])))

    arm('the right list and three green programs', 0, ['3 of 3 green, as listed'])
    arm('the right list, compared only', 0, ['3 programs found, as listed'], argv=['--check'])
    arm('--check runs no program', 0, ['as listed'], argv=['--check'], change={'harness/a-verify.py': RED})
    arm('a program that the list does not have', 1, ['harness/b-verify.py is new', '3 of 3 green, NOT as listed'], '# a comment\nharness/a-verify.py\nharness/c.py\n')
    arm('the same, compared only', 1, ['harness/b-verify.py is new', 'NOT as listed'], 'harness/a-verify.py\nharness/c.py\n', ['--check'])
    arm('a line without its program', 1, ["'harness/z-verify.py' is on the list and is not found"], right + 'harness/z-verify.py\n')
    arm('a program that lost its self-test', 1, ["'harness/b-verify.py' is on the list and is not found", '2 of 2 green'], change={'harness/b-verify.py': 'import sys\n'})
    arm('a checker that no row runs now', 1, ["'harness/c.py' is on the list and is not found"], change={'harness/RESULT-CHECKERS.tsv': 'result\tcommand\nharness/RESULT-c.md\tNONE\n'})
    arm('a LOCAL checker is not asked', 1, ["'harness/e.py' is on the list and is not found", '3 of 3 green'], right + 'harness/e.py\n')
    arm('a line twice', 1, ["'harness/b-verify.py' is on the list 2 times"], right.replace('harness/c.py', 'harness/b-verify.py\nharness/c.py'))
    arm('two lines out of order', 1, ['not in order'], 'harness/b-verify.py\nharness/a-verify.py\nharness/c.py\n')
    arm('a line with a space after it', 1, ["'harness/c.py ' is on the list and is not found", 'harness/c.py is new'], right.replace('c.py', 'c.py '))
    arm('an empty list', 1, ['harness/a-verify.py is new'], '')
    arm('no list', 2, ['COULD NOT LOOK'], None)
    arm('a list that is not UTF-8 text', 2, ['COULD NOT LOOK'], b'harness/a-verify.py\n\xff\n')
    arm('nothing found and nothing listed', 1, ['this looked at nothing'], '# a comment\n', change={'harness/a-verify.py': 'x = 1\n', 'harness/b-verify.py': 'x = 1\n', 'harness/c.py': 'x = 1\n'})
    arm('a red program', 1, ['FAIL: harness/b-verify.py --selftest: exit 1', 'the planted word', 'and the other one', '2 of 3 green, as listed'], change={'harness/b-verify.py': RED})
    arm('a program that does not end', 1, ['harness/a-verify.py --selftest: no end after 2 s', '2 of 3 green'], change={'harness/a-verify.py': SLOW}, limit=2)
    arm('a tracked program that is not in the tree', 2, ['COULD NOT LOOK'], change={'harness/b-verify.py': 'GONE'})
    arm('the program of the rows is red', 2, ['COULD NOT LOOK', 'exit 1'], change={'harness/RESULT-CHECKERS.tsv': 'no\theader\nx\ty\n'})
    arm('the first of two shares', 0, ['2 of 2 green in share 1/2 of 3, as listed'], argv=['--share', '1/2'])
    arm('the second of two shares', 0, ['1 of 1 green in share 2/2 of 3, as listed'], argv=['--share', '2/2'])
    arm('the red one is in its share', 1, ['0 of 1 green in share 2/2 of 3'], argv=['--share', '2/2'], change={'harness/b-verify.py': RED})
    for words in (['--share', '3/2'], ['--share', '0/2'], ['--share', 'x'], ['--share'], ['--nonsense'], ['--check', '--found']):
        arm('the words %s' % ' '.join(words), 2, [], argv=words)
    arm('what is found is what the list has to hold', 0, ['harness/a-verify.py\nharness/b-verify.py\nharness/c.py\n'], '', ['--found'])
    bad = findings(found(HERE), listed(HERE)); arms.append(('the list as it stands', not bad, '; '.join(bad)))
    for name, ok, why in arms:
        if not ok:
            print('FAIL: %s: %s' % (name, why))
    print('run_selftests self-test: %d of %d' % (sum(ok for _, ok, _ in arms), len(arms)))
    return 0 if all(ok for _, ok, _ in arms) else 1


if __name__ == '__main__':
    drop_git_env()
    sys.exit(self_test() if sys.argv[1:] == ['--self-test'] else main(HERE, sys.argv[1:]))

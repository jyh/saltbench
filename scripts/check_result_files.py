#!/usr/bin/env python3
"""Every published RESULT stands in harness/RESULT-CHECKERS.tsv with the command that compares it with its tables, or with NONE.

  check_result_files.py              run every command, side by side, from the repository's root: each has to return 0
  check_result_files.py --local      the commands marked LOCAL too: they also read receipts of the runs that are not in this repository
  check_result_files.py --list       the files that have NONE
  check_result_files.py --programs   the programs of the commands that a clone can run, for the step that asks each of them for its --selftest
  check_result_files.py --self-test  a file that is not on the list, a checker that no row runs, a row without its file, a double row, an empty command, a command that does
                                     not name its file or that can hide a red, and a red checker are each refused; the list as it stands is accepted

A RESULT is a tracked file RESULT*.md. A new one is a red mark on its change until somebody writes its row, so a result without a checker
is a decision that a reader of the change can see; whether a red mark stops a merge is a setting of the forge, and on the day of writing it did not. NONE says that no command compares the file with its tables; it does not say that a figure in it is wrong.
LOCAL says that nobody can repeat the comparison from a clone alone.
WHAT GREEN MEANS is each checker's own business: many look for some of the figures only (the *-tables-verify.py files say which they leave out), and those that the
list marks SOMEWHERE do not see a second line that contradicts the true one, nor a line that their program does not print; how many files is printed. A row that is taken
out is seen here only if no other command of a clone names its file: the change that takes it out shows it."""
import csv, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.join(ROOT, 'harness', 'RESULT-CHECKERS.tsv')
LIMIT = 120                            # seconds for one command; the slowest took 6 on the day this was written


def drop_git_env():
    """git gives a hook GIT_DIR and GIT_INDEX_FILE, any caller can export them, and neither `cwd` nor `git -C` outranks them."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:
        del os.environ[k]


def everything():
    return subprocess.run(['git', '-C', ROOT, 'ls-files', '-z'], capture_output=True, text=True, check=True).stdout.split('\0')


def tracked():
    return [f for f in everything() if os.path.basename(f).startswith('RESULT') and f.endswith('.md')]


def rows():
    with open(LIST, encoding='utf-8') as f:
        return [(r['result'], (r['command'] or '').strip()) for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t')]


def somewhere(lines=None):
    """the files that the list marks: their commands ask only whether a line is somewhere in the file. Every line that begins with the mark is one, so that a
    mark with a slip in it is a mark on no file, and red"""
    if lines is None:
        with open(LIST, encoding='utf-8') as f:
            lines = f.read().split('\n')
    return [l.removeprefix('# SOMEWHERE').strip() for l in lines if l.startswith('# SOMEWHERE')]


PART = re.compile(r'\s*(?:(?:NEON_RUNS=receipts )?python3(?: -[IB]+)* [\w./-]+\.py(?: .*)?|cd [\w./-]+)\s*')      # what a command is made of, joined by && and |


def own(name, command):
    """every part of the command is a program of Python in a file, or a `cd`, and nothing beside them can turn a red into a green. One setting may
    stand before a program, the one that a row has; no other, for PYTHONOPTIMIZE=1 would take the program's asserts out. It names its own
    file (a checker's name begins with the file's), or runs a program that names it; what the program itself does is for its reader. A LOCAL
    command, which this check does not run, may be one program for several files, and has to name a program of this repository"""
    stem, programs = os.path.basename(name).removesuffix('.md'), [os.path.join(ROOT, p) for p in re.findall(r'[\w./-]+\.py\b', command)]; there = programs and all(map(os.path.isfile, programs))
    named = there if command.startswith('LOCAL ') else stem in command or there and any(stem in open(p, encoding='utf-8').read() for p in programs)
    return bool(named) and not re.search(r'\|\||[;#\n]|(?<!&)&(?!&)', command) and all(PART.fullmatch(p) for p in re.split(r'&&|\|', command.removeprefix('LOCAL ')))


def programs(table, local=False):
    """the files that the commands run, as paths from the root; a `cd` before a program counts. `local`: those of the LOCAL commands too"""
    out = set()
    for _, command in table:
        here = ''
        for part in re.split(r'&&|\|', command.removeprefix('LOCAL ')) if command != 'NONE' and (local or not command.startswith('LOCAL ')) else []:
            if part.strip().startswith('cd '):
                here = os.path.join(here, part.split()[1])
            else:
                out |= {os.path.normpath(os.path.join(here, p)) for p in re.findall(r'[\w./-]+\.py\b', part)[:1]}
    return sorted(out)


def wrong_list(files, table):
    names = [n for n, _ in table]
    return (['not on the list: %s' % f for f in files if f not in names] + ['on the list, and not in the repository: %s' % n for n in names if n not in files]
            + ['on the list twice: %s with %r' % r for r in sorted(set(table)) if table.count(r) > 1] + ['no command and no NONE: %s' % n for n, c in table if not c]
            + ['NONE beside a command: %s' % n for n, c in table if c == 'NONE' and names.count(n) > 1]
            + ['a command that does not name its file, or that can hide a red: %s: %s' % (n, c) for n, c in table if c not in ('', 'NONE') and not own(n, c)]
            + ['no command names its file: %s' % n for n in sorted({n for n, c in table if c not in ('', 'NONE') and not c.startswith('LOCAL ')})
               if not any(os.path.basename(n).removesuffix('.md') in c for m, c in table if m == n and not c.startswith('LOCAL '))])


def wrong_marks(table, marks):
    here = {n for n, c in table if c not in ('', 'NONE') and not c.startswith('LOCAL ')}
    return ['marked SOMEWHERE, and not a file that is checked now: %s' % n for n in marks if n not in here] + ['marked twice: %s' % n for n in sorted(set(marks)) if marks.count(n) > 1]


def unrun(files, table, tracked_files):
    """the programs that have a RESULT's name (its own, and no letter or digit after it) and that no command runs, by their paths; a LOCAL command counts. A checker
    whose name does not say its RESULT is not seen here"""
    stems = [os.path.basename(f).removesuffix('.md') for f in files]; ran = programs(table, True)
    return ['a checker that no row runs: %s' % f for f in tracked_files if f.endswith('.py') and f not in ran and any(re.match(re.escape(s) + r'(?![^\W_])', os.path.basename(f)) for s in stems)]


def run(command):
    try:
        r = subprocess.run(['bash', '-c', 'set -o pipefail; ' + command], cwd=ROOT, capture_output=True, text=True, timeout=LIMIT, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
        return r.returncode, (r.stdout + r.stderr).strip().split('\n')
    except subprocess.TimeoutExpired:
        return 'no end in %d s' % LIMIT, ['']


def judge(files, table, say=print, local=False, go=run):
    bad = wrong_list(files, table)
    kept = sorted({n for n, c in table if c.startswith('LOCAL ')})
    with ThreadPoolExecutor(min(8, os.cpu_count() or 2)) as ex:
        todo = sorted({(n, c.removeprefix('LOCAL ')) for n, c in table if c and c != 'NONE' and (local or not c.startswith('LOCAL '))}); each = sorted({c for _, c in todo})
        ended = dict(zip(each, ex.map(go, each)))      # a command that stands under more than one file runs once
    for name, command in todo:
        rc, out = ended[command]
        if rc != 0:
            bad.append('RED, rc %s: %s\n     %s\n     %s' % (rc, name, command, '\n     '.join(l[:300] for l in out[-8:])))
    none = [n for n, c in table if c == 'NONE']
    now = {n for n, _ in todo}
    say('%d RESULT files: %d checked now (%d commands), %d with NONE, %d with a LOCAL command, %d of them among those checked now%s' % (
        len(files), len(now), len(each), len(none), len(kept), len(now & set(kept)), '' if local or not kept else '; the LOCAL ones are not run:'))
    for n in kept if not local else []:
        say('     ' + n)
    marks = somewhere() if table == rows() else []; bad += wrong_marks(table, marks)
    if marks:
        say('%d of those checked now only by whether each printed line is somewhere in the file (SOMEWHERE in the list)' % len(marks))
    for b in bad:
        say('FAIL ' + b)
    return not bad


def self_test():
    files, table = tracked(), rows()
    quiet = lambda *_: None
    some = next(r for r in table if r[1] not in ('', 'NONE'))
    small, stem = [some[0]], os.path.basename(some[0]).removesuffix('.md'); other = next(r for r in table if r[1] not in ('', 'NONE') and r[0] != some[0])
    said = []; judge(files, [(files[0], 'false'), (files[1], 'false')], said.append)
    went = []; judge(files, [(files[0], 'false'), (files[1], 'false')], quiet, go=lambda c: went.append(c) or (1, ['']))
    both_kinds = []; judge(small, [some, (some[0], 'LOCAL ' + some[1])], both_kinds.append)
    red = lambda command: bool(wrong_list(small, [(some[0], command)]))
    one = 'python3 scripts/check_result_files.py --red %s' % stem      # a program that is red, in a command that is allowed
    arms = [('the list as it stands', not wrong_list(files, table), True), ('one command of it, run', judge(small, [some], quiet), True),
            ('a file that is not on the list', bool(wrong_list(files + ['harness/RESULT-new.md'], table)), True), ('a row without its file', bool(wrong_list(files, table + [('harness/RESULT-gone.md', 'NONE')])), True),
            ('a row written twice', bool(wrong_list(files, table + [table[0]])), True), ('no command and no NONE', bool(wrong_list(small, [(some[0], '')])), True),
            ('NONE beside a command', bool(wrong_list(small, [some, (some[0], 'NONE')])), True), ('a LOCAL command, not run', judge(small, [(some[0], 'LOCAL ' + one)], quiet), True), ('a LOCAL command, run', judge(small, [(some[0], 'LOCAL ' + one)], quiet, True), False),
            ('a command with the name of its file', red('python3 %s-verify.py && python3 x.py %s.md' % (stem, stem)), False), ('the checker of another file', red(other[1]), True), ('no checker', red('true'), True), ('a LOCAL command whose program is not there', red('LOCAL python3 harness/no-such.py'), True)]
    arms += [('a command that hides a red with %r' % x, red('python3 %s-verify.py%s' % (stem, x)), True) for x in ('; true', ' || true', ' & true', ' # x', '\ntrue')]
    arms += [('every checker by name has a row', not unrun(files, table, everything()), True), ('a checker that no row runs', unrun(['a/RESULT-x.md'], [('a/RESULT-x.md', 'python3 a/RESULT-x-tables-verify.py')], ['a/RESULT-x-tables-verify.py', 'a/RESULT-x-verify.py', 'a/RESULT-xy-verify.py', 'a/RESULT-x-verify.md']), ['a checker that no row runs: a/RESULT-x-verify.py'])]
    idle = lambda command, *there: len(unrun(['a/RESULT-x.md'], [('a/RESULT-x.md', command)], there))      # how many of these files no row runs
    arms += [('a checker of the same name in another folder', idle('python3 a/RESULT-x-verify.py', 'a/RESULT-x-verify.py', 'b/RESULT-x-verify.py'), 1), ('a checker that a command only names', idle('python3 y.py a/RESULT-x-verify.py', 'a/RESULT-x-verify.py'), 1),
             ('checkers with another ending', idle('NONE', 'a/RESULT-x-check.py', 'a/RESULT-x_verify.py', 'a/RESULT-x.py', 'a/RESULT-x2.py', 'a/RESULT-xy.py'), 3), ('a checker that a LOCAL row runs, behind a cd', idle('LOCAL cd a && python3 RESULT-x-verify.py', 'a/RESULT-x-verify.py'), 0)]
    five = 'harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md'; both = [r for r in table if r[0] == five]; less = [r for r in both if '--recuts' in r[1]]; missing = lambda t: any('no command names' in x for x in wrong_list([five], t))
    arms += [('both rows of a generated file', missing(both), False), ('the row that names it taken out', len(less) == 1 and missing(less), True), ('a LOCAL row that names it does not count', missing(less + [(five, 'LOCAL python3 x.py ' + five)]), True),
             ('the marks of the list', wrong_marks(table, somewhere()), []), ('a mark with a space after it, and one with a slip', somewhere(['# SOMEWHERE a.md ', '# SOMEWHERE a.md x', '# SOMEWHEREa.md', '# of SOMEWHERE b.md']), ['a.md', 'a.md x', 'a.md']), ('a mark on a file with NONE', bool(wrong_marks([('a.md', 'NONE')], ['a.md'])), True), ('a mark on no file', bool(wrong_marks(table, ['b.md'])), True), ('a mark twice', bool(wrong_marks([some], [some[0]] * 2)), True)]
    run_by = programs(table); arms += [('a program behind a cd', programs([('x', 'cd a/b && python3 c.py --check d.py'), ('y', 'LOCAL python3 e.py'), ('z', 'NONE')]) == ['a/b/c.py'], True), ('every program of the list is there', bool(run_by) and all(os.path.isfile(os.path.join(ROOT, p)) for p in run_by), True)]
    arms += [('one red command under two files, both named', sum('RED' in x for x in said) == 2, True), ('and run once', went, ['false']),
             ('a file with a command of each kind is said to be both', '1 with a LOCAL command, 1 of them among those checked now' in both_kinds[0], True)]
    arms += [('a command that is not a program of Python in a file: %r' % x, red(x % ('harness/%s-verify.py' % stem)), True) for x in
             ('! python3 %s --no-such', 'PYTHONOPTIMIZE=1 python3 %s', 'NEON_RUNS=other python3 %s', 'true %s', 'exit 0 && python3 %s', 'echo %s', 'test -n %s', 'python3 -c "pass" %s', 'python3 -m x %s', 'X="$(python3 %s)"', 'python3 %s | cat', 'trap "exit 0" EXIT && python3 %s')]
    arms += [('allowed: ' + x[:40], red(x), False) for x in (one, one + ' | python3 scripts/check_result_files.py --list', 'cd scripts && ' + one, 'NEON_RUNS=receipts python3 -I -B x.py ' + stem)] + [
            ('a red checker', judge(small, [(some[0], one)], quiet), False),
            ('a checker that is not there', judge(small, [(some[0], 'python3 harness/%s-no-such-verify.py' % stem)], quiet), False), ('a red first half of a pipe', judge(small, [(some[0], one + ' | python3 scripts/check_result_files.py --list')], quiet), False)]
    bad = [n for n, got, want in arms if got != want]
    print('self-test: %d arms, not as they should be: %s' % (len(arms), bad or 'none'))
    return not bad


if __name__ == '__main__':
    drop_git_env()
    if '--self-test' in sys.argv:
        sys.exit(0 if self_test() else 1)
    if '--red' in sys.argv:
        sys.exit(1)
    if '--list' in sys.argv:
        print('\n'.join(n for n, c in rows() if c == 'NONE'))
        sys.exit(0)
    if '--programs' in sys.argv:
        print('\n'.join(programs(rows())))
        sys.exit(0)
    green = judge(tracked(), rows(), local='--local' in sys.argv); idle = unrun(tracked(), rows(), everything())
    for i in idle:
        print('FAIL ' + i)
    sys.exit(0 if green and not idle else 1)

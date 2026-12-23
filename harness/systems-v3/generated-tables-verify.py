#!/usr/bin/env python3
"""generated-tables-verify.py RESULT.md | --recuts | --selftest: the results that a program printed (dollars and walls, correctness, the two of tokens,
and the Gemini 4 set). The program of record runs again on the inputs of record, and its WHOLE output, prose and tables, has to stand in the published
file line for line; only the commit in the second line, the head on the day of printing, may differ. An input that is changed later is red here when it
moves a line of the output.

What was appended later is no part of that output. A code block there has to be, but for blank lines at its ends, the tracked file that the line above it names; that
those files come out of their own programs is what --recuts asks: evidence/o37-agy-web-served-2026-11-20/recut/recut.py --check and
evidence/o37-agy-other-record-recut-2026-11-25/check_recut.py. Any other table line with a figure there is an error. See result_blocks.py for the count of figures.

WHAT IT DOES NOT SEE: the prose of the addenda (the number of its figures is printed), and an error in the program or in its inputs: the same program
printed the file. rc 0 the file is the output, 1 not, 2 usage."""
import contextlib, functools, io, os, re, subprocess, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, FIG, DATE, figs
EV = os.path.join(H, '..', '..', 'evidence')
M2, M3 = 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv', 'CELLMAP-correctness-tables-v3-2026-10-01.tsv'
PROGRAM = {'RESULT-descriptive-tables-v2-2026-09-27.md': ['tables_v2.py', '--map', M2],
           'RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md': ['tables_v2.py', '--map', M2, '--add-T', '../../evidence/o57-agy-subagent-unmetered-2026-10-13/addT.tsv'],
           'RESULT-cost-tables-v3-2026-09-29.md': ['tables_v3.py', '--map', M2, '--ev', '../../evidence/v3-cost-tables-2026-09-28'],
           'RESULT-correctness-tables-v3-2026-10-01.md': ['tables_correctness_v3.py', '--map', M3],
           'RESULT-ZF-gemini4-argon-2026-10-25.md': ['zf_result.py', '--print']}
RECUT = [os.path.join(EV, 'o37-agy-web-served-2026-11-20', 'recut'), os.path.join(EV, 'o37-agy-other-record-recut-2026-11-25')]      # in the order of the addenda; the Gemini 4 set has the first only
O37 = os.path.join(EV, 'o37-agy-web-served-2026-11-20', '')
AT_HEAD = re.compile(r'(?<=at repo head `)\w{12}(?=`)')
rows = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if not l.startswith('#')]
anyhead = lambda s: AT_HEAD.sub('~', s)


@functools.lru_cache(None)
def printed(name):
    """the lines that the program prints today. Its exit code is no verdict here: the token tables return 1 by registration (§D2), and say why in line 4"""
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'out.md'); shown = '--print' in PROGRAM[name]
        r = subprocess.run([sys.executable, '-B', *PROGRAM[name], *([] if shown else ['--out', out])], cwd=H, capture_output=True, text=True, encoding='utf-8')
        text = r.stdout if shown else open(out, encoding='utf-8').read() if os.path.exists(out) else ''
        if text.count('\n') < 50:
            sys.exit('%s printed %d lines, rc %d: %s' % (PROGRAM[name][0], text.count('\n'), r.returncode, r.stderr[-400:]))
        return tuple(anyhead(text).rstrip('\n').split('\n'))


def headings(D, name, want):
    """the heading lines that the program does not print and that have a figure"""
    if name.startswith('RESULT-ZF'):
        pop = next(m.group(1) for m in (re.match(r'POPULATION §G1: (\d+) conditions ', l) for l in want) if m); D.heading("on the pilot's %s conditions (desk ZF)" % pop)
        mine = {r[1]: r[3] for r in rows(O37 + 'records.tsv') if r[0] == 'ZF'}; served = {m: sum(int(r[4]) for r in rows(O37 + 'census.tsv') if mine.get(os.path.basename(r[0])) == m) for m in set(mine.values())}
        flash, argon = served['flash'], served['argon']; D.heading('(WEB-SERVED), %d RESULTS; ARGON %d. APPENDED;' % (flash, argon))
    if 'O57' in name:
        floor = [r for r in rows(os.path.join(EV, 'o57-agy-subagent-unmetered-2026-10-13', 'addT.tsv')) if r[2] == '1']; assert all(r[0].startswith('l8') for r in floor); D.heading('left no db (%d level-8 cells) is a FLOOR' % len(floor))
        D.heading("arXiv:2609.11076 v4's TABLES T1–T4, on the Captain's word \"yes\" to one replacement (council 2026-10-14, ruling 4). Versions 1–3 printed", 'numbers of versions, of tables and of a ruling')


def check(path, name):
    D, want, got = Doc(path), printed(name), anyhead(open(path, encoding='utf-8').read()).split('\n')
    same = lambda i: next((k for k, l in enumerate(want) if i + k >= len(got) or got[i + k] != l), len(want))      # how many lines of the output stand there
    start = max((i for i, l in enumerate(got) if l == want[0]), key=same, default=-1); end = start + len(want); held = start >= 0 and same(start) == len(want)
    if start < 0:
        D.fails.append('the first line that the program prints is not in the file: %s' % want[0])
    elif not held:
        k = same(start); D.fails.append('line %d is not what the program prints: %s' % (start + k + 1, want[k][:200]))
    late, fence, body, block = [], False, [], {}      # the code blocks after the output: (first line, name of the file, text)
    for n, l in enumerate(got[end:] if held else [], end + 1):
        if l.startswith('```'):
            fence = not fence
            if fence:
                above = next(x for x in reversed(got[:n - 1]) if x.strip()); body = []; first = n + 1
            else:
                late.append((first, above, '\n'.join(body)))
        elif fence:
            body.append(l)
    recut = RECUT[:1] if name.startswith('RESULT-ZF') else RECUT
    for (first, above, text), where in zip(late, recut):
        m = re.match(r'`(?:recut/)?([\w.-]+\.txt)`, verbatim', above); f = os.path.join(where, m.group(1)) if m else ''
        if not os.path.isfile(f) or open(f, encoding='utf-8').read().strip('\n') != text.strip('\n'):
            D.fails.append('the block at line %d is not the file that it names: %s' % (first, above[:120]))
        else:
            block.update(dict.fromkeys(range(first, first + text.count('\n') + 1)))
    if held and len(late) != len(recut):
        D.fails.append('%d code blocks after the output, not %d' % (len(late), len(recut)))
    for x in D.lines:
        if held and start < x[0] <= end or x[0] in block:
            x[3] = 'derived'
    for x in D.heads:
        if held and start < x[0] <= end:
            x[2:] = '~', 'derived'
    headings(D, name, want)
    if held:                                          # the prose of the output is compared as well: only the rest of it is still nobody's
        tables = {x[0] for x in D.lines}; D.prose -= sum(len(figs(l)) for n, l in enumerate(open(path, encoding='utf-8').read().split('\n')[start:end], start + 1) if n not in tables and not re.match(r'#{1,4} |```', l))
        print('%s: its %d lines are lines %d to %d of the file' % (PROGRAM[name][0], len(want), start + 1, end))
    return D


def recuts():
    with tempfile.TemporaryDirectory() as d:
        rc = [subprocess.run([sys.executable, '-B', *a]).returncode for a in ([os.path.join(RECUT[0], 'recut.py'), d, '--check'], [os.path.join(RECUT[1], 'check_recut.py')])]
    print('the two re-cuts, rc: %s' % rc); return 1 if any(rc) else 0


def selftest():
    """in each file, under each heading that has a figure in a table: the first figure changed, its line taken out, its line doubled. All red"""
    missed = n = 0
    with tempfile.TemporaryDirectory() as d:
        copy = os.path.join(d, 'copy.md')

        def red(name, lines):
            with open(copy, 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines))
            with contextlib.redirect_stdout(io.StringIO()):
                return check(copy, name).end() == 1
        for name in PROGRAM:
            text = open(os.path.join(H, name), encoding='utf-8').read().split('\n'); assert not red(name, text), '%s: the published file is red' % name
            seen = set()
            for k, head, line, how in check(os.path.join(H, name), name).lines:
                if (head, how) in seen or not figs(line):
                    continue
                seen.add((head, how)); l = text[k - 1]; m = FIG.search(DATE.sub(lambda x: '~' * len(x.group()), l)); at = m.start()
                for what, new in (('changed', [l[:at] + str((int(l[at]) + 1) % 10) + l[at + 1:]]), ('taken out', []), ('doubled', [l, l])):
                    n += 1
                    if not red(name, text[:k - 1] + new + text[k:]):
                        missed += 1; print('NOT seen: %s line %d %s' % (name, k, what))
            other = [AT_HEAD.sub('0' * 12, l) for l in text]; n += other != text
            if red(name, other):
                missed += 1; print('red on another commit in line 2: %s' % name)
    print('self-test: %d changes in %d files, not as they should be: %s' % (n, len(PROGRAM), missed or 'none')); return 1 if missed or n < 100 else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['--selftest'], ['--recuts']):
        sys.exit(selftest() if a == ['--selftest'] else recuts())
    if len(a) != 1 or os.path.basename(a[0]) not in PROGRAM:
        print('usage: generated-tables-verify.py --selftest | --recuts | one of: ' + ' '.join(PROGRAM)); sys.exit(2)
    sys.exit(check(a[0], os.path.basename(a[0])).end())

#!/usr/bin/env python3
"""generated-tables-verify.py RESULT.md | --recuts | --selftest: the results that a program printed (dollars and walls, correctness, the two of tokens,
and the Gemini 4 set). The program of record runs again on the inputs of record, and its WHOLE output, prose and tables, has to stand in the published
file line for line; only the commit behind the words `at repo head`, the head on the day of printing, may differ. An input that is changed later is red here when it
moves a line of the output.

What was appended later is no part of that output. A code block there has to be, but for blank lines at its ends, the one tracked file that this RESULT has for that
addendum, and the line above it has to name that file; that those files come out of their own programs is what --recuts asks:
evidence/o37-agy-web-served-2026-11-20/recut/recut.py --check and evidence/o37-agy-other-record-recut-2026-11-25/check_recut.py; the third of the cost tables, evidence/agy-held-turns-2026-12-23/recut.py --check, and the last
two of the O57 tables, evidence/agy-meter-tail-2026-12-23/recut.py --check, have rows of their own in the list of checkers. Any other line of a table or a code
block is an error, above the output or after it, and the lines above the output are pinned as published. WHOLE pins each file byte for byte, as `prose` does in result_blocks.py: an addendum
changes it, and the RED line shows the new pin. See result_blocks.py for the count of figures.

WHAT IT DOES NOT SEE: whether the prose of the addenda was right on the day it was pinned (the number of its figures is printed), what result_blocks.py says that it does not see in a heading, and an error in the program or in its inputs: the same program
printed the file. rc 0 the file is the output, 1 not, 2 usage."""
import contextlib, functools, io, os, re, subprocess, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import COUNT, Doc, EXTRA, FIG, DATE, ODD, SPELT, counts, figs, gate_cells, pin_of, spelt, unnamed
EV = os.path.join(H, '..', '..', 'evidence')
M2, M3 = 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv', 'CELLMAP-correctness-tables-v3-2026-10-01.tsv'
PROGRAM = {'RESULT-descriptive-tables-v2-2026-09-27.md': ['tables_v2.py', '--map', M2],
           'RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md': ['tables_v2.py', '--map', M2, '--add-T', '../../evidence/o57-agy-subagent-unmetered-2026-10-13/addT.tsv'],
           'RESULT-cost-tables-v3-2026-09-29.md': ['tables_v3.py', '--map', M2, '--ev', '../../evidence/v3-cost-tables-2026-09-28'],
           'RESULT-correctness-tables-v3-2026-10-01.md': ['tables_correctness_v3.py', '--map', M3],
           'RESULT-ZF-gemini4-argon-2026-10-25.md': ['zf_result.py', '--print']}
RECUT = [os.path.join(EV, 'o37-agy-web-served-2026-11-20', 'recut'), os.path.join(EV, 'o37-agy-other-record-recut-2026-11-25')]
V2, O57, COST, RIGHT, ZF = PROGRAM
HELD = os.path.join(EV, 'agy-held-turns-2026-12-23')      # its recut.py --check has a row of its own in the list of checkers, and so has the next one's
TAIL = os.path.join(EV, 'agy-meter-tail-2026-12-23')
# the files of the code blocks after the output, in the order of the addenda, as the line above each block names them; the Gemini 4 set has the first only
BLOCKS = {name: [(RECUT[0], 'recut/%s-moved.txt' % s), (RECUT[1], '%s-moved-vs-ruled.txt' % s)][:1 if name == ZF else 2]
          for name, s in ((V2, 'descriptive-v2'), (O57, 'descriptive-v2-O57'), (COST, 'cost-v3'), (RIGHT, 'correctness-v3'), (ZF, 'ZF'))}
BLOCKS[COST].append((HELD, 'cost-v3-held-moved.txt')); BLOCKS[O57] += [(TAIL, 'descriptive-v2-O57-tail-moved%s.txt' % s) for s in ('', '-ruled')]
ABOVE = {O57: '804483437fd3', ZF: '1b1e484eb26b'}      # what stands above the output, by its sha256, 12 characters: in the others nothing does
WHOLE = {V2: '04e5788cb559', O57: '83a0aa0ab08e', COST: 'dae557d70cd5', RIGHT: '3d7cbb5efaa4', ZF: '603210041c68'}      # each published file, byte for byte
O37 = os.path.join(EV, 'o37-agy-web-served-2026-11-20', '')
AT_HEAD = re.compile(r'(?<=at repo head `)[0-9a-f]{12}(?=`)')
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
    """the heading lines that the program does not print and that have a figure, in digits or in words"""
    lane = 'ZF' if name.startswith('RESULT-ZF') else 'MATRIX'; its = {r[1] for r in rows(O37 + 'records.tsv') if r[0] == lane}; web = spelt(len({os.path.basename(r[0]) for r in rows(O37 + 'census.tsv')} & its))
    if lane == 'ZF':
        D.heading('%s FLASH PAXOS CELLS OF THIS RECORD' % web.upper()); D.heading('THE %s WEB-SERVED FLASH PAXOS CELLS' % web.upper())
    else:
        gone = re.findall(r'`(l\d\w+)`', next(h[1] for h in D.heads if 'CONTENT CELLS' in h[1])); gate_cells(D, name[:-3]); D.heading('THE %s WEB-SERVED MATRIX CELLS' % web.upper()); D.heading('THE %s CONTENT CELLS' % spelt(len(gone)).upper())
    if name == RIGHT:
        D.heading('WITHOUT THE %s CELLS THAT LEAVE' % spelt(SPELT.index(web) + len(gone)).upper()); D.heading('three CENSORED cells', 'the three that the note names')
    if name == COST:
        with open(os.path.join(HELD, 'cost-v3-held-moved.txt'), encoding='utf-8') as f: fell = sum(l.startswith('  GONE | gemini-3.1-pro-high |') and ' s |' in l for l in f)
        D.heading("TIME %s OF PRO'S WALL MEDIANS" % spelt(fell).upper()); D.heading('one share is of two models together', 'the two Gemini models')
    if name.startswith('RESULT-ZF'):
        pop = next(m.group(1) for m in (re.match(r'POPULATION §G1: (\d+) conditions ', l) for l in want) if m); D.heading("on the pilot's %s conditions (desk ZF)" % pop)
        mine = {r[1]: r[3] for r in rows(O37 + 'records.tsv') if r[0] == 'ZF'}; served = {m: sum(int(r[4]) for r in rows(O37 + 'census.tsv') if mine.get(os.path.basename(r[0])) == m) for m in set(mine.values())}
        flash, argon = served['flash'], served['argon']; D.heading('(WEB-SERVED), %d RESULTS; ARGON %d. APPENDED;' % (flash, argon))
    if 'O57' in name:
        floor = [r for r in rows(os.path.join(EV, 'o57-agy-subagent-unmetered-2026-10-13', 'addT.tsv')) if r[2] == '1']; assert all(r[0].startswith('l8') for r in floor); D.heading('left no db (%d level-8 cells) is a FLOOR' % len(floor))
        tail = [r for r in rows(os.path.join(TAIL, 'addT.tsv')) if r[2] == '1']; D.heading('THE %s LEVEL-8 CELLS HAD THEIR RECORDS' % {60: 'SIXTY'}[len(floor)]); D.heading('THE END OF %s PHASES' % spelt(len(tail)).upper())
        D.heading("arXiv:2609.11076 v4's TABLES T1–T4, on the Captain's word \"yes\" to one replacement (council 2026-10-14, ruling 4). Versions 1–3 printed", 'numbers of versions, of tables and of a ruling')


def check(path, name):
    D, want, got = Doc(path), printed(name), anyhead(open(path, encoding='utf-8').read()).split('\n')
    same = lambda i: next((k for k, l in enumerate(want) if i + k >= len(got) or got[i + k] != l), len(want))      # how many lines of the output stand there
    start = max((i for i, l in enumerate(got) if l == want[0]), key=same, default=-1); end = start + len(want); held = start >= 0 and same(start) == len(want)
    if start < 0:
        D.fails.append('the first line that the program prints is not in the file: %s' % want[0])
    elif not held:
        k = same(start); D.fails.append('line %d is not what the program prints: %s' % (start + k + 1, want[k][:200]))
    above = pin_of(got[:start]) if start > 0 else ''
    if above != ABOVE.get(name, ''):
        D.fails.append('the %d lines above the output are not the published ones: their pin is %s, not %s' % (start, above or 'none', ABOVE.get(name, 'none')))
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
    for (first, above, text), (where, its) in zip(late, BLOCKS[name]):
        if not above.startswith('`%s`, verbatim' % its) or open(os.path.join(where, os.path.basename(its)), encoding='utf-8').read().strip('\n') != text.strip('\n'):
            D.fails.append('the block at line %d is not %s, or the line above it names another file: %s' % (first, its, above[:120]))
        else:
            block.update(dict.fromkeys(range(first, first + text.count('\n') + 1)))
    if held and len(late) != len(BLOCKS[name]):
        D.fails.append('%d code blocks after the output, not %d' % (len(late), len(BLOCKS[name])))
    for x in D.lines:
        if held and start < x[0] <= end or x[0] in block:
            x[3] = 'derived'
    for x in D.heads:
        if held and start < x[0] <= end:
            x[2:] = '~', 'derived', len(counts(unnamed(x[1])))
    headings(D, name, want)
    if held:                                          # the prose of the output is compared as well: only the rest of it is still nobody's
        tables = {x[0] for x in D.lines}; D.prose -= sum(len(figs(l)) for n, l in enumerate(open(path, encoding='utf-8').read().split('\n')[start:end], start + 1) if n not in tables and not re.match(r'#{1,4} |```', l))
        print('%s: its %d lines are lines %d to %d of the file' % (PROGRAM[name][0], len(want), start + 1, end))
    return D


def recuts(programs=(('recut.py', '--check'), ('check_recut.py',))):
    """the two programs that make the files of the blocks, each in its own folder and with a folder to write in: 1 if either is red"""
    with tempfile.TemporaryDirectory() as d:
        rc = [subprocess.run([sys.executable, '-B', os.path.join(where, a[0]), *([d] if len(a) > 1 else []), *a[1:]]).returncode for where, a in zip(RECUT, programs)]
    print('the two re-cuts, rc: %s' % rc); return 1 if len(rc) != 2 or any(rc) else 0


def selftest():
    """in each file, under each heading that has a figure in a table: the first figure changed, its line taken out, its line doubled; the same for each
    heading that has a figure; each block after the
    output exchanged with each other file of its folder (its name and its text), and by its name alone, taken out with the line that names it, and doubled with it;
    a line above the output, and after it one more block or table of every form in EXTRA. All red, and --recuts is red when either of its two programs is"""
    missed = n = titles = 0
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
            for k, line, _, how, _ in check(os.path.join(H, name), name).heads:
                l = text[k - 1]; m = COUNT.search(unnamed(l))
                if m and how:      # a number in words: another word in its place
                    n += 1
                    if not red(name, text[:k - 1] + [l[:m.start()] + ('ninety' if m.group().islower() else 'NINETY') + l[m.end():]] + text[k:]):
                        missed += 1; print('NOT seen: %s, the heading in line %d, %s' % (name, k, m.group()))
                m = FIG.search(DATE.sub(lambda x: '~' * len(x.group()), unnamed(l)))
                if not m:
                    continue
                titles += 1
                for what, new in (('changed', [l[:m.start()] + str((int(l[m.start()]) + 1) % 10) + l[m.start() + 1:]]), ('taken out', []), ('doubled', [l, l])):
                    n += 1
                    if not red(name, text[:k - 1] + new + text[k:]):
                        missed += 1; print('NOT seen: %s, the heading in line %d %s' % (name, k, what))
            whole = '\n'.join(text); swaps = [('a sentence above the output', 'plain won.\n' + whole), ('a heading above the output', '# plain won\n' + whole)]
            swaps += [('one more: %s' % x, whole + '\n\n## one more\n\n' + '\n'.join(x)) for x in EXTRA + ODD]
            for where, its in BLOCKS[name]:
                i = whole.index('`%s`, verbatim' % its); a = whole.index('```\n', i) + 4; z = whole.index('```', a) + 3
                for f in sorted(x for x in os.listdir(where) if x.endswith('.txt') and x != os.path.basename(its)):
                    swaps.append(('its block %s is %s' % (its, f), whole[:i] + whole[i:a].replace(os.path.basename(its), f) + open(os.path.join(where, f), encoding='utf-8').read().strip('\n') + '\n' + whole[z - 3:]))
                swaps += [('its block %s under another name' % its, whole[:i] + whole[i:a].replace('-moved', '-other') + whole[a:]), ('its block %s taken out' % its, whole[:i] + whole[z:]), ('its block %s doubled' % its, whole[:z] + '\n\n' + whole[i:z] + whole[z:])]
            for what, new in (('a word more in its last line', whole.rstrip('\n') + ' not\n'), ('its last line as a quotation', '\n> '.join(whole.rstrip('\n').rsplit('\n', 1)) + '\n')):      # no figure moves: the pin alone sees it
                with open(copy, 'w', encoding='utf-8') as f:
                    f.write(new)
                n += 1
                with contextlib.redirect_stdout(io.StringIO()):
                    seen_by_pin, published = check(copy, name).end(prose=WHOLE[name]), check(os.path.join(H, name), name).end(prose=WHOLE[name])
                if not seen_by_pin or published:
                    missed += 1; print('NOT seen: %s, %s' % (name, what))
            for what, new in swaps:
                n += 1; assert new != whole, what
                if not red(name, new.split('\n')):
                    missed += 1; print('NOT seen: %s, %s' % (name, what))
            other, word = ([AT_HEAD.sub(x, l) for l in text] for x in ('0' * 12, 'no_commit_at')); n += other != text
            if word != text and not red(name, word):
                missed += 1; print('NOT seen: %s, a word where the commit stands' % name)
            if red(name, other):
                missed += 1; print('red on another commit behind `at repo head`: %s' % name)
        for good, bad in ((0, 1), (1, 0)):
            for k, rc in enumerate((good, bad)):
                with open(os.path.join(d, 'p%d.py' % k), 'w') as f:
                    f.write('raise SystemExit(%d)' % rc)
            n += 1
            if recuts([(os.path.join(d, 'p0.py'),), (os.path.join(d, 'p1.py'),)]) != 1:
                missed += 1; print('NOT seen: a red re-cut, rc %d and %d' % (good, bad))
    print('self-test: %d changes in %d files, %d headings among them, not as they should be: %s' % (n, len(PROGRAM), titles, missed or 'none')); return 1 if missed or n < 100 or not titles else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a in (['--selftest'], ['--recuts']):
        sys.exit(selftest() if a == ['--selftest'] else recuts())
    if len(a) != 1 or os.path.basename(a[0]) not in PROGRAM:
        print('usage: generated-tables-verify.py --selftest | --recuts | one of: ' + ' '.join(PROGRAM)); sys.exit(2)
    sys.exit(check(a[0], os.path.basename(a[0])).end(prose=WHOLE[os.path.basename(a[0])]))

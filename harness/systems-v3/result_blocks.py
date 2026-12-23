"""result_blocks.py: every line of every code block and table of a published RESULT is either DERIVED from tracked tables or NAMED with the
reason why it is not. Used by the RESULT-*-tables-verify.py files (rows 381 and 382 of the lane's queue).

A checker that asks "is this figure somewhere in the document" passes when the figure is wrong in the place that a reader looks at. Here the
comparison goes the other way: the lines of the document are the population, and a line that nobody derived is an error.

  D = Doc(path)                       the document's blocks, each under its nearest heading
  D.derived('§6', lines)              these whole lines stand in a block under a heading that has '§6' in it (runs of spaces are one space)
  D.quoted('§2b', 4, 'why', pattern)  the 4 lines there with a figure that match `pattern` say what no tracked file has; the reason is printed
  D.phrase(text)                      a sentence of the prose, made from derived figures, stands in the document (line breaks are spaces)
  main(check, default)                the program: `check(path)` gives D back; 1 if a derived line is absent, a block line with a figure is neither
                                      derived nor quoted, or a pattern is idle. --selftest: the published file is green, and each derived figure,
                                      changed alone, a line too many and a line too few are red.

WHAT IT DOES NOT SEE: figures in the prose that no `phrase` names (their number is printed), a figure that is wrong in the tracked tables too, the
order of the lines in a block, a wrong figure in a quoted line, and a digit in a line that has none but in names, paths, dates, shas and sections
(the numbers of those lines are printed as `passed over`)."""
import contextlib, csv, io, os, re, sys, tempfile

DATE = re.compile(r'\d{4}-\d\d-\d\d(?:T[\d:]+Z)?|\b\d\d:\d\d(?::\d\d)?Z?\b')
# a figure: no part of a word, a date, a path, a sha or a section. `4.295x`, `2010s`, `88.8%`, both ends of `0.529-0.817` and of `6/7`, and the 9 of
# `rc -9` are figures.
FIG = re.compile(r'(?<![\w.#@/:§])(?<![^\W\d]-)(?<![`)\]]-)(?:\d+/\d+(?![\w/\-]|:\d|\.\d)|\d[\d,]*(?:\.\d+)?(?=(?:x|s|k|M|GB|MB|pp)\b|-\d|(?![\w/\-]|:\d|\.\d)))')
figs = lambda line: [f for m in FIG.findall(DATE.sub('~', line)) for f in m.split('/')]
norm = lambda s: ' '.join(s.split())


def table(path):
    """the rows of a tab-separated table; lines that begin with # are its notes"""
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


class Doc:
    def __init__(self, path):
        self.text = open(path, encoding='utf-8').read()
        self.flat = norm(re.sub(r'\n>? ?', '\n', self.text))
        self.lines = []                # [line number, heading, text, how it was seen]
        self.fails, self.notes, self.phrases = [], [], 0
        head, fence, self.prose = '(top)', False, 0
        for n, l in enumerate(self.text.split('\n'), 1):
            if l.startswith('```'):
                fence = not fence
            elif fence or l.startswith('|') or l.startswith('    '):
                self.lines.append([n, head, norm(l), None])
            elif re.match(r'#{1,4} ', l):
                head = l
            else:
                self.prose += len(figs(l))
        if fence:
            self.fails.append('a code block is never closed')

    def under(self, where):
        got = [x for x in self.lines if where in x[1]]
        if not got:
            self.fails.append('no block under a heading with %r' % where)
        return got

    def derived(self, where, lines):
        free = self.under(where)
        for want in map(norm, lines):
            hit = next((x for x in free if x[2] == want and x[3] is None), None)
            if hit is None:
                self.fails.append('%s: derived, and not in the document: %s' % (where, want))
            else:
                hit[3] = 'derived'

    def quoted(self, where, count, why, pattern=r''):
        got = [x for x in self.under(where) if x[3] is None and figs(x[2]) and re.search(pattern, x[2])]
        if len(got) != count:
            self.fails.append('%s: %d lines to quote, not %d, for %r' % (where, len(got), count, why))
        for x in got:
            x[3] = 'quoted'
        self.notes.append((where, why, sum(len(figs(x[2])) for x in got), len(got)))

    def phrase(self, text):
        self.phrases += 1
        if norm(text) not in self.flat:
            self.fails.append('the prose does not say: %s' % norm(text))

    def end(self):
        known = {l for _, _, l, how in self.lines if how == 'derived'}
        for n, h, l, how in self.lines:
            if how is None and (figs(l) or l in known):
                self.fails.append('line %d is neither derived nor quoted: %s' % (n, l))
        fig = lambda how: sum(len(figs(l)) for _, _, l, h in self.lines if h == how)
        over = [n for n, _, l, how in self.lines if how is None and re.search(r'\d', l) and not figs(l)]
        print('derived: %d lines, %d figures' % (sum(x[3] == 'derived' for x in self.lines), fig('derived')))
        for where, why, k, n in self.notes:
            print('NOT derived, %s: %d figures in %d lines: %s' % (where, k, n, why))
        print('passed over: %d lines whose digits all belong to a name, a path, a date, a sha or a section%s' % (len(over), ': ' * bool(over) + ', '.join(map(str, over))))
        print('prose: %d sentences derived; the prose has %d figures, and this check does not look at the others' % (self.phrases, self.prose))
        for f in self.fails:
            print('RED  ' + f)
        print('FAILS: %s' % (len(self.fails) or 'NONE'))
        return 1 if self.fails else 0


def main(check, default):
    args = [a for a in sys.argv[1:] if a != '--selftest']
    path = args[0] if args else default
    if '--selftest' not in sys.argv:
        sys.exit(check(path).end())
    text = open(path, encoding='utf-8').read().split('\n')
    first = check(path)
    assert first.end() == 0, 'the published file itself is red'
    with tempfile.TemporaryDirectory() as tmp:
        copy = os.path.join(tmp, 'RESULT.md')

        def red(lines):
            with open(copy, 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines))
            with contextlib.redirect_stdout(io.StringIO()):
                return check(copy).end() == 1
        missed, n = [], 0
        assert not red(text), 'an unchanged copy is red'
        for k, _, _, how in first.lines:
            if how != 'derived':
                continue
            l = text[k - 1]
            for m in FIG.finditer(DATE.sub(lambda d: '~' * len(d.group()), l)):
                for part in re.finditer(r'[^/]+', m.group()):
                    at = m.start() + part.start() + max(i for i, c in enumerate(part.group()) if c.isdigit())
                    n += 1
                    if not red(text[:k - 1] + [l[:at] + str((int(l[at]) + 1) % 10) + l[at + 1:]] + text[k:]):
                        missed.append('line %d, %s' % (k, m.group()))
            if not red(text[:k - 1] + text[k:]):
                missed.append('line %d taken out' % k)
            if not red(text[:k] + [l] + text[k:]):
                missed.append('line %d twice' % k)
    print('self-test: %d derived figures changed one at a time, each line taken out and doubled; NOT seen: %s' % (n, missed or 'none'))
    sys.exit(1 if missed or not n else 0)

"""result_blocks.py: every line of every code block and table of a published RESULT, and every heading line (a title is one) that has a figure, is
either DERIVED from tracked tables or NAMED with the reason why it is not. Used by the RESULT-*-tables-verify.py files (rows 381 and 382 of the lane's queue).

A checker that asks "is this figure somewhere in the document" passes when the figure is wrong in the place that a reader looks at. Here the
comparison goes the other way: the lines of the document are the population, and a line that nobody derived is an error.

  D = Doc(path)                       the document's blocks, each under its nearest heading
  D.derived('§6', lines)              these whole lines stand in a block under a heading that has '§6' in it (runs of spaces are one space)
  D.quoted('§2b', 4, 'why', pattern)  the 4 lines there with a figure that match `pattern` say what no tracked file has; the reason is printed
  D.heading(text, why='')             this piece of a heading line stands in one, and accounts for its figures; with `why`, a piece that no tracked file has
  D.phrase(text)                      a sentence of the prose, made from derived figures, stands in the document (line breaks are spaces)
  main(check, default)                the program: `check(path)` gives D back; 1 if a derived line is absent, a block line with a figure is neither
                                      derived nor quoted, a heading has a figure outside every piece, or a pattern is idle. --selftest: the published file is green, and each derived figure,
                                      changed alone, a line too many and a line too few are red.

WHAT IT DOES NOT SEE: figures in the prose that no `phrase` names (their number is printed), a figure that is wrong in the tracked tables too, the
order of the lines in a block, a wrong figure in a quoted line, a wrong number in a NAME (`ERRATUM 1`, `LEVEL 7`, `rc=0`), a number written as a word
unless a piece or a phrase has it, and a digit in a line that has none but in names, paths, dates, shas and sections
(the numbers of those lines are printed as `passed over`)."""
import contextlib, csv, io, os, re, sys, tempfile

DATE = re.compile(r'\d{4}-\d\d-\d\d(?:T[\d:]+Z)?|\b\d\d:\d\d(?::\d\d)?Z?\b')
# a figure: no part of a word, a date, a path, a sha or a section. `4.295x`, `2010s`, `88.8%`, both ends of `0.529-0.817` and of `6/7`, and the 9 of
# `rc -9` are figures.
FIG = re.compile(r'(?<![\w.#@/:§])(?<![^\W\d]-)(?<![`)\]]-)(?:\d+/\d+(?![\w/\-]|:\d|\.\d)|\d[\d,]*(?:\.\d+)?(?=(?:x|s|k|M|GB|MB|pp)\b|-\d|(?![\w/\-]|:\d|\.\d)))')
# a number that is part of a name and counts nothing. Only heading lines are read with it.
NAME = re.compile(r'\b(?:AMENDMENT|ERRATUM|ADDENDUM|ADDENDA|NOTE|LEVEL|level|PHASE|phase|ITEM|[Rr]ule|line|sections?|clauses?) \d+(?:(?:, | and )\d+(?![\w.-]*\d))*(?![\w.]*\d)|\brc=\d+|\bExit code \d+')
figs = lambda line: [f for m in FIG.findall(DATE.sub('~', line)) for f in m.split('/')]
norm = lambda s: ' '.join(s.split())
unnamed = lambda line: NAME.sub(lambda m: '~' * len(m.group()), line)


def table(path):
    """the rows of a tab-separated table; lines that begin with # are its notes"""
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


class Doc:
    def __init__(self, path):
        self.text = open(path, encoding='utf-8').read()
        self.flat = norm(re.sub(r'\n>? ?', '\n', self.text))
        self.lines = []                # [line number, heading, text, how it was seen]
        self.heads = []                # [line number, text, what no piece has taken yet, how it was seen]
        self.fails, self.notes, self.phrases = [], [], 0
        head, fence, self.prose = '(top)', False, 0
        for n, l in enumerate(self.text.split('\n'), 1):
            if l.startswith('```'):
                fence = not fence
            elif fence or l.startswith('|') or l.startswith('    '):
                self.lines.append([n, head, norm(l), None])
            elif re.match(r'#{1,4} ', l):
                head = l
                self.heads.append([n, norm(l), unnamed(norm(l)), None])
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

    def heading(self, text, why=''):
        text = unnamed(norm(text))
        hit = next((x for x in self.heads if text in x[2]), None)
        if hit is None:
            self.fails.append('no heading line says: %s' % text)
            return
        hit[2] = hit[2].replace(text, '~', 1)
        hit[3] = 'quoted' if why else hit[3] or 'derived'
        if why:
            self.notes.append(('the heading in line %d' % hit[0], why, len(figs(text)), 1))

    def phrase(self, text):
        self.phrases += 1
        if norm(text) not in self.flat:
            self.fails.append('the prose does not say: %s' % norm(text))

    def end(self):
        known = {l for _, _, l, how in self.lines if how == 'derived'}
        for n, h, l, how in self.lines:
            if how is None and (figs(l) or l in known):
                self.fails.append('line %d is neither derived nor quoted: %s' % (n, l))
        for n, l, rest, how in self.heads:
            if figs(rest):
                self.fails.append('the heading in line %d has a figure that is neither derived nor named, %s: %s' % (n, ', '.join(figs(rest)), l))
        print('headings: %d figures derived in %d lines' % (sum(len(figs(unnamed(l))) - len(figs(rest)) for _, l, rest, how in self.heads if how == 'derived'), sum(x[3] == 'derived' for x in self.heads)))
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


def block_title(D, name, rows, n_more='', more=''):
    """what the first and the third line of the Claude blocks' results say alike: the model, the field, the extras, the cells, and the size of the table"""
    one = lambda c: (lambda s: s.pop() if len(s) == 1 else sys.exit('%s has %d values' % (c, len(s))))({r[c] for r in rows})
    D.heading('# RESULT — block %s · `%s` × %s × extras=%s · n=%d%s' % (name, one('model_served'), one('field'), one('extras'), len(rows), n_more))
    D.heading('/block%s-cells.tsv` (%d rows, %d columns%s)' % (name, len(rows), len(rows[0]), more))


def conditions(rows, reps=3):
    """how many conditions these rows are, each of them `reps` cells"""
    seen = [(r['problem'], r['arm']) for r in rows]
    assert all(seen.count(c) == reps for c in seen)
    return len(set(seen))


def own_test(tmp):
    """what no published file has: a heading that a piece covers in part, a number that only looks like a name, a condition with a cell too few"""
    def red(head, *pieces):
        with open(os.path.join(tmp, 'own.md'), 'w', encoding='utf-8') as f:
            f.write(head + '\n')
        D = Doc(f.name)
        for p in pieces:
            D.heading(p)
        with contextlib.redirect_stdout(io.StringIO()):
            return D.end() == 1
    assert not red('# T · n=24 · 7 runs', 'n=24', '7 runs') and not red('## AMENDMENT 26, ERRATUM 1, LEVEL 7, clauses 2, 3 and 4, `rc=0`, section 5(b), PHASE 2, 2026-09-21, §4, block-5')
    for bad in (['# T · n=24 · 7 runs'], ['# T · n=24 · 7 runs', 'n=24'], ['# T · n=24', 'n=2'], ['# T · n=24', 'n=25'], ['# T · n=24', 'n=24', 'n=24'], ['## LEVEL 7.5'], ['## LEVEL 7 84 cells'], ['## 7 LEVEL'], ['#### 3 of 3']):
        assert red(*bad), 'green, and it should not be: %s' % bad
    D = Doc(os.path.join(tmp, 'own.md')); D.heading('3 of 3', 'a reason'); assert D.heads[0][3] == 'quoted' and D.notes[0][2] == 2      # the last heading of the list above
    row = {'problem': 'p', 'arm': 'a'}; assert conditions([row] * 3) == 1
    try:
        conditions([row] * 2)
    except AssertionError:
        return
    raise SystemExit('a condition of two cells counts as whole')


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
        missed, n, titles = [], 0, 0
        own_test(tmp)
        assert not red(text), 'an unchanged copy is red'
        for k, how, names in [(x[0], x[3], str) for x in first.lines] + [(x[0], x[3], unnamed) for x in first.heads if figs(unnamed(x[1]))]:
            if how != 'derived':
                continue
            l = text[k - 1]
            for m in FIG.finditer(DATE.sub(lambda d: '~' * len(d.group()), names(l))):
                for part in re.finditer(r'[^/]+', m.group()):
                    at = m.start() + part.start() + max(i for i, c in enumerate(part.group()) if c.isdigit())
                    n += 1; titles += names is unnamed
                    if not red(text[:k - 1] + [l[:at] + str((int(l[at]) + 1) % 10) + l[at + 1:]] + text[k:]):
                        missed.append('line %d, %s' % (k, m.group()))
            if not red(text[:k - 1] + text[k:]):
                missed.append('line %d taken out' % k)
            if not red(text[:k] + [l] + text[k:]):
                missed.append('line %d twice' % k)
    if titles != sum(len(figs(unnamed(x[1]))) for x in first.heads if x[3] == 'derived'):
        missed.append('a figure of a heading that was never changed')
    print('self-test: %d derived figures (%d in headings) changed one at a time, each line taken out and doubled; NOT seen: %s' % (n, titles, missed or 'none'))
    sys.exit(1 if missed or not n else 0)

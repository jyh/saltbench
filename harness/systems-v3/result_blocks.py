"""result_blocks.py: every line of every code block and table of a published RESULT is DERIVED from tracked tables, or stands in the check as the
table's own WORDS, or is QUOTED: named with the reason why no tracked file has it, and pinned to the text that was published. A line that is none of
the three is an error, with a figure in it or without. Of a heading line (a title is one) every figure is derived or named. Used by the RESULT-*-tables-verify.py files (rows 381 and 382 of the lane's queue).

A checker that asks "is this figure somewhere in the document" passes when the figure is wrong in the place that a reader looks at. Here the
comparison goes the other way: the lines of the document are the population, and a line that nobody derived is an error.

  D = Doc(path)                       the document's blocks, each under its nearest heading
  D.derived('§6', lines, head)        these whole lines stand in a block under a heading that has '§6' in it (runs of spaces are one space), in this
                                      order; `head`, one line or more, is the heading of their columns, and stands above them
  D.words('§6', lines)                labels and headings that count nothing, written out in the check, in this order
  D.quoted('§2b', 4, 'why', pin, pattern)  the 4 lines there that nobody has taken yet and that match `pattern` say what no tracked file has; the
                                      reason is printed; `pin` is the sha256 of the lines, 12 characters
  D.heading(text, why='')             this piece of a heading line stands in one, and accounts for its figures; with `why`, a piece that no tracked file has
  D.phrase(text)                      a sentence of the prose, made from derived figures, stands in the document (line breaks are spaces), as often as
                                      `times` says, and is no part of a longer word or number
  main(check, default, layout)        the program: `check(path)` gives D back; 1 if a derived line is absent, a block line is none of the three, a
                                      heading has a figure outside every piece, a pattern is idle or a pin is not its lines'. `layout` pins where the
                                      lines stand: of each line its block, the call that takes it, and its text without the digits. --selftest: the
                                      published file is green; each derived figure, each figure of a heading and each of a phrase changed alone, each
                                      line of a block changed, taken out or doubled, and a line too many of every kind are red without the layout; each
                                      line moved into the next block, or exchanged with a line of it, is red with it.

WHAT IT DOES NOT SEE: figures in the prose that no `phrase` names (their number is printed); a wrong number in a NAME of a heading (`ERRATUM 1`, `LEVEL 7`,
`rc=0`, `O37`), and one written there as a word, unless a piece has it; a figure that is wrong in the tracked tables too; an error that a quoted line had on
the day it was published, for a pin says that the line is the same and not that it is right; that the layout was right on that day; where in its line a
word stands, for runs of spaces are one space; and a code block in the forms that the note at BARE lists, which a later addendum could have."""
import contextlib, csv, hashlib, io, os, re, sys, tempfile

DATE = re.compile(r'\d{4}-\d\d-\d\d(?:T[\d:]+Z)?|\b\d\d:\d[\dx](?::\d\d)?Z?\b')      # `01:3x` is an hour too, its last digit not written
# a figure: no part of a word, a date, a path, a sha or a section. `4.295x`, `2010s`, `88.8%`, both ends of `0.529-0.817`, of `6/7` and of `$13.77/11.75M`,
# and the 9 of `rc -9` are figures.
FIG = re.compile(r'(?<![\w.#@/:§])(?<![^\W\d]-)(?<![`)\]]-)(?:\d+(?:,\d{3})*(?:\.\d+)?/\d+(?:,\d{3})*(?:\.\d+)?(?=(?:x|s|k|M|GB|MB|pp)\b|(?![\w/\-]|:\d|\.\d))|\d[\d,]*(?:\.\d+)?(?=(?:x|s|k|M|GB|MB|pp)\b|-\d|(?![\w/\-]|:\d|\.\d)))')
# a number that is part of a name and counts nothing; more than one only after a plural word. Only heading lines are read with it.
NAME = re.compile(r'\b(?P<many>ADDENDA|sections|clauses) \d+(?:(?:, | and )\d+(?![\w.-]*\d))*(?![\w.]*\d)|\b(?:AMENDMENT|ERRATUM|ADDENDUM|NOTE|LEVEL|level|PHASE|phase|ITEM|SECTION|Section|[Rr]ule|line|section|clause) \d+(?![\w.]*\d)|\bMATRIX #\d+|\brc=\d+|\bExit code \d+')
# in a heading, a number that FIG takes for a part of something longer is an error as well: `999-cell`, `30:0`, `66/66/0/0`, `#999`
LOOSE = re.compile(r'(?<![\w§.\-])#?\d+(?:[.,:/]\d+)*(?!\w)')
figs = lambda line: [f for m in FIG.findall(DATE.sub('~', line)) for f in m.split('/')]
norm = lambda s: ' '.join(s.split())


def unnamed(line):
    """the line with a ~ for each character of its names; a list of names ends where its numbers do not run on by one"""
    def gone(m):
        have = list(re.finditer(r'\d+', m.group())); k = 1
        while m['many'] and k < len(have) and int(have[k].group()) == int(have[k - 1].group()) + 1:
            k += 1
        cut = have[k - 1].end() if m['many'] else len(m.group()); return '~' * cut + m.group()[cut:]
    return NAME.sub(gone, line)


def open_figs(rest):
    """the figures of a heading that no piece has taken"""
    return figs(rest) or LOOSE.findall(DATE.sub('~', rest))


def table(path):
    """the rows of a tab-separated table; lines that begin with # are its notes"""
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


def keyed(rows, *cols):
    """the rows by their key; a key that comes twice is an error, and not the last row's win"""
    out = {}
    for r in rows:
        k = r[cols[0]] if len(cols) == 1 else tuple(r[c] for c in cols)
        assert k not in out, 'two rows have the key %s' % (k,)
        out[k] = r
    return out


QUOTE = re.compile(r' {0,3}> ?')
FENCE = re.compile(r' {0,3}(`{3,}|~{3,})(.*)$')
# a table that does not begin with a pipe; one in HTML; a code block that begins in the line of a list's mark. Not every code block of a list is seen: a fence
# in the second line of an item, closed at the margin; a quotation in an item (`- > `) with a fence in it; text five spaces or more after the mark; a line that
# begins with spaces and then a tab; a fence behind an open HTML block. A page shows those as code and this check reads them as prose, or the reverse. No
# published file has one.
BARE = re.compile(r'\s*:?-+:?\s*(?:\|\s*(?::?-+:?\s*)?)+$|.*<(?:table|thead|tbody|tr|td|th|pre|h[1-6])\b|\s*(?:[-*+]|\d+[.)])\s+(?:`{3,}|~{3,})', re.I)
# a heading in a form that this check does not read: five marks or more, spaces before them, a tab after them, or a line of = or - under a line of text
HEAD, UNDER = re.compile(r' {0,3}#{1,6}(?:\s|$)'), re.compile(r' {0,3}(?:=+|-+)\s*$')
pin_of = lambda lines: hashlib.sha256('\n'.join(lines).encode()).hexdigest()[:12]


def unquoted(line, most=99):
    """the line without its first `most` marks of a quotation, and how many it had"""
    deep = 0
    while deep < most and (m := QUOTE.match(line)):
        line, deep = line[m.end():], deep + 1
    return line, deep


def alone(text):
    """the text as a pattern that is no part of a longer word or number"""
    left = r'(?<![\w.,/:+−-])' if text[0].isdigit() else r'(?<!\w)' if text[0].isalpha() else ''
    right = r'(?![\w%]|[.,/:-]\d)' if text[-1].isdigit() else r'(?!\w)' if text[-1].isalpha() else ''
    return left + re.escape(text) + right


class Doc:
    def __init__(self, path):
        self.text = open(path, encoding='utf-8').read()
        self.flat = norm(re.sub(r'\n>? ?', '\n', self.text))
        self.lines = []                # [line number, heading, text, how it was seen]
        self.heads = []                # [line number, text, what no piece has taken yet, how it was seen, how many of its figures are derived]
        self.fails, self.notes, self.said = [], [], []
        self.block, self.call, self.calls = {}, {}, 0      # by line number: the block that it stands in, and the call that took it
        head, fence, deep, b, last, self.prose, text = '(top)', '', 0, 0, 0, 0, 0      # `text`: the last line that was prose
        for n, whole in enumerate(self.text.split('\n'), 1):
            l, d = unquoted(whole, deep if fence else 99)      # in a code block a `>` more than the block has is text
            if fence and d < deep:
                fence = ''                                     # the quotation ends, and its code block with it
            m = FENCE.match(l)
            if fence and m and m[1].startswith(fence) and not m[2].strip():
                fence = ''
            elif not fence and m and not (m[1][0] == '`' and '`' in m[2]):
                fence, deep, b = m[1], d, b + 1
            elif fence or re.match(r' {0,3}\||    |\t', l):
                b += not fence and last != n - 1; last = n
                self.lines.append([n, head, norm(l), None]); self.block[n] = b
            elif re.match(r'#{1,4} ', l):
                head = l
                self.heads.append([n, norm(l), unnamed(norm(l)), None, 0])
            else:
                self.prose += len(figs(l))
                if HEAD.match(l) or UNDER.match(l) and text == n - 1:
                    self.fails.append('line %d is of a heading in a form that this check does not read: %s' % (n, l))
                text = n if l.strip() else text
                if BARE.match(l):
                    self.fails.append('line %d is of a table in a form that this check does not read: %s' % (n, l))
        if fence:
            self.fails.append('a code block is never closed')

    def under(self, where):
        got = [x for x in self.lines if where in x[1]]
        if not got:
            self.fails.append('no block under a heading with %r' % where)
        return got

    def take(self, where, lines, how, last=0):
        """each line, one after the other, below line `last`; gives the number of the last one"""
        free = self.under(where); self.calls += 1
        for want in map(norm, lines):
            hit = next((x for x in free if x[2] == want and x[3] is None and x[0] > last), None)
            if hit is None:
                self.fails.append('%s: %s, and not in the document%s: %s' % (where, how, ' below line %d' % last * bool(last), want))
            else:
                hit[3], last = how, hit[0]; self.call[last] = self.calls
        return last

    def derived(self, where, lines, head=()):
        self.take(where, lines, 'derived', self.take(where, [head] if isinstance(head, str) else head, 'words') if head else 0)

    def words(self, where, lines):
        self.take(where, lines, 'words')

    def quoted(self, where, count, why, pin, pattern=r''):
        got = [x for x in self.under(where) if x[2] and x[3] is None and re.search(pattern, x[2])]
        if len(got) != count:
            self.fails.append('%s: %d lines to quote, not %d, for %r' % (where, len(got), count, why))
        elif pin_of([x[2] for x in got]) != pin:
            self.fails.append('%s: the lines quoted for %r are not the published ones: their pin is %s, not %s' % (where, why, pin_of([x[2] for x in got]), pin))
        self.calls += 1
        for x in got:
            x[3] = 'quoted'; self.call[x[0]] = self.calls
        self.notes.append((where, why, sum(len(figs(x[2])) for x in got), len(got)))

    def heading(self, text, why=''):
        text = unnamed(norm(text))
        hit = next((x for x in self.heads if re.search(alone(text), x[2])), None)
        if hit is None:
            self.fails.append('no heading line says: %s' % text)
            return
        hit[2] = re.sub(alone(text), '~', hit[2], count=1)
        hit[3] = 'quoted' if why and hit[3] != 'derived' else 'derived'; hit[4] += 0 if why else len(figs(text))
        if why:
            self.notes.append(('the heading in line %d' % hit[0], why, len(figs(text)), 1))

    def phrase(self, text, times=1):
        self.said.append(norm(text)); n = len(re.findall(alone(norm(text)), self.flat))
        if n != times:
            self.fails.append('the prose says it %d times, not %d: %s' % (n, times, norm(text)))

    def end(self, layout=None):
        for n, h, l, how in self.lines:
            if l and how is None:
                self.fails.append('line %d is neither derived nor named: %s' % (n, l))
        for n, l, rest, *_ in self.heads:
            if open_figs(rest):
                self.fails.append('the heading in line %d has a figure that is neither derived nor named, %s: %s' % (n, ', '.join(open_figs(rest)), l))
        print('headings: %d figures derived in %d lines' % (sum(x[4] for x in self.heads), sum(x[3] == 'derived' for x in self.heads)))
        is_ = pin_of(['%s %s %s' % (self.block[n], self.call.get(n), re.sub(r'\d+', '#', l)) for n, _, l, _ in self.lines if l])
        if layout is not None and layout != is_:
            self.fails.append('a line stands in another block or in another place than in the published file: the layout is %s, not %s' % (is_, layout))
        fig = lambda how: sum(len(figs(l)) for _, _, l, h in self.lines if h == how); many = lambda how: sum(x[3] == how for x in self.lines)
        print('derived: %d lines, %d figures; the words of the tables: %d lines' % (many('derived'), fig('derived'), many('words')))
        for where, why, k, n in self.notes:
            print('NOT derived, %s: %d figures in %d lines, pinned as published: %s' % (where, k, n, why))
        print('prose: %d sentences derived; the prose has %d figures, and this check does not look at the others' % (len(self.said), self.prose))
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


# a line too many, of every kind: with no figure, with fractions alone, and in each form of a table that the published files do not use
EXTRA = [['```', x, '```'] for x in ('plain and salt-diet, exchanged', 'LRU 0/3 0/3', 'medians 8.88/1.67', '999,999')] + [
    ['~~~', 'plain', '~~~'], ['```', '~~~', 'plain', '~~~', '```'], ['```'], ['   ```', 'plain', '   ```'], ['> ```', '> plain', '> ```'], ['````', '```', '````'], ['| plain |'], ['  | plain |'], ['> | plain |'], ['    plain'], ['\tplain'],
    ['plain | salt-diet', '--- | ---', 'a | b'], ['plain | salt-diet |', '--- | --- |', 'a | b |'], ['plain | salt-diet', '---\t| ---', 'a | b'], ['- ```', '  plain 999,999', '  ```', '', '```'], ['> ```', '```', 'plain 999,999', '```', '```'],
    ['<table><tr><td>plain</td></tr></table>'], ['<table><caption>plain</caption></table>']]

# a heading too many: with a count that is no name, and in each form that is not read
ODD = [[x] for x in ('## 999 cells', '## plain costs 24x', '## a 999-cell block', '## 30:0', '## 66/66/0/0', '## #999', '## ADDENDUM 1, 999 cells', '## LEVEL 8, 999 CELLS, CHAIN D', '## ERRATUM 1 and 999 cells', '## clauses 2, 3, 999 cells',
                     '##### plain won', '###### plain won', ' # plain won', '#\tplain won', '> ##### plain won', '<h2>plain won</h2>')] + [['plain won', '==='], ['plain won', '---'], ['> plain won', '> ===']]


def own_test(tmp):
    """what no published file has: lines in another order, a line that two calls want, a phrase that is a part of something longer, a heading that a piece covers in part,
    a number that only looks like a name, a condition with a cell too few, a key that comes twice"""
    def red(*calls):
        with open(os.path.join(tmp, 'own.md'), 'w', encoding='utf-8') as f:
            f.write('# A\n```\n  head  a b\n  x  1 2\n  y  3 4\n  y  3 4\n  log 5\n```\nIt says 7 and\n> 7 more.\n')
        D = Doc(f.name)
        for how, *a in calls:
            getattr(D, how)(*a)
        with contextlib.redirect_stdout(io.StringIO()):
            return D.end() == 1
    rows, log = ('derived', 'A', ['x 1 2', 'y 3 4', 'y 3 4'], 'head a b'), ('quoted', 'A', 1, 'why', pin_of(['log 5']), 'log')
    assert not red(rows, log, ('phrase', '7', 2), ('phrase', 'and 7 more'))
    for bad in ([rows], [log], [rows, ('quoted', 'A', 1, 'why', pin_of(['log 6']), 'log')], [rows, log, ('phrase', '7')], [rows, log, ('phrase', '7', 3)], [rows, log, ('words', 'A', ['x 1 2'])], [rows, log, ('derived', 'B', [])],
                [log, ('derived', 'A', ['y 3 4', 'x 1 2', 'y 3 4'], 'head a b')], [log, ('derived', 'A', ['head a b', 'x 1 2', 'y 3 4'], 'y 3 4')], [log, ('derived', 'A', ['x 1 2', 'y 3 4'], 'head a b')]):
        assert red(*bad), 'green, and it should not be: %s' % (bad,)
    def title(head, *pieces):
        with open(os.path.join(tmp, 'own.md'), 'w', encoding='utf-8') as f:
            f.write(head + '\n')
        D = Doc(f.name)
        for p in pieces:
            D.heading(p)
        with contextlib.redirect_stdout(io.StringIO()):
            return D.end() == 1
    assert figs('$5.36/4.24M 6/7, 1.5/2.5x 1,024/2,048 v/3.1/4.2 3.1/4.2/5 1.5/v2') == '5.36 4.24 6 7 1.5 2.5 1,024 2,048'.split(), 'both ends of a pair'
    assert not title('# T · n=24 · 7 runs', 'n=24', '7 runs') and not title('## AMENDMENT 26, ERRATUM 1, LEVEL 7, clauses 2, 3 and 4, `rc=0`, section 5(b), PHASE 2, 2026-09-21, §4, block-5')
    assert not title('# At 01:0x, and at 01:3x') and title('# At 01:3y') and title('# 30 of 01:3x'), 'an hour whose last digit is not written'
    for bad in (['# T · n=24 · 7 runs'], ['# T · n=24 · 7 runs', 'n=24'], ['# T · n=24', 'n=2'], ['# T · n=24', 'n=25'], ['# T · n=24.5', 'n=24'], ['# T · 1.24 x', '24 x'], ['# T of tables', 'T of table'], ['# T · n=24', 'n=24', 'n=24'], ['## LEVEL 7.5'], ['## LEVEL 7 84 cells'], ['## 7 LEVEL'], ['#### 3 of 3']):
        assert title(*bad), 'green, and it should not be: %s' % bad
    D = Doc(os.path.join(tmp, 'own.md')); D.heading('3 of 3', 'a reason'); assert D.heads[0][3:] == ['quoted', 0] and D.notes[0][2] == 2, 'a quoted piece counts as derived'      # the last heading of the list above
    for first, second in ((('24 runs',), ('7 days', 'a reason')), (('7 days', 'a reason'), ('24 runs',))):
        title('# 24 runs · 7 days'); D = Doc(os.path.join(tmp, 'own.md')); D.heading(*first); D.heading(*second); assert D.heads[0][3:] == ['derived', 1], 'a quoted piece hides a derived one'
    assert unnamed('ADDENDA 9, 10 and 11, clauses 2, 3, 4') == '~' * 20 + ', ' + '~' * 15 and not title('a line\n\n---\n\nanother'), 'a list of names, or a rule under an empty line, is not read as one'
    row = {'problem': 'p', 'arm': 'a'}; assert conditions([row] * 3) == 1
    try:
        conditions([row] * 2)
    except AssertionError:
        pass
    else:
        raise SystemExit('a condition of two cells counts as whole')
    for text, bad in (('n=24', 'n=240 n=24.5 n=24,000 n=24/25 n=24% n=24x n=24-30 xn=24'), ('6 : 0', '96 : 0 .6 : 0 1,6 : 0 -6 : 0 6 : 0.5'), ('is 3.71', 'is 3.717 this 3.71')):
        assert re.search(alone(text), 'so %s. And' % text) and re.search(alone(text), '**%s**, %s' % (text, text)) and not re.search(alone(text), bad), text
    with open(os.path.join(tmp, 'own.md'), 'w', encoding='utf-8') as f:
        f.write('# A\n| a |\n| b |\n\n| c |\n```\nd\n```\n')
    assert list(Doc(f.name).block.values()) == [1, 1, 2, 3], 'the blocks are not counted as they stand'
    assert keyed([{'c': 1}, {'c': 2}], 'c')[2] == {'c': 2}
    try:
        keyed([{'c': 1, 'd': 1}, {'c': 1, 'd': 1}], 'c', 'd')
    except AssertionError:
        return
    raise SystemExit('a key that comes twice is taken')


def main(check, default, layout):
    args = [a for a in sys.argv[1:] if a != '--selftest']
    path = args[0] if args else default
    if '--selftest' not in sys.argv:
        sys.exit(check(path).end(layout))
    text = open(path, encoding='utf-8').read().split('\n')
    first = check(path)
    assert first.end(layout) == 0, 'the published file itself is red'
    with tempfile.TemporaryDirectory() as tmp:
        own_test(tmp)
        copy = os.path.join(tmp, 'RESULT.md')

        def red(lines, layout=None):
            with open(copy, 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines))
            with contextlib.redirect_stdout(io.StringIO()):
                return check(copy).end(layout) == 1
        missed, n, named, said, moved, titles = [], 0, 0, 0, 0, 0
        assert not red(text) and not red(text, layout), 'an unchanged copy is red'
        up = lambda l, at: l[:at] + str((int(l[at]) + 1) % 10) + l[at + 1:]      # one digit, one higher
        for k, _, seen, how in first.lines:
            if not seen:
                continue
            l = text[k - 1]
            if how == 'derived':
                for m in FIG.finditer(DATE.sub(lambda d: '~' * len(d.group()), l)):
                    for part in re.finditer(r'[^/]+', m.group()):
                        n += 1
                        if not red(text[:k - 1] + [up(l, m.start() + part.start() + max(i for i, c in enumerate(part.group()) if c.isdigit()))] + text[k:]):
                            missed.append('line %d, %s' % (k, m.group()))
            else:
                named += 1
            at = max(i for i, c in enumerate(l) if not c.isspace())
            for what, new in (('with its last character changed', [l[:at] + ('#' if l[at] != '#' else '~') + l[at + 1:]]), ('taken out', []), ('twice', [l, l])):
                if not red(text[:k - 1] + new + text[k:]):
                    missed.append('line %d %s' % (k, what))
        for k, l, _, how, _ in first.heads:
            if not how:
                continue
            l = text[k - 1]; own = 0
            for m in FIG.finditer(DATE.sub(lambda d: '~' * len(d.group()), unnamed(l))):
                for part in re.finditer(r'[^/]+', m.group()):
                    own += 1
                    if not red(text[:k - 1] + [up(l, m.start() + part.start() + max(i for i, c in enumerate(part.group()) if c.isdigit()))] + text[k:]):
                        missed.append('line %d, %s' % (k, m.group()))
            titles += own
            for what, new in (('taken out', []), ('twice', [l, l]))[:2 if own else 1]:      # a heading of words alone may stand twice
                if not red(text[:k - 1] + new + text[k:]):
                    missed.append('the heading in line %d %s' % (k, what))
        if titles != sum(len(figs(unnamed(x[1]))) for x in first.heads if x[3]):
            missed.append('a figure of a heading that was never changed')
        full = [(k, first.block[k], l) for k, _, l, _ in first.lines if l]; blocks = sorted({b for _, b, _ in full})
        for k, b, l in full:
            there = [x for x in full if x[1] == blocks[(blocks.index(b) + 1) % len(blocks)]]      # the next block, or the first one after the last
            j = there[-1][0]; rest = text[:k - 1] + text[k:]; i = j - (k < j)
            other = next((x for x in there if x[2] != l), None)
            for what, new in (('moved', rest[:i] + [text[k - 1]] + rest[i:]), ('exchanged', other and [text[other[0] - 1] if q == k else text[k - 1] if q == other[0] else t for q, t in enumerate(text, 1)])):
                if len(blocks) > 1 and new:
                    moved += 1
                    if not red(new, layout):
                        missed.append('line %d %s with the next block' % (k, what))
        inside = next((k for k, _, l, _ in first.lines if l and FENCE.match(text[k - 2])), None)      # the first line of a code block that is not in a quotation, where `> ```` would end it; a file may have none
        for x, rest in ((['> ```', 'plain 999,999', '> ```'], text[inside - 1:]), (['> ' + text[inside - 1]], text[inside:])) if inside else ():
            if not red(text[:inside - 1] + x + rest):
                missed.append('in a code block: %s' % x)
        raw = '\n'.join(text)
        for p in first.said:
            for m in re.finditer(r'(?:\s|\n>)+'.join(map(re.escape, p.split(' '))), raw):
                for d in re.finditer(r'\d+', m.group()):
                    said += 1
                    if not red(up(raw, m.start() + d.end() - 1).split('\n')):
                        missed.append('%s in the sentence: %s' % (d.group(), p))
        for x in EXTRA + ODD:
            if not red(text + ['', '## one more', ''] + x):
                missed.append('one more: %s' % x)
    print('self-test: %d derived figures, %d in the headings and %d numbers of %d sentences changed one at a time; each of the %d lines of the blocks changed, taken out and doubled (%d of them words or quoted); %d times a line put into another block; %d lines too many; NOT seen: %s' % (n, titles, said, len(first.said), sum(bool(x[2]) for x in first.lines), named, moved, len(EXTRA) + len(ODD) + 2, missed or 'none'))
    sys.exit(1 if missed or not n else 0)

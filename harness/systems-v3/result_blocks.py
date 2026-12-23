"""result_blocks.py: every line of every code block and table of a published RESULT is DERIVED from tracked tables, or stands in the check as the
table's own WORDS, or is QUOTED: named with the reason why no tracked file has it, and pinned to the text that was published. A line that is none of
the three is an error, with a figure in it or without. Used by the RESULT-*-tables-verify.py files (rows 381 and 382 of the lane's queue).

A checker that asks "is this figure somewhere in the document" passes when the figure is wrong in the place that a reader looks at. Here the
comparison goes the other way: the lines of the document are the population, and a line that nobody derived is an error.

  D = Doc(path)                       the document's blocks, each under its nearest heading
  D.derived('§6', lines, head)        these whole lines stand in a block under a heading that has '§6' in it (runs of spaces are one space), in this
                                      order; `head`, one line or more, is the heading of their columns, and stands above them
  D.words('§6', lines)                labels and headings that count nothing, written out in the check, in this order
  D.quoted('§2b', 4, 'why', pin, pattern)  the 4 lines there that nobody has taken yet and that match `pattern` say what no tracked file has; the
                                      reason is printed; `pin` is the sha256 of the lines, 12 characters
  D.phrase(text)                      a sentence of the prose, made from derived figures, stands in the document (line breaks are spaces), as often as
                                      `times` says, and is no part of a longer word or number
  main(check, default, layout)        the program: `check(path)` gives D back; 1 if a derived line is absent, a block line is none of the three, a
                                      pattern is idle or a pin is not its lines'. `layout` pins where the lines stand: of each line its block, the call
                                      that takes it, and its text without the digits. --selftest: the published file is green; each derived figure and
                                      each figure of a phrase changed alone, each line of a block changed, taken out or doubled, and a line too many of
                                      every kind are red without the layout; each line moved into the next block, or exchanged with a line of it, is red
                                      with it.

WHAT IT DOES NOT SEE: figures in the prose and in the headings of sections that no `phrase` names (the number of those in the prose is printed); a
figure that is wrong in the tracked tables too; an error that a quoted line had on the day it was published, for a pin says that the line is the same
and not that it is right; that the layout was right on that day; where in its line a word stands, for runs of spaces are one space; the words
of a heading; and a code block in the forms that the note at BARE lists, which a later addendum could have."""
import contextlib, csv, hashlib, io, os, re, sys, tempfile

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
BARE = re.compile(r'\s*:?-+:?\s*(?:\|\s*(?::?-+:?\s*)?)+$|.*<(?:table|thead|tbody|tr|td|th|pre)\b|\s*(?:[-*+]|\d+[.)])\s+(?:`{3,}|~{3,})', re.I)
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
        self.fails, self.notes, self.said = [], [], []
        self.block, self.call, self.calls = {}, {}, 0      # by line number: the block that it stands in, and the call that took it
        head, fence, deep, b, last, self.prose = '(top)', '', 0, 0, 0, 0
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
            else:
                self.prose += len(figs(l))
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

    def phrase(self, text, times=1):
        self.said.append(norm(text)); n = len(re.findall(alone(norm(text)), self.flat))
        if n != times:
            self.fails.append('the prose says it %d times, not %d: %s' % (n, times, norm(text)))

    def end(self, layout=None):
        for n, h, l, how in self.lines:
            if l and how is None:
                self.fails.append('line %d is neither derived nor named: %s' % (n, l))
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


# a line too many, of every kind: with no figure, with fractions alone, and in each form of a table that the published files do not use
EXTRA = [['```', x, '```'] for x in ('plain and salt-diet, exchanged', 'LRU 0/3 0/3', 'medians 8.88/1.67', '999,999')] + [
    ['~~~', 'plain', '~~~'], ['```', '~~~', 'plain', '~~~', '```'], ['```'], ['   ```', 'plain', '   ```'], ['> ```', '> plain', '> ```'], ['````', '```', '````'], ['| plain |'], ['  | plain |'], ['> | plain |'], ['    plain'], ['\tplain'],
    ['plain | salt-diet', '--- | ---', 'a | b'], ['plain | salt-diet |', '--- | --- |', 'a | b |'], ['plain | salt-diet', '---\t| ---', 'a | b'], ['- ```', '  plain 999,999', '  ```', '', '```'], ['> ```', '```', 'plain 999,999', '```', '```'],
    ['<table><tr><td>plain</td></tr></table>'], ['<table><caption>plain</caption></table>']]


def own_test(tmp):
    """what no published file has: lines in another order, a line that two calls want, a phrase that is a part of something longer, a key that comes twice"""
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
        missed, n, named, said, moved = [], 0, 0, 0, 0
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
        inside = next((k for k, _, l, _ in first.lines if l and FENCE.match(unquoted(text[k - 2])[0])), None)      # the first line of a code block; a file may have none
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
        for x in EXTRA:
            if not red(text + ['', '## one more', ''] + x):
                missed.append('one more: %s' % x)
    print('self-test: %d derived figures and %d numbers of %d sentences changed one at a time; each of the %d lines of the blocks changed, taken out and doubled (%d of them words or quoted); %d times a line put into another block; %d lines too many; NOT seen: %s' % (n, said, len(first.said), sum(bool(x[2]) for x in first.lines), named, moved, len(EXTRA) + 2, missed or 'none'))
    sys.exit(1 if missed or not n else 0)

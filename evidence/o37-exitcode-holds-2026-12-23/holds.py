#!/usr/bin/env python3
"""The limit of census ADDENDUM 55 (in the Claude lane most successful shell commands reached the subject as `Exit code 1`): does every RESULT file that rests on an affected cell say so, with the right count, and no other file?
A cell is affected if census-exitcode.tsv (evidence/o37-claude-exitcode-2026-12-15/) has a transcript of it with D_and_exit1 above 0. populations.tsv says, for every RESULT file, whose cells it rests on:
  own       the cells that a pattern finds in a tracked table (more than one row: all of them together)
  root      a block of the Claude lane: the census projects cells-clb-BLOCK-
  names     its text names every cell it rests on (read by hand when the row was written)
  mention   a file of the other lane that only mentions such a cell: it owes nothing
  agy, none no cell of the Claude lane, or no cell at all: it may name no affected cell
  other     its runs are of another set-up, and the census of transcripts did not look at them: whether they were affected is not known here. It may name no affected cell
The count of a file is its own cells, its root's and those named ABOVE the addendum, for the addendum speaks of what stands above it.
usage, from any folder: holds.py [RESULT.md ...]   all files both ways, the census note too; with names, these files alone
  holds.py --text RESULT.md   what this file owes, as it has to stand in it;  --text CENSUS: the note of the census;  --table: holds.tsv;  --selftest
Not seen: whether a row of kind names, mention, agy or none is true beyond the names in the text, and whether an outcome moved."""
import collections, csv, io, os, re, sys, textwrap
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); HERE = 'evidence/o37-exitcode-holds-2026-12-23/'
OLD, GATE = 'evidence/o37-claude-exitcode-2026-12-15/', 'evidence/o37-claude-gate-mkdtemp-2026-11-15/'; CENSUS, LIST = 'harness/systems-v3/CENSUS-full-matrix-2026-09-14.md', 'harness/RESULT-CHECKERS.tsv'
HEAD = 'ADDENDUM — O37, 2026-12-15: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`'; NEW = HEAD.replace('12-15', '12-23')
ERR = '## ⚠️ ERRATUM (2026-12-23, bench) to the O37 ADDENDUM of 2026-12-15 above: its count of affected cells is too low. APPENDED; everything above is unchanged.'
HAS_GATE = 'THE SALT-DIET GATE\'S SELFTEST COULD NOT MAKE ITS TEMP DIR'; WORD = 'zero one two three four five six seven eight nine ten eleven twelve'.split()
count = lambda n: WORD[n] if n < len(WORD) else str(n); names = lambda t: set(re.findall(r'[A-Za-z0-9]+', t)); ticks = lambda s: ', '.join('`%s`' % x for x in sorted(s)); short = lambda f: os.path.basename(f)[7:-3]


class Tree:
    """the tracked files, with some of them replaced; the RESULT files are those of RESULT-CHECKERS.tsv, which check_result_files.py holds complete"""
    def __init__(self, over=()):
        self.over = dict(over); self.files = sorted({l.split('\t')[0] for l in self.text(LIST).splitlines() if l[0] != '#'} - {'result'})
        rows = self.rows(OLD + 'census-exitcode.tsv'); self.proj = collections.defaultdict(set); self.known, self.hit = set(), set()
        for r in rows:
            m = re.search(r'-([A-Za-z0-9]+)-repo$', r['project'])
            if m:
                self.known.add(m[1]); self.proj[r['project']].add(m[1])
                if int(r['D_and_exit1']) > 0: self.hit.add(m[1])
        self.gate = {r['cell'] for r in self.rows(GATE + 'claude-join.tsv') if r['state'] == 'GATE-HIT'}; self.printed = {f: int(n) for f, n in (l.split('\t') for l in self.text(OLD + 'result-files-map.tsv').splitlines())}
        assert len(self.hit) > 700 and self.gate and self.printed, 'a table of the census is empty'
        self.pop = collections.defaultdict(list)
        for l in self.text(HERE + 'populations.tsv').splitlines():
            if l and l[0] != '#': f, kind, *src = l.split('\t'); assert kind in ('own', 'root', 'names', 'mention', 'agy', 'none', 'other') and len(src) == 2 * (kind == 'own'), l; self.pop[f].append((kind, src))

    def text(self, p):
        if p in self.over: return self.over[p]
        with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()

    def rows(self, p): return list(csv.DictReader(io.StringIO(self.text(p)), delimiter='\t'))

    def own(self, f):
        out = set()
        for kind, src in self.pop[f]:
            if kind == 'own': got = set(re.findall(src[1], self.text(src[0]), re.M)); assert got, '%s: its pattern finds no cell in %s' % (f, src[0]); out |= got
            if kind == 'root': b = re.search(r'RESULT-claude-block([A-Z]+)-\d', f)[1].lower(); got = {c for p, cs in self.proj.items() if p.startswith('cells-clb-%s-' % b) for c in cs}; assert got, '%s: no project of its root' % f; out |= got
        return out

    def facts(self, f):
        """its text above the addendum; own cells; of these in the census, affected; all affected with the named ones; those that show the gate's failure"""
        t = self.text(f); cut = [i for i in (t.find(h) for h in (HEAD, NEW)) if i >= 0]; above = t[:t.rfind('\n', 0, min(cut)) + 1] if cut else t
        own = self.own(f); every = own | names(above); return above, own, own & self.known, own & self.hit, every & self.hit, every & self.gate


def wrap(*sentences): return '\n'.join(textwrap.wrap(' '.join(s for s in sentences if s), 150, break_long_words=False, break_on_hyphens=False))


def owed(T, f):
    """the paragraph of 2026-12-23 that this file owes, or None"""
    above, own, seen, hit, every, gate = T.facts(f); src = ' and '.join('`%s`' % os.path.basename(s[0]) for s in dict.fromkeys(tuple(s) for k, s in T.pop[f] if k == 'own')); kinds = {k for k, _ in T.pop[f]}
    if not kinds or kinds & {'agy', 'none', 'other', 'mention'} or f in T.printed and T.printed[f] == len(every): return None
    assert src and seen == hit, '%s: a cell of its own is in the census and not affected, or it has no table: this text does not say that' % f
    left = len(own) - len(seen); more = len(every) - len(hit)
    base = 'The figures of this file rest on %d cells of the Claude lane (%s). The census has transcripts of %s, and all of these are affected.' % (len(own), src, 'all %d' % len(own) if not left else 'only %d' % len(seen))
    rest = [left and 'For the other %d it is not known.' % left, more and 'The text above names %d more affected cell%s, so the count is %d.' % (more, 's' * (more != 1), len(every)),
            gate and HAS_GATE not in above and 'Of all these, %s also show%s the salt-diet gate failing at its own selftest (the O37 addendum of 2026-11-15; `%s`).' % (ticks(gate), 's' * (len(gate) == 1), GATE)]
    if f in T.printed:
        return ERR + '\n' + wrap('*bench.* The count is %d, not %d. %d is how many affected cells this file NAMES.' % (len(every), T.printed[f], T.printed[f]), base, *rest, 'No other figure moves. Source: `%s` and census ADDENDUM 62.' % HERE)
    return '## ⚖️ ' + NEW + '. APPENDED; everything above is unchanged.\n' + wrap("*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit status. A real failure still shows its own exit code. It holds in every arm.",
        base, *rest, 'Whether any outcome or cost above moved, and its sign, is NOT measured. The addendum of 2026-12-15 went to the files that NAME such a cell, and so not to this one. Source: `%s` and census ADDENDA 55 and 62.' % HERE)


def note(T):
    """ADDENDUM 62 of the census"""
    O = {f: owed(T, f) for f in T.files}; new = [f for f in O if O[f] and f not in T.printed]; low = [f for f in O if O[f] and f in T.printed]; gate = [f for f in O if O[f] and 'at its own selftest' in ' '.join(O[f].split())]
    n = lambda f: len(T.facts(f)[4]); tick = lambda fs, w: ' · '.join('`%s` %s' % (short(f), w(f)) for f in fs).replace(' ·', ' ·')
    return ('# ⚖️ ADDENDUM 62 — 2026-12-23, bench: THE LIMIT OF ADDENDUM 55 DID NOT STAND IN EVERY RESULT FILE THAT RESTS ON AN AFFECTED CELL, AND IN SOME ITS COUNT WAS TOO LOW. NO COUNT OF THIS CENSUS MOVES.\n' +
        wrap('ADDENDUM 55, §BC2, says that each RESULT file that names or holds an affected cell carries the limit. That was not so. `result-files-map.tsv` was made from the cells that a file NAMES (for a block of the Claude lane, also from the cells of its root). A file whose figures rest on cells that it does not name was left out, or its count was too low.') + '\n\n' +
        wrap('**%s files had no addendum, and each has one now** (affected cells): %s.' % (count(len(new)).capitalize(), tick(new, n))) + '\n\n' + wrap('**In %s files the count was too low, and each has an erratum** (printed, and what it is): %s.' % (count(len(low)), tick(low, lambda f: '%d, %d' % (T.printed[f], n(f))))) + '\n\n' +
        wrap('**The gate addendum of 2026-11-15 was placed by the same rule.** %s of these files rest on a cell that shows that failure and did not say so (%s); their new paragraphs name the cells.' % (count(len(gate)).capitalize(), ', '.join('`%s`' % short(f) for f in gate))) + '\n\n' +
        wrap('**Not known:** the %s results of other set-ups that stand at the root of this repository (stage 0, the scouts, O90) rest on runs that the census of transcripts did not look at.' % count(sum(k == 'other' for ks in T.pop.values() for k, _ in ks))) + '\n\n' +
        wrap('The limit itself, every figure of the results and every other line of this census stand. `%sholds.py` derives the counts from `populations.tsv`, which says for every RESULT file whose cells it rests on, and refuses a file that is not there, a count that is not so, and the addendum in a file that owes none.' % HERE))


def check(T, only=None):
    """every reason why a file does not say what it has to"""
    bad = [] if only else ['%s: no row in populations.tsv' % f for f in T.files if f not in T.pop] + ['%s: a row in populations.tsv, and no such file' % f for f in T.pop if f not in T.files]
    for f in only or T.files:
        if f not in T.pop: only and bad.append('%s: no row in populations.tsv' % f); continue
        t = T.text(f); above, own, seen, hit, every, gate = T.facts(f); kinds = {k for k, _ in T.pop[f]}; lines = ' '.join(t.split()); say = lambda w: bad.append('%s: %s' % (f, w)); old = f in T.printed and 'mention' not in kinds
        if kinds & {'agy', 'none', 'other'} and names(t) & T.hit: say('named as a file with no cell that the census saw, and it names %s' % sorted(names(t) & T.hit)[:3])
        if t.count(HEAD) != old: say('the addendum of 2026-12-15 is there %d times, and not %d' % (t.count(HEAD), old))
        elif old and lines.count('this file names or holds %d affected cells' % T.printed[f]) != 1: say('its addendum does not say %d, the number of the map, once' % T.printed[f])
        want = owed(T, f); has = t.count(NEW) + t.count(ERR)
        if want is None and has: say('a paragraph of 2026-12-23, and it owes none')
        if want and (has != 1 or ('\n' + want + '\n') not in t): say('it owes the paragraph that --text prints, once and to the letter')
        m = re.search(r'names or holds that show it: ([^.]*)\.', lines) if HAS_GATE in t else None
        if m and names(m[1]) != gate: say('its gate addendum names %s, and it rests on %s' % (sorted(names(m[1])), sorted(gate)))
        if gate and not HAS_GATE in t and not want and 'mention' not in kinds: say('it rests on %s and says nothing of the gate' % sorted(gate))
    if not only and T.text(CENSUS).count('\n' + note(T) + '\n') != 1: bad.append('the census does not have the note that --text CENSUS prints')
    return bad


def table(T):
    out = ['file\tkinds\town\town_in_census\town_affected\taffected\tprinted_2026-12-15\tgate_cells']
    for f in T.files:
        _, own, seen, hit, every, gate = T.facts(f); out.append('\t'.join(map(str, (f, '+'.join(dict.fromkeys(k for k, _ in T.pop[f])), len(own), len(seen), len(hit), len(every), T.printed.get(f, '-'), ' '.join(sorted(gate)) or '-'))))
    return '\n'.join(out) + '\n'


def selftest():
    T = Tree(); bad = check(T); print('\n'.join(bad)); assert not bad, 'the control: the tree as it stands has to be clean'
    assert T.text(HERE + 'holds.tsv') == table(T), 'holds.tsv is not what --table prints'
    V = 'harness/systems-v3/RESULT-'; mat, lru, agy, blk, hg = V + 'matrix-opus-1-2026-09-08.md', V + 'HC1-lru-2026-09-16.md', V + 'gemini-level6-2026-09-17.md', V + 'claude-blockSB-2026-09-19.md', V + 'HG-AB-2026-09-26.md'; P = HERE + 'populations.tsv'
    def sub(f, a, b, n=1): t = T.text(f); assert t.count(a) >= 1, (f, a); return {f: t.replace(a, b, n)}
    whole = lambda f, h: next(p for p in re.split(r'\n(?=#+ )', T.text(f)) if h in p.split('\n')[0]); row = lambda f: next(l for l in T.text(P).splitlines() if l.startswith(f + '\t')) + '\n'
    faults = [('the count of the first addendum', sub(blk, 'names or holds 30 affected', 'names or holds 29 affected'), 'number of the map'), ('the first addendum gone', sub(blk, whole(blk, HEAD), ''), '0 times'), ('it stands twice', {blk: T.text(blk) + '\n' + whole(blk, HEAD) + '\n'}, '2 times'),
        ('it stands in a file of the other lane', {agy: T.text(agy) + '\n' + whole(blk, HEAD) + '\n'}, '1 times'), ('the new one in a file that owes none', {agy: T.text(agy) + '\n' + owed(T, lru) + '\n'}, 'it owes none'),
        ('the count of the erratum', sub(mat, 'The count is 36, not 5', 'The count is 35, not 5'), 'to the letter'), ('the erratum gone', sub(mat, owed(T, mat), ''), 'to the letter'), ('the erratum twice', {mat: T.text(mat) + '\n' + owed(T, mat) + '\n'}, 'to the letter'),
        ('the new addendum gone', sub(lru, owed(T, lru), ''), 'to the letter'), ('a gate cell left out', sub(hg, '`clbbzs01`, ', ''), 'to the letter'), ('a gate cell in the gate addendum exchanged', sub(mat, 'that show it: d6b53ee4', 'that show it: 2d0c65b3'), 'gate addendum'),
        ('a RESULT file with no row', {LIST: T.text(LIST) + V + 'new-2026-12-24.md\tNONE\n', V + 'new-2026-12-24.md': 'x\n'}, 'no row in'), ('a row with no file', {LIST: ''.join(l for l in T.text(LIST).splitlines(True) if not l.startswith(agy + '\t'))}, 'no such file'), ('a file of the other lane names an affected cell', {agy: T.text(agy) + '\nas `2d0c65b3` was\n'}, 'it names'),
        ('a cell left out of a population', {P: T.text(P).replace(row(lru), row(lru).replace('hc1l[a-z]', 'hc1l[ps]'))}, 'to the letter'), ('a pattern that finds nothing', {P: T.text(P).replace(row(lru), row(lru).replace('hc1l', 'hc9l'))}, 'finds no cell'),
        ('a file of the root names an affected cell', {'RESULT-DY-deepswe-scout-2026-09-02.md': 'as `2d0c65b3` was\n'}, 'it names'), ('a Claude file called agy', {P: T.text(P).replace(row(lru), lru + '\tagy\n')}, 'it names'), ('the note of the census', sub(CENSUS, 'Seven files had no addendum', 'Six files had no addendum'), 'the census'), ('the census of transcripts is empty', {OLD + 'census-exitcode.tsv': T.text(OLD + 'census-exitcode.tsv').split('\n')[0] + '\n'}, 'is empty')]
    for name, over, why in faults:
        assert any(not os.path.exists(os.path.join(ROOT, k)) or T.text(k) != v for k, v in over.items()), 'the fault changes nothing: ' + name
        try: got = check(Tree(over))
        except AssertionError as e: got = [str(e)]
        assert any(why in g for g in got), (name, got[:3])
    print('selftest: the tree is clean, %d files; %d faults, each refused for its own reason' % (len(T.files), len(faults)))


if __name__ == '__main__':
    a = sys.argv[1:]; T = None if a == ['--selftest'] else Tree()
    if a == ['--selftest']: selftest()
    elif a == ['--table']: sys.stdout.write(table(T))
    elif len(a) == 2 and a[0] == '--text': print(note(T) if a[1] == 'CENSUS' else owed(T, os.path.relpath(os.path.abspath(a[1]), ROOT)) or 'it owes nothing')
    elif any(x.startswith('-') for x in a): sys.exit(__doc__)
    else:
        bad = check(T, [os.path.relpath(os.path.abspath(x), ROOT) for x in a] or None); print('\n'.join(bad) or 'holds.py: %s: clean' % ('%d files and the census' % len(T.files) if not a else ' '.join(a))); sys.exit(bool(bad))

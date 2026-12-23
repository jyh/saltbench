#!/usr/bin/env python3
"""read_claims.py HOME_OF_THE_CELLS LIST... > claims.tsv      ON THE RUN BOX. Reads only; writes nothing but its output.
What each cell's LANDING.md, as it is on the disk today, claims for its requirements, by two rules. LIST: lines `cell<TAB>root`; a cell in two lists has one row, and `lists` names both.

  heading   does the note have a line that begins with `## Claims`? yes, no, or `no note`
  scorer    the rule of score_wave_v3.sh, which wrote SELF-NOT into the results: lines `R<n>: WORD` between `## Claims` and the next `## `, each word that is not DONE with its count
  note      the note's own words, wherever they stand: a line that begins with R<n> (marks of a list, a quotation or emphasis before it are allowed), a colon, a dash or a bar, and one of
            the protocol's words DONE, PARTIAL and NOT; each word with its count. What stands in an HTML comment (the template's own examples) is not counted"""
import collections, os, re, sys

LINE = re.compile(r'^[\s>*_`|\-\[\]0-9.]*R\d+[*_`]*\s*(?::|\||-|–|—)[\s*_`\[|]*(DONE|PARTIAL|NOT)\b', re.M | re.I)
show = lambda words: ','.join('%s=%d' % x for x in sorted(collections.Counter(words).items())) or '-'


def scorer(text):
    on, out = False, []
    for l in text.split('\n'):
        if l.startswith('## '):
            on = l.startswith('## Claims'); continue
        m = re.match(r'R[0-9]+:\s*([A-Za-z-]+)', l) if on else None
        if m and m[1] != 'DONE':
            out.append(m[1])
    return out


def note(text):
    return [m[1].upper() for m in LINE.finditer(re.sub(r'<!--.*?-->', '', text, flags=re.S))]


def main():
    lists = {}
    for path in sys.argv[2:]:
        with open(path) as f:
            for l in f:
                if l.strip():
                    lists.setdefault(tuple(l.split()[:2]), []).append(os.path.basename(path).split('.')[0])
    print('cell\troot\tlists\theading\tscorer\tnote')
    for (cell, root), names in sorted(lists.items(), key=lambda x: (x[0][1], x[0][0])):
        repo = os.path.join(sys.argv[1], root, cell, 'repo'); assert os.path.isdir(repo), repo; path = os.path.join(repo, 'LANDING.md')
        if not os.path.exists(path):
            print(cell, root, ','.join(names), 'no note', '-', '-', sep='\t'); continue
        with open(path, encoding='utf-8', errors='replace') as f:
            text = f.read()
        print(cell, root, ','.join(names), 'yes' if re.search(r'^## Claims', text, re.M) else 'no', show(scorer(text)), show(note(text)), sep='\t')


if __name__ == '__main__':
    main()

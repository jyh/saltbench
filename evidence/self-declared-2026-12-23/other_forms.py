#!/usr/bin/env python3
"""other_forms.py HOME_OF_THE_CELLS claims.tsv      ON THE RUN BOX. Reads only.
What read_claims.py does not take: each line of a note that begins with R<n> and is no claim by its rule, with the text up to the next such line or an empty one, printed where it holds one of twelve
words, in capitals, for something not done. For a reader's eye: a claim in a form that the rule does not know would stand here."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from read_claims import LINE
START = re.compile(r'^[\s>*_`|\-\[\]0-9.]*R\d+\b.*$', re.M)
WORD = re.compile(r'\b(NOT|PARTIAL|PARTLY|INCOMPLETE|UNPROVEN|UNMET|DEFERRED|BLOCKED|OPEN|TODO|FAILED|MISSING)\b')
lines = shown = 0
with open(sys.argv[2]) as f:
    rows = [l.rstrip('\n').split('\t') for l in f][1:]
for cell, root, *_ in rows:
    path = os.path.join(sys.argv[1], root, cell, 'repo/LANDING.md')
    if not os.path.exists(path):
        continue
    with open(path, encoding='utf-8', errors='replace') as f:
        text = re.sub(r'<!--.*?-->', '', f.read(), flags=re.S)
    took = [m.start() for m in LINE.finditer(text)]
    for m in START.finditer(text):
        if any(m.start() <= s <= m.end() for s in took):
            continue
        after = START.search(text, m.end()); gap = text.find('\n\n', m.end())
        chunk = text[m.start():min(after.start() if after else len(text), gap if gap >= 0 else len(text))]; lines += 1
        if WORD.search(chunk):
            shown += 1; print(cell, ' '.join(chunk.split())[:300], sep='\t')
print('%d lines that the rule does not take, %d with one of the words' % (lines, shown), file=sys.stderr)

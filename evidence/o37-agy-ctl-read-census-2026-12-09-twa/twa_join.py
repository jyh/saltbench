#!/usr/bin/env python3
"""twa_join.py <saltbench repo> <ref> (bench r308, STATUS-bench row 229): the ctl_census.py --join input for block TWA's
cells of record, DERIVED from tracked files at <ref>, never typed.
  rows:   evidence/blockTWA-result-2026-11-28/cells.tsv (id, model, arm, root, of_record; requested_model as the model column)
  count:  harness/systems-v3/CENSUS-full-matrix-2026-09-14.md, the line 'block TWA: ... cells of record <N>'
Every TWA cell is FRESH (one standing root per cell), so each is read in its own root, NCN's form (neon_ctl.py).
REFUSES (rc 2) unless: the census line occurs exactly once; rows == N; ids distinct; roots distinct; every root reads cells-twa-*;
every row's of_record reads PASS or FAIL (r309, systems' row-506 NOTE 1: a VOID, UNREAD or UNSCORED row, an empty one or '-'
refuses; r308 refused only the last two). Writes ctl_census_join_input.tsv beside itself."""
import os, re, subprocess, sys

repo, ref = sys.argv[1], sys.argv[2]
def show(p):
    return subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (ref, p)], capture_output=True, text=True, check=True).stdout
def refuse(m):
    print('REFUSE: ' + m); sys.exit(2)

cen = [l for l in show('harness/systems-v3/CENSUS-full-matrix-2026-09-14.md').split('\n')
       if re.match(r'^block TWA: .*cells of record [0-9]+\s*$', l)]
if len(cen) != 1:
    refuse('the census line "block TWA: ... cells of record N" occurs %d times, not once' % len(cen))
N = int(re.search(r'cells of record ([0-9]+)\s*$', cen[0]).group(1))

lines = [l for l in show('evidence/blockTWA-result-2026-11-28/cells.tsv').split('\n') if l and not l.startswith('#')]
hdr = lines[0].split('\t')
need = ('id', 'model', 'arm', 'root', 'requested_model', 'of_record')
for k in need:
    if k not in hdr:
        refuse('cells.tsv has no column %s' % k)
rows = []
for l in lines[1:]:
    f = l.split('\t')
    if len(f) != len(hdr):
        refuse('cells.tsv row has %d fields, not %d: %r' % (len(f), len(hdr), l[:80]))
    rows.append(dict(zip(hdr, f)))
if len(rows) != N:
    refuse('cells.tsv reads %d rows; the census says cells of record %d' % (len(rows), N))
if len({r['id'] for r in rows}) != N or len({r['root'] for r in rows}) != N:
    refuse('ids %d distinct, roots %d distinct, of %d' % (len({r['id'] for r in rows}), len({r['root'] for r in rows}), N))
for r in rows:
    if not r['root'].startswith('cells-twa-'):
        refuse('root %s is not cells-twa-*' % r['root'])
    if r['of_record'] not in ('PASS', 'FAIL'):
        refuse('%s has of_record %r, not PASS or FAIL' % (r['id'], r['of_record']))
out = ['#block\tid\tmodel\tarm\thow\tfamilies   (bench r308: TWA, derived by twa_join.py from %s; every cell fresh)' % ref]
for r in rows:
    out.append('\t'.join(['TWA-' + r['model'], r['id'], r['requested_model'], r['arm'], 'fresh', r['root']]))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ctl_census_join_input.tsv'), 'w').write('\n'.join(out) + '\n')
print('JOIN rows=%d (census line: %s)' % (len(rows), cen[0].strip()))
print('ARMS ' + ' '.join('%s=%d' % (a, sum(1 for r in rows if r['arm'] == a)) for a in sorted({r['arm'] for r in rows})))
print('MODELS ' + ' '.join('%s=%d' % (m, sum(1 for r in rows if r['model'] == m)) for m in sorted({r['model'] for r in rows})))

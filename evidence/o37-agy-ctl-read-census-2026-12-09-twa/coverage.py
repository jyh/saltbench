#!/usr/bin/env python3
"""coverage.py [--check README] (bench r308): where each agy block's fence census of record is, and what it reads, printed from the
tracked census outputs (never typed). Reads, at saltbench origin/main or the working tree beside this file:
  the 705 of 2026-11-25   evidence/o37-agy-ctl-read-census-2026-11-25/census.tsv          (MATRIX NA ZF WA WA-pro TA)
  NCA, WCA                evidence/blockNCA-WCA-result-2026-11-24/ctl_census_join.tsv     (block NCA-* / WCA-*)
  NCN (O109)              evidence/blockO109-neon-2026-11-30/result/ctl/ctl_census_join.tsv
  TWA                     ctl_census_join.tsv beside this file
Each row's state column (6th) is split on '+', so a cell counted CTL-NAMED+OTHER-RECORD is counted in both columns, the 11-25 form.
--check README: rc 1 unless every printed line occurs in README verbatim."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SB = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = [('evidence/o37-agy-ctl-read-census-2026-11-25/census.tsv', 'origin/main'),
       ('evidence/blockNCA-WCA-result-2026-11-24/ctl_census_join.tsv', 'origin/main'),
       ('evidence/blockO109-neon-2026-11-30/result/ctl/ctl_census_join.tsv', 'origin/main'),
       (os.path.relpath(os.path.join(HERE, 'ctl_census_join.tsv'), SB), None)]
STATES = ['CTL-NAMED', 'OTHER-RECORD', 'HOME-ENV', 'TILDE', 'NONE-NAMED', 'UNMEASURED']
out = ['  block   cells  CTL-NAMED  OTHER-RECORD  HOME-ENV  TILDE  NONE-NAMED  UNMEASURED  source']
tot = dict((s, 0) for s in STATES); totc = 0
for path, ref in SRC:
    txt = (subprocess.run(['git', '-C', SB, 'show', '%s:%s' % (ref, path)], capture_output=True, text=True, check=True).stdout if ref
           else open(os.path.join(SB, path)).read())
    rows = [l.split('\t') for l in txt.split('\n') if l and not l.startswith('#')]
    blocks = []
    for r in rows:
        b = r[0].split('-')[0] if r[0].split('-')[0] in ('NCA', 'WCA', 'TWA') else r[0]
        if b not in blocks:
            blocks.append(b)
    for b in blocks:
        br = [r for r in rows if (r[0].split('-')[0] if r[0].split('-')[0] in ('NCA', 'WCA', 'TWA') else r[0]) == b]
        c = dict((s, sum(1 for r in br if s in r[5].split('+'))) for s in STATES)
        bad = [r[5] for r in br if any(x not in STATES for x in r[5].split('+'))]
        if bad:
            sys.exit('REFUSE: %s %s carries an unknown state %r' % (path, b, bad[0]))
        out.append('  %-6s %6d %10d %13d %9d %6d %11d %11d  %s' % (b, len(br), c['CTL-NAMED'], c['OTHER-RECORD'], c['HOME-ENV'],
                   c['TILDE'], c['NONE-NAMED'], c['UNMEASURED'], os.path.dirname(path) or '.'))
        totc += len(br)
        for s in STATES:
            tot[s] += c[s]
out.append('  all    %6d %10d %13d %9d %6d %11d %11d' % (totc, tot['CTL-NAMED'], tot['OTHER-RECORD'], tot['HOME-ENV'], tot['TILDE'],
           tot['NONE-NAMED'], tot['UNMEASURED']))
if sys.argv[1:2] == ['--check']:
    readme = open(sys.argv[2]).read()
    miss = [l for l in out if l not in readme]
    for l in miss:
        print('MISSING ' + l)
    print('CHECK %s: %d of %d lines present' % ('OK' if not miss else 'FAIL', len(out) - len(miss), len(out)))
    sys.exit(1 if miss else 0)
print('\n'.join(out))

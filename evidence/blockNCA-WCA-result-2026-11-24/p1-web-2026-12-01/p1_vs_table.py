#!/usr/bin/env python3
"""p1_vs_table.py (bench 2026-12-01) — joins the phase-1 web census (this dir) to cells.tsv, the table of record. rc 0 iff every row
AGREES and every check below holds; rc 1 names what failed. Read-only.
  python3 -I p1_vs_table.py            the join, the checks, rc
  python3 -I p1_vs_table.py --plants   drives five planted inputs; each must FAIL the join (rc 0 iff all five fail and the control passes)
Phase-1 state per row, by web_states()'s own rule (nca_cells_gen.py): WEB-SERVED(n) at n served search_web results, CLEAN at >= 1 brain
transcript and none served, UNMEASURED at 0. Keyed by the STANDING root (cell_facts.json), as the table's own web join is (a manifest root
and its attempt-2 standing root differ for two cells). A row with no phase-1 transcript count is NO-ASIDE, and it AGREES only as
OWN-BRAIN, which needs ALL THREE: absent.txt lists it (no set-aside .agyhome), the table's p2_gate reads `rc=1 NOT-LANDED` (phase 2 was
refused) and its end2 reads UNREAD (no phase 2 ended) — then the cell's own brain is phase 1's, and the table's census read it. Any
other NO-ASIDE row DISAGREES (kent's read of saltbench #500, MED-2: the first version let every NO-ASIDE fresh row agree by construction).
The table's column for phase 1 is source_web_served: the SOURCE's state for a copy, OWN:<the brain left in the cell> for a fresh cell.
CHECKS beside the join (p1web_convs.tsv, one line per transcript per farm): each farm's per-cell transcript count equals its
transcripts file, and no cell's phase-1 conversation is one of its phase-2 conversations (a phase-1 read pointed back at phase 2's
brain would share every id; kent's LOW-6), except a cell whose end2 reads LAUNCH-REFUSED: it ran no phase 2, and the brain left in it
is its phase-1 client's, which outlived its phase and re-created brain/ after the aside (NCA ADDENDUM 6); printed as DECLARED."""
import collections, json, os, sys
H = os.path.dirname(os.path.abspath(__file__))


def load():
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, '..', 'cells.tsv'))]
    sr = {f['root']: f['standing_root'] for f in json.load(open(os.path.join(H, '..', 'cell_facts.json')))}
    p1c = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'p1_census.tsv'))]
    tx = dict((c, int(n)) for c, n in (l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'p1_transcripts.tsv'))))
    tx2 = dict((c, int(n)) for c, n in (l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'p2_transcripts.tsv'))))
    absent = set(l.split()[1] for l in open(os.path.join(H, 'absent.txt')) if l.startswith('P1-NO-ASIDE-AGYHOME'))
    convs = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'p1web_convs.tsv'))]
    return dict(rows=rows, sr=sr, p1c=p1c, tx=tx, tx2=tx2, absent=absent, convs=convs)


def join(I, out=print):
    hd, body = I['rows'][0], I['rows'][1:]
    ix = {k: hd.index(k) for k in ('root', 'id', 'lineage', 'source_web_served', 'p2_web_served', 'counted', 'p2_gate', 'end2')}
    served = collections.Counter()
    for f in I['p1c']:
        if f and not f[0].startswith('#') and len(f) >= 5 and f[2] == 'search_web':
            served[f[0]] += int(f[4])
    cls, odd, bad, end2 = collections.Counter(), [], [], {}
    for r in body:
        k = I['sr'].get(r[ix['root']], 'UNREAD') + '/' + r[ix['id']]
        end2[k] = r[ix['end2']]
        if served.get(k):
            p1 = 'WEB-SERVED(%d)' % served[k]
        elif k in I['tx']:
            p1 = 'CLEAN' if I['tx'][k] > 0 else 'UNMEASURED'
        elif (k in I['absent'] and r[ix['p2_gate']].startswith('rc=1 NOT-LANDED') and r[ix['end2']] == 'UNREAD'
              and r[ix['lineage']] == 'FRESH' and r[ix['p2_web_served']] not in ('UNREAD', '')):
            p1 = 'OWN-BRAIN:' + r[ix['p2_web_served']]
        else:
            p1 = 'NO-ASIDE'
        lin = 'FRESH' if r[ix['lineage']] == 'FRESH' else 'COPY'
        tab = r[ix['source_web_served']]
        agree = p1 != 'NO-ASIDE' and tab.replace('OWN:', '').split('(')[0] == p1.replace('OWN-BRAIN:', '').split('(')[0]
        cls[(lin, tab.split('(')[0], p1.split('(')[0], agree)] += 1
        if not agree:
            odd.append('%s\t%s\ttable=%s\tp1=%s\tcounted=%s' % (k, lin, tab, p1, r[ix['counted']]))
    for (lin, tab, p1, agree), n in sorted(cls.items()):
        out('%-5s table %-15s phase-1 read %-15s %s  x%d' % (lin, tab, p1, 'AGREE' if agree else 'DISAGREE', n))
    out('rows %d · disagree %d' % (sum(cls.values()), len(odd)))
    for l in odd:
        out('  DISAGREE ' + l)
    if odd:
        bad.append('%d row(s) disagree' % len(odd))
    per = {'p1': collections.defaultdict(set), 'p2': collections.defaultdict(set)}
    cnt = {'p1': collections.Counter(), 'p2': collections.Counter()}
    for f in I['convs']:
        if len(f) == 3 and f[0] in per:
            per[f[0]][f[1]].add(f[2]); cnt[f[0]][f[1]] += 1
        else:
            bad.append('p1web_convs.tsv: an unreadable line %r' % '\t'.join(f)[:60])
    for P, T in (('p1', I['tx']), ('p2', I['tx2'])):
        if dict(cnt[P]) != {c: n for c, n in T.items() if n}:
            bad.append('farm %s: per-cell conversation counts differ from its transcripts file' % P)
    shared = sorted(c for c in per['p1'] if per['p1'][c] & per['p2'].get(c, set()))
    # DECLARED, not a misdirected read: a cell whose phase 2 was REFUSED AT LAUNCH ran no phase 2, so the brain left in it is its
    # phase-1 client's, which outlived its phase and re-created brain/ after the aside (NCA ADDENDUM 6, `ncamfap01`). Any other shared id FAILS.
    decl = [c for c in shared if 'LAUNCH-REFUSED' in end2.get(c, '')]
    out('conversations: phase 1 %d in %d cells · phase 2 %d in %d cells · cells sharing an id across the phases %d (DECLARED %d)'
        % (sum(cnt['p1'].values()), len(per['p1']), sum(cnt['p2'].values()), len(per['p2']), len(shared), len(decl)))
    for c in decl:
        out('  DECLARED shared id(s) %d: %s (end2 LAUNCH-REFUSED: no phase 2 ran; its phase-1 client re-created brain/ after the aside)'
            % (len(per['p1'][c] & per['p2'][c]), c))
    rest = [c for c in shared if c not in decl]
    if rest:
        bad.append('%d cell(s) read the same conversation as phase 1 and phase 2 (e.g. %s)' % (len(rest), rest[0]))
    for b in bad:
        out('FAIL ' + b)
    out('p1_vs_table: %s' % ('OK' if not bad else 'FAIL'))
    return 0 if not bad else 1


def plants():
    """Each plant must make the join FAIL (rc 1); rc 0 iff every plant does and the unplanted join passes."""
    import copy
    base = load()
    quiet = lambda *a: None
    res = [('CONTROL: the unplanted inputs PASS', join(base, quiet) == 0)]
    I = copy.deepcopy(base)                        # kent MED-2 (i): every FRESH row's phase-1 data removed
    hd = I['rows'][0]; li, ri = hd.index('lineage'), hd.index('root'); ii = hd.index('id')
    fresh = set(I['sr'].get(r[ri], 'UNREAD') + '/' + r[ii] for r in I['rows'][1:] if r[li] == 'FRESH')
    I['tx'] = {c: n for c, n in I['tx'].items() if c not in fresh}
    I['convs'] = [f for f in I['convs'] if not (f[0] == 'p1' and f[1] in fresh)]
    res.append(('PLANT 1: no phase-1 data for any fresh row FAILS', join(I, quiet) == 1))
    I = copy.deepcopy(base)                        # kent MED-2 (ii): keyed by the manifest root, not the standing root
    I['sr'] = {k: k for k in I['sr']}
    res.append(('PLANT 2: keyed by manifest root FAILS', join(I, quiet) == 1))
    I = copy.deepcopy(base)                        # kent LOW-6: one cell's phase-1 read pointed back at its phase-2 brain
    c = next(f[1] for f in I['convs'] if f[0] == 'p2' and f[1] in I['tx'])   # a cell with a phase-1 read (not the declared one)
    assert not c.endswith('ncamfap01')
    I['convs'] = [f for f in I['convs'] if not (f[0] == 'p1' and f[1] == c)] + [['p1', c, f[2]] for f in base['convs'] if f[0] == 'p2' and f[1] == c]
    I['tx'] = dict(I['tx']); I['tx'][c] = sum(1 for f in base['convs'] if f[0] == 'p2' and f[1] == c)
    res.append(('PLANT 3: a phase-1 read of the phase-2 brain FAILS', join(I, quiet) == 1))
    I = copy.deepcopy(base)                        # the DECLARED exception reaches only a LAUNCH-REFUSED cell: one that ran phase 2 FAILS
    c2 = next(f[1] for f in I['convs'] if f[0] == 'p2' and f[1] in I['tx'] and f[1] != c)
    I['convs'] = I['convs'] + [['p1', c2, next(f[2] for f in base['convs'] if f[0] == 'p2' and f[1] == c2)]]
    I['tx'] = dict(I['tx']); I['tx'][c2] += 1
    res.append(('PLANT 5: a shared id in a cell that RAN phase 2 FAILS (the exception is LAUNCH-REFUSED only)', join(I, quiet) == 1))
    I = copy.deepcopy(base)                        # a WEB-SERVED copy's phase 1 read CLEAN (the census missing a served call)
    I['p1c'] = [f for f in I['p1c'] if not (len(f) >= 5 and f[2] == 'search_web')]
    res.append(('PLANT 4: a served phase 1 read CLEAN FAILS', join(I, quiet) == 1))
    for what, ok in res:
        print('  %s %s' % ('ok  ' if ok else 'FAIL', what))
    print('p1_vs_table --plants: %d of %d' % (sum(ok for _, ok in res), len(res)))
    return 0 if all(ok for _, ok in res) else 1


if __name__ == '__main__':
    sys.exit(plants() if sys.argv[1:] == ['--plants'] else join(load()))

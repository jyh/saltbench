#!/usr/bin/env python3
"""Block TWA (O37, agy lane x WHT/NTT x statement): copy the hand's record into TRACKED files. Nothing is computed here; every
value is a byte copy or a field read out of one of the hand's files, and the file it came from is named per row.

  python3 twa_collect.py SCORE_DIR MANIFEST_DIR RUNS_DIR      (writes beside this file; prints one line per file written)

SCORE_DIR     the hand's score directory (one tally.tsv, and per scored cell: facts-<id>.json, <id>.p1.score.txt, <id>.meter.json,
              <id>.census.txt, <id>.twa-harvest.out)
MANIFEST_DIR  the hand's chain manifests; the four registered ones (ADDENDUM 2's table) are copied byte for byte, and each copy's
              sha256/16 must equal the one ADDENDUM 2 prints, read from the amendment's own text (never typed here)
RUNS_DIR      the hand's run directory; every `twa-*-c<k>/ledger.tsv` (a supervisor's ledger, one per fired cell) gives the
              CONDITION-* line per cell: its end token and its a503 count

Written: manifests/<4>, tally.tsv, cell_facts.json, receipts.tsv, meters.tsv, census.tsv, harvest.tsv, ledger.tsv.
A scored cell (a tally row) that lacks any one of its per-cell files REFUSES (rc 3); so does a tally id outside the population, and a
tally that names one cell twice. The receipts themselves are not copied (their first lines name the scorer's private tool paths)."""
import csv, glob, hashlib, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AMEND = os.path.join(HERE, '..', '..', 'harness', 'systems-v3', 'AMENDMENT-O37-statement-wht-ntt-agy-2026-11-23.md')
MANIFESTS = (('T-TWA-F', 'TWA-flash-tripwire.tsv'), ('the Flash rest', 'TWA-flash-rest.tsv'),
             ('T-TWA-P', 'TWA-argon-tripwire.tsv'), ('the argon rest', 'TWA-argon-rest.tsv'))


def h16(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]


def die(msg):
    print('REFUSE: ' + msg)
    sys.exit(3)


def registered_hashes():
    """ADDENDUM 2's manifest table: `  <label>  <n> row(s>  sha256/16 <hex>  ...`, read from the amendment's text."""
    txt = open(AMEND).read()
    want = {}
    for label, _ in MANIFESTS:
        m = re.search(r'^\s+' + re.escape(label) + r'\s+\d+ rows?\s+sha256/16 ([0-9a-f]{16})', txt, re.M)
        if not m:
            die('ADDENDUM 2 prints no sha256/16 for manifest %r' % label)
        want[label] = m.group(1)
    return want


def population(mdir):
    pop = {}
    for label, f in MANIFESTS:
        for line in open(os.path.join(mdir, f)):
            if line.startswith('#') or not line.strip():
                continue
            root, prob, arm, reps, prefix = line.rstrip('\n').split('\t')[:5]
            for k in range(1, int(reps) + 1):
                pop[prefix + '%02d' % k] = root
    return pop


def field(rx, text, default='UNREAD'):
    m = re.search(rx, text, re.M)
    return m.group(1) if m else default


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sdir, mdir, rdir = sys.argv[1:]
    want = registered_hashes()
    os.makedirs(os.path.join(HERE, 'manifests'), exist_ok=True)
    for label, f in MANIFESTS:
        got = h16(os.path.join(mdir, f))
        if got != want[label]:
            die('%s sha256/16 %s, ADDENDUM 2 prints %s' % (f, got, want[label]))
        shutil.copyfile(os.path.join(mdir, f), os.path.join(HERE, 'manifests', f))
        print('manifests/%s sha256/16 %s = ADDENDUM 2 (%s)' % (f, got, label))
    pop = population(mdir)
    if len(pop) != 24:
        die('the four manifests name %d cells, 24 registered (§TWA1)' % len(pop))

    tally = os.path.join(sdir, 'tally.tsv')
    rows = list(csv.DictReader(open(tally), delimiter='\t'))
    ids = [r['cell'] for r in rows]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        die('the tally names a cell more than once: %s' % ' '.join(dup))
    out = sorted(set(ids) - set(pop))
    if out:
        die('tally ids outside the population: %s' % ' '.join(out))
    shutil.copyfile(tally, os.path.join(HERE, 'tally.tsv'))
    print('tally.tsv %d rows sha256/16 %s' % (len(rows), h16(tally)))

    need = ('facts-%s.json', '%s.p1.score.txt', '%s.meter.json', '%s.census.txt', '%s.twa-harvest.out')
    for i in ids:
        miss = [n % i for n in need if not os.path.isfile(os.path.join(sdir, n % i))]
        if miss:
            die('scored cell %s lacks %s' % (i, ' '.join(miss)))

    facts = []
    for i in sorted(ids):
        f = json.load(open(os.path.join(sdir, 'facts-%s.json' % i)))
        if len(f) != 1 or f[0].get('id') != i:
            die('facts-%s.json holds %d records, ids %s' % (i, len(f), [x.get('id') for x in f]))
        facts.append(f[0])
    with open(os.path.join(HERE, 'cell_facts.json'), 'w') as o:
        json.dump(facts, o, indent=1, sort_keys=True)
        o.write('\n')
    print('cell_facts.json %d records' % len(facts))

    def tsv(name, cols, recs):
        with open(os.path.join(HERE, name), 'w') as o:
            o.write('\t'.join(cols) + '\n')
            for r in recs:
                o.write('\t'.join(str(r[c]) for c in cols) + '\n')
        print('%s %d rows' % (name, len(recs)))

    rec, met, cen, hv = [], [], [], []
    for i in sorted(ids):
        p = os.path.join(sdir, '%s.p1.score.txt' % i)
        s = open(p).read()
        v = re.findall(r'^%s .*\b(PASS|FAIL|VOID|EXCLUDED)\b\s+TESTS (\d+/\d+)' % i, s, re.M)
        rec.append(dict(id=i, verdict=v[-1][0] if v else 'UNREAD', TESTS=v[-1][1] if v else 'UNREAD',
                        scorer_truncated_turns=field(r'^%s .*TRUNCATED (\d+) turn' % i, s, '0'),
                        interface=field(r'share interface ([0-9a-f]{16})', s),
                        tally_line=field(r'^\s+ENDED (\d+/\d+ .*)$', s), receipt_sha256_16=h16(p)))
        m = json.load(open(os.path.join(sdir, '%s.meter.json' % i)))
        met.append(dict(id=i, requested_model=m.get('requested_model', 'UNREAD'),
                        served_models=','.join(m.get('served_models') or []) or 'UNREAD', verdict=m.get('verdict', 'UNREAD'),
                        run_verdict=m.get('run_verdict', 'UNREAD'), T=m.get('T', 'UNREAD'),
                        hook_denials=m.get('hook_denials', 'UNREAD'), fence_denials=m.get('fence_denials', 'UNREAD'),
                        meter_sha256_16=h16(os.path.join(sdir, '%s.meter.json' % i))))
        c = open(os.path.join(sdir, '%s.census.txt' % i)).read()
        cen.append(dict(id=i, made=field(r'\tmade=(\d+)', c), succeeded=field(r'\tsucceeded=(\d+)', c),
                        refused=field(r'\trefused=(\d+)', c), sandbox_refused=field(r'\tsandbox_refused=(\d+)', c),
                        row=field(r'\trow=(\S+)', c), exit71=field(r'^exit 71: (\d+)', c),
                        bypass_sandbox=field(r'BypassSandbox=(\d+)', c), agent_mode=field(r"^settings agentMode: (\S+)", c)))
        h = open(os.path.join(sdir, '%s.twa-harvest.out' % i)).read()
        hv.append(dict(id=i, events_AGY_ERROR=field(r'^events=(\d+)$', h), served_line=field(r'^SERVED (model=\S+)', h),
                       used_all=field(r'^USED-ALL (\d+/\d+)$', h, '-'),
                       verus_last=field(r'^verus last: verification results:: (\d+ verified, \d+ errors)$', h, '-'),
                       defined_in_tests=field(r'^defined-in-tests (\d+/\d+:.*)$', h).strip()))
    tsv('receipts.tsv', ['id', 'verdict', 'TESTS', 'scorer_truncated_turns', 'interface', 'tally_line', 'receipt_sha256_16'], rec)
    tsv('meters.tsv', ['id', 'requested_model', 'served_models', 'verdict', 'run_verdict', 'T', 'hook_denials', 'fence_denials',
                       'meter_sha256_16'], met)
    tsv('census.tsv', ['id', 'made', 'succeeded', 'refused', 'sandbox_refused', 'row', 'exit71', 'bypass_sandbox', 'agent_mode'], cen)
    tsv('harvest.tsv', ['id', 'events_AGY_ERROR', 'served_line', 'used_all', 'verus_last', 'defined_in_tests'], hv)

    led = []
    byprefix = {i[:-2]: i for i in pop}
    for lp in sorted(glob.glob(os.path.join(rdir, 'twa-*-c[0-9]*', 'ledger.tsv'))):
        lab = os.path.basename(os.path.dirname(lp))
        for line in open(lp):
            f = line.rstrip('\n').split('\t')
            if len(f) >= 7 and f[5].startswith('CONDITION-') and f[4] in byprefix:
                i = byprefix[f[4]]
                tok = re.search(r'CELLS (\S+)', f[6])
                led.append(dict(id=i, label=lab, attempt=f[2], root=f[3], event=f[5],
                                cells=tok.group(1) if tok else 'UNREAD', a503=field(r'a503=(\d+)', f[6]), at=f[0]))
    tsv('ledger.tsv', ['id', 'label', 'attempt', 'root', 'event', 'cells', 'a503', 'at'], sorted(led, key=lambda r: (r['id'], r['at'])))


if __name__ == '__main__':
    main()

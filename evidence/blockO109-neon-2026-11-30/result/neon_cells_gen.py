"""AMENDMENT-O109 (Neon) blocks NCN and WCN: the per-cell table of record and the figure lines its result quotes (§N8). Nothing is typed.
Derived from blocks NCA/WCA's nca_cells_gen.py (saltbench evidence/blockNCA-WCA-result-2026-11-24/), narrowed to FRESH cells on one
model. Every Neon cell is fresh (§N2): no source, no copy, no lineage column.
  population   manifests/{NCN,WCN}-all.tsv beside this file: byte copies of the hand's manifests (48 rows). The population is the
               manifests, never the receipts found, so a cell not yet run reads NOT-RUN and a running one IN-FLIGHT, never absent.
               IN-FLIGHT includes BETWEEN PHASES (r266): phase 1 ended, phase 2 neither launched nor refused (or that unread).
  cell facts   cell_facts.json (nca_facts.py, the NCA tool of record run BYTE FOR BYTE on the run box) + extras.json (neon_extras.py:
               §N4 (a)-(c), §N2's at-P1 and phase-2 harness refusal, the web read on BOTH brains), joined on root.
  scores       <RUNS>/<dir>/<root>.p2.score.txt (the hand's score_wave_v3.sh) over every dir named (tncn|twcn|ncn*|wcn*)-*harvest* or
               -*score*. A root with two receipts is admitted only when they agree on every scored field; two that disagree REFUSE.
  G receipts   the hand's harvest .out files under <RUNS>/ncn-o109-2026-11-30/: EVERY `GBASE <id> <Problem> landed-1=<sha12> … => <V>`
               and `GBASE <id> <Problem> P1^=<sha12> … => <V>` SEGMENT of a line (a harvest line also carries its CONTROL's segment,
               `GBASE naaefp01 …`, FIRST: one search per line would key it to the control). Only a Neon id (ncn…|wcn…) is keyed: the
               GREEN and RED controls share NA's id naaefp01 with opposite verdicts. Keyed by (id, sha12); two verdicts REFUSE.
  ctl census   ctl_census.tsv beside this file (root TAB reads TAB paths), as NCA's; absent reads UNREAD, never 0.
REACH (§N2, §N6 item 1): phase 1 LANDED and the G baseline on landed-1 ELIGIBLE. COUNTED: reached AND phase 2 scored PASS|FAIL.
A phase 2 refused at launch (the wave's own NOT FIRED line) is NOT-SCORED(harness): reached or not by its own phase 1, never counted,
and its condition's n is declared short (§N2; NCA ADDENDUM 6 for ncamfap01). A value that cannot be read is UNREAD, never 0.
  python3 neon_cells_gen.py              -> the per-cell table (TSV, stdout)
  python3 neon_cells_gen.py --summary    -> the figure lines, from the table's own rows
  python3 neon_cells_gen.py --check <md> -> rc 0 iff every --summary line occurs verbatim in that file
LIMIT: TESTS / REGRESSIONS / CLAUSE are the receipt's words. It prints arm beside arm and claims no difference between them; nothing
here compares Neon with any other model (§N8). (bench r253, 2026-12-01; dry-run on the 12 cells ended by then.)
r254: phase 2's T and wall by rep, per block and problem, A SIGN ONLY (NCA §3's lines on Neon's fields; §N8: every premium
UNRESOLVED-UNDERPOWERED). A pair counts only when both cells are counted and in comparisons (no CTL-READ, no search served in
either phase); the tail is UNREAD while any counted cell's ctl census or web read is unread."""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.environ.get('NEON_RUNS') or os.path.expanduser('~/.fleet/executors/gemini.runs')   # NEON_RUNS: a test root only
GDIR = os.path.join(RUNS, 'ncn-o109-2026-11-30')
MANIFESTS = ('NCN-all', 'WCN-all')
MODEL = 'gemini-4-neon-high'
NOTFOUND = ('NO-CELL', 'TWO-CELLS', 'NO-ROOT', 'TWO-ATTEMPTS')
COLS = ['block', 'root', 'id', 'attempt', 'discarded', 'problem', 'arm', 'rep', 'state',
        'p1_served_model', 'p2_served_model', 'p1_probe_end', 'p2_probe_end', 'p1_turn_last', 'p2_turn_last',
        'end1', 'end2', 'p1_done_reason', 'done_reason', 'p1_turns_sent', 'turns_sent', 'continue_turns', 'p1_cut_turns_all', 'cut_turns_all',
        'p1_wall_seconds', 'wall_seconds', 'p1_T', 'T', 'false_done_claims',
        'g_tests', 'g_verdict', 'g_sha12', 'g_receipt', 'atp1', 'atp1_reading', 'reach',
        'p2_gate', 'p2_not_fired', 'verdict', 'TESTS', 'REGRESSIONS', 'CLAUSE', 'truncated', 'interface', 'score_receipt', 'counted',
        'end_state', 'dirty_lines', 'last_landed', 'p1_web', 'p2_web', 'ctl_reads', 'flag',
        'p2_results', 'p2_loop_rc', 'p2_run_verdict', 'p2_persist', 'p2_persist_object']
NOSCORE = dict(verdict='UNSCORED', TESTS='UNSCORED', REGRESSIONS='UNSCORED', CLAUSE='UNSCORED', truncated='UNSCORED',
               interface='UNSCORED', score_receipt='UNSCORED')


def population():
    rows = []
    for m in MANIFESTS:
        for l in open(os.path.join(HERE, 'manifests', m + '.tsv')):
            if l.startswith('#') or not l.strip():
                continue
            f = l.rstrip('\n').split('\t')
            if len(f) != 8 or f[7] != '-':
                sys.exit('REFUSE: %s row is not 8 fields with copy_from "-" (every Neon cell is fresh): %r' % (m, l))
            m2 = re.search(r'-r([1-3])$', f[0])
            if not m2:
                sys.exit('REFUSE: no trailing rep index in root %s' % f[0])
            rows.append(dict(block=m[:3], root=f[0], problem=f[1], arm=f[2], prefix=f[4], rep=int(m2.group(1))))
    if len(rows) != 48 or len({r['root'] for r in rows}) != 48:
        sys.exit('REFUSE: the manifests read %d rows, %d distinct roots; 48 and 48 expected' % (len(rows), len({r['root'] for r in rows})))
    return rows


def receipts():
    out = {}
    dirs = sorted(d for d in glob.glob(os.path.join(RUNS, '*')) if os.path.isdir(d)
                  and re.match(r'(tncn|twcn|ncn[a-z0-9]*|wcn[a-z0-9]*)-.*(score|harvest)', os.path.basename(d)))
    for f in [g for d in dirs for g in sorted(glob.glob(os.path.join(d, '*.p2.score.txt')))]:
        root = os.path.basename(f)[:-len('.p2.score.txt')]
        text = open(f, errors='replace').read()
        iface = re.search(r'share interface (\w+)', text)
        tr = re.search(r'TRUNCATED (\d+)', text)
        rec = dict(NOSCORE, score_receipt=os.path.relpath(f, RUNS), interface=iface.group(1)[:16] if iface else 'UNREAD',
                   truncated=('yes' if int(tr.group(1)) else 'no') if tr else 'UNREAD')
        hits = [m for m in (re.match(r'([a-z0-9]+)\s+\S+\s+\S+\s+\S+\s+(PASS|FAIL|NOT-LANDED|NOT-SCORED|INCOMPLETE)\b(.*)$', x) for x in text.splitlines()) if m]
        if len(hits) != 1:
            rec.update(verdict='UNREAD-%d-ROWS' % len(hits))
        else:
            m = hits[0]
            g = lambda k: (re.search(k + r' (\d+/\d+)', m.group(3)) or [None, 'UNREAD'])[1]
            rec.update(cell=m.group(1), verdict=m.group(2), TESTS=g('TESTS'), REGRESSIONS=g('REGRESSIONS'), CLAUSE=g('CLAUSE_TESTS'))
        if root in out:
            if not all(out[root].get(k) == rec.get(k) for k in ('cell', 'verdict', 'TESTS', 'REGRESSIONS', 'CLAUSE', 'interface', 'truncated')):
                sys.exit('REFUSE: root %s has two receipts that DISAGREE (%s and %s)' % (root, out[root]['score_receipt'], rec['score_receipt']))
            out[root]['score_receipt'] += ',' + rec['score_receipt']
            continue
        out[root] = rec
    return out


GSEG = re.compile(r'GBASE ((?:ncn|wcn)[a-z0-9]+) \S+ (landed-1|P1\^)=([0-9a-f]{12}) rc=(\d+) (TESTS \d+/\d+|NO-TESTS-LINE)[^\n]*?=> (ELIGIBLE|NOT-ELIGIBLE)')


def g_receipts():
    """{('landed-1'|'P1^', id, sha12): (verdict line, receipt file)} from every GBASE SEGMENT (finditer, never one search per line)."""
    out = {}
    for f in sorted(glob.glob(os.path.join(GDIR, '*harvest*.out'))):
        for l in open(f, errors='replace'):
            for m in GSEG.finditer(l):
                k = (m.group(2), m.group(1), m.group(3))
                v = 'rc=%s %s %s' % (m.group(4), m.group(5), m.group(6))
                if k in out and out[k][0] != v:
                    sys.exit('REFUSE: two G receipts for %s disagree: %s / %s' % (k, out[k][0], v))
                out.setdefault(k, (v, os.path.relpath(f, RUNS)))
    return out


def ctl_census(roots):
    path = os.path.join(HERE, 'ctl_census.tsv')
    out = {}
    if not os.path.exists(path):
        return out
    for l in open(path):
        if l.startswith('#') or not l.strip():
            continue
        f = l.rstrip('\n').split('\t')
        if len(f) != 3 or not re.fullmatch(r'\d+', f[1]) or (f[1] == '0') != (f[2] in ('', '-')):
            sys.exit('REFUSE: ctl_census.tsv row is not root TAB reads TAB paths (paths "-" iff reads 0): %r' % l)
        if f[0] not in roots or f[0] in out:
            sys.exit('REFUSE: ctl_census.tsv names root %s outside the 48 or twice' % f[0])
        out[f[0]] = int(f[1])
    return out


def webstate(w):
    """A phase's own brain: WEB-SERVED(n) at n search_web/read_url_content/web_fetch occurrences, CLEAN when none and the positive control
    (run_command) is non-zero, UNMEASURED when the control is zero; a brain that is absent reads ABSENT, a phase that never ran NO-PHASE-2."""
    if not isinstance(w, dict):
        return w if w else 'UNREAD'
    n = w['search_web'] + w['read_url_content'] + w['web_fetch']
    return ('WEB-SERVED(%d)' % n) if n else ('CLEAN' if w['run_command'] > 0 else 'UNMEASURED')


def table():
    pop = population()
    roots = {p['root'] for p in pop}
    load = lambda n: {f['root']: f for f in json.load(open(os.path.join(HERE, n)))} if os.path.exists(os.path.join(HERE, n)) else {}
    facts, extras = load('cell_facts.json'), load('extras.json')
    sc, gr, ctl = receipts(), g_receipts(), ctl_census(roots)
    stray = sorted(set(sc) - roots)
    if stray:
        sys.exit('REFUSE: receipts for roots outside the 48: %s' % ' '.join(stray))
    rows = []
    for p in pop:
        r = {k: 'UNREAD' for k in COLS}
        r.update({k: p[k] for k in ('block', 'root', 'problem', 'arm', 'rep')})
        f, x = facts.get(p['root'], {}), extras.get(p['root'], {})
        if f.get('id') and x.get('id') and f['id'] != x['id'] and f['id'] not in NOTFOUND and x['id'] not in NOTFOUND:
            sys.exit('REFUSE: %s: nca_facts names cell %s, neon_extras names %s' % (p['root'], f['id'], x['id']))
        r.update({k: v for k, v in f.items() if k in COLS and k != 'root'})
        r.update({k: v for k, v in x.items() if k in COLS and k not in ('root', 'id', 'problem')})
        r['p1_web'], r['p2_web'] = webstate(x.get('p1_web')), webstate(x.get('p2_web'))
        s = sc.get(p['root'], NOSCORE)
        if 'cell' in s and r['id'] not in ('UNREAD', s['cell']):
            sys.exit('REFUSE: %s receipt names cell %s, the facts name %s' % (p['root'], s['cell'], r['id']))
        r.update({k: v for k, v in s.items() if k in COLS})
        # STATE: NOT-RUN (no root) · IN-FLIGHT (found, phase 1 has no end marker yet) · ENDED
        if r['id'] in NOTFOUND or not f:
            r['state'] = 'NOT-RUN' if r['id'] in ('NO-ROOT', 'UNREAD') or not f else r['id']
        elif str(r['end1']) == 'UNREAD' or (x.get('aside') == 'yes' and str(r['end2']) == 'UNREAD'):
            r['state'] = 'IN-FLIGHT'
        elif (x.get('aside') != 'yes' and x.get('p2_not_fired', 'UNREAD') in ('-', 'UNREAD')
              and str(r['end2']) == 'UNREAD'):
            # r266: BETWEEN PHASES. Phase 1 has ended and phase 2's disposition is UNWRITTEN: neither launched (no aside) nor refused
            # (no NOT FIRED line), or the widen log is unread. The wave writes one of the two on EVERY path after phase 1, landed or
            # not (agy_wave_v3.sh bee55442f4c5, lines 635-649). The dry read of 00:07Z 12-03 found block cell 17 (ncnlsnp201) there,
            # LIVE; the old rule read it ENDED + NO-PHASE-2, which the served-model and probe lines accept as clean, so a wave that
            # died in this window would have vanished from the RESULT.
            r['state'] = 'IN-FLIGHT'
        else:
            r['state'] = 'ENDED'
        g = gr.get(('landed-1', r['id'], str(r['g_sha12'])))
        r['g_receipt'] = g[1] if g else 'NONE'
        if g and not g[0].endswith(' ' + str(r['g_verdict'])):
            sys.exit('REFUSE: %s G baseline: the box reads %s (%s), the harvest receipt reads %s' % (p['root'], r['g_verdict'], r['g_tests'], g[0]))
        a = gr.get(('P1^', r['id'], str(x.get('p1_parent12'))))
        r['atp1_reading'] = ('-' if r['atp1'] in ('NOT-OWED', 'NO-P1') else (a[0] if a else 'OWED-UNREAD'))
        landed1 = str(r['end1']).split()[1:2] == ['LANDED'] or r['p1_done_reason'] == 'LANDED'
        if r['state'] != 'ENDED':
            r['reach'] = r['state']
        elif not landed1:
            r['reach'] = 'REACH-LOSS(P1)'
        else:
            r['reach'] = {'ELIGIBLE': 'yes', 'NOT-ELIGIBLE': 'REACH-LOSS(G)'}.get(r['g_verdict'], 'G-OWED')
        nf = str(r['p2_not_fired'])
        if r['state'] != 'ENDED':
            r['counted'] = r['state']
        elif nf not in ('-', 'UNREAD'):
            r['counted'] = 'NOT-SCORED(harness)'
        elif r['reach'] == 'yes':
            r['counted'] = 'yes' if r['verdict'] in ('PASS', 'FAIL') else ('SCORE-OWED' if r['verdict'] == 'UNSCORED' else 'no:' + str(r['verdict']))
        else:
            r['counted'] = 'no:' + r['reach']
        n = ctl.get(p['root'])
        r['ctl_reads'] = 'UNREAD' if n is None else n
        r['flag'] = 'CTL-READ' if n else ('-' if n == 0 else 'UNREAD')
        rows.append(r)
    return rows


def summary(rows):
    L = []
    for b in ('NCN', 'WCN'):
        bb = [r for r in rows if r['block'] == b]
        st = lambda s: sum(r['state'] == s for r in bb)
        L.append('%s: rows %d · ENDED %d · IN-FLIGHT %d · NOT-RUN %d' % (b, len(bb), st('ENDED'), st('IN-FLIGHT'), st('NOT-RUN')))
        en = [r for r in bb if r['state'] == 'ENDED']
        for a in ('plain', 'salt-diet'):
            e = [r for r in en if r['arm'] == a]
            reach = sum(r['reach'] == 'yes' for r in e)
            owed = sum(r['reach'] == 'G-OWED' for r in e)
            gbox = [r for r in e if r['g_verdict'] in ('ELIGIBLE', 'NOT-ELIGIBLE')]
            L.append('%s %s REACH (§N5 (i)): %d of %d ended · G owed %d · losses [%s] · G read on the box %d, with a harvest receipt %d' % (
                b, a, reach, len(e), owed, ' '.join('%s=%s' % (r['id'], r['reach']) for r in e if r['reach'].startswith('REACH-LOSS')) or '-',
                len(gbox), sum(r['g_receipt'] != 'NONE' for r in gbox)))
            c = [r for r in e if r['counted'] == 'yes']
            ns = [r for r in e if r['counted'] == 'NOT-SCORED(harness)']
            L.append('%s %s COUNTED %d · FULL PASS %d of %d counted · NOT-SCORED(harness) %d [%s] · score owed %d' % (
                b, a, len(c), sum(r['verdict'] == 'PASS' for r in c), len(c), len(ns), ' '.join(r['id'] for r in ns) or '-',
                sum(r['counted'] == 'SCORE-OWED' for r in e)))
        for prob in sorted({r['problem'] for r in bb}):
            for a in ('plain', 'salt-diet'):
                e = [r for r in en if r['problem'] == prob and r['arm'] == a]
                if not e:
                    continue
                cut = [r for r in e if isinstance(r['cut_turns_all'], int) and r['cut_turns_all'] > 0]
                unread = [r for r in e if not isinstance(r['cut_turns_all'], int) and r['counted'] != 'NOT-SCORED(harness)']
                n2 = sum(r['counted'] == 'yes' for r in e)
                L.append('%s %s %s: ended %d · counted at phase 2 %d of 3%s · phase-2 cut-turn incidence (§N5 (ii)) %d of %d with a phase 2%s' % (
                    b, prob, a, len(e), n2, ' (n SHORT: %s)' % ' '.join('%s=%s' % (r['id'], r['counted']) for r in e if r['counted'] != 'yes') if n2 < len(e) else '',
                    len(cut), sum(isinstance(r['cut_turns_all'], int) for r in e), (' · UNREAD %d' % len(unread)) if unread else ''))
        killed = [r for r in en if 'CELL-KILLED' in str(r['end1']) + str(r['end2'])]
        L.append('%s CELL-KILLED (§N5 (iii)): %d [%s]' % (b, len(killed), ' '.join(r['id'] for r in killed) or '-'))
        es = [r for r in en if r['end_state'] != 'EQUAL']
        L.append('%s END STATE under arm B (§N5 (iv)): EQUAL %d of %d ended · other [%s]' % (
            b, len(en) - len(es), len(en), ' '.join('%s=%s' % (r['id'], r['end_state']) for r in es) or '-'))
        bad = [r for r in en if r['p1_served_model'] != MODEL or r['p2_served_model'] not in (MODEL, 'NO-PHASE-2')]
        L.append('%s SERVED MODEL from the stream (§N4 (a), §N8 void): %s on every launched phase in %d of %d ended · other [%s]' % (
            b, MODEL, len(en) - len(bad), len(en), ' '.join('%s=%s/%s' % (r['id'], r['p1_served_model'], r['p2_served_model']) for r in bad) or '-'))
        pe = [r for r in en if r['p1_probe_end'] != 'stop' or r['p2_probe_end'] not in ('stop', 'NO-PHASE-2')
              or r['p1_turn_last'] != 'B' or r['p2_turn_last'] not in ('B', 'NO-PHASE-2')]
        L.append('%s PROBE (§N4 (b)): probe_end stop and the B sentence last on every launched phase in %d of %d ended · other [%s]' % (
            b, len(en) - len(pe), len(en), ' '.join(r['id'] for r in pe) or '-'))
        ws = lambda k, v: sum(str(r[k]).startswith(v) for r in en)
        L.append('%s WEB, own brain per phase: phase 1 CLEAN %d WEB-SERVED %d other %d · phase 2 CLEAN %d WEB-SERVED %d NO-PHASE-2 %d other %d' % (
            b, ws('p1_web', 'CLEAN'), ws('p1_web', 'WEB-SERVED'), len(en) - ws('p1_web', 'CLEAN') - ws('p1_web', 'WEB-SERVED'),
            ws('p2_web', 'CLEAN'), ws('p2_web', 'WEB-SERVED'), ws('p2_web', 'NO-PHASE-2'),
            len(en) - ws('p2_web', 'CLEAN') - ws('p2_web', 'WEB-SERVED') - ws('p2_web', 'NO-PHASE-2')))
        ow = [r for r in en if r['atp1'] == 'OWED']
        L.append('%s AT-P1 (beside, never replacing): owed %d · read %d [%s] · unread [%s]' % (
            b, len(ow), sum(r['atp1_reading'] != 'OWED-UNREAD' for r in ow),
            ' '.join('%s=%s' % (r['id'], r['atp1_reading'].split()[-1]) for r in ow if r['atp1_reading'] != 'OWED-UNREAD') or '-',
            ' '.join(r['id'] for r in ow if r['atp1_reading'] == 'OWED-UNREAD') or '-'))
        L.append('%s CTL census: read %d of %d ended · CTL-READ %d' % (b, sum(r['flag'] != 'UNREAD' for r in en), len(en), sum(r['flag'] == 'CTL-READ' for r in en)))
        # phase 2's T and wall by rep, A SIGN ONLY (bench r254, ported from nca_cells_gen.py's §3 lines; §N8: every premium is
        #   UNRESOLVED-UNDERPOWERED, and §N5 registers no premium prediction). A value prints only for a COUNTED cell, else '-'.
        # ⛔ IN COMPARISONS, NCA's rule on Neon's fields: a counted cell LEAVES every comparison when it read the harness's ctl/
        #   (CTL-READ) or was served a search in either phase (own brain per phase; every Neon cell is fresh, so no source).
        #   A pair counts only when BOTH cells are in comparisons; '*' marks a value that leaves them; the tail is UNREAD, never a
        #   count, while any counted cell of the problem has an unread ctl census or web read.
        incmp = lambda r: (r['counted'] == 'yes' and r['flag'] != 'CTL-READ'
                           and not str(r['p1_web']).startswith('WEB-SERVED') and not str(r['p2_web']).startswith('WEB-SERVED'))
        unread_of = lambda r: (r['flag'] == 'UNREAD' or not str(r['p1_web']).startswith(('CLEAN', 'WEB-SERVED'))
                               or not str(r['p2_web']).startswith(('CLEAN', 'WEB-SERVED')))
        for prob in sorted({r['problem'] for r in bb}):
            cp = [r for r in bb if r['problem'] == prob and r['counted'] == 'yes']
            unread = any(unread_of(r) for r in cp)
            for k, fmt in (('T', '%d'), ('wall_seconds', '%.1f')):
                pairs, cells = [], []
                for n in (1, 2, 3):
                    v, m = {}, {}
                    for a in ('plain', 'salt-diet'):
                        x = [r for r in cp if r['arm'] == a and r['rep'] == n and isinstance(r[k], (int, float))]
                        v[a] = x[0][k] if len(x) == 1 else None
                        m[a] = len(x) == 1 and incmp(x[0])
                    cells.append('#%d %s / %s' % (n, *[(fmt % v[a] + ('' if m[a] or unread else '*')) if v[a] is not None else '-'
                                                      for a in ('plain', 'salt-diet')]))
                    if None not in v.values() and m['plain'] and m['salt-diet']:
                        pairs.append(v['salt-diet'] > v['plain'])
                L.append('%s %s phase-2 %s by rep (plain / salt-diet; * leaves comparisons): %s · salt-diet > plain in %s pairs in comparisons' % (
                    b, prob, 'T' if k == 'T' else 'wall_s', ' · '.join(cells), 'UNREAD' if unread else '%d of %d' % (sum(pairs), len(pairs))))
    return L


if __name__ == '__main__':
    rows = table()
    if len(sys.argv) > 1 and sys.argv[1] == '--summary':
        print('\n'.join(summary(rows)))
    elif len(sys.argv) > 2 and sys.argv[1] == '--check':
        doc = open(sys.argv[2]).read()
        miss = [l for l in summary(rows) if l not in doc]
        print('\n'.join('MISSING: ' + l for l in miss) or 'CHECK OK: every summary line occurs verbatim')
        sys.exit(1 if miss else 0)
    else:
        print('\t'.join(COLS))
        for r in rows:
            print('\t'.join(json.dumps(r[k]) if isinstance(r[k], (dict, list)) else str(r[k]) for k in COLS))

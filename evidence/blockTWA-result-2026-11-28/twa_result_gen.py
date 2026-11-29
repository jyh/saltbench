#!/usr/bin/env python3
"""Block TWA (O37, the agy lane x WHT/NTT x statement x greenfield, n = 3, two models) per-cell table of record, and every figure
line its RESULT quotes. Nothing is typed. Reads TRACKED FILES ONLY, all beside this file unless named:
  manifests/TWA-*.tsv     the population (24 rows), byte copies of the four registered manifests (twa_collect.py checks each sha256/16
                          against ADDENDUM 2's table). A population cell not yet scored reads UNSCORED, never absent.
  tally.tsv               the hand's tally (byte copy): one row per SCORED cell
  cell_facts.json         wa_facts.py per scored cell: model, client, export, root, done_reason, turns, wall_seconds, T
  receipts.tsv            score_wave_v3.sh per scored cell: verdict, TESTS, the scorer's truncated-turn figure, interface
  meters.tsv              agy_meter_v3.py per scored cell: requested and served models, hook and fence denials. Its hook_denials is a
                          needle ("denied by pre-tool hook" on an ERROR step of the client's stream) that does NOT see this export's
                          hook replying in the brain (twawfs101: a swarm call answered "BLOCKED by the harness", meter 0); it is printed
                          as "the meter's needle", beside hook.tsv's count
  census.tsv              the hand's shell census per scored cell: made/succeeded/refused, exit 71, BypassSandbox, agentMode
  harvest.tsv             the hand's harvest reads per scored cell: timeout EVENTS (^AGY_ERROR), used-position, the subject's last verus
  ledger.tsv              the supervisors' CONDITION-* lines: each fired cell's end token and a503 count (an ENDED cell may be unscored)
  categories.tsv          the LEAD's statement category per cell, a READING (block T's categories under its 11-22 rule), with its source
  stmt-*.out              twa_stmt.py's facts per cell (Statement lines verbatim per file; names defined); a cell in two files must agree
  brain.tsv               OPTIONAL: the run-box census of each cell's agy brain (non-agy worker models; swarm steps). Absent = UNREAD.
                          Its swarm/blocked columns count needle hits over the brain's duplicate copies of one transcript, so only
                          nonagy_models is read here.
  postend.tsv             OPTIONAL: the LEAD's RULING that a cell's AGY_ERROR lines were all written AFTER its end (cell, postend_lines,
                          evidence). It lets a census/harvest mismatch through ONLY where the harvest, read after the end, saw none,
                          the ruled count equals the census's, and no such line names a timeout; the cell then reads 0 events and
                          its lines print as post-end. A ruling for a cell with no mismatch, or not scored, REFUSES.
  hook.tsv                OPTIONAL: twa_hook_census.sh on the run box, the export hook's replies in ONE copy of each brain transcript,
                          counted per step (hook_replies, by tool) with the planner's swarm calls beside them. Absent = UNREAD.
  events.tsv              OPTIONAL: twa_events.sh on the run box, each AGY_ERROR line classified by its own `reason` field. When present it
                          is the truncation instrument (timeout EVENTS; other reasons printed by name, never a truncation), and its line
                          count must equal the harvest's ^AGY_ERROR count or the cell REFUSES. Absent: the harvest's unclassified count,
                          and the summary says which instrument each cell's events came from.
  ../blockTWA-2026-11-23/twa_price.out        the REGISTERED price (§TWA3)
  ../blockTWA-2026-11-23/twa_recut_wht_*.out  the re-cut of record per model (ADDENDA 3, 4)
A value that cannot be read is UNREAD, never blank and never zero. REFUSES (rc 3): a tally id outside the population, a tally naming a
cell twice, a scored cell missing from facts/receipts/meters/census/harvest, a category for a cell that is not scored, two stmt files
that disagree on a cell.
  python3 twa_result_gen.py             -> the per-cell table (TSV, stdout); cells.tsv beside this file is its committed output
  python3 twa_result_gen.py --summary   -> the figure lines the RESULT quotes
  python3 twa_result_gen.py --check R   -> rc 0 iff every --summary line occurs verbatim in R AND cells.tsv equals the table printed now

Reading rules, each from the registration (AMENDMENT-O37-statement-wht-ntt-agy-2026-11-23.md, cited as TWA; TA's carried):
  * served != requested VOIDS the cell (§TWA0 row 1); a VOID is no PASS and no FAIL.
  * truncated = at least one timeout EVENT (an AGY_ERROR line whose reason names a timeout). A truncated PASS is a FLOOR, and the cell
    leaves every comparison (TA's rule). EVENTS are the unit; print-timeout LINES (wa_facts.py cut_turns, 3 per event) are printed
    beside them and never quoted as turns. The referee's TRUNCATED keys on one wording of the timeout (twanfs101, 2026-11-28: a
    print_timeout in another wording read TRUNCATED 0), so each model's summary names the cells where the two instruments disagree.
  * CAP-TOKENS / CELL-KILLED: the cell's done_reason names the cap or the kill (§TWA0 row 6); never a void.
  * prediction (i): within a condition pair (model x problem), salt-diet's TURNS-CUT incidence and CAP-TOKENS incidence >= plain's,
    in CELLS; (iii) CELL-KILLED binds no cell outside a declared 503 episode (a503 > 0 on its ledger line)."""
import ast, csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, '..', 'blockTWA-2026-11-23')
PROBLEMS = ('WHT', 'NTT')
ARMS = ('plain', 'salt-diet')
MODELS = (('flash', 'gemini-3.8-flash-high', ('TWA-flash-tripwire.tsv', 'TWA-flash-rest.tsv')),
          ('argon', 'gemini-4-argon-high', ('TWA-argon-tripwire.tsv', 'TWA-argon-rest.tsv')))
CATS = ('USED', 'USED (partial)', 'USED (unverified)', 'SPEC TRANSCRIBED, CONTRACT ABSENT', 'EXEC USE', 'EXEC USE (partial)',
        'TEST ORACLE', 'TEST ORACLE (partial)', 'WEAK TRACE', 'NO TRACE')
COLS = ['id', 'model', 'problem', 'arm', 'rep', 'root', 'ended', 'scored', 'requested_model', 'served_models', 'client_sha256',
        'export_sha', 'done_reason', 'verdict', 'TESTS', 'of_record', 'events', 'agy_error_other', 'events_instrument',
        'print_timeout_lines', 'scorer_truncated_turns',
        'truncated', 'cap_tokens', 'cell_killed', 'a503', 'turns_sent', 'wall_seconds', 'T', 'interface', 'shell_made_succ_ref', 'exit71',
        'hook_denials', 'hook_replies', 'swarm_calls', 'fence_denials', 'bypass_sandbox', 'used_all', 'verus_last',
        'stmt_solution_verbatim', 'stmt_tests_defines',
        'category', 'nonagy_workers', 'receipt_sha256_16']


def die(msg):
    print('REFUSE: ' + msg)
    sys.exit(3)


def rows_of(name, key='id'):
    p = os.path.join(HERE, name)
    if not os.path.isfile(p):
        return None
    out = {}
    for r in csv.DictReader(open(p), delimiter='\t'):
        if r[key] in out:
            die('%s names %s twice' % (name, r[key]))
        out[r[key]] = r
    return out


def population():
    pop = {}
    for m, model, files in MODELS:
        for f in files:
            for line in open(os.path.join(HERE, 'manifests', f)):
                if line.startswith('#') or not line.strip():
                    continue
                root, prob, arm, reps, prefix = line.rstrip('\n').split('\t')[:5]
                for k in range(1, int(reps) + 1):
                    i = prefix + '%02d' % k
                    if i in pop:
                        die('the manifests name %s twice' % i)
                    pop[i] = dict(model=m, requested=model, root=root, problem=prob, arm=arm, rep=prefix[-1])
    if len(pop) != 24:
        die('the manifests name %d cells, 24 registered (§TWA1)' % len(pop))
    return pop


def stmt_facts():
    """twa_stmt.py output: '== <id>: statement N non-comment lines, K names' then '  <file>: verbatim a/N · defines d [...] ...'."""
    facts = {}
    for p in sorted(glob.glob(os.path.join(HERE, 'stmt-*.out'))):
        cur, per = None, {}
        for line in open(p):
            m = re.match(r'^== (\S+): statement (\d+) non-comment lines', line)
            if m:
                if cur:
                    per[cur[0]] = cur[1]
                cur = (m.group(1), {'n': m.group(2), 'files': {}})
                continue
            m = re.match(r'^  (\S+): verbatim (\d+)/(\d+) · defines (\d+) (\[.*?\])', line)
            if m and cur:
                cur[1]['files'][m.group(1)] = (int(m.group(2)), int(m.group(4)), m.group(5))
        if cur:
            per[cur[0]] = cur[1]
        for i, v in per.items():
            if i in facts and facts[i] != v:
                die('%s: two stmt files disagree (%s)' % (i, os.path.basename(p)))
            facts[i] = v
    return facts


def load():
    pop = population()
    tally = rows_of('tally.tsv', 'cell')
    out = sorted(set(tally) - set(pop))
    if out:
        die('tally ids outside the population: %s' % ' '.join(out))
    facts = {}
    for f in json.load(open(os.path.join(HERE, 'cell_facts.json'))):
        if f['id'] in facts:
            die('cell_facts.json names %s twice' % f['id'])
        facts[f['id']] = f
    src = dict(facts=facts)
    for name in ('receipts', 'meters', 'census', 'harvest'):
        src[name] = rows_of(name + '.tsv')
    for name, d in src.items():
        if d is None:
            continue
        miss = sorted(set(tally) - set(d))
        if miss:
            die('scored cells missing from %s: %s' % (name, ' '.join(miss)))
    led = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'ledger.tsv')), delimiter='\t'):
        led.setdefault(r['id'], []).append(r)
    cats = rows_of('categories.tsv', 'cell')
    bad = sorted(set(cats) - set(tally))
    if bad:
        die('categories for cells that are not scored: %s' % ' '.join(bad))
    for c in cats.values():
        if c['category'] not in CATS:
            die('%s: category %r is not one of block T\'s' % (c['cell'], c['category']))
    brain = rows_of('brain.tsv')
    src['events'] = rows_of('events.tsv')   # OPTIONAL: twa_events.sh, each AGY_ERROR line classified by its own reason field
    src['hook'] = rows_of('hook.tsv')       # OPTIONAL: twa_hook_census.sh, the hook's replies per step in one copy of the brain
    src['postend'] = rows_of('postend.tsv', 'cell')   # OPTIONAL: the lead's ruling, AGY_ERROR lines written after a cell's end
    bad = sorted(set(src['postend'] or {}) - set(tally))
    if bad:
        die('postend.tsv rules cells that are not scored: %s' % ' '.join(bad))
    return pop, tally, src, led, cats, stmt_facts(), brain


def table():
    pop, tally, src, led, cats, sf, brain = load()
    rows = []
    for i in sorted(pop, key=lambda i: ([m for m, _, _ in MODELS].index(pop[i]['model']), PROBLEMS.index(pop[i]['problem']),
                                        pop[i]['rep'], ARMS.index(pop[i]['arm']))):
        p = pop[i]
        L = [r for r in led.get(i, []) if r['root'] == p['root']]
        r = dict(id=i, model=p['model'], problem=p['problem'], arm=p['arm'], rep=p['rep'], root=p['root'],
                 ended=L[-1]['cells'].split(':')[1] if L and ':' in L[-1]['cells'] else ('UNREAD' if L else 'no'),
                 a503=L[-1]['a503'] if L else '-', scored='yes' if i in tally else 'no')
        if i not in tally:
            r.update({c: '-' for c in COLS if c not in r})
            r['verdict'] = r['of_record'] = 'UNSCORED'
            rows.append(r)
            continue
        f, rc, mt, cn, hv = (src[n][i] for n in ('facts', 'receipts', 'meters', 'census', 'harvest'))
        for k in ('problem', 'arm', 'root'):
            if str(f.get(k)) != p[k]:
                die('%s: facts %s=%r, the manifest says %r' % (i, k, f.get(k), p[k]))
        served = mt['served_models']
        ev, other, inst = hv['events_AGY_ERROR'], 'UNREAD', 'harvest'   # the harvest counts EVERY ^AGY_ERROR line: unclassified
        ec = (src['events'] or {}).get(i)
        pe = (src['postend'] or {}).get(i)
        post = None
        if pe is not None and (ec is None or ec['agy_error_lines'] == ev):
            die('postend.tsv rules %s, but its census and harvest agree (or it has no census): the ruling does not apply' % i)
        if ec is not None:
            if ec['agy_error_lines'].isdigit() and ev.isdigit() and ec['agy_error_lines'] != ev:
                # THE LEAD'S POST-END RULING (bench r235, twanas201): it applies ONLY where the harvest, read after the cell's end, saw NO
                #   line, so every census line was written later and none can truncate the run; the ruled count must equal the census's,
                #   and no such line may name a timeout. Anything else still REFUSES.
                if pe is not None and ev == '0' and pe['postend_lines'] == ec['agy_error_lines'] and ec['timeout_events'] == '0':
                    post = pe['postend_lines']
                else:
                    die('%s: the event census reads %s AGY_ERROR lines, the harvest %s' % (i, ec['agy_error_lines'], ev))
            if post is not None:
                ev, other, inst = '0', 'post-end %s (ruled): %s' % (post, ec['other_reasons']), 'census'
            else:
                ev, other, inst = ec['timeout_events'], ec['other_reasons'], 'census'   # timeout EVENTS, by each line's reason field
                amb = ec.get('unparsed', '0') not in ('0', '') or 'NO-REASON' in ec['other_reasons']
                if ev == '0' and amb:
                    ev = 'UNREAD'   # a line the census cannot classify may be a timeout: no timeout event beside it is UNREAD (kent's MED)
        dr = 'UNREAD' if f.get('done_reason') in (None, '', 'UNREAD') else str(f['done_reason'])   # empty is unread (kent's LOW)
        sfi = sf.get(i)
        sol = sfi['files'].get('solution.rs') if sfi else None
        tdef = sorted({n for fn, v in (sfi['files'].items() if sfi else []) if fn.startswith('tests/') for n in ast.literal_eval(v[2])})
        s_unread = served in ('', '-', 'UNREAD')   # an unread served model is never a VOID: a VOID needs a READ mismatch (kent's LOW)
        void = not s_unread and served != p['requested']
        r.update(requested_model=f.get('requested_model', 'UNREAD'), served_models=served, client_sha256=f.get('client_sha256', 'UNREAD'),
                 export_sha=str(f.get('export_sha', 'UNREAD'))[:12], done_reason=dr, verdict=rc['verdict'], TESTS=rc['TESTS'],
                 of_record='UNREAD (served model)' if s_unread else (('VOID (served %s)' % served) if void else rc['verdict']),
                 events=ev, agy_error_other=other, events_instrument=inst,
                 print_timeout_lines=str(f.get('cut_turns', 'UNREAD')), scorer_truncated_turns=rc['scorer_truncated_turns'],
                 truncated='UNREAD' if not ev.isdigit() else ('yes' if int(ev) else 'no'),
                 cap_tokens='UNREAD' if dr == 'UNREAD' else ('yes' if 'CAP' in dr.upper() else 'no'),
                 cell_killed='UNREAD' if dr == 'UNREAD' else ('yes' if 'KILL' in dr.upper() else 'no'),
                 turns_sent=str(f.get('turns_sent', 'UNREAD')), wall_seconds='%.1f' % f['wall_seconds'], T=str(f.get('T', 'UNREAD')),
                 interface=rc['interface'], shell_made_succ_ref='%s/%s/%s' % (cn['made'], cn['succeeded'], cn['refused']),
                 exit71=cn['exit71'], hook_denials=mt['hook_denials'],
                 hook_replies=((src['hook'] or {}).get(i) or {}).get('hook_replies', 'UNREAD'),
                 swarm_calls=((src['hook'] or {}).get(i) or {}).get('swarm_calls', 'UNREAD'),
                 fence_denials=mt['fence_denials'], bypass_sandbox=cn['bypass_sandbox'],
                 used_all=hv['used_all'], verus_last=hv['verus_last'],
                 stmt_solution_verbatim='%d/%s' % (sol[0], sfi['n']) if sol else 'UNREAD',
                 stmt_tests_defines=(','.join(tdef) or '-') if sfi else 'UNREAD',
                 category=cats[i]['category'] if i in cats else 'UNRULED',
                 nonagy_workers=(brain[i]['nonagy_models'] if brain and i in brain else 'UNREAD'),
                 receipt_sha256_16=rc['receipt_sha256_16'])
        rows.append(r)
    return rows


def yes(c, key):
    """The count of 'yes' over cells c, only when every cell's value was read; else UNREAD with how many (kent's MED, 2026-11-28)."""
    un = sum(r[key] == 'UNREAD' for r in c)
    return str(sum(r[key] == 'yes' for r in c)) if not un else 'UNREAD (%d of %d cells)' % (un, len(c))


def total(c, key):
    """The sum of an integer column over cells c, only when every value is an integer; else UNREAD."""
    v = [str(r[key]) for r in c]
    return str(sum(int(x) for x in v)) if all(x.isdigit() for x in v) else 'UNREAD'


def counted(c, key, ids=True):
    """total() that says HOW MUCH is unread, and names the cells a non-zero count comes from: 'N [id ...]', 'UNREAD' when no cell
    was read, 'UNREAD (k of n cells)' when some were not (a partial sum is never printed as the sum)."""
    v = [str(r[key]) for r in c]
    un = sum(not x.isdigit() for x in v)
    if un == len(c):
        return 'UNREAD'
    if un:
        return 'UNREAD (%d of %d cells)' % (un, len(c))
    hit = [r['id'] for r in c if int(r[key])]
    return str(sum(int(x) for x in v)) + ((' [' + ' '.join(hit) + ']') if ids and hit else '')


def full(r):
    m = re.fullmatch(r'(\d+)/(\d+)', r['TESTS'])
    return r['of_record'] == 'PASS' and bool(m) and m.group(1) == m.group(2)


def count(vals):
    d = {}
    for v in vals:
        d[v] = d.get(v, 0) + 1
    return ' '.join('%s=%d' % kv for kv in sorted(d.items()))


def price():
    txt = open(os.path.join(REG, 'twa_price.out')).read()
    reg = {}
    for model, P, a, s in re.findall(r'^(gemini-\S+) (WHT|NTT) (plain|salt-diet): WA n 3 median wall [0-9.]+ s -> .* = (\d+) s$', txt, re.M):
        reg[(model, P, a)] = int(s)
    if len(reg) != 8:
        die('%d registered price rows in twa_price.out, 8 expected' % len(reg))
    recut = {}
    for m, _, _ in MODELS:
        p = os.path.join(REG, 'twa_recut_wht_%s.out' % m)
        if os.path.isfile(p):
            g = re.search(r'^RE-CUT OF RECORD \(\w+, [^)]*\): NTT %s six (\d+) s' % m, open(p).read(), re.M)
            if not g:
                die('no RE-CUT OF RECORD line in %s' % os.path.basename(p))
            recut[m] = int(g.group(1))
    return reg, recut


def summary(rows):
    L = []
    reg, recut = price()
    L.append('population %d · ended %d · scored %d · UNSCORED %d' % (
        len(rows), sum(r['ended'] not in ('no',) for r in rows), sum(r['scored'] == 'yes' for r in rows),
        sum(r['scored'] == 'no' for r in rows)))
    L.append("events instrument: classified by reason (events.tsv) %d · the harvest's unclassified count %d" % (
        sum(r['events_instrument'] == 'census' for r in rows), sum(r['events_instrument'] == 'harvest' for r in rows)))
    for m, model, _ in MODELS:
        rs = [r for r in rows if r['model'] == m]
        sc = [r for r in rs if r['scored'] == 'yes']
        un = [r['id'] for r in rs if r['scored'] == 'no']
        ur = sum(r['of_record'].startswith('UNREAD') for r in sc)
        L.append('%s: population %d · scored %d · of record PASS %d · FAIL %d · VOID %d%s · FULL PASS %d · UNSCORED %d%s' % (
            m, len(rs), len(sc), sum(r['of_record'] == 'PASS' for r in sc), sum(r['of_record'] == 'FAIL' for r in sc),
            sum(r['of_record'].startswith('VOID') for r in sc), (' · UNREAD %d' % ur) if ur else '', sum(full(r) for r in sc),
            len(un), (' [' + ' '.join(un) + ']') if un and len(un) < len(rs) else ''))
        if not sc:
            continue
        for k in ('requested_model', 'served_models', 'client_sha256', 'export_sha', 'done_reason'):
            L.append('%s %s %s' % (m, k, count(r[k] for r in sc)))
        for P in PROBLEMS:
            for a in ARMS:
                c = [r for r in sc if r['problem'] == P and r['arm'] == a]
                if not c:
                    L.append('%s %s %s: scored 0 of 3' % (m, P, a))
                    continue
                L.append('%s %s %s: PASS %d of %d [%s] · truncated %s (events %s; print-timeout lines %s) · CAP-TOKENS %s · CELL-KILLED %s · interface %s' % (
                    m, P, a, sum(r['of_record'] == 'PASS' for r in c), len(c), ' '.join(r['TESTS'] for r in c),
                    yes(c, 'truncated'), total(c, 'events'), total(c, 'print_timeout_lines'), yes(c, 'cap_tokens'), yes(c, 'cell_killed'),
                    ','.join(sorted({r['interface'] for r in c}))))
        for a in ARMS:
            c = [r for r in sc if r['arm'] == a]
            L.append('%s %s categories: %s' % (m, a, ' · '.join('%s %d' % (k, n) for k in CATS + ('UNRULED',)
                                                              for n in [sum(r['category'] == k for r in c)] if n) or '-'))
        L.append('%s comparison n per condition, truncated and VOID cells OUT: %s' % (m, ' · '.join(
            '%s %s %d' % (P, a, sum(r['truncated'] == 'no' and not r['of_record'].startswith('VOID')
                                    for r in sc if r['problem'] == P and r['arm'] == a)) for P in PROBLEMS for a in ARMS)))
        ref = lambda r: r['scorer_truncated_turns'].isdigit() and int(r['scorer_truncated_turns']) > 0
        dis = [r['id'] for r in sc if r['truncated'] in ('yes', 'no') and (r['truncated'] == 'yes') != ref(r)]
        L.append("%s truncation instruments: timeout events in %s cells · the referee's TRUNCATED in %d cells · disagree %d%s" % (
            m, yes(sc, 'truncated'), sum(ref(r) for r in sc), len(dis), (' [' + ' '.join(dis) + ']') if dis else ''))
        pend = [r for r in sc if r['agy_error_other'].startswith('post-end ')]
        L.append('%s post-end AGY_ERROR lines (ruled; never a truncation): %s' % (
            m, ' '.join('%s %s' % (r['id'], r['agy_error_other'].split()[1]) for r in pend) or 'none'))
        L.append("%s fence: hook denials (the meter's needle) %s · hook replies in the brain %s · swarm calls %s · fence denials %s · "
                 "exit 71 %s · BypassSandbox %s · shell refused %s · non-agy worker census %s" % (
            m, total(sc, 'hook_denials'), counted(sc, 'hook_replies'), counted(sc, 'swarm_calls', ids=False),
            total(sc, 'fence_denials'), total(sc, 'exit71'), total(sc, 'bypass_sandbox'),
            total([dict(x=r['shell_made_succ_ref'].split('/')[-1]) for r in sc], 'x'),
            ('read %d, non-agy %d' % (sum(r['nonagy_workers'] != 'UNREAD' for r in sc),
                                      sum(r['nonagy_workers'] not in ('UNREAD', '-') for r in sc)))
            if any(r['nonagy_workers'] != 'UNREAD' for r in sc) else 'UNREAD'))
        for P in PROBLEMS:
            c = [r for r in sc if r['problem'] == P]
            if c:
                rg = reg[(model, P, 'plain')] + reg[(model, P, 'salt-diet')]
                tail = ''
                if P == 'NTT' and m in recut:
                    tail = ' · re-cut of record %d s' % recut[m]
                L.append('%s %s sextet: %d of 6 scored · SPENT %.1f s against the registered %d s%s' % (
                    m, P, len(c), sum(float(r['wall_seconds']) for r in c), rg, tail))
        holds, n, unread_pairs = [], 0, 0
        for P in PROBLEMS:
            pl = [r for r in sc if r['problem'] == P and r['arm'] == 'plain']
            sd = [r for r in sc if r['problem'] == P and r['arm'] == 'salt-diet']
            if len(pl) == 3 and len(sd) == 3:
                if any(r[k] == 'UNREAD' for r in pl + sd for k in ('truncated', 'cap_tokens')):
                    unread_pairs += 1   # a pair with an unread value is not complete, and (i) is never read on it (kent's MED)
                    continue
                n += 1
                if (sum(r['truncated'] == 'yes' for r in sd) >= sum(r['truncated'] == 'yes' for r in pl) and
                        sum(r['cap_tokens'] == 'yes' for r in sd) >= sum(r['cap_tokens'] == 'yes' for r in pl)):
                    holds.append(P)
        arm = lambda a, key: [r for r in sc if r['arm'] == a]
        cnt = lambda a, key: (lambda c: str(sum(r[key] == 'yes' for r in c)) if all(r[key] != 'UNREAD' for r in c) else 'UNREAD')(arm(a, key))
        L.append('%s prediction (i) holds in %d of %d complete problem pairs%s · truncated cells plain %s, salt-diet %s · CAP-TOKENS plain %s, salt-diet %s%s' % (
            m, len(holds), n, (' [' + ' '.join(holds) + ']') if holds else '', cnt('plain', 'truncated'), cnt('salt-diet', 'truncated'),
            cnt('plain', 'cap_tokens'), cnt('salt-diet', 'cap_tokens'), (' · pairs with an unread value %d' % unread_pairs) if unread_pairs else ''))
        k = [r['id'] for r in sc if r['cell_killed'] == 'yes' and not (r['a503'].isdigit() and int(r['a503']) > 0)]
        ku = sum(r['cell_killed'] == 'UNREAD' for r in sc)
        L.append('%s prediction (iii): CELL-KILLED outside a declared 503 episode %d%s%s' % (
            m, len(k), (' [' + ' '.join(k) + ']') if k else '', (' · cells unread %d' % ku) if ku else ''))
    return L


def census(rows):
    """The census's block TWA lines (§TWA6: the O37 section is re-cut in the same commit as the RESULT). A cell of record is a SCORED cell;
    a condition's n is its scored cells. ADDENDUM 2: a cell not fired by 2026-11-30 00:00Z is unreached, and its condition is reported at
    the n it reached, so the line counts conditions at n = 3, at 0 < n < 3 and at n = 0, never 'complete'."""
    out, tc, tf, tn = [], 0, 0, 0
    for m, model, _ in MODELS:
        sc = [r for r in rows if r['model'] == m and r['scored'] == 'yes']
        per = [sum(1 for r in sc if r['problem'] == P and r['arm'] == a) for P in PROBLEMS for a in ARMS]
        full, zero = sum(v == 3 for v in per), sum(v == 0 for v in per)
        out.append('block TWA %s: %d conditions, %d at n = 3, %d at 0 < n < 3, %d at n = 0 · cells of record %d · LANDED %d · PASS %d · VOID %d · truncated (floors) %s' % (
            model, len(per), full, len(per) - full - zero, zero, len(sc), sum(r['done_reason'] == 'LANDED' for r in sc),
            sum(r['of_record'] == 'PASS' for r in sc), sum(r['of_record'].startswith('VOID') for r in sc), yes(sc, 'truncated')))
        tc, tf, tn = tc + len(per), tf + full, tn + len(sc)
    out.append('block TWA: WHT and NTT x statement, agy lane: %d conditions, %d at n = 3, cells of record %d' % (tc, tf, tn))
    return out


def render(rows):
    return '\t'.join(COLS) + '\n' + ''.join('\t'.join(str(r[c]) for c in COLS) + '\n' for r in rows)


def main():
    rows = table()
    if len(sys.argv) > 1 and sys.argv[1] == '--summary':
        print('\n'.join(summary(rows)))
    elif len(sys.argv) > 1 and sys.argv[1] == '--census':
        print('\n'.join(census(rows)))
    elif len(sys.argv) > 2 and sys.argv[1] == '--check-census':
        lines = {l.strip() for l in open(sys.argv[2]).read().splitlines()}
        C = census(rows)
        miss = [l for l in C if l not in lines]
        print('%d of %d census lines occur verbatim in %s' % (len(C) - len(miss), len(C), os.path.basename(sys.argv[2])))
        for l in miss:
            print('MISSING: ' + l)
        sys.exit(1 if miss else 0)
    elif len(sys.argv) > 1 and sys.argv[1] not in ('--check',):
        die('unknown argument %r (the modes: none, --summary, --check R, --census, --check-census F)' % sys.argv[1])
    elif len(sys.argv) > 2 and sys.argv[1] == '--check':
        lines = {l.strip() for l in open(sys.argv[2]).read().splitlines()}   # WHOLE lines: "... 1" never matches "... 10" (kent's LOW)
        S = summary(rows)
        miss = [l for l in S if l not in lines]
        print('%d of %d summary lines occur verbatim in %s' % (len(S) - len(miss), len(S), os.path.basename(sys.argv[2])))
        for l in miss:
            print('MISSING: ' + l)
        cp = os.path.join(HERE, 'cells.tsv')
        stale = not os.path.isfile(cp) or open(cp).read() != render(rows)
        print('cells.tsv %s the table printed now' % ('DIFFERS FROM' if stale else 'equals'))
        sys.exit(1 if miss or stale else 0)
    else:
        sys.stdout.write(render(rows))


if __name__ == '__main__':
    main()

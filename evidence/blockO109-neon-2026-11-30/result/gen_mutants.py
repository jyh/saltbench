"""gen_mutants.py (bench r253) — one mutant per GUARD CLAUSE of neon_cells_gen.py, each driven on the SAME inputs as the real run (the
dry-run cell_facts.json + extras.json + manifests beside it, and the hand's receipts under RUNS). A mutant is KILLED when its table or
summary differs from the real one or its rc does; SURVIVED otherwise. A survivor is either NOT EXERCISED by today's population (named
with the input it would need) or a hole. Each mutant's old text must occur exactly once (asserted), so a mutant cannot silently no-op."""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, 'neon_cells_gen.py')).read()
MUT = [
    ('G1 population: a copy row admitted', "if len(f) != 8 or f[7] != '-':", "if len(f) != 8:"),
    ('G1b population: count not checked', "if len(rows) != 48 or len({r['root'] for r in rows}) != 48:", "if False:"),
    ('G2 receipts: a disagreeing pair admitted', "            if not all(out[root].get(k) == rec.get(k) for k in", "            if False and all(out[root].get(k) == rec.get(k) for k in"),
    ('G3 G segments: controls keyed (no Neon-id filter)', "GSEG = re.compile(r'GBASE ((?:ncn|wcn)[a-z0-9]+) ", "GSEG = re.compile(r'GBASE (\\S+) "),
    ('G4 G segments: one search per line', "            for m in GSEG.finditer(l):", "            for m in ([GSEG.search(l)] if GSEG.search(l) else []):"),
    ('G5 G cross-check removed', "        if g and not g[0].endswith(' ' + str(r['g_verdict'])):", "        if False:"),
    ('G6 IN-FLIGHT read as ENDED', "        elif str(r['end1']) == 'UNREAD' or (x.get('aside') == 'yes' and str(r['end2']) == 'UNREAD'):", "        elif False:"),
    # r266: BETWEEN PHASES (phase 1 LANDED, phase 2 neither launched nor refused) read as ENDED; block cell 17 was there, live, at 00:07Z 12-03
    ('G6c BETWEEN PHASES read as ENDED', "        elif (x.get('aside') != 'yes' and x.get('p2_not_fired', 'UNREAD') in ('-', 'UNREAD')",
     "        elif False and (x.get('aside') != 'yes' and x.get('p2_not_fired', 'UNREAD') in ('-', 'UNREAD')"),
    ('G6d between phases: an UNREAD widen log read as ENDED', "x.get('p2_not_fired', 'UNREAD') in ('-', 'UNREAD')", "x.get('p2_not_fired', 'UNREAD') == '-'"),
    ('G6e between phases: a phase 1 that did not land read as ENDED', "        elif (x.get('aside') != 'yes' and",
     "        elif (str(r['end1']).split()[1:2] == ['LANDED'] and x.get('aside') != 'yes' and"),
    ('G7 phase-1 landing not required', "        elif not landed1:", "        elif False:"),
    ('G8 NOT FIRED ignored', "        elif nf not in ('-', 'UNREAD'):", "        elif False:"),
    ('G9 counted without reach', "        elif r['reach'] == 'yes':", "        elif True:"),
    ('G10 web: control not required for CLEAN', "('CLEAN' if w['run_command'] > 0 else 'UNMEASURED')", "'CLEAN'"),
    ('G11 end state: DIFFERS hidden', "        es = [r for r in en if r['end_state'] != 'EQUAL']", "        es = []"),
    ('G12 served model: phase 2 not checked', "r['p2_served_model'] not in (MODEL, 'NO-PHASE-2')]", "False]"),
    ('G13 probe: turn-file sentence not checked', "              or r['p1_turn_last'] != 'B' or r['p2_turn_last'] not in ('B', 'NO-PHASE-2')]", "]"),
    ('G14 at-P1: NOT-OWED read as owed', "r['atp1_reading'] = ('-' if r['atp1'] in ('NOT-OWED', 'NO-P1') else", "r['atp1_reading'] = ('-' if r['atp1'] in ('NO-P1',) else"),
    ('G15 receipt cell vs facts id not checked', "        if 'cell' in s and r['id'] not in ('UNREAD', s['cell']):", "        if False:"),
    # r254: the phase-2 T / wall SIGN lines (one mutant per guard clause of the new block)
    ('G16 sign: CTL-READ stays in comparisons', "        incmp = lambda r: (r['counted'] == 'yes' and r['flag'] != 'CTL-READ'", "        incmp = lambda r: (r['counted'] == 'yes'"),
    ('G17 sign: a phase-2 search stays in comparisons', "and not str(r['p2_web']).startswith('WEB-SERVED'))", ")"),
    ('G17b sign: a phase-1 search stays in comparisons', "and not str(r['p1_web']).startswith('WEB-SERVED') and not str(r['p2_web'])", "and not str(r['p2_web'])"),
    ('G18 sign: a pair with one side out is counted', "                    if None not in v.values() and m['plain'] and m['salt-diet']:", "                    if None not in v.values():"),
    ('G19 sign: an unread census still counts pairs', "'UNREAD' if unread else '%d of %d' % (sum(pairs), len(pairs))", "'%d of %d' % (sum(pairs), len(pairs))"),
    ('G20 sign: a tie counts as salt-diet > plain', "pairs.append(v['salt-diet'] > v['plain'])", "pairs.append(v['salt-diet'] >= v['plain'])"),
    ('G21 sign: a value printed for an uncounted cell', "cp = [r for r in bb if r['problem'] == prob and r['counted'] == 'yes']", "cp = [r for r in bb if r['problem'] == prob]"),
]


import glob, json, re
RUNS = os.path.expanduser('~/.fleet/executors/gemini.runs')
# r269: the generator's OWN receipt-dir regex, read from its source (asserted to occur once), so the stage discovers what it discovers
_m = re.findall(r"re\.match\(r'(\(tncn[^']*)', os\.path\.basename\(d\)\)", SRC)
assert len(_m) == 1, 'the generator\'s receipt-dir regex occurs %d times' % len(_m)
DISC = _m[0]


def run(dirp, *a):
    env = dict(os.environ, NEON_RUNS=os.path.join(dirp, 'runs'))
    p = subprocess.run([sys.executable, os.path.join(dirp, 'neon_cells_gen.py')] + list(a), capture_output=True, text=True, cwd=dirp, env=env)
    return p.returncode, p.stdout + p.stderr


def stage(src, plant=None):
    d = tempfile.mkdtemp(prefix='neonmut-')
    open(os.path.join(d, 'neon_cells_gen.py'), 'w').write(src)
    for n in ('cell_facts.json', 'extras.json'):
        shutil.copy(os.path.join(HERE, n), d)
    shutil.copytree(os.path.join(HERE, 'manifests'), os.path.join(d, 'manifests'))
    rr = os.path.join(d, 'runs')   # a COPY of the hand's receipts this generator reads, so a plant never touches the real ones
    # r269: EVERY receipt the generator DISCOVERS, by its own regex and its own G glob, never a typed list of dirs. r253's list named
    #   the two harvests that existed then (tncn-harvest, ncnluby-harvest); at CHAIN-END gemini's six ncnblk-harvest-* dirs and .out
    #   files joined the population, the staged "real" run no longer equalled the real run, and G9 SURVIVED on a population missing
    #   them. stage_is_real() below refuses that state.
    for sub in sorted(x for x in os.listdir(RUNS) if os.path.isdir(os.path.join(RUNS, x)) and re.match(DISC, x)):
        shutil.copytree(os.path.join(RUNS, sub), os.path.join(rr, sub))
    os.makedirs(os.path.join(rr, 'ncn-o109-2026-11-30'))
    for f in sorted(glob.glob(os.path.join(RUNS, 'ncn-o109-2026-11-30', '*harvest*.out'))):
        shutil.copy(f, os.path.join(rr, 'ncn-o109-2026-11-30'))
    if os.path.exists(os.path.join(HERE, 'ctl_census.tsv')):   # r269: the census beside the generator, as the real run reads it
        shutil.copy(os.path.join(HERE, 'ctl_census.tsv'), d)
    if plant:
        plant(d)
    return d


def edit(path, f):
    s = open(path).read(); t = f(s)
    assert t != s, 'PLANT NO-OP at ' + path
    open(path, 'w').write(t)


def jset(d, name, cid, **kv):
    p = os.path.join(d, name); rows = json.load(open(p)); hit = [r for r in rows if r.get('id') == cid]
    assert len(hit) == 1, 'PLANT: %s rows for %s in %s' % (len(hit), cid, name)
    for k, v in kv.items():
        hit[0][k] = v(hit[0][k]) if callable(v) else v
    json.dump(rows, open(p, 'w'))


def p_g1(d):  edit(os.path.join(d, 'manifests', 'NCN-all.tsv'), lambda s: re.sub(r'\t-\n', '\t/x/copy\n', s, count=1))
def p_g1b(d): edit(os.path.join(d, 'manifests', 'WCN-all.tsv'), lambda s: s[:s.rstrip('\n').rfind('\n') + 1])
def p_g2(d):
    src = os.path.join(d, 'runs', 'tncn-harvest', 'cells-ncn-luby-neon-salt-r1.p2.score.txt')
    os.makedirs(os.path.join(d, 'runs', 'ncnzz-harvest'))
    open(os.path.join(d, 'runs', 'ncnzz-harvest', os.path.basename(src)), 'w').write(open(src).read().replace(' PASS ', ' FAIL ', 1))
def p_g4(d):  edit(os.path.join(d, 'runs', 'ncn-o109-2026-11-30', 'ncnluby-harvest.out'),
                   lambda s: re.sub(r'(G-BASELINE ncnlbnp101 [^\n]*)\n(\s*AT-P1 ncnlbnp101)', r'\1 \2', s, count=1))
def p_g5(d):  jset(d, 'cell_facts.json', 'ncnlbnp101', g_verdict='NOT-ELIGIBLE')
def p_g6c(d):   # an ENDED two-phase cell rolled back to BETWEEN PHASES: phase 2 neither launched (no aside) nor refused, end2 unread
    jset(d, 'extras.json', 'ncnlbnp101', aside='no', p2_not_fired='-', p2_served_model='NO-PHASE-2', p2_probe_end='NO-PHASE-2',
         p2_turn_last='NO-PHASE-2', p2_web='NO-PHASE-2')
    jset(d, 'cell_facts.json', 'ncnlbnp101', end2='UNREAD')
def p_g6(d):   # r266: a cell IN phase 2 (aside present, end2 unread). r266's between-phases clause also catches a cell in phase 1,
    jset(d, 'cell_facts.json', 'ncnlbnp101', end2='UNREAD')   # which was G6's only shape on the real population, so G6 needs this plant
def p_g6d(d): p_g6c(d); jset(d, 'extras.json', 'ncnlbnp101', p2_not_fired='UNREAD')
def p_g6e(d): p_g6c(d); jset(d, 'cell_facts.json', 'ncnlbnp101', end1=lambda v: v.replace(' LANDED ', ' NOT-LANDED ', 1), p1_done_reason='WALL')
def p_g7(d):  jset(d, 'cell_facts.json', 'ncnlbnp201', end1=lambda v: v.replace(' LANDED ', ' NOT-LANDED ', 1), p1_done_reason='WALL')
def p_g10(d): jset(d, 'extras.json', 'ncnlbnp301', p2_web=lambda w: dict(w, run_command=0))
def p_g11(d): jset(d, 'extras.json', 'ncnlbns301', end_state='DIFFERS(1 1 solution.rs)')
def p_g12(d): jset(d, 'extras.json', 'ncnlbns201', p2_served_model='gemini-4-argon-high')
def p_g13(d): jset(d, 'extras.json', 'ncnlvnp101', p2_turn_last='OTHER')
def p_g15(d): edit(os.path.join(d, 'runs', 'ncnluby-harvest', 'cells-ncn-luby-neon-plain-r2.p2.score.txt'), lambda s: s.replace('ncnlbnp201 ', 'ncnlbnp299 ', 1))
LUBY = ['cells-ncn-luby-neon-%s-r%d' % (a, n) for n in (1, 2, 3) for a in ('plain', 'salt')]
def ctl_clean(d, read=()):   # a census of the six Luby roots: 0 reads each, except the roots named in read (2 reads of one ctl/ path)
    open(os.path.join(d, 'ctl_census.tsv'), 'w').write(''.join('%s\t%s\n' % (r, '2\t/x/ctl/env' if r in read else '0\t-') for r in LUBY))
def p_g16(d): ctl_clean(d, read=('cells-ncn-luby-neon-salt-r2',))
def p_g17(d): ctl_clean(d); jset(d, 'extras.json', 'ncnlbns201', p2_web=lambda w: dict(w, search_web=1))
def p_g17b(d): ctl_clean(d); jset(d, 'extras.json', 'ncnlbns201', p1_web=lambda w: dict(w, search_web=1))
def p_g20(d):   # a TIE: rep 1's salt-diet T set to rep 1's plain T, both read from the staged facts (never typed)
    ctl_clean(d); t = [r for r in json.load(open(os.path.join(d, 'cell_facts.json'))) if r.get('id') == 'ncnlbnp101']
    assert len(t) == 1 and isinstance(t[0]['T'], int), 'PLANT: no single int T for ncnlbnp101'
    jset(d, 'cell_facts.json', 'ncnlbns101', T=t[0]['T'])
INVARIANT = ('G4',)   # two Neon segments on ONE line: finditer reads both, as on two lines; one search per line loses the second
# r269: G9 (counted without reach) bound no cell on the FINAL population (every ended cell reaches; ncnlvns301 takes the NOT FIRED
#   branch first), so it SURVIVED there; G7's plant (a phase 1 that did not land, its phase 2 scored) is a cell counted without reach.
PLANT = {'G9': p_g7, 'G6': p_g6, 'G6c': p_g6c, 'G6d': p_g6d, 'G6e': p_g6e, 'G1': p_g1, 'G1b': p_g1b, 'G2': p_g2, 'G4': p_g4, 'G5': p_g5, 'G7': p_g7, 'G10': p_g10, 'G11': p_g11, 'G12': p_g12, 'G13': p_g13, 'G15': p_g15, 'G16': p_g16, 'G17': p_g17, 'G17b': p_g17b, 'G18': p_g16, 'G20': p_g20}


real = stage(SRC)
base = (run(real), run(real, '--summary'))
shutil.rmtree(real)
print('REAL: table rc=%d · summary rc=%d' % (base[0][0], base[1][0]))
# r269: THE STAGE IS THE REAL RUN, or nothing below means anything: the unmutated generator in place (the real RUNS) must print
#   byte-for-byte what it prints on the stage.
_live = tuple(subprocess.run([sys.executable, os.path.join(HERE, 'neon_cells_gen.py')] + a, capture_output=True, text=True, cwd=HERE,
              env={k: v for k, v in os.environ.items() if k != 'NEON_RUNS'}) for a in ([], ['--summary']))
_live = tuple((p.returncode, p.stdout + p.stderr) for p in _live)
if _live != base:
    print('BROKEN-STAGE: the staged real run differs from the generator run in place (table %s, summary %s); no mutant is read' % (
        'equal' if _live[0] == base[0] else 'DIFFERS', 'equal' if _live[1] == base[1] else 'DIFFERS')); sys.exit(3)
print('STAGE == REAL: the staged run is byte-equal to the generator in place (table and summary)')
killed = 0
for name, old, new in MUT:
    n = SRC.count(old)
    if n != 1:
        print('%-50s BROKEN-MUTANT (old text occurs %d times)' % (name, n)); continue
    pl = PLANT.get(name.split()[0])
    ref = base
    if pl:   # the REAL generator on the plant must SEE it (differ from the clean run), or the plant is broken
        d = stage(SRC, pl); ref = (run(d), run(d, '--summary')); shutil.rmtree(d)
        inv = name.split()[0] in INVARIANT   # an INVARIANCE plant: the real generator must read it EXACTLY as the clean run
        if (ref == base) != inv:
            print('%-50s BROKEN-PLANT (%s)' % (name, 'the real generator moved on an invariance plant' if inv else 'the real generator does not see it')); continue
    d = stage(SRC.replace(old, new), pl)
    got = (run(d), run(d, '--summary'))
    shutil.rmtree(d)
    k = got != ref
    killed += k
    how = ('' if not k else (' (rc %d/%d)' % (got[0][0], got[1][0]) if (got[0][0], got[1][0]) != (ref[0][0], ref[1][0]) else ' (output differs)'))
    print('%-50s %s%s%s' % (name, 'KILLED' if k else 'SURVIVED', how, ' on its plant (real rc %d/%d)' % (ref[0][0], ref[1][0]) if pl else ' on the real population'))
print('KILLED %d of %d' % (killed, len(MUT)))

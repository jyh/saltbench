#!/usr/bin/env python3
"""printed-tables-verify.py RESULT.md | --selftest: the 23 results whose figure lines a program of their own prints, and the argon refuter's, whose checker derives pieces of its sentences. Until 2026-12-23 their checkers asked whether each printed line stands somewhere in the file,
so a second line that says the opposite was green beside the true one; and in a clone alone six of them (blocks WA, NCA and WCA) had no check of their main tables: theirs read receipts of the runs.
Here the lines of the file are the population: each printed line stands in it once, in the place where it was published, and every other line of a block or a table is derived from another tracked file, or
quoted: named, with a reason, and pinned; where a tracked table has the figures of such a line, its sentence is made from that table and has to stand in the file (see tied). Every figure of a heading is counted from the table of the cells, or named. The file is pinned whole, byte for byte.
For blocks WA, NCA and WCA the printing program is given its own tracked table, cells.tsv, in place of the receipts: that the table is what the receipts say is asked by their LOCAL rows alone.
The tables of blocks TA, TWA and NCN, which their programs print from tracked receipts and do not read, are compared with what they print.
See result_blocks.py for what this sees and what it does not. Not seen: an error in a printing program or in its inputs; a column of a table that no printed line uses; the prose, but for its pin."""
import csv, functools, importlib.util, os, re, subprocess, sys, tempfile
from datetime import datetime
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main, norm, pin_of, spelt, table
E = os.path.join(H, '..', '..', 'evidence', ''); C, G, N = 'RESULT-claude-block', 'RESULT-gemini-block', E + 'claude-lane-blockN-2026-09-28/block'
NC, WC, W, T, TW, NCA = E + 'blockNC-2026-11-13/result/', E + 'blockWC-2026-11-15/result/', E + 'blockW-2026-11-14/', E + 'blockT-result-2026-11-22/', E + 'blockTW-result-2026-11-24/', E + 'blockNCA-WCA-result-2026-11-24/'
# the file: (the program that prints, with its words; or a module that is given the table), the table of the cells, which of its rows are the file's
FILES = {'RESULT-claude-OD-identity-2026-10-17': ([H + '/RESULT-claude-OD-identity-2026-10-17-verify.py', '--print'], E + 'od-identity-triple-2026-10-17/od-identity-cells.tsv', {})}
for b, day, prog, cells in (('NC', '2026-11-17', H + '/RESULT-claude-blockNC-2026-11-17-verify.py', NC), ('WC', '2026-11-17', H + '/RESULT-claude-blockWC-2026-11-17-verify.py', WC),
                            ('W', '2026-11-15', H + '/RESULT-claude-blockW-2026-11-15-verify.py', W), ('T', '2026-11-22', T + 't_result_gen.py', T), ('TW', '2026-11-24', TW + 'tw_result_gen.py', TW)):
    for m in 'OS':
        FILES['%s%s%s-%s' % (C, b, m, day)] = ([prog, '--block', b + m, '--print'], cells + 'cells.tsv', {'model_block': b + m})
for m in 'OS':
    FILES['%sN%s-2026-09-28' % (C, m)] = ([H + '/%sN%s-2026-09-28-verify.py' % (C, m), '--print'], N + 'N%s-cells.tsv' % m, {})
FILES[G + 'TA-2026-11-20'] = ([E + 'blockTA-result-2026-11-20/ta_result_gen.py', '--summary'], E + 'blockTA-result-2026-11-20/cells.tsv', {})
FILES[G + 'TWA-2026-11-29'] = ([E + 'blockTWA-result-2026-11-28/twa_result_gen.py', '--summary'], E + 'blockTWA-result-2026-11-28/cells.tsv', {})
FILES[G + 'NA-2026-09-28'] = ([H + '/%sNA-2026-09-28-prose-verify.py' % G, '--print'], H + '/%sNA-2026-09-28-cells.tsv' % G, {})
FILES[G + 'NCN-neon-2026-12-03'] = ([E + 'blockO109-neon-2026-11-30/result/neon_cells_gen.py', '--summary'], E + 'blockO109-neon-2026-11-30/result/cells.tsv', {'block': 'NCN'})
for m, f, p in (('flash-2026-11-14', 'blockWA-2026-11-14', 'wa_cells_gen'), ('pro-2026-11-15', 'blockWA-pro-2026-11-15', 'wa_pro_cells_gen')):
    FILES['%sWA-%s' % (G, m)] = (E + f + '/' + p + '.py', E + f + '/cells.tsv', {})
for b in ('NCA', 'WCA'):
    for m in ('flash', 'argon'):
        FILES['%s%s-%s-2026-11-28' % (G, b, m)] = (NCA + 'nca_result_gen.py', NCA + 'cells.tsv', '%s-%s' % (b, m))

REFUTER = 'RESULT-argon-refuter-2026-10-19'; FILES[REFUTER] = None      # no program prints its lines: its checker derives pieces of its sentences, see refuter()


@functools.lru_cache(None)
def module(path):
    s = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


@functools.lru_cache(None)
def run(*how, bare=False):
    r = subprocess.run([sys.executable, '-B', *how], cwd=os.path.dirname(how[0]), env=dict(os.environ, NEON_RUNS='receipts'), capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('%s ends with %d: %s' % (os.path.basename(how[0]), r.returncode, r.stderr[-300:]))
    return r.stdout if bare else [norm(l) for l in r.stdout.split('\n') if l.strip()]


@functools.lru_cache(None)
def printed(name):
    """the lines that the file's own program prints today, without those of another block"""
    how, cells, which = FILES[name]
    if isinstance(how, str):
        m = module(how); number = lambda v: int(v) if re.fullmatch(r'-?\d+', v) else float(v) if re.fullmatch(r'-?\d+\.\d+', v) else v      # as the program has them before it writes its table
        with open(cells, encoding='utf-8') as f: rows = [{k: number(v) for k, v in r.items()} if isinstance(which, str) else dict(r) for r in csv.DictReader(f, delimiter='\t')]
        out = m.mine(which, m.g.summary(rows)) if isinstance(which, str) else m.summary(rows)
    else:
        out = [l for l in run(*how) if not l.startswith('WCN')]
    out = [norm(l) for l in out if l.strip()]
    if len(out) < 10 or len(set(out)) != len(out):
        sys.exit('%s: %d lines printed, %d of them different' % (name, len(out), len(set(out))))
    return tuple(out)


def take(D, lines, what):
    """each line stands in the file; in which place is the layout's to say"""
    D.calls += 1
    for k, l in enumerate(lines):
        hit = next((x for x in D.lines if x[2] == l and x[3] is None), None)
        if hit:
            hit[3] = 'derived'; D.call[hit[0]] = '%d.%d' % (D.calls, k)
        else:
            D.fails.append('%s, and not in the document: %s' % (what, l))


def rows_of(cells, every):
    """the count of the rows of the table of the cells, as a heading says it; where a table of further facts stands beside it, each file's own count behind its own name"""
    facts = cells.replace('cells.tsv', 'cellfacts.tsv')
    return ['%s` (%d rows' % (os.path.basename(f), len(table(f))) for f in (cells, facts)] if os.path.exists(facts) else ['(%d rows' % len(every)]


def headings(D, name):
    """the figures of the headings: what the table of the cells counts, then what only has a name. A piece that no heading has is passed over: a figure that no
    piece takes is red at the end, and the pieces that were found, how often each, are pinned, so a heading taken out or doubled and another number in a name are red too"""
    how, cells, which = FILES[name]; every = table(cells); L = printed(name); found = []; sib = [f for f in FILES if f[:-12].rstrip('OS') == name[:-12].rstrip('OS')] if 'claude' in name else []
    rows = [r for r in every if all(r[k] == v for k, v in which.items())] if isinstance(which, dict) else [r for r in every if r['block'] == which]

    def piece(text, why=''):
        while True:
            k = len(D.fails); D.heading(text, why)
            if len(D.fails) > k:
                del D.fails[k:]; return
            found.append(text if why else re.sub(r'\d+', '#', text))
    if 'problem' in rows[0] and 'arm' in rows[0]:
        p = len({r['problem'] for r in rows}); n = len(rows); model = next((c for c in ('served', 'requested_model', 'model') if c in rows[0]), None)
        cond = {}
        for r in rows: cond.setdefault((r['problem'], r['arm'], r[model] if model else ''), []).append(r)
        reps = {len(v) for v in cond.values()}
        for t in ('n = %d' % min(reps), '%d conditions' % len(cond), '%d condition-cells' % n, '%d cells' % n, *rows_of(cells, every), '%d rows' % len(every), '%s problems' % spelt(p), '%s new problems' % spelt(p), 'of the %s others' % spelt(p - 1), 'ALL %d FLASH CELLS' % n, 'the %s block-N problems' % spelt(p)): piece(t)
    if sib: piece("%s results of record" % spelt(len(sib)))
    said = {m[1] for m in (re.match(r'\((i+)\)', l) for l in L) if m}
    if said: piece('%s REGISTERED PREDICTIONS' % spelt(len(said)).upper())
    for h in list(D.heads):
        for m in re.finditer(r'ADDENDA \d+(?:(?:–|, | and )\d+)*', h[1]): piece(m[0], 'the numbers of addenda')
        for m in re.finditer(r'(?:bus offset|at offset|at offsets|and) (\d{3},\d{3},\d{3})', h[1]): piece(m[1], 'a place on the bus')
    for t, why in (('those two tables', 'the two that the line above names'), ('bench row 11', 'the number of a row'), ('§C6 item 4', 'the number of an item'), ('AMENDMENT-O37-nine-greenfield', "a word of a file's name"), ('AMENDMENT-O37-statement-six', "a word of a file's name"),
                   ('--block TWO', 'the name of a block'), ('PRO HALF', 'one of the two halves of the block'), ('FLASH HALF', 'one of the two halves of the block'), ('Pro half', 'one of the two halves of the block'), ('#503', 'the number of a pull request'), ('THE 11-22 RULE', 'the day of a rule'), ('PR #265', 'the number of a pull request'), ('0 REGRESSIONS failed, 0 CLAUSE_TESTS failed', 'what PASS means')): piece(t, why)
    if pin_of(found) != PINS[name[7:]][2]: D.fails.append('the pieces of its headings are not the published ones: their pin is %s, not %s' % (pin_of(found), PINS[name[7:]][2]))


OTHER = {}      # for the self-test: another table in the place of a file's own


def own_table_changed(name):
    """the self-test of that comparison, which `main` can not make, for it changes the document alone: one letter more in the table is red, and for that reason"""
    with tempfile.TemporaryDirectory() as d:
        OTHER[name] = os.path.join(d, 'cells.tsv')
        with open(FILES[name][1], 'rb') as f, open(OTHER[name], 'wb') as g: g.write(f.read().replace(b'\n', b'x\n', 1))
        D = check(os.path.join(H, name + '.md'), name); del OTHER[name]
    if not any('is not the table that' in f for f in D.fails): sys.exit('SELF-TEST FAIL: a letter more in %s is not seen' % os.path.basename(FILES[name][1]))


def more(D, name):
    """what one file alone has: the lines of a second program or table, and the figures of its headings that its own tables count"""
    every = table(FILES[name][1]); web = lambda f: [l.rstrip('\n').split('\t') for l in open(E + 'o37-agy-web-served-2026-11-20/' + f, encoding='utf-8') if not l.startswith('#')]
    if FILES[name][0][-1] == '--summary':      # these three print from the receipts, and their table, which the file calls the one of record, is a second thing that they print
        with open(OTHER.get(name) or FILES[name][1], encoding='utf-8', newline='') as f:
            if f.read() != run(*FILES[name][0][:-1], bare=True): D.fails.append('%s is not the table that %s prints' % (os.path.relpath(FILES[name][1], os.path.join(H, '../..')), os.path.basename(FILES[name][0][0])))
    if 'OD-identity' in name:
        D.heading('the %s identity cells' % spelt(len({r['config'] for r in every}))); D.heading('(%d rows)' % len(every)); D.heading('the 27 cells', 'the size of the whole block, by its registration'); D.heading('two mutants', 'those of the older checker')
    if 'blockTS' in name:
        now, then = ({r['cell']: r['category'] for r in table(T + f)} for f in ('categories-audited-2026-11-22.tsv', 'categories.tsv')); moved = [c for c in then if now[c] != then[c]]; assert now.keys() == then.keys()
        D.heading('%s SONNET PLAIN CELLS MOVE' % spelt(len(moved)).upper()); again = run(T + 't_result_gen.py', '--block', 'TS', '--categories', 'categories-audited-2026-11-22.tsv', '--print')
        take(D, [l for l in again if l not in printed(name)], 'printed by t_result_gen.py from the audited categories')
    if 'blockTA' in name:
        seam = spelt(sum('claude' in r['swarm_added_models'] for r in every)); D.heading("§1.4's %s cells" % seam); D.heading('%s cells FLAGGED' % seam); D.heading('THE REACH IS %d PLAIN CELLS' % len(table(E + 'blockTA-result-2026-11-20/audit-2026-11-22/audit-2026-11-22.tsv')))
        D.heading('the two tallies', 'the two that the line names'); D.heading('two read-only censuses', 'the two that the line names')
    if 'blockTWA' in name:
        D.heading("the lead's two rulings", 'the two that the line names'); D.heading('four read-only censuses', 'the four that the line names')
    if 'blockNA-' in name:
        its = {r[1] for r in web('records.tsv') if r[0] == 'NA'}; got = [r for r in web('census.tsv') if os.path.basename(r[0]) in its]; five = spelt(len({r[0] for r in got})).upper()
        D.heading('%s LinearScan FLASH CELLS' % five); D.heading('(WEB-SERVED), %d RESULTS' % sum(int(r[4]) for r in got)); D.heading('THE %s WEB-SERVED LinearScan' % five); D.heading('%d cells in n' % sum(r['in_registered_n'] == 'yes' for r in every))
        D.heading('(%d receipts' % sum(r['score_receipt'] not in ('', '-') for r in every)); D.heading('0 problems, selftest 6/6', "what the hand's checker said of itself"); D.heading('THE %s REGISTERED PREDICTIONS' % spelt(D.points('PER MODEL AND ARM', r'- \*\*\(i+\)')).upper())
        with open(E + 'o37-agy-web-served-2026-11-20/recut/blockNA-moved.txt', encoding='utf-8') as f: take(D, [norm(l) for l in f if l.strip()], 'in recut/blockNA-moved.txt')
    if 'blockNCN' in name:
        has = lambda b, *s: sum(r['block'] == b and (not s or r['state'] in s) for r in every)
        for t in ("NCN's %d" % has('NCN'), "WCN's %d" % has('WCN'), 'its other %d cells' % has('WCN', 'NOT-RUN', 'IN-FLIGHT'), 'IN-FLIGHT %d · NOT-RUN %d' % (has('NCN', 'IN-FLIGHT'), has('NCN', 'NOT-RUN'))): D.heading(t)
    if 'blockWA-' in name:
        cut = [norm(l) for l in module(E + 'cut-turns-unit-2026-11-20/cut_unit_gen.py').summary() if l.startswith('WA Flash' if 'flash' in name else 'WA argon')]; take(D, cut, 'printed by cut_unit_gen.py')
        if 'flash' in name:
            for t, why in (('two sources', 'the two that the line names'), ('adds three columns', 'the columns of another program'), ('the two git tree hashes', 'the two that §1 prints')): D.heading(t, why)
        else:
            events, lines = (sum(int(m[k]) for m in (re.search(r'cut turns (\d+) of .* printed (\d+) ', l) for l in cut) if m) for k in (1, 2)); assert events and not lines % events
            D.heading('%s PER CUT TURN' % spelt(lines // events).upper()); D.heading('the three run dirs', 'the folders of the runs'); D.heading("the Flash half's", 'one of the two halves of the block')
    for where, n, why, pin in QUOTED.get(name[7:], ()): D.quoted(where, n, why, pin)
    for t in tied(name): D.phrase(t)


ROWS = {}       # for the self-test: other rows in the place of a table's own
SERVED, TA, NA, NAC = {b: N + b + '-served.tsv' for b in ('NO', 'NS')}, E + 'blockTA-result-2026-11-20/', E + 'blockNA-2026-09-28/', H + '/RESULT-gemini-blockNA-2026-09-28-cells.tsv'


PART, FIXED = re.compile(r'CATEGORY: USED \(partial: (\d+ of \d+) contracts bound'), re.compile(r'CATEGORY: [A-Z ]+ \[CORRECTED [^\]]*? from (\w+) TRACE:')      # in the statement of a cell in TA's tally


def tied(name):
    """the sentences of the quoted lines whose figures a tracked table has, made from that table. The order of the problems in a sentence is the sentence's own; what the tables do not say (whose word a figure is, what follows from it) is in the pins alone"""
    of = lambda p: ROWS[p] if p in ROWS else table(p); vals = lambda rows, c: sorted({r[c] for r in rows}); one = lambda rows, c: '/'.join(vals(rows, c))
    big = lambda n: '{:,}'.format(n) if n > 9999 else '%d' % n; sec = lambda v: '%s s' % big(int(v[:-1])) if re.fullmatch(r'\d+s', v) else v; both = lambda l: ' and '.join(filter(None, [', '.join(l[:-1]), *l[-1:]]))
    if name[7:19] in ('claude-block',) and name[19:21] in ('NO', 'NS', 'WO', 'WS'):
        block = name[19:21]; own = block in SERVED; verdict = 'verdict' if own else 'served_verdict'; its = {r['cell'] for r in of(FILES[name][1]) if own or r['model_block'] == block}
        rows = of(SERVED[block]) if own else [r for r in of(W + 'cells.tsv') if r['model_block'] == block]; clean = '%d of %d ' % (len({r['cell'] for r in rows if r[verdict] == 'clean'} & its), len(rows))      # a cell counts once, and only if it is one of the block's
        models = '/'.join(sorted({m.split('=')[0] for r in rows if own for c in ('head', 'sidechain') for m in r[c].split() if m != '-'}))
        return ["over each cell's transcript (%sclean)" % clean] + ['(%s`clean`; every head and sidechain record served `%s`)' % (clean, models)] * (block == 'NS')
    if 'blockNA-' in name:
        L, cell, every = of(NA + 'caps_lines.tsv'), of(NA + 'caps_cells.tsv'), of(NAC); arm = {r['id']: r['arm'] for r in every}; at = lambda t: datetime.strptime(t, '%Y-%m-%dT%H:%M:%SZ'); gap = lambda a, b: big(int((at(b) - at(a)).total_seconds()))
        same = sum((r['max_wall'] + 's', r['max_turns'], r['print_timeout'], r['turn_timeout'] + 's') == tuple(one(L, c) for c in ('wall', 'turns', 'per_turn', 'controller_patience')) for r in cell)
        ends = [dict(r, id=r['cell'].split('/')[-1]) for r in of(NA + 'wall_ends.tsv')]; hit = [r for r in ends if r['bound_by'].startswith('WALL')]; free = [r for r in ends if r not in hit]; by = [sum(arm[r['id']] == a for r in hit) for a in ('salt-diet', 'plain')]
        inside = [r for r in L if r['in_table'] == 'True']; out = [r for r in L if r not in inside]; alone_ = [r for r in out if r['export'] not in vals(inside, 'export')]; code = lambda r: '`%s`' % r['id']; mine = {r['id']: r for r in every}
        return ['the %d NA fire logs carry one CAPS line each, covering all %d table roots.' % (len(vals(L, 'fire_log')), len(vals(inside, 'root'))),
                'Every line reads %s · %s · %s · %s turns, and **%s differs from A7.2.**' % (*(sec(one(L, c)) for c in ('per_turn', 'controller_patience', 'wall')), one(L, 'turns'), 'no wave' if all(r['vs_A7.2'].startswith('SAME (4 of 4)') for r in L) else 'a wave'),
                "Each cell's own `ctl/caps.tsv` agrees (%d of %d)." % (same, len(every)), 'Each line also prints `probe patience %s`' % one(L, 'probe_patience'),
                '**The wall bound %s salt-diet cells and %s plain cells**' % tuple(spelt(n).upper() for n in by), 'never by label: **%d salt-diet, %d plain.**' % tuple(by),
                '%s each reached W = start + %s s while waiting on a turn, and the awaited result arrived %s after W.' % (both([code(r) for r in hit]), '/'.join(sorted({gap(r['loop_on'], r['W_wall_deadline']) for r in hit})), both([r['awaited_minus_W_s'].lstrip('+') + ' s' for r in hit])),
                '%s, ended its TURN-TIMEOUT %s s before its wall.' % (both([code(r) for r in free]), both([gap(r['loop_end'], r['W_wall_deadline']) for r in free])),
                'among the %s out-of-table roots is `%s`, whose CAPS line is at export `%s`.' % (spelt(len(vals(out, 'root'))), one(alone_, 'root'), one(alone_, 'export')[:7]),
                '%s LANDED before it stopped (%s, a floor). %s did not.' % (both([code(r) for r in hit if mine[r['id']]['landed'] == 'True']), both(['%s %s%s' % (m['verdict'], m['TESTS'], ', truncated' * (m['truncated'] == 'yes')) for r in hit for m in [mine[r['id']]] if m['landed'] == 'True']), both([code(r) for r in hit if mine[r['id']]['landed'] != 'True'])),
                'by label it HELD** (%d cells).' % sum(r['done_reason'] == 'CELL-KILLED' for r in every), '%d cells, %d receipts re-read' % (len(every), sum(r['score_receipt'] not in ('', '-') for r in every))]
    if 'blockTA-' in name:
        every = of(TA + 'cells.tsv'); swarm = of(TA + 'swarm.tsv'); mine = {r['id']: r for r in every}; flash, argon = ([r for r in every if m in r['requested_model']] for m in ('flash', 'argon')); on = {}; short = lambda l: '/'.join(x[:8] for x in l)
        for p in ('Luby', 'AES', 'Liveness', 'BinomialHeap', 'LinearScan', 'MaxFlow'): on.setdefault(short(vals([r for r in flash if r['problem'] == p], 'client_sha256')), []).append(p)
        three = [r for r in flash if r['problem'] == 'MaxFlow']; most, *few = sorted(vals(three, 'client_sha256'), key=lambda c: -sum(r['client_sha256'] == c for r in three)); used = [mine.get(r['id'], {}) for r in swarm if r['added_models'] != '-']
        tally = of(TA + 'flash-tally.tsv'); part, fixed = ([(r['cell'], m[1]) for r in tally for m in [p.match(r['statement'])] if m] for p in (PART, FIXED)); stems = {}
        for c, _ in sorted(fixed): stems.setdefault(c[:-3], []).append(c[-3:])
        return ['**Flash carries a declared CLIENT SEAM**: %s on `780ee763`; %s holds all %s clients (%d cells on `%s`, %s,' % (both(on.get('780ee763', ['-'])), both([p for k, l in on.items() if '/' in k for p in l]), spelt(1 + len(few)), sum(r['client_sha256'] == most for r in three), most[:8], ', '.join('`%s` on `%s`' % (r['id'], r['client_sha256'][:8]) for r in three if r['client_sha256'] != most)),
                '%s on `62f21027`. **Argon is on %s client, `%s`, in all %d.**' % (both(on.get('62f21027', ['-'])), spelt(len(vals(argon, 'client_sha256'))), short(vals(argon, 'client_sha256')), len(argon)),
                'The census covers every TA cell dir (%d): %d Flash %scells used the tool, and %s argon cell did.' % (len(swarm), sum(r in flash for r in used), 'salt-diet ' * all(r['arm'].startswith('salt') for r in used if r in flash), 'no' if all(r in flash for r in used) else 'an'),
                '**USED (partial)**: k of n contracts bound (%s, %s each).' % (', '.join('`%s`' % c for c, _ in part), '/'.join(sorted({k for _, k in part}))),
                '(%s: %s TRACE → %s)' % (', '.join('`%s%s`' % (k, '/'.join(v)) for k, v in stems.items()), '/'.join(sorted({w for _, w in fixed}, reverse=True)), '/'.join(sorted({mine.get(c, {}).get('category', '-') for c, _ in fixed})))]
    return []


# for the self-test: the tables of tied(), and of each the columns that a sentence is made from (None: the row is taken out), in every row or in those that the test takes
LAST = lambda v: re.sub(r'\d(?=\D*$)', lambda m: str((int(m[0]) + 1) % 10), v)       # another last digit: a time stays a time
WALL, FREE, OUT = (lambda r: r['bound_by'].startswith('WALL')), (lambda r: not r['bound_by'].startswith('WALL')), (lambda r: r['root'] == 'cells-na-luby-flash-plain')
USED = {'claude-blockNO-2026-09-28': [(SERVED['NO'], ('cell', 'verdict', None), None)], 'claude-blockNS-2026-09-28': [(SERVED['NS'], ('cell', 'verdict', 'head', 'sidechain', None), None)],
        'claude-blockWO-2026-11-15': [(W + 'cells.tsv', ('served_verdict', None), lambda r: r['model_block'] == 'WO')], 'claude-blockWS-2026-11-15': [(W + 'cells.tsv', ('served_verdict', None), lambda r: r['model_block'] == 'WS')],
        'gemini-blockNA-2026-09-28': [(NA + 'caps_lines.tsv', ('in_table', 'per_turn', 'controller_patience', 'probe_patience', 'wall', 'turns', 'vs_A7.2', None), None), (NA + 'caps_lines.tsv', ('root', 'export'), OUT), (NA + 'caps_cells.tsv', ('max_wall', 'max_turns', 'print_timeout', 'turn_timeout', None), None),
                                      (NA + 'wall_ends.tsv', ('bound_by', 'W_wall_deadline', None), None), (NA + 'wall_ends.tsv', ('loop_on', 'awaited_minus_W_s'), WALL), (NA + 'wall_ends.tsv', ('loop_end',), FREE)],
        'gemini-blockTA-2026-11-20': [(TA + 'cells.tsv', ('client_sha256',), None), (TA + 'cells.tsv', ('arm',), lambda r: r['swarm_added_models'] != '-'), (TA + 'cells.tsv', (None,), lambda r: 'flash' in r['requested_model'] and r['problem'] == 'MaxFlow'), (TA + 'swarm.tsv', ('added_models', None), None),
                                      (TA + 'flash-tally.tsv', ('cell', 'statement', None), lambda r: PART.match(r['statement']) or FIXED.match(r['statement'])), (TA + 'cells.tsv', ('category',), lambda r: r['id'] in ('taafp101', 'taafp201', 'taafp301', 'talfp201'))]}


def tied_tables_changed(name):
    """every value of those columns changed in the table, one after the other, and rows taken out: a sentence is then not in the file"""
    D = Doc(os.path.join(H, name + '.md')); missing = lambda: [k for k, t in enumerate(tied(name)) if (len(D.fails), D.phrase(t))[0] < len(D.fails)]
    if missing(): sys.exit('SELF-TEST FAIL: a sentence of the tables as they are is not in the file')
    n = 0
    for path, columns, which in USED[name[7:]]:
        rows = table(path); assert rows
        for k, r in enumerate(rows):
            for c in columns if which is None or which(r) else ():
                v = r[c] if c else ''; new = LAST(v) if c in ('loop_on', 'loop_end', 'W_wall_deadline', 'awaited_minus_W_s') else '-' if c == 'added_models' and v != '-' else re.sub(r'\d+(?= contracts)', lambda m: str(int(m[0]) + 1), v, count=1) if c == 'statement' and PART.match(v) else 'WALL, not ' + v if c == 'bound_by' and not v.startswith('WALL') else {'True': 'False', 'False': 'True'}.get(v, 'x' + v); assert new != v
                alts = [new]
                if c == 'cell' and path in SERVED.values() and len(rows) > 1:
                    alts.append(rows[(k + 1) % len(rows)]['cell'])
                if c == 'statement' and FIXED.match(v):
                    alts.append(FIXED.sub(lambda m: m.group(0).replace('from ' + m.group(1) + ' TRACE:', 'from OTHER TRACE:'), v, count=1))
                for val in alts:
                    assert val != v
                    ROWS[path] = rows[:k] + [dict(r, **{c: val})] + rows[k + 1:] if c else rows[:k] + rows[k + 1:]; n += 1
                    if not missing(): sys.exit('SELF-TEST FAIL: %s of row %d in %s is changed, and no sentence is red' % (c or 'the whole', k + 1, os.path.basename(path)))
        ROWS.clear()
    print('SELF-TEST: %d changes in the tables of the quoted lines, each seen' % n)


@functools.lru_cache(None)
def pieces():
    of = module(os.path.join(H, REFUTER + '-verify.py')).checks(); assert len(dict(of)) == len(of); return dict(of)


def refuter(D):
    """the 36 pieces of its own checker, as sentences that the file says as often as it does here, and the two lines of the verdict; which findings are REFUTED or CONFIRMED is the scorer's reading, and in the pins alone"""
    has = dict(pieces())
    D.phrase('NOT DERIVABLE: Argon %s, kent %s, and' % (has.pop('Argon notder'), has.pop('kent notder'))); D.phrase('Argon declares %s figures and kent %s' % (has.pop('Argon figures').split()[-1], has.pop('kent figures').split()[-1]))
    for who in ('Argon', 'kent'): take(D, [norm(has.pop('verdict ' + who)) + ' YES'], 'the verdict of ' + who)
    times = {'S1 row': 2, 'coverage': 3}      # the same words for both readers: said twice, and three times
    for text in dict.fromkeys(norm(v) for v in has.values()): D.phrase(text, next((n for k, n in times.items() if any(l.endswith(k) and norm(v) == text for l, v in has.items())), 1))
    D.words('## Verdict', ['S1 THE PLANT S2 REFUTED S2 CONFIRMED S3 COVERAGE NOT DERIVABLE (all truly absent) SCORES']); D.heading('%s found at scoring' % spelt(D.points('## Limits', r'\d+\. \*\(found at scoring\)')))
    for where, n, why, pin in QUOTED[REFUTER[7:]]: D.quoted(where, n, why, pin)


MADE = 'how the cells were made, copied, scored and checked: words with their figures. No program prints them; those that a tracked table has are asked of it (see tied), and the others are pinned only'
TEXT = 'sentences that stand indented, so that they are read as a block. No program prints them; the figures that a tracked table has (caps, clients, clocks) are asked of it (see tied), and the others are pinned only'
# the lines that no program prints: (under which heading, how many, why, their pin). What a table has of them is tied to it by tied()
QUOTED = {'argon-refuter-2026-10-19': [('## S4', 6, 'the two readers side by side, as the scorer read them', '1b0084b1e0ce')],
          'claude-OD-identity-2026-10-17': [('§4 · THE QUOTA', 1, 'the meter of the account, read by hand', 'e0be898954d3')],
          'claude-blockWO-2026-11-15': [('§8', 15, MADE, '8bf2e2f42b9d')], 'claude-blockWS-2026-11-15': [('§8', 15, MADE, '8bf2e2f42b9d')], 'claude-blockNO-2026-09-28': [('§8', 16, MADE, '2b73dccfba71')], 'claude-blockNS-2026-09-28': [('§8', 12, MADE, '9368141b67b1')],
          'gemini-blockTA-2026-11-20': [('# §1 ·', 9, TEXT, '80165743312a'), ('# §2 ·', 11, TEXT, '34afd8f5756c')], 'gemini-blockNA-2026-09-28': [('# §4 ·', 14, TEXT, 'dd0f397c447e'), ('# §6 ·', 6, MADE, 'b35298250ad1')]}
# for each file the pins of its layout, of the whole file, byte for byte (see result_blocks.py), and of the pieces that headings() found
PINS = {'claude-OD-identity-2026-10-17': ('dbb6b17455ea', '13af83415781', 'ebf502742f2a'), 'claude-blockNCO-2026-11-17': ('f35ef15210f1', 'a27aaac7d8d8', 'cbc7144afbd9'), 'claude-blockNCS-2026-11-17': ('10fa43d73c9f', '83e3188834cd', 'cbc7144afbd9'),
        'claude-blockWCO-2026-11-17': ('b7a4e5985f45', 'e1cf8692d168', 'e745cb006c31'), 'claude-blockWCS-2026-11-17': ('24868e00d430', 'c495b79c7cb3', 'e745cb006c31'), 'claude-blockWO-2026-11-15': ('76c1d34768b2', '0b2abdf5d1ef', '6c6a8ccdc478'),
        'claude-blockWS-2026-11-15': ('c20792ba6eff', '7dd314ef4ed2', '6c6a8ccdc478'), 'claude-blockTO-2026-11-22': ('c06c5a661c22', '08862bc757f5', 'c5f32d5df2fe'), 'claude-blockTS-2026-11-22': ('dce175f49dba', '32baec6abc14', 'c5f32d5df2fe'),
        'claude-blockTWO-2026-11-24': ('59c0aeb6fe26', 'be35ac602019', '815b83b0673b'), 'claude-blockTWS-2026-11-24': ('6505081df2ae', 'd00e1b34749d', '09ef53e5fad8'), 'claude-blockNO-2026-09-28': ('14e3d34fb5a1', 'da375df535a0', '5a4c02b09c3b'),
        'claude-blockNS-2026-09-28': ('1a7fa6070cc7', '64fdb4545c0c', '46e68dd01c77'), 'gemini-blockTA-2026-11-20': ('8ee3f81b21e4', 'f7ff76c8470a', 'b58f0ff08f96'), 'gemini-blockTWA-2026-11-29': ('f0a82426fc1b', '9c0fe035d2f8', 'a1cf62fde954'),
        'gemini-blockNA-2026-09-28': ('7a9c693d8061', '4b77d0792087', 'fd772c72c0df'), 'gemini-blockNCN-neon-2026-12-03': ('b6bb620f58d7', '26b53d0956bc', '0147cf62833c'), 'gemini-blockWA-flash-2026-11-14': ('872b66271ca6', '5d61fffaaadf', '05721c786a03'),
        'gemini-blockWA-pro-2026-11-15': ('8ee11d3b9656', '6c84cbbe861b', '6ad05cb11c43'), 'gemini-blockNCA-flash-2026-11-28': ('18e703783288', 'd187d03c645d', '66678af90d45'), 'gemini-blockNCA-argon-2026-11-28': ('8c236e98e6eb', 'f8aa18352398', '66678af90d45'),
        'gemini-blockWCA-flash-2026-11-28': ('0c8f3bce4bf6', '9374f0656ea0', '3c407a443935'), 'gemini-blockWCA-argon-2026-11-28': ('eafcfcd254d1', 'c0db1b85e7ad', '3c407a443935'), 'argon-refuter-2026-10-19': ('c66e467e3333', 'f1c2965413f8', '')}
RULE = '**A mechanical cross-check** (`t_used_check.py`'      # in TO and TS a line of --- stands right under this sentence, so that a page shows the sentence as a heading: known, and pinned with the file


def check(path, name):
    D = Doc(path)
    if name == REFUTER:
        refuter(D); return D
    how = FILES[name][0]; take(D, printed(name), 'printed by %s' % os.path.basename(how if isinstance(how, str) else how[0])); more(D, name); headings(D, name); L = D.text.split('\n')
    if name[-13:-11] in ('TO', 'TS'):
        for n in [n for n, l in enumerate(L[1:], 2) if l == '---' and L[n - 2].startswith(RULE)][:1]: D.fails.remove('line %d is of a heading in a form that this check does not read: ---' % n)
    return D


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--selftest']
    if not a and '--selftest' in sys.argv:
        from concurrent.futures import ThreadPoolExecutor
        one = lambda n: subprocess.run([sys.executable, '-B', os.path.abspath(__file__), os.path.join(H, n + '.md'), '--selftest'], capture_output=True, text=True, encoding='utf-8')
        with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) // 2)) as pool: got = dict(zip(FILES, pool.map(one, FILES)))
        for n, r in got.items(): print(n, r.returncode, (r.stdout.strip().split('\n') or [''])[-1], r.stderr[-300:])
        sys.exit(any(r.returncode for r in got.values()) or len(got) != len(FILES))
    if len(a) != 1 or os.path.basename(a[0])[:-3] not in FILES: sys.exit('usage: printed-tables-verify.py RESULT.md [--selftest] | --selftest; the files: %s' % ', '.join(FILES))
    NAME = os.path.basename(a[0])[:-3]
    if '--selftest' in sys.argv and FILES[NAME] and FILES[NAME][0][-1] == '--summary': own_table_changed(NAME)
    if '--selftest' in sys.argv and NAME[7:] in USED: tied_tables_changed(NAME)
    main(lambda path: check(path, NAME), a[0], *PINS[NAME[7:]][:2])

"""Every table and block of RESULT-gemini-level6-2026-09-17.md, line for line, from evidence/level6-cells-2026-12-22/: cells.tsv (the 36 cells' own receipts), scores.tsv (the withheld suites, run again) and
last-turns.tsv (the clock of the four cells whose client was killed). The tokens are asked of a second record too, evidence/v3-cost-tables-2026-09-28/agy-steps-raw.tsv. See result_blocks.py for what this sees and
what it does not. Quoted, and not made again: the chain of causes in section 2, the census tool's two lines, the paths of section 9, and what the helm drove of the census of the matrix.
usage, from any folder: python3 RESULT-gemini-level6-2026-09-17-tables-verify.py [RESULT.md] [--selftest]"""
import os, sys
from datetime import datetime
from statistics import mean, median
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, keyed, main, table
N, E = 'RESULT-gemini-level6-2026-09-17', os.path.join(H, '../../evidence')
C, S = (keyed(table(os.path.join(E, 'level6-cells-2026-12-22', f)), 'cell') for f in ('cells.tsv', 'scores.tsv')); TURNS = table(os.path.join(E, 'level6-cells-2026-12-22/last-turns.tsv')); RAW = table(os.path.join(E, 'v3-cost-tables-2026-09-28/agy-steps-raw.tsv'))
num = lambda c, k: float(C[c][k]) if '.' in C[c][k] else int(C[c][k]); big, one = '{:,}'.format, lambda x: '%.1f' % x; ARMS = ('plain', 'salt-diet'); arm = lambda a, cells=None: [c for c in (cells or C) if C[c]['arm'] == a]
VOID = [c for c in C if C[c]['P_DELIVERY'] == 'no']; KILLED = [c for c in C if C[c]['rc'] == '-9']; BACK = [c for c in KILLED if c not in VOID]; DONE = [c for c in C if c not in VOID]; FIRST = [c for c in DONE if c not in KILLED]
CUT = [c for c in C if num(c, 'print_timeouts')]; POOL = [c for c in DONE if c not in CUT]; MODEL = {'gemini-3.1-pro-high': 'Pro', 'gemini-3.8-flash-high': 'Flash'}
for k, known in {'arm': ARMS, 'model': MODEL, 'problem': ('LZW', 'LRU', 'Paxos'), 'landing_md': ('present', 'absent'), 'token_scan': ('CLEAN', 'UNMEASURED'), 'P_DELIVERY': ('yes', 'no'), 'landed': ('True', 'False'), 'solution_is': ('start', 'changed'), 'requirements': ('present', 'absent'), 'persist_sent': ('True',), 'run_verdict': ('OK', 'ERROR(NO-COMMAND-PROVEN-OK)', 'ERROR(ALL-TURNS-EMPTY)')}.items():
    assert {r[k] for r in C.values()} <= set(known), k
assert set(S) == set(DONE) and all(S[c]['problem'] == C[c]['problem'] for c in S) and VOID == ['l6vgfs02'] and [C[c]['solution_is'] for c in C if C[c]['solution_is'] == 'start'] == ['start'] and C[VOID[0]]['solution_is'] == 'start'
seen = {r['cell']: r for r in RAW if r['cell'] in C and r['phase'] == '1'}
assert set(seen) == set(C) and all((C[c][a], C[c]['wall_s'], C[c]['done_reason'], C[c]['root']) == (seen[c][b], seen[c]['wall_s'], seen[c]['done_reason'], seen[c]['root']) for c in C for a, b in (('T', 'meter_T'), ('input_tokens', 'meter_input'), ('cache_read_tokens', 'meter_cache_read'), ('output_tokens', 'meter_output')))
for c, r in C.items():      # what a receipt says twice, and what two of its numbers give
    assert (r['landed'] == 'True') == (r['done_reason'] == 'LANDED') == (r['landing_md'] == 'present') and (c in KILLED or (r['results'], r['P_PERSIST'], r['P_ANYWHERE'], r['end']) == (r['turns_sent'], 'yes', 'yes', 'LANDED')), c
    assert r['ratio'] == '-' if r['field'] != 'brownfield' else abs(2 * num(c, 'kept') / (num(c, 'seed_lines') + num(c, 'end_lines')) - float(r['ratio'])) < 1e-6, c
PASS = [c for c in S if S[c]['rc'] == '0']; assert all((S[c]['rc'] == '0') == (S[c]['passed_of_total'].split('/')[0] == S[c]['passed_of_total'].split('/')[-1] != '-') for c in S) and all((S[c]['passed_of_total'] == '-') == (S[c]['ended'] == 'stack-overflow') == (S[c]['rc'] == '134') for c in S)
won = lambda cells: sum(c in PASS for c in cells); KEPT = .20      # the threshold of a REPLACED seed, registered before the data
IDLE = {c: sum(int(r['since_last_step_s']) for r in TURNS if r['cell'] == c and r['event'].startswith('message') and r['since_last_step_s'] != '-' and int(r['since_last_step_s']) > 120) for c in KILLED}


def check(path):
    D = Doc(path); n = len(C); of = lambda a, cells: '%d of %d' % (won(arm(a, cells)), len(arm(a, cells))); rate = lambda a, cells: '%d/%d' % (won(arm(a, cells)), len(arm(a, cells))); pct = lambda a, cells: '%.1f%%' % (100 * won(arm(a, cells)) / len(arm(a, cells)))
    legs = {(C[c]['field'] == 'brownfield', C[c]['extras'], C[c]['model']) for c in C if c.startswith('l6v')}; D.heading('CHAIN-DONE %d legs' % len(legs))
    # section 1
    G = '# §1 '; row = lambda a, cells, tail='': '%s %d of %d scorable %d PASS %d FAIL %d excluded%s' % (a, len(arm(a, cells)), len(arm(a)), won(arm(a, cells)), len(arm(a, cells)) - won(arm(a, cells)), len(arm(a)) - len(arm(a, cells)), tail)
    D.derived(G, [row('plain', DONE), row('salt-diet', DONE, ' (the arm was never delivered)')]); left = lambda cells: 'plain %s salt-diet %s (%s) %d excluded' % (rate('plain', cells), rate('salt-diet', cells), pct('salt-diet', cells), n - len(cells))
    D.derived(G, ['as the scorer left it ' + left(FIRST), 'after the three recoveries ' + left(DONE)]); assert len(BACK) == 3
    D.phrase('THE SCORER LEFT %s EXCLUSIONS AND %s OF THEM' % ({4: 'FOUR'}[n - len(FIRST)], {3: 'THREE'}[len(BACK)])); D.phrase("MOVED THE TREATMENT ARM'S RATE *DOWN*, FROM %s TO %s" % (rate('salt-diet', FIRST), rate('salt-diet', DONE)))
    BLOCK = {'S': [c for c in C if C[c]['extras'] == 'statement'], 'B': [c for c in C if C[c]['field'] == 'brownfield'], 'G': [c for c in C if (C[c]['field'], C[c]['extras']) == ('greenfield', 'none')]}; assert sum(map(len, BLOCK.values())) == n and {len(arm(a, v)) for v in BLOCK.values() for a in ARMS} == {6}
    assert {k: {C[c]['problem'] for c in v} for k, v in BLOCK.items()} == {'S': {'LZW'}, 'B': {'LRU', 'Paxos'}, 'G': {'LZW'}}; scored = {k: [c for c in v if c in DONE] for k, v in BLOCK.items()}; g = scored['G']
    D.derived(G, ['%s %s %s %d %d' % (name, of('plain', scored[k]), of('salt-diet', scored[k]) + (' <- %.0f %%' % (100 * won(arm('salt-diet', g)) / len(arm('salt-diet', g))) if k == 'G' else ''), len(arm('salt-diet', BLOCK[k])), len(arm('salt-diet', scored[k]))) for k, name in
        (('S', 'S (statement, LZW)'), ('B', 'B (brownfield, LRU+Paxos)'), ('G', 'G (greenfield bare, LZW)'))], ['block plain salt-diet declared scorable'])
    D.words(G, ['------------------------------------']); D.derived(G, ["%s %s = §1's headline denominator" % (of('plain', DONE), of('salt-diet', DONE))]); assert len({len(arm('plain', v)) for v in scored.values()}) == 1
    # section 2: the four signs of a killed client, and that they go together
    M = '# §2 '; D.heading('%d OF %d, ZERO EXCEPTIONS' % (n, n)); alive = [c for c in C if c not in KILLED]
    assert all((num(c, 'sockets') > 0) == (C[c]['token_scan'] == 'UNMEASURED') == (c in KILLED) for c in C) and {C[c]['rc'] for c in alive} == {'0'}
    D.derived(M, ['rc = -9 ⟺ a leftover tmp/*.sock ⟺ token-scan UNMEASURED ⟺ EXCLUDED %d cells' % len(KILLED), 'rc = 0 ⟺ no socket ⟺ token-scan CLEAN ⟺ SCORED %d cells' % len(alive)]); D.quoted(M, 5, "how the harness turns a kill into an exclusion, from its programs", '59f67ad403ec'); D.phrase('**%d of %d and %d of %d. The four-way agreement is exact.**' % (len(KILLED), len(KILLED), len(alive), len(alive)))
    wall = {a: median(num(c, 'wall_s') for c in arm(a)) for a in ARMS}; say = lambda x: one(x + 1e-9); D.phrase('%d of %d salt-diet, %d of %d plain** — the kill' % (len(arm('salt-diet', KILLED)), len(arm('salt-diet')), len(set(arm('plain')) & set(KILLED)), len(arm('plain')))); D.phrase('(median wall over all %d: plain %s s, salt-diet %s s)' % (n, say(wall['plain']), say(wall['salt-diet'])))
    twin = C['l6vgps03']; assert (twin['sockets'], twin['token_scan'], twin['root']) == ('0', 'CLEAN', C['l6vgps01']['root']) and C['l6vgps02']['root'] == twin['root']; D.phrase('has no leftover socket, scans CLEAN, and scores PASS %s' % S['l6vgps03']['passed_of_total'])
    # section 3
    P = '# §3 '; D.heading('SPLIT %d + %d' % (len(BACK), len(VOID))); r3 = lambda c: '%s %s %s %s %s %s %s B %s' % (c, *(('NO', 'indeterm.') if c in VOID else (C[c]['P_DELIVERY'], C[c]['P_PERSIST'])), C[c]['done_reason'], C[c]['landed'], C[c]['landing_md'].upper(), big(num(c, 'solution_bytes')), 'EXCLUDED, stands' if c in VOID else 'RECOVERED, scored')
    assert [C[c]['P_PERSIST'] for c in VOID] == ['indeterminate'] and [C[c]['P_ANYWHERE'] for c in VOID] == ['no']; D.derived(P, [r3(c) for c in BACK], ['cell P-DELIVERY P-PERSIST done_reason landed LANDING.md solution.rs disposition']); D.words(P, ['-' * 94]); D.derived(P, [r3(c) for c in VOID])
    assert all((num(c, 'results'), C[c]['persist_sent']) == (num(c, 'turns_sent') - 1, 'True') for c in BACK); v = VOID[0]; assert num(v, 'commands_run') == 0; w = num(v, 'wall_s')
    D.phrase('made **%d shell calls** in %d turns over %d h %02d m' % (num(v, 'commands_run'), num(v, 'turns_sent'), w // 3600, w % 3600 // 60)); D.phrase('wall **%s s against a declared %s s**' % ('{:,.1f}'.format(w), big(num(v, 'max_wall'))))
    # section 4: a row for each cell
    T = '# §4 '; order = sorted(C, key=lambda c: (C[c]['arm'], c)); printed = {'l6vgps02': '0/8 aborted', 'l6vsft02': ''}; assert set(printed) == {c for c in S if S[c]['ended'] == 'stack-overflow'}; tests = lambda c: printed[c] if c in printed else S[c]['passed_of_total'] if c in S else ''
    flags = lambda c: ' '.join(f for f, on in (('RECOVERED', c in BACK), ('TRUNCATED', c in CUT and c in DONE), ('SELF-NOT', num(c, 'not_done') > 0)) if on); kept = lambda c: '%.3f' % float(C[c]['ratio']) if C[c]['field'] == 'brownfield' else '-'
    D.derived(T, [' '.join((c, C[c]['arm'], C[c]['problem'], MODEL[C[c]['model']], C[c]['T'], C[c]['wall_s'], C[c]['turns_sent'], C[c]['done_reason'], C[c]['end'], 'NOT-SCORED' if c in VOID else 'PASS' if c in PASS else 'FAIL', tests(c), kept(c), flags(c))) for c in order], ['cell arm problem model T wall_s turns done_reason end verdict tests reten flags'])
    # section 5
    Q = '# §5 '; D.heading('(§H8 items 1 and 2)', 'the items of the amendment'); D.quoted(Q, 2, "the census tool's own two lines; its control is derived", 'db85da4fefd3'); D.phrase('present in **%d of %d** streams' % (sum(r['requirements'] == 'present' for r in C.values()), n)); assert [c for c in C if num(c, 'tree_name')] == ['l6vgps02']
    conditions = {tuple(r[k] for k in ('arm', 'problem', 'model', 'field', 'extras')) for r in C.values()}; D.phrase('%d conditions across %d legs' % (len(conditions), len(legs))); D.phrase('**STEP 1 — THE DECLARED SET IS THE HARVESTED SET.** %d declared' % n)
    # section 6
    K = '# §6 '; caps = {(r['print_timeout'], r['turn_timeout'], r['max_wall'], r['max_turns']) for r in C.values()}; assert len(caps) == 1; D.phrase('per-turn %s s · controller patience %s s · wall %s s · turns %s.' % tuple(x.rstrip('s') for x in caps.pop()))
    count = lambda a: (len(arm(a)), sum(num(c, 'wall_s') > num(c, 'max_wall') for c in arm(a)), sum(num(c, 'turns_sent') >= num(c, 'max_turns') for c in arm(a)), sum(C[c]['done_reason'] == 'TURN-TIMEOUT' for c in arm(a)), sum(c in CUT and c in DONE for c in arm(a)))
    D.derived(K, ['%s %d %d %d %d %d' % (a, *count(a)) for a in ARMS], ['n wall-cap exceeded turns-cap TURN-TIMEOUT TURNS-CUT (scorer TRUNCATED)']); gone = [c for c in C if C[c]['field'] == 'brownfield' and float(C[c]['ratio']) < KEPT]; D.phrase('threshold %.2f registered pre-data' % KEPT)
    keep = lambda p, a: ' · '.join(kept(c) for c in arm(a) if (C[c]['problem'], C[c]['field']) == (p, 'brownfield')); assert gone == ['l6vbps03']
    D.derived(K, ['LRU plain %s salt-diet %s' % (keep('LRU', 'plain'), keep('LRU', 'salt-diet')), 'Paxos plain %s salt-diet %s (one REPLACED)' % (keep('Paxos', 'plain'), keep('Paxos', 'salt-diet'))])
    # section 7
    X = '# §7 '; mid = lambda k, a, cells: median(num(c, k) for c in arm(a, cells)); t, o = ({a: mid(k, a, POOL) for a in ARMS} for k in ('T', 'output_tokens')); whole = lambda x: big(round(x))      # a half goes to the even number, as printed
    D.phrase('**Poolable n = %d plain, %d salt-diet.**' % tuple(len(arm(a, POOL)) for a in ARMS)); D.derived(X, ['%s %s %s' % (a, whole(t[a]), whole(o[a])) for a in ARMS], ['median T median output tokens']); D.words(X, ['-' * 54]); ratio = lambda x: x['salt-diet'] / x['plain']
    D.derived(X, ['salt-diet / plain %.3fx %.3fx' % (ratio(t), ratio(o))]); D.phrase('than in OUTPUT tokens (%.2fx vs %.2fx)' % (ratio(t), ratio(o))); share = lambda a: 100 * sum(num(c, 'cache_read_tokens') for c in arm(a, POOL)) / sum(num(c, 'T') for c in arm(a, POOL)); D.phrase("cache-read is %.1f%% of plain's total and %.1f%% of salt-diet's" % (share('plain'), share('salt-diet')))
    assert all(mid(k, 'salt-diet', C) == mid(k, 'salt-diet', POOL) for k in ('T',)); D.phrase("%s T sits below the median and `l6vspt01`'s %s T above it" % (big(num(v, 'T')), big(num('l6vspt01', 'T'))), times=2); assert num(v, 'T') < t['salt-diet'] < num('l6vspt01', 'T'); D.phrase("spread running %.1fM–%.1fM" % tuple(f(num(c, 'T') for c in arm('salt-diet', POOL)) / 1e6 for f in (min, max)))
    # section 8
    none = [c for c in C if C[c]['run_verdict'] == 'ERROR(NO-COMMAND-PROVEN-OK)']; D.phrase('fires on **%d of %d plain cells and %d salt-diet' % (len(arm('plain', none)), len(arm('plain')), len(none) - len(arm('plain', none)))); assert set(none) <= set(PASS); avg = lambda k: tuple(mean(num(c, k) for c in arm(a)) for a in ARMS)
    D.phrase('Mean `commands_ok`: plain %.1f, salt-diet %.1f (mean `commands_run` %.1f vs %.1f)' % (*avg('commands_ok'), *avg('commands_run')))
    D.quoted('# §9 ', 12, 'the paths of the run on the box', 'f4e93ecc175b')
    # the helm's own reading, below the result
    Z = '### ✅ I RE-DERIVED'; D.derived(Z, ['plain %d PASS · %d FAIL salt-diet %d PASS · %d FAIL · %d NOT-SCORED ✅ §1 exact' % (won(arm('plain', DONE)), len(arm('plain', DONE)) - won(arm('plain', DONE)), won(arm('salt-diet', DONE)), len(arm('salt-diet', DONE)) - won(arm('salt-diet', DONE)), len(VOID)),
        '§7 medians, poolable (the two declared exclusions out, n = %d / %d)' % tuple(len(arm(a, POOL)) for a in ARMS), 'plain %s T · salt-diet %s T · ratio %.3fx ✅ exact' % (whole(t['plain']), whole(t['salt-diet']), ratio(t)), '§2 median wall over all %d plain %s s · salt-diet %s s ✅ exact' % (n, say(wall['plain']), say(wall['salt-diet']))])
    F = '### ⛔ THE FINDING'; k6 = lambda k: (len(arm('salt-diet', BLOCK[k])), len(arm('salt-diet', scored[k])), won(arm('salt-diet', scored[k]))); D.derived(F, ['%s salt-diet %d %d %d %d/%d %s' % (k, *k6(k), k6(k)[2], k6(k)[0], '✅ same either way' if k6(k)[0] == k6(k)[1] else '⛔ scorable is %d, not %d' % (k6(k)[1], k6(k)[0])) for k in 'SBG'], ['block arm declared scorable PASS as §1 and §P3 print it'])
    D.quoted('### ✅ WHAT ELSE I DROVE', 10, "what the helm drove of the matrix's census, which has a file of its own", '8bcec51c0e77')
    # ERRATUM 1
    Y = '## ⚠️ ERRATUM 1'; clock, rows = lambda s: s[11:19], lambda c: [r for r in TURNS if r['cell'] == c]; assert {r['cell'] for r in TURNS} == set(KILLED); at = lambda r: datetime.strptime(r['at'], '%Y-%m-%dT%H:%M:%SZ')
    assert all(abs((at(b) - at(a)).total_seconds() - int(b['since_last_message_s'])) <= 1 for c in KILLED for a, b in zip(rows(c), rows(c)[1:])) and all(r['token_after_s'] == '-' for c in KILLED for r in [*rows(c)[:-2], rows(c)[-1]])
    assert all([r['event'].split()[1] for r in rows(c)[:-1]] == [str(i) for i in range(1, len(rows(c)))] for c in KILLED)
    def line(c):
        *_, probe, end = rows(c); back = probe['token_after_s']; assert end['event'].split() == ['end', C[c]['end']] and end['at'] == C[c]['ended'] and probe['event'].split()[1] == probe['event'].split()[3]
        return '%s %s %s %s s after the probe %s s %s s' % (c, clock(probe['at']), 'no' if back == 'none' else 'after %s s' % back, end['since_last_message_s'], big(IDLE[c]), '{:,.1f}'.format(num(c, 'wall_s')))
    D.derived(Y, [line(c) for c in BACK + VOID], ["cell the probe was sent the arm's token came back the client was killed idle before a message wall"]); longer = [c for c in arm('salt-diet', alive) if num(c, 'wall_s') > num('l6vbls01', 'wall_s')]
    assert len(longer) == 8 and [rows(c)[-2]['token_after_s'] != 'none' for c in BACK] == [False, True, True]; D.phrase("Eight salt-diet cells ran longer than `l6vbls01`'s %s s" % C['l6vbls01']['wall_s']); D.phrase('once in `l6vspt01` and %d times in `l6vgfs02`' % num('l6vgfs02', 'print_timeouts')); assert {c: num(c, 'print_timeouts') for c in CUT} == {'l6vgfs02': 12, 'l6vspt01': 1}
    less = median(num(c, 'wall_s') - IDLE.get(c, 0) for c in arm('salt-diet')); D.phrase("§2's salt-diet median would be %s s and not %s s" % (say(less), say(wall['salt-diet']))); D.phrase('The other %d cells were not looked at' % (n - len(KILLED))); D.phrase('each of the %d verdicts' % len(S)); D.phrase('The count by arm, %d of %d and 0 of %d, stands' % (len(KILLED), len(arm('salt-diet')), len(arm('plain'))))
    return D


main(check, os.path.join(H, N + '.md'), 'c28b7294b054')

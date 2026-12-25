"""The six results of HC stage 1 (45 greenfield cells: five problems, three arms, n = 3), one named on the command line, by its path or by its short name: every block line for line, the counts of the prose that a phrase names, and the errata.
Tokens and dollars from the capture evidence/hc1-token-record-2026-09-17/ (dollars are its tokens at the rates of its own derive_lane.py), which has to agree with the cells' last receipts (evidence/ks-tokens-2026-10-01/)
and with the cost column of the budget census; ends and landing times from the end markers; reads of BUDGET.md, build waits and shared time from the three census-45.out of evidence/hc1-stage1-instruments-2026-09-16/;
bands, points, anchors, cap and the falsification rules from PREDICTIONS-HC-stage1-2026-09-13.md. See result_blocks.py for what this sees and what it does not.
Compared with nothing, for no tracked file has it: the share of COST that an interrupted turn has (the share of T is derived), in which bucket and of which model that turn was, the quota brackets, the times of a fire,
and the 35 cells with fire receipts. A ratio of two medians is taken of the two printed medians, as the files took it.
usage, from any folder: python3 RESULT-HC1-tables-verify.py crc32|freelist|lru|lzw|paxos|stage1 [RESULT.md] [--selftest]; the path of a copy does for the name; with --selftest alone, the self-tests of all six"""
import collections, contextlib, importlib.util, io, math, os, re, statistics, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, keyed, main, spelt, table
E = os.path.join(H, '../../evidence'); TOK, INS = os.path.join(E, 'hc1-token-record-2026-09-17'), os.path.join(E, 'hc1-stage1-instruments-2026-09-16')
FILES = dict(crc32='RESULT-HC1-crc32-2026-09-15', freelist='RESULT-HC1-freelist-2026-09-16', lru='RESULT-HC1-lru-2026-09-16',
    lzw='RESULT-HC1-lzw-2026-09-16', paxos='RESULT-HC1-paxos-2026-09-16', stage1='RESULT-HC1-stage1-2026-09-16')
P5, ARMS = ('Crc32', 'FreeList', 'LRU', 'LZW', 'Paxos'), ('plain', 'placebo', 'salt-diet'); big = '{:,}'.format
WORD = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen'.split()


def read(*path):
    with open(os.path.join(*path), encoding='utf-8') as f:
        return f.read()


def one(pattern, text):
    """the only match; none, or a second one that says something else, is an error"""
    m = {x if isinstance(x, tuple) else (x,) for x in re.findall(pattern, text, re.M)}; assert len(m) == 1, (pattern, len(m)); return m.pop()


# the lane's own derivation: its loader, its rates, and its positive control, which has to end with 0
spec = importlib.util.spec_from_file_location('derive_lane', os.path.join(TOK, 'derive_lane.py')); lane = importlib.util.module_from_spec(spec); spec.loader.exec_module(lane)
CAPTURE = os.path.join(TOK, 'hc1-45-cells-tokens.txt'); argv, sys.argv = sys.argv, ['derive_lane.py', CAPTURE]
with contextlib.redirect_stdout(io.StringIO()) as said:
    assert lane.main() == 0, 'derive_lane.py refuses'
sys.argv = argv; LANE = said.getvalue()
C = {}
for c in lane.load(CAPTURE):
    C[c['id']] = dict(c, task=lane.PROB[c['id'][3]], arm=lane.ARM[c['id'][4]], n=int(c['id'][5:]), T=lane.tot(c, 'T'), out=lane.tot(c, 'output'), usd=lane.usd(c), cut=0, cut_T=0)
for name, body in re.findall(r'^=== (\S+)(.*?)(?=^=== |\Z)', read(CAPTURE), re.M | re.S):
    if C[name]['void']:
        n, t = one(r'VOID\(UNDERSTATED\) (\d+) record\(s\) carry stop_reason=null \(an INTERRUPTED turn\): (\d+) T ', body); C[name].update(cut=int(n), cut_T=int(t))
for name, at, end in re.findall(r'^(hc1\w+)\t2026-09-\d\dT([\d:]+Z) (\S+)', read(TOK, 'hc1-end-markers.tsv'), re.M):
    C[name].update(at=at, day=one(r'^%s\t(\S+)T' % name, read(TOK, 'hc1-end-markers.tsv'))[0], end=end)
LAST = keyed(table(os.path.join(E, 'ks-tokens-2026-10-01/hc1_post_end.tsv')), 'cell'); assert LAST
for name, r in LAST.items():
    assert (int(r['final_T']), r['final_COST']) == (C[name]['T'], '%.4f' % C[name]['usd']), name
READS = re.findall(r'^(hc1\w+) +(\S+) +(\S+) +([\d.]+) +(\d+) +(\d+) +(\d+) +\d+ +(\d+) +(.*)$', read(INS, 'budget-read-column/census-45.out'), re.M); assert {r[0] for r in READS} == set(C) and len(READS) == 45
for name, arm, end, usd, reads, pairs, saw, empty, rest in READS:
    c = C[name]; sub = re.search(r'\[sub-agent reads (\d+), saw (\d+)\]', rest)
    # hc1fs02's price differs by two cents between its two readings of the day; nothing else does
    assert (arm, end == 'LANDED', reads) == (c['arm'], c['end'] == 'LANDED', pairs) and abs(float(usd) - c['usd']) < 0.0001, name
    c.update(reads=int(reads), saw=int(saw), sub_saw=int(sub[2]) if sub else 0, last=re.findall(r'(\d+):SAW:([\d.]+)', rest))
WAITS = re.findall(r'^(hc1\w+) +(\S+) +(\S+) +END +jsonl=\d+ +wait_lines=(\d+) +fleet_wrapper_mentions=(\d+) ', read(INS, 'lk-wait-census/census-45.out'), re.M); assert {r[0] for r in WAITS} == set(C)
for name, task, arm, waits, wrapper in WAITS:
    assert (task, arm) == (C[name]['task'], C[name]['arm']); C[name].update(waits=int(waits), wrapper=int(wrapper))
BOX = re.findall(r'^  (hc1\w+) +(\S+) +window +([\d.]+) min · shared +([\d.]+) min \( *(\d+)%\) · at fire: (.*)$', read(INS, 'concurrency/census-45.out'), re.M); assert {r[0] for r in BOX} == set(C)
for name, arm, window, shared, share, fire in BOX:
    assert arm == C[name]['arm']; C[name].update(window=float(window), shared=float(shared), share=int(share), quiet=fire == 'quiet')
# what was registered before the fire
REG = read(H, 'PREDICTIONS-HC-stage1-2026-09-13.md'); SAID = {'plain-bare': 'plain', 'salt-bare': 'salt-diet', 'placebo-bare': 'placebo'}
BAND = {(p, SAID[a]): (float(pt), float(lo), float(hi)) for a, p, pt, lo, hi in re.findall(r'^  (\S+-bare) +(\w+) +\$ *([\d.]+) +\[\$ *([\d.]+) , \$ *([\d.]+)\]', REG, re.M)}; assert len(BAND) == 15
ANCHOR = {p: float(x) for p, x in re.findall(r'^  (\w+) +\d +\d +\$ *[\d.]+ +\$ *[\d.]+ +([\d.]+)x +[\d.]+x +YES$', REG, re.M)}; assert tuple(ANCHOR) == P5
FLOOR = float(one(r'At n = 3 the floor is ([\d.]+)×', REG)[0]); sd, k = map(float, one(r'`sd\(ln cost\) = ([\d.]+)`, `k = ([\d.]+)`', REG)); assert '%.4f' % math.exp(sd * math.sqrt(2 * k / 3)) == '%.4f' % FLOOR
CAP = float(one(r'`C1_USD = ([\d.]+)`', REG)[0]); NEAR = float(one(r'^  NEAR-CAP +median in \[0\.95 x C1, C1\) = \[\$([\d.]+), \$37\.21\)', REG)[0]); assert '%.2f' % (0.95 * CAP) == '%.2f' % NEAR
for p in P5:
    assert re.search(r'^  %s +%.4fx +%s the floor' % (p, ANCHOR[p], 'ABOVE' if ANCHOR[p] > FLOOR else 'BELOW'), REG, re.M), p
for c in C.values():
    c['price'] = round(c['usd'], 2); c['mark'] = '^' if c['end'] == 'CAP-COST' else '*' if c['cut'] else ''
G = {(p, a): sorted((c for c in C.values() if (c['task'], c['arm']) == (p, a)), key=lambda c: c['n']) for p in P5 for a in ARMS}; assert all([c['n'] for c in g] == [1, 2, 3] for g in G.values())
MID = {q: sorted(g, key=lambda c: c['usd'])[1] for q, g in G.items()}; MED = {q: c['price'] for q, c in MID.items()}; assert all(c['end'] == 'LANDED' for c in MID.values())
PREM, PLAC = {p: MED[p, 'salt-diet'] / MED[p, 'plain'] for p in P5}, {p: MED[p, 'placebo'] / MED[p, 'plain'] for p in P5}
for p in P5:
    assert '%.3f' % (MID[p, 'salt-diet']['usd'] / MID[p, 'plain']['usd']) == '%.3f' % PREM[p] and all(1 / FLOOR < PLAC[q] < FLOOR for q in P5)
IN = {q: BAND[q][1] <= MED[q] <= BAND[q][2] for q in MED}; RESOLVED = [p for p in P5 if PREM[p] > FLOOR]
ABOVE, BELOW = [p for p in P5 if PLAC[p] > 1], [p for p in P5 if PLAC[p] < 1]
usd = lambda x, w=0: '$%*.2f' % (w, x); cells = lambda p, a: ' · '.join(usd(c['price']) + c['mark'] for c in G[p, a]); band = lambda q: '[%s , %s]' % (usd(BAND[q][1], 5), usd(BAND[q][2], 5)); inside = lambda q: 'INSIDE' if IN[q] else 'OUTSIDE'
SHARE = lambda c: 100 * c['cut_T'] / c['T']; per = lambda key, a, f=sum: f(c[key] for c in C.values() if c['arm'] == a)
NOTE = '⚖️ ADDENDUM — O37, 2026-12-15'
inband = lambda D, p: D.heading('%s medians inside their bands' % spelt(sum(IN[p, a] for a in ARMS)))      # a number word of a heading is a figure (result_blocks.py, #619)


def triple(D, p, where, kinds=True):
    """the table of the three arms of a problem"""
    head = 'arm cells MEDIAN %sregistered band verdict' % ('KIND ' if kinds else '')
    D.derived(where, ['%s %s %s%s %s%s %s' % (a, cells(p, a), usd(MED[p, a]), '*' if p == 'Paxos' and MID[p, a]['cut'] else '', ('BOUND ' if MID[p, a]['cut'] else 'price ') if kinds else '', band((p, a)), inside((p, a))) for a in ARMS], [head])


def tokens(D, p):
    """section T: the T beside each dollar"""
    for a in ARMS:
        D.derived('§T ·', ['%s %s %s %s T' % (a, usd(c['price']), c['id'], big(c['T'])) for c in G[p, a]])
    D.derived('§T ·', ["%s median T %s (the T column's own median)" % (a, big(statistics.median(c['T'] for c in G[p, a]))) for a in ARMS]); assert {c['id'] for a in ARMS for c in G[p, a]} <= set(LAST)
    D.phrase('to exactly one cell\'s final_COST to the cent: %d of %d here' % (9, 9))


def o37(D, p):
    D.phrase('this file names or holds %d affected cells' % sum(len(G[p, a]) for a in ARMS))


def crc32(D):
    p = 'Crc32'; order = sorted((c for c in C.values() if c['task'] == p), key=lambda c: c['at']); assert len({c['day'] for c in order}) == 1
    D.heading('COMPLETE AT n = 3'); D.quoted('## 0 ·', 15, 'where each number came from on the day', '98fd0b40c100'); inband(D, p)
    kind = lambda c: 'LOWER BOUND (%.3f%% of T, exec/sonnet-5)' % SHARE(c) if c['cut'] else 'PRICE'
    D.derived('## 1 · WHAT RAN', ['%d %s %d %s %s %s %s' % (order.index(c) + 1, a, c['n'], c['id'], c['at'], usd(c['price'], 5), kind(c)) for a in ARMS for c in G[p, a]], ['# arm n id landed (UTC) cost kind'])
    D.heading('THE MEDIAN OF n = 3')
    D.derived('## 2 ·', ['%s %s %s %s %s' % (a, cells(p, a).replace('*', ''), usd(MED[p, a], 5), '[$%.2f , $%.2f]' % BAND[p, a][1:], inside((p, a))) for a in ARMS], ['arm cells MEDIAN registered band verdict'])
    D.derived('## 3 ·', ['salt-diet median / plain median = %.2f / %.2f = %.3fx (matrix-#1 anchor %.4fx)' % (MED[p, 'salt-diet'], MED[p, 'plain'], PREM[p], ANCHOR[p]), 'registered n=3 resolvable floor = %.4fx' % FLOOR, '%.3fx < %.4fx ==> UNRESOLVED' % (PREM[p], FLOOR)])
    D.derived('## 4 ·', ['placebo median / plain median = %.2f / %.2f = %.3fx against a registered hypothesis of 1.00' % (MED[p, 'placebo'], MED[p, 'plain'], PLAC[p])])
    fell = [G[p, a][1]['price'] / G[p, a][0]['price'] for a in ARMS]; up = ['UP' if G[p, a][2]['usd'] > G[p, a][1]['usd'] else 'DOWN' for a in ARMS]
    D.phrase('all three arms fell together (%s)' % ' · '.join('%.2f×' % x for x in fell)); D.phrase('row fell by %.2f–%.2f× across all three arms' % (min(fell), max(fell)))
    assert not 1.3 <= PREM[p] <= 1.6 and len(set(up)) > 1; D.derived('## 5 ·', ['moved together? NO — plain %s, placebo %s, salt-diet %s' % tuple(up), 'ratio in band? NO — %.3f is outside [1.3, 1.6]' % PREM[p]])
    D.words('## 5 ·', ['==> FALSIFIED ON BOTH CLAUSES. There is no row-level common factor in this data.'])
    say = lambda c: '%s READ%s' % (c['id'], ' (%d reads)' % c['reads'] if c['reads'] > 1 else ''); all9 = [c for a in ARMS for c in G[p, a]]
    D.derived('## 6 ·', [' '.join(say(c) for c in G[p, a]) for a in ARMS] + ['==> %d of %d READ. Zero via the Read tool; every one via `cat` inside a Bash call.' % (sum(c['reads'] > 0 for c in all9), len(all9))])
    top = max(c['price'] for c in all9); D.phrase('the NEAR-CAP band begins at `$%.2f` and the most expensive Crc32 cell is `$%.2f`' % (NEAR, top)); assert top < NEAR
    cut = [c for c in all9 if c['cut']]; assert all(SHARE(c) < 1 for c in cut); D.phrase('%s of nine costs are lower bounds' % WORD[len(cut)].capitalize()); out = [c for c in all9 if c['price'] > BAND[p, c['arm']][2]]
    # the file names one cell over its band; there is a second, a placebo cell
    D.phrase('`%s` at **$%.2f** against a band top of `$%.2f`' % (out[-1]['id'], out[-1]['price'], BAND[p, 'salt-diet'][2])); D.phrase('**The %.3f× premium is' % PREM[p]); tokens(D, p); o37(D, p)
    D.phrase('`hc1cp01` and `hc1cb01`'); assert [c['id'] for c in cut] == ['hc1cp01', 'hc1cb01']; D.phrase('**%s cells of this table stood outside their band' % WORD[len(out)].capitalize()); D.phrase('`%s` at $%.2f against $%.2f' % (out[0]['id'], out[0]['price'], BAND[p, out[0]['arm']][2]))
    D.heading('%s cells of this table are bounds in tokens too, and %s stood outside their band' % (spelt(len(cut)), spelt(len(out))))
    D.phrase('%d of 15 cell groups resolved. 0 falsifications' % 3); assert all(IN[p, a] for a in ARMS)


def freelist(D):
    p = 'FreeList'; s = G[p, 'salt-diet']; D.heading('available three times', 'the three rows that the section itself lists'); D.heading('COMPLETE AT n = 3'); D.heading('RESOLVES at %.3f×' % PREM[p]); assert PREM[p] > FLOOR and p in RESOLVED
    D.quoted('## 0 ·', 10, 'where each number came from on the day', '230c1a3d8e12'); triple(D, p, '## 1 ·', False); D.words('## 1 ·', ['* = INTERRUPT-BOUND one interrupted turn; understated by a MEASURED, sub-1 % share', '^ = CAP-FLOOR stopped at the cost cap; understated by an UNKNOWN amount'])
    under = [c for c in s if c['usd'] <= CAP]; assert len(under) == 2 and MED[p, 'salt-diet'] < NEAR and all(c['usd'] < NEAR for c in under)
    D.derived('## 2 ·', ['%s %s %s' % (c['id'], usd(c['price']), 'at or below the cap' if c in under else 'CAPPED OUT (ENDED-NOT-LANDED)') for c in s] + ['⇒ %s OF THREE AT OR BELOW. FALSIFIED.' % WORD[len(under)].upper()])
    assert re.search(r'^  salt-bare +FreeList +PREDICTION: CAPS OUT at C1_USD 37\.21, in at least 2 of its 3 cells$', REG, re.M); D.phrase('§3b bands the pacing zone at `[$%.2f, $%.2f)`' % (NEAR, CAP))
    D.derived('## 3 ·', ['salt-diet median / plain median = %s / %s = %.3fx' % (usd(MED[p, 'salt-diet']), usd(MED[p, 'plain']), PREM[p]), 'n = 3 resolvable floor %.4fx ⇒ ABOVE ⇒ RESOLVED' % FLOOR, 'matrix-#1 anchor %.4fx ⇒ measured LOWER than anchor' % ANCHOR[p]])
    by = sorted(s, key=lambda c: c['usd']); assert by[2]['mark'] == '^' and not by[1]['mark'] and PREM[p] < ANCHOR[p]; D.derived('## 4 ·', ['sorted: [ %s ] ⇒ the median is the MIDDLE cell, and it is a PRICE' % ' , '.join(usd(c['price']) + c['mark'] for c in by)])
    count = {c['id']: c['reads'] for c in s}; assert all(c['reads'] for a in ARMS for c in G[p, a])
    D.derived('## 5 ·', ['%s %s' % (a, ' '.join('%s READ' % c['id'] for c in G[p, a])) for a in ARMS[:2]] + ['salt-diet hc1fs01 READ (%d reads) hc1fs02 READ (%d, early) hc1fs03 READ (%d)' % tuple(count.values()), '⇒ %d of %d READ. Zero via the Read tool; every one via a read verb inside a Bash call.' % (9, 9)])
    D.phrase('read `BUDGET.md` **%s times**' % WORD[count['hc1fs01']]); off = MED[p, 'plain'] / MED[p, 'placebo']
    D.derived('## 6 ·', ['placebo median / plain median = %s / %s = %.3fx against a registered 1.00' % (usd(MED[p, 'placebo']), usd(MED[p, 'plain']), PLAC[p]), 'deviation from parity %.3fx, far below the n=3 resolvable floor of %.4fx' % (off, FLOOR)])
    spread = [c['price'] for c in G[p, 'plain']]; D.phrase('spans **%.2f× min to max**' % (max(spread) / min(spread))); D.phrase('the cell ran %d minutes' % s[2]['window'])
    D.phrase('sub-agent cost share running %s' % ' · '.join('%.0f %%' % (100 * lane.usd(dict(rows=[r for r in c['rows'] if r['bucket'] == 'exec'])) / c['usd']) for c in G[p, 'plain']))
    D.phrase('Crc32 returned **%.3f×** (just above parity); FreeList returns **%.3f×** (below it)' % (PLAC['Crc32'], PLAC[p])); D.phrase('6 of 15 cell groups resolved'); D.phrase('FreeList resolves at %.3f×' % PREM[p]); D.phrase('the salt-diet median stands at %.3f× the plain median' % PREM[p]); o37(D, p)


def lru(D):
    p = 'LRU'; D.heading('COMPLETE AT n = 3'); D.quoted('## 0 ·', 5, 'where each number came from on the day', 'f29d1f4d86e3'); inband(D, p); triple(D, p, '## 1 ·'); D.words('## 1 ·', ['* = INTERRUPT-BOUND: one interrupted turn, understated by a measured sub-1 % share of cost'])
    D.derived('## 3 ·', ['salt-diet median / plain median = %s / %s = %.3fx' % (usd(MED[p, 'salt-diet']), usd(MED[p, 'plain']), PREM[p]), 'n = 3 resolvable floor %.4fx ⇒ BELOW ⇒ UNRESOLVED' % FLOOR, 'matrix-#1 anchor %.4fx' % ANCHOR[p]]); assert PREM[p] < FLOOR
    r = [G[p, 'salt-diet'][i]['price'] / G[p, 'plain'][j]['price'] for i, j in ((0, 0), (1, 1))]; assert r[0] < 1 < r[1]
    D.derived('### 3.1', ['n = %d row salt-diet / plain = %s / %s = %.3fx (salt-diet %s)' % (i + 1, usd(G[p, 'salt-diet'][i]['price']), usd(G[p, 'plain'][i]['price']), r[i], 'CHEAPER' if r[i] < 1 else 'dearer') for i in (0, 1)] + ['medians %.3fx' % PREM[p]])
    D.derived('## 4 ·', ['placebo median / plain median = %s / %s = %.3fx against a registered 1.00' % (usd(MED[p, 'placebo']), usd(MED[p, 'plain']), PLAC[p])]); D.phrase('Deviation from parity %.3f×' % (MED[p, 'plain'] / MED[p, 'placebo']))
    first = P5[:3]; D.phrase('**Three problems now return three placebo readings — %s — %s below parity, %s above, all UNRESOLVED.**' % (', '.join('%s %.3f×' % (q, PLAC[q]) for q in first), WORD[sum(PLAC[q] < 1 for q in first)], WORD[sum(PLAC[q] > 1 for q in first)]))
    low = G[p, 'plain'][2]; assert low['cut'] and low['usd'] == min(c['usd'] for c in G[p, 'plain']); D.phrase('it would need **+%.1f %%**' % (100 * (MED[p, 'plain'] / low['price'] - 1))); assert MID[p, 'placebo']['cut'] and not any(c['cut'] for c in G[p, 'salt-diet'])
    D.phrase('**The %.3f× premium is' % PREM[p]); D.phrase('1 falsification (FreeList, §3a)'); erratum_count(D, p, 'LRU')


def erratum_count(D, p, name):
    """how many cut turns the lane had met by then: five after Crc32, by its own page, and the cells with a * since"""
    since = P5[1:P5.index(p) + 1]; n = [sum(c['mark'] == '*' for a in ARMS for c in G[q, a]) for q in since]; total = 5 + sum(n); assert '**%d of %d**' % (total - 1, total - 1) in D.text
    D.phrase('5 after Crc32, %s: %d, and not %d' % (', '.join('%d in %s' % x for x in zip(n, since)), total, total - 1))


def lzw(D):
    p = 'LZW'; gap = 100 * (1 - PREM[p] / FLOOR); D.heading('COMPLETE AT n = 3'); D.heading('at %.3f×, %.1f %% below the floor' % (PREM[p], gap)); D.quoted('## 0 ·', 5, 'where each number came from on the day', '9052e5a57928'); inband(D, p); triple(D, p, '## 1 ·')
    D.words('## 1 ·', ['* = INTERRUPT-BOUND: one interrupted turn, understated by a measured sub-1 % share of cost']); D.phrase("sits **$%.2f above its band's lower edge**" % (MED[p, 'plain'] - BAND[p, 'plain'][1])); point = BAND[p, 'plain'][0]
    assert all(c['usd'] < point for c in G[p, 'plain']); D.phrase('($%.2f, a reading-B median' % point); D.phrase('The measured premium is %.3f×, %.1f %% below that floor' % (PREM[p], gap))
    D.derived('## 3 ·', ['salt-diet median / plain median = %s / %s = %.3fx' % (usd(MED[p, 'salt-diet']), usd(MED[p, 'plain']), PREM[p]), 'n = 3 resolvable floor %.4fx ⇒ BELOW (by %.3fx, %.1f %%) ⇒ UNRESOLVED' % (FLOOR, FLOOR - PREM[p], gap), 'matrix-#1 anchor %.4fx' % ANCHOR[p]])
    need = FLOOR * MED[p, 'plain']; D.phrase('$%.2f or more (%.4f × $%.2f = $%.4f); it is $%.2f' % (math.ceil(need * 100) / 100, FLOOR, MED[p, 'plain'], need, MED[p, 'salt-diet'])); rows = [G[p, 'salt-diet'][i]['price'] / G[p, 'plain'][i]['price'] for i in range(3)]
    D.derived('### 3.1', ['n = %d row salt-diet / plain = %s / %s = %.3fx' % (i + 1, usd(G[p, 'salt-diet'][i]['price']), usd(G[p, 'plain'][i]['price']), rows[i]) for i in range(3)] + ['medians %.3fx' % PREM[p]]); D.phrase('ratio crossed the floor (%.3f×)' % rows[1]); assert rows[1] > FLOOR
    D.derived('## 4 ·', ['placebo median / plain median = %s / %s = %.3fx against a registered 1.00' % (usd(MED[p, 'placebo']), usd(MED[p, 'plain']), PLAC[p])]); D.phrase('Deviation from parity %.3f×' % PLAC[p]); first = P5[:4]
    D.phrase('**Four problems now return four placebo readings — %s — %s above parity, %s below, all UNRESOLVED.**' % (', '.join('%s %.3f×' % (q, PLAC[q]) for q in first), WORD[sum(PLAC[q] > 1 for q in first)], WORD[sum(PLAC[q] < 1 for q in first)]))
    low = G[p, 'placebo'][0]; assert low['cut'] and low is min(G[p, 'placebo'], key=lambda c: c['usd']); D.phrase('it would need **+%.1f %%**' % (100 * (MED[p, 'placebo'] / low['price'] - 1))); assert sum(c['cut'] for a in ARMS for c in G[p, a]) == 1; D.phrase('It does not make %.3f× a near-miss' % PREM[p]); erratum_count(D, p, 'LZW')


def paxos(D):
    p = 'Paxos'; s = G[p, 'salt-diet']; need = FLOOR * MED[p, 'plain']; least = min(c['price'] for c in s); assert MED[p, 'salt-diet'] < CAP < need and NEAR <= MED[p, 'salt-diet'] < CAP
    D.heading('COMPLETE AT n = 3'); D.quoted('## 0 ·', 8, 'where each number came from on the day', 'd49d2d19e489'); inband(D, p); triple(D, p, '## 1 ·'); D.words('## 1 ·', ['* = INTERRUPT-BOUND: interrupted sub-agent turns, understated by a measured sub-1 % share of cost'])
    D.derived('## 1 ·', ['^ = CAP-OUT: the watcher ended the cell at C1_USD; metered %s, it enters the median at the cap, $%.2f (§4.2)' % (usd(s[0]['price']), CAP)]); D.phrase('With the plain median at $%.2f, resolving needs a salt-diet median of $%.2f' % (MED[p, 'plain'], need))
    for a in ARMS[:2]:
        assert [c['id'] for c in G[p, a] if c['cut']] == [max(G[p, a], key=lambda c: c['usd'])['id']]
    assert re.search(r'^  salt-bare +Paxos +PREDICTION: CAPS OUT at C1_USD 37\.21, in at least 2 of its 3 cells$', REG, re.M); at_end = float(LAST['hc1ps03']['at_end_COST']); seen = s[2]['last'][-1]; assert not s[0]['saw'] and not s[1]['saw'] and s[2]['saw']
    D.derived('## 3 ·', ['§3a salt-bare Paxos PREDICTION: CAPS OUT at C1_USD %.2f, in at least 2 of its 3 cells' % CAP, '§3b NEAR-CAP band [$%.2f, $%.2f) is its own outcome, neither a cap-out nor a falsification' % (NEAR, CAP),
        'row 39 hc1ps01 CAP-OUT %s metered, ended by the watcher at the cap §3b column READ-NOT-SEEN' % usd(s[0]['price']), 'row 42 hc1ps02 NEAR-CAP %s §3b column READ-NOT-SEEN' % usd(s[1]['price']),
        'row 45 hc1ps03 NEAR-CAP %s* (watcher at END $%.2f) §3b column READ-SAW (last seen $%.2f)' % (usd(s[2]['price']), at_end, float(seen[1]))]); D.phrase('$%.2f, %d minutes in' % (float(seen[1]), round(int(seen[0]) / 60)))
    D.derived('## 4 ·', ['salt-diet median / plain median = %s* / %s = %.3fx' % (usd(MED[p, 'salt-diet']), usd(MED[p, 'plain']), PREM[p]), 'n = 3 resolvable floor (min(n) = 3) %.4fx ⇒ BELOW ⇒ UNRESOLVED' % FLOOR,
        'salt-diet median needed to resolve %.4f × %s = $%.2f > C1_USD $%.2f' % (FLOOR, usd(MED[p, 'plain']), need, CAP), 'matrix-#1 anchor (reading B) %.4fx' % ANCHOR[p]]); D.phrase('the premium lies in [%.4f×, %.4f×]' % (least / MED[p, 'plain'], CAP / MED[p, 'plain']))
    D.derived('## 5 ·', ['placebo median / plain median = %s / %s = %.3fx against a registered 1.00' % (usd(MED[p, 'placebo']), usd(MED[p, 'plain']), PLAC[p])]); D.phrase('return five placebo readings — %s — all UNRESOLVED' % ', '.join('%s %.3f×' % (q, PLAC[q]) for q in P5))
    D.phrase('An unrecorded in-flight turn of $%.2f (%.2f %% of cost)' % (CAP - MED[p, 'salt-diet'], 100 * (CAP - s[2]['usd']) / s[2]['usd'])); u = {c['id']: c['share'] for a in ARMS for c in G[p, a]}; assert [k for k in u if u[k]] == ['hc1pp02', 'hc1pb02', 'hc1pb03']
    D.phrase('plain n = 2 shared %d %% of its window with agy cells, placebo n = 2 shared %d %% and placebo n = 3 shared %d %%' % (u['hc1pp02'], u['hc1pb02'], u['hc1pb03'])); D.phrase('the shares are ' + shares()); tokens(D, p); o37(D, p)
    bound = [c for a in ARMS for c in G[p, a] if c['mark'] == '*']; D.phrase('%s interrupt-bounds in this triple' % WORD[len(bound)].capitalize())


shares = lambda: ' · '.join('%s %.1f %%' % (a, 100 * per('shared', a) / per('window', a)) for a in ARMS)


def stage1(D):
    n = len(C); assert all(IN.values()); D.heading('%d of %d cells, %d of %d medians inside' % (n, n, sum(IN.values()), len(IN))); D.quoted('## 0 ·', 6, 'the names of the files', 'f694dd96c337'); assert RESOLVED == ['FreeList']
    why = lambda p: 'RESOLVED' if p in RESOLVED else 'UNRESOLVED BY CENSORING' if ANCHOR[p] > FLOOR else 'UNRESOLVED (registered unresolvable)'; m = lambda p, a: '%s%s' % (usd(MED[p, a], 5), '*' if MID[p, a]['cut'] else '')
    D.derived('## 1 ·', ['%s %s INSIDE ×3 %.3fx %.4fx %s' % (p, ' '.join(m(p, a) for a in ARMS), PREM[p], FLOOR, why(p)) for p in P5], ['problem plain med placebo med salt-diet med bands (all three) premium floor n=3 premium verdict'])
    D.words('## 1 ·', ['* = the median cell is an INTERRUPT-BOUND (a lower bound, tight to a measured sub-1 % share of its cost)']); D.phrase('**%d of %d medians inside their registered bands. §4(1)\'s falsification count: %d of %d.**' % (sum(IN.values()), len(IN), len(IN) - sum(IN.values()), len(IN)))
    kinds, shout = {why(p) for p in P5}, lambda k: spelt(k).upper(); held = [p for p in P5 if 1 / FLOOR < PLAC[p] < FLOOR]; D.heading('THE %s PREDICTIONS' % shout(len(IN))); D.heading('%s READINGS, %s KINDS' % (shout(len(PREM)), shout(len(kinds))))
    D.heading('%s UNRESOLVED AS REGISTERED' % spelt(sum(ANCHOR[p] < FLOOR for p in P5))); D.heading('placebo UNRESOLVED on all %s' % spelt(len(held))); D.heading('UNRESOLVED ON ALL %s' % shout(len(held))); D.heading('THE %s PREDICTED CAP-OUTS' % shout(sum(b[0] > CAP for b in BAND.values()))); D.heading('TWO THINGS I OWE THE LEAD', 'the numbered list below it'); assert held == list(P5)
    D.phrase('(LZW plain $%.2f against a point of $%.2f' % (MED['LZW', 'plain'], BAND['LZW', 'plain'][0])); D.phrase('**RESOLVED — FreeList, %.3f×.**' % PREM['FreeList']); D.phrase('**UNRESOLVED BY CENSORING — Paxos, %.3f×.**' % PREM['Paxos'])
    D.phrase('needed a salt-diet median of $%.2f, above the $%.2f cap' % (FLOOR * MED['Paxos', 'plain'], CAP)); D.phrase('**UNRESOLVED AS REGISTERED — %s.**' % ', '.join('%s %.3f×' % (p, PREM[p]) for p in P5 if ANCHOR[p] < FLOOR))
    D.derived('## 3 ·', ['placebo median / plain median ' + ' · '.join('%s %.3fx' % (p, PLAC[p]) for p in P5)]); f, x = G['FreeList', 'salt-diet'], G['Paxos', 'salt-diet']; assert sum(c['end'] == 'LANDED' for c in f) == 2 and sum(c['end'] != 'LANDED' for c in x) == 1
    D.derived('## 4 ·', ['FreeList salt-diet predicted CAP-OUT in >= 2 of 3 ⇒ FALSIFIED (%s of three landed at or below the cap)' % WORD[2], 'Paxos salt-diet predicted CAP-OUT in >= 2 of 3 ⇒ NEAR-CAP (%s cap-out; median $%.2f* in [$%.2f, $%.2f))' % (WORD[1], MED['Paxos', 'salt-diet'], NEAR, CAP)])
    saw = {a: sum(c['arm'] == a and c['saw'] > 0 for c in C.values()) for a in ARMS}; tell = lambda s: 'placebo %d · plain %d · salt-diet %d' % (s['placebo'], s['plain'], s['salt-diet']); D.phrase('**the countdown was actually seen in %d** (%s;' % (sum(saw.values()), tell(saw)))
    over = sum(c['shared'] > 0 for c in C.values()); loud = sum(not c['quiet'] for c in C.values()); D.phrase('**%d shared the box with agy cells, %d were not quiet at fire**' % (over, loud)); D.phrase('window time was ' + shares())
    w = {a: sum(c['arm'] == a and c['waits'] > 0 for c in C.values()) for a in ARMS}; D.phrase(' · '.join('%s %d of 15' % (a, w[a]) for a in ARMS)); D.phrase('appears in %d of %d transcripts' % (sum(c['wrapper'] > 0 for c in C.values()), n))
    near = [c for c in x if c['end'] == 'LANDED' and c['usd'] > CAP * (1 - 0.013)]; D.phrase('(FreeList: one cap-out; Paxos: one cap-out and %s landings within 1.3 %% of the cap)' % WORD[len(near)]); bound = [q for q in MID if MID[q]['cut']]
    assert sorted(bound) == sorted([('Crc32', 'placebo'), ('FreeList', 'placebo'), ('LRU', 'placebo'), ('Paxos', 'salt-diet')]); D.phrase('The median cell is a bound in %s arms' % WORD[len(bound)]); assert all(SHARE(c) < 1 for c in C.values())
    # addendum 1: the exposure
    use, seen = read(INS, 'exposure/use.out'), read(INS, 'exposure/census.out'); X = 'ADDENDUM 1 — 2026-09-16'; D.heading('MEASURED USE: 0 OF %d' % n); D.heading('THE SAME %d CELLS IN TOKENS' % n)
    said = dict(re.findall(r'^([^#\t]+)\t(\d+)$', use, re.M)); of, = one(r'transcript files \(heads \+ sidechains\): (\d+)$', use); trees = re.findall(r'^(~/\S+)\t(\d+)\t(\S+)\t\S+$', seen, re.M); open_ = [(t, k) for t, k, how in trees if how == 'NOT-COVERED']
    D.derived(X, [' · '.join('%s %s' % (k, said[k]) for k in ('referee-posthoc', 'rescore-tool', 'withheld', 'saltbench-systems-v3-export')), 'CONTROL REQUIREMENTS.md %s of %s · files naming their own cell path %s of %s' % (said['CONTROL REQUIREMENTS.md'], of, said['CONTROL files naming their own cell path'], of),
        'second method: FOREIGN cell paths named %s' % said['FOREIGN cell paths named (distinct cells)']]); D.phrase('found %d withheld-shaped entries in %d top-level trees' % (sum(int(k) for _, k, _ in trees), len(trees))); D.phrase('`%s` (%s entries) and `%s` (%s)' % (open_[0] + open_[1])); D.heading('%s WITHHELD-CARRYING TREES' % shout(len(open_)))
    D.phrase('`/cells/` reads **%s** in the same file' % said['/cells/'])
    # addendum 2: the tokens, by the lane's own program
    Y = 'A2.2'; total = sum(c['T'] for c in C.values()); role = one(r'by ROLE +exec ([\d.]+)% · head ([\d.]+)%', LANE); way = one(r'by DIRECTION +cr ([\d.]+)% · output ([\d.]+)% · w1 ([\d.]+)% · w5 ([\d.]+)% · input ([\d.]+)%', LANE)
    ends = collections.Counter(c['end'] for c in C.values()); D.derived(Y, ['T %s over %d cells USD %.2f, DERIVED from those tokens' % (big(total), n, sum(c['usd'] for c in C.values())), 'ROLE head %s%% · exec %s%% (head/exec/wf: see the declared absence in A2.4)' % role[::-1],
        'DIRECTION cache_read %s%% · output %s%% · 1h-write %s%% · 5m-write %s%% · input %s%%' % way, 'POPULATION %d LANDED + %d CAP-COST; two quarantine directories (a FAILED-BUILD and a NO-RUN) are' % (ends['LANDED'], ends['CAP-COST'])]); D.words(Y, ['NOT cells and are excluded BY NAME, declared rather than silently skipped.'])
    med = lambda p, a, k: statistics.median(c[k] for c in G[p, a]); ratio = {(p, k): med(p, 'salt-diet', k) / med(p, 'plain', k) for p in P5 for k in ('T', 'out')}; mid = lambda k: statistics.median(ratio[p, k] for p in P5)
    D.derived('A2.3', ['%s %.3fx %.3fx %.3fx %.3fx%s' % (p, PREM[p], ratio[p, 'T'], ratio[p, 'out'], PREM[p], ' <- the one RESOLVED premium' if p in RESOLVED else '') for p in P5] + ['MEDIAN %.3fx %.3fx %.3fx' % (statistics.median(PREM.values()), mid('T'), mid('out'))], ['problem $ premium T premium output premium §2 as published'])
    pct = {a: 100 * per('out', a) / per('T', a) for a in ARMS}; per_T = {a: per('usd', a) / per('T', a) for a in ARMS}; D.phrase("plain's output share of T is %.3f %% against salt-diet's %.3f %%" % (pct['plain'], pct['salt-diet'])); D.phrase('plain is %.1f %% dearer PER TOKEN' % (100 * (per_T['plain'] / per_T['salt-diet'] - 1)))
    D.phrase('the OUTPUT premium is only %.3f×' % mid('out')); D.phrase('%d of %d cells carry an interrupted turn' % (sum(c['cut'] > 0 for c in C.values()), n)); D.phrase('**%d of the %d cells carry SONNET subagent records' % (sum(any('sonnet' in r['model'] for r in c['rows']) for c in C.values()), n)); rate = lane.RATES['claude-opus-5']; D.phrase('**%d× cache_read** (%.2f vs %.2f per M' % (rate['output'] / rate['cr'], rate['output'], rate['cr']))
    over = lambda c: sum(r['input'] * rate['input'] + r['w5'] * rate['w5'] + r['w1'] * rate['w1'] + r['cr'] * rate['cr'] + r['output'] * rate['output'] for r in c['rows']) / 1e6; wrong = [100 * (statistics.median(over(c) for c in G[q]) / MID[q]['usd'] - 1) for q in G]; assert min(wrong) >= 0
    D.phrase('over-stated **%d of 15 medians' % sum(x > 0.05 for x in wrong)); D.quoted('WHAT I DROVE AT THE OBJECT', 24, "the first signature's own drives", 'a197c555aba3'); D.quoted('I DID NOT READ THIS ADDENDUM', 26, "the second signature's own drives", '82841e6d1b72')
    # erratum 1
    D.phrase('%s of the five sit below parity (%s) and %s above (%s)' % (WORD[len(BELOW)], ', '.join(BELOW), WORD[len(ABOVE)], ', '.join(ABOVE))); more = {a: sum(c['arm'] == a and not c['saw'] and c['sub_saw'] > 0 for c in C.values()) for a in ARMS}; both = {a: saw[a] + more[a] for a in ARMS}
    D.phrase('in %s more cells a sub-agent read the file and saw it' % WORD[sum(more.values())]); D.phrase('%d of %d: %s' % (sum(both.values()), n, tell(both))); g = sorted(G['Paxos', 'plain'], key=lambda c: c['out']); assert g[0]['id'] == 'hc1pp03' and mid('out') == ratio['Paxos', 'out']
    D.phrase('`hc1pp03`, with %s cut turns, has %s output tokens, %.1f %% under the median of its arm' % (WORD[g[0]['cut']], big(g[0]['out']), 100 * (1 - g[0]['out'] / g[1]['out']))); D.phrase('could be as low as %.3f×' % (med('Paxos', 'salt-diet', 'out') / g[2]['out']))
    for key in ('T', 'usd'):      # in T and in dollars no plain median is a cut cell, and none stands closer below one than a sixth
        for p in P5:
            v = sorted(G[p, 'plain'], key=lambda c: c[key]); assert not v[1]['cut'] and not (v[0]['cut'] and v[0][key] > 0.83 * v[1][key]), (key, p)


CHECK = dict(crc32=crc32, freelist=freelist, lru=lru, lzw=lzw, paxos=paxos, stage1=stage1); PINS = dict(crc32=('b848188695cb', '31f92468c835'), freelist=('246fd5e88add', 'be480d10be45'), lru=('19b1d10149e2', 'e0823acd9c47'), lzw=('24ecd056394c', '638b448bdc87'), paxos=('01f5485dd26b', 'd98611160483'), stage1=('0d35a88982e1', '84c75bd6be2d'))
SECTIONS = dict(crc32='0 1 2 3 4 5 6 7 8', freelist='0 1 2 2.1 3 4 5 6 7 8', lru='0 1 2 3 3.1 4 5 6 7', lzw='0 1 2 3 3.1 4 5 6 7', paxos='0 1 2 3 4 5 6 7 8', stage1='0 1 2 3 4 5 6')      # written here, not read from the file
if sys.argv[1:] == ['--selftest']:      # as CI calls every program of the list, without a name: all six, side by side
    runs = {k: subprocess.Popen([sys.executable, os.path.abspath(__file__), k, '--selftest'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for k in CHECK}; said = {k: r.communicate()[0] for k, r in runs.items()}
    for k in CHECK: print('== %s, rc %d\n%s' % (k, runs[k].returncode, said[k]))
    blind = []
    with tempfile.TemporaryDirectory() as d:      # a path is a file to read: a copy that somebody hands in, whole and with one digit changed, by its path and after the short name
        for k, f in FILES.items():
            whole = read(H, f + '.md'); i = [m.start() for m in re.finditer(r'\d', whole)][-1]; copy = os.path.join(d, f + '.md')
            for text, want in ((whole, 0), (whole[:i] + str((int(whole[i]) + 1) % 10) + whole[i + 1:], 1)):
                with open(copy, 'w', encoding='utf-8') as g: g.write(text)
                for how in ([copy], [k, copy]):
                    if (subprocess.run([sys.executable, os.path.abspath(__file__), *how], capture_output=True).returncode != 0) != bool(want): blind.append('%s, %d words, a %s copy' % (k, len(how), 'broken' if want else 'whole'))
    print('== a copy by its path, read as it is: %s' % (blind or 'yes, each'))
    sys.exit(bool(blind) or any(r.returncode for r in runs.values()))
WHICH = {**{k: k for k in CHECK}, **{f + '.md': k for k, f in FILES.items()}}.get(os.path.basename(sys.argv[1]) if len(sys.argv) > 1 else '')      # a short name, or the path of the file itself, which stays: main reads it
if not WHICH:
    sys.exit(__doc__)
if sys.argv[1] in CHECK:
    del sys.argv[1]


def check(path):
    D = Doc(path); CHECK[WHICH](D)
    for no in SECTIONS[WHICH].split():
        D.heading('%s %s · ' % ('###' if '.' in no else '##', no), 'the number of a section')
    D.heading('HC STAGE 1', 'the name of the stage'); D.heading('PR #121', 'the pull request of the registration'); return D


main(check, os.path.join(H, FILES[WHICH] + '.md'), *PINS[WHICH])

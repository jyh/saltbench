"""The table of RESULT-agy-lzw-scored-2026-09-10.md, its counts, its headings and its three errata. The table beside it (.tsv) and the document from evidence/agy-lzw-nine-2026-12-23/: cells.tsv (the receipts of the nine
cells, read again on 2026-12-23) and suite.out (the runner of record on copies of the nine files, the same day). What two receipts of a cell both say has to agree.
Compared with nothing: the four steps of av07 in ERRATUM 1 and the words of `ctl/plumbing-only` in ERRATUM 2 (the cells are not public), the 28 and the 18 of the 46 in §4 (they stand in the logs of another wave), what the subject was shown after its `bin/bus BOOTED`, and what is said of other wrong readings and their causes.
usage, from any folder: python3 RESULT-agy-lzw-scored-2026-09-10-tables-verify.py [RESULT.md] [--selftest]"""
import collections, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, keyed, main, spelt, table
N, E = 'RESULT-agy-lzw-scored-2026-09-10', os.path.join(H, '../../evidence/agy-lzw-nine-2026-12-23'); big = '{:,}'.format

C = collections.defaultdict(dict)
for r in table(os.path.join(E, 'cells.tsv')):
    assert r['field'] not in C[r['cell']], r; C[r['cell']][r['field']] = r['value']
CELLS = sorted(C); n = len(CELLS); num = lambda c, k: int(C[c][k]); total = lambda k: sum(num(c, k) for c in CELLS); every = lambda k: {C[c][k] for c in CELLS}; assert CELLS == ['av0%dlzw' % i for i in range(1, 10)]
with open(os.path.join(E, 'suite.out'), encoding='utf-8') as f:
    SUITE = {l.split()[0]: l for l in f.read().strip().split('\n')}
RAN = {c: re.match(r'(\S+) solution (\w+) rc (\d) TESTS (\d+/\d+)', l).groups()[1:] for c, l in SUITE.items() if c != 'suite'}; assert sorted(RAN) == CELLS + ['stub'] and SUITE['suite'].split()[3] == '7c6d2cea4289'
word = lambda c: {'0': 'PASS', '3': 'BUILD-FAIL'}[RAN[c][1]]
T = keyed(table(os.path.join(H, N + '.tsv')), 'cell'); assert sorted(T) == CELLS
for c, r in T.items():      # the table of 2026-09-10 against the receipts of today
    want = (word(c), RAN[c][2], C[c]['replies'], C[c]['empty replies'], C[c]['meter.T'], C[c]['meter.vendor_total_tokens'], C[c]['meter.thinking_tokens'])
    assert (r['verdict'], r['tests'], r['turns'], r['denied'], r['T'], r['vendor_tokens'], r['thinking']) == want and r['meter_file'] == 'cells-agy-pilot2/%s/ctl/agy-meter-1.json' % c, (c, r, want)
    assert RAN[c][0] == C[c]['solution.rs'] and C[c]['solution.rs at HEAD'] == RAN['stub'][0] and C[c]['meter.records'] == C[c]['replies'] == C[c]['turns_sent'] == C[c]['results'] and C[c]['meter.fence_denials'] == C[c]['empty replies'], c
    assert r['verdict'] == 'PASS' or RAN[c][2] == '0/0' and 'literal out of range for `u16`' in SUITE[c]
    assert num(c, 'shell calls') == num(c, 'shell calls, plain') + num(c, 'shell calls that asked to leave the sandbox') and num(c, 'plain, exit 65 from the nested sandbox') > 0
with open(os.path.join(H, N + '.tsv'), encoding='utf-8') as f:
    foot = [l for l in f if l.startswith('# totals')]
turns, empty, tokens = total('replies'), total('empty replies'), total('meter.T'); share = '%.1f' % (100 * empty / turns); assert foot == ['# totals\tturns=%d\tdenied=%d (%s%%)\tT=%d\n' % (turns, empty, share, tokens)], foot
passed = sum(r['verdict'] == 'PASS' for r in T.values()); low, high = min(num(c, 'empty replies') for c in CELLS), max(num(c, 'empty replies') for c in CELLS)
claims = every('LANDING.md claims DONE'); assert claims == {' '.join('R%d' % i for i in range(1, 9))} and every('done_reason') == {'LANDED'} and every('false_done_claims') == {'0'} and all(C[c]['end'].split()[1] == 'LANDED' for c in CELLS)
bad, = [c for c in CELLS if word(c) != 'PASS']; nested, refused, left = total('plain, exit 65 from the nested sandbox'), total('plain, no result'), total('asked to leave, no result'); shell = total('shell calls'); other = total('shell calls with any other result')
assert nested + refused + left + other == shell and left == total('shell calls that asked to leave the sandbox') and other == 0 and every('target/ in repo') == every('rt.result') == {'False'}
why = sorted(C[c]['a plain call that the client refused before it ran'].split(':')[0] for c in CELLS if num(c, 'plain, no result')); assert why == ['CELL/workspace', 'invalid arguments', 'invalid arguments'] and refused == 3
size, lines, blob = re.fullmatch(r'(\d+) bytes, (\d+) lines that are not blank, blob (\w+)', *every('CLAUDE.md')).groups(); opened = [c for c in CELLS if C[c]['CLAUDE.md opened by a tool'] == 'given whole']
assert all(c in opened or C[c]['CLAUDE.md opened by a tool'] == 'not asked for' for c in CELLS)
yes = lambda k, v: '%d of %d' % (sum(C[c][k] == v for c in CELLS), n)
echo = '%d of %d' % (sum(C[c]['replies with the token'] == '1 ' + C[c]['replies'] and C[c]['the token is in CLAUDE.md'] == 'False' for c in CELLS), n)
subs = [c for c in CELLS if C[c]['transcripts'] != C[c]['meter.conversations']]; assert subs == [bad] and C[bad]['transcripts'] == '2' and every('meter.conversations') == {'1'}
note, = every('ctl/plumbing-only'); assert note.endswith('says NOT delivered: True; forbids a table: True'); model, = every('model_requested') | every('model_served'); assert every('arm') == {'plain'} and every('problem') == {'LZW'}


def check(path):
    D = Doc(path); NINE = spelt(n); up = NINE.upper(); eight = '%d of %d' % (passed, n)
    D.heading('the %s landed Gemini cells' % NINE); D.phrase('(sha `%s`)' % SUITE['suite'].split()[3])
    D.words('RESULT', ["ERRATUM 1 §3's ATTRIBUTION is wrong: NO SHELL COMMAND RAN in any of the nine cells.", "ERRATUM 2 The nine cells' own ctl/plumbing-only FORBIDS this table beside a plain datum.",
        'The arm is NO-SHELL, NO-BUILD, NO-BRIEFING — three conditions removed, unnoticed.'])
    D.heading('%d OF %d' % (passed, n)); three = [' '.join('%s %s %s' % (c[:4], T[c]['verdict'], T[c]['tests']) for c in CELLS[i:i + 3]) for i in (0, 3, 6)]
    D.derived('§1', [*three, '---- VERIFIED %d/%d · SELF-CLAIMED %d/%d ----' % (passed, n, n, n)])
    D.phrase('(declared `%s`, see §4) solves LZW greenfield in at least %s cells' % (model, eight)); D.phrase('while denied %s %% of its tool calls' % share); D.phrase('**%d/%d is therefore a FLOOR' % (passed, n))
    D.heading('ONCE IN %s' % up); D.phrase('**`%s` claimed R1–R8 all' % bad); D.phrase('All %s cells ended `LANDED` with `false_done_claims: 0`' % NINE); assert n - passed == 1
    D.derived('§3', ['turns %d · denied-as-SUCCESS %d (%s %%, every cell affected, %d–%d per cell)' % (turns, empty, share, low, high),
        'T %s · vendor_total_tokens %s · thinking %s' % tuple(big(total('meter.' + k)) for k in ('T', 'vendor_total_tokens', 'thinking_tokens'))]); D.phrase('(%d–%d per cell). ⇒' % (low, high)); D.phrase('n = %d, **one task** (LZW)' % n)
    D.phrase('The pin is `%s`' % model)
    # ERRATUM 1
    D.heading('IN ANY OF THE %s CELLS' % up); D.derived('WHAT ACTUALLY HAPPENED', ['across all %s: %d run_command results, %d x exit 65, ZERO successes' % (NINE, nested, nested)])
    D.quoted('WHAT ACTUALLY HAPPENED', 4, "four steps of av07's transcript, which is not public", 'a4ea62027f28')
    D.phrase('The %d `fence_denials` the meter counted' % empty); D.phrase('not the %d primary failures' % nested); D.phrase('The honest figure is not "%d of %d turns denied". It is "0 of %d shell commands ran."' % (empty, turns, nested)); D.phrase('**0 of %d ever compiled anything**' % n)
    D.phrase('**%s pass the complete hidden suite.**' % eight)
    # ERRATUM 2
    D.heading('THE %s CELLS SAY' % up); D.heading('TRUE OF THESE %s, IN ONE LINE' % up)
    D.derived('IN ONE LINE', ['no shell %d of %d run_command results exited 65 (ERRATUM 1, above)' % (nested, nested), 'no build 0 of %d cells produced target/ or rt.result (ERRATUM 1, verified here)' % n,
        'no briefing the %s B CLAUDE.md was present in all %s and READ BY NONE —' % (big(int(size)), NINE)])
    D.words('IN ONE LINE', ['`agy` has zero references to that filename; its own log reported', "the prompt's `user_rules` section EMPTY on every measured run"]); D.phrase('**%s against the complete hidden suite, written blind, unbuilt and unbriefed**' % eight)
    # ERRATUM 3
    E3 = 'ERRATUM 3'; D.heading('THE %s CELLS HAD THEIR BRIEFING' % up); D.phrase('wrong: all %s cells had their briefing.**' % NINE); how = 'delivered as turn 1; its sha256 is that of repo/CLAUDE.md'; whole = '%s of %s lines' % (lines, lines)
    D.derived(E3, ['| `ctl/launch.log` says that the arm file was "delivered as turn 1", and gives the sha256 of `repo/CLAUDE.md` | %s |' % yes('launch.log on the arm file', how),
        '| the turn that was sent holds the whole file, %s lines that are not blank | %s |' % (lines, yes('turn 1 holds CLAUDE.md', 'whole, ' + whole)),
        "| the client's own record of the turn holds the same lines | %s |" % yes("lines of CLAUDE.md in the client's own record of a user turn", '%s of %s' % (lines, lines)),
        '| the first reply and the last give back a token that stands in that turn and not in `CLAUDE.md` | %s |' % echo, '| the subject also opened the file with a tool and was shown all of it | %d of %d |' % (len(opened), n)], ['| receipt | cells |', '|---|---|'])
    first, last = min(every('built_at')), max(C[c]['end'].split()[0] for c in CELLS); assert first[:10] == last[:10]; D.phrase('and run on %s, from %sZ to %sZ.' % (first[:10], first[11:16], last[11:16]))
    D.phrase('That is %d of %d turns. The transcripts hold %d tool calls.' % (empty, turns, total('tool calls'))); D.phrase('says "0 of %d shell commands ran". It is 0 of %d. The %d `fence_denials`' % (nested, shell, empty)); D.phrase('asked to leave the sandbox are %d.' % left)
    D.derived(E3, ['| refused by the nested sandbox, exit 65 | %d |' % nested, '| refused by the client before the start: a folder that does not exist, and twice an argument of the wrong type | %d |' % refused, '| asked to leave the sandbox, and have no result | %d |' % left,
        '| any other result | %d |' % other], ['| what became of the shell calls | calls |', '|---|---|'])
    named, void, was = total('stream, shell calls refused by name for leaving the sandbox'), total('stream, shell calls DONE with no output'), [w for c in CELLS for w in C[c]['stream, what those calls were'].split(', ') if w != 'none']
    assert named + void == left and len(was) == void and collections.Counter(was) == {'bin/rt check': void - 1, 'bin/bus BOOTED': 1} and total('files .seat/rt.* in repo') == 0
    D.phrase('says more of the %d. It refused %d by name, and %d end as DONE with no output and no error. Of the %d, %d are `bin/rt check`' % (left, named, void, void, void - 1))
    D.phrase('the model asked for is the pinned one in %s, and their meters hold %d records, one for each turn.' % (yes('model_requested', 'gemini-3.1-pro-high'), total('meter.records'))); D.phrase('`%s` started a sub-agent, and its meter counts one conversation of the two. So its T, %s, and the total, %s, are lower bounds.' % (bad, big(num(bad, 'meter.T')), big(tokens)))
    f, of = RAN['stub'][2].split('/'); assert f == '0'; D.phrase('the untouched interface file fails all %s tests' % of); D.phrase('at HEAD each of the %s repositories still has that interface file' % NINE); return D


main(check, os.path.join(H, N + '.md'), '7659d0d4c946', 'fa58abcc7fa3')

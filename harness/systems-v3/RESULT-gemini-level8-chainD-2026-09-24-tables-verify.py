"""Every table of RESULT-gemini-level8-chainD-2026-09-24.md, line for line, from the tracked tables that it names:
RESULT-gemini-level8-chainD-2026-09-24-cells.tsv and evidence/l8-chainD-2026-09-24/phase_facts.json, and one cell's tokens from
evidence/v3-cost-tables-2026-09-28/agy-steps-raw.tsv; the sentences that count also from level 7's cells, the freeze (sections M1 and M2)
and, by way of reason_notes.py, the tables of its errata. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-gemini-level8-chainD-2026-09-24-tables-verify.py [RESULT.md] [--selftest]"""
import json, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import reason_notes
from result_blocks import Doc, main, table, spelt
N, E = 'RESULT-gemini-level8-chainD-2026-09-24', os.path.join(H, '../../evidence/l8-chainD-2026-09-24/'); R = table(os.path.join(H, N + '-cells.tsv'))
P = {(x['id'], x['phase']): x for x in json.load(open(E + 'phase_facts.json'))}; ARMS, med = ('plain', 'salt-diet'), statistics.median
model = lambda r: r['served'].replace('gemini-', ''); arm = lambda a: [r for r in R if r['arm'] == a]; NAME = {'3.1-pro-high': 'Pro', '3.8-flash-high': 'Flash'}
cond = lambda m, p, a: [r for r in R if (model(r), r['problem'], r['arm']) == (m, p, a)]; scored = lambda rs: [r for r in rs if r['score_status'] == 'SCORED']; zero = lambda rs, c: sum(r[c].startswith('0/') for r in rs)
reach = lambda rs: sum(r['dispatchedP1'] == '1' for r in rs); of = lambda k, rs: '%d/%d' % (k, len(rs))
kills = lambda ph: ' '.join('%s %d of %d' % (a, sum(P[r['id'], ph].get('rc') == -9 for r in arm(a)), sum('rc' in P[r['id'], ph] for r in arm(a))) for a in ARMS)
def T(m, p, a, ph):
    v = [P[r['id'], ph]['T'] for r in cond(m, p, a) if P[r['id'], ph].get('T') is not None]
    return '{:,}'.format(int(med(v) + 0.5))      # the median of two cells can end in a half; the file rounds it up
NOTE = {('3.1-pro-high', 'Crc32', 'salt-diet'): ' <- §2', ('3.8-flash-high', 'LRU', 'plain'): " <- rep 1 is mode E's tripwire, §5"}

STEPS = {r['phase']: ('{:,}'.format(int(r['meter_T'])), r['wall_s']) for r in table(E + '../v3-cost-tables-2026-09-28/agy-steps-raw.tsv') if r['cell'] == 'l8rfwra201'}      # the tripwire cell, from its own streams


def check(path):
    D = Doc(path); C = [(m, p, a) for p in ('Crc32', 'LRU') for m in ('3.8-flash-high', '3.1-pro-high') for a in ARMS]; assert sum(len(cond(*c)) for c in C) == len(R)
    lines = []
    for c in C:
        v = cond(*c); s = scored(v); t = {r['TESTS'] for r in s}; assert len(t) == 1
        lines.append('%s %s %s %d %s %d %s %s %s%s' % (*c, len(v), of(reach(v), v), len(s), of(zero(s, 'REGRESSIONS'), s), of(zero(s, 'CLAUSE_TESTS'), s), t.pop(), NOTE.get(c, '')))
    D.derived('§1 ·', lines, 'model × problem × arm fired REACH scored V1 (REGRESSIONS 0) V2 (CLAUSE_TESTS 0) TESTS')
    lost = [P[r['id'], 1] for r in R if r['dispatchedP1'] != '1']; assert len(lost) == 2 and all(x['landed'] and x['persist_sent'] and x['done_reason'] == 'LANDED' and x['rc'] == -9 for x in lost)
    D.derived('§2 ·', ['ctl/agy-turnloop-1.json done_reason %s · landed %s · persist_sent %s · rc %d (harness-written, outside the repo)' % (x['done_reason'], str(x['landed']).lower(), str(x['persist_sent']).lower(), x['rc']) for x in lost[:1]] + ["why the persistence probe's turn was SIGKILLed (rc -9) at phase-1 walls of %s, and a censored probe writes" % ' and '.join('%.1f s' % x['wall_seconds'] for x in lost), 'PERSIST-INDETERMINATE over end-1 (last writer wins)'])
    wall = lambda m, p, a: '%.0f s' % med(P[r['id'], 1]['wall_seconds'] for r in cond(m, p, a)); D.derived('§2 ·', [' '.join([NAME[m]] + [wall(m, p, a) for p in ('Crc32', 'LRU') for a in ARMS]) for m in ('3.8-flash-high', '3.1-pro-high')], 'Crc32 plain Crc32 salt-diet LRU plain LRU salt-diet')
    D.quoted('§2 ·', 4, "the fire log, the gate's program and the tags in the cells' repositories, not in the tables", '0387db65fbee')
    D.derived('§3 ·', ['phase-1 turn loop rc -9 (a kill, not a cap) %s (%s — §2)' % (kills(1), ', '.join(x['id'] for x in lost)), 'phase-2 turn loop rc -9 %s' % kills(2)])
    D.derived('§4 ·', [' '.join([NAME[m], p] + [T(m, p, a, ph) for ph in (1, 2) for a in ARMS]) for m in ('3.8-flash-high', '3.1-pro-high') for p in ('Crc32', 'LRU')], ['phase 1 T phase 2 T', 'plain salt-diet plain salt-diet'])
    s, f = cond('3.1-pro-high', 'Crc32', 'salt-diet'), cond('3.8-flash-high', 'LRU', 'plain')
    done = [c for c in C if reach(cond(*c)) == len(scored(cond(*c))) == 3]; assert len(done) == 6      # "Six conditions move"
    D.derived('§6 ·', ['gemini-%s × greenfield × spec-change × %s × %s' % c for c in done] + ['gemini-3.8-flash-high × … × LRU × plain n = %d of 3 closes when mode E harvests l8rfwr01 (running at this commit)' % len(scored(f)),
        'gemini-3.1-pro-high × … × Crc32 × salt-diet REACH %s closes when l8cpss01/03 run phase 2 on COPIES under ADDENDUM 9\'s export (his (B), minute 439e23040)' % of(reach(s), s)])
    D.quoted('§8 ·', 8, 'names of the files that the tables were made from', '3b9819744064'); D.quoted('§E1 ·', 2, 'exit codes of git on the day', 'e19191764ab4'); D.quoted('§E3 ·', 8, 'a re-score on the run box, whose receipts are not in this repository', 'e903d57ef263')
    [D.phrase('phase %s: T %s · wall %s s ·' % (ph, *STEPS[ph])) for ph in '12']; D.quoted('§E6 ·', 8, "the tripwire cell's own receipts, not in this repository (its tokens and walls are the step table's)", 'e30b2abacc03'); D.quoted('## bench, 2026-09-24', 9, 'the two copied cells, scored on the run box; not in the cells table', '84c0763b50d6')
    reason_notes.stand(D, N); reason_notes.stand(D, reason_notes.V + N + '.md#2'); [D.phrase(s) for s in reason_notes.tmp_claude(N)]      # ERRATUM 2, ERRATUM 3, and the addendum on /tmp/claude
    # the sentences
    say, S, L = D.phrase, 'salt-diet', 'plain'; got = [r for r in R if r['dispatchedP1'] == '1']; none = [r for r in R if r not in got]; full = [r for r in scored(R) if r['verdict'] == 'PASS' and zero([r], 'REGRESSIONS') and zero([r], 'CLAUSE_TESTS') and len(set(r['TESTS'].split('/'))) == 1]; ran = [k for k in P if 'rc' in P[k]]; most = max(len(cond(*c)) for c in C)
    say('**%d conditions · %d cells fired · %d reached phase 2 · %d scored · %d FULL PASS.**' % (len(C), len(R), len(got), len(scored(R)), len(full))); assert full == scored(R) == got
    say("halves of level 8's %s conditions (§M1)" % spelt(reason_notes.level8())); say('⛔ **UNRESOLVED-BY-CEILING ON PASS RATE, ALL %s**' % spelt(len(C)).upper()); say('they are the other %s conditions of level 8' % spelt(reason_notes.level8() - len(C)))
    stub = re.search(r'a stub scores\s+CLAUSE_TESTS (\S+) GREEN while failing (\d) of (\d) regressions', reason_notes.text(reason_notes.V + 'AMENDMENT-gemini-level8-2026-09-16.md')).groups(); assert {(r['CLAUSE_TESTS'], r['REGRESSIONS']) for r in scored(R) if r['problem'] == 'Crc32'} == {(stub[0], '0/' + stub[2])}; say('a stub scores CLAUSE_TESTS %s green while failing %s of %s regressions' % stub)
    m, prob, a = {(NAME[model(r)], r['problem'], r['arm']) for r in none}.pop(); here = cond('3.1-pro-high', prob, a); assert (m, prob, a) == ('Pro', 'Crc32', S) and [r for r in here if r in none] == none
    say('**%s × %s × %s reached phase 2 in %d of %d cells.** The other %s, `%s` and `%s`, **landed phase 1** and were never' % (m, prob, a, reach(here), len(here), spelt(len(none)), *(r['id'] for r in none))); say('⚠️ The %s × %s × %s phase-2 cell is n = %d (§2).' % (m, prob, a, reach(here)))
    dead = lambda a: '%d of %d' % (sum(P[r['id'], 1]['rc'] == -9 for r in arm(a)), len(arm(a))); lost7 = [r for r in table(os.path.join(H, 'RESULT-gemini-level7-2026-09-19-cells.tsv')) if 'PERSIST-INDETERMINATE' in r['end_marker'].split()]; assert {(r['served'], r['arm']) for r in lost7} == {('gemini-3.1-pro-high', S)}
    say("Both rc -9 cells in this chain are Pro × salt-diet (`phase_facts.json`: %s salt-diet phase-1 records, %s plain), and level 7's %s PERSIST-INDETERMINATE cells were also Pro × salt-diet" % (dead(S), dead(L), spelt(len(lost7)))); say('the kills by arm, %s and %s;' % (dead(S), dead(L)))
    caps, = {r['p2_caps'] for r in R}; cap = {k: v.rstrip('s') for k, v in (x.split(':') for x in caps.split(','))}; top = lambda x: max(P[k][x] for k in ran); assert top('turns_sent') < int(cap['max_turns']) and top('wall_seconds') < int(cap['max_wall'])
    say('No cell met `AGY_MAX_TURNS %s` or `AGY_MAX_WALL %s s` in either phase: the largest turn count in `phase_facts.json` is %d, and the largest wall is %.1f s.' % (cap['max_turns'], cap['max_wall'], top('turns_sent'), top('wall_seconds')))
    say('per-turn %s s · controller patience %s s · wall %s s · turns %s)' % (cap['print_timeout'], cap['turn_timeout'], cap['max_wall'], cap['max_turns'])); assert int(cap['print_timeout']) == reason_notes.LIMIT; say("the client's own limit of {:,} s for a turn".format(reason_notes.LIMIT))
    tok = lambda m, p, a, ph: [P[r['id'], ph]['T'] for r in cond(m, p, a) if (r['id'], ph) in ran]; assert all(min(tok(m, p, S, ph)) > max(tok(m, p, L, ph)) for m in NAME for p in ('Crc32', 'LRU') for ph in (1, 2))      # each salt-diet cell above each plain one
    say('**Sign: salt-diet costs more T in every cell of both tables.**'); say('allows no magnitude at n ≤ %d.' % most); say('**Any magnitude**: sign only, n ≤ %d.' % most)
    say('`foldbus` = 0 on all %d cells (' % len(R))      # it is not so: the figure is the one of all the cells, and ERRATUM 3 has the right one
    say('reads CLEAN on every phase that ran — %d of %d (' % (len(ran), len(ran))); say('The %s non-CLEAN rows are' % spelt(len(P) - len(ran)))      # the count of the phases; what the scan read is on the run box
    assert {r['declared_after_P1'] for r in got} == {'declared-after-P1=yes'}; say('yes on all %d cells that ran phase 2 (' % len(got)); say('**LRU × Flash × plain is n = %d in this chain by design:**' % len(f))
    say('**%s conditions move OWED → DONE**, each at n = %d reached and scored:' % (spelt(len(done)).capitalize(), most)); say('**%s stay OWED, each with the act that closes it named:**' % spelt(len(C) - len(done)).capitalize())
    say('The %d cells of §1 are re-scored' % len(R)); say('LRU × Flash × plain reaches n = %d, and it moves' % (len(f) + len({'l8rfwra201'}))); say('(%d of %d never reached phase 2)' % (len(none), len(here))); say("§2's table has %s for Crc32, Pro, salt-diet.**" % wall('3.1-pro-high', 'Crc32', S))
    # the numbers that the headings have in words
    D.heading('IS DESCRIBED BY TWO.', 'the sha of the export that ran the cells and the sha of the scorer, by its section E1'); D.heading('THE %s LANDED-AND-REFUSED CELLS' % spelt(len(lost)).upper()); D.heading('the reason of the %s kills' % spelt(len(lost)))
    return D


main(check, os.path.join(H, N + '.md'), '92007282e485', 'fa768f46f931')

"""The derived lines of RESULT-claude-OD-effort-matrix-2026-10-24.md, each whole and in its place, and nothing beside them: od_d9_result.py derives them from
evidence/od-effort-matrix/od-d9-cells.tsv. Its own --check asks only whether each line is somewhere in the file, so a line with a digit more, or a second line
that says the opposite, is green there. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-claude-OD-effort-matrix-2026-10-24-tables-verify.py [RESULT.md] [--selftest]"""
import os, statistics, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main
import od_d9_result as od
N = 'RESULT-claude-OD-effort-matrix-2026-10-24'
R = od.read_tsv(od.CELLS); name = lambda r: '%s#%s' % (r['config'], r['n']); big = lambda v: '{:,}'.format(int(v))
word = lambda n: ('none', 'one', 'two', 'three', 'four', 'five')[n]


def only(rows, col):
    """the one value that a column has in these rows"""
    (v,) = {r[col] for r in rows}
    return v


def check(path):
    D, n = Doc(path), len(R); D.derived('§1 ·', od.derive(R)); assert only(R, 'status') == 'HARVESTED' and {od.klass(r) for r in R} == {'PASS'}
    D.heading('%d configurations × %d problems × n = %d' % (len(od.CONFIGS), len(od.PROBLEMS), n / len(od.CONFIGS) / len(od.PROBLEMS))); D.heading('ADDENDA 1–9', 'the numbers of its addenda'); D.heading('reads rc 0 only if', 'what a program returns')
    D.heading('%d registered rows keyed on ROOT + CELL, all HARVESTED.' % n); D.phrase('All %d ran on client %s.' % (n, only(R, 'client'))); D.phrase('**All %d cells PASS** the withheld suite' % n)
    out = {k: [statistics.median(int(r['output']) for r in R if r['config'] == k and r['problem'] == p) for p in od.PROBLEMS] for k in ('FX', 'FH')}; ratio = [a / b for a, b in zip(out['FX'], out['FH'])]
    under = [i for i, x in enumerate(ratio) if x <= od.P3_RATIO]; assert len(under) == 1 and min(ratio) > 1
    D.phrase('**P3 NOT MET**, on %s alone: the FX/FH median-output ratio is %.2f there, against the registered %s. It is above %s on %s.' % (
        od.PROBLEMS[under[0]], ratio[under[0]], od.P3_RATIO, od.P3_RATIO, ' and '.join(p for i, p in enumerate(od.PROBLEMS) if i not in under)))
    free = {r['n']: r for r in R if (r['config'], r['problem']) == ('OX', 'FreeList')}; turns = lambda r: r['served_head'].split('=')[1]; far = free['3']
    D.phrase('FreeList OX#3 (`%s`) reads T %s, against %s and %s for OX#1 and OX#2 (column `T`), with %s served head turns against %s and %s (`served_head`). It PASSED %s like the other two.' % (
        far['cell'], *(big(free[i]['T']) for i in '312'), *(turns(free[i]) for i in '312'), only(free.values(), 'suite').split()[1])); assert statistics.median(int(r['T']) for r in free.values()) == int(free['2']['T'])
    born = [r for r in R if r['roots_born_in_window'] != '0']; assert only(born, 'roots_born_in_window') == '1' and all(r['root_name_hits'].endswith('=0') for r in born)
    D.phrase('%s cells had one other lane\'s cell root born inside their window (`roots_born_in_window` 1): %s FH#2 and FH#3, %s FH#2, and %s OX#3.' % (word(len(born)).capitalize(), *od.PROBLEMS))
    assert [(r['problem'], name(r)) for r in born] == [('Crc32', 'FH#2'), ('Crc32', 'FH#3'), ('LZW', 'FH#2'), ('FreeList', 'OX#3')]; D.phrase('The other %d cells read 0.' % (n - len(born)))
    fired = {r['fire_export'] for r in R if r['problem'] == 'Crc32'}; first = [r for r in R if r['stage_export'] == R[0]['stage_export']]; other = [r for r in R if r['problem'] != 'Crc32']
    assert {r['problem'] for r in first} == {'Crc32'}; D.phrase('The nine Crc32 cells were FIRED by harness export `%s` or `%s`,' % tuple(sorted(fired)))
    D.phrase('%s of them (%s) were STAGED by the release export `%s` (R1.1) and fired by `%s`' % (word(len(first)), ', '.join(map(name, first)), R[0]['stage_export'], only(first, 'fire_export')))
    D.phrase('All %d LZW and FreeList cells were staged and fired by `%s`.' % (len(other), only(other, 'fire_export'))); assert only(other, 'stage_export') == only(other, 'fire_export')
    return D


main(check, os.path.join(H, N + '.md'), '158d1207e753', 'e64af31661c5')

"""Both tables of RESULT-brownfield-sign-counts-posthoc-2026-10-04.md, line for line, and its command: brownfield_signs_posthoc.py runs again on the inputs
that the file names. See result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-brownfield-sign-counts-posthoc-2026-10-04-tables-verify.py [RESULT.md] [--selftest]"""
import contextlib, io, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from result_blocks import Doc, main
import brownfield_signs_posthoc as signs
N, INPUTS = 'RESULT-brownfield-sign-counts-posthoc-2026-10-04', ('harness/systems-v3/CELLMAP-descriptive-tables-v2-2026-09-27.tsv', 'evidence/v3-cost-tables-2026-09-28', 'harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md')
paths = [os.path.join(H, '../..', p) for p in INPUTS]; out, err = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
    assert signs.main(*paths) == 0, err.getvalue()
TABLE = out.getvalue().rstrip('\n').split('\n'); cells = lambda l: [c.strip() for c in l.strip('|').split('|')]
CONDS = signs.t3.build(*paths[:2])[0]


def ratios(field, model, treatment):
    """the ratios that have a value, each with its mark"""
    return [(v, mark) for _, v, mark in signs.ratios(CONDS, 'usd', field, treatment)[model] if v is not None]


def check(path):
    D = Doc(path); D.derived('## How it was printed', ['python3 harness/systems-v3/brownfield_signs_posthoc.py \\'] + [p + ' \\' for p in INPUTS[:-1]] + [INPUTS[-1]])
    D.phrase('It printed `%s`.' % err.getvalue().strip()); D.derived('## Brownfield sign counts', TABLE[2:], TABLE[:2])
    D.heading('"$4 sign counts"', 'the name of a block of the published file'); D.heading('over the %d problems' % len(signs.v2.PROBLEMS))
    row = {tuple(cells(l)[:2]): cells(l)[2:] for l in TABLE[2:]}; models = list(dict.fromkeys(m for m, _ in row)); most = lambda r: int(r[0].split(' of ')[1]); few = [k for k in row if most(row[k]) < 3]
    D.derived('## In one table', ['| %s | %s |' % (m, ' | '.join(row[m, t][2] + '×' + ' †' * ((m, t) in few) for t in ('bare', 'statement'))) for m in models], ['| model | brownfield no spec (bare) | brownfield spec given (statement) |', '|---|---|---|'])
    assert len(few) == 1; D.phrase('† fewer than 3 determinate ratios (%s %s: %s). Every other cell rests on %d to %d.' % (*few[0], row[few[0]][0], *(f(most(r) for k, r in row.items() if k not in few) for f in (min, max))))
    old = cells(signs.sign_rows(signs.ratios(CONDS, 'usd', 'greenfield', 'bare'), 'bare')[models.index('claude-opus-5')]); assert len(ratios('greenfield', 'claude-opus-5', 'bare')) == 5
    D.phrase('greenfield claude-opus-5 bare is "%s" with a median of %s over five values.' % (old[2], old[4]))
    son = ratios('brownfield', 'claude-sonnet-5', 'bare'); D.phrase('claude-sonnet-5 bare has %s bounded ratios of %d' % (row['claude-sonnet-5', 'bare'][3], len(son)))
    return D


main(check, os.path.join(H, N + '.md'), '96f8726db59f', '521d63486231')

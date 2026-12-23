#!/usr/bin/env python3
"""The meter's mark VOID(UNMETERED-EXECUTOR) in the cost table of the Claude cells: is a sub-agent without a price behind it? calls.tsv (made by calls.py) says what became of every call.
usage, from any folder: mark.py [--check]   the tables against each other, the two cells' figures in the cost tables, and the census note against them;  --text: the note;  --selftest
Not seen: whether calls.tsv is what the run box has, and whether the file of a sub-agent is whole."""
import csv, io, os, re, sys, textwrap
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); HERE = 'evidence/unmetered-executor-mark-2026-12-23/'
CALLS, COST, CENSUS = HERE + 'calls.tsv', 'evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv', 'harness/systems-v3/CENSUS-full-matrix-2026-09-14.md'
PRICES = 'harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md'
MARK, CUT = 'VOID(UNMETERED-EXECUTOR)', 'VOID(UNDERSTATED)'


def tree(over=()):
    over = dict(over); out = {}
    for p in (CALLS, COST, CENSUS, PRICES):
        if p in over: out[p] = over[p]; continue
        with open(os.path.join(ROOT, p), encoding='utf-8') as f: out[p] = f.read()
    return out


def facts(T):
    """the two tables, joined by root and cell, after every sentence of the note has been asked of them"""
    calls, cost = ({(r['root'], r['cell']): r for r in csv.DictReader(io.StringIO(T[p]), delimiter='\t')} for p in (CALLS, COST)); n = {k: {c: int(v) for c, v in r.items() if c not in ('root', 'cell', 'why')} for k, r in calls.items()}
    assert len(calls) == T[CALLS].count('\n') - 1 and set(calls) == set(cost), 'the two tables do not have the same cells'
    for k, r in n.items():
        assert r['calls'] == r['transcript'] + r['refused'] + r['other'], '%s: its calls do not add up' % k[1]
        assert not r['other'], '%s: a call without a transcript that the client did not refuse' % k[1]
        assert not r['unnamed'] and r['files'] == r['transcript'], '%s: a file of a sub-agent that no call names' % k[1]
        assert not r['nested'], '%s: a sub-agent called another one' % k[1]
        assert (MARK in cost[k]['void']) == (r['calls'] > r['files']), '%s: the mark is not where a call has no file' % k[1]
    return calls, cost, n


def note(T):
    calls, cost, n = facts(T); hit = sorted(k for k in n if n[k]['refused']); total = lambda c: sum(r[c] for r in n.values())
    assert len(hit) == 2 and all(n[k]['refused'] == 1 and calls[k]['why'] == 'InputValidationError:description' for k in hit), 'the note speaks of two cells with one refused call each'
    fs, zp = hit; assert (fs[1], zp[1]) == ('clbbfs01', 'clbbzp01') and cost[zp]['void'] == MARK and CUT in cost[fs]['void'], 'the note speaks of these two cells and their other mark'
    for k, bound in ((zp, ''), (fs, '≥ ')):
        assert re.findall(r'\| %s \| (≥ )?([\d.]+) \| ' % k[1], T[PRICES]) == [(bound, '%.4f' % float(cost[k]['COST']))], '%s: the cost tables do not print its price once, %s' % (k[1], 'as a bound' if bound else 'as exact')
    say = lambda k: '`%s` (%d calls, %d file%s)' % (k[1], n[k]['calls'], n[k]['files'], 's' * (n[k]['files'] != 1))
    return '## ADDENDUM 61, NOTE 1 (2026-12-23, bench) — appended; no count of this census and no figure moves\n' + '\n'.join(textwrap.wrap(
        'ADDENDUM 61 left open whether a sub-agent of `clbbzp01` ran without being counted. None did. The meter sets the mark `%s` when a cell called a sub-agent more often than there are files of sub-agents, and two of the %d Claude cells of the cost table have it: %s and %s. '
        'In both, the call too many is one that the client refused because its `description` was missing: nothing started, so no price is missing. The opposite case, a sub-agent without a transcript that another file hides from the meter, is in none of the %d cells: '
        'their main sessions made %d calls, %d have a transcript of their own, %d were refused, and no transcript is left over. No sub-agent called another one. So the figure of `clbbzp01`, the median of plain in block SB ($%.2f, %s T), leaves out no sub-agent. '
        'The cost tables print it as exact. `clbbfs01` keeps its other mark, of an interrupted turn, and its `≥`. The tables do not read this mark, so nothing in them changes. Found afterwards, not registered. Source: `%s`.'
        % (MARK, len(n), say(zp), say(fs), len(n), total('calls'), total('transcript'), total('refused'), float(cost[zp]['COST']), format(int(cost[zp]['T']), ','), HERE), 150, break_long_words=False, break_on_hyphens=False))


def check(T):
    try: want = note(T)
    except AssertionError as e: return [str(e)]
    return [] if '\n' + want + '\n' in T[CENSUS] and T[CENSUS].count('## ADDENDUM 61, NOTE 1 ') == 1 else ['the census does not have the note that --text prints, once and to the letter']


def selftest():
    T = tree(); bad = check(T); print('\n'.join(bad)); assert not bad, 'the control: the tree as it stands has to be clean'
    cols = T[CALLS].split('\n')[0].split('\t')
    def cell(name, p=CALLS, **new):
        rows = T[p].split('\n'); head = rows[0].split('\t'); i = next(i for i, l in enumerate(rows) if name in l.split('\t')); r = rows[i].split('\t')
        for c, v in new.items(): assert r[head.index(c)] != v, (name, c); r[head.index(c)] = v
        rows[i] = '\t'.join(r); return {p: '\n'.join(rows)}
    plain = next(l.split('\t') for l in T[CALLS].split('\n')[1:] if l.split('\t')[cols.index('calls')] == '1'); one = plain[cols.index('cell')]
    both = lambda *trees: {p: v for d in trees for p, v in d.items()}; gone = dict(transcript='0', refused='1', files='0', why='InputValidationError:description')
    faults = [('a call that ran and has no file', cell(one, transcript='0', other='1', files='0'), 'did not refuse'), ('a call lost', cell(one, transcript='0', files='0'), 'add up'), ('a file that no call names', cell(one, files='2', unnamed='1'), 'no call names'),
        ('a hidden one: no file for a call, and a file of something else', cell(one, transcript='0', other='1', unnamed='1'), 'did not refuse'), ('a sub-agent of a sub-agent', cell(one, nested='1'), 'called another'), ('a file too many', cell(one, files='2'), 'no call names'),
        ('a refusal that the meter did not mark', cell(one, **gone), 'the mark is not'), ('a third cell with the mark', both(cell(one, **gone), cell(one, COST, void=MARK)), 'two cells with one'),
        ('two calls with one file', cell(one, unnamed='1'), 'no call names'), ('two refused calls', cell('clbbzp01', calls='3', refused='2'), 'two cells with one'), ('another cell in its place', {p: T[p].replace('clbbzp01', 'clbbzp09') for p in (CALLS, COST)}, 'these two cells'),
        ('no interrupted turn in the other cell', cell('clbbfs01', COST, void=MARK), 'their other mark'), ('the mark on another cell', cell(one, COST, void=MARK), 'the mark is not'), ('the mark gone', cell('clbbzp01', COST, void='-'), 'the mark is not'), ('another reason', cell('clbbzp01', why='InputValidationError:prompt'), 'one refused call each'), ('an interrupted turn in the median cell', cell('clbbzp01', COST, void=CUT + ';' + MARK), 'their other mark'),
        ('a cell left out of the calls', {CALLS: T[CALLS].replace('\t'.join(plain) + '\n', '')}, 'the same cells'), ('a cell twice', {CALLS: T[CALLS] + '\t'.join(plain) + '\n'}, 'the same cells'), ('a cell without a price', {COST: '\n'.join(l for l in T[COST].split('\n') if not l.startswith(one + '\t'))}, 'the same cells'),
        ('another price', cell('clbbzp01', COST, COST='2.516235'), 'as exact'), ('another count of tokens', cell('clbbzp01', COST, T='3115444'), 'to the letter'), ('the exact price printed as a bound', {PRICES: T[PRICES].replace('| clbbzp01 | 1.5162 |', '| clbbzp01 | ≥ 1.5162 |')}, 'as exact'),
        ('the bound printed as exact', {PRICES: T[PRICES].replace('| clbbfs01 | ≥ 37.8501 |', '| clbbfs01 | 37.8501 |')}, 'as a bound'), ('its row gone from the cost tables', {PRICES: T[PRICES].replace('| clbbzp01 | 1.5162 |', '| clbbzp09 | 1.5162 |')}, 'as exact'), ('the note gone', {CENSUS: T[CENSUS].replace(note(T), '')}, 'to the letter'), ('the note twice', {CENSUS: T[CENSUS] + '\n' + note(T) + '\n'}, 'to the letter'),
        ('a figure of the note', {CENSUS: T[CENSUS].replace(note(T), note(T).replace('643', '644'))}, 'to the letter'), ('a second note that says otherwise', {CENSUS: T[CENSUS] + '\n## ADDENDUM 61, NOTE 1 (2026-12-23, bench): one did\n'}, 'to the letter')]
    for name, over, why in faults:
        assert any(T[p] != v for p, v in over.items()), 'the fault changes nothing: ' + name
        got = check(tree(over)); assert any(why in g for g in got), (name, got)
    print('selftest: the tree is clean, %d cells; %d faults, each refused for its own reason' % (len(facts(T)[0]), len(faults)))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--selftest']: selftest()
    elif a == ['--text']: print(note(tree()))
    elif a and a != ['--check']: sys.exit(__doc__)
    else: bad = check(tree()); print('\n'.join(bad) or 'mark.py: the two tables and the census note agree'); sys.exit(bool(bad))

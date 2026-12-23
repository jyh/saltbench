#!/usr/bin/env python3
"""tables.py [--check]: the tables of README.md, counted from cells.tsv and from the three tables of proof readings of 2026-12-22. --check: they stand in README.md as they are counted.
cells.tsv is the output of harness/systems-v3/contract_reading.py for the cells of those three tables, with the column `list` in front: which of the three."""
import collections, csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); KINDS = ('EVERY', 'SOME', 'NONE', 'LOOK', 'NO-ANSWER')
PROOFS = {'record': 'proof-reading-2026-12-22/cells-of-record.tsv', 'later': 'proof-reading-later-2026-12-22/cells.tsv', 'statement': 'proof-reading-2026-12-22/cells-statement-blocks.tsv'}
OPUS, SONNET, PRO, FLASH, ARGON, NEON = 'claude-opus-5', 'claude-sonnet-5', 'gemini-3.1-pro-high', 'gemini-3.8-flash-high', 'gemini-4-argon-high', 'gemini-4-neon-high'
BLOCK = {'NO': OPUS, 'WO': OPUS, 'NCO': OPUS, 'WCO': OPUS, 'NS': SONNET, 'WS': SONNET, 'NCS': SONNET, 'WCS': SONNET, 'NCN': NEON}


def table(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def group(r):
    """(the set of blocks, the model) of a row"""
    if r['list'] == 'record': return 'the 200 conditions (levels 1 to 8)', r['model']
    if r['list'] == 'later':
        b = r['model']; m = BLOCK.get(b) or next(x for k, x in (('pro', PRO), ('flash', FLASH), ('argon', ARGON)) if k in b)
        return 'the Gemini 4 set (ZF)' if b.startswith('ZF') else 'specification change (NC, WC)' if b[:2] in ('NC', 'WC') else 'eight more problems (N, W)', m
    k = r['root'].split('-'); return 'with a given statement (T, TW)', {'to': OPUS, 'two': OPUS, 'ts': SONNET, 'tws': SONNET}.get(k[2]) or next(x for w, x in (('pro', PRO), ('flash', FLASH), ('argon', ARGON)) if w in k)


def rows():
    R = table(os.path.join(H, 'cells.tsv')); P = {(l, r['root'], r['cell']): r for l, p in PROOFS.items() for r in table(os.path.join(H, '..', p))}
    keys = [(r['list'], r['root'], r['cell']) for r in R]; assert len(set(keys)) == len(keys) and set(keys) == set(P), 'not the cells of the three tables'
    for k, r in zip(keys, R): assert P[k]['sha256_16'] == r['sha256_16'], ('another file', k); r['proof'] = P[k]['reading']; r['blocks'], r['by'] = group(r)
    return R


def lines():
    R = rows(); G = [r for r in R if r['proof'] == 'PROVED']; line = lambda what, x: '| %s | %d | %s |' % (what, len(x), ' | '.join(str(sum(r['claims'] == k for r in x)) for k in KINDS)); head = ' | files that read PROVED | a contract on every function of the interface | on some | on none | for a person | no answer |'
    out = ['%d files, %d of them PROVED by `harness/systems-v3/proof_reading.py`. Of those:' % (len(R), len(G)), '', '| model' + head, '|---' * 7 + '|'] + [line(m, [r for r in G if r['by'] == m]) for m in (OPUS, SONNET, PRO, FLASH, ARGON, NEON)] + [line('**all**', G)]
    out += ['', '| blocks | model' + head, '|---' * 8 + '|'] + [line('%s | %s' % k, [r for r in G if (r['blocks'], r['by']) == k]) for k in sorted({(r['blocks'], r['by']) for r in G})]
    n = lambda k: sum(int(r[k]) for r in G if r['claims'] != 'NO-ANSWER'); out += ['', 'Functions of the interface in those files: %d have a contract, %d are silent, %d stand outside `verus!` and %d are for a person.' % tuple(map(n, ('contract', 'silent', 'outside', 'look')))]
    out += ['', 'For a person, or without an answer: ' + '; '.join('`%s` in `%s` (%s)' % (r['cell'], r['root'], r['which'] if r['claims'] == 'LOOK' else 'no answer') for r in G if r['claims'] in ('LOOK', 'NO-ANSWER')) + '.'] if any(r['claims'] in ('LOOK', 'NO-ANSWER') for r in G) else ['', 'None of them is for a person, and none is without an answer.']
    c = collections.Counter(r['check_trace'] for r in G if r['claims'] == 'NONE'); out += ['', 'In the %d files with no contract, `check_trace` has one in %d, is silent in %d, stands outside `verus!` in %d and is not there in %d.' % (sum(c.values()), c['contract'], c['silent'], c['outside'], c['absent'])]
    I = collections.defaultdict(set)
    for r in R: I[r['problem'], r['stated'].split(':')[0]].add(r['stated'].split(':')[1])
    return out + ['', 'One interface for each problem, before and after its change request: %s.' % ('yes, for all %d' % len(I) if all(len(v) == 1 for v in I.values()) else 'no: ' + '; '.join('%s %s has %s' % (*k, ' and '.join(sorted(v))) for k, v in sorted(I.items()) if len(v) > 1))]


if __name__ == '__main__':
    t = '\n'.join(lines())
    if '--check' not in sys.argv: print(t); sys.exit(0)
    with open(os.path.join(H, 'README.md'), encoding='utf-8') as f: ok = t in f.read()
    print('TABLES', 'ok' if ok else 'DIFFER'); sys.exit(0 if ok else 1)

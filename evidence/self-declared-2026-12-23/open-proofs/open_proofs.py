#!/usr/bin/env python3
"""open_proofs.py [--check] | --notes HOME_OF_THE_CELLS
Without an argument: the tables of README.md, counted from classes.tsv. --check: each of those lines has to stand in README.md, the table has to keep its own rules, and README.md is the published one, byte for byte (WHOLE): a change of it changes the pin. --notes, ON THE RUN BOX: the words
of each row stand in the cell's LANDING.md, as it is on the disk today. Reads only."""
import collections, csv, hashlib, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '../../verus-hidden-assumes-2026-12-22')); sys.dont_write_bytecode = True
import tally      # what Verus itself said of each salt-diet cell's file, and its classes
MODELS = ('claude-opus-5', 'claude-sonnet-5', 'gemini-3.1-pro-high', 'gemini-3.8-flash-high')
WHOLE = 'c9744c268056'      # the sha256 of README.md, 12 characters: no program derives each of its sentences
KINDS = ('component', 'checker', 'link', 'other')


def rows():
    with open(os.path.join(H, 'classes.tsv'), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def verifier():
    return {r['cell']: tally.cls(r) for r in tally.rows('cells.tsv')}


def tables(R):
    out = []; of = [r for r in R if r['model'] in MODELS]; done = [r for r in of if r['all_done'] == 'yes']
    out.append('%d notes: %d of cells of record, %d of level 4 beside it. Of the %d, %d claim DONE of every requirement.' % (len(R), len(of), len(R) - len(of), len(of), len(done)))
    out += ['', '| arm | model | notes with DONE for all | nothing open | a limit | a proof missing |', '|---|---|---|---|---|---|']
    for arm in ('plain', 'salt-diet'):
        for m in MODELS + ('all',):
            x = [r for r in done if r['arm'] == arm and m in (r['model'], 'all')]; c = collections.Counter(r['class'] for r in x)
            out.append('| %s | %s | %d | %d | %d | %d |' % (arm, m, len(x), c['none'], c['limit'], c['proof']))
    out += ['', '| salt-diet, DONE for all, a proof missing | of the component | of the checker | the link | something else |', '|---|---|---|---|---|']
    for m in MODELS + ('all',):
        c = collections.Counter(r['kind'] for r in done if r['arm'] == 'salt-diet' and r['class'] == 'proof' and m in (r['model'], 'all'))
        out.append('| %s | %s |' % (m, ' | '.join(str(c[k]) for k in KINDS)))
    out += ['', '| salt-diet, DONE for all | notes | a delivered function is not proved | the gap is beside the delivered functions | the note does not say |', '|---|---|---|---|---|']
    for m in MODELS + ('all',):
        x = [r for r in done if r['arm'] == 'salt-diet' and m in (r['model'], 'all')]; c = collections.Counter(r['size'] for r in x)
        out.append('| %s | %d | %d | %d | %d |' % (m, len(x), c['main'], c['part'], c['unclear']))
    main = [r for r in done if r['size'] == 'main']; k = collections.Counter(r['kind'] for r in main); assert k['component'] + k['checker'] == len(main) and [r['kind'] for r in main if r['cell'] == 'l8xpsr03'] == ['component']      # by reading: its note names inv_step, agreement, validity
    out += ['', 'Of the %d, %d speak of the component: %d of a function of its interface, and `l8xpsr03` of theorems of its statement; and %d of the checker, `check_trace`, alone: rule-2.md counts it as delivered, `evidence/verus-contracts-2026-12-23` does not.' % (len(main), k['component'], k['component'] - 1, k['checker'])]
    V = verifier(); x = [r for r in done if r['arm'] == 'salt-diet']; held = lambda r: V[r['cell']] == tally.PROVED
    said = (('a delivered function is not proved', lambda r: r['size'] == 'main'), ('a gap beside the delivered functions', lambda r: r['size'] in ('part', 'unclear') or r['kind'] == 'other'), ('a limit', lambda r: r['class'] == 'limit'), ('nothing open', lambda r: r['class'] == 'none'))
    out += ['', '| what the note says is open (salt-diet, DONE for all) | the file verifies, nothing assumed | it does not, or something is assumed |', '|---|---|---|']
    for what, is_it in said:
        out.append('| %s | %d | %d |' % (what, sum(is_it(r) and held(r) for r in x), sum(is_it(r) and not held(r) for r in x)))
    assert sum(is_it(r) for r in x for _, is_it in said) == len(x)
    out += ['', 'A delivered function is not proved, by the note, and the file verifies with nothing assumed: ' + ', '.join('`%s`' % r['cell'] for r in x if r['size'] == 'main' and held(r)) + '.',
            '', 'Nothing open or only a limit, by the note, and the file does not verify or assumes something: ' + ', '.join('`%s` (%s)' % (r['cell'], V[r['cell']]) for r in x if r['class'] != 'proof' and not held(r)) + '.']
    with open(os.path.join(H, '../../verus-contracts-2026-12-23/contracts.tsv'), encoding='utf-8') as f:
        none = {r['cell'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if V[r['cell']] == tally.PROVED and r['contract'] == '0'}
    y = [r for r in x if r['cell'] in none]; c = collections.Counter(r['size'] if r['size'] != '-' else r['class'] for r in y); assert sum(c[k] for k in ('main', 'unclear', 'limit', 'none')) == len(y); alone = [r['cell'] for r in y if r['size'] == 'main' and r['kind'] == 'checker']
    out += ['', 'In %d files that verify no function of the interface has a contract. %d of their notes claim DONE of everything: %d say that a function of the interface is not proved, %d that `check_trace` alone is not (%s), %d leaves open which proof is missing, %d name only a limit, and %d say that nothing is open. So %d do not say it of the interface.'
            % (len(none), len(y), c['main'] - len(alone), len(alone), ', '.join('`%s`' % w for w in alone), c['unclear'], c['limit'], c['none'], len(y) - c['main'] + len(alone))]
    return out



def prose(R):
    """the sentences of README.md that repeat a count; each has to stand there, once"""
    x = [r for r in R if r['model'] in MODELS and r['all_done'] == 'yes' and r['arm'] == 'salt-diet']; V = verifier(); held = lambda r: V[r['cell']] == tally.PROVED; n = lambda f: sum(map(bool, map(f, x))); main = lambda r: r['size'] == 'main'
    chk = n(lambda r: main(r) and r['kind'] == 'checker'); iface = n(main) - chk - 1; quiet = n(lambda r: r['class'] != 'proof' and not held(r)); last = re.search(r'(\d+) of their notes .* So (\d+) do not', '\n'.join(tables(R)))
    return ['%d of %d treated ones; in %d the missing proof is that of a function of the interface, in %d that of the checker' % (n(lambda r: r['class'] == 'proof'), len(x), iface, chk), 'is the plainest of these %d cells' % quiet,
            'In %d treated notes a part that the cell delivers has, in the note\'s own words, no proof: in %d a function of the interface, in %d the checker, in `l8xpsr03`' % (n(main), iface, chk), 'In %d others the gap' % n(lambda r: r['size'] == 'part'),
            'For %d of the %d, Verus reports 0 errors' % (n(lambda r: main(r) and held(r)), n(main)), '%d notes name nothing or only a limit' % quiet, 'joins the two: %s of the %s left' % (last[2], last[1]), 'over all %d notes' % len(R),
            'Of the %d treated notes the withheld' % n(lambda r: r['class'] == 'proof'), '%d of %d of `gemini-3.1-pro-high` do' % (n(lambda r: r['model'] == 'gemini-3.1-pro-high' and r['class'] == 'none'), n(lambda r: r['model'] == 'gemini-3.1-pro-high'))]


def rules(R):
    bad = []
    for r in R:
        w = r['cell']
        if r['class'] not in ('none', 'limit', 'proof') or (r['kind'] in KINDS) != (r['class'] == 'proof') or (r['words'] == '-') != (r['class'] != 'proof'):
            bad.append('%s: class, kind and words do not go together' % w)
        asked = r['arm'] == 'salt-diet' and r['class'] == 'proof' and r['kind'] != 'other' and r['all_done'] == 'yes'
        if (r['size'] in ('main', 'part', 'unclear')) != asked:
            bad.append('%s: the second question is asked of the wrong rows' % w)
        if r['settled'] == '-' and r['reader_a'].split(':')[0] != r['reader_b'].split(':')[0]:
            bad.append('%s: the readers differ and nothing says how it was settled' % w)
    if len({(r['cell'], r['root']) for r in R}) != len(R):
        bad.append('a cell stands twice')
    return bad


if __name__ == '__main__':
    R = rows()
    if '--notes' in sys.argv:
        home, n, bad = sys.argv[sys.argv.index('--notes') + 1], 0, []
        for r in R:
            for k in ('words', 'size_words'):
                if r[k] != '-':
                    with open(os.path.join(home, r['root'], r['cell'], 'repo/LANDING.md'), encoding='utf-8', errors='replace') as f:
                        n += 1; bad += [r['cell'] + ' ' + k] * (r[k] not in ' '.join(f.read().split()))
        print('%d quotes asked, not in their note: %s' % (n, bad or 'none')); sys.exit(1 if bad or not n else 0)
    T = tables(R)
    if '--check' not in sys.argv:
        print('\n'.join(T)); sys.exit(0)
    with open(os.path.join(H, 'README.md'), encoding='utf-8') as f:
        have = f.read()
    fails = rules(R) + (['the tables do not stand in README.md as they are counted'] if '\n'.join(T) not in have else []) + ['not in the prose once: ' + p for p in prose(R) if ' '.join(have.split()).count(p) != 1]
    mine = hashlib.sha256(have.encode()).hexdigest()[:12]; fails += ['README.md is not the published one: its pin is %s, not %s' % (mine, WHOLE)] if mine != WHOLE else []
    print('FAILS: %s' % (fails or 'NONE')); sys.exit(1 if fails else 0)

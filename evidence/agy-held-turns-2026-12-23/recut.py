#!/usr/bin/env python3
"""recut.py [--check | --selftest]: the wall times of the cost tables without the time in which the Gemini client held a turn open and no conversation took a step.

turns.tsv has every end of a turn of the lane's 332 phases of record. HELD is a silence of more than 120 s before the end of a turn while a command that an agent had put in the background was open. One wait is
not HELD: the 120 s after which the turn loop stops a client that does not answer its last message. It is the loop's own, and the clock, which counts whole seconds, makes 120 or 121 of it. Where the loop first waited 600 s for a probe's
answer (level 8's mode F) and then those 120 s, the 120 are taken off the silence. The instrument of record, harness/systems-v3/tables_v3.py, runs twice: on its inputs of record (OLD), and on a copy in which the wall of each phase is less by its held seconds (NEW). recut_diff.py of the
2026-11-20 re-cut prints the rows that differ. No instrument is changed, and tokens and dollars are not touched.

  recut.py              writes cost-v3-held-moved.txt beside itself, and prints the figures that the ADDENDUM and the README state
  recut.py --check      1 unless that file comes out again, every sentence that compute() makes from the tables stands in the ADDENDUM of the RESULT, its other words are the published ones (WORDS is their pin), and the sentences for the README stand in the README
  recut.py --selftest   one held turn taken out, one more, one second more, each figure of each sentence changed, a median too many, and other words: each has to be red"""
import collections, csv, hashlib, os, re, statistics, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..')); V3 = os.path.join(REPO, 'harness', 'systems-v3'); EV = os.path.join(REPO, 'evidence', 'v3-cost-tables-2026-09-28')
MAP, RESULT, MOVED = 'CELLMAP-descriptive-tables-v2-2026-09-27.tsv', os.path.join(V3, 'RESULT-cost-tables-v3-2026-09-29.md'), 'cost-v3-held-moved.txt'
DIFF = os.path.join(REPO, 'evidence', 'o37-agy-web-served-2026-11-20', 'recut', 'recut_diff.py'); TITLE = '## ⚖️ ADDENDUM — O37, 2026-12-23: THE GEMINI CLIENT HELD TURNS OPEN'
VOID, LONG = 'l6vgfs02', 120                      # the cell that is void in level 6: its model never answered, and no command was open; seconds
WORD, WORDS = {2: 'two', 3: 'Three', 6: 'SIX'}, 'de99af15e29c'      # the words of the ADDENDUM that no sentence of compute() makes, by their sha256, 12 characters
stopped = lambda r: r['ended_by'] == 'end' and int(r['turn_s']) <= LONG + 1      # the turn loop's own wait after its last message
probed = lambda r: r['ended_by'] == 'end' and LONG + 1 < int(r['turn_s']) < 1799      # it waited for the probe's answer first, and then as long as ever
held_s = lambda r: int(r['silent_s']) - LONG * probed(r)
rows = lambda p: list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
flat = lambda s: ' '.join(s.split()); big = '{:,}'.format


def tables(walls, made={}):
    """what the instrument of record prints with these agy walls; the same walls are not read twice in one run"""
    key = tuple(sorted(walls.items()))
    if key not in made: made[key] = instrument(walls)
    return made[key]


def complaints(said, walls):
    """what the instrument of record says against a run, without the one thing that it has to say: it compares level 8's walls with a second source, and a wall that was changed here differs from it by the seconds taken out"""
    less, odd = {(c, q): s for (c, _, q), s in walls.items()}, []
    for l in said.split('\n'):
        m = re.fullmatch(r'FAIL A1\.1 wall disagreement (\w+) p(\d): turn loop ([\d.]+) vs \S+ ([\d.]+)', l); s = less.get((m[1], m[2])) if m else None
        if l and ' CHECK numbers ' not in l and not (s and abs(float(m[4]) - float(m[3]) - s) < .06): odd.append(l)
    return odd


def instrument(walls):
    with tempfile.TemporaryDirectory() as d:
        ev = os.path.join(d, 'ev'); os.mkdir(ev)
        for f in os.listdir(EV):
            if f != 'agy-steps-raw.tsv': os.symlink(os.path.join(EV, f), os.path.join(ev, f))
        with open(os.path.join(EV, 'agy-steps-raw.tsv'), encoding='utf-8') as f, open(os.path.join(ev, 'agy-steps-raw.tsv'), 'w', encoding='utf-8') as g:
            head, n = None, 0
            for l in f:
                x = l.rstrip('\n').split('\t')
                if head is None: head = x
                elif (x[0], x[1], x[2]) in walls: x[head.index('wall_s')] = '%.1f' % (float(x[head.index('wall_s')]) - walls[x[0], x[1], x[2]]); n += 1
                g.write('\t'.join(x) + '\n')
        assert n == len(walls), '%d of %d phases found among the walls of record' % (n, len(walls))
        out = os.path.join(d, 'out.md'); p = subprocess.run([sys.executable, '-B', 'tables_v3.py', '--map', MAP, '--ev', ev, '--out', out], cwd=V3, capture_output=True, text=True)
        odd = complaints(p.stderr, walls)
        if odd or p.returncode != ('FAIL ' in p.stderr): raise SystemExit('tables_v3.py ended %d: %s' % (p.returncode, odd or p.stderr[-600:]))
        return open(out, encoding='utf-8').read()


def moved(old, new):
    with tempfile.TemporaryDirectory() as d:
        for n, t in (('old.md', old), ('new.md', new)): open(os.path.join(d, n), 'w', encoding='utf-8').write(t)
        return subprocess.run([sys.executable, '-I', '-B', DIFF, os.path.join(d, 'old.md'), os.path.join(d, 'new.md'), 'cost-v3'], capture_output=True, text=True, check=True).stdout


def percell(text):
    """(model, problem, field, arm, extras) -> {cell: wall}, from the rows of the per-cell section"""
    out = collections.defaultdict(dict)
    for l in text[text.index('## Per-cell figures'):].split('\n'):
        x = [f.strip() for f in l.strip().strip('|').split('|')]
        if x[0].startswith('gemini') and len(x) == 11: out[tuple(x[:5])][x[5]] = float(x[7].replace('≥', ''))
    return out


VERDICT = {r['cell']: r['verdicts'] for r in rows(os.path.join(V3, 'RESULT-gemini-level7-2026-09-19-cells.tsv'))}


def facts(T):
    held = [r for r in T if int(r['commands_open']) and held_s(r) > LONG and not stopped(r)]; walls = collections.Counter()
    for r in held: walls[r['cell'], r['root'], r['phase']] += held_s(r)
    return held, walls


def kind(r):
    """left: every command still open is a search of the whole disk or a `tail -f`; check: one of them is the agent's own check"""
    return 'left' if all(re.match(r'tail -f ', c) or re.search(r'\bfind / ', c) for c in r['commands'].split(' ;; ')) else 'check'


def printed(text):
    """the same keys -> (the median wall, its ratio to the plain arm) as the instrument prints them, from its W tables"""
    sect = lambda t: [[f.strip() for f in l.strip().strip('|').split('|')] for l in text[text.index(t):].split('\n\n')[1].split('\n')[2:]]; out = {}
    for t, u, field, cols in (('## W1 ·', '## W4 ·', 'greenfield', ('none', 'statement')), ('## W2 ·', '### W brownfield ratios', 'brownfield', ('none', 'statement')), ('## W3 ·', '## W4 ·', 'greenfield', ('spec-change',))):
        of = {(x[0], x[1]): x[2:] for x in sect(u)}
        for x in sect(t):
            for n, e in enumerate(cols): out[x[0], x[1], field, 'salt-diet', e] = x[3 + 2 * n], of[x[0], x[1]][2 if e == 'spec-change' else n]; out[x[0], x[1], field, 'plain', e] = x[2 + 2 * n], '1'
    return out


def others(walls, silent):
    """the other results that print medians of these walls: level 6 in its section 2, over all its cells; level 7 in its section 7, over the cells that it pools; chain D of level 8 in its section 2, for the first
    phases of one condition. `silent`: the seconds of the void cell of level 6 in which its model did not answer"""
    less = lambda c, p, w: float(w) - sum(s for (x, _, q), s in walls.items() if (x, q) == (c, p)); R7 = rows(os.path.join(V3, 'RESULT-gemini-level7-2026-09-19-cells.tsv')); pool = [r for r in R7 if r['arm'] == 'salt-diet' and r['verdicts'] not in ('NOT-SCORED', 'INCOMPLETE') and 'TRUNCATED' not in r['verdicts'].split('|')]
    one = lambda f: statistics.median(f(r['cell'], '1', r['wall_s']) for r in pool); D = [r for r in rows(os.path.join(EV, 'agy-steps-raw.tsv')) if r['root'].startswith('cells-l8-crc32-pro-salt-sc') and r['phase'] == '1']; two = lambda f: statistics.median(f(r['cell'], '1', r['wall_s']) for r in D); as_is = lambda c, p, w: float(w)
    read = lambda f: open(os.path.join(V3, f), encoding='utf-8').read(); assert len(D) == 3 and ' %.1f  ' % one(as_is) in read('RESULT-gemini-level7-2026-09-19.md') and ' %.0f s ' % two(as_is) in read('RESULT-gemini-level8-chainD-2026-09-24.md')
    L6 = [r for r in rows(os.path.join(EV, 'agy-steps-raw.tsv')) if r['root'].startswith('cells-l6') and 'salt' in r['root']]; six = lambda f: statistics.median(f(r['cell'], r['phase'], r['wall_s']) for r in L6); both = lambda c, p, w: less(c, p, w) - silent * (c == VOID)
    assert len(L6) == 18 and 'salt-diet %.1f s)' % six(as_is) in read('RESULT-gemini-level6-2026-09-17.md')
    return ["level 6's section 2 has %.1f s for the salt-diet arm, and would have %.1f s, or %.1f s with the silent turns of `%s` out as well" % (six(as_is), six(less), six(both), VOID), "level 7's section 7 has %.1f s for the salt-diet arm, and would have %.1f s" % (one(as_is), one(less)), "chain D of level 8 has %s s in its section 2 for the first phase of Crc32 on Pro, and would have %.0f s" % (big(round(two(as_is))), two(less))]


def compute(T, old):
    held, walls = facts(T); new = tables(dict(walls)); text = moved(old, new); left = collections.Counter()
    for r in held:
        if kind(r) == 'left': left[r['cell'], r['root'], r['phase']] += held_s(r)
    A, B, L = percell(old), percell(new), percell(tables(dict(left))); mid = lambda P, k: statistics.median(P[k].values()); arm = {c: k[3] for k in A for c in A[k]}; root = lambda r: 'salt-diet' if 'salt' in r['root'] else 'plain'
    assert {r['cell']: root(r) for r in T} == arm, 'the phases are not those of the cells of record'
    go = [k for k in A if mid(A, k) != mid(B, k)]; keep = [k for k in go if mid(L, k) == mid(B, k)]; live = [r for r in T if r['cell'] != VOID]; open_, shut = [r for r in live if int(r['commands_open'])], [r for r in live if not int(r['commands_open'])]
    at = [r for r in open_ if r['ended_by'] == 'message']; last = [r for r in open_ if r['ended_by'] == 'end']; loop = sorted({int(r['turn_s']) for r in last}); cells = sorted({r['cell'] for r in held}); n = lambda a: sum(root(r) == a for r in live)
    assert all(root(r) == 'salt-diet' for r in open_) and all(1799 <= int(r['turn_s']) <= 1801 for r in at) and loop == [120, 121, 721, 1801], loop
    flagged = set(re.search(r'EXCEEDS-METER, flagged\):\*\* (.*)\.', old)[1].split(', ')) | set(re.findall(r'(?m)^\| usd \| gemini.*\| (\w+) \| agy-steps-raw\.tsv: p1 a tiered price and PARTIAL', old)); killed = {r['cell'] for r in last}; assert killed < flagged
    plain = lambda k: k[:3] + ('plain',) + k[4:]; ratio = lambda P, k: mid(P, k) / mid(P, plain(k)); assert {(k[0], k[3]) for k in go} == {('gemini-3.1-pro-high', 'salt-diet')} and all(ratio(P, k) > 1 for P in (A, B) for k in P if k[3] == 'salt-diet')
    A1, B1 = printed(old), printed(new); name = lambda k: '%s %s%s' % (k[1], k[2], {'none': '', 'statement': ', with the statement', 'spec-change': ', spec-change'}[k[4]])
    k0 = next(k for k in A if VOID in A[k]); rest = statistics.median(w for c, w in A[k0].items() if c != VOID); silent = [r for r in T if r['cell'] == VOID and int(r['silent_s']) > LONG]; assert not any(int(r['commands_open']) for r in silent)
    table = ['%s: %s to %s, ratio %s to %s' % (name(k), A1[k][0], B1[k][0], A1[k][1], B1[k][1]) for k in go]; assert all(A1[k] == B1[k] for k in A if k not in go) and all(float(P1[k][1].strip('≥ ')) == round(ratio(P, k) + 1e-9, 2) for P, P1 in ((A, A1), (B, B1)) for k in go); pro = [k for k in A if k[0] == go[0][0] and k[3] == 'salt-diet' and k[2] == 'greenfield']; mid3 = lambda P: '%.2f with the statement, %.2f for a spec-change and %.2f bare' % tuple(statistics.median(ratio(P, k) for k in pro if k[4] == e) for e in ('statement', 'spec-change', 'none'))
    checks = sorted({r['cell'] for r in held if kind(r) == 'check'}); stop = [r for r in open_ if stopped(r)]; late = [r for r in open_ if probed(r)]; (wait,) = {int(r['turn_s']) - LONG - 1 for r in late}; alone = [(k, c) for k in go for c in [cells_ for cells_ in A[k] if cells_ in cells] if len(set(A[k]) & set(cells)) == 1 and VERDICT.get(c) == 'NOT-SCORED']; (ka, ca), = alone
    (model,), (arm_,) = {k[0] for k in go}, {k[3] for k in go}; (still,), (spared,) = flagged - killed, [k for k in go if k not in keep]; other = others(walls, sum(int(r['silent_s']) for r in silent)); assert model == 'gemini-3.1-pro-high'
    say = ["WITHOUT THAT TIME %s OF PRO'S WALL MEDIANS ARE LOWER" % WORD[len(go)], 'such a silence lasted more than %s minutes' % WORD[LONG // 60], 'all of Pro and all %s:' % arm_, 'flags; the other is `%s`' % still, "and %s's %s median does not" % (spared[1], spared[4]),
           'The last turn of %d cells was stopped by the turn loop %d s after its last message' % (len(stop), LONG), 'In %d more (%s) it had waited %d s for the answer to its probe, and then the same %d s' % (len(late), ', '.join('`%s`' % c for c in sorted(r['cell'] for r in late)), wait, LONG), '%s other results print medians of these walls' % WORD[len(other)], '%s moves through `%s` alone, which level 7 does not score' % (name(ka), ca),
           '**In %d of the %d phases of record** (%d cells, all salt-diet)' % (len(walls), len({(r['cell'], r['phase']) for r in T}), len(cells)), '%s of the %s seconds' % (big(sum(walls.values())), big(round(sum(sum(v.values()) for k, v in A.items() if k[3] == 'salt-diet')))),
           'all %d turns that ended with such a command open ended at a limit: %d at the client\'s 1,800 s' % (len(open_), len(at) + sum(int(r['turn_s']) == 1801 for r in last)), '%d when the turn loop stopped the client' % sum(int(r['turn_s']) != 1801 for r in last),
           'Of the other %s the longest silence is %d s' % (big(len(shut)), max(int(r['silent_s']) for r in shut)), '%d of %d turns in the salt-diet arm and in none of %d in the plain arm' % (len(open_), n('salt-diet'), n('plain')),
           '`%s`, void in level 6, stands in W1 with its %s s' % (VOID, big(A[k0][VOID])), '%d of its %d turns were silent to the limit' % (len(silent), sum(r['cell'] == VOID for r in T)), 'would be %s s without that cell and not %s s' % (big(round(rest, 1)), big(mid(A, k0))),
           '%d medians move' % len(go), "the median of Pro's greenfield ratios is %s, and not %s" % (mid3(B), mid3(A)), 'every ratio stays above 1', '%d of the %d move by the same amount' % (len(keep), len(go)), 'In %d of the cells' % (len(cells) - len(checks)), 'in the other %d (%s)' % (len(checks), ', '.join('`%s`' % c for c in checks)),
           'The %d cells whose last turn ended with a command open are %d of the %d whose token meter this file flags' % (len(killed), len(killed & flagged), len(flagged))]
    timer = [r for r in shut if int(r['timers_open'])]; readme = [s for s in say if s.startswith('**In ') or ' of the ' in s and s.endswith(' seconds')] + ['%d phases (%s)' % (len({(r['cell'], r['phase']) for r in T}), big(len(T))), 'the %d s after which the turn loop stops' % LONG, 'of the %d turns with a timer open and no command the longest silence is %d s' % (len(timer), max(int(r['silent_s']) for r in timer)), 'what %s ends of turns look like' % big(len(live)), 'none open the longest silence is %d s' % max(int(r['silent_s']) for r in shut), 'the first of its %d' % len(silent)]
    return text, say + other, table, readme


def check(T, old, result, readme, tracked):
    text, say, table, notes = compute(T, old); i = result.find(TITLE); mine = flat(result[i:]) if i >= 0 else ''; bad = [] if text == tracked else [MOVED + ' does not come out again']; bad += ['the RESULT does not say: ' + s for s in say if flat(s) not in mine]
    lines = [flat(l.lstrip('- ').rstrip('.;')) for l in (result[i:] if i >= 0 else '').split('\n')]; bad += ['no such line in the ADDENDUM: ' + t for t in table if t not in lines]
    rest = flat(result[i:].split('`%s`, verbatim' % MOVED)[0])
    for s in sorted(say + table, key=len, reverse=True): rest = rest.replace(flat(s), '~', 1)
    pin = hashlib.sha256(rest.encode()).hexdigest()[:12]; bad += ['the other words of the ADDENDUM are not the published ones: their pin is %s, not %s' % (pin, WORDS)] * (pin != WORDS); bad += ['the README does not say: ' + s for s in notes if flat(s) not in flat(readme)]; return bad


def main(a):
    T = rows(os.path.join(HERE, 'turns.tsv')); old = tables({}); read = lambda p: open(p, encoding='utf-8').read() if os.path.exists(p) else ''; result = read(RESULT); row = lambda t: [l for l in t.split('\n') if l.startswith('|')]; whole = result[:result.index('\n## ⚖️ ADDENDUM')]
    if row(old) != row(whole): sys.exit('CONTROL FAILED: the instrument does not print the tables of record')
    if not a:
        text, say, table, notes = compute(T, old); open(os.path.join(HERE, MOVED), 'w', encoding='utf-8').write(text); print('\n'.join(say + table + notes)); return 0
    readme, tracked = read(os.path.join(HERE, 'README.md')), read(os.path.join(HERE, MOVED)); bad = check(T, old, result, readme, tracked)
    if a == ['--check']: print('\n'.join(bad) or 'the re-cut comes out again, and its sentences and rows stand in the ADDENDUM'); return 1 if bad else 0
    if a != ['--selftest']: print(__doc__); return 2
    held = [i for i, r in enumerate(T) if int(r['commands_open']) and int(r['silent_s']) > LONG and not stopped(r)]; free = next(i for i, r in enumerate(T) if r['cell'] == 'l6vgps03' and r['ended_by'] == 'message'); alter = lambda i, **k: T[:i] + [dict(T[i], **k)] + T[i + 1:]; missed = list(bad); n = 0
    plants = [('held turn %d not held' % i, alter(i, commands_open='0', commands='-')) for i in held] + [('one second more at %d' % i, alter(i, silent_s=str(int(T[i]['silent_s']) + 1))) for i in held] + [('a turn more', alter(free, commands_open='1', silent_s='900', commands='tail -f x'))]
    for what, t in plants:
        n += 1
        try: seen = check(t, old, result, readme, tracked)
        except (Exception, SystemExit) as e: seen = [e]      # it died, which ends the program with 1 too; the unchanged tables did not
        if not seen: missed.append('NOT seen: ' + what)
    _, say, table, notes = compute(T, old); i = result.index(TITLE)
    for a, b in (('\nAfter it ', '- Paxos brownfield: 999 s to 1 s, ratio 9.99 to 0.01\n\nAfter it '), ('the other is `l6vbls01`', 'the other is `%s`' % VOID), ("FreeList's spec-change", "Crc32's spec-change"), ('all of Pro', 'all of Flash'), ('and all salt-diet', 'and all plain'), ('two minutes', 'ten minutes'),
                 ("SIX OF PRO'S", "ZERO OF PRO'S"), ('stay in.', 'are out.'), ('only in the salt-diet arm', 'only in the plain arm'), ('are not touched', 'are touched')):
        n += 1; new = result[i:].replace(a, b, 1)
        if new == result[i:] or not check(T, old, result[:i] + new, readme, tracked): missed.append('NOT seen: %s for %s' % (b, a))
    says = 'W CHECK numbers 1\nFAIL A1.1 wall disagreement x p1: turn loop 5.0 vs a/b.json 10.0\n'; n += 5
    for what, good in ((complaints(says, {('x', 'r', '1'): 5}) == [], 'the wall that was changed'), (complaints(says, {('x', 'r', '1'): 4}), 'by other seconds'), (complaints(says, {('x', 'r', '2'): 5}), 'another phase'), (complaints(says, {}), 'no wall changed'), (complaints('FAIL A9 x\n', {('x', 'r', '1'): 5}), 'another complaint')):
        if not what: missed.append('the complaints of tables_v3.py are not read right: ' + good)
    stop = [j for j, r in enumerate(T) if int(r['commands_open']) and stopped(r)]
    for j in stop:      # a second more or less in the loop's own wait moves nothing
        n += 1
        if facts(alter(j, silent_s='119'))[1] != facts(alter(j, silent_s='121'))[1]: missed.append('the wait of the loop counts at 121 s, and not at 119')
    late = [j for j, r in enumerate(T) if int(r['commands_open']) and probed(r)]; n += len(late) + 1
    if len(late) != 2: missed.append('%d turns ended behind a probe, and not two' % len(late))
    for j in late:      # the 120 s behind the probe are the loop's. Asked of facts() and not of check(): the published text would follow a wrong rule, and an altered row is red for other reasons too
        k = T[j]['cell'], T[j]['root'], T[j]['phase']; walls = [facts(alter(j, silent_s=str(s)))[1][k] for s in (0, 2 * LONG, 2 * LONG + 1)]
        if walls[0] != walls[1] or walls[2] != walls[0] + LONG + 1: missed.append("the loop's 120 s behind the probe of %s may count" % k[0])
    for s in say + table:
        for m in re.finditer(r'\d', s):
            n += 1; bad_s = s[:m.start()] + str((int(m[0]) + 1) % 10) + s[m.end():]; where = re.compile(r'\s+'.join(map(re.escape, s.split()))); new, k = where.subn(lambda _: bad_s, result[i:])
            if not k or not check(T, old, result[:i] + new, readme, tracked): missed.append('NOT seen: a digit of ' + s)
    for s in notes:
        for m in re.finditer(r'\d', s):
            n += 1; where = re.compile(r'\s+'.join(map(re.escape, s.split()))); new, k = where.subn(lambda _: s[:m.start()] + str((int(m[0]) + 1) % 10) + s[m.end():], readme)
            if not k or not check(T, old, result, new, tracked): missed.append('NOT seen in the README: a digit of ' + s)
    print('self-test: %d changes, not as they should be: %s' % (n, '\n'.join(missed) or 'none')); return 1 if missed or n < 60 else 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

"""AMENDMENT-O109 (Neon) per-cell EXTRAS, read on the run box from each fresh cell's own record. Nothing is typed. These are the columns
§N4 (a)-(c), §N5 (iv) and §N2 add to NCA's table (nca_facts.py, run byte for byte beside this file, reads the rest):
  p<N>_served_model   the stream's own `init` event model, each phase (§N4 (a): FROM THE STREAM, not the launch line)
  p<N>_probe_end      the phase's caps.tsv `probe_end` (§N4 (b)); p<N>_turn_last: the phase's agy-turn1-<N>.ndjson last event ends with
                      the B sentence "Then stop: the work is over." (B) or not (OTHER)
  end_state           the working tree's solution.rs against the LAST landed tag's (§N4 (c), §N5 (iv)): EQUAL | DIFFERS(<numstat>);
                      dirty_lines: `git status --porcelain` line count
  atp1                §N2's at-P1 reading is OWED iff the P1 tag's parent differs from landed-1 (ADDENDUM 3's rule): OWED | NOT-OWED
  p<N>_web            the web read of that phase's OWN brain (ADDENDUM 2: phase 1's .agyhome is set aside before phase 2): search_web,
                      read_url_content, 'BLOCKED by the harness', swarm, web_fetch occurrences, and run_command as the positive control
  p2_not_fired        the wave's own "PHASE 2 NOT FIRED for <id>" line in ~/agy-widen-<Problem>.log, with the `customer:` reason line
                      that precedes it ('-' when there is none). A phase 2 refused at launch is §N2's HARNESS refusal.
PHASE DIRS: phase 1 is <root>/_aside/<id>/phase1/ when the aside ran; with no aside (no phase 2 launched) phase 1 is the cell's own
ctl/ and .agyhome/, and every phase-2 column reads NO-PHASE-2. A value that cannot be read is UNREAD, never 0 and never blank.
usage (on the run box):  python3 -I neon_extras.py < rows   (rows: root TAB prefix, one per manifest row) -> JSON list
(bench r253, 2026-12-01)"""
import json, os, re, subprocess, sys

H = os.path.expanduser('~')
B_SENTENCE = 'Then stop: the work is over.'
NEEDLES = ('search_web', 'read_url_content', 'BLOCKED by the harness', 'swarm', 'web_fetch', 'run_command')


def find(root, prefix):
    d = os.path.join(H, root)
    try:
        c = sorted(n for n in os.listdir(d) if n.startswith(prefix) and os.path.isdir(os.path.join(d, n, 'ctl')))
    except OSError:
        return 'NO-CELL'
    return c[0] if len(c) == 1 else ('NO-CELL' if not c else 'TWO-CELLS')


def served(path):
    try:
        for l in open(path, errors='replace'):
            try:
                e = json.loads(l)
            except ValueError:
                continue
            if e.get('event') == 'init':
                return (e.get('init') or {}).get('model') or 'NO-MODEL-FIELD'
        return 'NO-INIT-EVENT'
    except OSError:
        return 'UNREAD'


def probe_end(path):
    try:
        v = [l.rstrip('\n').split('\t')[1] for l in open(path) if l.startswith('probe_end\t')]
    except (OSError, IndexError):
        return 'UNREAD'
    return '+'.join(v) if v else 'NO-ROW'


def turn_last(path):
    try:
        ev = [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]
    except (OSError, ValueError):
        return 'UNREAD'
    if not ev:
        return 'EMPTY'
    c = (ev[-1].get('message') or {}).get('content') or ''
    return 'B' if c.rstrip('\n').split('\n')[-1].endswith(B_SENTENCE) else 'OTHER'


def web(brain):
    if not os.path.isdir(brain):
        return 'ABSENT'
    counts = dict.fromkeys(NEEDLES, 0)
    files = 0
    for dp, _, fs in os.walk(brain):
        for f in fs:
            try:
                t = open(os.path.join(dp, f), errors='replace').read()
            except OSError:
                return 'UNREAD'
            files += 1
            for n in NEEDLES:
                counts[n] += t.count(n)
    return dict(counts, files=files)


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo, '-c', 'core.hooksPath=/dev/null', '-c', 'core.fsmonitor=false'] + list(a),
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def end_state(repo):
    tags = git(repo, 'for-each-ref', '--sort=creatordate', '--format=%(refname:short)', 'refs/tags/landed-*')
    files = git(repo, 'ls-files')
    if tags is None or files is None:
        return 'UNREAD', 'UNREAD', 'UNREAD'
    lt = tags.split('\n')[-1] if tags else ''
    sol = next((f for f in files.split('\n') if re.search(r'(^|/)solution\.rs$', f)), '')
    st = git(repo, 'status', '--porcelain')
    dirty = len([x for x in st.split('\n') if x]) if st is not None else 'UNREAD'
    if not lt or not sol:
        return 'UNREAD(no %s)' % ('landed tag' if not lt else 'solution.rs'), dirty, lt or 'NONE'
    d = git(repo, 'diff', '--numstat', lt, '--', sol)
    if d is None:
        return 'UNREAD', dirty, lt
    return ('EQUAL' if not d else 'DIFFERS(%s)' % d.replace('\t', ' ')), dirty, lt


def atp1(repo):
    p = git(repo, 'rev-parse', '-q', '--verify', 'P1^{commit}^')
    l1 = git(repo, 'rev-parse', '-q', '--verify', 'landed-1^{commit}')
    if not l1:
        return 'UNREAD(no landed-1)', '-', '-'
    if not p:
        return 'NO-P1', '-', l1[:12]
    return ('NOT-OWED' if p == l1 else 'OWED'), p[:12], l1[:12]


def not_fired(problem, cid):
    L = os.path.join(H, 'agy-widen-%s.log' % problem)
    try:
        lines = open(L, errors='replace').read().split('\n')
    except OSError:
        return 'UNREAD'
    out = []
    for i, l in enumerate(lines):
        if ('PHASE 2 NOT FIRED for %s:' % cid) in l:
            why = next((lines[j].strip() for j in range(i - 1, max(i - 4, -1), -1) if lines[j].startswith('customer:')), 'NO-CUSTOMER-LINE')
            out.append(why)
    return ' | '.join(out) if out else '-'


out = []
for line in sys.stdin:
    if not line.strip():
        continue
    root, prefix = line.rstrip('\n').split('\t')[:2]
    cid = find(root, prefix)
    rec = {'root': root, 'id': cid}
    if cid in ('NO-CELL', 'TWO-CELLS'):
        out.append(rec)
        continue
    cell = os.path.join(H, root, cid)
    aside = os.path.join(H, root, '_aside', cid, 'phase1')
    has_aside = os.path.isdir(aside)
    p1 = aside if has_aside else cell
    try:
        problem = open(os.path.join(cell, 'ctl', 'task')).readline().split('\t')[0].strip() or 'UNREAD'
    except OSError:
        problem = 'UNREAD'
    rec['problem'] = problem
    rec['aside'] = 'yes' if has_aside else 'no'
    for n, base in ((1, p1), (2, cell if has_aside else None)):
        if base is None:
            for k in ('served_model', 'probe_end', 'turn_last', 'web'):
                rec['p%d_%s' % (n, k)] = 'NO-PHASE-2'
            continue
        rec['p%d_served_model' % n] = served(os.path.join(base, 'ctl', 'stream-%d.ndjson' % n))
        rec['p%d_probe_end' % n] = probe_end(os.path.join(base, 'ctl', 'caps.tsv'))
        rec['p%d_turn_last' % n] = turn_last(os.path.join(base, 'ctl', 'agy-turn1-%d.ndjson' % n))
        rec['p%d_web' % n] = web(os.path.join(base, '.agyhome', '.gemini', 'antigravity-cli', 'brain'))
    repo = os.path.join(cell, 'repo')
    rec['end_state'], rec['dirty_lines'], rec['last_landed'] = end_state(repo)
    rec['atp1'], rec['p1_parent12'], rec['landed1_12'] = atp1(repo)
    rec['p2_not_fired'] = not_fired(problem, cid) if problem != 'UNREAD' else 'UNREAD'
    out.append(rec)
json.dump(out, sys.stdout, indent=1, sort_keys=True)
print()

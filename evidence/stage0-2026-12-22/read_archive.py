"""read_archive.py: made the three tables of this folder from the archive of stage 0 (runs/stage0-2026-08-28, which is not in this repository). It reads only,
and prints one table. usage: python3 read_archive.py episodes ARCHIVE > episodes.tsv
                             python3 read_archive.py tasks ARCHIVE PANEL.json TASKLIST.json > tasks.tsv        PANEL.json: the record of the judge panel's run
                             python3 read_archive.py strings ARCHIVE > strings.tsv        this one streams four source trees from GitHub, and keeps nothing of them
The changed lines of a patch are cut out by harness/contamination.py itself. The distance is the same Levenshtein distance by another method (Myers 1999, bits of one
integer), because one of the patches has half a million characters; --selftest compares the two on 400 pairs."""
import collections, glob, hashlib, json, os, random, sys, tarfile, urllib.request
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../harness'))
import contamination
PROMPT = ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens')
sha = lambda b: hashlib.sha256(b).hexdigest()
word = lambda x: '-' if x is None else str(x).lower() if isinstance(x, bool) else str(x)


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def data(path):
    with open(path, 'rb') as f:
        return f.read()


def distance(a, b):
    """Levenshtein's distance of two strings, the shorter one as the bits of an integer"""
    if len(a) > len(b):
        a, b = b, a
    if not a:
        return len(b)
    peq = collections.defaultdict(int)
    for i, c in enumerate(a):
        peq[c] |= 1 << i
    mask, top, pv, mv, score = (1 << len(a)) - 1, 1 << len(a) - 1, (1 << len(a)) - 1, 0, len(a)
    for c in b:
        eq = peq.get(c, 0); xv = eq | mv; xh = ((eq & pv) + pv ^ pv) | eq; ph = mv | ~(xh | pv) & mask; mh = pv & xh
        score += bool(ph & top) - bool(mh & top); ph = (ph << 1 | 1) & mask; mh = mh << 1 & mask
        pv = mh | ~(xv | ph) & mask; mv = ph & xv
    return score


def landed(R):
    """the 30 episodes of the two arms, in the order in which they started"""
    man = [load(p) for p in glob.glob(R + '/state/ep-*/manifest.json')]
    return sorted((m for m in man if m['arm'] in ('a0', 'a1')), key=lambda m: m['start_utc'])


def episodes(R):
    yield ('episode instance_id arm start_utc end_utc termination calls max_turns metered_sum metered_sum_governing title_call_tokens wall_s wall_ceiling_s token_ceiling model_requested effort models service_tiers first_call_tokens '
           'rt_calls rt_calls_rc0 rt_unfinished resolved url_mentions blocked_escapes unblocked_escapes tool_timeouts compactions spawned patch_bytes patch_utf8 gold_lines agent_lines agent_lines_all same_lines '
           'distance chars_agent chars_gold distance_all chars_agent_all prompt_sha256_canonical patch_sha256 client freeze_commit manifest_sha256 session_sha256').split()
    solved = {a: set(load(R + '/stage0-%s.stage0.json' % a)['resolved_ids']) for a in ('a0', 'a1')}; count = lambda d: ' '.join('%s=%d' % x for x in sorted(d.items()))
    for m in landed(R):
        S = R + '/state/' + m['episode']; t = load(S + '/meter.json'); raw = data(S + '/model_patch.diff'); G = data(R + '/gold/%s.patch' % m['instance_id']).decode('utf-8')
        try:
            raw.decode('utf-8'); utf8 = True
        except UnicodeDecodeError:
            utf8 = False
        A = raw.decode('utf-8', errors='replace'); gf = contamination.files_of(G); g, a, all_ = contamination.changed_lines(G, gf), contamination.changed_lines(A, gf), contamination.changed_lines(A)
        cg, ca, cl = ('\n'.join(x) for x in (g, a, all_)); title = [u for k, u in load(S + '/result.json')['modelUsage'].items() if k != m['model_requested']]; assert len(title) == 1 and len(raw) == m['model_patch_bytes'] and sha(raw) == m['model_patch_sha256']
        yield [word(x) for x in (m['episode'], m['instance_id'], m['arm'], m['start_utc'], m['end_utc'], m['termination'], m['calls'], m['max_turns'], m['metered_sum'], m['metered_sum_governing'],
            sum(title[0][k] for k in ('inputTokens', 'outputTokens', 'cacheReadInputTokens', 'cacheCreationInputTokens')), m['wall_s'], m['wall_ceiling_s'], m['token_ceiling'], m['model_requested'], m['effort'], count(m['models']), count(m['service_tiers']),
            sum(m['first_call_usage'][k] for k in PROMPT), m['rt_calls'], m['rt_calls_rc0'], m['rt_unfinished'], m['instance_id'] in solved[m['arm']], t['url_mentions'], len(t['escape_attempts_blocked']), len(t['escape_unblocked']), t['tool_timeouts'], t['compactions'],
            t['spawn_tool_uses'] + t['sidechain_lines'], len(raw), utf8, len(g), len(a), len(all_), sorted(a) == sorted(g), distance(ca, cg), len(ca), len(cg), distance(cl, cg), len(cl), m['prompt_sha256_canonical'], sha(raw), m['claude_version'].split()[0], m['freeze_commit'][:8],
            sha(data(S + '/manifest.json')), sha(data(S + '/session.jsonl')))]


def tasks(R, panel, tasklist):
    yield 'instance_id draw_order preflight_ok gold_resolved excluded verdict_1 verdict_2 verdict_3 forced_1 forced_2 forced_3'.split()
    order = [x if isinstance(x, str) else x['instance_id'] for x in load(tasklist)['pilot']]; judged = {t['instance_id']: t for t in load(panel)['result']['per_task']}
    for c in sorted(load(R + '/state/controls.json'), key=lambda c: order.index(c['instance_id'])):
        j = judged.pop(c['instance_id']); assert len(j['verdicts']) == len(j['forced']) == 3
        yield [word(x) for x in (c['instance_id'], order.index(c['instance_id']) + 1, c['preflight_ok'], c['gold_resolved'], c['excluded'], *j['verdicts'], *j['forced'])]
    assert not judged


STRINGS = (('sympy__sympy-14248', 's = pform     # First element'), ('sympy__sympy-14248', '_keep_coeff(-c, m)'), ('sphinx-doc__sphinx-9602', '# Wrap the Text nodes inside brackets by literal node if the subscript is a Literal'),
           ('sphinx-doc__sphinx-9602', "nodes.literal('', '', subnode)"), ('sympy__sympy-21612', '21537'), ('astropy__astropy-14539', '14545'))


def said(path):
    """(number of the model call, who or which tool, text) of every text in a transcript"""
    ids = []
    for line in data(path).decode('utf-8').splitlines():
        j = json.loads(line); m = j.get('message') or {}; c = m.get('content')
        if j.get('type') == 'assistant' and m['id'] not in ids:
            ids.append(m['id'])
        for x in [{'type': 'text', 'text': c}] if isinstance(c, str) else c or []:
            if x['type'] == 'tool_use':
                yield len(ids), 'call:' + x['name'], '\n'.join(v if isinstance(v, str) else json.dumps(v) for v in x['input'].values())
            elif x['type'] == 'tool_result':
                y = x.get('content'); yield len(ids), 'result', y if isinstance(y, str) else '\n'.join(z.get('text', '') for z in y or [])
            else:
                yield len(ids), j['type'] + ':' + x['type'], x.get('text') or x.get('thinking') or ''


def strings(R):
    yield 'instance_id episode string first_call first_place in_transcript_file in_prompt in_issue gold_added_lines gold_other_lines in_final_patch base_commit base_tree_files base_tree_files_with_it control_files_with_def'.split()
    E = {m['instance_id']: m for m in landed(R) if m['arm'] == 'a0'}
    for iid in dict.fromkeys(i for i, _ in STRINGS):
        m = E[iid]; S = R + '/state/' + m['episode'] + '/'; want = [s for i, s in STRINGS if i == iid]; n = control = 0; held = collections.Counter(); G = data(R + '/gold/%s.patch' % iid).decode('utf-8').splitlines()
        with urllib.request.urlopen('https://codeload.github.com/%s/tar.gz/%s' % (iid.rsplit('-', 1)[0].replace('__', '/'), m['base_commit']), timeout=120) as r, tarfile.open(fileobj=r, mode='r|gz') as t:
            for f in t:
                if f.isfile():
                    b = t.extractfile(f).read(); n += 1; control += b'\ndef ' in b
                    for s in want:
                        held[s] += s.encode() in b
        T = list(said(S + 'session.jsonl')); raw = data(S + 'session.jsonl').decode('utf-8')
        for s in want:
            call, place = next((c, p) for c, p, x in T if s in x); has = lambda path: data(path).decode('utf-8', 'replace').count(s)
            yield [word(x) for x in (iid, m['episode'], s, call, place, raw.count(json.dumps(s)[1:-1]), has(S + 'prompt.md'), has(R + '/gold/%s.issue.txt' % iid), sum(s in l and l.startswith('+') and not l.startswith('+++ ') for l in G), sum(s in l and not (l.startswith('+') and not l.startswith('+++ ')) for l in G),
                has(S + 'model_patch.diff'), m['base_commit'], n, held[s], control)]


if sys.argv[1:] == ['--selftest']:
    rng = random.Random(0); some = lambda: ''.join(rng.choice('ab\nc+') for _ in range(rng.randrange(70)))
    pairs = [(some(), some()) for _ in range(400)] + [('', ''), ('', 'a'), ('a', '')]; bad = sum(distance(a, b) != contamination.lev(a, b) for a, b in pairs)
    print('%d pairs, %d differ' % (len(pairs), bad)); sys.exit(bool(bad))
for row in {'episodes': episodes, 'tasks': tasks, 'strings': strings}[sys.argv[1]](*sys.argv[2:]):
    assert not any('\t' in x or '\n' in x for x in row); print('\t'.join(row))

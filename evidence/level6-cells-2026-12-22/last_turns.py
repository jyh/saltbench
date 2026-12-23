#!/usr/bin/env python3
"""last_turns.py CELL_DIR... > last-turns.tsv      ON THE RUN BOX. Reads only.
The clock of a cell, from the client's own conversation record: one row for each message of the turn loop that reached the conversation, and one for the end marker.
  kind                  by the message's own first words: `delivery` the first probe, `boot` the task, `continue`, `not-landed` (the agent said that it was done, and there was
                        no LANDING.md), `persistence` the last probe, which has the words of the first
  at                    UTC, of the message, or of the end marker
  since_last_step_s     seconds since the last step that any conversation of the cell, a sub-agent's too, had taken; for the first message `-`
  since_last_message_s  seconds since the message before
  token_after_s         of the persistence probe: seconds until the model replied with the arm's token (the ARMRECV line of repo/AGENTS.md); `none` if it did not before the end"""
import glob, json, os, re, sys
import datetime as D
z = lambda s: D.datetime.fromisoformat(re.sub(r'(\.\d{1,6})\d*', r'\1', s).replace('Z', '+00:00')).timestamp(); iso = lambda t: D.datetime.fromtimestamp(t, D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def rows(p):
    out = []
    for l in open(p, encoding='utf-8', errors='replace'):
        r = json.loads(l); out.append((z(r['created_at']), r.get('type'), r.get('source'), r.get('content') or ''))
    return out


print('\t'.join('cell event kind at since_last_step_s since_last_message_s token_after_s'.split()))
for c in sys.argv[1:]:
    c = c.rstrip('/'); cell = os.path.basename(c); word = open(c + '/ctl/end-1').read().split(); end = z(word[0]); conv = set(re.findall(r'"conversation_id":"([0-9a-f-]{36})"', open(c + '/ctl/stream-1.ndjson', encoding='utf-8', errors='replace').read()))
    T = {p.split('/brain/')[1].split('/')[0]: rows(p) for p in glob.glob(c + '/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript.jsonl')}
    sent = lambda v: [i for i, r in enumerate(v) if r[1] == 'USER_INPUT' and r[2] == 'USER_EXPLICIT']; k = max((k for k in T if k in conv), key=lambda k: len(sent(T[k]))); M, U = T[k], sent(T[k])
    token, = set(re.findall(r'^ARMRECV-[0-9a-f]+', open(c + '/repo/AGENTS.md').read(), re.M)); kind = lambda n, s: next(k for w, k in (('Before anything else', 'persistence' if n > 1 else 'delivery'), ('BOOT:', 'boot'), ('Continue the work', 'continue'), ('You replied that the work is complete, but', 'not-landed')) if s.startswith('<USER_REQUEST>\n' + w)); every = sorted(r[0] for v in T.values() for r in v if r[0] <= end)
    for n, i in enumerate(U, 1):
        t = M[i][0]; before = [x for x in every if x < t - .5]; told = [r[0] for r in M[i:] if r[2] == 'MODEL' and r[1] == 'PLANNER_RESPONSE' and token in r[3] and r[0] <= end]
        print('\t'.join(map(str, (cell, 'message %d of %d' % (n, len(U)), kind(n, M[i][3]), iso(t), round(t - before[-1]) if before else '-', round(t - M[U[n - 2]][0]) if n > 1 else '-', '-' if kind(n, M[i][3]) != 'persistence' else round(told[0] - t) if told else 'none'))))
    print('\t'.join((cell, 'end ' + word[1], '-', iso(end), str(round(end - every[-1])), str(round(end - M[U[-1]][0])), '-')))

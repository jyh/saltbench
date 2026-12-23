#!/usr/bin/env python3
"""read_turns.py LIST > turns.tsv      ON THE RUN BOX. Reads only. LIST: lines `cell<TAB>root<TAB>phase`.
One row for each END OF A TURN of a Gemini-lane cell: the next message of the turn loop, or the end marker. From the client's own conversation records, those of the sub-agents too, which date every step to the second.
  silent_s        seconds before it in which no conversation of the cell took a step (the client writes some rows in the second of the message itself: those half a second or less before it do not count)
  turn_s          how long the turn had lasted; the client's own limit for one turn is 1,800 s
  commands_open   commands that an agent had put in the background and whose end the client had told no conversation when the silence began. A timer that an agent set is counted apart, in timers_open
  commands        those commands, 90 characters of each, `~` for the home folder
A level 8 cell's first phase was set aside before its second ran: _aside/<cell>/phase1. A phase that cannot be read says UNREAD, and why."""
import glob, json, os, re, sys
import datetime as D
from concurrent.futures import ProcessPoolExecutor
H = os.path.expanduser('~'); z = lambda s: D.datetime.fromisoformat(re.sub(r'(\.\d{1,6})\d*', r'\1', s).replace('Z', '+00:00')).timestamp()
STARTED = re.compile(r'background task with task id: (\S+)\s+Task Description: (.*?)\s*Task logs are', re.S); TASK = r'([0-9a-f-]{36}/task-\d+)'
# how the client says that a command has ended. In the 332 phases of record: 616 times `Task id "..." finished with result:`, 26 times `... was canceled with result:`, and 200 times `Task: ...`, `Status: DONE`
# to an agent that asked (63 times `RUNNING`, which is no end). Another word of the client about a task is an error here, and is not passed over
ENDED = [re.compile(p) for p in (r'Task id \\?"([^"\\]+)\\?" (?:finished|was cancell?ed) with result', r'Task: ' + TASK + r'\s+Status: (?!RUNNING\b)\w+')]
OTHER = re.compile(r'Task id "[^"]+"(?! (?:finished|was cancell?ed) with result)[^\n]{0,60}')


def turns(cell, root, phase):
    d = own = '%s/%s/%s' % (H, root, cell); aside = '%s/%s/_aside/%s/phase%s' % (H, root, cell, phase)
    if not os.path.exists('%s/ctl/agy-turnloop-%s.json' % (d, phase)) and os.path.isdir(aside): d = aside
    end = z(open('%s/ctl/end-%s' % (own, phase)).read().split()[0]); start = end - json.load(open('%s/ctl/agy-turnloop-%s.json' % (d, phase)))['wall_seconds']
    parent = {m[1] for x in open('%s/ctl/stream-%s.ndjson' % (d, phase), encoding='utf-8', errors='replace') if re.match(r'\{"event":"(step_update|result|init)"', x) for m in [re.search(r'"conversation_id":"([0-9a-f-]{36})"', x[:300])] if m}
    brain = d + '/.agyhome/.gemini/antigravity-cli/brain/'; begun, told, sent, steps = {}, {}, [], []
    for p in glob.glob(brain + '*/.system_generated/logs/transcript.jsonl'):
        for l in open(p, encoding='utf-8', errors='replace'):
            r = json.loads(l); t = z(r['created_at']); text = r.get('content') or ''
            if not start - 5 <= t <= end + 5: continue
            steps.append(t)
            if (r.get('source'), r.get('type')) == ('USER_EXPLICIT', 'USER_INPUT'):
                if p[len(brain):].split('/')[0] in parent: sent.append(t)
                continue
            if r.get('source') == 'SYSTEM' and (m := OTHER.search(text)): raise ValueError('a word about a task that is not known here: ' + m[0])
            for m in STARTED.finditer(text): begun[m[1]] = (t, ' '.join(m[2].split()))
            for i in {i for e in ENDED for i in e.findall(text)}: told[i] = min(t, told.get(i, t))
    sent.sort()
    if not sent: raise ValueError('no message of the turn loop')
    for n, b in enumerate(sent[1:] + [end], 1):
        a = max(t for t in steps if t < b - .5) if n < len(sent) else max(steps); still = sorted((s, i, c) for i, (s, c) in begun.items() if s <= a + .5 < told.get(i, 9e99)); cmds = [x for x in still if not x[2].startswith('Timer')]
        yield n, len(sent), 'message' if n < len(sent) else 'end', max(0, round(b - a)), round(b - sent[n - 1]), len(cmds), len(still) - len(cmds), ' ;; '.join(c[:90].replace(H, '~') for _, _, c in cmds) or '-'


def one(line):
    key = tuple(line.rstrip('\n').split('\t')[:3])
    try: return [key + r for r in turns(*key)]
    except Exception as e: return [key + ('UNREAD', '%s %s' % (type(e).__name__, str(e)[:80].replace(H, '~'))) + ('-',) * 6]


if __name__ == '__main__':
    print('\t'.join('cell root phase turn turns ended_by silent_s turn_s commands_open timers_open commands'.split()))
    with ProcessPoolExecutor(8) as ex:
        for rows in ex.map(one, open(sys.argv[1]), chunksize=4):
            for r in rows: print('\t'.join(map(str, r)))

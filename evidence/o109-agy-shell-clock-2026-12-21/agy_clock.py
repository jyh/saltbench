# agy_clock.py <out.tsv> (run box, read only): the Gemini lane's seconds per shell command, from every agy cell's own transcripts. A run_command call (a PLANNER_RESPONSE's
# tool_calls, in order) is paired with the tool result that follows it; its seconds are the result's own `Completed At` minus `Created At` (whole seconds, so
# MEANS are the figure and a median is only 0, 1, 2 ...). quick = the Claude lane's list of commands that do no work (the same regex). CONTROL: read_file, a
# tool call with no shell. By month and arm, then one row per cell. A result with no two stamps, or a call sent to the background, is counted apart.
import collections, glob, json, os, re, statistics as st, sys
from datetime import datetime
from multiprocessing import Pool
H = os.path.expanduser('~'); Q = re.compile(r'^\s*(?:cd [^;&|]+(?:&&|;)\s*)?(?:ls|cat|head|tail|echo|pwd|wc|sed -n|grep)\b[^;&|]*$')
S = re.compile(r'Created At: (\S+)\nCompleted At: (\S+)'); P = lambda s: datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
def one(d):
    r = dict(all=[], quick=[], read=[], none=0, bg=0, wall=0.0, first=None, n=0)
    for f in glob.glob(d + '/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript_full.jsonl'):
        q = collections.deque(); lo = hi = None; r['n'] += 1; head = None
        for l in open(f, 'rb'):
            try: j = json.loads(l)
            except ValueError: continue
            if j.get('created_at'):
                t = P(j['created_at']); lo = t if lo is None else min(lo, t); hi = t if hi is None else max(hi, t)
            if head is None and j.get('type') == 'USER_INPUT': head = j.get('source')
            if j.get('tool_calls'):
                for c in j['tool_calls']: q.append((c.get('name'), (c.get('args') or {}).get('CommandLine') or ''))
                continue
            if j.get('source') != 'MODEL' or j.get('type') == 'PLANNER_RESPONSE' or not q or not isinstance(j.get('content'), str): continue
            name, cmd = q.popleft(); m = S.search(j['content'])
            if name not in ('run_command', 'read_file'): continue
            if not m: r['none'] += 1; continue
            s = P(m.group(2)) - P(m.group(1))
            if name == 'read_file': r['read'].append(s); continue
            if 'running as a background task' in j['content']: r['bg'] += 1; continue
            r['all'].append(s)
            if Q.match(cmd): r['quick'].append(s)
        if lo is not None: r['first'] = lo if r['first'] is None else min(r['first'], lo)
        if lo is not None and head == 'USER_EXPLICIT': r['wall'] += hi - lo
    return d, r
if __name__ == '__main__':
    C = [d for d in sorted(glob.glob(H + '/cells*/*')) if os.path.exists(d + '/ctl/client') and open(d + '/ctl/client').read().strip() == 'agy']
    with Pool(8) as p: R = [x for x in p.map(one, C, chunksize=4) if x[1]['n']]
    G = collections.defaultdict(lambda: collections.defaultdict(list)); mean = lambda x: '%.2f' % st.mean(x) if x else '-'
    with open(sys.argv[1], 'w') as w:
        w.write('root\tcell\tmonth\tarm\tshell_calls\tshell_s\tquick_calls\tquick_mean_s\tread_calls\tread_mean_s\tbackground\tno_stamp\twall_s\n')
        for d, r in R:
            root, cell = d.split('/')[-2:]; mo = datetime.fromtimestamp(r['first']).strftime('%Y-%m') if r['first'] else '?'
            try: a = open(d + '/ctl/arm').read().strip()
            except OSError: a = '?'
            arm = 'salt' if 'salt' in a or 'sd' in root.split('-') else 'plain' if 'plain' in a or 'none' in a else a[:12] or '?'
            w.write('\t'.join(map(str, (root, cell, mo, arm, len(r['all']), round(sum(r['all'])), len(r['quick']), mean(r['quick']), len(r['read']), mean(r['read']), r['bg'], r['none'], round(r['wall'])))) + '\n')
            g = G[(mo, arm)]; g['cells'].append(1); g['all'] += r['all']; g['quick'] += r['quick']; g['read'] += r['read']; g['wall'].append(r['wall']); g['none'].append(r['none']); g['bg'].append(r['bg'])
    print('cells with a transcript', len(R)); print('month arm cells | shell calls, mean s, share of wall | quick calls, mean s, p90 | read_file calls, mean s (no shell) | background, no stamp')
    for k in sorted(G):
        g = G[k]; p9 = sorted(g['quick'])[int(.9 * (len(g['quick']) - 1))] if g['quick'] else '-'
        print(*k, len(g['cells']), '|', len(g['all']), mean(g['all']), '%.1f%%' % (100 * sum(g['all']) / max(1, sum(g['wall']))), '|', len(g['quick']), mean(g['quick']), p9, '|', len(g['read']), mean(g['read']), '|', sum(g['bg']), sum(g['none']))

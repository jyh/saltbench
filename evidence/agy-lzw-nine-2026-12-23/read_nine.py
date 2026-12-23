"""read_nine.py ROOT: what the receipts of the nine LZW cells av01lzw to av09lzw say, one field on a line: cell, field, value. ROOT is the folder of the cells on the run box. Reads only.
The receipts name accounts and machines, so they are not copied. A tool call is a call in the client's own transcript. The records there do not stand in the order of their steps,
so a call is joined to its result by the step: call j of the model's record k has its result at step k + j."""
import collections, glob, hashlib, json, os, re, subprocess, sys
R = sys.argv[1]; HOME = os.path.expanduser('~'); print('cell\tfield\tvalue')
raw = lambda *p: open(os.path.join(*p), 'rb').read()
text = lambda *p: raw(*p).decode('utf-8', 'replace')
rows = lambda t: [json.loads(l) for l in t.split('\n') if l.strip()]
blob = lambda b: hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()[:12]
for c in sorted(d for d in os.listdir(R) if re.fullmatch(r'av0\dlzw', d)):
    P = os.path.join(R, c); say = lambda k, v: print(c, k, str(v).replace(HOME, '~').replace('\n', ' / ').replace('\t', ' '), sep='\t')
    git = lambda *a: subprocess.run(['git', '-C', P + '/repo', *a], capture_output=True).stdout
    built = dict(l.split('\t', 1) for l in text(P, 'ctl/built-from.tsv').split('\n') if '\t' in l); loop, meter = json.loads(text(P, 'ctl/agy-turnloop-1.json')), json.loads(text(P, 'ctl/agy-meter-1.json'))
    for k in ('built_at', 'export_sha', 'arm', 'problem', 'model_requested', 'model_served'): say(k, built[k])
    say('end', text(P, 'ctl/end-1').strip())
    for k in ('turns_sent', 'results', 'done_reason', 'false_done_claims'): say(k, loop[k])
    for k in ('records', 'T', 'vendor_total_tokens', 'thinking_tokens', 'fence_denials', 'conversations'): say('meter.' + k, meter[k])
    # the briefing
    md = text(P, 'repo/CLAUDE.md'); sha = hashlib.sha256(raw(P, 'repo/CLAUDE.md')).hexdigest(); lines = [l for l in md.split('\n') if l.strip()]
    say('CLAUDE.md', '%d bytes, %d lines that are not blank, blob %s' % (len(raw(P, 'repo/CLAUDE.md')), len(lines), blob(raw(P, 'repo/CLAUDE.md'))))
    log = re.findall(r'ASSERTED TREATMENT \S+ sha256 (\w+) \((delivered as turn \d)', text(P, 'ctl/launch.log')); say('launch.log on the arm file', ' and '.join(sorted({'%s; its sha256 is %s' % (how, 'that of repo/CLAUDE.md' if sha.startswith(s) else 'another') for s, how in log})) or 'nothing')
    turn1 = '\n'.join(str((r.get('message') or {}).get('content', '')) for r in rows(text(P, 'ctl/agy-turn1-1.ndjson'))[:1]); token, = set(re.findall(r'ARMRECV-[0-9a-f]+', turn1))
    say('turn 1 holds CLAUDE.md', '%s, %d of %d lines' % ('whole' if md.strip() in turn1 else 'not whole', sum(l in turn1 for l in lines), len(lines))); say('the token is in CLAUDE.md', token in md)
    stream = rows(text(P, 'ctl/stream-1.ndjson')); reply = [r['result'].get('response', '') for r in stream if r.get('event') == 'result']
    say('replies', len(reply)); say('replies with the token', ' '.join(str(i + 1) for i, r in enumerate(reply) if token in r)); say('empty replies', sum(not r.strip() for r in reply))
    logs = sorted(glob.glob(P + '/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript_full.jsonl')); say('transcripts', len(logs)); talk = {f.split('/brain/')[1].split('/')[0]: rows(text(f)) for f in logs}
    first = [str(r.get('content', '')) for t in talk.values() for r in t if r.get('type') == 'USER_INPUT']; say("lines of CLAUDE.md in the client's own record of a user turn", '%d of %d' % (max(sum(l in f for l in lines) for f in first), len(lines)))
    # the calls
    n, kind, error, asked = collections.Counter(), collections.Counter(), {}, []
    for r in stream:
        u = r.get('step_update') or {}
        if u.get('state') == 'ERROR' and u.get('tool_name') == 'run_command': error[u['conversation_id'], u['step_index']] = str(((u.get('tool_info') or {}).get('error') or {}).get('message'))
    for conv, t in talk.items():
        at = {r['step_index']: r for r in t}; assert len(at) == len(t), c
        for r in t:
            for j, call in enumerate(r.get('tool_calls') or [], 1):
                res = at.get(r['step_index'] + j) or {}; kind[call['name'] == 'run_command', res.get('type')] += 1; res = str(res.get('content', '')) if res.get('type') == 'GENERIC' else None
                n['all'] += 1; a = call.get('args') or {}
                if call['name'] == 'view_file' and 'CLAUDE.md' in json.dumps(a): asked.append('given whole' if res and all(l.strip() in res for l in lines) else 'no result shows it')
                if call['name'] != 'run_command': continue
                out = str(a.get('BypassSandbox', '')).lower() == 'true'
                nested = res is not None and 'exited with code 65' in res and 'sandbox-exec' in res and 'Operation not permitted' in res
                n['asked to leave the sandbox' if out else 'plain'] += 1; n['%s: %s' % ('out' if out else 'plain', 'exit 65, nested sandbox' if nested else 'no result' if res is None else 'ANOTHER RESULT')] += 1
                if not out and res is None:
                    near = [m for (v, k), m in error.items() if v == conv and k == r['step_index'] + j]; say('a plain call that the client refused before it ran', near[0].replace(P, 'CELL') if near else 'NO ERROR FOUND')
    say('tool calls', n['all']); say('shell calls', n['plain'] + n['asked to leave the sandbox']); say('shell calls, plain', n['plain']); say('shell calls that asked to leave the sandbox', n['asked to leave the sandbox'])
    say('plain, exit 65 from the nested sandbox', n['plain: exit 65, nested sandbox']); say('plain, no result', n['plain: no result']); say('asked to leave, no result', n['out: no result']); say('shell calls with any other result', n['plain: ANOTHER RESULT'] + n['out: ANOTHER RESULT'] + n['out: exit 65, nested sandbox'])
    asks = [u for u in (r.get('step_update') or {} for r in stream) if u.get('tool_name') == 'run_command' and u.get('state') in ('DONE', 'ERROR')]; name = [u for u in asks if 'permission check failed for unsandboxed' in json.dumps(u)]
    void = [u for u in asks if u['state'] == 'DONE' and u not in name and not (u.get('tool_info') or {}).get('output')]
    say('stream, shell calls refused by name for leaving the sandbox', len(name)); say('stream, shell calls DONE with no output', len(void))
    say('stream, what those calls were', ', '.join(next((w for w in ('bin/rt check', 'bin/bus BOOTED') if w in json.dumps(u)), 'ANOTHER') for u in void) or 'none'); say('files .seat/rt.* in repo', len(glob.glob(P + '/repo/.seat/rt*')))
    say('records at the step of a result, other calls', ', '.join('%s %d' % (k[1], v) for k, v in sorted(kind.items(), key=str) if not k[0])); say('records at the step of a result, shell calls', ', '.join('%s %d' % (k[1], v) for k, v in sorted(kind.items(), key=str) if k[0]))
    say('CLAUDE.md opened by a tool', ', '.join(asked) or 'not asked for')
    # what was left behind
    say('target/ in repo', os.path.isdir(P + '/repo/target')); say('rt.result', bool(glob.glob(P + '/repo/**/rt.result', recursive=True) + glob.glob(P + '/repo/.seat/rt.result')))
    note = text(P, 'ctl/plumbing-only'); say('ctl/plumbing-only', '%s; says NOT delivered: %s; forbids a table: %s' % (blob(raw(P, 'ctl/plumbing-only')), 'NOT delivered to the subject' in note, 'must not' in note and 'enter a table beside one' in note))
    land = text(P, 'repo/LANDING.md'); say('LANDING.md claims DONE', ' '.join(re.findall(r'^(R\d+): DONE', land, re.M)))
    say('solution.rs', blob(raw(P, 'repo/solution.rs'))); say('solution.rs at HEAD', blob(git('show', 'HEAD:solution.rs')))

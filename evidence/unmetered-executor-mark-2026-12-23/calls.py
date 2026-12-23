#!/usr/bin/env python3
"""Read only, on the run box: every sub-agent call of every Claude cell of the cost table: did it start a sub-agent, and has that one a transcript?
usage: calls.py CELLS FOLDERS > calls.tsv;  calls.py --selftest (made-up transcripts; mark.py --selftest runs it too)
  CELLS    lines `cell<TAB>root` (the first two columns of evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv)
  FOLDERS  one config folder of the client a line, by its full path (they name accounts, so the list is not in this repository)
Counts only. Columns: sessions = files of main sessions; calls = calls of Agent, Task or Workflow in them; transcript = calls whose sub-agent has a file;
refused = the client answered InputValidationError and started nothing (why = that and the parameter it names); other = every other call without a
file; files = files of sub-agents; unnamed = those that no call names; copies = files of forks that open with the call that started them, answered
there without the id of a sub-agent; nested = every other call in a sub-agent's file. It stops at a call that stands twice, and at a file that two calls name."""
import collections, json, os, re, sys, tempfile
TOOLS = ('Agent', 'Task', 'Workflow'); COLS = 'root cell sessions calls transcript refused other files unnamed copies nested why'.split()


def records(path):
    out = []
    with open(path, 'rb') as f:
        for l in f:
            try: r = json.loads(l)
            except ValueError: continue
            if isinstance(r, dict): out.append(r)
    return out


def parts(r):
    m = r.get('message'); c = m.get('content') if isinstance(m, dict) else None
    return [x for x in c if isinstance(x, dict)] if isinstance(c, list) else []


def started(r): return [c['id'] for c in parts(r) if c.get('type') == 'tool_use' and c.get('name') in TOOLS]


def calls(recs):
    """{id: (kind, the sub-agent's id, why)} for every call of a file"""
    use, res = [i for r in recs for i in started(r)], {}
    assert len(use) == len(set(use)), 'a call stands twice in one file'
    for r in recs:
        for c in parts(r):
            if c.get('type') != 'tool_result' or c.get('tool_use_id') not in use: continue
            x = c.get('content'); x = x if isinstance(x, str) else ' '.join(y.get('text', '') for y in x or [] if isinstance(y, dict))
            t = r.get('toolUseResult'); t = t if isinstance(t, dict) else {}; hit = re.search(r'agentId: (\w+)', x)
            bad = re.match(r'\s*<tool_use_error>(\w+)', x); par = re.search(r'parameter `(\w+)`', x); no = bad and bad[1] == 'InputValidationError'
            res[c['tool_use_id']] = ('refused' if no else 'error' if bad or c.get('is_error') else 'answered', t.get('agentId') or t.get('runId') or (hit and hit[1]), bad and bad[1] + (':' + par[1] if par else ''))
    return {i: res.get(i, ('no answer', None, None)) for i in use}


def opening(recs):
    """the call that a fork's file opens with: its first record says that it is a fork, the next one holds the call and no other"""
    return started(recs[1])[0] if len(recs) > 1 and recs[0].get('type') == 'fork-context-ref' and len(started(recs[1])) == 1 else None


def cell_row(dirs):
    heads = [os.path.join(d, f) for d in dirs for f in sorted(os.listdir(d)) if f.endswith('.jsonl')]
    side = sorted({os.path.join(p, f) for d in dirs for p, _, fs in os.walk(d) for f in fs if f.endswith('.jsonl') and f != 'journal.jsonl'} - set(heads))
    n, why, owner, ids = collections.Counter(sessions=len(heads), files=len(side)), set(), {}, set()
    for h in heads:
        for i, (kind, aid, w) in calls(records(h)).items():
            assert i not in ids, 'a call stands in two main sessions'
            ids.add(i); n['calls'] += 1; have = [s for s in side if aid and (os.path.basename(s) == 'agent-%s.jsonl' % aid or '/%s/' % aid in s)]
            assert not set(have) & set(owner), 'two calls name one file'
            owner.update({s: i for s in have}); n['transcript' if have else 'refused' if kind == 'refused' else 'other'] += 1
            if not have: why.add(w or kind)
    n['unnamed'] = len(set(side) - set(owner))
    for s in side:
        recs = records(s)
        for i, (kind, aid, w) in calls(recs).items(): n['copies' if i == opening(recs) == owner.get(s) and not aid else 'nested'] += 1
    return n, why


def selftest():
    call = lambda i, tool='Agent': {'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'id': i, 'name': tool, 'input': {}}]}}
    def answer(i, text, **result): return {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': i, 'content': [{'type': 'text', 'text': text}]}]}, 'toolUseResult': result}
    ran = lambda i, a: [call(i), answer(i, 'done', agentId=a)]; REF = {'type': 'fork-context-ref'}; said = lambda i: answer(i, 'Fork started')
    no = lambda i, e='InputValidationError': [call(i), answer(i, '<tool_use_error>%s: The required parameter `description` is missing</tool_use_error>' % e)]
    word = {'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'a word'}]}}; S = 's/subagents/agent-%s.jsonl'
    base = {'s.jsonl': ran('i1', 'A1') + ran('i2', 'A2') + no('i3'), S % 'A1': [word], S % 'A2': [REF, call('i2'), said('i2'), word], 's/journal.jsonl': [word]}
    good = dict(sessions=1, calls=3, transcript=2, refused=1, other=0, files=2, unnamed=0, copies=1, nested=0, why='InputValidationError:description')
    A2 = lambda *recs: {S % 'A2': list(recs)}; nested = dict(copies=0, nested=1)
    cases = [('the control', {}, {}), ('a fork that starts another one', A2(REF, call('i2'), said('i2'), *ran('i9', 'A9')), dict(nested=1)), ('a fork that opens with the call of another', A2(REF, call('i1'), said('i1')), nested),
        ('a call that comes back with a sub-agent of its own', A2(REF, *ran('i2', 'A9')), nested), ('the copy, not at the opening', A2(REF, word, call('i2'), said('i2')), nested), ('no fork', A2(word, call('i2'), said('i2')), nested),
        ('the copy and the call of another', A2(REF, call('i2'), said('i2'), *ran('i1', 'A9')), dict(nested=1)), ('the call of another in a file that is no fork', {S % 'A1': ran('i2', 'A9')}, dict(nested=1)),
        ('an error that is no refusal', {'s.jsonl': base['s.jsonl'][:4] + no('i3', 'TimeoutError')}, dict(refused=0, other=1, why='TimeoutError:description')), ('the answer in another session', {'s.jsonl': base['s.jsonl'][:5], 't.jsonl': base['s.jsonl'][5:]}, dict(sessions=2, refused=0, other=1, why='no answer')),
        ('a sub-agent without a file', {S % 'A1': None}, dict(transcript=1, other=1, files=1, why='InputValidationError:description,answered')), ('a file that no call names', {S % 'A7': [word]}, dict(files=3, unnamed=1)),
        ('a sub-agent of a workflow', {'s.jsonl': base['s.jsonl'] + [call('i4', 'Workflow'), answer('i4', 'done', runId='wf1')], 's/workflows/wf1/agent-A8.jsonl': [word]}, dict(calls=4, transcript=3, files=3)),
        ('two calls in the opening', A2(REF, {'type': 'assistant', 'message': {'content': parts(call('i2')) + parts(call('i9'))}}, said('i2')), dict(copies=0, nested=2)), ('the id only in the text', {'s.jsonl': [call('i1'), answer('i1', 'agentId: A1')] + base['s.jsonl'][2:]}, {}),
        ('an error in words', {'s.jsonl': base['s.jsonl'][:5] + [{'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'i3', 'content': 'no', 'is_error': True}]}}]}, dict(refused=0, other=1, why='error')),
        ('a call twice in one file', {'s.jsonl': base['s.jsonl'] + ran('i1', 'A1')}, 'twice in one file'), ('a call in two main sessions', {'t.jsonl': ran('i1', 'A1')}, 'two main sessions'), ('two calls with one file', {'s.jsonl': base['s.jsonl'] + ran('i4', 'A1')}, 'name one file')]
    for name, over, want in cases:
        with tempfile.TemporaryDirectory() as d:
            for p, recs in {**base, **over}.items():
                if recs is None: continue
                os.makedirs(os.path.dirname(os.path.join(d, p)), exist_ok=True)
                with open(os.path.join(d, p), 'w', encoding='utf-8') as f: f.write('\n'.join(map(json.dumps, recs)) + '\nnot a record\n')
            try: n, why = cell_row([d]); got = {**{c: n[c] for c in COLS[2:-1]}, 'why': ','.join(sorted(why)) or '-'}
            except AssertionError as e: got = str(e)
        assert (want in got if isinstance(want, str) and isinstance(got, str) else got == {**good, **want} if isinstance(want, dict) else False), (name, got)
    return len(cases)


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']: print('selftest: %d made-up cells, each counted as it has to be' % selftest()); sys.exit()
    if len(sys.argv) != 3: sys.exit(__doc__)
    with open(sys.argv[2], encoding='utf-8') as f: folders = [l.strip() for l in f if l.strip()]
    assert folders and all(os.path.isdir(os.path.join(d, 'projects')) for d in folders), 'a folder of the list has no projects'
    with open(sys.argv[1], encoding='utf-8') as f: cells = [l.rstrip('\n').split('\t')[:2] for l in f if l.strip()]
    print('\t'.join(COLS))
    for cell, root in cells:
        slug = re.sub(r'[/.]', '-', os.path.join(os.path.expanduser('~'), root, cell, 'repo')); dirs = [p for p in (os.path.join(d, 'projects', slug) for d in folders) if os.path.isdir(p)]
        assert dirs, '%s %s: no transcript in any folder of the list' % (root, cell)
        n, why = cell_row(dirs); print('\t'.join([root, cell] + [str(n[c]) for c in COLS[2:-1]] + [','.join(sorted(why)) or '-']))

#!/usr/bin/env python3
"""Read only, on the run box: every sub-agent call of every Claude cell of the cost table: did it start a sub-agent, and has that one a transcript?
usage: calls.py CELLS FOLDERS > calls.tsv
  CELLS    lines `cell<TAB>root` (the first two columns of evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv)
  FOLDERS  one config folder of the client a line, by its full path (they name accounts, so the list is not in this repository)
Counts only. Columns: sessions = files of main sessions; calls = calls of Agent, Task or Workflow in them; transcript = calls whose sub-agent has a file;
refused = the client answered with an error of its own and started nothing (why = its class and the parameter it names); other = every other call without
a file; files = files of sub-agents; unnamed = those that no call names; copies = calls in a sub-agent's file with the id of a main session's call (the file
of a fork opens with a copy of the call that started it); nested = the other calls in a sub-agent's file."""
import collections, json, os, re, sys
TOOLS = ('Agent', 'Task', 'Workflow'); COLS = 'root cell sessions calls transcript refused other files unnamed copies nested why'.split()


def calls(path):
    """{id: (kind, the sub-agent's id, why)} for every call of the file"""
    use, res = [], {}
    with open(path, 'rb') as f: lines = f.read().split(b'\n')
    for l in lines:
        try: r = json.loads(l)
        except ValueError: continue
        m = r.get('message') if isinstance(r, dict) else None
        for c in m['content'] if isinstance(m, dict) and isinstance(m.get('content'), list) else ():
            if not isinstance(c, dict): continue
            if c.get('type') == 'tool_use' and c.get('name') in TOOLS: use.append(c['id'])
            if c.get('type') == 'tool_result' and c.get('tool_use_id') in use:
                x = c.get('content'); x = x if isinstance(x, str) else ' '.join(y.get('text', '') for y in x or [] if isinstance(y, dict))
                t = r.get('toolUseResult'); t = t if isinstance(t, dict) else {}; hit = re.search(r'agentId: (\w+)', x)
                bad = re.match(r'\s*<tool_use_error>(\w+)', x); par = re.search(r'parameter `(\w+)`', x)
                res[c['tool_use_id']] = ('refused' if bad else 'error' if c.get('is_error') else 'answered', t.get('agentId') or t.get('runId') or (hit and hit[1]), bad and bad[1] + (':' + par[1] if par else ''))
    return {i: res.get(i, ('no answer', None, None)) for i in use}


def cell_row(dirs):
    heads = [os.path.join(d, f) for d in dirs for f in sorted(os.listdir(d)) if f.endswith('.jsonl')]
    side = sorted({os.path.join(p, f) for d in dirs for p, _, fs in os.walk(d) for f in fs if f.endswith('.jsonl') and f != 'journal.jsonl'} - set(heads))
    n, why, named, mine = collections.Counter(sessions=len(heads), files=len(side)), set(), set(), set()
    for h in heads:
        for i, (kind, aid, w) in calls(h).items():
            mine.add(i); n['calls'] += 1; have = [s for s in side if aid and (os.path.basename(s) == 'agent-%s.jsonl' % aid or '/%s/' % aid in s)]
            named.update(have); n['transcript' if have else 'refused' if kind == 'refused' else 'other'] += 1
            if not have: why.add(w or kind)
    n['unnamed'] = len(set(side) - named)
    for s in side:
        for i in calls(s): n['copies' if i in mine else 'nested'] += 1
    return n, why


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    with open(sys.argv[2], encoding='utf-8') as f: folders = [l.strip() for l in f if l.strip()]
    assert folders and all(os.path.isdir(os.path.join(d, 'projects')) for d in folders), 'a folder of the list has no projects'
    with open(sys.argv[1], encoding='utf-8') as f: cells = [l.rstrip('\n').split('\t')[:2] for l in f if l.strip()]
    print('\t'.join(COLS))
    for cell, root in cells:
        slug = re.sub(r'[/.]', '-', os.path.join(os.path.expanduser('~'), root, cell, 'repo')); dirs = [p for p in (os.path.join(d, 'projects', slug) for d in folders) if os.path.isdir(p)]
        assert dirs, '%s %s: no transcript in any folder of the list' % (root, cell)
        n, why = cell_row(dirs); print('\t'.join([root, cell] + [str(n[c]) for c in COLS[2:-1]] + [','.join(sorted(why)) or '-']))

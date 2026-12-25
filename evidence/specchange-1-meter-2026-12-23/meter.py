"""meter.py CELL_METER PROJECTS (on the run box): the four cells of the root cells-specchange-1, one row for each lane (the main session, the sub-agents) and served
model, from cell_meter --json over the transcripts. `sessions` counts the transcript files whose served messages are of that model; one with two models is refused.
C2_USD is the cap in the cell's ctl/budgets.env, armed_cap the one that ctl/post-end-2.tsv says was armed, end the word it opens with."""
import csv, glob, json, os, subprocess, sys
METER, PROJECTS = sys.argv[1:]; ROOT = os.path.expanduser('~/cells-specchange-1')
KEYS = ('records', 'input', 'cache_write_5m', 'cache_write_1h', 'cache_read', 'output', 'T', 'cost')
print('\t'.join(('cell', 'end', 'lane', 'model', 'sessions') + KEYS + ('C2_USD', 'armed_cap')))


def model(path):
    seen = {m['model'] for m in ((json.loads(l).get('message') or {}) for l in open(path, encoding='utf-8')) if isinstance(m, dict) and m.get('role') == 'assistant' and m.get('model') != '<synthetic>'}
    assert len(seen) == 1, (path, seen); return seen.pop()


for cell in ('93323249', '18fb3eed', '22ee7d33', '6d58f1ec'):
    slug = os.path.join(PROJECTS, os.path.join(ROOT, cell, 'repo').replace('/', '-').replace('.', '-')); assert os.path.isdir(slug), slug
    d = json.loads(subprocess.run([sys.executable, METER, slug, '--json'], capture_output=True, text=True).stdout); assert not d['void'], d['void']
    cap = [l.split('=')[1].strip() for l in open(os.path.join(ROOT, cell, 'ctl/budgets.env')) if l.startswith('C2_USD=')][-1]
    with open(os.path.join(ROOT, cell, 'ctl/post-end-2.tsv'), encoding='utf-8') as f: end = next(csv.DictReader(f, delimiter='\t'))
    files = {'head': glob.glob(slug + '/*.jsonl'), 'exec': glob.glob(slug + '/*/subagents/agent-*.jsonl')}
    for lane in ('head', 'exec'):
        served = [model(p) for p in files[lane]]; assert set(served) == set(d['receipt'][lane]), (cell, lane, served)
        for m, r in sorted(d['receipt'][lane].items()):
            print('\t'.join(map(str, (cell, end['kind'], lane, m, served.count(m)) + tuple(round(r[k], 8) if k == 'cost' else r[k] for k in KEYS) + (cap, end['cap']))))

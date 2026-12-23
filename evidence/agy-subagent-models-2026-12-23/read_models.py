#!/usr/bin/env python3
"""read_models.py LIST OUT [PBSUM]    ON THE RUN BOX. Reads only: no model is called and no cell is written. It writes OUT/models.tsv and OUT/calls.tsv.
read_models.py --selftest           anywhere: a made-up cell with one sub-agent on its own label, one on another, and one that never answered

LIST has a line `cell<TAB>root<TAB>phase` for each phase of record: `cut -f1,2,4 ../agy-meter-tail-2026-12-23/requests.tsv | tail -n +2` gives the 332 of the matrix. PBSUM is the folder that holds pbsum.py,
the decoder of the client's record (default: evidence/o57-agy-subagent-unmetered-2026-10-13).

models.tsv   one row for each conversation in the client's record of a phase and each label in it. The label is the name of the model that the client wrote beside a request (field 1.19 of gen_metadata).
  role       `main`: the conversation of the cell's own stream; `sub`: every other one
  label      `-`: requests without a name, and without tokens
  requests, empty                      the requests, and those of them without tokens
  input, cache_read, output            their tokens
  max_prompt, over_200k, hi_*          the largest prompt, and the requests and tokens above the price step at 200,000 tokens of prompt
calls.tsv    one row for each sub-agent that a call of the tool `invoke_subagent` started, by the transcript of the conversation that called
  asked, ids   how many sub-agents the call asked for, and how many conversations its answer names
  model, type  the arguments `Model` and `TypeName`; `-`: the call has none; `?`: the answer names more conversations than the call asked for, so this one belongs to another call"""
import collections, glob, json, os, re, sqlite3, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else os.path.join(HERE, '..', 'o57-agy-subagent-unmetered-2026-10-13')); from pbsum import varint, walk
STEP = 200000; ID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'); CLIENT = '/.agyhome/.gemini/antigravity-cli/'
MODELS = 'cell root phase conversation role label requests empty input cache_read output max_prompt over_200k hi_input hi_cache_read hi_output'.split(); CALLS = 'cell phase parent sub asked ids model type'.split()


def label(b, path=()):
    """the text at field 1.19 of one request"""
    i = 0
    try:
        while i < len(b):
            k, i = varint(b, i); f, t = k >> 3, k & 7
            if t == 0: _, i = varint(b, i)
            elif t in (1, 5): i += 8 if t == 1 else 4
            elif t == 2:
                n, i = varint(b, i); s = b[i:i + n]; i += n
                if path + (f,) == (1, 19): return s.decode('utf-8', 'replace')
                if path + (f,) == (1,) and label(s, (1,)): return label(s, (1,))
            else: return ''
    except IndexError: pass
    return ''


def deep(o):
    """arguments that the client wrote as text are read as what they are"""
    if isinstance(o, str) and o[:1] in '[{' and o:
        try: return deep(json.loads(o))
        except ValueError: return o
    return {k: deep(v) for k, v in o.items()} if isinstance(o, dict) else [deep(v) for v in o] if isinstance(o, list) else o


def calls(o):
    if isinstance(o, dict) and o.get('name') == 'invoke_subagent': yield deep(o.get('args') or {})
    for v in o.values() if isinstance(o, dict) else o if isinstance(o, list) else (): yield from calls(v)


def lines(p):
    for l in open(p, encoding='utf-8', errors='replace'):
        try: yield json.loads(l)
        except ValueError: pass


def one(line, home=os.path.expanduser('~')):
    cell, root, phase = line.rstrip('\n').split('\t')[:3]; d = '%s/%s/%s' % (home, root, cell); aside = '%s/%s/_aside/%s/phase%s' % (home, root, cell, phase); models, asked = [], []
    if not os.path.exists('%s/ctl/agy-turnloop-%s.json' % (d, phase)) and os.path.isdir(aside): d = aside
    main = {y['conversation_id'] for o in lines('%s/ctl/stream-%s.ndjson' % (d, phase)) if isinstance(o, dict) for y in (o, o.get('step_update'), o.get('result')) if isinstance(y, dict) and y.get('conversation_id')}
    kept = {os.path.basename(p)[:-3]: p for p in sorted(glob.glob(d + CLIENT + 'conversations/*.db'))}
    for c, p in kept.items():
        by = collections.OrderedDict(); db = sqlite3.connect('file:%s?mode=ro&immutable=1' % p, uri=True)
        for (b,) in db.execute('select data from gen_metadata order by idx'):
            u = collections.Counter(); walk(b, (), u); r = [u[(1, 4, 2)], u[(1, 4, 5)], u[(1, 4, 3)]]; v = by.setdefault(label(b) or '-', [0] * 10); high = r[0] + r[1] > STEP
            for i in range(3): v[2 + i] += r[i]; v[7 + i] += r[i] * high
            v[0] += 1; v[1] += not any(r); v[5] = max(v[5], r[0] + r[1]); v[6] += high
        db.close(); models += [(cell, root, phase, c[:8], 'main' if c in main else 'sub', l) + tuple(v) for l, v in by.items()]
    for p in sorted(glob.glob(d + CLIENT + 'brain/*/.system_generated/logs/transcript_full.jsonl')):
        parent = p.split('/brain/')[1].split('/')[0]; open_calls = []
        for o in lines(p):
            new = list(calls(o))
            for a in new:
                s = a.get('Subagents', a); open_calls.append([(x.get('Model', '-'), x.get('TypeName', '-')) if isinstance(x, dict) else ('?', '?') for x in (s if isinstance(s, list) else [s])])
            ids = [] if new or not open_calls else [i for i in dict.fromkeys(ID.findall(json.dumps(o))) if i in kept and i != parent]
            if ids: want = open_calls.pop(0); asked += [(cell, phase, parent[:8], i[:8], len(want), len(ids)) + (want[n] if n < len(want) else ('?', '?')) for n, i in enumerate(ids)]
        asked += [(cell, phase, parent[:8], '-', len(w), 0) + x for w in open_calls for x in w]
    return models, asked


def selftest():
    num = lambda n: bytes([n & 127 | 128]) + num(n >> 7) if n > 127 else bytes([n]); text = lambda f, b: num(f << 3 | 2) + num(len(b)) + b; val = lambda f, n: num(f << 3) + num(n)
    ask = lambda name, i, o, c: text(1, text(4, val(2, i) + val(3, o) + val(5, c)) + text(19, name.encode())); A, B, C, D = ('%08x-0000-4000-8000-000000000000' % i for i in (10, 11, 12, 13))
    with tempfile.TemporaryDirectory() as h:
        d = h + '/r/x1'; os.makedirs(d + '/ctl'); os.makedirs(d + CLIENT + 'conversations'); log = d + CLIENT + 'brain/%s/.system_generated/logs' % A; os.makedirs(log); open(d + '/ctl/agy-turnloop-1.json', 'w').write('{}')
        open(d + '/ctl/stream-1.ndjson', 'w').write(json.dumps({'step_update': {'conversation_id': A}}) + '\nnot json\n')
        for c, rows in ((A, [ask('big', 100, 5, 300000), ask('big', 7, 1, 0)]), (B, [ask('big', 20, 2, 0)]), (C, [ask('small', 30, 3, 4), text(1, b'')]), (D, [text(1, b'')])):
            db = sqlite3.connect(d + CLIENT + 'conversations/%s.db' % c); db.execute('create table gen_metadata(idx integer, data blob)'); db.executemany('insert into gen_metadata values(?,?)', enumerate(rows)); db.commit(); db.close()
        call = lambda a: json.dumps({'tool_calls': [{'name': 'invoke_subagent', 'args': a}]}); said = lambda *i: json.dumps({'content': 'started ' + ' '.join(i)})
        open(log + '/transcript_full.jsonl', 'w').write('\n'.join([call({'Subagents': json.dumps([{'Model': 'inherit', 'TypeName': 'self'}, {'Model': 'tiny', 'TypeName': 'w'}])}), said(B, C), call({'Model': 'tiny', 'TypeName': 'flat'}), said(D, B)]) + '\n')
        got = one('x1\tr\t1\n', h)
    want = ([('x1', 'r', '1', A[:8], 'main', 'big', 2, 0, 107, 300000, 6, 300100, 1, 100, 300000, 5), ('x1', 'r', '1', B[:8], 'sub', 'big', 1, 0, 20, 0, 2, 20, 0, 0, 0, 0), ('x1', 'r', '1', C[:8], 'sub', 'small', 1, 0, 30, 4, 3, 34, 0, 0, 0, 0),
             ('x1', 'r', '1', C[:8], 'sub', '-', 1, 1, 0, 0, 0, 0, 0, 0, 0, 0), ('x1', 'r', '1', D[:8], 'sub', '-', 1, 1, 0, 0, 0, 0, 0, 0, 0, 0)],
            [('x1', '1', A[:8], B[:8], 2, 2, 'inherit', 'self'), ('x1', '1', A[:8], C[:8], 2, 2, 'tiny', 'w'), ('x1', '1', A[:8], D[:8], 1, 2, 'tiny', 'flat'), ('x1', '1', A[:8], B[:8], 1, 2, '?', '?')])
    print('read_models: the made-up cell reads as it was made' if got == want else 'read_models: NOT as made:\n%s\n%s' % (got, want)); return got != want


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']: sys.exit(selftest())
    if len(sys.argv) not in (3, 4): sys.exit(__doc__)
    with ProcessPoolExecutor(3) as pool: read = list(pool.map(one, [l for l in open(sys.argv[1]) if l.strip()], chunksize=4))
    for name, head, k in (('models.tsv', MODELS, 0), ('calls.tsv', CALLS, 1)): open(os.path.join(sys.argv[2], name), 'w', encoding='utf-8').write('\n'.join('\t'.join(map(str, r)) for r in [head] + [r for got in read for r in got[k]]) + '\n')

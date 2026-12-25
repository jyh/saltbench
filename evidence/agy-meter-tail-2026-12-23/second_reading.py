#!/usr/bin/env python3
"""second_reading.py CELLROOTS.tsv OUTDIR      ON THE RUN BOX. Reads only; no model is called and no cell is written.

A second reading of the sub-agent tokens of the Gemini cells (O57), by another author and from another table than
unmetered2.py and read_requests.py. Those two sum the table `gen_metadata`; this one sums the usage that the client writes on
the STEP it belongs to (table `steps`, column metadata, field 9: 2 input, 3 output, 5 cache read, 7 the request's own id), one
request counted once by its id, and then asks `gen_metadata` (field 1.4, the same keys) for the same requests.

Population: every AGY row of CELLROOTS.tsv (cell, root), and in it each phase N that has ctl/agy-meter-N.json.
A phase that is not in the cell any more is taken from the folder that the launcher's own receipt names
(ctl/aside-N.tsv, line `# destination`), never from a guessed path; no receipt and no stream is a refusal.
Arm, task and model are read from the cell (ctl/arm, ctl/task, the meter's requested_model), never from its name.

phases.tsv, one row for each phase:
  receipt     the receipt's files, all there with the size it wrote / all it names; and .agyhome and tmp by their summed size
  stream_main the stream's own conversations (the ids of init, step_update and result events)
  cwd         `own` if the stream was started in this cell's repo, `source` if in the repo that ctl/copied-from.tsv names, else the path
  meter_*     what the published tables took for this phase
  k, reqs     the meter is the sum of the first k of the reqs requests of the main record, on EACH of the three keys; `NONE` if no k is
  tail_T      the main record's tokens after k
  window      seconds from the phase's start to its first request, and from its last request to its end
              (end = ctl/end-N, start = end less the loop's wall_seconds)
conversations.tsv, one row for each record (*.db) in the phase's client home:
  role        main, or sub
  named       a sub-agent's id stands in the phase's own stream (`stream`), or only in a record of the same home (`record`), or `NO`
  steps_n, steps_T   requests and tokens by the steps; gen_n, gen_T by gen_metadata; both  the requests that the two tables share;
  gen_no_usage  the entries of gen_metadata that carry no request id: all without a token, one with tokens is a refusal
requests.ids  every request id with its record: one id in two records would be counted twice
"""
import csv, datetime, glob, json, os, re, sqlite3, sys
from concurrent.futures import ProcessPoolExecutor
HOME = os.path.expanduser('~')


def varint(b, i):
    r = s = 0
    while True:
        c = b[i]; i += 1; r |= (c & 127) << s; s += 7
        if c < 128: return r, i


def fields(b):
    """the top fields of one protobuf message: [(number, value)]; a value is an int or bytes; bytes that are no message raise"""
    i, out = 0, []
    while i < len(b):
        key, i = varint(b, i); f, t = key >> 3, key & 7
        if t == 0: v, i = varint(b, i)
        elif t == 2:
            n, i = varint(b, i); v = b[i:i + n]; i += n
            if len(v) != n: raise ValueError('cut message')
        elif t in (1, 5): n = 8 if t == 1 else 4; v = b[i:i + n]; i += n
        else: raise ValueError('wire type %d' % t)
        out.append((f, v))
    return out


def sub(b, *path):
    """the one sub-message at path, or None; two of them raise"""
    for f in path:
        got = [v for g, v in fields(b) if g == f and isinstance(v, bytes)]
        if not got: return None
        if len(got) > 1: raise ValueError('field %d stands %d times' % (f, len(got)))
        b = got[0]
    return b


def usage(b):
    d = {}
    for f, v in fields(b):
        if f in (2, 3, 5, 7):
            if f in d: raise ValueError('usage field %d twice' % f)
            d[f] = v
    if 7 not in d:
        if any(d.values()): raise ValueError('usage with tokens and without a request id')
        return None, (0, 0, 0)
    return d[7].decode(), (d.get(2, 0), d.get(3, 0), d.get(5, 0))


def stamp(b):
    d = dict(fields(b)); return d.get(1, 0) + d.get(2, 0) / 1e9


def record(path):
    """one conversation: the requests of `steps` in their order, those of gen_metadata, the first and last time, every byte of the steps"""
    if any(os.path.exists(path + x) for x in ('-wal', '-journal')): raise SystemExit('%s has a journal: immutable would not see it' % path)
    c = sqlite3.connect('file:%s?mode=ro&immutable=1' % path, uri=True); steps, times = {}, []
    for (m,) in c.execute('select metadata from steps order by idx'):
        if not m: continue
        t = sub(m, 1)
        if t is not None: times.append(stamp(t))
        for f, v in fields(m):
            if f == 9:
                i, u = usage(v)
                if i is None: continue
                if i in steps and steps[i] != u: raise SystemExit('%s: request %s has two usages' % (path, i))
                steps[i] = u
    gen, seen = {}, 0
    for (d,) in c.execute('select data from gen_metadata order by idx'):
        g = sub(d, 1, 4); seen += 1
        if g is None: continue
        i, u = usage(g)
        if i is None: continue      # a request that ended without an answer: no id and no tokens
        if i in gen: raise SystemExit('%s: gen_metadata has request %s twice' % (path, i))
        gen[i] = u
    return steps, gen, seen, times


def total(d): return sum(sum(u) for u in d.values())


def tree(p):
    """the summed size of the plain files under p, links not followed"""
    return sum(os.lstat(os.path.join(a, f)).st_size for a, _, fs in os.walk(p) for f in fs if os.path.isfile(os.path.join(a, f)) and not os.path.islink(os.path.join(a, f)))


def one(row):
    cell, root = row; own = '%s/%s/%s' % (HOME, root, cell); ctl = own + '/ctl/'; text = lambda f: open(ctl + f).read()
    P, C, I = [], [], []
    for mp in sorted(glob.glob(ctl + 'agy-meter-*.json')):
        n = re.search(r'-(\d+)\.json$', mp)[1]; meter = json.load(open(mp)); base, where, receipt = own, 'cell', '-'
        if os.path.exists(ctl + 'aside-%s.tsv' % n):
            L = [l.rstrip('\n').split('\t') for l in open(ctl + 'aside-%s.tsv' % n)]; dest = [l[1] for l in L if l[0] == '# destination']
            if len(dest) != 1 or not dest[0].startswith('%s/%s/_aside/%s/' % (HOME, root, cell)): raise SystemExit('%s: destination %s' % (cell, dest))
            base, where = dest[0], 'aside'; files = [(l[0], int(l[1])) for l in L if len(l) == 2 and not l[0].startswith('#')]
            plain = [(f, s) for f, s in files if os.path.isfile(base + '/' + f)]; dirs = [(f, s) for f, s in files if os.path.isdir(base + '/' + f)]
            receipt = '%d/%d' % (sum(os.path.getsize(base + '/' + f) == s for f, s in plain), len(files) - len(dirs)) + ''.join(' %s%+d' % (f, tree(base + '/' + f) - s) for f, s in dirs)
        stream = '%s/ctl/stream-%s.ndjson' % (base, n)
        if not os.path.exists(stream): raise SystemExit('%s phase %s: no stream in %s' % (cell, n, base))
        raw = open(stream, encoding='utf-8', errors='replace').read(); main, cwd, last = set(), set(), None
        for x in raw.splitlines():
            try: o = json.loads(x)
            except ValueError: continue
            if not isinstance(o, dict): continue
            for y in (o, o.get('step_update'), o.get('result')):
                if isinstance(y, dict) and y.get('conversation_id'): main.add(y['conversation_id'])
            if isinstance(o.get('init'), dict): cwd.add(o['init'].get('cwd'))
            if o.get('event') == 'result': last = o['result'].get('usage') or last
        src = re.search(r'^source\t(.+)$', text('copied-from.tsv'), re.M) if os.path.exists(ctl + 'copied-from.tsv') else None
        place = 'own' if cwd == {own + '/repo'} else 'source' if src and cwd == {src[1] + '/repo'} else ','.join(sorted(map(str, cwd)))
        key = meter['per_key']; want = (key['input_tokens'], key['output_tokens'], key['cache_read_tokens'])
        if sum(want) != meter['T']: raise SystemExit('%s phase %s: T is not the sum of the three keys' % (cell, n))
        said = tuple((last or {}).get(k, -1) for k in ('input_tokens', 'output_tokens', 'cache_read_tokens'))
        end = datetime.datetime.fromisoformat(text('end-' + n).split()[0].replace('Z', '+00:00')).timestamp()
        start = end - json.load(open('%s/ctl/agy-turnloop-%s.json' % (base, n)))['wall_seconds']
        dbs = sorted(glob.glob(base + '/.agyhome/.gemini/antigravity-cli/conversations/*.db')); ids = [os.path.basename(p)[:-3] for p in dbs]
        other = {i: b''.join(b'' if j == i else open(q, 'rb').read() for j, q in zip(ids, dbs)) if i not in main and i not in raw else b'' for i in ids}
        k = reqs = tail = '-'; times = []
        for i, p in zip(ids, dbs):
            steps, gen, seen, t = record(p); times += t; role = 'main' if i in main else 'sub'
            if role == 'main':
                acc, k, reqs = (0, 0, 0), 'NONE', len(steps)
                for j, u in enumerate(steps.values(), 1):
                    acc = tuple(a + b for a, b in zip(acc, u))
                    if acc == want: k, tail = j, total(steps) - sum(acc)
            named = '-' if role == 'main' else 'stream' if i in raw else 'record' if i.encode() in other[i] else 'NO'
            both = sum(steps.get(x) == u for x, u in gen.items())
            C.append((cell, root, n, where, i, role, named, len(steps), total(steps), len(gen), total(gen), both, seen - len(gen)) + tuple(sum(u[q] for u in steps.values()) for q in range(3)))
            I += [(x, cell, n, i) for x in set(steps) | set(gen)]
        P.append((cell, root, text('arm').strip(), text('task').split()[0] if text('task').strip() else '?', meter['requested_model'], n, where, receipt, len(main), len(set(ids) & main), len(set(ids) - main), place,
                  meter['T'], 'same' if said == want else 'DIFFERS', k, reqs, tail, '%.0f' % (min(times) - start) if times else '-', '%.0f' % (end - max(times)) if times else '-'))
    return P, C, I


if __name__ == '__main__':
    rows = [(r['cell'], r['root']) for r in csv.DictReader((l for l in open(sys.argv[1]) if not l.startswith('#')), delimiter='\t') if r['shape'] == 'AGY']
    P, C, I = [], [], []
    with ProcessPoolExecutor(6) as ex:
        for p, c, i in ex.map(one, rows, chunksize=4): P += p; C += c; I += i
    put = lambda f, h, L: open(os.path.join(sys.argv[2], f), 'w').write('\n'.join('\t'.join(map(str, x)) for x in [h] + L) + '\n')
    put('phases.tsv', 'cell root arm task model phase where receipt stream_main main_db sub_db cwd meter_T stream_result k reqs tail_T first_s last_s'.split(), P)
    put('conversations.tsv', 'cell root phase where conversation role named steps_n steps_T gen_n gen_T both gen_no_usage input output cache_read'.split(), C)
    put('requests.ids', 'request cell phase conversation'.split(), sorted(I))
    print('cells', len(rows), 'phases', len(P), 'records', len(C), 'requests', len(I))

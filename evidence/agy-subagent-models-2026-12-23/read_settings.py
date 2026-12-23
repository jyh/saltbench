#!/usr/bin/env python3
"""read_settings.py LIST > settings.tsv     ON THE RUN BOX. Reads only: no model is called and no cell is written.
read_settings.py --selftest                 anywhere: made-up requests, with every field, with some of them and with none

LIST has a line `cell<TAB>root<TAB>phase` for each phase. One row for each conversation in the client's record of the phase and each number in it (table gen_metadata of conversations/*.db, one line of it for each request):
  role      `main`: the conversation of the cell's own stream; `sub`: every other one
  number    fields 1.3 and 1.4.1, the client's own number of the model, a different one for each setting; one number if the two fields are equal, `a/b` if they are not
  id        field 3.28, the full id with its setting. The client writes it in some lines only: every different one that stands in a line with this number, `-` if none does
  requests  the lines with this number"""
import collections, glob, json, os, sqlite3, sys
from concurrent.futures import ProcessPoolExecutor
CLIENT = '/.agyhome/.gemini/antigravity-cli/'
WANT = {(1, 3): 'n3', (1, 4, 1): 'n41', (3, 28): 'id'}
COLUMNS = 'cell root phase conversation role number id requests'.split()


def varint(b, i):
    n = s = 0
    while True:
        c = b[i]; i += 1; n |= (c & 127) << s; s += 7
        if c < 128: return n, i


def fields(b, path=(), got=None):
    """the wanted fields of one line; only the messages on the way to one of them are opened"""
    got = {} if got is None else got; i = 0
    while i < len(b):
        k, i = varint(b, i); f, t = k >> 3, k & 7; p = path + (f,)
        if t == 0:
            v, i = varint(b, i)
            if p in WANT: got[WANT[p]] = v
        elif t in (1, 5): i += 8 if t == 1 else 4
        elif t == 2:
            n, i = varint(b, i); s = b[i:i + n]; i += n
            if p in WANT: got[WANT[p]] = s.decode('utf-8', 'replace')
            elif any(w[:len(p)] == p for w in WANT): fields(s, p, got)
        else: raise ValueError('wire type %d at %s' % (t, p))
    return got


def rows(path):
    by = collections.OrderedDict(); db = sqlite3.connect('file:%s?mode=ro&immutable=1' % path, uri=True)
    for (b,) in db.execute('select data from gen_metadata order by idx'):
        g = fields(b); v = by.setdefault('/'.join(dict.fromkeys(str(g[x]) for x in ('n3', 'n41') if x in g)) or '-', [set(), 0]); v[0] |= {g['id']} if g.get('id') else set(); v[1] += 1
    db.close(); return [(n, ','.join(sorted(ids)) or '-', q) for n, (ids, q) in by.items()]


def phase(line, home=os.path.expanduser('~')):
    cell, root, n = line.rstrip('\n').split('\t')[:3]; d = '%s/%s/%s' % (home, root, cell); aside = '%s/%s/_aside/%s/phase%s' % (home, root, cell, n)
    if not os.path.exists('%s/ctl/agy-turnloop-%s.json' % (d, n)) and os.path.isdir(aside): d = aside
    main = set()
    for l in open('%s/ctl/stream-%s.ndjson' % (d, n), errors='replace'):
        try: o = json.loads(l)
        except ValueError: continue
        if isinstance(o, dict): main |= {y['conversation_id'] for y in (o, o.get('step_update'), o.get('result')) if isinstance(y, dict) and y.get('conversation_id')}
    return [(cell, root, n, c[:8], 'main' if c in main else 'sub') + r for p in sorted(glob.glob(d + CLIENT + 'conversations/*.db')) for c in [os.path.basename(p)[:-3]] for r in rows(p)] or [(cell, root, n, '-', 'NO RECORD', '-', '-', 0)]


def selftest():
    num = lambda n: bytes([n & 127 | 128]) + num(n >> 7) if n > 127 else bytes([n]); text = lambda f, b: num(f << 3 | 2) + num(len(b)) + b; val = lambda f, n: num(f << 3) + num(n)
    import tempfile
    line = lambda a, b, i=b'': text(1, text(1, b'\xff\xff not a message') + val(3, a) + text(4, val(1, b) + val(2, 9)) + text(19, b'a name')) + (text(3, text(28, i)) if i else b'')
    with tempfile.TemporaryDirectory() as h:
        db = sqlite3.connect(h + '/a.db'); db.execute('create table gen_metadata(idx integer, data blob)'); db.executemany('insert into gen_metadata values(?,?)', enumerate([line(1534, 1534), line(1534, 1534, b'm-low'), line(7, 8), line(1534, 1534, b'm-high'), text(1, b''), line(1534, 1534)])); db.commit(); db.close(); got = rows(h + '/a.db')
    want = [('1534', 'm-high,m-low', 4), ('7/8', '-', 1), ('-', '-', 1)]
    print('read_settings: the made-up lines read as they were made' if got == want else 'read_settings: NOT as made:\n%s\n%s' % (got, want)); return got != want


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--selftest']: sys.exit(selftest())
    if len(a) != 1: sys.exit(__doc__)
    print('\t'.join(COLUMNS))
    with ProcessPoolExecutor(3) as pool:
        for got in pool.map(phase, [l for l in open(a[0]) if l.strip()], chunksize=4):
            for r in got: print('\t'.join(map(str, r)))

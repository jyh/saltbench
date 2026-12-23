#!/usr/bin/env python3
"""read_requests.py LIST > requests.tsv      ON THE RUN BOX. Reads only: no model is called and no cell is written.
read_requests.py --selftest                   anywhere: three made-up phases, one of them set aside, read with the finder below and with the one that O57 used

LIST has a line `cell<TAB>root<TAB>phase` for each of the 332 phases of record (`cut -f1,2,4 requests.tsv | tail -n +2` gives it). The decoder of the client's own record of a conversation is
pbsum.py in evidence/o57-agy-subagent-unmetered-2026-10-13; a second argument names another folder that holds it.

The meter (ctl/agy-meter-N.json) takes the usage of the LAST result event of the main conversation's stream. The client also keeps one entry for each request, conversations/<id>.db, table gen_metadata. Asked of each phase:
is the meter's T the sum of the FIRST k of the main conversation's requests, in their order? What stands after k is what the main conversation used after its last result, and no meter has it.

  meter_T     input + output + cache read, as the meter has it
  requests    the requests in the main conversation's own record; `-`: no record of that conversation was found (no phase of record is such a one)
  in_meter    k, the number of first requests whose sum is meter_T to the token; `NONE` if there is no such k
  after       the requests after k
  after_T     their tokens
  subs        the records of other conversations in the same client home: the sub-agents, which the meter never reads (O57)
  sub_T       their tokens, by the same sum
  late_steps  steps of the main conversation's model 5 s or more after the last result event, by the client's transcript: a second sight of the same thing"""
import collections, datetime, glob, itertools, json, os, re, sqlite3, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(HERE, '..', 'o57-agy-subagent-unmetered-2026-10-13')); from pbsum import walk
H = os.path.expanduser('~'); COLUMNS = 'cell root arm phase results meter_T requests in_meter after after_T subs sub_T late_steps'.split()
seconds = lambda s: datetime.datetime.fromisoformat(re.sub(r'(\.\d{1,6})\d*', r'\1', s).replace('Z', '+00:00')).timestamp()


def records(d):
    """the client's records of conversations under one phase's folder, by the whole path"""
    return glob.glob(d + '/.agyhome/.gemini/antigravity-cli/conversations/*.db')


def records_of_o57(d):
    """as unmetered2.py asked for a phase that was set aside: `**` does not enter a folder whose name begins with a dot, and .agyhome is one"""
    return glob.glob(d + '/**/conversations/*.db', recursive=True)


def each(p):
    """the tokens of each request of one conversation, in order: input, output, cache read"""
    out = []; db = sqlite3.connect('file:%s?mode=ro&immutable=1' % p, uri=True)
    for (b,) in db.execute('select data from gen_metadata order by idx'):
        c = collections.Counter(); walk(b, (), c); out.append(c[(1, 4, 2)] + c[(1, 4, 3)] + c[(1, 4, 5)])
    db.close(); return out


def one(line):
    cell, root, phase = line.rstrip('\n').split('\t')[:3]; own = '%s/%s/%s' % (H, root, cell); d = own; aside = '%s/%s/_aside/%s/phase%s' % (H, root, cell, phase)
    if not os.path.exists('%s/ctl/agy-turnloop-%s.json' % (d, phase)) and os.path.isdir(aside): d = aside
    meter = json.load(open('%s/ctl/agy-meter-%s.json' % (d if os.path.exists('%s/ctl/agy-meter-%s.json' % (d, phase)) else own, phase)))['T']; main, results, conversations = set(), [], set()
    for x in open('%s/ctl/stream-%s.ndjson' % (d, phase), encoding='utf-8', errors='replace'):
        m = re.search(r'"conversation_id":"([0-9a-f-]{36})"', x[:300])
        if m: conversations.add(m[1])
        try: o = json.loads(x)
        except ValueError: continue
        for y in (o, o.get('step_update'), o.get('result')):      # the stream's own conversation; a sub-agent's id stands deeper
            if isinstance(y, dict) and y.get('conversation_id'): main.add(y['conversation_id'])
        if o.get('event') == 'result': results.append(o['result'].get('duration_seconds') or 0)
    kept = records(d); found = [p for p in kept if os.path.basename(p)[:-3] in main]; subs = [p for p in kept if p not in found]
    if len(found) > 1: raise SystemExit('%s phase %s: %d records of a main conversation' % (cell, phase, len(found)))
    sums = list(itertools.accumulate(t for p in found for t in each(p))); total = sums[-1] if sums else 0
    k = next((i + 1 for i in range(len(sums) - 1, -1, -1) if sums[i] == meter), None)
    loop = json.load(open('%s/ctl/agy-turnloop-%s.json' % (d, phase))); end = seconds(open('%s/ctl/end-%s' % (own, phase)).read().split()[0]); start = end - loop['wall_seconds']; best = []
    user = lambda r: r.get('source') == 'USER_EXPLICIT' and r.get('type') == 'USER_INPUT'
    for p in glob.glob(d + '/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript.jsonl'):
        if p.split('/brain/')[1].split('/')[0] not in conversations: continue
        v = [(seconds(r['created_at']), r) for r in map(json.loads, open(p, encoding='utf-8', errors='replace'))]; v = [(t, r) for t, r in v if start - 5 <= t <= end + 5]
        if sum(user(r) for _, r in v) > sum(user(r) for _, r in best): best = v
    first = min(t for t, r in best if user(r)); late = sum(r.get('source') == 'MODEL' and t > first + max(results) + 5 for t, r in best); arm = 'salt-diet' if 'salt' in root else 'plain'
    return (cell, root, arm, phase, len(results), meter) + (('-',) * 4 if not found else (len(sums), k or 'NONE', len(sums) - k if k else '-', total - meter if k else '-')) + (len(subs), sum(sum(each(p)) for p in subs), late)


def varint(n):
    out = b''
    while n > 127: out += bytes([n & 127 | 128]); n >>= 7
    return out + bytes([n])


def make(home, d, own, phase, main, meter):
    """one phase as the turn loop and the client leave it: {conversation: [(input, output, cache read), ...]}, the first of them the main one, whose result event stands 10 s after the start"""
    ids = ['%08d-0000-0000-0000-000000000000' % i for i in range(len(main))]; client = d + '/.agyhome/.gemini/antigravity-cli'; at = lambda s: '2026-01-01T00:%02d:%02dZ' % divmod(s, 60)
    for p in (d + '/ctl', own + '/ctl', client + '/conversations', client + '/brain/%s/.system_generated/logs' % ids[0]): os.makedirs(p, exist_ok=True)
    def write(p, *lines):
        with open(p, 'w') as f: f.writelines(x + '\n' for x in lines)
    write('%s/ctl/agy-meter-%s.json' % (d, phase), json.dumps({'T': meter})); write('%s/ctl/agy-turnloop-%s.json' % (d, phase), json.dumps({'wall_seconds': 60})); write('%s/ctl/end-%s' % (own, phase), at(60) + ' rc=0')
    write('%s/ctl/stream-%s.ndjson' % (d, phase), '{"conversation_id":"%s","event":"init"}' % ids[0], json.dumps({'event': 'result', 'result': {'duration_seconds': 10, 'conversation_id': ids[0]}}))
    write(client + '/brain/%s/.system_generated/logs/transcript.jsonl' % ids[0], json.dumps({'created_at': at(0), 'source': 'USER_EXPLICIT', 'type': 'USER_INPUT'}), *(json.dumps({'created_at': at(s), 'source': 'MODEL', 'type': 'X'}) for s in ([5, 30] if meter < sum(map(sum, main[0])) else [5])))
    for i, requests in zip(ids, main):
        db = sqlite3.connect('%s/conversations/%s.db' % (client, i)); db.execute('create table gen_metadata (idx integer, data blob)')
        for n, (a, b, c) in enumerate(requests):
            usage = b''.join(bytes([f << 3]) + varint(v) for f, v in ((2, a), (3, b), (5, c))); inner = bytes([4 << 3 | 2]) + varint(len(usage)) + usage; db.execute('insert into gen_metadata values (?, ?)', (n, bytes([1 << 3 | 2]) + varint(len(inner)) + inner))
        db.commit(); db.close()


def selftest():
    global H, records
    with tempfile.TemporaryDirectory() as H:
        root = H + '/cells-t-salt/'; whole, sub = [(100, 20, 3000), (50, 5, 4000)], [(7, 1, 900)]
        make(H, root + '_aside/a/phase1', root + 'a', '1', [whole, sub, sub], 7175)      # set aside, with two sub-agents
        make(H, root + 'a', root + 'a', '2', [whole], 7175)                              # the second phase of the same cell
        make(H, root + 'b', root + 'b', '1', [whole + sub, sub], 7175)                   # one request after the last result
        want = [('a', 'cells-t-salt', 'salt-diet', '1', 1, 7175, 2, 2, 0, 0, 2, 1816, 0), ('a', 'cells-t-salt', 'salt-diet', '2', 1, 7175, 2, 2, 0, 0, 0, 0, 0), ('b', 'cells-t-salt', 'salt-diet', '1', 1, 7175, 3, 2, 1, 908, 1, 908, 1)]
        ask = lambda: [one('%s\tcells-t-salt\t%s\n' % x) for x in (('a', '1'), ('a', '2'), ('b', '1'))]; got = ask(); mine = records; records = records_of_o57; old = ask(); records = mine
    bad = ['read %s, not %s' % (g, w) for g, w in zip(got, want) if g != w]
    if [r[6:12] for r in old] != [('-',) * 4 + (0, 0)] * 3: bad.append("O57's finder is not blind to a record behind a folder with a dot, so this test shows nothing: %s" % old)
    print('self-test: 3 phases and the old finder, not as they should be: %s' % ('\n'.join(bad) or 'none')); return 1 if bad else 0


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']: sys.exit(selftest())
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    print('\t'.join(COLUMNS))
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(one, [l for l in open(sys.argv[1]) if l.strip()], chunksize=4): print('\t'.join(map(str, r)))

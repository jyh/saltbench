#!/usr/bin/env python3
"""read_stream_models.py LIST > stream-models.tsv      ON THE RUN BOX. Reads only: no model is called and no cell is written.
read_stream_models.py --selftest                       anywhere: a made-up stream whose results name no model, and one whose results do

LIST has a line `cell<TAB>root<TAB>phase` for each phase. Asked of the client's stream (ctl/stream-N.ndjson, or the copy that level 8 set aside): which model does it name, and where?
  asked     the model in the `init` events, which is the one that the launch asked for
  results   the `result` events
  named     the `result` events that name a model themselves. The meter (agy_meter_v3.py) takes the model of a result, and where there is none the one of `init`: so where `named` is 0 its `served_models` is `asked`"""
import json, os, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
COLUMNS = 'cell root phase asked results named'.split()


def read(path):
    asked, results, named = set(), 0, 0
    for line in open(path, errors='replace'):
        if '"init"' not in line and '"result"' not in line: continue
        try: d = json.loads(line)
        except ValueError: continue
        if d.get('event') == 'init': asked.add((d.get('init') or {}).get('model') or '-')
        if d.get('event') == 'result': results += 1; named += bool((d.get('result') or {}).get('model'))
    return ','.join(sorted(asked)) or '-', results, named


def phase(x):
    cell, root, n = x; home = os.path.expanduser('~/' + root); own, aside = '%s/%s/ctl/stream-%s.ndjson' % (home, cell, n), '%s/_aside/%s/phase%s/ctl/stream-%s.ndjson' % (home, cell, n, n)
    return (cell, root, n) + read(own if os.path.exists(own) else aside)


def main(a):
    if a == ['--selftest']:
        with tempfile.NamedTemporaryFile('w', suffix='.ndjson') as f:
            seen = []
            for own in ({}, {'model': 'm-low'}):
                f.seek(0); f.truncate(); f.write('\n'.join(map(json.dumps, ({'event': 'init', 'init': {'model': 'm-high'}}, {'event': 'step_update'}, {'event': 'result', 'result': dict(own, status='x')}))) + '\n{"event": "result", cut\n'); f.flush(); seen.append(read(f.name))
        good = seen == [('m-high', 1, 0), ('m-high', 1, 1)]; print('self-test: %s' % ('ok' if good else seen)); return not good
    if len(a) != 1: print(__doc__); return 2
    print('\t'.join(COLUMNS))
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(phase, [l.rstrip('\n').split('\t') for l in open(a[0])], chunksize=8): print('\t'.join(map(str, r)))
    return 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

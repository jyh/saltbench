#!/usr/bin/env python3
"""read_level1.py HOME_OF_THE_CELLS > cells.tsv      ON THE RUN BOX. Reads only; writes nothing but its output.
One row for each of the 49 cell directories of level 1 (the 18 roots below, all of them cells-s3-*), from the cell's own receipts under ctl/. It runs no test: the verdicts are in scores/, the scorer's own output.
A cell that never fired has a row with a - for each value, and `fired` is no. In a cell that did, a receipt that is missing or cannot be parsed ends the run; nothing is filled in.

  end               the word of the end marker, ctl/end-1
  run_verdict       - in the 41 meters that were written before the field was; the four top-ups have it
  print_timeouts    lines of the client's stderr that name a turn cut by the per-turn deadline (the scorer's TRUNCATED)"""
import glob, json, os, sys

HOME = sys.argv[1]
ROOTS = ('cells-s3-crc32-plain cells-s3-crc32-plain-v2 cells-s3-crc32-plain-stmt cells-s3-freelist-plain cells-s3-freelist-plain-topup-s2k cells-s3-freelist-plain-stmt cells-s3-freelist-plain-stmt-topup-s2k cells-s3-lru-plain '
         'cells-s3-lru-plain-stmt cells-s3-paxos-plain cells-s3-crc32-saltdiet cells-s3-crc32-saltdiet-stmt cells-s3-crc32-saltdiet-stmt-topup-s2k cells-s3-freelist-saltdiet cells-s3-freelist-saltdiet-stmt cells-s3-lru-saltdiet '
         'cells-s3-lru-saltdiet-stmt cells-s3-paxos-saltdiet').split()
COLS = 'cell root fired arm problem model served end landed done_reason rc wall_s turns_sent results T input_tokens cache_read_tokens output_tokens commands_run commands_ok run_verdict print_timeouts'.split()


def text(*p):
    with open(os.path.join(*p), encoding='utf-8', errors='replace') as f:
        return f.read()


def row(cell):
    ctl = os.path.join(cell, 'ctl'); r = dict.fromkeys(COLS, '-'); r.update(cell=os.path.basename(cell), root=os.path.basename(os.path.dirname(cell)), fired='no')
    if not os.path.exists(os.path.join(ctl, 'agy-meter-1.json')) and not os.path.exists(os.path.join(ctl, 'agy-turnloop-1.json')):
        assert not os.path.exists(os.path.join(ctl, 'end-1')), cell + ' has an end and no meter'
        return r
    loop, meter = json.loads(text(ctl, 'agy-turnloop-1.json')), json.loads(text(ctl, 'agy-meter-1.json'))
    r.update(fired='yes', arm=text(ctl, 'arm').strip(), problem=text(ctl, 'task').split('\t')[0].strip(), model=meter['requested_model'], served=','.join(meter['served_models']), end=text(ctl, 'end-1').split()[1])
    r.update({k: loop[k] for k in ('landed', 'done_reason', 'rc', 'turns_sent', 'results')}, wall_s=loop['wall_seconds'])
    r.update({k: meter[k] for k in ('T', 'commands_run', 'commands_ok')}, run_verdict=meter.get('run_verdict', '-'), **{k: meter['per_key'].get(k, 0) for k in ('input_tokens', 'cache_read_tokens', 'output_tokens')})
    r['print_timeouts'] = sum('print timeout' in l for l in text(ctl, 'agy-stderr-1.txt').splitlines())
    return r


extra = sorted({p.split(os.sep)[-4] for p in glob.glob(os.path.join(HOME, 'cells-s3*', 's3*', 'ctl', 'agy-*-1.json'))} - set(ROOTS)); assert not extra, 'roots of level 1 with a cell that ran, and the list does not name them: ' + ' '.join(extra)
rows = []
for root in ROOTS:
    at = os.path.join(HOME, root); cells = sorted(c for c in os.listdir(at) if c.startswith('s3') and os.path.isdir(os.path.join(at, c))); assert cells, root + ' has no cell'
    rows += [row(os.path.join(at, c)) for c in cells]
assert len({r['cell'] for r in rows}) == len(rows), 'a cell stands in two roots'
print('\t'.join(COLS))
for r in rows:
    assert set(r) == set(COLS), set(r) ^ set(COLS); print('\t'.join(str(r[c]) for c in COLS))
print(len(rows), 'directories,', sum(r['fired'] == 'yes' for r in rows), 'with a meter', file=sys.stderr)

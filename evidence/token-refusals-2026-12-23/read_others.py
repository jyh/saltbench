"""read_others.py REFUSALS: every client log on the run box that holds the refusal of the token endpoint and is not one of the phases of refusals.tsv. Run on the run box, beside read_refusals.py; it opens files to read and writes nothing.

REFUSALS is refusals.tsv. The logs are those named agy-client-<phase>.log anywhere under a folder `cells*` of the home folder, copies and set-aside phases too. Columns: cell, folder, phase; ran_s, the
seconds from the launcher's `TURN LOOP ON` to its `CLIENT EXITED` in the cell's launch.log; log_s, refusals, first_s, last_s and failed as in refusals.tsv (a client can live on after its cell ended, so log_s can be longer than ran_s); landed (`yes`, `no`, or `-` where the turn loop left no record); allowed, whether the fence of the cell lets the client reach the token endpoint. The last line says how many logs were read."""
import csv, glob, json, os, re, sys
from datetime import datetime
from read_refusals import NEEDLE, read


def ran(d):
    with open(d + '/ctl/launch.log', encoding='utf-8', errors='replace') as f:
        at = [(m[2], datetime.strptime(m[1], '%Y-%m-%dT%H:%M:%SZ')) for m in re.finditer(r'^(\S+Z) (TURN LOOP ON|CLIENT EXITED)\b', f.read(), re.M)]
    if [w for w, _ in at] != ['TURN LOOP ON', 'CLIENT EXITED']: sys.exit('not one start and one end in the launch.log of ' + d)
    return '%d' % (at[1][1] - at[0][1]).total_seconds()


H = os.path.expanduser('~/'); known = {('%s/%s' % (r['root'], r['cell']), r['phase']) for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
logs = sorted(glob.glob(H + 'cells*/*/ctl/agy-client-*.log') + glob.glob(H + 'cells*/_aside*/*/ctl/agy-client-*.log') + glob.glob(H + 'cells*/_aside*/*/*/ctl/agy-client-*.log')); rows = []
for log in logs:
    d = os.path.dirname(os.path.dirname(log)); phase = re.search(r'agy-client-(\w+)\.log$', log)[1]; where = os.path.relpath(d, H)
    with open(log, encoding='utf-8', errors='replace') as f:
        if NEEDLE not in f.read() or (where, phase) in known: continue
    try: landed = {True: 'yes', False: 'no'}[json.load(open('%s/ctl/agy-turnloop-%s.json' % (d, phase)))['landed']]
    except (OSError, KeyError, ValueError): landed = '-'
    try: allowed = 'yes' if 'oauth2.googleapis.com' in json.load(open(d + '/ctl/srt-settings.json'))['network']['allowedDomains'] else 'no'
    except (OSError, KeyError, ValueError): allowed = '-'
    rows.append([os.path.basename(d) if 'phase' not in os.path.basename(d) else where.split('/')[-2], os.path.dirname(where), phase, ran(d), *read(log), landed, allowed])
print('\t'.join('cell folder phase ran_s log_s refusals first_s last_s failed landed allowed'.split()))
for r in rows: print('\t'.join(r))
print('# %d logs read, %d of them phases of refusals.tsv' % (len(logs), sum((os.path.relpath(os.path.dirname(os.path.dirname(l)), H), re.search(r'agy-client-(\w+)\.log$', l)[1]) in known for l in logs)))

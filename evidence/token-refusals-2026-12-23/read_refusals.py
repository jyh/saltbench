"""read_refusals.py TURNS: when the Gemini client was refused a new token, for each of the 332 phases of record of the Gemini lane. Run on the run box; it opens files to read and writes nothing.

TURNS is evidence/agy-held-turns-2026-12-23/turns.tsv, which names the phases. Columns:
  done_reason   the turn loop's own word for the end of the phase
  log_s         seconds from the first to the last time stamp of the client's own log
  refusals      lines of that log that hold the refusal of the token endpoint, and first_s, last_s: the seconds from the log's start to the first and to the last of them
  failed        lines of the log that say `token refresh failed`, whatever the reason: a second needle, for a refusal in other words
  stderr        lines of the client's stderr that hold the refusal
  allowed       whether the fence of the cell lets the client reach the token endpoint: `yes` or `no`, from the cell's own ctl/srt-settings.json
The fence refuses the client other addresses too (telemetry, a browser's download); those are not counted. A level 8 cell's first phase was set aside before its second ran.
In five phases `failed` is not 0 and `refusals` is: there the turn loop had ended the phase and its fence, and the client lived on without a network for 1,682 to 2,883 s.
So log_s is longer than the phase in those five.
A log with no time stamp before its first refusal, or with none at all, is an error (added after the run; no log of the 332 is one)."""
import csv, json, os, re, sys
from datetime import datetime

NEEDLE, FAILED = 'oauth2.googleapis.com/token": Forbidden', 'token refresh failed'
STAMP = re.compile(r'^[IWEF](\d{4}) (\d\d:\d\d:\d\d\.\d+)')


def read(log):
    begin = end = first = last = now = None; n = f = 0
    for line in open(log, encoding='utf-8', errors='replace'):
        m = STAMP.match(line)
        if m:
            now = datetime.strptime('2026' + m[1] + m[2], '%Y%m%d%H:%M:%S.%f'); begin = begin or now; end = now
        f += FAILED in line
        if NEEDLE in line:
            if now is None: sys.exit('a refusal before any time stamp: ' + log)
            n += 1; first = first or now; last = now
    if end is None: sys.exit('no time stamp in ' + log)
    s = lambda t: '%.0f' % (t - begin).total_seconds()
    return [s(end), str(n), s(first) if n else '-', s(last) if n else '-', str(f)]


if __name__ == '__main__':
    print('\t'.join(['cell', 'root', 'phase', 'done_reason', 'log_s', 'refusals', 'first_s', 'last_s', 'failed', 'stderr', 'allowed'])); seen = set()
    for r in csv.DictReader((l for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE):
        k = cell, root, phase = r['cell'], r['root'], r['phase']
        if k in seen: continue
        seen.add(k); d = os.path.expanduser('~/%s/%s' % (root, cell)); aside = os.path.expanduser('~/%s/_aside/%s/phase%s' % (root, cell, phase))
        if not os.path.exists('%s/ctl/agy-client-%s.log' % (d, phase)) and os.path.isdir(aside): d = aside
        why = json.load(open('%s/ctl/agy-turnloop-%s.json' % (d, phase)))['done_reason']
        err = sum(NEEDLE in x for x in open('%s/ctl/agy-stderr-%s.txt' % (d, phase), encoding='utf-8', errors='replace'))
        may = json.load(open(os.path.expanduser('~/%s/%s/ctl/srt-settings.json' % (root, cell))))['network']['allowedDomains']
        print('\t'.join([*k, why, *read('%s/ctl/agy-client-%s.log' % (d, phase)), str(err), 'yes' if 'oauth2.googleapis.com' in may else 'no']))

#!/usr/bin/env python3
"""rawaxis.py JOIN HOME (bench r308, row 229): the SECOND AXIS beside ctl_census.py -- raw bytes, not tool_calls.
For each join row (block id model arm how families), every transcript_full.jsonl under <HOME>/<fam>/<id>/ and <HOME>/<fam>/_aside/<id>/
is read as BYTES. It counts, per cell: transcripts; lines carrying 'ctl/' or '/ctl'; and the DISTINCT root-shaped names
(cells-*, EVIDENCE-*, PRESERVED-*) that are not one of the cell's own families. A foreign name anywhere (a tool RESULT, model text,
a system message) is printed with the record kind of its first line. It reads; it writes nothing. A row with 0 transcripts prints
UNMEASURED, never 0."""
import json, os, re, sys
TOK = re.compile(rb'(?<![A-Za-z0-9._-])((?:cells|EVIDENCE|PRESERVED)-[A-Za-z0-9._-]+)')
CTL = re.compile(rb'(?<![A-Za-z0-9_])ctl/|/ctl(?![A-Za-z0-9_])')
join, home = sys.argv[1], sys.argv[2]
tot_t = 0
for l in open(join):
    if l.startswith('#') or not l.strip():
        continue
    f = l.rstrip('\n').split('\t'); cid, fams = f[1], [x for x in f[5].split(',') if x and x != '-']
    trs = []
    for fam in fams:
        for base in (os.path.join(home, fam, cid), os.path.join(home, fam, '_aside', cid)):
            for dp, dn, fn in os.walk(base):
                trs += [os.path.join(dp, x) for x in fn if x == 'transcript_full.jsonl']
    if not trs:
        print('%s\tUNMEASURED\ttranscripts=0' % cid); continue
    tot_t += len(trs); ctl_lines = 0; foreign = {}
    for t in sorted(set(trs)):
        for raw in open(t, 'rb'):
            if CTL.search(raw):
                ctl_lines += 1
            for m in TOK.finditer(raw):
                name = m.group(1).decode('utf-8', 'replace')
                if name in fams:
                    continue
                if name not in foreign:
                    try:
                        kind = json.loads(raw).get('type', '?')
                    except Exception:
                        kind = 'unparsed'
                    foreign[name] = kind
    print('%s\ttranscripts=%d\tctl_byte_lines=%d\tforeign_names=%d\t%s' % (cid, len(set(trs)), ctl_lines, len(foreign),
          ' '.join('%s[%s]' % kv for kv in sorted(foreign.items())) or '-'))
print('#TOTAL transcripts=%d' % tot_t)

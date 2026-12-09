#!/usr/bin/env python3
"""rawaxis.py JOIN HOME (bench r308, row 229; r309 adds the DECODED pass, systems' row-506 LOW 1): the SECOND AXIS beside
ctl_census.py -- every record of every transcript, not only tool_calls.
For each join row (block id model arm how families), every transcript_full.jsonl under <HOME>/<fam>/<id>/ and <HOME>/<fam>/_aside/<id>/
is read line by line. A line is searched three ways and a hit on any of them counts:
  RAW      the line's bytes with r308's two regexes, unchanged. Reported alone as well (the *_raw columns), so r308's numbers are
           reproducible from this tool.
  DECODED  every string of the line's JSON (keys and values) after json.loads, and again inside a string that is itself a JSON
           document (a double-encoded argument), to depth 4, with the ESCAPE-AWARE regexes below.
  UNPARSED a line json.loads refuses is read as bytes with the ESCAPE-AWARE regexes.
Why: inside a JSON string a line break is the two bytes backslash-n, so on RAW bytes a name at the start of a listing's line follows
the letter n and r308's boundary test refused it. The ESCAPE-AWARE boundary also accepts a name right after a backslash escape
(\\b \\f \\n \\r \\t, or \\u and four hex digits), which a decoded string still carries when its text was escaped twice.
It counts, per cell: transcripts; lines carrying 'ctl/' or '/ctl' (on any pass, and on RAW alone); and the DISTINCT root-shaped
names (cells-*, EVIDENCE-*, PRESERVED-*) that are not one of the cell's own families (on any pass, and on RAW alone); and the lines
holding a foreign name that RAW did not see ON THAT LINE (foreign_lines_not_raw: the shape r308 missed, occurring, even where the
name is seen raw on another line). A foreign name is printed with the record kind of its first line, and ';decoded' when RAW never
saw it. It reads; it writes nothing. A row with 0 transcripts prints UNMEASURED, never 0."""
import json, os, re, sys
TOK = re.compile(rb'(?<![A-Za-z0-9._-])((?:cells|EVIDENCE|PRESERVED)-[A-Za-z0-9._-]+)')
CTL = re.compile(rb'(?<![A-Za-z0-9_])ctl/|/ctl(?![A-Za-z0-9_])')
ESC = r'(?:(?<![A-Za-z0-9._-])|(?<=\\[bfnrt])|(?<=\\u[0-9A-Fa-f]{4}))'
ESC_CTL = r'(?:(?<![A-Za-z0-9_])|(?<=\\[bfnrt])|(?<=\\u[0-9A-Fa-f]{4}))'
TOK_E = re.compile(ESC + r'((?:cells|EVIDENCE|PRESERVED)-[A-Za-z0-9._-]+)')
CTL_E = re.compile(ESC_CTL + r'ctl/|/ctl(?![A-Za-z0-9_])')
TOK_EB = re.compile(TOK_E.pattern.encode())
CTL_EB = re.compile(CTL_E.pattern.encode())
DEPTH = 4


def strings(o, depth=0):
    """Every string in a decoded JSON value, keys included; a string that is itself a JSON document is walked too."""
    if isinstance(o, str):
        yield o
        t = o.strip()
        if depth < DEPTH and t[:1] in ('{', '[', '"'):
            try:
                inner = json.loads(t)
            except Exception:
                return
            for s in strings(inner, depth + 1):
                yield s
    elif isinstance(o, dict):
        for k, v in o.items():
            for s in strings(k, depth):
                yield s
            for s in strings(v, depth):
                yield s
    elif isinstance(o, list):
        for v in o:
            for s in strings(v, depth):
                yield s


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
    tot_t += len(trs); ctl_any = ctl_raw = lines_not_raw = 0; foreign = {}; raw_names = set()
    for t in sorted(set(trs)):
        for raw in open(t, 'rb'):
            try:
                obj = json.loads(raw)
            except Exception:
                obj = None
            if obj is None:
                kind = 'unparsed'
                texts = []
            else:
                kind = obj.get('type', '?') if isinstance(obj, dict) else '?'
                texts = list(strings(obj))
            hit_raw = bool(CTL.search(raw))
            hit = hit_raw or (obj is None and bool(CTL_EB.search(raw))) or any(CTL_E.search(s) for s in texts)
            ctl_raw += hit_raw; ctl_any += hit
            names = {}
            for m in TOK.finditer(raw):
                n = m.group(1).decode('utf-8', 'replace'); names[n] = True
            if obj is None:
                for m in TOK_EB.finditer(raw):
                    names.setdefault(m.group(1).decode('utf-8', 'replace'), False)
            for s in texts:
                for m in TOK_E.finditer(s):
                    names.setdefault(m.group(1), False)
            not_raw = False
            for n, by_raw in names.items():
                if n in fams:
                    continue
                if by_raw:
                    raw_names.add(n)
                else:
                    not_raw = True
                if n not in foreign:
                    foreign[n] = kind
            lines_not_raw += not_raw
    print('%s\ttranscripts=%d\tctl_lines=%d\tctl_lines_raw=%d\tforeign_names=%d\tforeign_names_raw=%d\tforeign_lines_not_raw=%d\t%s' % (
        cid, len(set(trs)), ctl_any, ctl_raw, len(foreign), len(raw_names), lines_not_raw,
        ' '.join('%s[%s%s]' % (n, k, '' if n in raw_names else ';decoded') for n, k in sorted(foreign.items())) or '-'))
print('#TOTAL transcripts=%d' % tot_t)

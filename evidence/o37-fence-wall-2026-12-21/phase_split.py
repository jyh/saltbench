"""phase2.py (run box, read-only): for each cell id that stands in two roots: head sessions per root with first and last time, beside the root's own end-1 and end-2 stamps"""
import collections, glob, json, os, re
H = os.path.expanduser('~'); by = collections.defaultdict(list)
for l in open(H + '/bench-dry/cells.tsv'):
    c, r = l.split()[:2]; by[c].append(r)
two = {c: r for c, r in by.items() if len(r) > 1}; ok = bad = 0; shown = 0
for c, roots in sorted(two.items()):
    info = []
    for r in roots:
        slug = re.sub(r'[^A-Za-z0-9]', '-', f'{H}/{r}/{c}/repo'); ts = []
        for f in [f for d in glob.glob(f'{H}/.claude*/projects/{slug}') for f in glob.glob(d + '/*.jsonl')]:
            t = re.findall(r'"timestamp":"([^"]+)"', open(f, encoding='utf-8', errors='replace').read()); ts.append((min(t), max(t)) if t else None)
        e = [open(p).read().split()[0] if os.path.exists(p) else '-' for p in (f'{H}/{r}/{c}/ctl/end-1', f'{H}/{r}/{c}/ctl/end-2')]; info.append((r, sorted(x for x in ts if x), e))
    copy = [i for i in info if i[2][1] != '-']; orig = [i for i in info if i[2][1] == '-']
    good = len(copy) == 1 and len(orig) == 1 and copy[0][2][0] == orig[0][2][0] and all(a > copy[0][2][0] for a, _ in copy[0][1]) and all(b <= copy[0][2][1][:4] + '9' for _, b in orig[0][1])
    good = good and all(a < orig[0][2][0] for a, _ in orig[0][1]); ok += good; bad += not good
    if shown < 2 or not good:
        shown += 1; print(c, info)
print('ids in two roots', len(two), '· copy holds phase 2 sessions only and the original phase 1 only:', ok, '· not so:', bad)

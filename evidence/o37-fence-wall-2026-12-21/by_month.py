#!/usr/bin/env python3
"""by_month.py LOGIN_DIR...: seconds between a Bash call and its result in every finished Claude cell's head sessions, by month, wave and arm. Run box, read only.

LOGIN_DIR are the client's configuration directories that hold the cells' transcripts. Sub-agents' transcripts are apart and not read.
THE ARM IS THE CELL'S OWN `ctl/arm`, never its directory's name: until 2026-09-14 one root held both arms, and a name alone put 39 salt-diet cells
of record with the others (corrected 2026-12-22). A session whose cell directory is gone is counted and left out.
WAVE: `clb` is every root named cells-clb-*, one arm to a root; `early` is every other one.
QUICK = a command of ONE LINE that does no work of its own (one ls, cat, head, tail, echo, pwd, wc, sed -n or grep, no pipe and no list). The seconds
hold the command and the fence; for a quick one the fence is nearly all of it. Months are UTC."""
import collections, glob, json, os, re, statistics as st, sys
from datetime import datetime, timezone
from multiprocessing import Pool

HOME = os.path.expanduser("~")
QUICK = re.compile(r"\s*(?:cd [^;&|\n]+(?:&&|;) *)?(?:ls|cat|head|tail|echo|pwd|wc|sed -n|grep)\b[^;&|\n]*\s*\Z")
sec = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
slug = lambda path: re.sub(r"[^A-Za-z0-9]", "-", path)


def one(f):
    called, every, quick, times = {}, [], [], []
    for line in open(f, encoding="utf-8", errors="replace"):
        if '"timestamp"' not in line:
            continue
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if not r.get("timestamp"):
            continue
        t = sec(r["timestamp"])
        times.append(t)
        content = (r.get("message") or {}).get("content")
        for b in content if isinstance(content, list) else []:
            if not isinstance(b, dict):
                continue
            if b.get("type") == "tool_use" and b.get("name") == "Bash":
                called[b["id"]] = (t, (b.get("input") or {}).get("command") or "")
            elif b.get("type") == "tool_result" and b.get("tool_use_id") in called:
                t0, command = called.pop(b["tool_use_id"])
                every.append(t - t0)
                if QUICK.match(command):
                    quick.append(t - t0)
    return f, min(times, default=None), max(times, default=None), every, quick


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cell = {slug(d + "/repo"): d for d in glob.glob(HOME + "/cells*/*") if os.path.isdir(d)}
    files = [f for c in sys.argv[1:] for d in glob.glob(c + "/projects/*cells*") for f in glob.glob(d + "/*.jsonl")]
    with Pool(8) as p:
        rows = [r for r in p.imap_unordered(one, files, chunksize=8) if r[3]]
    group, gone, noarm = collections.defaultdict(lambda: [0, [], [], 0.0, 0.0]), 0, 0
    for f, lo, hi, every, quick in rows:
        d = cell.get(os.path.basename(os.path.dirname(f)))
        if d is None:
            gone += 1
            continue
        try:
            arm = open(d + "/ctl/arm").read().strip()
        except OSError:
            noarm += 1
            continue
        wave = "clb" if d.split("/")[-2].startswith("cells-clb-") else "early"
        g = group[(datetime.fromtimestamp(lo, timezone.utc).strftime("%Y-%m"), wave, arm)]
        g[0] += 1; g[1] += every; g[2] += quick; g[3] += sum(every); g[4] += hi - lo
    print("head sessions with a Bash call", len(rows), "of", len(files), "· left out: cell directory gone", gone, "· no ctl/arm", noarm)
    print("month wave arm sessions | calls median_s | quick calls median_s | Bash share of wall, pooled")
    for k in sorted(group):
        n, a, q, s, w = group[k]
        print(*k, n, "|", len(a), "%.2f" % st.median(a), "|", len(q), "%.2f" % st.median(q) if q else "-", "|", "%.1f%%" % (100 * s / w))

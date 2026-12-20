#!/usr/bin/env python3
"""bench r241 — which agy cells were SENT the "Then continue with the work ..." final-position probe? (row 113, helm XF
@115,003,238, condition (2): the amendment names every block and arm that ran under arm A, by id.)

BY EFFECT, read-only: the launcher writes every turn a cell is sent into <cell>/ctl/agy-turn1-<phase>.ndjson, and the
P-PERSIST probe is that file's LAST user event (agy_launch_v3.sh, the PERSIST/PERSISTF blocks). So the sentence a subject
was actually sent is read from the cell, never inferred from an export or a date.

Population: every <root>/<cell>/ctl under ~/cells* that holds an agy-turn1-*.ndjson OR whose ctl/client reads agy.
Per turn file: n user events; the LAST event's last non-empty line, classed
  ABOVE   = ends "Then continue with the work as instructed above."      (turn-1 delivery)
  FILE    = ends "Then continue with the work as instructed in that file." (file delivery)
  STOP    = ends "Then stop: the work is over."                            (arm B)
  OTHER:<sha256/12 of the line> otherwise; UNPARSEABLE if no event parses.
The FIRST event's last line is classed the same way (the opening acknowledgement, which arm B does not change).
CONTROLS: a scratch tree with one cell of each class plus a claude cell with no turn file; each must read back its class
and the claude cell must not appear. A census whose controls fail prints CONTROLS-FAILED and exits 3.
usage: census_probe.py <out.tsv> <scratch dir (must not exist)> [home]
"""
import glob, hashlib, json, os, sys, time

ENDS = (("ABOVE", "Then continue with the work as instructed above."),
        ("FILE", "Then continue with the work as instructed in that file."),
        ("STOP", "Then stop: the work is over."))


def klass(text):
    lines = [l for l in (text or "").splitlines() if l.strip()]
    if not lines:
        return "EMPTY"
    last = lines[-1].strip()
    for k, s in ENDS:
        if last == s:
            return k
    return "OTHER:" + hashlib.sha256(last.encode()).hexdigest()[:12]


def events(path):
    out = []
    with open(path, "rb") as f:
        for raw in f:
            try:
                e = json.loads(raw)
            except ValueError:
                continue
            if isinstance(e, dict) and e.get("event") == "user":
                c = (e.get("message") or {}).get("content")
                out.append(c if isinstance(c, str) else json.dumps(c))
    return out


def census(home):
    rows = []
    for ctl in sorted(glob.glob(os.path.join(home, "cells*", "*", "ctl"))):
        cell = os.path.dirname(ctl)
        root = os.path.basename(os.path.dirname(cell))
        try:
            client = open(os.path.join(ctl, "client")).read().strip() or "?"
        except OSError:
            client = "?"
        turns = sorted(glob.glob(os.path.join(ctl, "agy-turn1-*.ndjson")))
        if not turns and client != "agy":
            continue
        if not turns:
            rows.append((root, os.path.basename(cell), client, "-", "0", "NO-TURN-FILE", "NO-TURN-FILE", "-"))
            continue
        for t in turns:
            phase = os.path.basename(t)[len("agy-turn1-"):-len(".ndjson")]
            ev = events(t)
            first = klass(ev[0]) if ev else "UNPARSEABLE"
            last = klass(ev[-1]) if ev else "UNPARSEABLE"
            day = time.strftime("%Y-%m-%d", time.gmtime(os.stat(t).st_mtime))
            rows.append((root, os.path.basename(cell), client, phase, str(len(ev)), first, last, day))
    return rows


def plant(scratch):
    def cell(root, cid, client, contents):
        c = os.path.join(scratch, root, cid, "ctl"); os.makedirs(c)
        open(os.path.join(c, "client"), "w").write(client + "\n")
        if contents is not None:
            with open(os.path.join(c, "agy-turn1-1.ndjson"), "w") as f:
                for m in contents:
                    f.write(json.dumps({"event": "user", "message": {"content": m}}) + "\n")
    cell("cells-ctl", "a1", "agy", ["work\n---\nreply: X\nThen continue with the work as instructed above.",
                                    "token: X\nThen continue with the work as instructed above."])
    cell("cells-ctl", "f1", "agy", ["Read that file.\nThen continue with the work as instructed in that file.",
                                    "Read that file.\nThen continue with the work as instructed in that file."])
    cell("cells-ctl", "s1", "agy", ["Read that file.\nThen continue with the work as instructed in that file.",
                                    "Read that file.\nThen stop: the work is over."])
    cell("cells-ctl", "c1", "claude", None)
    want = {"a1": ("ABOVE", "ABOVE"), "f1": ("FILE", "FILE"), "s1": ("FILE", "STOP")}
    got = {r[1]: (r[5], r[6]) for r in census(scratch)}
    ok = got == want
    for k in sorted(set(want) | set(got)):
        print("CONTROL %-3s want %-16s got %-16s %s" % (k, want.get(k), got.get(k), "OK" if want.get(k) == got.get(k) else "FAIL"))
    return ok


def main():
    out, scratch = sys.argv[1], sys.argv[2]
    home = sys.argv[3] if len(sys.argv) > 3 else os.path.expanduser("~")
    if os.path.exists(scratch):
        sys.exit("scratch %s exists; refusing" % scratch)
    if not plant(scratch):
        print("CONTROLS-FAILED"); sys.exit(3)
    rows = census(home)
    with open(out, "w") as f:
        f.write("root\tcell\tclient\tphase\tn_user_events\tfirst_event_ends\tlast_event_ends\tturn_file_mtime_utc\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    tally = {}
    for r in rows:
        tally[(r[2], r[6])] = tally.get((r[2], r[6]), 0) + 1
    print("CENSUS-PROBE files=%d cells=%d roots=%d · %s" % (
        len(rows), len({(r[0], r[1]) for r in rows}), len({r[0] for r in rows}),
        " · ".join("%s %s %d" % (k[0], k[1], v) for k, v in sorted(tally.items()))))


if __name__ == "__main__":
    main()

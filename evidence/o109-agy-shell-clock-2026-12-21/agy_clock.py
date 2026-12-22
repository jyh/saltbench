#!/usr/bin/env python3
"""agy_clock.py OUT.tsv: the Gemini lane's seconds per shell command, from every finished cell's own transcripts. Run box, read only.

PAIRING. A planner step at step_index i that makes n calls has its results at step_index i+1 to i+n, in the order of the calls, whatever the
order in which they were written. So a call is paired by that index and never by its place in the file. CHECK: the result of a shell command says so
in its own first words; a pair whose words are another tool's is counted (`crossed`), and the run stops if there is one.
SECONDS are the result's own `Completed At` minus `Created At`. They are whole seconds, so means are the figure.
QUICK = a command of ONE LINE that does no work of its own (one ls, cat, head, tail, echo, pwd, wc, sed -n or grep, no pipe and no list).
CONTROL = read_file and view_file, calls with no shell. A call sent to the background, and a result with no two stamps, are counted apart.
Months are UTC."""
import collections, glob, json, os, re, statistics as st, sys
from datetime import datetime, timezone
from multiprocessing import Pool

HOME = os.path.expanduser("~")
QUICK = re.compile(r"\s*(?:cd [^;&|\n]+(?:&&|;) *)?(?:ls|cat|head|tail|echo|pwd|wc|sed -n|grep)\b[^;&|\n]*\s*\Z")
STAMPS = re.compile(r"Created At: (\S+)\nCompleted At: (\S+)")
SHELL_WORDS = re.compile(r"(?:The c|C)ommand (?:exited with code|failed to run)|Tool is running as a background task")
FILE_WORDS = re.compile(r"\A(?:Showing lines|Partial read|File Path:|File is empty)")
SHELL, FILES = ("run_command",), ("read_file", "view_file")
sec = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def one(cell):
    r = dict(shell=[], quick=[], several=0, files=[], bg=0, none=0, none_files=0, lost=0, crossed=0, wall=0.0, first=None, n=0)
    for f in glob.glob(cell + "/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript_full.jsonl"):
        recs = []
        for line in open(f, "rb"):
            try:
                recs.append(json.loads(line))
            except ValueError:
                pass
        r["n"] += 1
        at = {x.get("step_index"): x for x in recs}
        times = [sec(x["created_at"]) for x in recs if x.get("created_at")]
        for x in recs:
            for k, call in enumerate(x.get("tool_calls") or []):
                name = call.get("name")
                if name not in SHELL + FILES:
                    continue
                res = at.get(x["step_index"] + 1 + k)
                text = res.get("content") if res and res.get("type") != "PLANNER_RESPONSE" else None
                if not isinstance(text, str):
                    r["lost"] += 1
                    continue
                m = STAMPS.search(text)
                words = STAMPS.sub("", text).lstrip()
                r["crossed"] += bool(FILE_WORDS.match(words)) if name in SHELL else bool(SHELL_WORDS.match(words))
                if name in SHELL and "running as a background task" in words[:80]:
                    r["bg"] += 1
                elif not m:
                    r["none" if name in SHELL else "none_files"] += 1
                elif name in FILES:
                    r["files"].append(sec(m.group(2)) - sec(m.group(1)))
                else:
                    s = sec(m.group(2)) - sec(m.group(1))
                    command = (call.get("args") or {}).get("CommandLine") or ""
                    r["shell"].append(s)
                    if QUICK.match(command):
                        r["quick"].append(s)
        if times:
            r["first"] = min(times) if r["first"] is None else min(r["first"], min(times))
            head = next((x.get("source") for x in recs if x.get("type") == "USER_INPUT"), None)
            if head == "USER_EXPLICIT":
                r["wall"] += max(times) - min(times)
    return cell, r


def arm_of(cell):
    root = cell.split("/")[-2]
    try:
        a = open(cell + "/ctl/arm").read().strip()
    except OSError:
        a = "?"
    return "salt" if "salt" in a or "sd" in root.split("-") else "plain" if "plain" in a or "none" in a else a[:12] or "?"


def main(out):
    cells = [d for d in sorted(glob.glob(HOME + "/cells*/*")) if os.path.exists(d + "/ctl/client") and open(d + "/ctl/client").read().strip() == "agy"]
    with Pool(8) as p:
        rows = [x for x in p.map(one, cells, chunksize=4) if x[1]["n"]]
    crossed = sum(r["crossed"] for _, r in rows)
    if crossed:
        sys.exit("REFUSED: %d calls are paired with another tool's result" % crossed)
    mean = lambda x: "%.2f" % st.mean(x) if x else "-"
    group = collections.defaultdict(lambda: collections.defaultdict(list))
    with open(out, "w") as w:
        w.write("root\tcell\tmonth\tarm\tshell_calls\tshell_s\tquick_calls\tquick_mean_s\tfile_calls\tfile_mean_s\tbackground\tno_stamp\tno_stamp_files\tno_result\twall_s\n")
        for d, r in rows:
            root, cell = d.split("/")[-2:]
            month = datetime.fromtimestamp(r["first"], timezone.utc).strftime("%Y-%m") if r["first"] else "?"
            arm = arm_of(d)
            w.write("\t".join(map(str, (root, cell, month, arm, len(r["shell"]), round(sum(r["shell"])), len(r["quick"]), mean(r["quick"]), len(r["files"]),
                                        mean(r["files"]), r["bg"], r["none"], r["none_files"], r["lost"], round(r["wall"])))) + "\n")
            g = group[(month, arm)]
            for k in ("shell", "quick", "files"):
                g[k] += r[k]
            for k in ("bg", "none", "none_files", "lost", "wall"):
                g[k].append(r[k])
            g["cells"].append(1)
    print("cells of the lane", len(cells), "· with a transcript", len(rows), "· calls paired with another tool's result", crossed)
    print("month arm cells | shell calls, mean s, share of wall | quick calls, mean s | file calls, mean s (no shell) | background, no stamps (shell, files), no result")
    show = lambda key, g: print(*key, len(g["cells"]), "|", len(g["shell"]), mean(g["shell"]), "%.1f%%" % (100 * sum(g["shell"]) / max(1, sum(g["wall"]))), "|", len(g["quick"]),
                                mean(g["quick"]), "|", len(g["files"]), mean(g["files"]), "|", sum(g["bg"]), sum(g["none"]), sum(g["none_files"]), sum(g["lost"]))
    for k in sorted(group):
        show(k, group[k])
    for arm in sorted({k[1] for k in group}) + [None]:
        g = collections.defaultdict(list)
        for k, v in group.items():
            if arm in (None, k[1]):
                for n, x in v.items():
                    g[n] += x
        show(("all", arm or "both"), g)


def selftest():
    """Two results written out of order, one lost, one of several lines: each call must keep its own seconds."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = d + "/.agyhome/.gemini/antigravity-cli/brain/x/.system_generated/logs"
        os.makedirs(p)
        res = lambda i, a, b, t: {"step_index": i, "source": "MODEL", "type": "GENERIC", "created_at": "2026-10-01T00:00:%02dZ" % a,
                                  "content": "Created At: 2026-10-01T00:00:%02dZ\nCompleted At: 2026-10-01T00:00:%02dZ\n%s" % (a, b, t)}
        call = lambda n, c="": {"name": n, "args": {"CommandLine": c}}
        recs = [{"step_index": 0, "source": "USER_EXPLICIT", "type": "USER_INPUT", "created_at": "2026-10-01T00:00:00Z"},
                {"step_index": 1, "type": "PLANNER_RESPONSE", "tool_calls": [call("run_command", "cargo build"), call("read_file")]},
                res(3, 1, 2, "Showing lines 1 to 9"), res(2, 1, 31, "The command exited with code 0."),
                {"step_index": 4, "type": "PLANNER_RESPONSE", "tool_calls": [call("run_command", "ls"), call("run_command", "echo a\ncargo build"), call("run_command", "cat x")]},
                res(6, 32, 52, "Command exited with code 0."), res(7, 32, 33, "The command exited with code 0.")]
        open(p + "/transcript_full.jsonl", "w").write("\n".join(map(json.dumps, recs)))
        _, r = one(d)
        got = (r["shell"], r["quick"], r["files"], r["lost"], r["crossed"])
        want = ([30.0, 20.0, 1.0], [1.0], [1.0], 1, 0)
        recs[1]["tool_calls"].reverse()
        open(p + "/transcript_full.jsonl", "w").write("\n".join(map(json.dumps, recs)))
        crossed = one(d)[1]["crossed"]
        ok = got == want and crossed == 2
        print("selftest", "OK" if ok else "FAILED", got, "crossed when the calls are swapped:", crossed)
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["--selftest"] else main(sys.argv[1]) if len(sys.argv) == 2 else __doc__)

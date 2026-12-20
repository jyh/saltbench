#!/usr/bin/env python3
# agycensus.py (run box, read-only, no spend): the stdout census in the agy lane's own record shape (it runs another client).
# Every agy cell (ctl/client reads agy) under ~/cells*/, every brain transcript under its agy home. A run_command call (a PLANNER_RESPONSE's
# tool_calls) is paired with the result records that follow it, in order; a result is a run_command's when its content reads
# an exit line in one of the client's three forms (older, middle, newer). By era (the result's created_at, UTC):
#   CAT ERROR   `cat: stdout: Operation not permitted` in a run_command result (stdout or stderr)
#   python3 / declare / cat, the LAST command word, no stdout redirect, exit 0: how many with an EMPTY Stdout
# CONTROLS printed beside them: pairs that do not line up (a run_command popped for a non-command result, or the reverse), cat calls whose
# Stdout is NOT empty (the haystack carries output), and results naming "Operation not permitted" at all (the haystack carries refusals).
import collections, glob, json, os, re, sys
home = os.path.expanduser("~")
CAT = re.compile(r"cat: stdout: Operation not permitted")
RES = re.compile(r"The command exited with code (-?\d+)\.\s*\nStdout:\n(.*?)\nStderr:\n(.*)$", re.S)          # the older client's form
NEW = re.compile(r"Command exited with code (-?\d+)\.\s*\n\s*\n(?:Command output:\n(.*)|No output from the command\.)", re.S)   # the newer one
MID = re.compile(r"The command exited with code (-?\d+)\.\s*\nOutput:\n(.*)$", re.S)                                # the middle one (10-13)
TRUNC = "The tool's output was truncated"; EMPTYCAT = collections.Counter()
Q = re.compile(r"""'[^']*'|"(?:[^"\\]|\\.)*\"""", re.S)


def last(c):
    c = Q.sub("Q", c.strip()); h = re.search(r"<<-?\s*(\w+|Q)", c)
    ln = next((x for x in c.split("\n") if "<<" in x), "") if h else c.split("\n")[-1]
    s = [x.strip() for x in re.split(r"\|\||&&|[;|]", ln) if x.strip()]
    return s[-1] if s else ""


def word(s):
    w = [x for x in s.split() if not re.match(r"[A-Za-z_]\w*=", x)]
    w = os.path.basename(w[0].strip("\"'(){}")) if w else "?"
    return "python" if w.startswith("python") else w


def era(day):
    return "to 10-06" if day <= "2026-10-06" else ("from 10-17" if day >= "2026-10-17" else "10-07..10-16")


K = collections.defaultdict(collections.Counter); cells = collections.Counter()
for cell in sorted(glob.glob(os.path.join(home, "cells*", "*"))):
    try: client = open(os.path.join(cell, "ctl", "client")).read().strip()
    except OSError: continue
    if client != "agy": continue
    ts = sorted(glob.glob(os.path.join(cell, ".agyhome", ".gemini", "antigravity-cli", "brain", "*", ".system_generated", "logs", "transcript_full.jsonl")))
    cells["agy cells"] += 1; cells["with a brain transcript"] += bool(ts)
    for f in ts:
        q = collections.deque()
        for line in open(f, "rb"):
            try: r = json.loads(line)
            except Exception: continue
            if not isinstance(r, dict): continue
            if r.get("tool_calls"):
                for c in r["tool_calls"]: q.append((c.get("name"), (c.get("args") or {}).get("CommandLine", "")))
                continue
            if r.get("source") == "USER" or not q or not isinstance(r.get("content"), str): continue
            name, cmd = q.popleft(); t = r["content"]; e = era((r.get("created_at") or "")[:10]); m = RES.search(t) or MID.search(t) or NEW.search(t)
            K[e]["results"] += 1; K[e]["Operation not permitted, any"] += "Operation not permitted" in t; K[e]["CAT ERROR text in ANY result, paired or not"] += bool(CAT.search(t))
            if name != "run_command":
                K[e]["CONTROL a non-command result that reads as a command's"] += bool(m); continue
            if TRUNC in t: K[e]["run_command results truncated to a file (output not empty)"] += 1; continue
            if not m:
                K[e]["CONTROL a run_command result with no exit line (async or other)"] += 1
                if e == "from 10-17": K[e]["CONTROL ... of them, a background task's notice"] += "\nTool is running as a background task" in t
                continue
            rc = int(m.group(1)); out = (m.group(2) or "").strip(); err = (m.group(3) or "").strip() if m.re is RES else ""
            K[e]["form " + ("older" if m.re is RES else "middle" if m.re is MID else "newer")] += 1
            K[e]["run_command results"] += 1; K[e]["CAT ERROR"] += bool(CAT.search(out) or CAT.search(err))
            s = last(cmd)
            if re.search(r"(?<![0-9&])>", s): continue
            w = word(s)
            if w in ("python", "declare", "cat") and rc == 0:
                K[e][w + " last, exit 0"] += 1; K[e][w + " last, exit 0, EMPTY Stdout"] += not out
                if w == "cat" and not out and e == "from 10-17": EMPTYCAT[cmd.replace(home, "~")[:80]] += 1
print("agy cells %d, with a brain transcript %d" % (cells["agy cells"], cells["with a brain transcript"]))
for e in sorted(K, key=lambda x: (x != "to 10-06", x)):
    print("== %s" % e)
    for k in sorted(K[e]): print("   %7d  %s" % (K[e][k], k))
print("from 10-17, the cat calls with an EMPTY Stdout, by command: %s" % dict(EMPTYCAT))
print("NOTE: before 10-17 the pairing does not line up (the older client's records); the claims this census carries are about 2026-10-17 on.")

"""shell_seconds.py CELLS.tsv > shell-seconds.tsv: read-only, run where the finished cells are. For each `cell<TAB>root` line, over the head sessions'
transcripts of that cell (sub-agent transcripts are not read): how many Bash calls it made, the seconds between each call and its result, summed,
and the median seconds of the calls that do no work of their own (a command of ONE LINE:
one ls, cat, head, tail, echo, pwd, wc, sed -n or grep, no pipe and no list).
The seconds hold the command's own work and everything the client and the cell's fence add to it. Nothing of a command is printed."""
import glob
import json
import os
import re
import statistics
import sys
from datetime import datetime

HOME = os.path.expanduser("~")
QUICK = re.compile(r"\s*(?:cd [^;&|\n]+(?:&&|;) *)?(?:ls|cat|head|tail|echo|pwd|wc|sed -n|grep)\b[^;&|\n]*\s*\Z")


def seconds(transcript):
    called, every, quick = {}, [], []
    for line in open(transcript, encoding="utf-8", errors="replace"):
        if '"timestamp"' not in line:
            continue
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if not rec.get("timestamp"):
            continue
        t = datetime.fromisoformat(rec["timestamp"].replace("Z", "+00:00")).timestamp()
        content = (rec.get("message") or {}).get("content")
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use" and block.get("name") == "Bash":
                called[block["id"]] = (t, (block.get("input") or {}).get("command") or "")
            elif block.get("type") == "tool_result" and block.get("tool_use_id") in called:
                t0, command = called.pop(block["tool_use_id"])
                every.append(t - t0)
                if QUICK.match(command):
                    quick.append(t - t0)
    return every, quick


def main():
    seen = set()
    print("root\tcell\tsessions\tcalls\tshell_s\tquick_median")
    for line in open(sys.argv[1], encoding="utf-8"):
        cell, root = line.split()[:2]
        if (root, cell) in seen:
            continue
        seen.add((root, cell))
        slug = re.sub(r"[^A-Za-z0-9]", "-", f"{HOME}/{root}/{cell}/repo")
        files = [f for d in glob.glob(f"{HOME}/.claude*/projects/{slug}") for f in glob.glob(d + "/*.jsonl")]
        every, quick = [], []
        for f in files:
            e, q = seconds(f)
            every += e
            quick += q
        print(root, cell, len(files), len(every), round(sum(every), 1), round(statistics.median(quick), 2) if quick else "-", sep="\t")


if __name__ == "__main__":
    main()

"""READ-ONLY. episodes.py FOLDER: for each S2-Rust episode its settings hash, the model, its cap and class; for each of the client's tools how many calls,
how many came back as an error, and how many name the client's own folder; then each error, whatever the tool: when the call was made (UTC), what it asked, and
how the answer begins. A call is cut after 200 characters and an answer after 150, and the cut is shown. Where a command ran and only its exit code was not 0,
its output is not printed: it is the task's text or the checker's. One that says "not permitted", "denied" or "No such file" is."""
import collections, glob, json, os, sys
HOME = os.path.expanduser("~"); root = os.path.expanduser(sys.argv[1]); CLIENT = ".claude-bench-rust"
def told(t): return t if not t.startswith("Exit code") or any(w in t for w in ("not permitted", "denied", "No such file")) else t.split("\n")[0][:12] + " (its output: %d characters)" % len(t)
def cut(t, n): t = t.replace(HOME, "~").replace("\n", " "); return t if len(t) <= n else t[:n] + "[+%d]" % (len(t) - n)
rows = []
for e in glob.glob(root + "/ep-*"):
    m = json.load(open(e + "/manifest.json")) if os.path.exists(e + "/manifest.json") else {}
    use, n, err, own, words, first = {}, collections.Counter(), collections.Counter(), collections.Counter(), [], None
    for l in open(e + "/session.jsonl", errors="replace") if os.path.exists(e + "/session.jsonl") else []:
        try: r = json.loads(l)
        except ValueError: continue
        first = first or r.get("timestamp")
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use":
                i = b.get("input") or {}; use[b["id"]] = (b["name"], i, r.get("timestamp") or ""); n[b["name"]] += 1; own[b["name"]] += CLIENT in json.dumps(i)
            elif b.get("type") == "tool_result" and b.get("is_error"):
                name, i, at = use.get(b.get("tool_use_id"), ("?", {}, "")); err[name] += 1
                t = b["content"] if isinstance(b["content"], str) else " ".join(x.get("text", "") for x in b["content"] or [])
                words.append((at[11:19], name, cut(str(i.get("file_path") or i.get("path") or i.get("command") or ""), 200), cut(told(t), 150)))
    rows.append((first or "", os.path.basename(e), (m.get("settings_sha256") or "")[:8], m.get("model_requested"), m.get("max_turns"), m.get("check_class"), dict(n), dict(err), dict(+own), words))
for r in sorted(rows, key=lambda r: r[:2]):
    print(r[0][5:16], *r[1:6], "calls", r[6], "errors", r[7], "own folder", r[8])
    for w in r[9]: print("      ", w)

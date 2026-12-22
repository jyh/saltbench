"""READ-ONLY. For each S2-Rust episode: its settings hash, the model, and for each of the client's tools how many calls, how many came back as an error, and the words of each error of a file tool and of each refusal, whatever the tool."""
import collections, glob, json, os, sys
HOME = os.path.expanduser("~"); root = os.path.expanduser(sys.argv[1]); FILE = {"Read", "Edit", "Write", "MultiEdit", "NotebookEdit", "Grep", "Glob", "LS", "NotebookRead"}
rows = []
for e in glob.glob(root + "/ep-*"):
    m = json.load(open(e + "/manifest.json")) if os.path.exists(e + "/manifest.json") else {}
    use, err, words = {}, collections.Counter(), []
    n = collections.Counter(); first = None
    for f in [e + "/session.jsonl"]:
        if not os.path.exists(f): continue
        for l in open(f, errors="replace"):
            try: r = json.loads(l)
            except ValueError: continue
            first = first or r.get("timestamp")
            c = (r.get("message") or {}).get("content")
            for b in c if isinstance(c, list) else []:
                if b.get("type") == "tool_use": use[b["id"]] = (b["name"], b.get("input") or {}); n[b["name"]] += 1
                elif b.get("type") == "tool_result" and b.get("is_error"):
                    name, i = use.get(b.get("tool_use_id"), ("?", {})); err[name] += 1
                    t = b["content"] if isinstance(b["content"], str) else " ".join(x.get("text", "") for x in b["content"] or [])
                    if name in FILE or any(w in t.lower() for w in ("denied", "permission", "blocked by")): words.append((name, str(i.get("file_path") or i.get("path") or i.get("command") or "").replace(HOME, "~")[-90:], t.replace(HOME, "~")[:150].replace("\n", " ")))
    rows.append((first or "", os.path.basename(e), (m.get("settings_sha256") or "")[:8], m.get("model_requested"), m.get("max_turns"), m.get("check_class"), dict(n), dict(err), words))
for r in sorted(rows):
    print(r[0][5:16], *r[1:6], "calls", r[6], "errors", r[7])
    for w in r[8]: print("      ", w)

#!/usr/bin/env python3
# decljoin.py CENSUS.tsv CONFIGDIR... (run box, read-only, no spend, counts only). METER = the harness directory of the release export that
#   holds cell_meter.py and rates.tsv; each is printed by its sha256/16, never by its path. PRICECHECK=1 also prints, for up to four single-session
#   cell projects, this script's COST and T beside the config dir's NUMBER in the sorted list, for pricecheck.sh to compare with cell_meter.py's own.
#
# For every REAL `bin/declare landing|done` call in the Claude-lane cell transcripts the census lists (a command word whose path ends in
# bin/declare, at the start of a shell command, or as python3's script; a mention in a grep, an echo or a heredoc is NOT a call), it reads:
#   SHOWN   what the subject was shown: the receipt kind printed in the tool result (landed | done | REFUSED | other text | NOTHING).
#   RECORD  what the cell's own record says the call did: LANDED if a landed-N tag's commit time lies inside the call's window
#           [tool_use ts - 3 s, tool_result ts + 3 s]; REFUSED if a .seat/declare.log REFUSED line does (local time, converted here);
#           DONE for a `done` call whose end file reads `down - FINAL`; else UNMATCHED.
#   END     the end marker of the session's phase: the earliest ctl/end-<p> whose time is at or after the session's first record.
# Then per session: what came after the first call whose RECORD is LANDED, and how sessions with a REFUSED call ended.
# THE CONTROL is the era before 10-17, where SHOWN is visible: SHOWN and RECORD must agree there, or the join is wrong.
# ONLY the config dirs named on the command line are read (names under the home directory); none named is a refusal. Inside them only
# cell project directories are opened; inside a cell, ctl/end-*, ctl/watch.log, repo/.seat/declare.log, repo/.seat/<id> and the landed-* tags.
import calendar, collections, csv, glob, json, os, re, shlex, subprocess, sys, time

home = os.path.expanduser("~")
D = re.compile(r"operation not permitted: (?:/private)?/tmp/claude-\d+/cwd-")
RCPT = re.compile(r"^declare: (landed-\d+ at [0-9a-f]{12} — end your turn|done — end your turn|REFUSED — )", re.M)   # declare's own lines, at line start
SEPS = {";", "&&", "||", "|", "&", "(", ")", "{", "}", ";;", "|&", "\n"}
SKIP = {"command", "exec", "time", "nohup", "then", "do", "else", "!"}
WRAP = {"timeout": ({"-k", "-s", "--kill-after", "--signal"}, 1), "gtimeout": ({"-k", "-s", "--kill-after", "--signal"}, 1),
        "nice": ({"-n"}, 0), "env": ({"-u", "-C", "-S"}, 0)}         # name: (options that take a value, positional arguments before the command)
PY = re.compile(r"(?:^|/)python3?(?:\.\d+)?$")
FALLBACK = re.compile(r"(?:^|[;&|(]\s*)(?:[A-Za-z_][A-Za-z0-9_]*=\S*\s+)*(?:\S*python3?\s+)?\S*bin/declare\s+(landing|done)\b")


OUTS = []   # per call found by the last calls_in: "direct" | "piped" (a fallback parse records none)
HEREDOC = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")


def strip_heredocs(cmd):
    """drop every heredoc BODY (its lines up to the delimiter line), which is data to a command, never a command."""
    lines, out, i = cmd.split("\n"), [], 0
    while i < len(lines):
        out.append(lines[i]); ds = [(m.group(1), m.group(3)) for m in HEREDOC.finditer(lines[i])]; i += 1
        for dash, word in ds:
            while i < len(lines) and (lines[i].lstrip("\t") if dash else lines[i]) != word: i += 1
            i += 1
    return "\n".join(out)


def calls_in(cmd):
    """the declare kinds (landing|done) this Bash command CALLS, and whether it needed the line-wise regex fallback."""
    out, fb = [], 0; del OUTS[:]
    cmd = strip_heredocs(cmd)
    try:
        lx = shlex.shlex(cmd, posix=True, punctuation_chars="();<>|&\n"); lx.whitespace = " \t\r"; lx.whitespace_split = True; toks = list(lx)
    except ValueError:
        return [m.group(1) for line in cmd.split("\n") for m in FALLBACK.finditer(line)], 1
    for _ in (0,):
        start = True; i = 0
        while i < len(toks):
            t = toks[i]
            if t in SEPS: start = True; i += 1; continue
            if start:
                if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", t) or t in SKIP: i += 1; continue
                if t in WRAP:                       # a wrapper: skip its options (and an option's value), then its own positional arguments
                    j = i + 1
                    while j < len(toks) and toks[j].startswith("-"):
                        j += 1 + (toks[j] in WRAP[t][0] and j + 1 < len(toks))
                    i = j + WRAP[t][1]; continue
                if PY.search(t) and i + 1 < len(toks): i += 1; t = toks[i]
                if t.endswith("bin/declare") and i + 1 < len(toks) and toks[i + 1] in ("landing", "done"):
                    out.append(toks[i + 1]); j = i + 2; o = "direct"          # where its STDOUT goes: the client's file, or a pipe/redirect
                    while j < len(toks) and toks[j] not in SEPS:
                        if toks[j] in (">", ">>", ">|") and toks[j - 1] != "2" or toks[j] in ("&>", "&>>"): o = "piped"
                        j += 1
                    if j < len(toks) and toks[j] in ("|", "|&"): o = "piped"
                    OUTS.append(o)
                start = False
            i += 1
    return out, fb


def iso(ts):
    try: return calendar.timegm(time.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S"))
    except (TypeError, ValueError): return None


def local(ts):  # declare.log writes time.strftime("%Y-%m-%dT%H:%M:%S") in the cell's LOCAL time; this box's zone converts it
    try: return time.mktime(time.strptime(ts, "%Y-%m-%dT%H:%M:%S"))
    except ValueError: return None


CELLS = {}


def cell_record(cell):
    if cell in CELLS: return CELLS[cell]
    rec = {"ok": False, "land": [], "ref": [], "ends": [], "endfile": ""}
    repo = os.path.join(cell, "repo")
    if os.path.isdir(os.path.join(repo, ".git")):
        rec["ok"] = True
        r = subprocess.run(["/usr/bin/git", "-C", repo, "for-each-ref", "--format=%(refname:short) %(committerdate:unix)", "refs/tags/landed-*"],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        rec["land"] = [(a, int(b)) for a, b in (l.split() for l in r.stdout.split("\n") if l.strip())]
        try:
            for l in open(os.path.join(repo, ".seat", "declare.log"), errors="replace"):
                p = l.split(" ", 2)
                if len(p) > 1 and p[1] == "REFUSED" and local(p[0]) is not None: rec["ref"].append(local(p[0]))
        except OSError: pass
        try: rec["endfile"] = open(os.path.join(repo, ".seat", os.path.basename(cell)), errors="replace").readline().strip()
        except OSError: pass
    for f in glob.glob(os.path.join(cell, "ctl", "end-*")):
        if not re.search(r"/end-\d+$", f): continue
        try: p = open(f, errors="replace").readline().split()
        except OSError: continue
        if len(p) >= 2 and iso(p[0]) is not None: rec["ends"].append((iso(p[0]), p[1], os.path.basename(f)))
    CELLS[cell] = rec
    return rec


def era(day):
    return "to 10-06" if day <= "2026-10-06" else ("from 10-17" if day >= "2026-10-17" else "10-07..10-16")


KEYS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
_M = os.environ.get("METER", "")
if not os.path.isfile(os.path.join(_M, "cell_meter.py")): sys.exit("decljoin: REFUSE - METER must name the harness directory holding cell_meter.py and its rates.tsv")
sys.path.insert(0, _M); import cell_meter
RATES, RATES_SRC, _err = cell_meter.load_rates(os.path.join(_M, "rates.tsv"))
if _err: sys.exit("decljoin: REFUSE - " + _err)
PRICE = cell_meter.price
import hashlib
_H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
POP = {(r["project"], r["transcript"]) for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")}
dirs = sorted(sys.argv[2:])
if not dirs or any("/" in x or not os.path.isdir(os.path.join(home, x)) for x in dirs):
    sys.exit("decljoin: REFUSE - name the config dirs to read, each a directory under the home directory")

conf = collections.Counter(); seen = 0; fbk = 0; missed = collections.Counter(); nocell = 0; sess = []; MISSED = []; OUTW = collections.Counter(); PCHK = []; ALLCELLS = set(); MATCHED = set()
for c in dirs:
    for d in sorted(glob.glob(os.path.join(home, c, "projects", "*cells*"))):
        proj = re.sub(r"^-Users-[a-z]+-", "", os.path.basename(d))
        for f in sorted(glob.glob(d + "/*.jsonl") + glob.glob(d + "/*/subagents/*.jsonl")):
            if (proj, os.path.basename(f)) not in POP: continue
            seen += 1; uses = {}; msgU = {}; cwd = None; first_ts = None; ev = []   # ev: ("call", kind, t0, t1, shown) | ("tool",)
            for line in open(f, "rb"):
                try: r = json.loads(line)
                except Exception: continue
                if not isinstance(r, dict): continue
                cwd = cwd or r.get("cwd"); ts = r.get("timestamp") or ""
                if first_ts is None and iso(ts) is not None: first_ts = ts
                m = r.get("message"); c2 = m.get("content") if isinstance(m, dict) else None
                u = m.get("usage") if isinstance(m, dict) and r.get("type") == "assistant" else None
                if r.get("isApiErrorMessage") or (isinstance(m, dict) and m.get("model") == "<synthetic>"): u = None   # cell_meter's own exclusion
                if isinstance(u, dict) and m.get("id"):   # one record per message id, FOLDED as cell_meter folds it: the MAX of each usage key over its copies
                    if m["id"] not in msgU: ev.append(["msg", m["id"]]); msgU[m["id"]] = [m.get("model"), {}, {}]
                    f0 = msgU[m["id"]]
                    for x in KEYS: f0[1][x] = max(int(u.get(x) or 0), f0[1].get(x, 0))
                    cc = u.get("cache_creation") if isinstance(u.get("cache_creation"), dict) else {}
                    for x in ("ephemeral_5m_input_tokens", "ephemeral_1h_input_tokens"):
                        if x in cc: f0[2][x] = max(int(cc.get(x) or 0), f0[2].get(x, 0))
                for b in c2 if isinstance(c2, list) else []:
                    if not isinstance(b, dict): continue
                    if b.get("type") == "tool_use":
                        cmd = (b.get("input") or {}).get("command", "") if b.get("name") == "Bash" else ""
                        k, fb = calls_in(cmd) if "declare" in cmd else ([], 0); fbk += fb
                        uses[b.get("id")] = (k, ts, cmd, (OUTS[-1] if OUTS and k else "?")); ev.append(["tool", None, iso(ts), None, None])
                    elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                        k, t0, cmd, outw = uses[b["tool_use_id"]]
                        t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                        shown = RCPT.findall(t); shown = shown[-1] if shown else ("other text" if "declare:" in t else "NOTHING")
                        shown = {"l": "landed", "d": "done", "R": "REFUSED"}.get(shown[:1], shown)
                        if not k:
                            if shown != "NOTHING" and shown != "other text":   # a receipt from a call the parser did not see
                                missed[era(ts[:10])] += 1
                            continue
                        ev.append(["call", k[-1], iso(t0), iso(ts), shown, ts[:10]]); OUTW[(era(ts[:10]), shown, outw)] += 1
            calls = [e for e in ev if e[0] == "call"]
            if cwd and os.path.basename(cwd) == "repo": ALLCELLS.add(os.path.dirname(cwd))
            if not calls: continue
            if not cwd or os.path.basename(cwd) != "repo": nocell += 1; continue
            cell = os.path.dirname(cwd); rec = cell_record(cell)
            if not rec["ok"]: nocell += 1; continue
            for e in calls:
                kind, t0, t1 = e[1], e[2], e[3]
                if t0 is None or t1 is None: e.append("UNMATCHED"); continue
                lo, hi = t0 - 3, t1 + 3
                if kind == "done": e.append("DONE" if rec["endfile"].startswith("down") else "UNMATCHED")
                elif any(lo <= x <= hi for _, x in rec["land"]): e.append("LANDED"); MATCHED.update(("landed", x) for _, x in rec["land"] if lo <= x <= hi)
                elif any(lo <= x <= hi for x in rec["ref"]): e.append("REFUSED"); MATCHED.update(("refused", x) for x in rec["ref"] if lo <= x <= hi)
                else: e.append("UNMATCHED")
                conf[(era(e[5]), e[1], e[4], e[6])] += 1
            fts = iso(first_ts)
            ends = sorted(x for x in rec["ends"] if fts is not None and x[0] >= fts - 5)
            endk = ends[0][1] if ends else "NO-END-MARKER"
            msgT = {}
            for i0, (mdl, cu, tt) in msgU.items():
                uu = dict(cu); uu["cache_creation"] = tt if tt else None
                if not tt: del uu["cache_creation"]
                cost, _, _ = PRICE(mdl, uu, RATES); msgT[i0] = (sum(cu.values()), cost)
            sess.append((era(calls[0][5]), os.path.basename(f), cell, ev, endk, msgT))
            if os.environ.get("PRICECHECK") and len(glob.glob(d + "/*.jsonl")) == 1 and "/subagents/" not in f and len(PCHK) < 4 and None not in [x[1] for x in msgT.values()]:
                PCHK.append((dirs.index(c), proj, sum(x[1] for x in msgT.values()), sum(x[0] for x in msgT.values())))

print("transcripts read %d · real declare calls %d · lines parsed by the regex fallback %d · sessions with a call but no readable cell %d" % (
    seen, sum(conf.values()), fbk, nocell))
print("CONTROL, receipts printed by a call the parser did NOT see, by era: %s" % dict(missed))
# THE SILENT ERA'S CONTROL: a call the parser misses there prints nothing, so look from the RECORD's side. Every landed-N tag and every declare.log
#   REFUSED line in the repo of any cell the census reaches must lie inside some real call's window (a copy carries its source's records: matched anywhere counts).
UR = collections.Counter(); URL = collections.Counter()
for cell in sorted(ALLCELLS):
    rec = cell_record(cell)
    for kind, xs in (("landed", [x for _, x in rec["land"]]), ("refused", rec["ref"])):
        for x in xs:
            e2 = era(time.strftime("%Y-%m-%d", time.gmtime(x))); UR[(e2, kind, ("matched" if (kind, x) in MATCHED else "NO CALL FOUND"))] += 1
            if (kind, x) not in MATCHED and e2 == "from 10-17": URL[(os.path.basename(os.path.dirname(cell)), kind)] += 1
print("CONTROL, records by era · kind · whether a real call's window holds them: %s" % {"%s %s %s" % k: UR[k] for k in sorted(UR)})
print("  from 10-17, records with NO call found, by root: %s" % {"%s %s" % k: URL[k] for k in sorted(URL)})
print("\nTHE JOIN: era · call · SHOWN to the subject · RECORD (the cell's own) · calls")
for k in sorted(conf): print("  %-11s %-8s SHOWN %-10s RECORD %-9s %4d" % (k + (conf[k],)))

print("\n(b) AFTER THE FIRST call whose RECORD is LANDED: sessions · any tool after it · a real declare after it · a second landed-N tag in the window after it")
B = collections.defaultdict(lambda: [0, 0, 0, 0, []])
for er, tr, cell, ev, endk, msgT in sess:
    idx = next((i for i, e in enumerate(ev) if e[0] == "call" and e[6] == "LANDED"), None)
    if idx is None: continue
    e = ev[idx]; key = (er, "shown " + e[4]); b = B[key]
    after = ev[idx + 1:]; b[0] += 1; b[1] += any(x[0] == "tool" for x in after)
    later = [x for x in after if x[0] == "call" and x[1] == "landing"]; b[2] += bool(later)
    b[3] += any(x[6] == "LANDED" for x in later); b[4].append(endk)
for k in sorted(B):
    b = B[k]; print("  %-11s %-14s sessions %3d · tool after %3d · declare after %3d · landed again %3d · END kinds %s" % (
        k[0], k[1], b[0], b[1], b[2], b[3], dict(collections.Counter(b[4]))))

def arm(cell):
    r = os.path.basename(os.path.dirname(cell))
    return "saltdiet" if "-saltdiet" in r else ("plain" if "-plain" in r else ("placebo" if "-placebo" in r else "other"))

print("\n(b') THE WORK AFTER THAT LANDING, by era, SHOWN and arm: sessions · tools after (median, max, sum) · T after it / T of the session (T = input + cache writes + cache reads + output, each message id once, its largest copy)")
W = collections.defaultdict(list); AGAIN = []; BLK = collections.defaultdict(lambda: collections.defaultdict(list))

def block(cell):
    r = os.path.basename(os.path.dirname(cell)); m = re.match(r"^cells-clb-([a-z0-9]+)-", r)
    return m.group(1).upper() if m else r
for er, tr, cell, ev, endk, msgT in sess:
    idx = next((i for i, e in enumerate(ev) if e[0] == "call" and e[6] == "LANDED"), None)
    if idx is None: continue
    after = ev[idx + 1:]; aft = [msgT[x[1]] for x in after if x[0] == "msg"]
    ta = sum(x[0] for x in aft); tt = sum(x[0] for x in msgT.values())
    ca = [x[1] for x in aft]; ct = [x[1] for x in msgT.values()]
    cav = None if None in ca else sum(ca); ctv = None if None in ct else sum(ct)
    W[(er, ev[idx][4], arm(cell))].append((sum(x[0] == "tool" for x in after), ta, tt, cav, ctv))
    BLK[(er, block(cell), arm(cell))][ev[idx][4]].append(cav)
    if any(x[0] == "call" and x[6] == "LANDED" for x in after): AGAIN.append("%s/%s %s %s" % (os.path.basename(os.path.dirname(cell)), os.path.basename(cell), tr[:8], endk))
for k in sorted(W):
    v = W[k]; n = sorted(x[0] for x in v); ta = sum(x[1] for x in v); tt = sum(x[2] for x in v)
    cv = [x for x in v if x[3] is not None and x[4] is not None]; ca = sum(x[3] for x in cv); ct = sum(x[4] for x in cv)
    print("  %-11s shown %-8s %-8s sessions %3d · tools after median %d max %d sum %d · T after %d of %d (%.2f %%) · COST after %.2f of %.2f USD (%.2f %%; %d sessions priced), per session %.3f" % (
        k + (len(v), n[len(n) // 2], n[-1], sum(n), ta, tt, 100.0 * ta / tt if tt else 0, ca, ct, 100.0 * ca / ct if ct else 0, len(cv), ca / len(cv) if cv else 0)))
print("  priced by cell_meter.py price(), cell_meter.py sha256/16 %s, rates.tsv sha256/16 %s, %s" % (_H(os.path.join(_M, "cell_meter.py")), _H(os.path.join(_M, "rates.tsv")), RATES_SRC))
ex = collections.defaultdict(lambda: [0, 0.0, 0]); exT = collections.Counter()
for k in sorted(x for x in BLK if x[0] == "from 10-17"):
    sil = BLK[k].get("NOTHING", []); sho = BLK[k].get("landed", [])
    if sil and sho and None not in sil + sho:
        ex[k[2]][0] += len(sil); ex[k[2]][1] += sum(sil) - len(sil) * sum(sho) / len(sho)
    elif sil: ex[k[2]][2] += len(sil)
for er, tr, cell, ev, endk, msgT in sess:
    idx = next((i for i, e in enumerate(ev) if e[0] == "call" and e[6] == "LANDED"), None)
    if er == "from 10-17" and idx is not None and ev[idx][4] == "NOTHING" and None not in [x[1] for x in msgT.values()]: exT[arm(cell)] += sum(x[1] for x in msgT.values())
print("\n(b''') THE EXCESS, from 10-17, by arm: silent sessions in a block that also has shown ones · COST after landing minus that many times the block's SHOWN mean · the silent sessions' whole COST · silent sessions in a block with no shown one (not priced)")
for a2 in sorted(ex): print("  %-8s silent %2d · excess %.2f USD · their sessions' COST %.2f USD · unpaired %d" % (a2, ex[a2][0], ex[a2][1], exT[a2], ex[a2][2]))
print("\n(b'') BY BLOCK AND ARM, from 10-17: sessions whose first landing was SILENT / SHOWN · their COST after it, USD (None = a record the rates do not price)")
for k in sorted(x for x in BLK if x[0] == "from 10-17"):
    sil = BLK[k].get("NOTHING", []); sho = BLK[k].get("landed", [])
    fm = lambda xs: "%.2f" % sum(xs) if xs and None not in xs else ("-" if not xs else "VOID")
    print("  %-5s %-8s silent %2d (COST after %s) · shown %2d (COST after %s)" % (k[1], k[2], len(sil), fm(sil), len(sho), fm(sho)))
print("  LANDED AGAIN after that landing: %s" % AGAIN)
print("\nUNMATCHED calls (no landed-N tag and no refusal inside the window): %s" % [
    "%s/%s %s %s %s shown %s END %s" % (os.path.basename(os.path.dirname(cell)), os.path.basename(cell), tr[:8], e[5], e[1], e[4], endk)
    for er, tr, cell, ev, endk, msgT in sess for e in ev if e[0] == "call" and e[6] == "UNMATCHED"])

print("\n(c) SESSIONS WITH A landing CALL whose RECORD is REFUSED: how the session's phase ended, by whether the refusal was SHOWN")
C = collections.defaultdict(collections.Counter); CX = collections.defaultdict(list)
for er, tr, cell, ev, endk, msgT in sess:
    ref = [e for e in ev if e[0] == "call" and e[1] == "landing" and e[6] == "REFUSED"]
    if not ref: continue
    shown = "refusal SHOWN" if all(e[4] == "REFUSED" for e in ref) else ("refusal SILENT" if all(e[4] == "NOTHING" for e in ref) else "mixed")
    landed_later = any(e[0] == "call" and e[6] == "LANDED" for e in ev)
    C[(er, shown)][(endk, "a later call LANDED" if landed_later else "no call LANDED")] += 1
    if endk not in ("LANDED", "DONE"): CX[(er, shown)].append("%s %s %s" % (os.path.basename(cell), tr[:8], endk))
for k in sorted(C):
    print("  %-11s %-15s sessions %3d · %s" % (k[0], k[1], sum(C[k].values()), dict(C[k])))
for k in sorted(CX): print("  NOT LANDED OR DONE, %s %s: %s" % (k[0], k[1], CX[k]))

if os.environ.get("PRICECHECK"):
    for x in PCHK: print("PRICECHECK configdir#%d %s COST %.6f T %d" % x)

print("\nMECHANISM: era · SHOWN · where the LAST call's stdout went (direct = the client's own file) · calls")
for k in sorted(OUTW): print("  %-11s SHOWN %-10s %-7s %4d" % (k + (OUTW[k],)))

print("\nEND KIND of every session with a real call, by era: %s" % {e: dict(collections.Counter(x[4] for x in sess if x[0] == e)) for e in sorted({x[0] for x in sess})})

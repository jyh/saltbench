"""mutants.py HARNESS CLIENT [K/N]: defects planted in the two regimes' settings, part K of N of them, each run through selftest_agent_fence.py on a copy"""
import concurrent.futures as cf, os, re, shutil, subprocess, sys, tempfile
H, C = map(os.path.realpath, sys.argv[1:3]); K, N = map(int, (sys.argv[3] if len(sys.argv) > 3 else "0/1").split("/")); J, P = "settings.s2.json", "s2rust/render_settings_verus.py"
D = "evidence/o37-claude-exitcode-2026-12-15"
M = [("s2lean: no pattern in the sandbox", J, '        "~/.claude*",\n', ''), ("s2lean: .config not in the sandbox", J, '        "~/.config",\n', ''),
     ("s2lean: no read rule for the pattern", J, '      "Read(~/.claude*)",\n', ''), ("s2lean: no read rule for .ssh", J, '      "Read(~/.ssh/**)",\n', ''),
     ("s2lean: no edit rule for the pattern", J, '      "Edit(~/.claude*)",\n', ''), ("s2lean: no edit rule for .aws", J, '      "Edit(~/.aws/**)",\n', ''),
     ("s2lean: neither rule for .aws", J, '      "Read(~/.aws/**)",\n      "Edit(~/.aws/**)",\n', ''), ("s2lean: the pattern takes `claude` too", J, '"Read(~/.claude*)"', '"Read(~/*claude*)"'),
     ("s2lean: no pattern for the runs' folders in the sandbox", J, '        "~/bench*",\n', ''), ("s2lean: neither rule for the runs' folders", J, '      "Read(~/bench*)",\n      "Edit(~/bench*)",\n', ''),
     ("s2lean: the pattern for the runs' folders takes `workbench` too", J, '"Read(~/bench*)"', '"Read(~/*bench*)"'), ("s2rust: no pattern for the runs' folders", P, "C.DENY_PREFIX + ROOTS", "C.DENY_PREFIX"),
     ("s2rust: no pattern in the sandbox", P, 'sorted(deny) + begin', 'sorted(deny)'), ("s2rust: no rules for the pattern", P, '    rules += [', '    rules + ['),
     ("s2rust: the pattern without its star", P, 'n) + "*" for', 'n) for'), ("s2rust: the rules for the pattern hold for one tool", P, 'for b in begin for tool in DENY_TOOLS]', 'for b in begin for tool in ("Edit",)]')]


def one(m):
    t = tempfile.mkdtemp(prefix="m351."); h = t + "/harness"
    try:
        os.makedirs(h); os.makedirs(t + "/evidence"); shutil.copytree(H + "/s2rust", h + "/s2rust"); shutil.copy(H + "/" + J, h); shutil.copy(H + "/selftest_agent_fence.py", h)
        shutil.copytree(H + "/../" + D, t + "/" + D); f = h + "/" + m[1]; s = open(f, encoding="utf-8").read()
        assert s.count(m[2]) == 1, (m[0], s.count(m[2])); open(f, "w", encoding="utf-8").write(s.replace(m[2], m[3])); r = subprocess.run([sys.executable, h + "/selftest_agent_fence.py", C], capture_output=True, text=True)
        bad = [re.sub(r"\s+", " ", l[5:]) for l in r.stdout.splitlines() if l.startswith(("FAIL", "NONE"))]; return "KILLED  " if r.returncode == 1 else "SURVIVES" if r.returncode == 0 else "NO ANSWER", m[0], bad[:2] or r.stderr[-200:]
    finally: shutil.rmtree(t)


M = M[K::N]
with cf.ThreadPoolExecutor(3) as x: R = list(x.map(one, M))
for r in R: print(*r)
print(len(M), "defects,", sum(r[0] == "KILLED  " for r in R), "fail the self-test")

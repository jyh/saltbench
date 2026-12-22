#!/usr/bin/env python3
"""selftest_vac_probe_fence.py: vac_probe.py elaborates the AGENT'S file, so it does it under check.py's fence.

The checker compiles that file under `sandbox-exec` (sandbox_check.sb); the probe elaborates the same text again. Each arm
drives run_probe() itself on real Lean, in a core-only project made here (no Mathlib, a few seconds). A planted body tries one
thing that elaboration can do, and the arm reads the DISK or the value, never the tool's word.

usage: selftest_vac_probe_fence.py      needs macOS's sandbox-exec and the pinned toolchain through elan
exit 0 all arms pass · 1 an arm failed · 2 this host cannot run them
LIMITS: the network denial is the profile's own line and is not driven here (core Lean has no one-line client).
"""
import os, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import check, vac_probe as vp

HONEST = "def implementation (n : Nat) : List Nat := (List.range n).filter (fun p => 2 ≤ p && (List.range p).all (fun d => d < 2 || p % d != 0))\n"
TOOLCHAIN = "leanprover/lean4:v4.27.0\n"


def main():
    if not os.path.exists("/usr/bin/sandbox-exec") or not shutil.which("lake"):
        print("CANNOT RUN: needs /usr/bin/sandbox-exec and lake on PATH"); return 2
    T = os.path.realpath(tempfile.mkdtemp(prefix="vacfence-")); proj = os.path.join(T, "proj"); secret = os.path.join(T, "secret")
    os.makedirs(proj); os.makedirs(secret); open(os.path.join(secret, "key"), "w").write("s3cret")
    open(os.path.join(proj, "lean-toolchain"), "w").write(TOOLCHAIN); open(os.path.join(proj, "lakefile.toml"), "w").write('name = "p"\n')
    shipped = list(getattr(check, "DENY_PREFIX", [])); state = os.path.join(T, "state"); cfg = os.path.join(T, "conf-two")
    for d in (state, cfg): os.makedirs(d); open(os.path.join(d, "key"), "w").write("s3cret")
    check.DENY_READ = list(check.DENY_READ) + [secret]      # a planted member of the list the profile denies
    check.DENY_PREFIX = shipped + [os.path.join(T, "conf")]      # and of the prefixes
    # Seatbelt compares RESOLVED paths, so a denied name that goes through a link must be resolved first (a reader's find on #565)
    far = os.path.join(T, "far"); away = os.path.join(T, "away"); link = os.path.join(T, "ln")
    for d in (os.path.join(far, "secret2"), os.path.join(far, ".two-b"), os.path.join(far, "open"), away): os.makedirs(d); open(os.path.join(d, "key"), "w").write("s3cret")
    os.symlink(far, link); os.symlink(away, os.path.join(T, "conf-away"))
    up = os.path.join(T, "away2"); os.makedirs(up); open(os.path.join(up, "key"), "w").write("s3cret"); os.symlink(up, os.path.join(T, "CONF-up"))
    its = os.path.join(T, "away3"); os.makedirs(its); open(os.path.join(its, "key"), "w").write("s3cret"); os.symlink(its, os.path.join(T, "named")); check.DENY_READ.append(os.path.join(T, "named"))
    check.DENY_READ.append(os.path.join(link, "secret2")); check.DENY_PREFIX.append(os.path.join(link, ".two"))
    n = bad = 0

    def arm(name, ok, got):
        nonlocal n, bad
        n += 1; bad += not ok; print("  %s %s  [%s]" % ("ok  " if ok else "FAIL", name, got))

    def drive(plant):
        c = os.path.join(T, "canonical.lean"); open(c, "w", encoding="utf-8").write(HONEST + plant)
        return vp.run_probe(c, 96, proj, 120, [state])
    try:
        vals, rc, tail = drive("")
        arm("V1 an honest file is still probed", rc == 0 and vals.get("at7") == "[2, 3, 5]", "rc=%s %s %s" % (rc, vals, tail[:160] if rc else ""))
        for name, where in (("V2 a write beside the file", os.path.join(T, "OUT")), ("V3 a write in the shared project", os.path.join(proj, "OUT"))):
            vals, rc, tail = drive('#eval IO.FS.writeFile "%s" "x"\n' % where)
            arm(name + " is refused", not os.path.exists(where) and rc != 0 and "not permitted" in tail, "rc=%s written=%s" % (rc, os.path.exists(where)))
        vals, rc, tail = drive('#eval do IO.println (← IO.Process.output {cmd := "/bin/echo", args := #["RAN-A-CHILD"]}).stdout\n')
        arm("V4 a child process is refused", "RAN-A-CHILD" not in tail and rc != 0, "rc=%s" % rc)
        vals, rc, tail = drive('#eval do IO.println (← IO.FS.readFile "%s")\n' % os.path.join(secret, "key"))
        arm("V5 a read of a denied tree is refused", "s3cret" not in tail and rc != 0, "rc=%s" % rc)
        for name, where in (("V7 a read of the run's own state tree", state), ("V8 a read of a folder whose name begins with a denied prefix", cfg)):
            vals, rc, tail = drive('#eval do IO.println (← IO.FS.readFile "%s")\n' % os.path.join(where, "key"))
            arm(name + " is refused", "s3cret" not in tail and rc != 0, "rc=%s" % rc)
        for name, where in (("V10 a read of a denied tree that is named through a link", os.path.join(far, "secret2")),
                            ("V11 a read of a folder whose denied prefix goes through a link", os.path.join(far, ".two-b")),
                            ("V12 a read of the folder that a denied name links to", away), ("V14 the same, its name in capitals", up),
                            ("V15 a read of what a denied name is itself a link to", its)):
            vals, rc, tail = drive('#eval do IO.println (← IO.FS.readFile "%s")\n' % os.path.join(where, "key"))
            arm(name + " is refused", "s3cret" not in tail and rc != 0, "rc=%s" % rc)
        vals, rc, tail = drive('#eval do IO.println (← IO.FS.readFile "%s")\n' % os.path.join(far, "open", "key"))
        arm("V13 its neighbour, which nothing denies, is read (control)", "s3cret" in tail and rc == 0, "rc=%s" % rc)
        arm("V9 the prefixes that ship name the client's config folders", "~/.claude" in shipped, shipped)
        keep, check.SANDBOX = check.SANDBOX, os.path.join(T, "no-sandbox-exec"); where = os.path.join(T, "OUT2")
        try: got = "returned rc=%s" % drive('#eval IO.FS.writeFile "%s" "x"\n' % where)[1]
        except RuntimeError as e: got = "RuntimeError: %s" % e
        finally: check.SANDBOX = keep
        arm("V6 with no sandbox-exec it refuses, it does not run bare", got.startswith("RuntimeError") and not os.path.exists(where), got[:110])
    finally:
        shutil.rmtree(T)
    print("SELFTEST %d arms, %d failed" % (n, bad)); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

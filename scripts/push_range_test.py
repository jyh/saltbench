#!/usr/bin/env python3
"""push_range_test.py -- drive the "scan the pushed delta" steps of .github/workflows/scrub.yml on scratch repos.

WHY THIS EXISTS (row 280, 2026-12-20). The range those steps compute was reasoned about and driven once by hand (rewind and no-op,
"driven red-first in a scratch repo", says the comment above it), and nothing kept the drive. On saltbench #270 an old branch merged the
default branch in (`gh pr update-branch`); the push's range BEFORE..HEAD then spanned 1,132 mainline commits, and the private-paths step
went red on three October lines the mainline's own ratchets (--tree, --history) hold as ACCEPTED. The pull_request run, over the
merge-base range, passed. A push that brings the mainline in must scan what the BRANCH adds over it, never the mainline again.

HOW: the run block of EVERY step named "scan the pushed delta" is cut out of the workflow file BY ITS OWN BYTES (never retyped), the
`${{ github.event.repository.default_branch }}` expression is replaced by `main`, and the block runs under `bash -e` (the runner's shell)
in a scratch clone, with `python` on PATH a stub that records its arguments and exits 0. Each case asserts the `--range` every
check_* call received. The blocks must also agree with each other: a fix that lands on one job is the defect this file's header names.
No network: the "origin" is a bare repo under a temp dir.

ROW 289 (kent's read of saltbench #532, @145,127,383): (2) the clone keeps NO local default branch, as a runner's checkout of a feature
branch holds none, so a block that names the bare "$DEF" instead of a remote-tracking ref cannot pass on a local main the runner lacks;
(1) a TAG named origin/<default> on the push's first new commit outranks refs/remotes/origin/<default> in `git merge-base`, and the
range then starts at that commit, which no delta gate reads. Not driven, declared: a push that merges main in AND adds a branch commit in
the same push; a merge of a sibling branch that had merged main (his note 3); a branch fast-forwarded to the main tip, which re-scans
mainline commits; refs/remotes/origin/<default> absent on the runner, where the step takes BEFORE..HEAD with its ordinary log line
(his note 4; the real actions/checkout ref state is not driven by anyone).

usage: python3 scripts/push_range_test.py [workflow]   (rc 0 all pass, 1 a case failed, 2 the blocks could not be found)
"""
import os, re, shutil, subprocess, sys, tempfile

WF = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".github", "workflows", "scrub.yml")


def blocks(path):
    """The literal run blocks of the steps named 'scan the pushed delta', dedented, in file order."""
    lines = open(path, encoding="utf-8").read().split("\n")
    out = []
    for i, l in enumerate(lines):
        if l.strip() == "- name: scan the pushed delta":
            ind = len(l) - len(l.lstrip())
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("run: |"):
                j += 1
            run_ind = len(lines[j]) - len(lines[j].lstrip())
            body, k = [], j + 1
            while k < len(lines) and (lines[k].strip() == "" or len(lines[k]) - len(lines[k].lstrip()) > run_ind):
                body.append(lines[k]); k += 1
            bi = min(len(b) - len(b.lstrip()) for b in body if b.strip())
            text = "\n".join(b[bi:] if b.strip() else "" for b in body)
            out.append(text.replace("${{ github.event.repository.default_branch }}", "main"))
    return out


def git(cwd, *a, env=None):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, check=True, env=env).stdout.strip()


def commit(cwd, msg, fname, text):
    with open(os.path.join(cwd, fname), "a") as f:
        f.write(text + "\n")
    git(cwd, "add", fname)
    git(cwd, "commit", "-q", "-m", msg)
    return git(cwd, "rev-parse", "HEAD")


def main():
    bs = blocks(WF)
    if len(bs) < 2:
        print(f"FAIL: found {len(bs)} 'scan the pushed delta' run block(s) in {WF}; want the two (trailers, private paths)")
        return 2
    td = tempfile.mkdtemp(prefix="push-range-")
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.invalid", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_CEILING_DIRECTORIES=td)
    os.environ.update({k: v for k, v in env.items() if k.startswith("GIT_")})
    stub = os.path.join(td, "bin"); os.makedirs(stub)
    with open(os.path.join(stub, "python"), "w") as f:
        f.write('#!/bin/bash\nprintf "%s\\n" "$*" >> "$PYLOG"\nexit 0\n')
    os.chmod(os.path.join(stub, "python"), 0o755)
    try:
        bare = os.path.join(td, "origin.git"); w = os.path.join(td, "w")
        git(td, "init", "-q", "--bare", "-b", "main", bare)
        git(td, "clone", "-q", bare, w)
        git(w, "checkout", "-q", "-b", "main")
        c1 = commit(w, "c1", "base.txt", "base")
        git(w, "push", "-q", "origin", "main")
        # the branch: c1 <- f1 <- f2
        git(w, "checkout", "-q", "-b", "feat")
        f1 = commit(w, "f1", "feat.txt", "f1"); f2 = commit(w, "f2", "feat.txt", "f2")
        # the mainline moves on: c1 <- m1 (m1 is what a merge of main brings in)
        git(w, "checkout", "-q", "main"); m1 = commit(w, "m1", "main.txt", "mainline line, ACCEPTED residue"); git(w, "push", "-q", "origin", "main")
        # the branch merges main in: f2 + m1 -> M ; then one more branch commit: M <- f3
        git(w, "checkout", "-q", "feat"); git(w, "merge", "-q", "--no-edit", "main"); M = git(w, "rev-parse", "HEAD")
        f3 = commit(w, "f3", "feat.txt", "f3")
        git(w, "fetch", "-q", "origin")
        # row 289 (2): no local default branch, as on a runner that checked out a feature branch; only refs/remotes/origin/main remains.
        git(w, "checkout", "-q", "--detach", f3); git(w, "branch", "-q", "-D", "main")
        Z = "0" * 40
        cases = [
            # (label, HEAD to check out, BEFORE, the range every check_* call must receive)
            ("ordinary push on a branch", f2, f1, f"{f1}..HEAD"),
            ("a new branch (before-sha zeros)", f2, Z, f"{c1}..HEAD"),
            ("a before-sha that is not in the repo", f2, "1" * 40, f"{c1}..HEAD"),
            ("a rewind (before is not under HEAD)", f1, f2, f"{c1}..HEAD"),
            ("a no-op push (before == HEAD)", f2, f2, f"{c1}..HEAD"),
            ("⭐ a push that MERGES the mainline in (row 280)", M, f2, f"{m1}..HEAD"),
            ("the push after that merge (control: the before-sha again)", f3, M, f"{M}..HEAD"),
            ("an ordinary push to the default branch (control)", m1, c1, f"{c1}..HEAD"),
            ("a rewritten default branch (the declared tip-only fallback)", m1, "1" * 40, "HEAD~1..HEAD"),
        ]
        # row 289 (1): a tag NAMED origin/main on f1, the first commit of a push that adds f1 and f2 over c1. Want BEFORE..HEAD.
        TAG_CASE = "⭐ a tag named origin/main on the push's first new commit (row 289)"
        cases.append((TAG_CASE, f2, c1, f"{c1}..HEAD"))
        fails = 0
        for label, head, before, want in cases:
            git(w, "checkout", "-q", "--detach", head)
            if label == TAG_CASE: git(w, "tag", "origin/main", f1)
            got = []
            for n, b in enumerate(bs):
                log = os.path.join(td, f"py-{n}.log")
                if os.path.exists(log): os.remove(log)
                e = dict(os.environ, BEFORE=before, PYLOG=log, PATH=stub + ":" + os.environ["PATH"], GITHUB_REF_NAME="feat")
                e.pop("GITHUB_HEAD_REF", None)
                r = subprocess.run(["bash", "-e", "-c", b], cwd=w, env=e, capture_output=True, text=True)
                rs = sorted(set(re.findall(r"--range (\S+)", open(log).read()))) if os.path.exists(log) else []
                got.append(f"rc{r.returncode}:{','.join(rs) or '-'}")
            if label == TAG_CASE: git(w, "tag", "-d", "origin/main")
            want_s = f"rc0:{want}"
            ok = all(g == want_s for g in got)
            fails += not ok
            print(f"  {'PASS' if ok else 'FAIL'} {label}: want [{want_s}] got {got}")
        # row 289: the fixture's own control, so the "no local main" premise cannot silently lapse
        heads = git(w, "for-each-ref", "--format=%(refname)", "refs/heads/main"); rmain = git(w, "for-each-ref", "--format=%(refname)", "refs/remotes/origin/main")
        fx = heads == "" and rmain == "refs/remotes/origin/main"
        print(f"  {'PASS' if fx else 'FAIL'} the clone holds no local main and does hold refs/remotes/origin/main ([{heads}] [{rmain}])")
        fails += not fx
        # positive control of the extraction: the blocks are the workflow's bytes, and they call the scanners
        needle = '--range "$RANGE"'
        passes_range = all(needle in b for b in bs)
        print(f"  {'PASS' if passes_range else 'FAIL'} the extracted blocks pass $RANGE to a scanner ({len(bs)} blocks)")
        fails += not passes_range
        print(f"push_range_test: {len(cases) + 2 - fails} passed, {fails} failed")
        return 1 if fails else 0
    finally:
        shutil.rmtree(td, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())

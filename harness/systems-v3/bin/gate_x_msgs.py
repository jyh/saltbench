#!/usr/bin/env python3
"""gate_x_msgs.py: read a saltbuild AUDIT log for one scratch's OWN messages (exec_gate_x.sh X3, FIX 4, 2026-11-30).

Why. Since the wrapper's import pre-build (the saltworks commit of 2026-11-25), an audit's stdout is: the opener
`saltbuild: audit: building the imports first: <modules>`, then lake's build of those imports, which REPLAYS each cone
module's stored messages, then `lake env lean` on the scratch, then `saltbuild EXIT=<n>`. A replayed warning prints in
lake's form, `warning: Salt/Parity/Z.lean:33:100: <text>`; the scratch's own prints in Lean's form,
`ScratchEFI.lean:144:8: warning: <text>`; `#print axioms` rows print unprefixed, `'<name>' depends on axioms: [...]`.
(All three shapes are copied from a real post-pre-build audit output of 2026-11-29.) X3 counted `grep -c warning`
over the whole log, so a replayed cone warning met the control by itself, and the tip and BASE counts moved with
their cones. This tool counts only the scratch's own lines.

Usage:
  gate_x_msgs.py warnings <scratch.lean> <log>   prints the count of <scratch.lean>:L:C: warning lines; rc 0.
                                                 rc 3 and `UNREAD (...)` when the log's last `saltbuild EXIT=` line is
                                                 not EXIT=0 or is missing: the audit did not run, which is not a zero.
  gate_x_msgs.py axioms <decl> <log>             rc 0 iff the log carries EXACTLY ONE row for <decl> (by exact name,
                                                 at column 0) and its axioms are a subset of OK; rc 1 otherwise, with
                                                 the reason. A row Lean wrapped past 120 columns is joined to its `]`.
  gate_x_msgs.py --selftest
"""
import re
import sys

OK = {"propext", "Classical.choice", "Quot.sound"}


def last_exit(lines):
    ex = [ln.strip() for ln in lines if ln.startswith("saltbuild EXIT=")]
    return ex[-1] if ex else None


def own_warnings(scratch, lines):
    pat = re.compile(r"^(?:\./)?" + re.escape(scratch) + r":[0-9]+:[0-9]+: warning(?:\([^)]*\))?:")
    return sum(1 for ln in lines if pat.match(ln))


def rows_of(lines):
    """(name, set of axioms) for every column-0 row; a row runs from its opening `[` to the first `]`."""
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        n = re.match(r"^'(.+)' does not depend on any axioms$", ln.rstrip("\n"))
        if n:
            out.append((n.group(1), set()))
            i += 1
            continue
        m = re.match(r"^'(.+?)' depends on axioms: \[(.*)$", ln.rstrip("\n"))
        if m:
            body, j = m.group(2), i
            while "]" not in body and j + 1 < len(lines):
                j += 1
                body += " " + lines[j].strip()
            inner = body.split("]", 1)[0]
            out.append((m.group(1), {a.strip() for a in inner.split(",") if a.strip()}))
            i = j + 1
            continue
        i += 1
    return out


def axioms_verdict(decl, lines):
    rows = [ax for name, ax in rows_of(lines) if name == decl]
    if len(rows) != 1:
        return 1, f"{len(rows)} row(s) for '{decl}' (exactly one is required; an absent row is not a pass)"
    extra = rows[0] - OK
    if extra:
        return 1, f"'{decl}' depends on {sorted(extra)} beyond {sorted(OK)}"
    return 0, f"'{decl}': {sorted(rows[0]) or 'no axioms'} within {sorted(OK)}"


def cmd_warnings(scratch, path):
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    ex = last_exit(lines)
    if ex != "saltbuild EXIT=0":
        print(f"UNREAD ({ex or 'no saltbuild EXIT line'})")
        return 3
    print(own_warnings(scratch, lines))
    return 0


def cmd_axioms(decl, path):
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    rc, why = axioms_verdict(decl, lines)
    print(why)
    return rc


# ---- the selftest: fixtures in the real shapes named in the docstring ----------------------------------------------
OPEN = "saltbuild: audit: building the imports first: Salt.HB.Lemma10Chain"
REPLAY = ["⚠ [8592/8592] Replayed Salt.HB.Lemma10Chain",
          "warning: Salt/HB/Lemma10Chain.lean:33:100: This line exceeds the 100 character limit, please shorten it!",
          "",
          "Note: This linter can be disabled with `set_option linter.style.longLine false`"]
DONE = "Build completed successfully (8592 jobs)."
D = "Salt.N7.hb_lemma10"


def selftest():
    res = []

    def arm(name, cond):
        res.append(cond)
        print(("PASS " if cond else "FAIL ") + name)

    own = "ScratchGxWarnCtl.lean:2:20: warning: unused variable `h`"
    log1 = [OPEN] + REPLAY + [DONE, own, "", "Note: This linter can be disabled with `set_option linter.unusedVariables false`",
                              "saltbuild EXIT=0"]
    arm("W1 one replayed + one own warning counts 1 (a whole-log grep counts 2)",
        own_warnings("ScratchGxWarnCtl.lean", log1) == 1 and sum("warning" in x for x in log1) == 2)
    log2 = [OPEN] + REPLAY + [DONE, "saltbuild EXIT=0"]
    arm("W2 a replayed warning alone does not meet the control (count 0)", own_warnings("ScratchGxWarnCtl.lean", log2) == 0)
    log3 = [OPEN, DONE, "ScratchGxBase.lean:7:4: warning: unused variable `x`", "saltbuild EXIT=0"]
    arm("W3 another scratch's own line is not this scratch's", own_warnings("ScratchGxWarn.lean", log3) == 0)
    log4 = [OPEN, DONE, "ScratchGxWarn.lean:9:2: warning(linter.unusedVariables): unused variable `y`",
            "./ScratchGxWarn.lean:10:2: warning: declaration uses `sorry`", "saltbuild EXIT=0"]
    arm("W4 a coded warning and a ./ path both count", own_warnings("ScratchGxWarn.lean", log4) == 2)
    log5 = [OPEN, "ScratchGxWarnXlean:3:1: warning: x", "saltbuild EXIT=0"]
    arm("W5 the name is matched literally (a '.' is not a wildcard)", own_warnings("ScratchGxWarn.lean", log5) == 0)
    log6 = [OPEN] + REPLAY + ["saltbuild: ⛔ the imports did NOT build (lake rc 1): the audit did NOT run, because it would read stale or missing oleans",
                              "saltbuild EXIT=1"]
    p6 = "/dev/null"
    import tempfile
    import os
    fd, p6 = tempfile.mkstemp(suffix=".log")
    os.write(fd, ("\n".join(log6) + "\n").encode())
    os.close(fd)
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc6 = cmd_warnings("ScratchGxWarn.lean", p6)
    fd, p7 = tempfile.mkstemp(suffix=".log")
    os.write(fd, ("\n".join([OPEN] + REPLAY + [DONE]) + "\n").encode())
    os.close(fd)
    buf7 = io.StringIO()
    with contextlib.redirect_stdout(buf7):
        rc7 = cmd_warnings("ScratchGxWarn.lean", p7)
    os.unlink(p6)
    os.unlink(p7)
    arm("W6 a failed import build reads UNREAD rc 3, never 0", rc6 == 3 and buf.getvalue().startswith("UNREAD (saltbuild EXIT=1)"))
    arm("W7 a log with no saltbuild EXIT line reads UNREAD rc 3", rc7 == 3 and "no saltbuild EXIT line" in buf7.getvalue())
    # paper's NOTE-1 survivors N3 (an unanchored needle) and N4 (the FIRST EXIT line read), each now an arm
    log8 = [OPEN, "info: Salt/HB/X.lean:4:2: see ScratchGxWarn.lean:3:1: warning: quoted in a replayed message", DONE, "saltbuild EXIT=0"]
    arm("W8 the scratch's tag inside a replayed line is not the scratch's own warning", own_warnings("ScratchGxWarn.lean", log8) == 0)
    fd, p9 = tempfile.mkstemp(suffix=".log")
    os.write(fd, ("\n".join([OPEN, DONE, "saltbuild EXIT=0", OPEN, "saltbuild EXIT=1"]) + "\n").encode())
    os.close(fd)
    buf9 = io.StringIO()
    with contextlib.redirect_stdout(buf9):
        rc9 = cmd_warnings("ScratchGxWarn.lean", p9)
    os.unlink(p9)
    arm("W9 the LAST saltbuild EXIT line decides (EXIT=0 then EXIT=1 reads UNREAD)", rc9 == 3 and "EXIT=1" in buf9.getvalue())

    ok_row = f"'{D}' depends on axioms: [propext, Classical.choice, Quot.sound]"
    arm("A1 the decl's row within OK passes", axioms_verdict(D, [OPEN, DONE, ok_row, "saltbuild EXIT=0"])[0] == 0)
    a2 = [OPEN, "info: Salt/HB/Lemma10Chain.lean:3:0: 'Salt.HB.chainAux' does not depend on any axioms",
          "'Lean.reduceBool' depends on axioms: [Lean.trustCompiler]", DONE,
          f"'{D}' depends on axioms: [propext, sorryAx]", "saltbuild EXIT=0"]
    arm("A2 sorryAx in the decl's row fails beside a replayed 'does not depend' and an earlier foreign row",
        axioms_verdict(D, a2)[0] == 1)
    a3 = [OPEN, DONE, f"'{D}' depends on axioms: [propext,", "  Classical.choice,", "  Quot.sound]", "saltbuild EXIT=0"]
    arm("A3 a row wrapped past 120 columns is joined and passes", axioms_verdict(D, a3)[0] == 0)
    a3b = [OPEN, DONE, f"'{D}' depends on axioms: [propext,", "  sorryAx]", "saltbuild EXIT=0"]
    arm("A3b a wrapped row carrying sorryAx on its second line fails", axioms_verdict(D, a3b)[0] == 1)
    # The two real cheat rows, as Lean v4.32.0-rc1 (salt's pin) PRINTS them for this name (run by the non-author read, 2026-11-30):
    #   native_decide adds a DOTTED per-declaration axiom, which Name.cmp sorts LAST (root names before dotted ones), and the row wraps
    #   over four lines: it kills a one-line join and a sorryAx-only check. A sorry row prints FLAT (88 columns), sorryAx second.
    a3c = [OPEN, DONE, f"'{D}' depends on axioms: [propext,", " Classical.choice,", " Quot.sound,",
           f" {D}._native.native_decide.ax_1_1]", "saltbuild EXIT=0"]
    arm("A3c the real native_decide row (four lines, its dotted axiom last) fails", axioms_verdict(D, a3c)[0] == 1)
    a9 = [OPEN, DONE, f"'{D}' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]", "saltbuild EXIT=0"]
    arm("A9 the real flat sorry row (sorryAx second) fails", axioms_verdict(D, a9)[0] == 1)
    arm("A4 no row for the decl fails (absence is not a pass)",
        axioms_verdict(D, [OPEN, DONE, "'Lean.reduceBool' depends on axioms: [Lean.trustCompiler]", "saltbuild EXIT=0"])[0] == 1)
    arm("A5 two rows for the decl fail", axioms_verdict(D, [OPEN, DONE, ok_row, ok_row, "saltbuild EXIT=0"])[0] == 1)
    arm("A6 'does not depend on any axioms' for the decl passes",
        axioms_verdict(D, [OPEN, DONE, f"'{D}' does not depend on any axioms", "saltbuild EXIT=0"])[0] == 0)
    a7 = [OPEN, DONE, f"'{D}x' depends on axioms: [propext]", "saltbuild EXIT=0"]
    arm("A7 a longer name sharing the prefix is not the decl's row", axioms_verdict(D, a7)[0] == 1)
    a8 = [OPEN, f"info: Salt/HB/X.lean:9:0: '{D}' depends on axioms: [propext]", DONE, "saltbuild EXIT=0"]
    arm("A8 a REPLAYED (prefixed) row for the decl is not the scratch's row", axioms_verdict(D, a8)[0] == 1)
    print(f"SELFTEST gate_x_msgs: {sum(res)} of {len(res)} arms PASS")
    return 0 if all(res) else 1


def main(argv):
    if argv[1:2] == ["--selftest"]:
        return selftest()
    if len(argv) == 4 and argv[1] == "warnings":
        return cmd_warnings(argv[2], argv[3])
    if len(argv) == 4 and argv[1] == "axioms":
        return cmd_axioms(argv[2], argv[3])
    print(__doc__.split("Usage:")[1], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

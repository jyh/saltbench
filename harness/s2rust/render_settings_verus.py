#!/usr/bin/env python3
"""render_settings_verus.py — the AGENT's Seatbelt fence, RENDERED PER RUN from `$BENCH`. Row CO, built in.

⛔⛔ WHY THIS IS A TEMPLATE AND NOT A FILE. `settings.s2.json` — S2-Lean's agent fence — names `~/bench`
STATICALLY. Since 08/31 this campaign runs each new regime in its OWN state root (`~/bench-a8`, `~/bench-c`,
`~/bench-aw`), and `/Users/jyh/bench-a8` is a SIBLING of `/Users/jyh/bench`, not a child of it, so a subpath
deny on `~/bench` does not reach it. The landed record stayed safe only by an ACCIDENT of how those roots
were built (their `s2views` were symlinks resolving back into the denied subpath) and by the hook layer,
whose escape pattern happens to match `bench-*`.
  ⇒ 🔑 A FENCE THAT NAMES A PATH INSTEAD OF DERIVING ONE STOPS PROTECTING THE DAY THE WORK MOVES — and the
    move that broke it was a repair, adopted for good reasons, whose blast radius nobody re-measured.

S2-Lean's file stayed as it was while its stages ran (201 landed episodes had run under it), and the S2-Rust
regime got the derived form from its first line. Since 2026-12-22 both also deny every name that begins `~/bench`,
the run's own root or not (AMENDMENT-S2-agent-fence-2026-12-22.md).

⛔ AN UNSET `$BENCH` IS A REFUSAL, NOT A DEFAULT. Falling back to `~/bench` would silently reinstate exactly
the defect this repairs, and it would do it at the moment a new root was introduced — the one moment the
fence matters most. The same rule as `check_verus.deny_read_paths`.

⛔ WHAT IS PINNED IS THE TEMPLATE, NOT THE RENDERING. The rendering contains the run's own root, so its sha
varies per run and cannot be a constant in `HASHES.txt` — the same reason `hashes.sh` pins the `__EP__` form
of a rendered prompt rather than the substituted one. `--check` re-derives the rendering from the pinned
template and requires the file on disk to EQUAL it byte for byte, which asserts the substitution AND the
template in one comparison.

usage: render_settings_verus.py --bench <root> [--hook <path>] [--out <file>]
       render_settings_verus.py --check <file> --bench <root> [--hook <path>]
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "settings.s2rust.template.json")

# The credential/config trees, plus — DERIVED — the run's own state root. Kept in ONE place and shared with
# the checker's fence: `check_verus.DENY_READ` is the same list, and a rule stated twice is two rules.
import check_verus as C
# The runs' own folders, every one: finished answers lie in the siblings of this run's root too. For the agent alone: the checker works inside its root.
ROOTS = ["~/bench"]


def render(bench, hook=None, cfg=None):
    if not bench:
        raise SystemExit("render_settings_verus: REFUSE — $BENCH is unset. A fence that guesses its own root "
                         "is the defect row CO names; name the root explicitly.")
    # ⛔ THE CONFIG DIR IS REQUIRED FOR THE SAME REASON THE ROOT IS, AND IT IS REQUIRED BECAUSE IT WAS MISSING.
    # The static list names `~/.claude-bench`; S2-Rust runs on `~/.claude-bench-rust`, a SIBLING. For one whole
    # P0 read the agent's own config dir — where `.credentials.json` lives — was readable, and an episode
    # proved it by reading a file inside it while the identical Bash request was blocked by the hook.
    # A default here would re-create the defect silently, so there is none.
    if not cfg:
        raise SystemExit("render_settings_verus: REFUSE — the agent config dir is unset. The fence must DENY "
                         "the very directory holding the credentials it runs on; naming another run's config "
                         "dir is how it was wrong. Pass --cfg $CFG explicitly.")
    root = os.path.realpath(os.path.expanduser(bench))
    hook = hook or os.path.join(root, "harness", "hook-deny-network.sh")
    deny = C.deny_read_paths(root, cfg)
    # ⛔ The hook path is DERIVED from the same root, not hardcoded. settings.s2.json names
    # `/Users/jyh/bench/harness/hook-deny-network.sh` literally — which works today only because every state
    # root's `harness` is a SYMLINK to `~/bench/harness`. A fence whose audit layer points at another root's
    # copy is one `rm` away from being unhooked without anything failing.
    # ⛔⛔ TWO LAYERS FROM ONE LIST, BECAUSE THE FIRST LAYER DOES NOT COVER THE AGENT'S OWN TOOLS.
    # `sandbox.filesystem.denyRead` fences SANDBOXED SUBPROCESSES (Bash, and anything they exec). It does NOT
    # stop the `Read` TOOL, which the CLI executes itself. MEASURED with a canary on 09/02: with the config
    # dir correctly listed in denyRead — 11 entries, path-containment verified — a throwaway agent was asked
    # to read a file inside it and PRINTED THE CANARY VERBATIM. The list was right and the layer was the wrong
    # layer. The tool-permission rule `Read(//abs/**)` blocks it: same canary, agent answers UNREADABLE.
    #   ⇒ 🔑 A DENY LIST IS ONLY AS BROAD AS THE LAYER THAT ENFORCES IT — naming a path in the sandbox does
    #     not deny it to the tools that never enter the sandbox.
    #   ⇒ 🔑 AND THE PROBE THAT MISSED IT SPOKE THE WRONG LANGUAGE: the smoke gate proved "credential reads
    #     denied" through Bash/Lean, which ARE sandboxed. A probe written in the sandbox's language cannot
    #     see a hole in the layer above it.
    # Both renderings come from `deny_read_paths` so the two layers cannot drift: a rule stated twice is two
    # rules. Tools are listed by NAME rather than by what exists today — a rule for an absent tool is inert
    # (driven: 12 rules launch cleanly) and a tool that appears later arrives already fenced.
    DENY_TOOLS = ("Read", "Edit", "Write", "NotebookEdit", "Grep", "Glob")
    rules = []
    for d in sorted(deny):
        a = d.lstrip("/")
        for tool in DENY_TOOLS:
            rules.append("%s(//%s/**)" % (tool, a))
            rules.append("%s(//%s/*)" % (tool, a))
    # AND WHATEVER BEGINS AS THE CLIENT'S CONFIG FOLDERS DO (2026-12-22), as both checkers' fences deny it: a folder made after this list was written is denied too. Both layers of the client
    # know a `*`, find a name in capitals and look through a link; harness/selftest_agent_fence.py asks the client itself.
    begin = [os.path.join(os.path.realpath(d), n) + "*" for d, n in (os.path.split(os.path.expanduser(p)) for p in C.DENY_PREFIX + ROOTS)]
    rules += ["%s(/%s)" % (tool, b) for b in begin for tool in DENY_TOOLS]      # the name, and all that lies under it
    txt = open(TEMPLATE, encoding="utf-8").read()
    txt = txt.replace("__DENY_TOOLS__", json.dumps(rules, indent=8).replace("\n]", "\n    ]"))
    txt = txt.replace("__DENY_READ__", json.dumps(sorted(deny) + begin, indent=8).replace("\n]", "\n      ]"))
    txt = txt.replace("__HOOK__", hook)
    json.loads(txt)          # a rendering that is not valid JSON must fail HERE, not in the agent's launch
    return txt


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--bench"); ap.add_argument("--hook"); ap.add_argument("--out"); ap.add_argument("--check")
    ap.add_argument("--cfg")
    a, _ = ap.parse_known_args()
    if not a.bench:
        sys.exit(__doc__)
    txt = render(a.bench, a.hook, a.cfg)
    if a.check:
        have = open(a.check, encoding="utf-8").read()
        if have != txt:
            print("SETTINGS DRIFT: %s is not the pinned template rendered at BENCH=%s CFG=%s" % (a.check, a.bench, a.cfg))
            return 2
        print("SETTINGS OK %s (template rendered at BENCH=%s CFG=%s)" % (a.check, a.bench, a.cfg))
        return 0
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)
        print("wrote %s" % a.out)
    else:
        sys.stdout.write(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())

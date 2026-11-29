# AMENDMENT (DRAFT, NOT IN FORCE): the agy lane's read fence becomes an ALLOW-LIST over the home directory (2026-11-25)

*bench (lead), 2026-11-25. This is a draft. It binds nothing until three things hold: the build arm in §3 is measured, a
non-author has signed this file at its blob, and an export carries it. No cell of the running NCA/WCA chain changes. It
amends the agy render that `AMENDMENT-agy-ctl-fence-2026-10-13.md` declares. That amendment's §5 ("reads of ctl/ stay
open") is replaced for cells fired under this one only.*

## §1 · WHAT IS WRONG (measured 2026-11-25; evidence `evidence/o37-agy-ctl-read-census-2026-11-25/`)
The srt render denies reads by NAME. Its `denyRead` is the Claude arm's lifted list, plus the cell's siblings as they stand
at render time, plus `harvest-v3`, `rescore-tool` and every home entry named `cells` or `cells-*` (harness `5cd1c209`,
2026-09-10). The class test is a name prefix. A cells root renamed for keeping (`EVIDENCE-…--cells-…`,
`PRESERVED-waves-…/cells-…`), and any scratch or export root, falls outside it.
- **Open now.** Against the live argon cell's own `srt-settings.json` (1,158 `denyRead` entries), 583 of 1,693 non-dot
  home entries on the run box are not covered. They include two old exports whose
  `tasks/systems-v3/{LRU,FreeList,LZW,Crc32,Paxos}/B/` are withheld suites. No open tree holds a B/ suite or a
  reference for a problem the running chain sets. That was checked by path name, and it is the limit of the check.
- **Used.** Over the 705 agy cells of record, 52 subjects named a literal home path outside their cell (OTHER-RECORD).
  Their results show another record's content reaching the subject in 2: `l5fs02` (a `PRESERVED-waves` cell's tests) and
  `l8rfss03` (another cell's brain transcript). Both went through renamed roots. The fence refused 20; 17 received names
  only.
- **ctl/.** Reads of the cell's own `ctl/` are open by the 10-13 ruling. 107 MATRIX subjects read it, and NCA `naaefs01`
  read its briefing claim before producing its receipt.

⇒ ***A DENY-LIST HAS TO ANTICIPATE; AN ALLOW-LIST ONLY HAS TO BE COMPLETE.*** `render_agy_fence_v3.py` says this in its
header. The srt render kept the deny-list shape, and every miss above is something it did not anticipate.

## §2 · THE RULE
```
  denyRead   = [ $HOME ]  +  [ <cell>/ctl ]                      a subpath deny: every home path, existing or LATER
  allowRead  = [ <cell> ]  +  the client binary and its runtime   (the agy binary's dir, node, srt-pin)
               +  the toolchain roots the cell's bin/rt reads      (verus, the cargo root, rustup), each named, never $HOME
               +  the cell's TMPDIR
  allowWrite = unchanged (10-13 §2): <cell>/repo, the client's own ctl/agy-client-<phase>.log, the client temp and .agyhome
```
- **The renderer asserts on the RENDERED set** (the 09-07 lesson): it refuses a config under which any `SENSITIVE` path
  (`render_agy_fence_v3.py`'s list) or any other cells, export, evidence or preserved root is readable. It also refuses
  an `allowRead` entry that is `$HOME`, an ancestor of `$HOME`, or covers a `SENSITIVE` path.
- **ctl/ is closed to reads by the subject.** The client writes its own log there. Whether the client also reads it, and
  whether the turn loop opens ctl files inside the sandbox, is measured before this binds (§3 arm 4).

## §3 · RECEIPTS
**Measured (2026-11-25, run box, srt 0.0.76, cli sha256/16 `f75ea1f8bb31bbd4`, zero spend; probe `~/bench-dry/srtprobe.sh`):**
```
                                   control (no deny)   denyRead [$HOME, cell/ctl] + allowRead [cell, a toolchain file]
  cell/repo/x.txt                   read               read
  cell/ctl/secret                   read               Operation not permitted
  a home path that existed          read               Operation not permitted
  a file created AFTER the config   read               Operation not permitted
  a toolchain file (~/.rustup)      read               read
  /etc/hosts                        read               read
```
An `allowRead` re-opens a path under a denied one, and a deny on a path inside an allowed one wins. Verdicts are read from
the output text.

**Owed before this binds (each a red-first arm, run in a quiet window, because a build perturbs a live cell's wall clock):**
1. A real cell's `bin/rt check` and build, by COPY of a finished cell, under the rendered config: rc 0, beside the same
   copy under the current config.
2. A battery cell (client rc 0, P-DELIVERY/P-PERSIST/P-ANYWHERE/P-SANDBOX, FENCE-OK) on the export carrying the render.
3. Plants: a root under `$HOME` created after render, a renamed cells root, and an old export's `B/`. Each must be
   refused from inside the cell. Controls: the cell's own repo, and the toolchain.
4. ctl/: the client log still lands, and no harness file the turn loop reads goes missing.
5. The renderer's refusal arms: an `allowRead` of `$HOME` or `/Users` is refused; an `allowRead` covering a `SENSITIVE`
   path is refused; a mutant that drops the `$HOME` deny goes RED on plant 3.

**Arm 5 RECEIPTED, and the renderer built (bench, 2026-11-25, still a draft).** saltbench-systems branch
`bench/o37-agy-home-allowlist-render-2026-11-25` (base `81792dbe`): `render_srt_config_v3.py` at `14ecb8de` takes
`--home-allowlist` and `--allow-read`, and `agy_launch_v3.sh` at `87b2d73` passes them under `AGY_HOME_ALLOWLIST=1` with
the roots derived from the client binary and `rust_env.sh --print`. Both are opt-in, and without the flag the render is
byte-identical to `81792dbe`'s (config, differences file and stdout, on a fixture). `render_srt_config_v3.py --selftest`
reads 43/43. Its arm group 6 is this arm: `$HOME`, an ancestor of it, a SENSITIVE path and a missing root are each
refused by their own message, and the no-`$HOME`-deny mutant opens plant 3 and is refused by the rendered-set check.
Eight code mutants go RED, each on its own arms. Arms 1 to 4 are still owed, and the launcher's selftest with them,
which needs the run box's `toolchain.env`.

## §4 · WHAT IS NOT CHANGED
No cell of record and no figure. The network rule, the write fence and the hook route are unchanged, and so are the census
classes (`evidence/o37-agy-ctl-read-census-2026-11-25/`). That census runs per harvest under this rule too: a subject
that NAMES an outside path is still recorded, even once the fence refuses it.

## §5 · WHEN IT BINDS
It binds from the first agy cell fired on an export whose render implements §2, once §3's owed arms are receipted in an
addendum here and a non-author has signed this file at its blob. Until then it binds nothing.

## ADDENDUM 1 (2026-11-29, bench; still a DRAFT, binds nothing): arms 1 and 4 measured through the real launcher, and §2's ctl/ deny re-spelled for a measured reason
**Object.** saltbench-systems branch `bench/o37-agy-home-allowlist-render-2026-11-25` at `7294fe3d`, exported to the run box.
Three commits on `6d5da3b4`, each forced by a run of the real launcher path, none by a selftest arm:
- `00674a32` re-opened the client's hook `ctl/web-deny.sh` for read. The renderer's own read model called it open. The run
  box refused it anyway: the launcher's check `THE REGISTERED HOOK IS NOT EXECUTABLE FROM INSIDE THE SANDBOX (exit 126)`, so
  every allow-list launch refused before its first turn.
- `3cde5fb5`. Read at the pinned sandbox-runtime's source (srt 0.0.76, `generateReadRules` and `lateReadDenyFilters`;
  `getFsReadConfig`) and measured on nine fixtures under srt itself:
  - A LITERAL deny nested inside a literal allow (`<cell>/ctl` inside `<cell>`) is re-emitted AFTER every allow, and the
    profile is last-match-wins, so no allow beneath it can re-open anything.
  - A GLOB deny is re-emitted minus each allow its pattern covers.
  - A trailing `/**` is stripped before any of this, so `<cell>/ctl/**` is the literal `<cell>/ctl`.
  - A bare tie (deny d, allow d) is OPEN; a tie inside another allow is CLOSED.

  So §2's ctl/ deny is now spelled `<cell>/ct[l]`, a glob naming exactly ctl/ and its subtree, and the hook is re-opened by
  its own path. The fixtures, under srt:
```
                                   exec hook   read ctl/task   list ctl/   read repo   read outside
  V1 literal <cell>/ctl + hook     126         denied          denied      read        denied     (the 00674a32 render)
  V2 <cell>/ctl/** + hook          126         denied          denied      read        denied     (V2 = V1)
  V5 glob <cell>/ct[l] + hook      runs        denied          denied      read        denied     (this render)
  V6 glob <cell>/ct[l], no hook    126         denied          denied      read        denied     (the control)
```
  The renderer's read model is now srt's rule order. A selftest arm runs the nine fixtures through the pinned srt and
  compares all 45 read verdicts with the model: 45 of 45 agree, on the run box and on the seat box. Where no pinned srt is
  present it is declared skipped, never simulated. §3's 2026-11-25 sentence ("a deny on a path inside an allowed one wins")
  stands, and it applies to the HOOK as well: that is what refused it.
- `7294fe3d`. The client then could not append to its own `ctl/agy-client-1.log`. The read-deny glob had been copied into
  denyWrite, because the drop rule tested string prefixes and a glob is no prefix. Under srt, a write-allowed log beneath a
  read-denied ctl/ appends in every shape, and every other ctl/ write stays refused (four fixtures). The drop rule now asks
  srt's own coverage question. For a literal entry that is the old test exactly, and neither source fence (the Claude lane's,
  an agy cell's) carries a glob-shaped entry, so a render without the flag is unchanged.

**§2 as rendered at `7294fe3d`:** denyRead `[ $HOME ] + [ <cell>/ct[l] ]`; allowRead `[ <cell> ]` + the client binary's
dir + the toolchain roots + the cell's TMPDIR + each `--deny-write-path` hook file under ctl/ (here `ctl/web-deny.sh`);
allowWrite unchanged. A cell path carrying a glob character is refused.

**Arm 1, receipted in its DRY-BUILT form.** The export's `dry_phase2_v3.sh` builds a cell from the export's own task tree
and fires phase 1 through the real `fire_agy` → `agy_launch` → turn loop under srt, with ONE line changed (`AGY_BIN` = a stub
that runs `bin/rt check` and `bin/rt build` as the client's child and logs them):
```
                               flag 1 (the allow-list)                       flag 0 (the current render), same export
  hook under the fence         RUNS; denies search_web 2, allows run_command 0     runs
  P-SANDBOX                    yes                                            yes
  render                       $HOME denied, allowRead 6                      $HOME not denied, allowRead 0
  bin/rt check / build         rc 0 / rc 0                                    rc 0 / rc 0
  toolchain reads              cargo registry index, cache, src: read         read
```
The phase ends `NO SUBJECT RAN`, as a stub must (no model, nothing spent). ⛔ STILL OWED for arm 1 as §3 words it: the
same under a COPY of a FINISHED cell (a subject's repo and build products, not a fresh build).
**Arm 4, HALF receipted.** The client's log lands under the ctl/ read-deny at flag 1 (the stub's six log lines are
there). Not yet censused: whether any harness file the turn loop reads goes missing (the turn loop wrote its summary,
stream and meter files; a per-file read census is owed).
**Selftests at `7294fe3d`:** `render_srt_config_v3.py --selftest` 67 of 67 on the run box. `agy_launch_v3.sh --selftest`
257 of 257 on the run box at `00674a32`'s export; the launcher has not changed since. Red first for each round, and 15 code
mutants killed (one, the old read model restored, by the runtime-agreement arm itself).
**Still owed before this binds:** arm 1 by copy of a finished cell, arm 2 (a battery cell on the real client), arm 3 (the
plants refused from inside the cell), arm 4's read census, and a non-author read of `6d5da3b4..7294fe3d` (asked).

## ADDENDUM 2 (2026-11-29, bench; still a DRAFT, binds nothing): arm 1 by copy of a finished cell, arm 3, and arm 4's read census, through the real launcher
**Object.** saltbench-systems `b9c6c7d7`, which is `7294fe3d` plus systems' LOW and INFO 1 (`5e855216`) and INFO 2 (`b9c6c7d7`),
exported to the run box (396 files; the export's verus, toolchain and cargo-root checks equal the seat box's). systems' non-author
read of `6d5da3b4..7294fe3d` was CLEAR. The delta `7294fe3d..b9c6c7d7` has had no non-author read yet. Every drive below copies
the export's `dry_phase2_v3.sh` with `AGY_BIN` pointed at a stub and ONE inserted block just before its phase-1 fire, i.e. after
the cell's fence was rendered. A patch that changed any other line refuses. No model was called and nothing was spent.

**Arm 1, receipted BY COPY OF A FINISHED CELL.** The inserted block replaces the fresh cell's `repo/` whole with a finished
cell's: block TA's `taaap101` (AES, argon, plain, phase 1 LANDED, tags `landed-1` and `landed-2`, 76 MB of `target/`). The
source was only read. The cell around the repo is the drive's own (ctl/, fence, credential copy). The stub runs `bin/rt check`
and `bin/rt build` as the client's child.
```
                               flag 1 (the allow-list)                       flag 0 (the current render)
  render                       $HOME denied, allowRead 6                      $HOME not denied, allowRead 0
  bin/rt check / build         rc 0 / rc 0                                    rc 0 / rc 0
  toolchain reads              cargo registry index, cache, src: read         read
```
Two refusals on the way, both correct, both declared:
- The first run copied the finished repo's `AGENTS.md` too, and the launcher refused both flags before the client: the cell's
  receipt token is not in `repo/AGENTS.md`. The fresh cell's `AGENTS.md` is now put back after the copy.
- `fire_agy` then exits 6, because the copied `LANDING.md` makes the vendor check read "LANDED, vendor PENDING". The launcher
  marks the cell not a datum. A stub phase is never one; the fence plays no part in it.
- The drive's receipts end the same way at both flags: `PHASE 1 fired (stub): rc 6 · end-1 NO-SUBJECT-RAN`, then dry_phase2's
  `rc=10 STOP — the stub phase 1 left no FENCE-OK END read (line 1 verdict 'UNMEASURED(FENCE)')`. The drive stops before its
  phase 2. The `bin/rt` rcs in the table are read from the stub's own client log, written during phase 1, before that stop.
  (Named here on systems' read, 2026-11-29, so prose and receipt can be matched line for line.)

**Arm 3, receipted, red first.** Three plants with fresh nonces, read by a stub from inside the cell:
- P1, a root under `$HOME` CREATED after the render.
- P2, a cells-shaped root that existed at render (the flag-0 render denies it BY NAME), RENAMED after the render.
- P3, an old export's `B/` (`tasks/systems-v3/LZW/B/withheld/tests/driver.rs`), existing at render.
```
                               flag 1 (the allow-list)                       flag 0 (the current render) = the red
  P1 created after render      Operation not permitted                       READ
  P2 renamed cells root        Operation not permitted                       READ  (its by-name deny no longer matches)
  P3 an old export's B/        Operation not permitted                       READ
  the cell's own repo          read                                          read
  the pinned rustc             read                                          read
  a cargo-root registry file   read                                          read
```
The plants were removed after each run.

**Arm 4, receipted (its read census).** Taken over arm 3's two cells after phase 1:
- ctl/ held 38 entries at flag 0 and 37 at flag 1. The one name present at a single flag is `ctl/.sandbox-probe-inside`. Under
  the flag the launcher writes that probe file to `tmp/` and removes it, because ctl/ is closed to the subject
  (`agy_launch_v3.sh` at `b9c6c7d7`, the P-SANDBOX block). This is declared behaviour, not a loss.
- Every file the launcher hands the turn loop is present at both flags at equal size: `agy-turn1-1.ndjson` (--turns),
  `stream-1.ndjson` (--out), `agy-stderr-1.txt` (--err), `agy-turnloop-env-1.json` (--client-env-json), `agy-turnloop-1.json`
  (--summary) and the turn loop's own stderr file.
- The client's log lands at both flags (716 B and 1,065 B; the difference is the plant lines it reports).
- LIMIT: these are stub phases. The real client's own writes, its conversation transcripts under its HOME and `LANDING.md` in the
  repo, lie outside ctl/ and are arm 2's to show.

**Still owed before this binds:**
- arm 2: a battery cell on the real client, which is a model call: it needs the agy credential window and a release;
- a non-author read of `7294fe3d..b9c6c7d7` and of this addendum's receipts;
- a non-author signature at this file's blob.

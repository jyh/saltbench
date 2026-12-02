# O109 Neon arm: the price receipts

Registration: `harness/systems-v3/AMENDMENT-O109-neon-arm-agy-2026-11-30.md`, §N5.

- `neon_price.py` prints the arm's price in cell wall from the argon column of record on the same problem and arm, reading
  `evidence/blockNCA-WCA-result-2026-11-24/cells.tsv` at a named ref with `git show` (never the working tree). No Neon wall has been
  measured; the figure is argon's.
- `neon_price.out` is its output at saltbench `42e731c6f60e`:
  `python3 -I neon_price.py --saltbench <clone> --ref 42e731c6f60e`. A second run at the same ref compared EQUAL with `cmp`.
- `neon_price_selftest.out` is `neon_price.py --selftest`: 5 of 5 arms. Five one-line code mutants were each run against it and each
  failed it: UNREAD read as 0 (arm 2), mean for median (arm 1, whose fixture is asymmetric for that reason), the both-walls guard removed
  (a traceback, not a named arm), the no-argon-row refusal removed (arm 3), the discard count removed (arm 5).

## `tncn/` — T-NCN's receipts (ADDENDUM 2)
Each file is copied from where it was written; `SHA256-16.txt` lists every tracked file's sha256/16. **The substitution, declared rather
than silent:** seven receipts carry a path into the private harness tree, the lead's scratch dir or the run box's host name, which
this tree's gates forbid (`scripts/check_private_paths.py`, `scripts/check_infra_names.py`), so each was derived ONCE from its
as-written bytes through a seven-rule `sed -E` substitution before it was tracked, stated here in words because the rules themselves
are instances of what they remove:

    <home>/<the harness tree's worktree dir>/<its release worktree's name prefix>-   -> <THE HAND'S CLEAN RELEASE WORKTREE>-
    $HOME/<the same, as a script writes it>-                                         -> <THE HAND'S CLEAN RELEASE WORKTREE>-
    <home>/<the release export's directory-name prefix>-                             -> <THE RELEASE EXPORT>-
    <the same, relative to the home dir>-                                            -> <THE RELEASE EXPORT>-
    <the run box's host name>                                                        -> <the run box>
    <home>/<the worktree dir>/<anything up to a space>                               -> <THE HAND'S CLEAN RELEASE WORKTREE, a path cut short ...>
    <the lead's session scratch dir>/<anything up to a space>                         -> <THE LEAD'S SCRATCH DIR>

The last two rules were added on 2026-12-01 after kent's read of the first public head, which found one receipt line still carrying
a worktree path that the harvest's 200-column cut had split, so rules 1 and 2 did not match it and the paths gate read the cut name as
clean; that head was amended and force-pushed (the exposure window is declared on the PR). A residue check with needles wider than
the gate's (any home project path, any scratch path, the harness tree's name cut at any length) reads 0 over every file here.

`SUBSTITUTED.tsv` lists each one's sha256/16 AS WRITTEN (the figure posted on the bus) beside the tracked copy's. The other files are
byte for byte, and each equals the figure posted with it. LIMIT: a reader can check the as-written hashes only against the bus.
- The lead's, read-only, run as files on the run box: `item9_reads.sh` → `item9-FIRE-reads-2026-12-01T0038Z.out` (§N3 item 9 (ii) and
  (iii), never invoking the client); `tread_ncn.sh` → `TNCN-READ-ncnlbns101-2026-12-01T0200Z.out` (§N4 (a)–(c), end kinds, turns), with its
  control on argon `ncaaeap01` (`tread_ncn-control-argon-ncaaeap01.out`) and its positive control on a synthetic Neon cell
  (`tread_ncn_posctl.sh` → `tread_ncn-positive-control.out`); `tncn_web_both.sh` → `tncn_web_both-ncnlbns101.out` (the web read on BOTH
  brains: the aside moves phase 1's `.agyhome/` to `_aside/<id>/phase1/`); `tncn_gate_wait.sh` → `tncn_gate_wait-ncnlbns101.out` (the
  §M3 fault gate whole, and the widen log's credential-window wait line; the log's token-fingerprint lines are not printed);
  `tncn_cut_turns.sh` → `tncn_cut_turns-ncnlbns101.out` (cut turns per phase by the NCA table's rule, both stderr files).
- The hand's: `ncn-harvest.sh` → `tncn-harvest.out` (the score from the release tree, the G baseline on landed-1, the at-P1 reading,
  the ctl census) and the score file `cells-ncn-luby-neon-salt-r1.p2.score.txt`; the pool before and after (`pool-before-tncn.out`,
  `pool-after-tncn.out`, percent REMAINING by the instrument's own header); the chain's `chain.log` and the supervisor's `ledger.tsv`.

## `luby/` — Luby's other five Neon cells, the pause, and §N5 (f)'s re-cut (ADDENDUM 3, 2026-12-01)
Every file is copied from where it was written; `SHA256-16.txt` lists each tracked file's sha256/16. Twelve receipts carry a path into
the private harness tree or the release export, and each was derived ONCE through ADDENDUM 2's seven rules (the same rule file, stated
in words above); `SUBSTITUTED.tsv` lists each one's sha256/16 as written beside the tracked copy's. The rest are byte for byte.
- The hand's (copied from its receipt set, whose own hash list read 21 of 21 EQUAL when recomputed by the lead): the five score files
  `cells-ncn-luby-neon-{plain-r1,plain-r2,plain-r3,salt-r2,salt-r3}.p2.score.txt`; `ncnluby-harvest-run.sh` → `ncnluby-harvest.out`
  (score from the release tree, the G baseline on landed-1, the at-P1 reading, web per phase on both brains, the ctl census) and its
  `ncnluby-harvest.rc`; the chain (`chain.log`, `CHAIN-END`, `NCN-luby.tsv`) and each cell's supervisor output (`c1.sup.out`..`c5.sup.out`);
  `luby-walls.tsv` and `luby-credwait-lines.txt` (lane walls and credential-window waits); the pool before and after
  (`pool-before-luby.out`, `pool-after-luby.out`) and `usage-at-dispatch-per-cell.txt`.
- The six chain supervisors' ledgers, `ledgers/tncn-c1/ledger.tsv` and `ledgers/ncnluby-c1/ledger.tsv`..`ledgers/ncnluby-c5/ledger.tsv`:
  the re-cut's lane input, kept in their chain directories because `neon_recut.py` keys each chain by its ledger's directory name
  (kent's read of #502: flattened, the tool counted the gap between the two chains).
- The lead's: `neon_luby_walls.sh` (read-only, run as a file on the run box) → `neon_luby_walls.tsv` (each cell's phase-1 and phase-2
  turn-loop walls, phase 1 read where the aside set it); `../recut/neon_recut.py` over those → `neon_recut.out`, run as `recut.sh` from the
  repo root (its output equals `neon_recut.out` byte for byte).

## `pause/` — the driver box's reboot between block cells 10 and 11 (ADDENDUM 4)
The block's chain `ncnblk` was stopped at its cell boundary for an operating-system update of the box the chain supervisor runs on (the
driver box). The cells themselves run on the run box, which did not restart and installed no Apple-package update across the pause
(`env_receipts.out`, below). The block's remaining 21 cells were relaunched as chain `ncnblkb`. Every file is copied from where it was written, and
`SHA256-16.txt` lists each tracked file's sha256/16. Four receipts carry the driver box's host name (`ncnblk-chain.log` also carries
the release export's path), and `ncnblkb-chain.log` carries the export's path only. Each of the five was derived ONCE through
ADDENDUM 2's seven rules plus an eighth, stated in words like the others: `<the driver box's host name>` → `<the driver box>`. `SUBSTITUTED.tsv` lists each one's
sha256/16 as written beside the tracked copy's; the rest are byte for byte. The substitution is mechanical, which is why
`PAUSE-REBOOT.txt` reads "the `<the driver box>`-reboot" on line 1 and keys one row `<the driver box>_lane_processes_after`. The
`/Users/jyh/.fleet/…` paths in `ncnblk-chain.log` and `ncnblk-CHAIN-END` are RETAINED: the seven rules do not cover them, and the
same prefix is already on main (e.g. `luby/c1.sup.out`). The `uname` rows in `PAUSE-REBOOT.txt` keep the kernel's build string,
`RELEASE_ARM64_T6041` included, on purpose: it is the OS reading, and it names a chip family, not a machine.
- The hand's: `ncnblk-STOP` (the stop file, written 20:15:37Z while cell 10 ran), `ncnblk-CHAIN-END` (`rc=30 … STOPPED before cell 11 …
  fired=10 expected=31`), `ncnblk-chain.log` (block cells 1–10, final), `PAUSE-REBOOT.txt` (the gap's start and end stamps, its length,
  and the driver box's `sw_vers`, `uname` and `kern.boottime` before and after), and the three manifests: `NCN-block.tsv` (31 cells),
  `NCN-block-c11on.tsv` (the relaunch's 21) and `NCN-block-c11on.MAP.tsv` (`ncnblkb-c<k>` → block cell `<k+10>`). Also
  `ncnblkb-chain.log`, the relaunch chain's log as the check first read it at 00:19:03Z: its first 4 lines. As written they are 658
  bytes (`815ac5e922838b65`, the INPUT hash `pause_slice_check.out` records). The tracked copy is 624 bytes (`9e1e1075ad5e3aea`), its
  export path substituted (`SUBSTITUTED.tsv`). v2 (01:42:58Z) read that same 658-byte prefix copy, not the live log, which is why its
  INPUT hash equals the first read's. The chain appends to the live log.
- The lead's: `pause_slice_check.sh` (read-only, run as a file on the driver box) → `pause_slice_check.out`. It reads the lead's CONCUR
  (bus offset 119,088,187, the post's first byte; 119,088,186 is the pre-append offset its anchor prints). That CONCUR set four
  conditions. C1 covers condition 1: the stopped chain ended rc=30, STOPPED before cell 11, with 10 of 31 fired; no cell 11 fired, so
  the condition's "runs to its end" was never exercised. C2 and C3 cover condition 2. C2: the relaunch manifest equals the block
  manifest's header plus lines 12–32 byte for byte, and a red control (line 12 dropped) must compare unequal; it holds 21 rows and its
  MAP 21, and the last MAP row is T-WCN. C3: model, release export, client pin, persistence probe and probe end are each equal across
  the two START lines, the lines are equal once stamp and manifest name are removed, and both chains log the same supervisor blob. C4
  covers condition 3 and the record condition 4 asks for. The gap's start equals the CHAIN-END stamp, its end equals the relaunch's
  START, and its seconds equal end − start. The record carries both OS readings and they DIFFER. The boot after falls inside the gap and
  the boot before precedes it. Every guard prints its own FAIL line. One FAIL line, C3's absent-START line
  (`pause_slice_check.sh:50`), quotes whichever START line is present, whole, and on as-written inputs that line carries the export path: the
  header's "never a path" holds for every PASS line and every other FAIL line. The checker is not edited for it, because its blob is
  what the mutant and re-run receipts hash.
  `pause_slice_check_mutants.sh` → `pause_slice_check_mutants.out`: 29 mutants, 28 of one input on a scratch copy and one of the checker's
  red-control branch. Each exits 1 AND prints its own guard's FAIL text: 29 of 29. `rerun_on_committed.sh` → `rerun_on_committed.out`
  runs both on the COMMITTED copies here. Every PASS/FAIL line equals the as-written run's; the INPUT hashes differ only for the
  substituted files, as `SUBSTITUTED.tsv` maps them.
  This is v2. v1 (commit 36f2c2c) judged two guards (a short MAP, a missing OS reading) only by the closing VERDICT. It asserted no OS
  CHANGE: a record with the same OS before and after read VERDICT PASS under v1 (rc 0), and v2 refuses it (rc 1). It also needed the
  uncommitted relaunch log.
- The lead's, on the OS update itself: the withheld suite is run ON THE DRIVER BOX (the release scorer, `score_wave_v3.sh`, copies each
  cell's `solution.rs` from the run box and runs `B/run_tests.sh` locally), so the driver box's OS is an input to every block score. Luby's
  six cells (T-NCN and ADDENDUM 3) are the only Neon cells scored before the update. No cell of the block had been scored when the lead
  read it (its supervisor directories held no score file, and the per-problem light reads do no scoring).
  `rescore_luby_after_reboot.sh` → `rescore_luby_after_reboot.out` re-scores those six with the same release scorer tree and the same
  invocation as the hand's harvest, into a scratch directory. For each cell it prints the pre-update file's sha256/16 AS WRITTEN (the
  `luby/` and `tncn/` `SUBSTITUTED.tsv` map it to the tracked copy) beside the post-update file's, the `cmp` verdict and the cell's own
  score row. Three runs on 2026-12-02 give 18 of 18 files BYTE-EQUAL to the files written before the update. Run 1 (00:21:36Z) kept its
  six files and no stdout. Run 2 (00:22:48Z) is v1's `.out`, committed at 36f2c2c in this PR's history; run 3's PRIOR RUN rows
  carry its six files' hashes. Run 3 (01:41:00Z, this `.out`) hashes runs 1 and 2 in its
  PRIOR RUN rows. Its red control is an arm of the script: `TESTS 19/19` → `18/19` in a scratch copy reads DIFFERENT under both
  comparators. v1's row comparator also matched the table header, so its SAME lines echoed the header and no count. v1 also did not
  parse as committed: its two placeholders sat in shell assignments. v2 takes those inputs from the environment and parses as written.
- The scorer's compiler and linker, `env_receipts.sh` → `env_receipts.out` (both boxes, read-only). As seen from the driver box's shell
  (`xcode-select -p`, `xcrun -f ld`; the scorer's own PATH and DEVELOPER_DIR were not read), they come from Xcode.app, not from the
  Command Line Tools package: Xcode 27.2 (27B52), `ld-27106.1`, ld sha256/16 `7f7041b1bb30e5e6`, mtime
  2026-10-20T02:11:13Z, SDK 27.2 from Xcode (`SDKSettings.json` mtime 2026-10-03). v1 rested "the linker did not move" on the CLT
  package's install-time, which is the wrong package. No pre-update hash of the linker exists. Its receipts are its mtime, which
  predates the update, and the driver box's install history: the update installed `macOS 27.2.1` (00:09:50Z) and `RosettaUpdateAuto`
  (00:10:01Z), and no Xcode or CLT row. On the run box, `kern.boottime` 1793329035 (2026-10-30T02:57:15Z) predates the pause,
  `sw_vers` reads 27.2 (26B123), and its install history has no row after 2026-11-29.
- LIMIT: six passing cells of ONE problem, every one at the suite's ceiling (TESTS 19/19, REGRESSIONS 0/12, CLAUSE_TESTS 0/7). They cannot
  show an update's effect on a failing or borderline cell. The block's own cells will be scored after the update. So, if the driver box
  does not update again before scoring ends, the scorer runs on one OS for every Neon cell except Luby's six, and those six read the
  same on both. WRONG IF a block cell is scored on a box other than the driver box, the driver box updates again before scoring ends,
  or a post-update re-score of any cell scored before the update differs from its first score. Nothing records the driver box's
  environment at scoring yet: `score_wave_v3.sh` and the harvest do not. The lead WILL run `pause/env_receipts.sh` on the driver box
  before the block's first score and after its last, and commit both outputs (their `sw_vers`, `kern.boottime` and `ld -v` lines among
  them) beside the score files. The RESULT reads them against `PAUSE-REBOOT.txt`'s after-readings; that record is what lets the WRONG
  IF's second arm fire.
- How the gap stays out of lane pace: `recut/neon_recut.py` (in this evidence directory) keys each chain by its ledger's directory name
  (kent's read of #502, `neon_recut.py:52`), so a re-cut over `ncnblk-c<N>` and `ncnblkb-c<N>` ledgers in their own chain directories
  does not take the gap as a between-cell gap. The block's own ledgers are not in this PR; the RESULT's re-cut is where that is
  measured.
- Two pointers this section supersedes: commit 0accbb0's message says the ADDENDUM text lands with T-WCN's read (it landed in 36f2c2c,
  before it). `ncnblk-chain.log`'s cell 6 "phase2 NONE … NOTED" waits on ADDENDUM 5, which is written at T-WCN and does not exist yet.

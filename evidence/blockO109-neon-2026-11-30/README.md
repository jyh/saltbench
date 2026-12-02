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
driver box; the cells themselves run on the run box, which did not restart), and the block's remaining 21 cells were relaunched as
chain `ncnblkb`. Every file is copied from where it was written; `SHA256-16.txt` lists each tracked file's sha256/16. Four receipts carry
the driver box's host name (and one of them, `ncnblk-chain.log`, the release export's path too), and the lead's replay script carries the
run box's host name and the release worktree's path, so each of the five was derived ONCE through ADDENDUM 2's seven rules plus an eighth,
stated in words like the others: `<the driver box's host name>` → `<the driver box>`. `SUBSTITUTED.tsv` lists each
one's sha256/16 as written beside the tracked copy's; the rest are byte for byte.
- The hand's: `ncnblk-STOP` (the stop file, written 20:15:37Z while cell 10 ran), `ncnblk-CHAIN-END` (`rc=30 … STOPPED before cell 11 …
  fired=10 expected=31`), `ncnblk-chain.log` (block cells 1–10, final), `PAUSE-REBOOT.txt` (the gap's start and end stamps, its length,
  and the driver box's `sw_vers`, `uname` and `kern.boottime` before and after), and the three manifests: `NCN-block.tsv` (31 cells),
  `NCN-block-c11on.tsv` (the relaunch's 21) and `NCN-block-c11on.MAP.tsv` (`ncnblkb-c<k>` → block cell `<k+10>`).
- The lead's: `pause_slice_check.sh` (read-only, run as a file on the driver box over the hand's run directory) → `pause_slice_check.out`.
  It checks the lead's four conditions as four arms: C1 the stopped chain ended before cell 11 with 10 of 31 fired; C2 the relaunch
  manifest equals the block manifest's header plus lines 12–32 byte for byte, with a red control (line 12 dropped) that must compare
  unequal; C3 the two chains' START lines are equal once stamp and manifest name are removed (model, release export, client pin,
  persistence probe, probe end) and both log the same supervisor blob; C4 the gap's start equals the CHAIN-END stamp, its end equals the
  relaunch's START stamp, its seconds equal end − start, and the record carries both OS readings. `pause_slice_check_mutants.sh` →
  `pause_slice_check_mutants.out`: fourteen one-change mutants of the real inputs, each on a scratch copy, each must exit 1 on its own arm;
  14 of 14 do. The relaunch chain's `chain.log` is still growing when the check runs, so its INPUT hash is of the `READ AT` moment only.
- The lead's, on the OS update itself: the withheld suite is run ON THE DRIVER BOX (the release scorer, `score_wave_v3.sh`, copies each
  cell's `solution.rs` from the run box and runs `B/run_tests.sh` locally), so the driver box's OS is an input to every block score. Luby's
  six cells (T-NCN and ADDENDUM 3) are the only Neon cells scored before the update; no cell of the block has been scored (its supervisor
  directories hold no score file, and the per-problem light reads do no scoring).
  `rescore_luby_after_reboot.sh` → `rescore_luby_after_reboot.out` re-scores those six after the update with the same release scorer tree
  and the same invocation as the hand's harvest, into a scratch directory: 6 of 6 score files are BYTE-EQUAL to the files written before
  the update (two runs, 00:21:36Z and 00:22:48Z on 2026-12-02; the first run's boottime line printed the microsecond field, a slip in
  the script, fixed before the second). It records the pinned rustc and cargo (1.88.0), the system `cc` and `ld`, the SDK, and the
  Command Line Tools package, whose install-time (1788995065, 2026-09-09) predates the update: the linker did not move. Its comparator
  was red-controlled on a copy (`TESTS 19/19` → `18/19` reads unequal). On the run box it made only the scorer's own reads (`ssh test -e`,
  `git rev-parse`, `scp` from the cell), no build, client or G baseline. LIMIT: one problem's suite; every score in this block is taken
  after the update, so across the arm the scorer's host is one OS for all cells but Luby's six, and those six read the same on both.
- How the gap stays out of lane pace: `../recut/neon_recut.py` keys each chain by its ledger's directory name (kent's read of #502), so a
  re-cut over `ncnblk-c<N>` and `ncnblkb-c<N>` ledgers in their own chain directories never takes the gap as a between-cell gap.

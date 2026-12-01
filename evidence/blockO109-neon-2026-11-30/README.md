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

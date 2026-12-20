# O109 Neon arm: §N5 (f)'s price re-cut, the tool (written before the first problem's six cells all landed)

§N5 (f): "The first problem's cells re-cut the estimate before the rest fire (NC §C5's form)." These are the instruments; the re-cut
itself, run at the pause after Luby's six cells, is recorded with its output in a later addendum.
- `neon_luby_walls.sh <problem>`: read-only, run as a file on the run box. One row per fresh Neon root of the problem: end markers and
  the two turn-loop walls (phase 1's read where the aside set it). An unreadable value prints UNREAD, never 0.
- `neon_recut.py`: joins those walls, the chain supervisors' ledgers (FIRE, CONDITION-CLEAN), argon's price (`../neon_price.out`) and
  two pool readings. It prints the Neon/argon wall ratio per arm, the lane pace (gaps read only within one chain), two projections for
  the remaining cells (A: argon's price x the arm's ratio, NCN and WCN; B: lane pace x cells), and the pool at the window's reset against
  §N0 row 7's stop. Every rule is printed beside its figure; neither projection is a Neon measurement of another problem.
- `neon_recut_selftest.out`: `--selftest`, 7 arms. `recut_mut.py` → `recut_mut.out`: six one-rule mutants (UNREAD as 0, mean for
  median, the gap dropped, the pool denominator, a gap across chains, WCN dropped from A), each KILLED by the selftest.
- Driven once, dry, on two finished cells (T-NCN and Luby plain#1) before the pause: it ran end to end, rc 0. That run found the
  cross-chain gap and the NCN-only projection, both fixed and each now armed.

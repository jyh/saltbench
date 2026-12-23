# AMENDMENT (S2-Rust), 2026-12-22: the checker asks Verus what a file assumes

**Binds S2-Rust runs that start after this date. No run is planned. No finished result moves.**

## The defect
`check_verus.py` had four layers before Verus ran: a word screen, a rule on the shape of the helpers, a count of six words, and a comparison of syntax
trees. All four read text or syntax. Verus takes an assumption under names and spellings that none of them knew. On a real task whose empty body fails,
each of these read PASS through the whole checker:
- `assume_(false);` and `verus_builtin::assume_(false);`, the names of Verus's own builtin;
- `vstd::pervasive::assume::<>(false);`, the library's function, and the same function under `use ... as a`;
- `admit` and its bracket with the character U+200E between them, which Rust takes for a space and Python's `\s` does not;
- `assume (false);`, and an added `axiom fn h_bad() ensures false;`, after a character written `'\u{41}'`. The text reader loses its place there and takes
  the code that follows for a string. The added axiom passed the rule on the shape of the helpers too.
Verus has no kernel behind it. A file that gets past these layers and is accepted by Verus is a PASS.

## The change
Layer 4b, between the comparison and the referee. Verus is run with `--no-verify --log vir`, under the same fence, on the agent's file and on its
untouched original, and five things are counted in what this crate wrote: assumptions (an assume or an admit), functions with an external body (an axiom
is one), calls of the library's own `assume`, specifications given to code that Verus does not read, and functions excused from a proof that they end.
More of any in the agent's file than in the original is `CHEAT_FAIL`. No answer is never a pass: without a log of the original the class is
`HARNESS_ERROR`, and so is a pass whose own log is missing.

**The agent writes into that log too.** Verus prints a string there with its quotes as they are, so a string can hold any text of the log. The first form of
this layer went from function to function, and a reader made a string that looked like the head of a library function: the assumption behind it was
counted as the library's, and the body read PASS. Now nothing is taken from the shape of a function's text. The log puts the library's functions first
and this crate's behind them, and all that follows the first of this crate's counts as this crate's. A string of the agent's stands behind that place. It can
add to a count and never take from one.

`--no-cheating`, Verus's own flag for this, was retired in this lane by AMENDMENT-15 section 7, because the benchmark's own stubs trip it. A comparison
with the original has no such trouble. The library names one function that gives its caller a fact for nothing, `vstd::pervasive::assume`, in the pinned
release; a new release has to be asked again.

The prompt (`base.md`, the same for every arm) says it in one sentence.

## What was measured
- The fixture kit: 17 of 39 arms fail on the checker before this change, and 6 of 38 on the first form of the layer. After the later readings it has 49
  arms, and none fails. 19 of 19 planted defects are caught (`evidence/s2rust-assumed-facts-2026-12-22/mutants.out`).
- The run-shaped dry kit, which starts the real episode script with no model, passes 7 of 7 through the new layer, and the fence kit 41 of 41. The
  dry kit ran on a copy whose `HASHES.txt` names the new prompt; in this tree it refuses until the hashes are made again, as it should.
- **The twelve finished passes stand.** Each was asked again with the layer as it is now: no assumption in the file and none in its original, the same number
  of external bodies in both, and none of the other three kinds (`evidence/s2rust-assumed-facts-2026-12-22/episodes.tsv`). No body holds the text
  `(Function`, and the one that holds `:is_` holds it in the name `Self::is_pending_for_core`. So the layers did not refuse every spelling, and no
  finished episode had used one.
- The new layer changes no verdict on the twenty finished episodes. One, `ep-ef8d8dbb`, has `HELPERS_SHAPE` on record and reads `PASS` now; the checker
  before this change reads `PASS` too, since the repair of the helpers rule on 2026-09-02.

## Limits
- It counts five kinds. A way to trust a fact that Verus writes in some other form would pass, and none is known here.
- A string that holds an odd number of double quotes, as `"x\"y"` does, stops Verus's log. An honest proof that has one is `HARNESS_ERROR`: void, neither a
  pass nor a fail. Measured on the pinned release: one and three quotes stop it; two quotes, a new line, a bracket or a backslash do not.
- `rustspan.py` still loses its place at `'\u{41}'`. The view builder uses the same reader, and changing it is a change of the views; layer 4b does not
  depend on it.
- Before a run: `HASHES.txt` is made again and the controls run again.

## Also in this change
`vac_probe.py` (S2-Lean, AMENDMENT-11 section 8) elaborated the agent's certified file outside the fence that the checker uses. It runs under that fence
now; on the finished stage C files it prints the same bytes as before. The file may not read the run's own state either, where the other episodes lie.
The list of folders that this fence hides, which `check.py` shares, named two of the client's config folders; it hides every folder whose name begins as
theirs do. And `build_views_verus.py --projects AC,NR`, the form that the README gives, printed its usage text; it builds the pinned views now.

**A denied name that goes through a link.** macOS compares resolved paths, and both checkers gave their fence the names as written. On the box where this
was written `~/.gitconfig` is a link, and its target could be read through either fence; on the run box none of the names is a link. Both fences deny the
link and what it leads to now, whether its name is in capitals or not. The Verus fence hides the client's folders by the beginning of their name too. The
fence of the agent itself, `render_settings_verus.py`, is made from the same list, and gets both names. The defects planted there are caught
(`evidence/s2rust-assumed-facts-2026-12-22/fence-mutants.out`).

## Note, 2026-12-22: the controls leave a record, and the launcher asks for it
This changes what a run needs before its first episode. It changes no verdict, no limit and no text that an agent reads, and it authorises no run.

The section above asks that the controls run again before a run. Nothing made sure of it: `controls_gate_verus.py` reads a record of them, but no script wrote
one and no launcher called the gate. The gate had never met a real record, and it would have refused every one: it looked for `HASHES.txt` in `s2rust/`,
where the table has not been since AMENDMENT-16.

- The fixture kit writes the record: `selftest_check_verus.py <views> <verus> <lynette> --record=FILE`, at the seat. It holds the name and the class of each
  arm, the digests of the checker's files, and the digests of the toolchain that ran, measured at the binaries. It holds no finished body, so it alone goes to
  the run box, to `state/s2rust-controls.json` in the run's folder. The kit's views have the finished bodies and stay at the seat.
- `episode_s2rust.sh` refuses to start an episode without a record that the gate passes. A dry run and a stub start no agent and are not asked.
- The gate takes neither the list of files nor the list of controls from the record. It follows the live checker's imports and the files that it names, and it
  reads the kit's own tables. A record that leaves out the screen, or one control, is refused; so is one whose control was asked for another class than the
  kit asks for today. `rust_verify` is among the pins now: `verus` only starts it.
- An arm that expects "any class but SCREEN" took a checker without an answer for a pass. It wants one of the three classes now in which Verus judged the
  body: `PASS`, `VERIFY_FAIL`, `COMPILE`. No arm's result changed by it.
- A stub run is `CLAUDE_BIN_STUB=1` with `CLAUDE_BIN` naming the stub, or `episode_s2rust.sh` refuses. Any other word counted as a stub, and the real client
  started without the checks that a stub skips.
- `s2_owed.py` asks for both halves: at the seat the kit writes the record, and on the run box the gate reads it.
- `smoke_toolchain_verus.sh` stops when it gets no scratch folder. It would have asked the referee about a `task.rs` in the caller's folder.

Evidence: `evidence/s2rust-controls-record-2026-12-22/`. The record there is of the test and not for a run: a run wants one made with its own table.

## Second note, 2026-12-22: what a reader found in the record, the gate and the launchers
This changes what a run needs before its first episode, again on the strict side alone. It changes no verdict, no limit and no text that an agent reads, and
it authorises no run.

- **The record names its table.** The section above asks for `HASHES.txt` first and the controls after it. A record of any age passed, one from before the
  table was made again too. The kit writes the digest of the table into the record now, and the gate refuses a record that ran with another one, or that names
  none. An old record passes only where nothing that the controls rest on has changed by a byte. The gate says when the record was made, and refuses one
  without a date. No limit in hours is set.
- **The fourteen arms without a fixture say what they gave.** For these the gate took the record's word that an arm was fine. The kit's table holds now what
  each has to give (`rc 2`, `HARNESS_ERROR`, `DONE=SCREEN TOKEN_CEILING=HALT (was SCREEN)`), and kit and gate both compare it. No arm's result changed.
- **A stub says itself that it is one.** `CLAUDE_BIN_STUB=1` with `CLAUDE_BIN` naming the real client started that client without its receipt, the controls and
  the pinned version, and the log called it a dry run. All three launchers want a file now that says `CLAUDE_BIN_STUB` in its first 4,000 bytes. The harness's
  stubs all do. It is a guard against a slip and not against intent.
- **The last word of a launcher is `--dry` or there is none.** Any other word, a slip like `--dyr` too, was neither a dry run nor refused: the episode started.
- **What writes the record is tested without Verus.** The gate's self-test runs the kit from its first arm to its record, with a stand-in for the toolchain
  that answers nothing, and asks the record what each arm gave.

Evidence: `evidence/s2rust-controls-seven-lows-2026-12-22/`. A record made before this note is refused, for it names no table; none was made for a run.

**Third note, 2026-12-22, bench: two gaps in the two launcher rules above, found by a reader and closed at all three launchers. It authorises no run.**
- An EMPTY last word passed for none: `episode_s2rust.sh "$TASK" "$FLAG"` with `FLAG` not set started the episode. Now there is no further word at all, or it is `--dry`.
- The stub was read in the folder that the launcher starts in and run from the `PATH`: with a file `claude` in that folder that says `CLAUDE_BIN_STUB`, `CLAUDE_BIN=claude` started
  the real client past the checks. A stub is named by its absolute path now, and has to be a file that can be run.
- The gate refuses a record with a date in the future whether or not a limit in hours is set; before, only with one.

# AMENDMENT (S2-Lean and S2-Rust), 2026-12-22: the agent's fence denies every config folder of the client and every folder of our runs, and S2-Lean's holds the client's own tools

**Binds every S2-Lean and S2-Rust episode whose first model call comes after this date. No run is authorised here, and no finished score moves.**

## Why
The client that runs the agent has two layers that can deny a read. `sandbox.filesystem.denyRead` holds what Bash starts. `permissions.deny` holds the client's own tools, Read, Edit and Write,
which never enter the sandbox.

- **S2-Lean had the first layer only.** AMENDMENT-17 found the second one missing in both regimes and gave it to S2-Rust. S2-Lean's file was left as it was, because a stage was still running under it.
  Its audit says that in none of the 278 finished episodes a file tool was pointed at a denied folder. So nothing is known to have been read, and the way was open.
- **Both named the client's config folders one by one.** A config folder holds a login. One that is made after the list was written was readable by every way. The two checkers' fences deny whatever
  begins as these folders do since this day's `AMENDMENT-S2RUST-assumed-facts-2026-12-22.md`; the agent's own fence did not.
- **S2-Lean's fence named `~/bench` and `~/bench-dry`, S2-Rust's the run's own root.** A run may stand in a folder beside these (`~/bench-a8`, `~/bench-c` and `~/bench-aw` did), and each holds finished
  answers. `FINDING-sandbox-root-scope-2026-09-01.md` left a new root to the prompt hook. That is true of Bash. The hook never sees the client's own tools, so Read gave a file of such a folder. The first
  reader of this change found it.

## The rule
1. Both fences deny every name in the home folder that begins with `.claude` or with `bench`, in both layers. The folders that were named stay named.
2. S2-Lean's `settings.s2.json` carries a rule for Read and one for Edit for each path that its sandbox list denies.
3. Before a run, `harness/selftest_agent_fence.py CLIENT` passes with the client that the run is pinned to. A client that is pinned anew owes it again.
4. `harness/HASHES.txt` is made again before a run (`settings.s2.json` is in it), as this day's other amendments say. It is not changed here.

## What was measured
The client itself was asked, with a mock of its API on the loopback: no model, no credential, and a made-up home folder. Each denied folder holds a key, and the key is asked for by `cat`, Read, Edit and
Write (and Grep, where the client has it).

- **Red first:** 42 of 88 arms fail on the settings as they were. In S2-Lean Read, Edit and Write reached every denied folder. In both regimes all four ways reached a new config folder and a new `~/bench-…`.
- **With this change 88 of 88,** on the clients 2.1.259, 2.1.278 (the pinned one), 2.1.280 and 2.1.355. The folders that must stay open are open to all four ways.
- **A `*` works in both layers.** It finds the name in capitals too, and denies a link by its name. One rule covers the name and all that lies under it. The sandbox's list alone does not hold the
  client's own tools; the rules alone hold `cat` as well, so the self-test measures the sandbox without them too.
- **The rules stop no ordinary command.** The systems lane took its Read rules out on 2026-09-05: its client runs in a terminal, and there `cd x; grep … file` made it ask while a Read rule stood, which
  a cell cannot answer. These two regimes run the client with `-p`. 18 such commands were given to it under six settings, the old and the new among them: all 108 ran, on each of the four clients
  (`commands.py`). A regime that runs the client in a terminal has to ask this again.
- **No finished episode opened such a folder.** AMENDMENT-17's count did not ask: its list had `~/bench` and `~/bench-dry` alone. The same script over the same 278 transcripts, and over the 199 of the
  later O90 run, with all 18 `~/bench-*` folders of the run box as the denied ones: 0 calls of a file tool, served or refused (`audit-siblings.out`). Asked for the agents' own work folders it finds 1,136.
- **16 planted defects, 14 caught** (2.1.278 and 2.1.280, the same lines). The two that are not caught take away an Edit rule while the Read rule stays: these clients neither edit nor write where they may
  not read. The Edit rules stay all the same, for a client that does.

The evidence is `evidence/agent-fence-2026-12-22/`.

## Limits
- A config folder that is a link is denied by its own name. What it leads to can still be read by the other name, unless that is denied as well. The checkers' fences resolve such links; a static file cannot.
- **The client's own advice leads into the fence.** When a command prints a lot, the client keeps the output in its config folder and tells the agent to read the file there. S2-Lean's Read could open it; now nothing
  can, as in S2-Rust. An agent that follows the advice loses a turn. None of the 278 did. A run under this fence differs from them in that.
- **Rule 3 is not a refusal yet.** No launcher runs the self-test, and the mock that it needs is not among the files that go to the run box. That is owed before the next run, with the hashes.
- The prompt hook is a third layer and is left out of the measurement.
- It says what the client denies to scripted calls. It says nothing about a model.
- `settings.bench.json`, the fence of the first SWE-bench stage, is not changed. No run is planned there.

## ADDENDUM 1, the same day: rule 3 is a refusal, and a blind agent is seen again. APPENDED; everything above is unchanged.
1. **No receipt, no episode.** `harness/selftest_agent_fence.py CLIENT --receipt FILE` writes, when it passes, the digest of the client and of every file that the test rests on, with the
   system's build, since the sandbox is macOS's own. A run of the test takes an older receipt away first, so none outlives a failure. Both launchers refuse an episode whose
   `$BENCH/state/agent-fence.receipt` is absent, or is the receipt of another client, of other files or of another system. A dry run and a stub start no agent and need none. The mock is in `harness/` now, because the run box gets that folder alone.
   So the second limit above is closed.
2. **`harness/workspace_fence.py` asks whether a folder that the agent needs is inside its own fence,** and both launchers call it. S2-Rust had such a check since two of its episodes ran blind and were scored; it compared plain paths
   and did not know the `*` of rule 1, so it called a folder in another `~/bench-…` open while the client denies it (the second read of this change found it). S2-Lean had none. It is asked for the episode's folder in both, for
   the shared project in S2-Lean, and for the toolchain in S2-Rust. An entry of a form that it does not know is a refusal.
3. `harness/selftest_launch_fence.py HARNESS` drives both launchers up to their next refusal: 39 arms; the first 33 were 16 red before this addendum; 19 planted defects, all caught. No client is started and no model is called.
4. `hashes.sh` pins the three new files. As above, `HASHES.txt` is made again before a run and is not changed here, so no episode starts until then.

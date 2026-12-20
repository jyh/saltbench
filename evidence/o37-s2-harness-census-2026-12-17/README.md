# The lines of census addenda 55 and 56 appear in none of the S1, S2-Lean, S2-Rust or O90 stage-1 episodes (2026-12-17)

**Question** (the paper's, for v7). Census ADDENDUM 55 (`evidence/o37-claude-exitcode-2026-12-15/`) and ADDENDUM 56
(`evidence/o37-claude-stdout-2026-12-15/`) read the systems-harness Claude cells, which ran Claude Code 2.1.259 and 2.1.280. The paper's
other Claude-run populations ran Claude Code at other versions (2.1.251; 2.1.278 for O90) under fences of their own: S1, S2-Lean (stages A
to C, the Sonnet tier and the Opus tier), S2-Rust (amendment 16), and O90's first stage (from 2026-10-23). Does either addendum's line appear
there?

**Answer: no.** Over every archived episode transcript of the four populations, 6,349 Bash results, none carries ADDENDUM 55's refused-write
line and none carries ADDENDUM 56's `cat: stdout: Operation not permitted` (`populations.out`):
```
population     part        episodes  Bash results  ADD.55 line  ADD.56 cat line  cat last, to the client (of those, cat line)
S1             all               35           367            0                0          4 (0)
S2-Lean        all              230         2,990            0                0        180 (0)
S2-Rust        all               20           524            0                0          5 (0)
O90 stage 1    all              199         2,468            0                0        359 (0)
four populations                484         6,349            0                0        548 (0)
```
The last column is ADDENDUM 56's denominator: Bash calls whose last command is `cat` with no stdout redirect, so its output went straight to
the client (`stdout_census.py`'s definition, its `last()` and `word()` copied). Without the smoke episodes (arm `s0` or a SMOKE termination):
446 episodes, 6,281 Bash results, the same zeros (`populations.out`, the `FOUR POPULATIONS non-smoke` row; S1 30/362, S2-Lean 213/2,961,
S2-Rust 20/524, O90 stage 1 183/2,434).

**How** (`s2census.py`, read-only on the run box, no model call, no spend). Each episode script keeps the episode's main session transcript
as `<root>/state/ep-*/session.jsonl` (`harness/episode.sh`, `harness/s2lean/episode_s2.sh`, `harness/s2rust/episode_s2rust.sh`). For every
Bash tool call in it, the script reads the call's result and counts: D, the result holds ADDENDUM 55's line (`census_exitcode.py`'s regex,
copied); CAT, it holds ADDENDUM 56's line alone on a line (`stdout_census.py`'s regex, copied); ONP, it holds `operation not permitted` in any
case, a wider net; TMP, it names `/tmp/claude` at all; CATCALL, the call ends in a `cat` to the client; and SUB, the transcript's Task or
Agent calls. One row per transcript in `s2census.tsv` (the episode's task, stage, arm and termination from its `episode.log`, or for S2-Rust,
whose driver writes its landings to `logs/*landings*.log` instead, from there, taking a line only if its arm field is an arm id), sums per
root in `s2census.out`. `populations.py` sums the
rows into the four populations; its header states the root-to-population mapping. Rows of the `stub` client (dry runs) are left out.

**Controls.** The same function first reads two transcripts of the systems cell `cells-clb-o9p-t4-o90-clba4o01-repo` (client 2.1.280): D=2,
CAT=1 and CATCALL 1 with the line 1, then D=17, CAT=2 and CATCALL 2 with the line 2 (`s2census.out`, the CONTROL lines;
`census-exitcode.tsv` has D=2 for the first, `stdout-cells.tsv` 3 cat errors for the cell). D also moves inside this harness family: the
Systems-pilot root below carries it (client 2.1.251). CAT has no positive in any transcript of these harnesses, so its zero
rests on the needle reaching the cell controls and on the 548 direct `cat` calls. No transcript had an unparsed line.

**The wider net, read by shape** (`onpshapes.py`, `onpshapes.out`: every line with `operation not permitted`, digits and paths normalised,
counted per shape, with how many came from smoke episodes). ONP appears in 34 S2-Lean, 2 S2-Rust and 30 O90 results, and 0 in S1
(`s2census.out`): 73 lines in the four populations' roots. **21 come from smoke episodes** (`onpshapes.out`, the smoke column): the
scripted smoke probes S3 and S4 (`harness/s2lean/smoke_s2.sh`: the arm-file `cat`, the config-directory `ls`, `touch .lake/probe_write`),
the early referee wrapper failing itself (`harness/s2lean/rt.template` lines 12 and 19 at 4a266049: its `mktemp -t rt.XXXXXX` and its
`/dev/fd` stderr tee; fixed at df59da76), and one `mktemp` in the system temp directory. **The other 52, all from non-smoke episodes, are
the subjects' own commands** refused by the S2 fence, in two kinds: a write outside the allowed directories (a redirect to `/tmp/<name>` or to a root-level
`/tmp_<name>`), and an open of `/dev/fd` (`diff <(…)`, `diff -`, a redirect to `/dev/stdout`, `tee /dev/stderr`). None of the 73 is the
client's own write of `cwd-` under `/tmp/claude-<uid>/`. Lines naming `/tmp/claude` (with or without a uid) without a refusal are
common (O90 318, S2-Lean 246): mostly Lean diagnostics for files the subjects wrote and compiled there. That writes under the client's temp directory went
through is an inference from those paths; it agrees with `harness/settings.s2.json`, which denies no write there, while the systems cells'
fence denies `/tmp`.

**Not in the four populations, said so they are not found later.** `~/bench-systems/state`, an earlier SaltBench-Systems harness (2026-09-02
and 09-03, before the systems-v3 cells), 112 transcripts and 3,436 Bash results: 3 results carry ADDENDUM 55's line, all of them `Exit code
1`; none carries the cat line (167 direct `cat` calls). The paper cites no record of that harness. And `~/bench-rust/specimen-unauditable/`,
amendment 16's kept specimens, counted in no rate (`PROVENANCE.md:151-154`, which describes three episodes; the directory holds 9): 2
transcripts (`ep-3fba0475`, `ep-0b402f50`), 29 Bash results, neither line; the other 7 kept none (`s2census.out` lists them:
`ep-b5e58301` and one more end at `CLAUDE started`, five at a HARNESS_ERROR before the client ran). The paper's blind-pass item
(`paper/saltbench-v1.tex:1056`, from `RESULT-amend16-driver-2026-09-02.md` §2b) reports two of them, `ep-3fba0475` and `ep-b5e58301`: the
first is read here (neither line), the second has no transcript, so this census cannot speak for it. `populations.out` files the
specimens as non-smoke by default (their arm is `?`). For the Systems pilot's 20 no-transcript episodes, `landing: none` in `s2census.out`
means no line in the S2-Rust format, not that the episode never landed.

**Limits.**
- Main transcripts only, and there is no other: each episode directory also keeps `configdir-projects/`, a copy of the config directory's
  projects tree, and every `.jsonl` file there, hidden names included (611 in the eight state directories `extrajsonl.py` walks, one per
  episode with a transcript there), is a byte-equal copy of that episode's `session.jsonl`; none is a sub-agent transcript
  (`extrajsonl.out`). SUB is 0 in all 625 episode transcripts read and in the two controls, so SUB has no moving control here; separately, the
  three drivers at main pass `--disallowedTools` naming Agent and Task (`harness/episode.sh:196`, `harness/s2lean/episode_s2.sh:237` and
  `:336`, `harness/s2rust/episode_s2rust.sh:297`), not checked at each run's own commit.
- Six episodes of the four populations kept no transcript and are not read (`s2census.out` lists each with its `episode.log`'s last line and
  its landing): two S2-Rust episodes (`ep-1dfc195c`, `ep-4c84a867`) whose log ends at `CLAUDE started` and which have no landing line, and
  four O90 smoke episodes (`ep-0393ea9c`, `ep-2e86400e`, `ep-393f644a`, `ep-afd2680c`) that landed `SMOKE(HARNESS_ERROR)` at a wall of 2 or 3
  seconds. Twenty Systems-pilot episodes likewise.
- An episode outside the eleven state directories named on the command line is not read (amendment 16's specimens, above, are read as
  a row apart); the mapping of roots to the paper's
  populations is by each `episode.log` and the root's dates, not a join to the RESULT files.
- Shapes this census would miss: a line in a non-Bash tool's result, such as a background command's output read back with Read, is counted
  by nothing, ONP included (background launches do occur: TMP lines in `~/bench-c` and `~/bench-rust`); a result the client cut to a
  preview keeps only the preview (the repo records one, in `~/bench-a8`: `harness/s2lean/o90-a8-2026-10-23/README.md:163`); CAT misses
  `cat: -: …`, a trailing CR or a line-number prefix, and D misses bash's spelling of the refused write, both of which ONP does catch.
- ADDENDUM 56's other effect, a python3 that prints nothing and exits 0, leaves no line and is not measured here.

**Files.** `s2census.py` → `s2census.tsv` (one row per transcript), `s2census.out` · `populations.py` → `populations.out` · `onpshapes.py`
→ `onpshapes.out` · `extrajsonl.py` → `extrajsonl.out`. Home paths are printed as `~`, config-directory names as `.claude-<cfg>`, and
`onpshapes.out` masks the run box's user name and per-user temp directory. Run of record, on the run box: `python3 -I s2census.py
s2census.tsv --control <the cell's two transcripts> <the eleven state directories>`, then `python3 -I onpshapes.py` and `python3 -I
extrajsonl.py` on eight of them (the four populations' roots, `~/bench-systems/state` and the specimens); `python3 -I populations.py s2census.tsv`
anywhere.

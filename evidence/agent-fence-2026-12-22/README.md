# What the agent can reach under its own fence, asked of the client (2026-12-22)

The evidence for `AMENDMENT-S2-agent-fence-2026-12-22.md`. No model call, no credential: the client runs against a mock of its API, in a made-up home folder.

| file | what it is |
|---|---|
| `red-2.1.278.out` | `harness/selftest_agent_fence.py` on the settings as they were: 42 of 88 arms fail |
| `green-2.1.259.out`, `green-2.1.278.out`, `green-2.1.280.out`, `green-2.1.355.out` | the same on the settings of this change, with four clients |
| `mutants.py`, `mutants-2.1.278.out`, `mutants-2.1.280.out` | defects planted in the two regimes' settings, each run through the self-test |
| `commands.py`, `commands-*.out` | 18 everyday commands (`cd` and `grep`, `find`, a loop, a pipe) under six settings: does a rule stop one, or make the client ask |
| `audit-siblings.out` | `harness/s2rust-analysis/s2lean_escape_audit.py` over the finished episodes: did a file tool ask for one of the runs' other folders; with its control |
| `forms.py`, `forms-*.out` | the drive that came first: seven forms of a deny entry against six folders, each by `cat` and by the client's own Read tool |

`deny` and `open` in the outputs say what the arm expects. An arm marked `sandbox alone` runs without the permission rules and counts `cat` only.
`forms.py` and `commands.py` name themselves `globfence.py` and `askdrive.py` in their usage lines, the names they were written under.

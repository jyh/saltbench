# Which rules held the client's own file tools in the systems cells (2026-12-22)

The evidence for ADDENDUM 6 of `harness/systems-v3/DESIGN-claude-sandbox-probe-2026-09-13.md`. No model call. The cells are not public; the scripts read them where they ran.

| file | what it is |
|---|---|
| `rules.py`, `.out` | every cell that has a `ctl/fence.json`, 1,642 of them: for which tools `permissions.deny` holds rules, the cells of the cost result by themselves, and each cell that is not like the rest |
| `hook_log.py`, `.out` | what the file-tool hook wrote for the forty cells of the cost result, by verdict and tool |
| `clients.py`, `.out` | which client each cell ran, by its own record, and whether its fence has a Read rule |
| `calls.py`, `.out` | every call of a file tool in the transcripts of the 43 cells that the two readings of the cost result count, matched one to one with the hook's log |
| `hook-selftest.out` | the 27 arms of the hook's own self-test, run on a copy of the file that stands beside those cells (`fence-hook.sh`, sha256 `f8441341d404a62a094efb91936cf8fee9eac3b68cb4d312ba6511d54a2e63b9`, the same in both roots) |

The four cells that are not in the log are the four VOIDs of `RESULT-matrix-opus-1-2026-09-08.md`, which made no model call.

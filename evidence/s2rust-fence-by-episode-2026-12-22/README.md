# Which S2-Rust episodes ran with rules for the client's own file tools (2026-12-22)

The evidence for sections 12 and 13 of `AMENDMENT-17-fence-config-dir-2026-09-02.md`. No model call; the finished episodes are read and nothing in them is written.

| file | what it is |
|---|---|
| `renders.sh`, `renders.out` | the settings as three commits of 2026-09-02 render them for the run's folders: the hash and the number of rules. The hashes are those that the episodes' own manifests record as `settings_sha256` |
| `episodes.py`, `episodes.out` | every episode of the S2-Rust folder on the run box: its first event (UTC), the hash of its settings, its model, its cap, its class, how often it called each tool, how many calls came back as an error, the words of each error of a file tool, and of each refusal of any tool (the refusals of Bash since section 13: the first form of the script left them out) |

`renders.sh` gives the same hashes only where the home folder has the same name, because the settings hold full paths.
Two folders without a manifest are listed with no fields: no episode ran in them to an end.

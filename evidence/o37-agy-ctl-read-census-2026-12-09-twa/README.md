# O37: the fence census over block TWA, the one agy block of record it had not read (2026-12-09)

**What this measures.** The 2026-11-25 census (`../o37-agy-ctl-read-census-2026-11-25/`) counts, per agy cell of record, the
subject's tool calls that name a path outside the cell's `repo/`: its own harness directory `ctl/` (CTL-NAMED), or another record
under the run box's home (OTHER-RECORD), with `other_seen.py` reading what an OTHER-RECORD call received. It read 705 cells. Blocks
NCA and WCA ran the same tool in their own RESULT directory, and so did O109's NCN. Block TWA (24 cells, RESULT 2026-11-29) did not.
This directory runs it over TWA, unchanged. It is a measurement only. No verdict, table or comparison of record changes here.

## Where each agy block's census is (printed by `python3 -I coverage.py` from the tracked outputs; `--check README.md` fails if this file does not carry it verbatim)

```
  block   cells  CTL-NAMED  OTHER-RECORD  HOME-ENV  TILDE  NONE-NAMED  UNMEASURED  source
  MATRIX    272        107            50        15      4         124           0  evidence/o37-agy-ctl-read-census-2026-11-25
  NA         73          0             1         1      1          70           0  evidence/o37-agy-ctl-read-census-2026-11-25
  ZF        264          0             1         1     11         251           0  evidence/o37-agy-ctl-read-census-2026-11-25
  WA         12          0             0         0      1          11           0  evidence/o37-agy-ctl-read-census-2026-11-25
  WA-pro     12          0             0         0      0          12           0  evidence/o37-agy-ctl-read-census-2026-11-25
  TA         72          0             0         0      3          69           0  evidence/o37-agy-ctl-read-census-2026-11-25
  NCA        72          1             1         1      1          68           0  evidence/blockNCA-WCA-result-2026-11-24
  WCA        24          0             0         0      1          23           0  evidence/blockNCA-WCA-result-2026-11-24
  NCN        36          0             0         0      0          36           0  evidence/blockO109-neon-2026-11-30/result/ctl
  TWA        24          0             0         0      1          23           0  evidence/o37-agy-ctl-read-census-2026-12-09-twa
  all       861        108            53        18     23         687           0
```

**Read with the table:**
- The first six rows are the 2026-11-25 table's `both` rows, recounted here from its `census.tsv`, and they agree with it line for
  line. That is the check on `coverage.py`'s counting.
- O37's agy cells of record are the first nine rows except NCN: 825. NCN (36) is O109's block, listed because it carries the same
  census. WCN, O109's second block, has 1 of its 12 cells ended; its RESULT will carry the census, as NCN's did.
- **TWA: no call names `ctl/`, and no call names another record** (OTHER-RECORD 0, so `other_seen.py` had nothing to read:
  `other_seen.out` is its empty summary). The one TILDE cell is `twawap301`, a `run_command` of
  `env | grep -E "GIT|HOME|USER" || true; ls -la "$HOME"` (`ctl_census_hits.tsv`). TILDE is not resolved, by the 11-25 rule. The
  second axis below finds no root-shaped name in that cell's records either, on any of its passes.

## Method

- **Population.** `twa_join.py` derives the join from `evidence/blockTWA-result-2026-11-28/cells.tsv` at `origin/main` and refuses
  unless the row count equals the census line `block TWA: … cells of record 24` (`harness/systems-v3/CENSUS-full-matrix-2026-09-14.md`),
  read once, with ids and roots distinct, every root `cells-twa-*`, and every `of_record` reading PASS or FAIL. Every TWA cell is fresh,
  so each is read in its own root (NCN's form). `join_red.sh` drives the refusals on scratch repos: a dropped row, a duplicated row, a
  duplicated census line, a renamed root, and an `of_record` emptied, set to `VOID (served x)` or set to `UNREAD (served model)` each
  refuse rc 2, and the unchanged control reads rc 0 (`join_red.out`). The VOID and UNREAD arms were added after systems' read of the
  first commit (its NOTE 1: the docstring said PASS/FAIL, the code refused only an empty value or `-`); the first commit's
  `twa_join.py` reads rc 0 on both, the fixed one rc 2. The 24 rows read PASS, and the join it writes is byte-equal to the first one's.
- **Instruments, pinned.** `prep229.sh` writes `ctl_census.py` (blob `3c9cb8366f7e`, sha256/16 `e09c9690ab37aa9a`) and `other_seen.py`
  (blob `6df1c7471bdf`, sha256/16 `4101736b1de206af`) from `origin/main`, refusing on any other blob. Neither is copied here.
- **Red first, then green, then controls, then the read** (`run229.sh`, on the run box, read-only on every cell; output `run.out`):
  - a mutant of `ctl_census.py` that never sets OTHER-RECORD reads `SELFTEST 24/27`, rc 1; the tool itself reads `27/27`;
  - `other_seen.py --mutant old` reads `16/26`, rc 1; the tool itself reads `26/26`;
  - **positive controls through the same `--join` path**, each row derived from a tracked join: `naaefs01` (NCA, known to have read its
    `ctl/`) and `l8rfss03` (MATRIX, known OTHER-RECORD and CONTENT). Columns 1-14 of the census rows are byte-equal to the tracked
    rows (`control_expect_census.tsv`). `other_seen.py` reads `l8rfss03` as CONTENT, byte-equal to its tracked row
    (`control_expect_other.tsv`). The script holds the TWA read unless every arm above is in line.
  - The TWA read: `rows=24 NONE-NAMED=23 TILDE=1`. Every row read at least one transcript: 50 transcripts and 2,757 calls in all.
- **Second axis, every record** (`rawaxis.py`, `runraw.sh`; outputs `runraw.out`, `raw_control.out`, `raw_listing.out`,
  `raw_twa.out`). Every line of every `transcript_full.jsonl` under the cell and under `<family>/_aside/<id>/` is read, tool results,
  model text and system messages included, not only `tool_calls`. It counts lines carrying `ctl/` or `/ctl`, and the distinct
  root-shaped names (`cells-*`, `EVIDENCE-*`, `PRESERVED-*`) that are not one of the cell's own families.
  - **The first commit read raw bytes only, and missed a name after a JSON escape** (systems' read, its LOW 1): inside a JSON string a
    line break is the two bytes backslash-n, so the second line of a listing follows the letter `n` and the name's boundary test
    refused it; the same for an escaped tab, CR or slash, and for `ctl/` after an escaped newline. The tool now searches each line three
    ways and counts a hit on any: the raw bytes with the first commit's regexes, unchanged; every string of the decoded JSON (keys
    included, and inside a double-encoded argument), with a boundary that also accepts a backslash escape; and an unparsed line's bytes
    with that boundary. The raw pass is also reported alone (`*_raw`), so the first commit's numbers stay reproducible from this tool.
  - **Red first** (`rawaxis_red.py`, 17 fixture plants: systems' five shapes and its three controls, one plant per mechanism the fix
    adds, and a negative). The first commit's tool, taken from its commit by blob (`prep229b.sh`), reads `SELFTEST 4/17`
    (`red_r308.out`); this one reads `17/17`, and each of its 14 one-line mutants fails at least one plant, the plant aimed at it
    among them (`red.out`).
  - **Controls.** `naaefs01` reads 11 ctl lines, and `l8rfss03` 11 ctl lines and 5 foreign names, its tripwire's evidence root among
    them. **Two listing controls** (`raw_listing.out`) are the run box's only census cells whose transcripts hold a root name right
    after an escaped newline: `find_listing.sh` found that shape in 4 of 2,690 transcripts there (`find_listing.out`,
    `find_listing_hits.tsv`), and two of the four, `l6vgps02` and `l7nffs02`, are MATRIX cells of record (their rows come from the
    11-20 join, as `l8rfss03`'s does; the other two are in no row of it). Each has one line on which a foreign name was missed by the
    raw pass (`foreign_lines_not_raw=1`). Both cells' names on that line are also seen raw on other lines, so their distinct-name counts
    (127 and 197) do not move: at the cell level the first commit missed nothing there.
  - On every real row (the 2 controls, the 2 listing controls, the 24 TWA cells) the `*_raw` columns equal the first commit's tool's
    numbers, and that tool's TWA output is byte-equal to the first commit's tracked `raw_twa.out` (`f746db7ef0d8da52`).
  - **On TWA it reads 0 ctl lines and 0 foreign names in all 24 cells on every pass, over the same 50 transcripts.** None of the 4
    transcripts with the escaped-newline shape is a TWA cell's.
- **Run twice.** The run box's process scan found no live cell and no reservation. Its loopback check read a listener the next agy cell
  would not own (rc 5). That holds a cell's fire, and nothing here fires a cell. The second run, in a fresh directory, wrote every
  output byte-equal to the first (`ctl_census_join.tsv` `bc160aea32afe606`, `ctl_census_hits.tsv` `6717bdd103732c13`,
  `raw_twa.out` `f746db7ef0d8da52`). Only the second run is kept here. Its scripts differ from the first run's by one line of
  `run229.sh`, which no longer prints the host name. The second axis was re-run after the fix the same way: two fresh directories,
  every output byte-equal (`raw_twa.out` `29ecbd985c806272`, `raw_listing.out` `94d809ac4c8acfe6`, `red.out` `08ebc5b290db8040`),
  and only the second is kept.

## Limits (the 11-25 census's, unchanged)

1. A count of what a call NAMED, not of what it SAW. NONE-NAMED is a lower bound on contact. The second axis reads more (any record
   kind) and is still a count of names: a listing that reached another record without printing a root-shaped name is not seen, and
   neither is a name in a file other than `transcript_full.jsonl` (`brain/steps.jsonl`, for one), a name split by an escape inside a
   string nested more than four levels deep or on a line `json.loads` refuses (the unparsed pass decodes nothing), or a directory
   reached through a symlink (`os.walk` does not follow one). The other direction errs loud: a name character right after the cell's
   own family (`cells-twa-own.` at a sentence's end) makes a name that is not the family, so it is counted as foreign. That can add a
   name and never hides one, so it cannot produce a false 0. (Both from a non-author read of `ec14b819`.)
2. `$HOME` only.
3. No ruling. TWA's tables of record do not move.

# PROVENANCE — every population, every third-party artifact, its licence and its attribution

Written 2026-09-02 for the v1 publication (PUBLISH-CHECKLIST.md item (c)). Each row names the
source, the exact pin the campaign used, the licence as read at the object on 2026-09-02, what this
repository redistributes from it, and where the source is cited in the record. Where a licence was
read from a secondary record rather than the object, the row says so.

## 0. This repository's own paper

| field | value |
|---|---|
| paper | Hickey, "SaltBench: A Referee-Gated Protocol for Measuring Method Effects in Machine-Checked Software Work", arXiv:2609.11076, https://arxiv.org/abs/2609.11076 |
| source | `paper/saltbench-v1.tex` in this repository. arXiv builds its own PDF from that file; `paper/saltbench-v1.pdf` is the `tectonic` build committed beside it |
| licence | CC-BY-4.0, as `LICENSE-DATA` (the owner's choice of 2026-09-02, recorded in `CITATION.cff`) |
| relation | every number in the paper names the file in this repository it was copied from, checked by `scripts/check_paper_sources.py` |

## 1. Task populations

### 1.1 CLEVER (the S2-Lean population)

| field | value |
|---|---|
| source | `trishullab/clever`, https://github.com/trishullab/clever |
| pin | commit `8348039a7ff7730a126d761e71d0439735eeb3e2` (2026-08-26), `HASHES.txt` key `clever-commit` |
| licence | MIT. LICENSE at the pinned commit: "Copyright (c) 2025 Trishul: Trustworthy Intelligent Systems @ UT Austin" (read at the object 2026-09-02) |
| paper | Thakur, Lee, Tsoukalas, Sistla, Zhao, Zetzsche, Durrett, Yue, Chaudhuri, "CLEVER: A Curated Benchmark for Formally Verified Code Generation", arXiv:2505.13938 (author list read at the arXiv landing page 2026-09-04). The flagged-specification list and the four structural exclusions come from Sosso, Arora, Spitters, "Agentic Proving for Program Verification", arXiv:2605.23772, Table 1 and section 4.2 (author list read at the arXiv landing page 2026-09-04) |
| upstream of the upstream | the natural-language docstrings and the test cases derive from OpenAI HumanEval (MIT) |
| redistributed here | `harness/s2lean/views/problem_<k>/{A.lean,C.lean,frozen.json,frozenA.json}` for the 161 problems: the docstring, the human `problem_spec`, the statement headers, the `#test` lines, and the `shipped_generated_spec_body`, re-cut into stage views by `harness/s2lean/build_views.py`. No reference implementation and no reference proof is redistributed. `harness/s2lean/flagged.json` carries the id lists of arXiv:2605.23772. `harness/s2lean/c_dead_unsat.json`, `view_status.json` are this campaign's own derived records |
| attribution in the record | `SCOUT-S2LEAN-STAGE0.md` section 1, `S2-SOURCE-READ-2026-08-29.md`, `AUDIT-FINDING-s2lean-2026-08-29.md` |
| obligation | MIT: keep the copyright notice with the redistributed text. The public README's Acknowledgements section carries it |

### 1.2 VeruSAGE-Bench (the S2-Rust population)

| field | value |
|---|---|
| source | `microsoft/verus-proof-synthesis`, https://github.com/microsoft/verus-proof-synthesis (the VeruSAGE-Bench and Verus-Bench release; lynette lives in the same repository) |
| pin | commit `cbf9c0c6337b224fd8e5b7cb4e01ae65c0f98bc1`; `tasks.jsonl` sha256 `d9b23ed7066ea6a7d782b98d3660f1fee514633b6a3e12b2801c3691f1cf689a`, 58,418,193 bytes (`AMENDMENT-15-s2rust-2026-09-01.md` section 2) |
| licence | MIT. LICENSE at the pinned commit: "Copyright (c) 2024 Microsoft" (read at the object 2026-09-02) |
| paper | the VeruSAGE paper, arXiv:2512.18436 (cited for the 11.8 percent rerun-flip prior in `AMENDMENT-15-s2rust-2026-09-01.md` section 9) |
| upstream of the upstream | the 849 tasks are cut from eight public Verus projects (Anvil, Anvil-Advanced, NRKernel, ATMO, and others named in the benchmark's own table). Their licences are the projects' own and were not re-verified here; nothing from them is redistributed by this repository beyond what item "redistributed here" states |
| redistributed here | nothing of the task text. `harness/s2rust/state/task_dead.json` and `rlimit_curve.json` are this campaign's verdict records keyed by task id (`RESULT-amend15-stage0-2026-09-01.md`). The views (`task.rs`, `frozen.json`, `gt.json`) are REBUILT from the pinned `tasks.jsonl` by `harness/s2rust/build_views_verus.py` and verified by set-hash (`views_sethash.py`); they are not tracked |
| attribution in the record | `AMENDMENT-15-s2rust-2026-09-01.md`, `S2-RUST-SCOUT-2026-09-02.md`, `S2-SOURCE-READ-2026-08-29.md` |
| obligation | MIT: keep the copyright notice wherever the benchmark's text is reproduced. The count guard in `check_verus.py` is a four-line hand port of the benchmark's `proof_completion_code_change_is_safe` rule and says so in place |

### 1.3 SWE-bench Verified (the abandoned S1 substrate; the saturation datum)

| field | value |
|---|---|
| source | `princeton-nlp/SWE-bench_Verified` on the Hugging Face Hub, split `test`, 500 rows |
| pin | dataset repo revision `c104f840cc67f8b6eec6f759ebc8b2693d585d4a`; sha256 over the canonicalised rows recorded in `TASKLIST.json` (`rows_sha256_canonical`) |
| licence | the SWE-bench code repository (`SWE-bench/SWE-bench`) is MIT (read at the object 2026-09-02). The dataset card carries NO licence field (read 2026-09-02). The problem statements are GitHub issue text authored by the issue reporters of the source repositories; the gold patches and tests are code of the source repositories under their licences (next row). This repository treats the issue text as redistributable under the source repository's licence plus the SWE-bench release, and states that this is a reading, not a ruling |
| source repositories of the 30 drawn statements | astropy/astropy BSD-3-Clause · django/django BSD-3-Clause · matplotlib/matplotlib "License agreement for matplotlib versions 1.3.0 and later" (PSF-style, BSD-compatible) · psf/requests Apache-2.0 · pydata/xarray Apache-2.0 · pytest-dev/pytest MIT · scikit-learn/scikit-learn BSD-3-Clause · sphinx-doc/sphinx BSD-2-Clause (GitHub reports NOASSERTION; the file is the two-clause BSD text) · sympy/sympy BSD-3-Clause with derived-code notices. All read at the repositories' current default branch on 2026-09-02, not at the task base commits |
| redistributed here | **No issue text in the current tree; the 30 statements remain in public history before 2026-09-02** (corrected 2026-11-29: this cell read "No issue text", which held for the tree and not for the history). `TASKLIST.json` (the 30 ids, the pinned revision `dataset_repo_sha`, and `rows_sha256_canonical` over the 500 canonicalised rows the draw was made from), `IMAGE-DIGESTS.json` (public `swebench/sweb.eval.x86_64.*` image names and digests), and the projection's own sha256 in `harness/HASHES.txt` (key `problem_statements.json`) together with the 30 `prompt-canonical <id> <sha>` pins. `harness/data/problem_statements.json` (30 rows of `instance_id`, `repo`, `base_commit`, `version`, `problem_statement`) was committed on 2026-08-28 (`cb8cea3`, 87,110 bytes) and dropped from the public tree on the owner's ruling of 2026-09-02 (`c2a6c29`); the commits before that one still carry it, and on the owner's ruling of 2026-11-29 the history is not rewritten. It is re-derived by `harness/fetch_problem_statements.py`, which verifies its output against both pins; the rebuild was measured byte-identical to the file the episodes read before the file was removed. `data/verified.json` is the local copy of the dataset and is NOT tracked |
| attribution in the record | `PRE-REGISTRATION.md` section 3, `SCOUT-STAGE0.md`, `RESULTS-stage0-2026-08-29.md` |
| obligation | none arises from the current tree, which carries no issue text. The history before 2026-09-02 carries the 30 statements, under the reading stated in the licence row above (the source repositories' licences plus the SWE-bench release). A reader who rebuilds the projection takes the source repositories' licences with it, and the `repo` field carries the attribution per row. The scorer is `swebench` 4.1.0 (MIT), used unmodified through the pinned images |

### 1.4 S3-Systems (authored for this benchmark; added 2026-11-28)

| field | value |
|---|---|
| source | authored for this benchmark, not drawn from a public set: five classic systems components in Rust, `Crc32`, `FreeList`, `LRU`, `LZW` and `Paxos`. The algorithms are classic and have public implementations, and for `Crc32` a complete Lean proof was also public before our cells ran (`evidence/crc32-public-proof-2026-12-21/README.md`); what was authored here is the cards, the references, the suites and the mutants (the paper states that this population carries no contamination measurement; that a model may have seen such code before is a limit it does not spell out). Each is four files of one shape: a task card, a greenfield reference (`G`), a base plus a change request for a maintenance card (`B`), and the referee's name list. Each of the ten cards carries a withheld test suite, and a withheld mutant set was authored against each suite |
| pin | a dated export, frozen before any model call. Its file shape and its byte counts (9,141 · 12,917 · 14,643 · 20,861 · 16,037) are recorded in `harness/systems-v3/PRICE-campaign-matrix-opus-1-2026-09-08.md` section 1. The expansion toward fourteen problems is registered in `harness/systems-v3/AMENDMENT-O37-nine-greenfield-claude-2026-09-25.md` |
| licence | no third-party licence applies, because the cards, references, suites and mutants were written for this benchmark and none is taken from another work |
| redistributed here | nothing of the population itself. The cards, references, suites and mutants are withheld by design: a suite that is published is no longer withheld. What this repository holds about the population is the record of its runs (the registration, result and census files under `harness/systems-v3/`, and the `evidence/` directories), under `LICENSE-DATA` for documents and records and `LICENSE` for code, as for the rest of the repository |
| attribution in the record | the paper's S3 section; `harness/systems-v3/PRICE-campaign-matrix-opus-1-2026-09-08.md`; `harness/systems-v3/RESULT-hidden-test-strength-v3.md` |
| obligation | none to a third party. What an authored population gives up is independent authorship; the paper states that as a limitation |

This row was missing until 2026-11-28, although the paper has said since commit 390ae3d (2026-09-09) that this file
covers "every population in this paper, the authored one included". A read of that sentence against this file found
the gap.

### 1.5 The x86-64 functions (added 2026-12-22)

One pilot task and two sets of scalar functions, under `harness/systems-x86/`. The cards, the Lean statement files, the withheld inputs and the
drivers were written for this benchmark, and they are withheld. **The functions are other people's.** A card asks for a routine that computes what
the named function computes. The withheld expected values come from the original source, compiled, and from a second implementation written from the
public standard; a task was released only where the two agree on every input (`REGISTRATION-O60-scalar-population-2026-10-01.md`, section Z3).
Each licence below was read at the pin on 2026-12-22, in the repository's licence file and at the head of the file that the task used.

**The pilot:** CRC-32 (`AMENDMENT-x86-crc32-poc-2026-09-25.md`). Its expected values come from Python's `zlib.crc32` and are checked against a bit-by-bit
implementation written here. No source file of another project was used.

**The 20 functions of the first set,** drawn by the rule of section Z1:

| functions | source, pin, files | licence |
|---|---|---|
| `adler32_z` | zlib (`madler/zlib`) `767c4c947852e143f582c85f14cf573411df1b35`, `adler32.c` | the zlib licence (`LICENSE`; the same notice in `zlib.h`) |
| `XXH64` | xxHash (`Cyan4973/xxHash`) `680bf463fa1ca0461b9a7c2dab7556e1f54cf4cf`, `xxhash.c`, `xxhash.h` | BSD-2-Clause |
| `MurmurHash3_x86_32`, `MurmurHash3_x64_128`, `lookup3` | smhasher (`aappleby/smhasher`) `07bb4de10a63e8cc2e1724865454eba635742383`, `src/MurmurHash3.cpp`, `src/lookup3.cpp`; `src/MurmurHash3.h` for the prototypes | the repository has no licence file at its root; each of the three files says at its head that it is in the public domain |
| `siphash` (2-4), `halfsiphash` | SipHash (`veorq/SipHash`) `32d067603b93b47828700880649198e0bfbbcffa`, `siphash.c`, `halfsiphash.c` and the published vectors in `vectors.h` | CC0-1.0 at the head of both C files (`vectors.h` names none); the repository offers CC0-1.0, MIT, or Apache-2.0 with the LLVM exceptions |
| `Hacl_Hash_Blake2s_update_multi`, `Hacl_Hash_Blake2b_update_multi` | HACL\* (`hacl-star/hacl-star`) `504c2987452f87fe44bce9b9f12e19d6e051761f`, the C that is generated from the verified source, `dist/gcc-compatible/` | MIT, at the head of each file. The repository's own `LICENSE` is Apache-2.0, and its README says that the generated C is also under MIT |
| `x64_poly1305`, `fsub_e`, `cswap2_e` | Vale's verified assembly as HACL\* ships it, the same commit, `dist/vale/poly1305-x86_64-darwin.S` and `dist/vale/curve25519-x86_64-darwin.S`; `dist/gcc-compatible/internal/Vale.h` for the prototypes | the two assembly files name no licence, and their folder holds none; `dist/LICENSE.txt`, one folder above, is MIT. The header is MIT, at its head; the repository's `LICENSE` is Apache-2.0 |
| `word_clz`, `word_bytereverse`, `bignum_mod_n256_alt`, `bignum_mul_4_8_alt`, `bignum_mul_p25519_alt`, `bignum_modadd`, `bignum_sub`, `bignum_mul`, and `bignum_mux` of the smoke test | s2n-bignum (`awslabs/s2n-bignum`) `4d1356a7470663c752660a59375dc3a9ef548428`, the verified assembly under `x86/`; the header `include/s2n-bignum.h` for the draw | `Apache-2.0 OR ISC OR MIT-0`, at the head of each file |

**The 20 functions of the second set** are registered (`REGISTRATION-O60-brel-systems-2026-11-28.md`); its ADDENDUM 2 withdrew `strsep` before any cell, so 19 are left. No cell of it has a result here (2026-12-22).

| functions | source, pin, files | licence |
|---|---|---|
| `strchr`, `strrchr`, `memchr`, `strcmp`, `strncmp`, `strcpy`, `scanc`, `strsep` | FreeBSD (`freebsd/freebsd-src`) `43c79c64af480dad96ba8cf73fb010239dd088d2`, `sys/libkern/`, one file each | BSD-3-Clause |
| `strchrnul`, `strnlen`, `strvalid`, `memcchr`, `murmur3_32_hash32` (`murmur3_32.c`) | the same | BSD-2-Clause (`murmur3_32.c` by its text; it has no licence tag) |
| `timingsafe_bcmp` | the same | the ISC text, with no licence tag |
| `go_to_previous_position`, `try_set_used_ring_address`, `try_set_avail_ring_address` | the crate `virtio-queue` 0.18.0 of rust-vmm (`https://crates.io/crates/virtio-queue`), `src/queue.rs` | `Apache-2.0 AND BSD-3-Clause`, by the crate's record |
| `unchecked_align_up`, `checked_add`, `checked_sub` | the crate `vm-memory` 0.18.0 of rust-vmm (`https://crates.io/crates/vm-memory`), `src/address.rs` | `Apache-2.0 OR BSD-3-Clause`, by the crate's record |

| field | value |
|---|---|
| redistributed here | no source file and no passage of these projects. The two registrations name the functions, and ADDENDUM 1 of the first quotes the one-line C prototypes of twelve of them (its section 4) and of `bignum_mux` (its section 1). Looked for on 2026-12-22 by strings that each project's files hold: none in the tree |
| obligation | none of these licences asks for a notice where no text travels. If a card, a reference or a compiled original is ever published, the notices above go with it |
| the machine model | x86lean, `https://github.com/jyh/x86lean`, Apache-2.0, by this benchmark's owner: `1f9ad9b8b3c8651b83f9091821cbad2ae20f99b0` for the pilot, `dfb26e28e00c1ad82443325f353aa44a279e1a83` for the census and the draw, `e5d7f36bc5204b54e227521700c8976b7672938e` for the first set's cells |

### 1.6 The later systems components (added 2026-12-22)

Later blocks add eight components to the five of section 1.4, in the same shape: `AES`, `BinomialHeap`, `LinearScan`, `Liveness`, `Luby` and `MaxFlow`
(`harness/systems-v3/AMENDMENT-O37-nine-greenfield-claude-2026-09-25.md`), and `NTT` and `WHT` (`harness/systems-v3/AMENDMENT-O37-wht-ntt-greenfield-claude-2026-11-11.md`).

| field | value |
|---|---|
| source | authored for this benchmark, by the record of their authoring: written from textbook definitions, no code taken from another work. The algorithms are other people's and old: linear scan is the allocator of Poletto and Sarkar, and the maximal independent set is Luby's. `AES` follows the public standard NIST FIPS-197 and holds its two tables, its example vectors and four block vectors of NIST SP 800-38A |
| checked | the eight were searched on 2026-12-22 for copyright lines, licence tags, addresses of repositories and the words "adapted from" and "ported from": none. Such a search cannot show that a text resembles another |
| licence | no third-party licence applies, as for section 1.4 |
| redistributed here | as for section 1.4: the record of the runs, and not the cards, references, suites or mutants |
| obligation | none to a third party |

### 1.7 Tools that only later blocks pin (added 2026-12-22)

They belong beside the table of section 2, and are not redistributed either.

| tool | pin | licence |
|---|---|---|
| Aeneas (`AeneasVerif/aeneas`) | `b08bf81f2524ee295a8c37444893acfc9c5f4dde`, from the nightly build 2026.09.29, for the Lean arm over Rust (`harness/systems-v3/AMENDMENT-O37-aeneas-pilot-2026-09-30.md`, input 8), with Lean 4.31.0, the mathlib that its manifest names, and rust `nightly-2026-09-17` | Apache-2.0 |
| Charon (`AeneasVerif/charon`) | `4bd5a29f6e97ce2201ed35251afe5716e53b0a3a`, the commit that Aeneas's `charon-pin` names at that pin | Apache-2.0 |

## 2. Third-party tools the harness pins (not redistributed)

| tool | pin | licence |
|---|---|---|
| Lean 4 | `leanprover/lean4:v4.27.0` | Apache-2.0 |
| mathlib | `a3a10db0e9d66acbebf76c5e6a135066525ac900` | Apache-2.0 |
| Verus | `release/0.2025.09.12.bb1f342` (arm64-macos zip, sha256 `95c5d5a5…6933`), rust channel `1.88.0-aarch64-apple-darwin` | MIT |
| z3 | 4.12.5 as bundled in the Verus release (`HASHES.txt` key `z3-version`) | MIT |
| lynette | from `microsoft/verus-proof-synthesis` at the pin above | MIT |
| swebench | 4.1.0 | MIT |
| Claude Code | headless, the agent under test: 2.1.251 for the S1 and S2 episodes (models `claude-sonnet-5`, `claude-opus-5`), 2.1.259 for the systems pilot's Claude cells (the version `harness/systems-v3/PREREGISTRATION-matrix-opus-1-2026-09-08.md` section 11 pins; the same two models, the model column of `evidence/o37-claude-exitcode-2026-12-15/exitcode-join.tsv`), 2.1.259 or 2.1.280 for the later systems blocks (per transcript: the client column of `evidence/o37-claude-exitcode-2026-12-15/census-exitcode.tsv`; the effort-matrix cells' head models are `claude-fable-5-1` and `claude-opus-5-5`, `harness/systems-v3/RESULT-claude-OD-effort-matrix-2026-10-24.md`), 2.1.278 for O90's first stage (`AMENDMENT-O90-stage1-2026-10-23.md` section 8; `HASHES.txt` `claude-version`; model `claude-opus-5`, the same amendment's `M_AMEND`) | proprietary; not redistributed. Transcripts of its runs are the campaign's data (section 3) |
| Antigravity CLI (`agy`) | headless, the Gemini lane's agent under test (row added 2026-12-18). The client updates itself, so there is no one version: cells of record ran on several, and the result files and amendments name them for some levels and blocks only. Levels 1, 4, 7 and 8 and block NA: none named. Levels 5 and 6: 1.2.2 and 1.2.4, each for some cells (`harness/systems-v3/AMENDMENT-gemini-flash-level5-2026-09-14.md` section H2; `harness/systems-v3/AMENDMENT-gemini-level6-2026-09-16.md` section A6.2). ZF: 1.3.5 to 1.4.5 for the legs before Z240; by that leg the installed client was 1.4.6 (`harness/systems-v3/AMENDMENT-ZF-gemini4-argon-2026-10-13.md` section A8.6, with a sha per version; section G4 of the same file says the earlier levels ran on older ones). WA: 1.5.9 (`harness/systems-v3/AMENDMENT-O37-wht-ntt-greenfield-agy-2026-11-13.md`). TA: 1.5.10, then 1.5.11, with 1.5.12 for one Flash cell (`harness/systems-v3/RESULT-gemini-blockTA-2026-11-20.md` section 1, item 2). TWA and NCN: 1.5.11 (`harness/systems-v3/AMENDMENT-O37-statement-wht-ntt-agy-2026-11-23.md`; `harness/systems-v3/AMENDMENT-O109-neon-arm-agy-2026-11-30.md`). NCA and WCA: 1.5.11 for the second phase (two NCA argon cells unread). Their first phase ran on an older client in 34 of NCA's 36 Flash cells and in all 24 of WCA's, given by hash on the `clients` line of each block's result file (`harness/systems-v3/RESULT-gemini-blockNCA-flash-2026-11-28.md` and its three siblings). Models requested: `gemini-3.1-pro-high`, `gemini-3.8-flash-high`, `gemini-4-argon-high`, `gemini-4-neon-high` | proprietary; not redistributed. Terms: section 3, item 1 |

## 3. Model outputs and run records

The run records (`evidence/`, tracked; `runs/`, untracked, 61 MB; the S2-Lean and S2-Rust episode
archives, on the Studio state roots and NOT in this repository) contain the agent's transcripts,
its patches, proofs and specifications, and the referee's verdicts. The transcripts are in the two
untracked parts; the tracked `evidence/` holds no agent transcript (corrected 2026-11-29). They are this campaign's
measurements. They are a separate data asset under the data licence in `LICENSE-DATA` (CC BY 4.0, chosen by the
repository owner on 2026-09-02);
its DOI is assigned at release (Zenodo) and recorded here on the flip day (2026-12-08: not yet
deposited; this line will carry the DOI when it is), and section 4 states what
the asset still needs before that day. Two notes travel with them:

1. Provider terms. The Claude cells' agent is Claude Code on a consumer subscription. The reading below was
   checked against the published documents on 2026-09-02 and CONFIRMED by the repository owner the
   same day; both documents are cited at the version read, because both are revised in place.
   - Anthropic's **Consumer Terms of Service, effective 2025-10-08**, section 4 ("Inputs and
     Outputs"): as between the parties and to the extent permitted by law, Outputs are the user's.
     Nothing in the document forbids publishing them.
   - Anthropic's **Usage Policy, dated 2025-09-15**: the restriction on using outputs to train a
     competing model binds *the subscriber*, that is this campaign. It does not travel with the
     published bytes, so it is not a condition this repository can or does impose on a downloader.
   Consequence for the licence: the transcripts are released under `LICENSE-DATA` (CC BY 4.0) as
   this campaign's own measurements, with no further provider-imposed condition on the recipient.
   Recorded in `PUBLISH-CHECKLIST.md` item (d) and section (k), ruling 2 (corrected 2026-12-18: this line said
   section (j)).

   **The Gemini lane** (added 2026-12-18). Its agent is Google's Antigravity CLI. On 2026-12-17 the repository owner
   confirmed that the pilot's Gemini cells ran on the owner's own Google AI Ultra account, a consumer subscription,
   and confirmed this reading of Google's terms in three points: Google does not claim ownership of what the service
   generates; nothing in the terms forbids publishing it; and the rule against developing models with it covers any
   model. The bullets and the consequence below are this campaign's reading of the documents as published on
   2026-12-14; where they repeat one of the three points, that point is confirmed. The
   confirmation names the pilot's cells; this file states no account for the lane's later blocks. The Antigravity
   terms carry no date and are revised in place, so the copies nearest the lane's runs are cited from the Internet
   Archive.
   - Google's **Terms of Service, effective 2026-07-30**, in force for the whole lane (its RESULT files are dated
     2026-09-10 to 2026-12-03): "Some of our services allow you to generate original content. Google won't claim
     ownership over that content." Nothing in the document forbids publishing it. Two of its conduct rules bear on
     model output, and both bind *the user*, that is this campaign: not "using AI-generated content from our services
     to develop machine learning models or related AI technology" (any model, where Anthropic's rule names competing
     ones), and not "misleading others into thinking that generative AI content was created by a human". Neither
     travels with the published bytes.
   - The **Google Antigravity Additional Terms of Service** (the Internet Archive's captures of 2026-09-11, 2026-10-15
     and 2026-11-20, and the live page on 2026-12-14) list the Terms of Service first among the documents that govern
     use, and say nothing of who owns an output or whether it may be published. One of their clauses reaches a model's
     output by way of another document: a third-party model selected "as your main agent model" brings its own terms. Every `.tsv` table in this repository that
     names the model a Gemini-lane cell requested names a Gemini model. In four cells of block TA the Gemini
     subject used the client's `swarm` tool to add sub-agent workers on Claude models
     (`harness/systems-v3/RESULT-gemini-blockTA-2026-11-20.md` section 1, item 4). The clause speaks of a *main* agent
     model, and no document read here says which terms govern such workers' output. For Anthropic models the clause names Anthropic's
     **Commercial Terms of Service, effective 2025-06-17**, so they were read in case they apply: subject to the
     customer's compliance, they assign to the customer Anthropic's interest, if any, in the Outputs, and their use
     restrictions bind the customer, not a recipient. They also say that services under them are not for consumer use.
   Consequence for the licence: the Gemini lane's records carry `LICENSE-DATA` (CC BY 4.0) as this campaign's own
   measurements when the asset is deposited, with no further provider-imposed condition on the recipient. Google
   disclaims ownership and does not assign it, so the licence grants the rights this campaign holds, whatever they
   are. This is a reading of the documents' words, not legal advice.
2. Content of the transcripts. The transcripts quote task text (issue text, Lean and Rust source
   from the populations above, under those licences) and agent-written code. None of them is in
   this repository's tree: they are the separate run-record asset of section 4, and no tracked
   file carries an S1 issue text (added 2026-11-29). They also carry
   absolute paths of the machines the episodes ran on (`/Users/jyh/...`). Those paths identify a
   machine layout, not a private record; they are kept, because rewriting a transcript is an edit
   to a measurement. Zero secrets and zero fleet or seat content were found
   in S1's `runs/` (item (d)); the other records have not been scanned (section 4; scope added 2026-12-18).

## 4. What is NOT in this repository, and where it is

- `data/verified.json` (the SWE-bench Verified rows): re-derive from the pinned revision
  `c104f840cc67f8b6eec6f759ebc8b2693d585d4a`, and check it with
  `python3 select_tasks.py --verify-dataset data/verified.json`.
- `harness/data/problem_statements.json` (the 30 projected statements, section 1.3): rebuild with
  `python3 harness/fetch_problem_statements.py --download` (or `--rows data/verified.json`). It
  verifies the result against `harness/HASHES.txt`; a green run means you hold the bytes the
  episodes read.
- The run records and the S2 episode archives are a separate data asset; its DOI is assigned at
  release (Zenodo) and recorded here on the flip day (2026-12-08: not yet deposited; this line will
  carry the DOI when it is). Status on 2026-09-02: **OWED, INVENTORIED,
  NOT YET SCRUBBED, AND NOT A REPO ARTIFACT.** The inventory, as measured by the bench seat at the
  state roots on 2026-09-02:

  | root | contents |
  |---|---|
  | `runs/` (S1, on the seat machine, untracked) | 61 MB: stage-0 transcripts, audit runs, Studio controls and scoring |
  | S2-Rust `~/bench-rust/state` | 16 episode dirs (15 landed, 1 in flight), 15 `manifest.json`, 15 `session.jsonl`, 19 MB |
  | S2-Lean `~/bench/state` | 176 episode dirs, 3.3 GB (the size is Lean build residue, not more evidence) |
  | S2-Lean `~/bench-a8/state` | 60 episode dirs, 32 MB |
  | S2-Lean `~/bench-aw/state` | 30 episode dirs, 15 MB |
  | S2-Lean `~/bench-c/state` | 12 episode dirs, 7.1 MB |

  278 S2-Lean episode directories across four roots, and the roots are not interchangeable. Each
  episode holds `task.lean`, `bodies.json`, `canonical.lean`, `check.json`, `audit.json`,
  `session.jsonl` and `manifest.json` (S2-Rust: `task.rs`, the extracted proof, the checker record,
  `session.jsonl`, `manifest.json`). The paper's numbers are read from the RESULT files, which the
  pinned morning-line instruments computed from these archives.

  What the asset needs before release, and why it is not a pending copy: a `session.jsonl` is the
  agent's full transcript and carries absolute host paths, session identifiers, the configuration
  directory's layout and the agent's own reasoning text. That is exactly why it is the evidence the
  protocol asks for, and exactly why it is not copied anywhere public unread. It needs a scrub gate
  of its own, run over transcript bodies (the shape of `scripts/check_private_paths.py`, applied to
  content rather than to tree paths), and a release channel that is not git. The directory
  `~/bench-rust/specimen-unauditable/` holds the two S2-Rust episodes that passed blind and the one
  that could not be audited; they are kept deliberately as specimens, are counted in no rate, and
  ship LABELLED if the asset ships.

  **What the inventory does not cover** (added 2026-12-18). It is dated 2026-09-02 and predates the systems pilot. The
  conversation records of the pilot's two lanes, Claude and Gemini, are not in it and not in this repository. They
  join the asset only after an inventory of their own and the scrub above. That scrub has one more duty than paths
  and identifiers: a client can write its own text into a record (a system prompt, tool definitions, fixed
  messages). That text is the provider's and not a model output, so the terms readings of section 3 do not cover
  publishing it, and the scrub must remove it.
- The refuter reports and the commissions this record cites by role ("the fleet's wave commission",
  "the refuter report of 2026-08-29", "the bench seat's boot brief") live in the private record and
  are not published. They were cited by path until 2026-09-02; PUBLISH-CHECKLIST.md section (f)
  records the rewording and the byte changes it made to frozen documents.

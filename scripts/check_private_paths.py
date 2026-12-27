#!/usr/bin/env python3
"""Council 5b ruled the firewall line at PATHS. Nothing enforced it.

WHY THIS EXISTS
---------------
On 2026-08-25 at 10:49:22 the council ruled, in the Captain's words as minuted:
**paths into the private record are forbidden on public repos; bare filenames
are softened opportunistically; role-wording is the standard.** The minute also
recorded that the CI gate for it was "booked construction" — booked, not built.

Booked is not built, and the gap was measured rather than assumed. Of the 9
commits that landed on this repository at or after that stamp, **3 carried a
path-shaped string** — one of them 1 minute 41 seconds after the ruling, and one
of them written by the seat that then built this gate. Nothing anywhere tested
for it: the sibling gate in this directory scans commit messages and file
contents for a session trailer and a chat URL, and for nothing else.

That 3-of-9 rate is the justification. A rule obeyed by remembering is obeyed
for exactly as long as it is remembered, and the first lapse arrived inside two
minutes.

⭐ **AND THE FIRST CENSUS OF THAT RATE WAS RIGHT BY ARITHMETIC AND WRONG BY
MEMBERSHIP -- WHICH IS WORSE THAN BEING WRONG.** The hand census that justified
this gate scanned COMMIT MESSAGES ONLY and named three commits. This gate, run
over the same window with both arms and the ruled definition, also finds three
-- but not the same three. One named commit drops out (its absolute path points
into a PUBLIC tool, and the ruling forbade paths into the PRIVATE record, not
absolute paths generally). One unnamed commit enters, seven minutes after the
ruling, because it added a private path into a tracked FILE, which a
message-only census is structurally blind to.

TWO INDEPENDENT ERRORS CANCELLED INTO A MATCHING COUNT. Had the totals been
compared without the membership, the agreement would have read as
corroboration of a set that was one-third wrong. A count is not a scope, and
two counts agreeing is not two measurements agreeing.

WHAT COUNTS AS THE PRIVATE RECORD
---------------------------------
Not a guess — the fleet map is the authority, and these are the roots it names
as never-public: the seat repo (PRIVATE FOREVER), the employer-lane repos, the
two private project repos, the per-seat runtime config directories, the kit run
surface, and the fleet bus. They are assembled from parts below so that this
file's own source does not match its own patterns. That is not cleverness; a
detector whose documentation trips it is a shape this fleet has hit repeatedly,
and the sibling gate carries the same defence for the same reason.

**AND THIS FILE TRIPPED ITSELF ON ITS FIRST RUN, THREE TIMES.** The patterns
were assembled from parts, correctly -- but the PROSE explaining them spelled
two forbidden shapes out verbatim, as examples of what is forbidden. The
explanation of a rule is a carrier of the rule. Nothing here spells a forbidden
shape literally now; every example is assembled or described in words.

WHAT IS DELIBERATELY *NOT* FORBIDDEN
------------------------------------
* **A bare filename.** The ruling softens these explicitly. The bus file's bare
  name passes; the same name suffixed with a colon and a line number does not,
  because a line-anchored citation is a pointer INTO the private record's
  contents rather than a mention of its name. (Neither form is spelled out
  anywhere in this file, deliberately -- see the note on carriers below.) That
  reading is a judgement this gate makes visible rather than hides: it is a
  separate shape with its own label, so it can be struck on its own.
* **Role-wording**, which the ruling names as the standard: "the helm's brief",
  "another seat's bank", "the private record". This gate must never make the
  compliant form harder than the forbidden one.
* **Absolute paths into PUBLIC repos.** `/Users/x/projects/claude/saltworks/...`
  reveals machine layout, but the ruling forbade paths into the PRIVATE RECORD
  and said nothing about this. Measured here at the time of writing: 33 tracked
  files and 78 occurrences carry that shape. Sweeping them in would be quietly
  extending an instrument past its ruling — the exact move the same council's
  law harvest condemned ("declare an instrument's blind spot, never quietly
  extend it"). DECLARED, therefore, and left alone.

THE FRAME THIS INSTRUMENT MEASURES (it travels; it must say)
------------------------------------------------------------
This file is byte-identical in salt, saltworks and jas. Every number below was
measured by this gate, and each row NAMES ITS REF.

⛔ THE FIRST VERSION OF THIS BLOCK SAID "salt · 2142 commits · 0 findings" AND
THAT WAS MEASURED ON THE DEFAULT BRANCH ALONE. A long-lived branch of the same
repo carried ELEVEN. I NAMED A REPO WHERE I HAD MEASURED A REF -- not false,
but under-scoped, which is worse: it reads as a repo-level clean bill, and it
was quoted as a frame disclosure for four hours. A REPO DOES NOT HAVE A FINDING
COUNT; A REF DOES.

    ref                        commits  tracked  message-arm findings
    saltworks  master             2138      850  14
    salt       main               2145     1426   0
    salt       math/w1-e3-port    2579     1463   0   <- was 11; a Captain-ruled
                                                         purge cleared them
    jas        main               3192     2115   5   <- genuine, all one shape,
                                                         all predating the ruling

These are SNAPSHOTS taken 2026-08-25, not properties. A branch that forked
before this gate landed has never been scanned end to end; if you own a
long-lived branch, one full-range run is cheap and yours to own.

No repo contains a directory whose top-level name collides with a private-record
root, checked in all three before this shipped -- a repo that did would red on
every ordinary reference to its own tree.

WHY THE SCAN IS A DELTA, NOT ALL OF HISTORY
-------------------------------------------
Measured before this gate was written, over 2127 commits and 847 tracked files:
history already carries ~15 commits and ~50 files with these shapes, all of them
predating the ruling and protected by the commencement clause (no ex post
facto). A full-history scan would therefore be permanently red, which is the
red-sweep-gets-abandoned failure the sibling workflow's own header documents and
solves the same way. The enforceable content of the ruling is **"no NEW path
into the private record enters a public repo"**, so that is what this scans:
the pushed delta's commit messages, and the delta's added/modified file lines.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import os
import pathlib
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time

# `git replace` and .git/info/grafts show another object, or other parents, than the public ones. For every git call of this program, the
# ones of a program that it starts too: one call that is written without them walks past a commit. (A path that can not be there: git
# prints a hint about grafts for every file that it can open.)
os.environ.update(GIT_NO_REPLACE_OBJECTS="1", GIT_GRAFT_FILE=os.path.join(os.devnull, "none"))

def self_id() -> str:
    """This file's own content hash, printed in every verdict.

    WHY. A ruling made this gate's verdict a required receipt, and the criterion
    was "the MECHANISM'S verdict". Four copies of it existed across two repos and
    two refs at that moment; had any differed, the receipt would have named four
    objects and nobody would have noticed. I checked them by hand and they
    matched -- but a receipt whose instrument must be identified BY HAND is one
    unverified step from meaningless.

    AN INSTRUMENT THAT DOES NOT NAME ITSELF MAKES EVERY RECEIPT ABOUT IT
    UNFALSIFIABLE. Now every line this tool prints carries the bytes that printed
    it, and a reader can reproduce or refute the number without trusting the run.
    """
    try:
        return hashlib.sha256(
            pathlib.Path(__file__).read_bytes()).hexdigest()[:16]
    except OSError:
        return "unreadable"


# ---------------------------------------------------------------------------
# THE PRIVATE-RECORD ROOTS. Assembled from parts so this file's own prose above
# never matches the patterns below. Verified by the self-test, which would
# otherwise pass vacuously by excluding the one file that matters.
# ---------------------------------------------------------------------------
_SEAT = "se" + "at"                    # the commons/memory-mirror repo
_EMPLOYER = ["lo" + "ca", "ho" + "ll", "pcc-" + "bios", "safe_" + "dav1d", "safe_" + "gif",
             "anu" + "bis"]                                       # commissioned at council 2026-09-09
# ⛔⛔ ROW VD (2026-09-22) — TWO MORE PRIVATE-FOREVER TREES, BORN AT COUNCIL 2026-09-18, AND NO COPY OF THIS GATE
#   WATCHED EITHER FOR FOUR DAYS while the disclosure below told every run that a newly born root would not be
#   watched. Measured before this edit: no path into either had EVER reached a gated public repo (all six trees,
#   diff history and commit messages, each against a control that fired). Their names are ORDINARY WORDS, so they
#   take the durable local tier's shape (QUALIFIED forms only, below), never a bare root: one of them is every CI
#   runner's home directory. The social seat's run directory is a distinctive name and IS a root.
#   ⇒ WHAT FOUND THIS WAS NOT THE DISCLOSURE: a reader of x86lean #45's output, looking for something else.
#     The fleet side now DERIVES the population (a census of the private trees on disk, mapped by the fleet
#     map, tested against every gate's own scan()), so a birth no longer waits on this list's date.
# content + studio ADDED 2026-09-27 (fleet map bullets, born 2026-09-26; scrub-roots-census UNWATCHED 12 pairs → 0), ordinary words ⇒ qualified forms only, like home and social.
# jaguar ADDED 2026-10-09 (the private-lane tree, O63, born 2026-10-02; the Captain at council 2026-10-09, "ABS (a)": its NAME is
#   watched by the public gates, never its contents; scrub-roots-census UNWATCHED 6 pairs → 0), an ordinary word ⇒ qualified forms only.
# tutor ADDED 2026-10-20 (the coaching tree, O87, born 2026-10-19 at council ⑩; local-only; the fleet map lists it private;
#   scrub-roots-census UNWATCHED 6 pairs → 0), an ordinary word ⇒ qualified forms only.
# vir ADDED 2026-10-31 (the Verification IR campaign tree, O95, born 2026-10-31 at council; local-only, no remote yet; the fleet
#   map lists it private; scrub-roots-census UNWATCHED 8 pairs → 0). Three letters inside common words (virtual, environment)
#   ⇒ qualified forms only, and the qualified form's trailing boundary keeps `.../claude/virtual` out.
_LOCALONLY = ["ho" + "me", "soc" + "ial", "con" + "tent", "stu" + "dio", "jag" + "uar", "tu" + "tor", "leo" + "pard"]
# vir MOVED 2026-11-29 from _LOCALONLY to _BAREONLY: jyh/vir is PUBLIC since 2026-11-01 (the fleet map), so a path into its
#   checkout is a path into a public repo (declared out of scope above), like every other public tree. Its history was
#   rewritten for the flip and the pre-rewrite history is private, so its BARE-REPOSITORY form stays watched.
_BAREONLY = ["v" + "ir"]
_PRIVATE_PROJ = ["soc" + "ial-run", "si" + "la", "mor" + "pho",
                 "emanu" + "ensis",                               # PRIVATE FOREVER, born 2026-09-03
                 "ver" + "so"]                                    # PRIVATE at the forge
# ⛔⛔ ROW XK (2026-09-24) — A PRIVATE TREE THAT IS A *FAMILY*, WATCHED BY PATTERN, NEVER BY LIST. The Captain,
#   council 2026-09-23, "Yes (a)": the benchmark harness tree and every worktree of it are a PRIVATE RECORD. Its
#   worktrees are named `<tree>-<suffix>` and the family grew 22 -> 23 -> 26 in two days, so a list of names is
#   false within a day of being written. The root below matches the tree AND any `-suffix` of it. It never matches
#   the public benchmark repo, whose name is this root's prefix without the second word.
_FAMILY = ["saltbench-" + "sys" + "tems"]
_FAMILY_RE = [f + r"(?:-[A-Za-z0-9_.]+)*" for f in _FAMILY]
# ⛔ THREE ROOTS ADDED 2026-09-09, RECONCILING A LIST WHOSE OWN BANNER SAID IT WAS STALE.
#   The banner below has read "last reconciled 2026-08-25" since it was written, and it names
#   the consequence exactly: "a private root born after that date is NOT watched until this
#   list is edited." Two of these three were born after it -- one of them an EMPLOYER-lane
#   repo commissioned the morning this was found -- and the third was never added at all.
#   ⇒ A DECLARED STALENESS IS STILL A HOLE. The banner made the gap honest, not absent, and
#   nothing polls a banner. Found from a sibling seat's drift measurement (row JC), not here.
#   MEASURED BEFORE ADDING, the way the durable-tier note below requires: across saltbench,
#   salt and saltworks, the PATH form of all three occurs in ZERO tracked files, so none of
#   them reds ordinary content. (The bare word of the last one appears in 12 files as a
#   substring of ordinary words; the lookbehind in _INTO excludes every one, which is why
#   the path-form count is the one that decides.)
# ⛔⛔ THE SEGMENT SET, NOT ONE SEGMENT — AND IT WAS WRONG FOR THE WHOLE MIGRATION (row UI,
#   2026-09-20). This read `"\\.claude-" + _SEAT + "-…"` and matched the SUPERSEDED convention
#   (`.claude-<seat>-*`, the directories deleted 2026-09-15). Measured against the fleet roster's
#   config column, which is the authority, it matched 0 OF 6 real shapes — in SIX public repos,
#   while reading green throughout.
#   ⇒ 🔑 THE GATE WAS RIGHT WHEN WRITTEN AND AGED OUT FROM UNDER ITS SUBJECT.
#   The live segments are `account` and `acct`; one live seat uses the SHORT one, so a pattern
#   written from the obvious shape covers five of six and misses a real seat. The superseded
#   segment is KEPT: history still carries it and a scrub gate must see the past too.
#   ⛔ Assembled from parts, like every other root here: this file must not match its own patterns.
_CFG_SEGS = ["acc" + "ount", "ac" + "ct", _SEAT]
# ⛔ DESK AKY (d), ruled 2026-12-17: THE SEGMENT IS STRUCTURAL, any lower-case word, `bench` excepted (the public benchmark's own
#   cell config dir, public since September). A list names only the segments someone thought of, so a segment born later passed this
#   gate and no list can be complete without writing a private word into a public tree. `_CFG_SEGS` above is the second half of
#   the pattern: its words are refused whatever stands before them. KNOWN LIMITS: a segment holding a digit, a capital, `_` or `.` passes,
#   and the cut pattern `_CUT_CFG`, in the copies that have one, still lists the account forms only. THE FOLLOW-UP (kent's #1006 read, MED-1): not after the word `anthropic`, so a
#   public Bedrock model id (`us.anthropic.claude-<family>-...`) passes. THE WORD WHOLE: a letter, digit, `_` or `-` before it makes it another word
#   (arms p-cfg-phil, -hyphen, -digit and -underscore; until 2026-12-21 any word that ended so passed). Other
#   ordinary names of the same shape (a third-party tool's home dir, a CSS class) are refused too: reword or except one when met,
#   never list them in advance.
_CFGDIR = (r"(?:(?<!(?<![A-Za-z0-9_-])anthropic)\.claude-(?!bench-)[a-z]+|\.claude-(?:" + "|".join(_CFG_SEGS) + r"))-[A-Za-z0-9_-]+")
_KIT_RE = "Documents" + r"[/" + chr(92)*2 + r"]+" + _SEAT   # separator-agnostic
_KIT = "Documents/" + _SEAT                                      # display form only
_BUS = "FLEET" + r"\.md"

_ROOTS = [_SEAT] + _EMPLOYER + _PRIVATE_PROJ
_ROOT_ALT = "|".join(_ROOTS + _FAMILY_RE)   # ROW XK: the family joins as a PATTERN

# ⛔⛔ ROW MK, 2026-09-14 — THE STAMP IS A CACHE OF A MEASUREMENT AND IT DRIFTED WHILE THE THING IT
#   CACHES DID NOT MOVE AT ALL. Measured at origin across all six gated public repos: the ROOT SETS
#   were IDENTICAL -- set-digest 603bc87c77, n=11, every repo -- and only the hand-typed date
#   differed. The row that minted this read the STAMP LINE and inferred the lists had diverged;
#   they had not.
#   ⇒ 🔑 A HAND-TYPED DATE CANNOT DISAGREE WITH THE ROOTS, SO IT CANNOT DETECT A REAL DIVERGENCE
#     EITHER — it is evidence about a keystroke. ROOTS_DIGEST is DERIVED from _ROOTS at import, so
#     two repos with the SAME digest are PROVABLY reconciled and two with different digests have
#     genuinely different lists. The date stays as prose for the re-measure clock and decides nothing.
#   ⛔ SORTED, so the digest is a property of the SET and not of the order somebody typed it in.
#   ⛔ AND IT CARRIES NO ROOT: a digest of the list is safe to print and to quote across repos,
#     which a diff of the list itself would not be.
#   ⭐ THIS REPO REACHED THE ROW'S CONCLUSION FIRST AND ITS CLAUSE IS KEPT, NOT REPLACED. The
#     disclosure below already printed len(_ROOTS) -- a DERIVED quantity -- reasoning that "the
#     count is printed so a reader can compare it against the fleet map instead of trusting the
#     date". That is this row's argument, written here before the row existed. It was one step
#     short: A COUNT CANNOT SEE A SUBSTITUTION. Driven -- swap one root for another and n stays
#     11 while the digest moves 603bc87c77 -> 7d672e9b18. The digest dominates; the count stays.
# ROW VD: the ordinary-word trees are PART OF THE SET the digest certifies, or two copies that differ only in
#   them would print the same digest and read as reconciled. Marked "~" so no bare root can collide.
# ROW XK: the family is part of the certified set too, marked "*" so no literal root can collide.
ROOTS_DIGEST = hashlib.sha256("|".join(sorted(_ROOTS) + sorted("~" + w for w in _LOCALONLY) + sorted("^" + w for w in _BAREONLY)
                                       + sorted("*" + f for f in _FAMILY)).encode()).hexdigest()[:10]

# ⛔ ROW MK: these three were ABSENT from this repo alone -- the date lived inline in the f-string
#   below, with no owner and no re-measure clock, so nobody was accountable for it and nothing
#   aged. The other five gated repos have carried all three since row IB.
ROOTS_RECONCILED = "2026-11-29"
ROOTS_OWNER = "evidence (PM)"
ROOTS_REMEASURE_DUE = "2026-12-29"

# ⛔ THE DURABLE LOCAL TIER (born 2026-08-25) IS A PRIVATE ROOT WHOSE NAME IS AN
# ORDINARY WORD, so it CANNOT join _ROOTS. Measured before deciding: a bare
# root of that name matches EIGHT existing occurrences in one sibling repo --
# every one of them the standard system prefix under a slash, in a CI workflow
# and two docs. Adding it unqualified would red that repo on ordinary content,
# which is how a gate earns the reputation that gets it deleted.
#
# So it is matched ONLY in the two forms that actually identify the private
# tier rather than any directory of that name: prefixed by the fleet parent, or
# as a bare-repository name. Both assembled from parts.
# DECLARED CONSEQUENCE: an unqualified reference to a directory of that name is
# NOT caught. That is a real hole, chosen with its measurement in hand.
_LOCALWORD = "lo" + "cal"
_BS = chr(92)
_SEPCLASS = "[/" + _BS + _BS + "]+"
_FLEETPARENT = "projects" + _SEPCLASS + "claude"
_LOCAL_QUALIFIED = (_FLEETPARENT + _SEPCLASS + _LOCALWORD
                    + "(?:[/" + _BS + _BS + "]|" + _BS + "b)")
_LOCAL_BAREREPO = _LOCALWORD + _BS + ".git"
# ROW VD: the ordinary-word private trees above, in the two forms that identify them rather than any
# directory of that name — fleet-qualified, or a bare repository — exactly as the local tier is matched.
_LOCALONLY_ALT = "|".join(_LOCALONLY)
_LOCALONLY_QUALIFIED = (_FLEETPARENT + _SEPCLASS + "(?:" + _LOCALONLY_ALT + ")"
                        + "(?:[/" + _BS + _BS + "]|" + _BS + "b)")
_LOCALONLY_BAREREPO = "(?<![A-Za-z0-9_.-])(?:" + "|".join(_LOCALONLY + _BAREONLY) + ")" + _BS + ".git"
# The backup volume that holds it is itself a private-record location.
_BACKUPVOL = ("Volumes" + _SEPCLASS + "Content[ _]HD" + _SEPCLASS
              + "Salt" + "works")
# The NAS home the Saltworks bare repositories moved to (O54 S3, 2026-10-24) is a private-record location too: the
# same words, assembled from pieces like the line above, so the gate source never spells the path it forbids.
_NASHOME = ("vol" + "ume1" + _SEPCLASS + "git" + _SEPCLASS + "Salt" + "works")

# ⛔ ROOTLESS SHAPES — helm codebook-law 2026-08-30 (desk row J, ruled on the
# Captain's question). A path can identify the private record with NO root in
# front of it: the record's own top-level directory names, followed by a
# separator and a component, point into it from anywhere. The live specimen is
# a public commit message that transcribed two such shapes IN THE ACT of
# listing them as the defect (accepted into the message baseline by the same
# ruling). Ruled INSIDE the gate going forward; existing residue and history
# are BASELINED by the two ratchets — accepted, never rewritten — and bare
# FILENAMES stay softened exactly as the 08/25 ruling stands.
# DECLARED CONSEQUENCE: only WORD-START shapes are caught. The left guard also
# excludes '.', '/' and the backslash — unlike _INTO's, deliberately: the
# rooted forms are already _INTO's to catch, and a mid-path component of these
# ordinary names inside some public tree must not red on ordinary content.
# Checked in all three repos before this shipped: current-tree hits at the
# time of writing were 4 (salt), 3 (saltworks), 0 (jas), all pre-ruling
# residue, all baselined in the same act that landed the shape.
_ROOTLESS = ["bri" + "efs", "fle" + "et"]
# desk AHE (2026-11-18): the private record's top-level directories, audited one by one. A directory is a rootless
#   root only if its NAME is distinctive: an ordinary word (docs, tools, papers, memory, sources, watch, ...) would fire
#   on ordinary public content, so of the record's 21 top-level directories these five join the two above. A PR body
#   naming one of them passed every mode of check_pr_descriptions, the required --open arm included (measured 11-18).
_ROOTLESS += ["mem" + "ory-seats", "salt-" + "memory", "salt-" + "memory-archive-0815", "h2c-" + "desk", "helm-" + "desk"]
_ROOTLESS_ALT = "|".join(_ROOTLESS)
_ROOTLESS_INTO = ("(?<![A-Za-z0-9_./" + _BS + _BS + "-])(?:"
                  + _ROOTLESS_ALT + ")" + _SEPCLASS + "[A-Za-z0-9_.-]+")

# A path REACHES INTO a root when the root name is followed by a separator and
# at least one more component. A bare root name in prose is not a path; the root
# plus a separator plus a component is.
#
# ⛔ THE LEFT GUARD EXCLUDES WORD CHARACTERS ONLY, AND THAT IS THE WHOLE POINT.
# The first draft also excluded `/` and `.`, to stop a root name appearing mid
# path. It did stop that -- and it stopped the ABSOLUTE form too, because an
# absolute path into the private record has a `/` immediately before the root.
# That is the single case this gate most exists for, and the first draft was
# structurally blind to it. Caught by the self-test's real-instance fixture,
# not by reading. Plural and suffixed forms are excluded by the RIGHT side
# instead: a public clone path has another letter after the root, never a
# separator, so it cannot match.
# ⛔ SEPARATOR CLASS, NOT A LITERAL SLASH -- ADDED AFTER A MEASUREMENT, 08/25.
# The first shipped version required a forward slash. Driven against six path
# shapes, FOUR WERE BLIND: a backslash-separated path, a half-normalised mixed
# path, a UNC double-backslash form, and a drive-letter absolute path. This
# fleet has a Windows seat, so those are authored shapes, not exotica.
#
# ⚠️ AND THE FIX IS IN THE PATTERN, NOT IN THE CI MATRIX. Wiring this gate onto
# a Windows runner does NOT make it see a backslash: both arms read git OBJECT
# bytes (measured -- no CR in either arm's output, and diff path headers are
# forward-slash on every platform), so the same regex over the same objects
# returns the same verdict wherever it executes. A lane changes WHERE a gate
# runs; only the pattern changes WHAT it can match.
_SEP = r"[/\\]+"
# ⛔ THE LEFT GUARD EXCLUDES A PRECEDING DOT, AND IT DID NOT UNTIL 2026-09-09.
# `_ROOTLESS_INTO` above has carried "." in its lookbehind since it was written; this
# pattern did not. So a DOT-PREFIXED directory whose name is a root spelled with a leading
# dot matched the root itself. Measured on a live branch: 27 findings, of which 23 were a
# dot-prefixed CELL-LOCAL SCRATCH directory in this repo's own harness, against 2 real ones
# and 2 files whose job is to NAME the forbidden shape (a deny-list and a detector).
# ⇒ A GUARD THAT REFUSES FOR A WRONG REASON IS HOW A GUARD GETS BYPASSED: the branch was
#   blocked, the list read 27, and the two that mattered sat inside twenty-five.
# ⛔⛔ AND THE COST WAS ABOUT TO BE PERMANENT. The ruled ACCEPT runs
#   `--messages --write-baseline`, which baselines EVERY finding it sees — three shas, one
#   of them a false positive from this very defect. ⇒ A TOOLING BUG BASELINED IS A TOOLING
#   BUG PROMOTED TO HISTORY, ratified under the Captain's name. Caught by the lead who
#   checked the mechanic before running the ruling.
# ⛔ "/" IS DELIBERATELY *NOT* ADDED. An absolute path carries a slash immediately before
#   the root and MUST still be caught; only the dot is excluded. Driven both ways.
# 📌 THIS COMMENT IS LITERAL-FREE ON PURPOSE. My first cut SPELLED the dot-prefixed form
#   out here and THE SELF-TEST CAUGHT IT — this file scans its own source, and I had
#   assembled the literal in the SCRIPT THAT WROTE THE FILE rather than in the file.
#   ⇒ ASSEMBLY MUST LIVE IN THE ARTIFACT, NOT IN ITS GENERATOR.
_INTO = rf"(?<![A-Za-z0-9_.-])(?:{_ROOT_ALT}){_SEP}[A-Za-z0-9_.-]+"
# ⛔⛔ A PATH THAT ENDS *AT* A ROOT (systems, 2026-10-16, the helm's item 11). Every pattern here wants a CHILD after the
#   root, so `<host>:~/projects/claude/<tree>-v3-export-0d97b68 (marker…)` — bench's line on saltbench #354 — passed in BOTH
#   pushes, beside two flagged twins that continued with `/harness/…`. Driven one variable at a time: the `host:` prefix is
#   irrelevant (with a trailing child the same line is caught); the missing CHILD is the whole cause.
# ✅ THE FORM: the root as the LAST segment of a path that has a path anchor before it — `~`, `<seg>:`, or at least two
#   segments — plus the scp form `<host>:<root>`. ⛔ A bare owner/repo COORDINATE (one segment, `jyh/<tree>`) is a NAME, not
#   a path: it is left alone, as the bare root in prose already is, because frozen amendments carry it and it discloses no
#   location. MEASURED before adding, across the six gated repos' tracked trees: 4 new lines here (frozen amendments,
#   accepted residue in the baseline) · 1 in saltworks · 0 in salt, jas, x86lean, tt-neural-dataflow-fabric.
_PSEG = r"[A-Za-z0-9_.$>-]+"
# kent's read (2026-10-16 23:49:51): `(?![A-Za-z0-9_.-])` read a sentence-final `.` as part of the name, so `…/<root>.` hid
#   the root; now a `.` ends the name unless a name character follows it (`<root>.git` is still a longer name). And `./` and
#   `../` are anchors: a RELATIVE sibling-checkout path is a location, not a coordinate.
_END_NAME = r"(?![A-Za-z0-9_-])(?!\.[A-Za-z0-9_-])"
# kent's delta read (2026-10-17 00:02:08): the anchor took ZERO directories before the root, so `~/bench-dry/<root>`,
#   `host:~/dir/<root>` and `/srv/<root>` passed. An anchor (`~`, `.`, `..`, `<host>:`) now takes any number of directories
#   after it, and a LEADING `/` (not preceded by a name character) is an anchor too. `jyh/<root>` and `dir/<root>` stay names.
# EACH PART IS BOUNDED (row 450; paris's form, x86lean ecc40a2f), so the time grows with the line and not with its square: a quick test
#   before the slow pattern let the slow case through on a line that names a repository. A path with two directories before the root is
#   the two-segment form whatever stands before them, so an anchor needs no more than ONE directory of its own; a segment begins once in
#   a run of name characters (_AT), and a leading separator at the first or the second of a run of them.
_AT = r"(?<![A-Za-z0-9_.$>-])"
_END_ROOT = (rf"(?:\.|(?:~|{_AT}{_PSEG}:~?)(?:{_SEP}{_PSEG})?|{_AT}{_PSEG}{_SEP}{_PSEG}|(?<![A-Za-z0-9_.>~$:-])(?<![/\\][/\\]){_SEP}{_PSEG})"
             rf"{_SEP}(?:{_ROOT_ALT}){_END_NAME}(?!{_SEP}[A-Za-z0-9_.-])"
             rf"|(?<=[A-Za-z0-9>_-]):(?:{_ROOT_ALT}){_END_NAME}")

# CUT NAMES (2026-11-30, saltbench #500): a receipt line cut by a column limit ended INSIDE a private tree's name, under a
#   worktree directory, so no whole-name rule matched and this gate read it clean. Refused now: a LINE THAT ENDS in a PROPER
#   PREFIX of a private tree's name under the fleet parent (any directories between, or the dashed per-project slug form),
#   and a line that ends inside a runtime config directory's name. A prefix that a PUBLIC name also begins with passes: it
#   names nothing private. LIMITS: a name cut in the MIDDLE of a line (cut, then joined to later text) is not seen; a cut
#   shorter than two characters is not seen; the public list is a hand copy of the fleet map's.
_PUBLIC_NAMES = ["salt", "saltworks", "saltbench", "x86lean", "jas", "jas-spec", "vir", "libmojave", "metaprl", "omake",
                 "mandelbrot", "jacobian-gist", "dinitz-gist", "jacobian-verify", "dinitz-verify", "fleet-guide", "seats",
                 "tt-neural-dataflow-fabric", "tt-verified-banyan-switch"]
_CUT_PREFIXES = sorted({n[:k] for n in _ROOTS + _LOCALONLY + _BAREONLY + _FAMILY for k in range(2, len(n))
                        if not any(p.startswith(n[:k]) for p in _PUBLIC_NAMES)}, key=lambda s: (-len(s), s))
# bench's read of #501: a cut is usually WRITTEN with a mark (an ellipsis, two or more dots) or inside delimiters, so any run
#   of those may stand between the cut and the line end. A dot run is taken whole (the lookahead), so it cannot be split.
_CUT_TAIL = "(?:[ \t]*(?:" + chr(0x2026) + r"|\.\.+(?!\.)|[\"'`)\]}>*|]))*[ \t\r]*$"
_CUT_NAME = (rf"(?<![A-Za-z0-9_])projects(?:{_SEP}claude{_SEP}(?:{_PSEG}{_SEP})*|-claude-(?:[A-Za-z0-9_]+-)*?)"
             rf"(?:{'|'.join(re.escape(p) for p in _CUT_PREFIXES)})" + _CUT_TAIL)
_CUT_CFG = r"\.claude-(?:ac|acc|acco|accou|accoun|account|acct)-?" + _CUT_TAIL

class _OnlyWhere:
    """A pattern that is asked only where a shorter one is found, which stands in every match of it. The long one has bounds (_END_ROOT), so
    no line makes it slow; the short one first shortens a scan of the whole tree. The verdict is the long one's own."""

    def __init__(self, inside: str, pattern: str):
        self._inside, self._full = re.compile(inside), re.compile(pattern)

    def search(self, text: str):
        return self._full.search(text) if self._inside.search(text) else None


FORBIDDEN = [
    (re.compile(_INTO),
     "a path into a private-record repo"),
    (_OnlyWhere(rf"[/\\:](?:{_ROOT_ALT}){_END_NAME}", _END_ROOT),
     "a path ending AT a private-record root"),
    (re.compile(_CFGDIR),
     "a per-" + _SEAT + " runtime config directory"),
    (re.compile(rf"(?<![A-Za-z0-9_-]){_KIT_RE}(?:{_SEP}|\b)"),
     "the kit run surface"),
    (re.compile(rf"{_BUS}:\d+"),
     "a line-anchored citation into the fleet bus"),
    (re.compile(_LOCAL_QUALIFIED),
     "a path into the durable local tier"),
    (re.compile(_LOCAL_BAREREPO),
     "the durable local tier's bare repository"),
    (re.compile(_LOCALONLY_QUALIFIED),
     "a path into a local-only private tree (row VD)"),
    (re.compile(_LOCALONLY_BAREREPO),
     "a local-only private tree's bare repository (row VD)"),
    (re.compile(_BACKUPVOL),
     "the backup volume holding the private record"),
    (re.compile(_NASHOME),
     "the NAS home holding the private record"),
    (re.compile(_ROOTLESS_INTO),
     "a rootless path into the private record ("
     + _ROOTLESS[0] + "-/" + _ROOTLESS[1] + "-shape)"),
    (re.compile(_CUT_NAME, re.M),
     "a line that ends inside a private tree's name (a cut path)"),
    (re.compile(_CUT_CFG, re.M),
     "a line that ends inside a runtime config directory's name (a cut path)"),
]

# ---- ASKED OF NEW TEXT ONLY: a pointer that NAMES a private work list and a row of it.
# The rule is of 2026-11-29: a bare row number may stand in a public repository; a pointer that names the private file is
# reworded before the push, and what was public by then stays. No gate had the form, and 149 new lines carried it in 23 days.
# So this list is not part of FORBIDDEN: the tree, message and history arms would refuse the old lines, which the rule keeps.
# `--range` and .githooks/gate_scan.py (one commit at a time) ask it, each through `only_new`; so does a new tag's message.
# ACROSS A LINE END (a message, a pull request's text): one end, with quote or comment marks behind it, and never an empty line; and a
# short number with a dot or a bracket behind it is an item of a numbered list, not a row. A file is read one line at a time.
# NOT SEEN: the name without a number, which is a bare filename; the name at the end of one line and the row on the next, in
# a file; the row before the name (`row 9 of <list>`); a word between the two other than `see`; a letter and a number with no noun
# (`<list>, Q5`, `<list>.md L60`); a link in another form than `[<list>](x)`; an HTML comment, an arrow, an ellipsis or an opening quote mark between them; a hyphen in the row
# (`row-9`); other private files. The title and body of an OPEN pull request are asked by
# check_pr_descriptions.py, which imports this list; comments and issues are asked by nothing.
# REFUSED ALTHOUGH IT IS OLD OR HARMLESS, and cured by one word: a line that only a branch's own old tip held, when that branch is
# rebased, or that the default branch got and dropped after the fork; a `git revert` that quotes an old subject; a bare filename with a
# date or a count behind it; a line of a file, or a whole text, that ends in the noun (every one of the 8 real ones was a cut pointer); a
# line of ANOTHER file named right behind the list's name. TIME: the name joined to itself by hyphens is read once for each start (26 KB: 0.24 s).
_LIST = "STA" + "TUS-"
# Each piece begins with a character that the piece before it can not hold: a long run of blanks or stars is read once, not once for each start.
_SP = r" \t\u00a0\u2002-\u200a\u202f"                       # the blanks inside a line, the no-break space among them
_GAP = rf"[{_SP},;:(\[#|/\u2013\u2014-]"            # what opens the space between the name and the noun
_MARK = r"[*`" + _GAP[1:]                             # what may follow in it
_WRAP = rf"\r?\n[{_SP}/#>]*(?!\d{{1,2}}[.)][{_SP}])"         # one line end and the next line's marks; `1. First change` there is a list of its own
NEW_ONLY = [
    (re.compile(rf"(?<![A-Za-z0-9_])(?<![A-Za-z0-9]-){_LIST}[a-z][A-Za-z0-9_-]*(?![A-Za-z0-9_-])(?:\.md)?[`'\")\]*_]*(?:(?<=\])\([^()\s]{{1,200}}\)[*_`]*)?(?:['\u2019]s\b)?"
                rf"(?:(?:{_GAP}{_MARK}*)?(?:\r?\n(?:{_MARK}|>)*)?(?:[Ss]ee[{_SP}]{_MARK}*)?(?:(?i:rows?|items?|lines?|sections?)|§+|r(?=\d)|(?<=#)L(?=\d))"
                rf"[{_SP}#:*`=(]*(?:{_WRAP})?(?:[A-Z]{{0,3}}\d|\Z)"
                rf"|(?:[{_SP}:#(][{_SP}:#(*`]*|,[{_SP}]*#|[{_SP}]*{_WRAP})\d)"),
     "a pointer that names a private work list and its row (write `row N` alone)"),
]

# Named so a future reader does not "tidy" these into the forbidden list.
PRESERVED = [
    "a bare bus filename (the ruling softens bare filenames)",
    "role-wording: the helm's brief, another " + _SEAT + "'s bank",
    "absolute paths into PUBLIC repos (declared out of scope, not overlooked)",
]


# ---------------------------------------------------------------------------
# THE PRESERVED-RECORD EXEMPTION — Captain's ruling, 2026-08-25 21:1x.
#
# Five sites on one long-lived branch cite the private record and are PRESERVED
# BY RULING: they are records of observations, and a record of an observation
# must not change. The purge that cleared that branch's commit messages was
# message-only and correctly did not touch them.
#
# ⛔ WHAT WAS GRANTED IS NOT A MUTE. The ruling's words: green while each is
# preserved EXACTLY, RED THE MOMENT ONE DRIFTS -- "an exemption that just mutes
# them is not what was granted". So each site is pinned by the SHA-256 of its
# exact line, and drift-sensitivity falls out in both directions:
#
#   line EDITED   -> the new text hashes differently -> matches no pin
#                    -> it is an ORDINARY FINDING and the gate REDS. Automatic.
#   line GONE     -> the pin stops resolving at its ref -> the PIN AUDIT REDS.
#                    A delta scan alone is blind to this; that is why the audit
#                    exists as a second arm rather than a nicety.
#
# ⚠️ SCOPED BY REPO **AND** REF, and that is not caution -- it is measured. This
# file ships byte-identical to three public repos, and `docs/QUEUE.md` EXISTS IN
# TWO OF THEM AS COMPLETELY DIFFERENT FILES. A path-scoped exemption would mute
# a finding in the wrong repository, which is the adjacent-object trap wearing a
# ruling's authority. An exemption is granted for SITES, never for STRINGS.
EXEMPT = [
    {"repo": "salt", "ref": "math/w1-e3-port",
     "file": "docs/QUEUE.md",
     "sha": "3953079dbac0d60e"},
    {"repo": "salt", "ref": "math/w1-e3-port",
     "file": "docs/QUEUE.md",
     "sha": "8cf038855c616f6b"},
    {"repo": "salt", "ref": "math/w1-e3-port",
     "file": "docs/blueprints/arc.md",
     "sha": "429bb871b876cbe4"},
    {"repo": "salt", "ref": "math/w1-e3-port",
     "file": "docs/exploration/wf3-waveb-design.md",
     "sha": "4a6445edfc087eab"},
    {"repo": "salt", "ref": "math/w1-e3-port",
     "file": "docs/exploration/wf3-waveb-design.md",
     "sha": "dace3b578b8b23f8"},
]


def repo_slug() -> str:
    """This repo's name from its origin URL. EXACT match, never a substring --
    two of the three repos this file ships to differ by a suffix."""
    out = subprocess.run(["git", "config", "--get", "remote.origin.url"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    url = out.stdout.strip()
    if not url:
        return ""
    return url.rstrip("/").rsplit("/", 1)[-1].removesuffix(".git")


def pins_for(slug: str, pins: list) -> list:
    """EXACT repo match, never a substring — two of the three repos this file
    ships to differ by a suffix, so a substring selector hands one repo's
    grant to another. Parameterised so the self-test drives the SELECTOR, not
    the data."""
    return [e for e in pins if e["repo"] == slug]


def active_exemptions() -> list:
    """Only the pins granted for THIS repo. Elsewhere the list is empty and the
    gate behaves as though no exemption exists -- which is correct: the ruling
    exempted five sites in one repository, not five strings everywhere."""
    return pins_for(repo_slug(), EXEMPT)


def line_sha(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()[:16]


def partition(findings, exempt):
    """Split findings into (violations, exempted) by BYTE-EXACT line hash.

    A finding is exempted only when its file AND the sha of its exact line both
    match a pin. One changed character produces a different sha and the finding
    survives as a violation -- which is the whole mechanism, not a side effect.
    """
    pins = {(e["file"], e["sha"]) for e in exempt}
    viol, exm = [], []
    for f in findings:
        ident, what, line = f
        (exm if (ident, line_sha(line)) in pins else viol).append(f)
    return viol, exm


def audit_pins(exempt):
    """(intact, drifted, unresolvable, local_only) -- does each pin still match?

    ⛔ RESTORED 2026-08-31 (desk row I(b)): the port that made this file
    byte-identical across the three repos took the SIBLING'S older version,
    and both documented repairs below returned as live regressions — the dead
    `ref` knob (with main() again paying it tribute) and local-ref-first
    resolution. A port inherits the destination's repairs, or it deletes
    them; the fixture arms in the self-test are what make this stick.

    THE ARM A DELTA SCAN CANNOT HAVE. If a preserved line is deleted or edited,
    a delta of the same push may show nothing at all; the pin stops resolving,
    and only a look at the tree can say so. A pin whose ref is not present in
    this checkout is UNRESOLVABLE, never 'intact' -- reported, never assumed.

    ⛔ THERE IS DELIBERATELY NO `ref` PARAMETER, AND THAT IS A REPAIR. This
    function shipped as `audit_pins(exempt, ref="HEAD")`, and `main()` dutifully
    passed it the scanned range's endpoint -- while the first statement of the
    loop below rebound that same name to None. The argument was discarded before
    it was ever read: driven with 'HEAD', a garbage ref, '' and None, all four
    returned the identical verdict. Behaviour was right (each pin is audited at
    ITS OWN ref, which is what the ruling scopes), but the signature advertised a
    scoping knob that did not exist and the call site paid it tribute, so a
    reader of `main()` came away believing this audit was bounded by the push.
    AN INTERFACE THAT ADVERTISES A CAPABILITY IT DOES NOT HAVE IS A DEAD ARM
    WEARING A DRIVEN ARM'S SIGNATURE -- the shape this file names 'decoy' three
    times, found in the second arm written to be the independent one. The
    loop-local is `found_ref` now so the shadow cannot silently return.
    """
    intact, drifted, unresolvable, local_only = [], [], [], []
    for e in exempt:
        # ⛔ THE REF AND THE FILE ARE SEPARATE QUESTIONS, AND CONFLATING THEM
        # FAILS OPEN. First draft treated "git show ref:file failed" as
        # UNRESOLVABLE, which is right when the REF is absent (this checkout
        # simply does not have that branch) and WRONG when the ref is present
        # and the FILE was deleted -- that is the preserved record being
        # destroyed, reported as "not applicable". Found by driving the arm.
        # ⛔ THE PUBLISHED REF FIRST, AND THE ORDER IS THE WHOLE POINT. The
        # ruling preserved sites on a PUBLISHED branch, so origin/<ref> is the
        # object it scoped; a bare local branch of the same name is a DIFFERENT
        # OBJECT. This resolved the bare ref first until 08/26, and both
        # directions were wrong -- measured, not reasoned: with the published
        # line DESTROYED and a stale local checkout still holding it, the gate
        # returned INTACT. A false green on a firewall gate, produced by the
        # adjacent-object trap inside the function written to defend against it.
        found_ref, from_local = None, False
        # row 292 (kent's F4 on saltbench #533): each candidate by its FULL name. Spelled bare, a tag named origin/<ref> outranked the
        #   remote-tracking ref and a tag named <ref> the local branch (self-test 4f), the adjacent-object trap one level down.
        for cand, is_local in ((f'refs/remotes/origin/{e["ref"]}', False), (f'refs/heads/{e["ref"]}', True)):
            if subprocess.run(["git", "rev-parse", "--verify", "--quiet", cand],
                              capture_output=True).returncode == 0:
                found_ref, from_local = cand, is_local
                break
        if found_ref is None:
            unresolvable.append(e)          # the branch is not in this checkout
            continue
        if from_local:
            # Resolved, but NOT from the published record. Reported so a
            # local-only verdict cannot read as a statement about what is
            # published -- naming the object the answer is about.
            local_only.append(e)
        blob = subprocess.run(["git", "show", f'{found_ref}:{e["file"]}'],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        if blob.returncode != 0:
            drifted.append(e)               # ref IS here and the FILE is gone
            continue
        if any(line_sha(l) == e["sha"] for l in blob.stdout.splitlines()):
            intact.append(e)
        else:
            drifted.append(e)
    return intact, drifted, unresolvable, local_only


def finding_lines(rows) -> list[str]:
    """(ident, what, line) -> the printable report, one entry per finding.

    SHARED BY EVERY FAIL PATH — armed and unarmed — so no path can regress
    into a bare count. Row I(c), 08/31: both unarmed-FAIL paths printed
    'carries N finding(s)' and N was the entire report — the reader was sent
    to arm a baseline over findings nobody had named. A count is not a scope;
    the verdict carries its scope or it carries nothing."""
    out = []
    for ident, what, line in rows:
        out.append(f"  {ident}  {what}")
        if line:
            # ⛔ THE MATCHED TEXT IS NEVER PRINTED — council 2026-09-17 ⑲, desk PX.
            #    These verdicts land in PUBLIC CI logs. Until this landed the line
            #    was echoed as `line[:110]`, TRUNCATED AND NOT REDACTED, and it had
            #    already fired 25 times across 4 public repos (salt · saltworks ·
            #    saltbench · jas), 228 echoed lines, most recent the same day.
            #    The LABEL line above carries identity and shape, which is what a
            #    reader needs in order to act.
            #    ⭐ THE DIGEST IS `line_sha`, THE SAME KEY THE BASELINES AND PINS
            #    ARE STORED UNDER — so the withheld line is not merely
            #    distinguishable, it is LOOKUP-ABLE: an operator reads this digest
            #    straight into a pin or a baseline row without ever needing the
            #    text. A digest nobody can act on would have satisfied the ruling
            #    and helped no one.
            #    ⭐ IT ALSO CLOSES A SECOND HAZARD FOR FREE: a slice of arbitrary
            #    text can emit a PARTIAL UTF-8 CHARACTER, which makes the
            #    interactive grep refuse the WHOLE FILE and return a silent false
            #    zero. Emitting no slice at all cannot do that.
            out.append(f"      text withheld — len={len(line)} line_sha={line_sha(line)}")
    return out


def _commits_with_encoding(rev_range: str) -> list[tuple[str, str, str]]:
    """(sha, encoding, message) for every commit in `rev_range`, newest first."""
    out = subprocess.run(
        ["git", "log", "--no-show-signature", "--encoding=UTF-8", "--format=%H%x00%e%x00%B%x00", rev_range],
        capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
    ).stdout
    # NUL between the fields, the one byte that git prints in no message: a mark of our own stands in a message as soon as
    # somebody writes it there, and what followed it was not read (scripts/push_shapes_test.py, alone_*). The two options before the
    # format: log.showSignature puts gpg's words before %H, and i18n.logOutputEncoding=UTF-16 leaves no line that a pattern knows.
    toks = out.split("\0")
    return [(sha.strip(), enc.strip(), body.strip("\n")) for sha, enc, body in zip(toks[0::3], toks[1::3], toks[2::3]) if sha.strip()]


def commit_messages(rev_range: str) -> list[tuple[str, str]]:
    """(sha, message) for every commit in `rev_range`, newest first."""
    return [(sha, body) for sha, _, body in _commits_with_encoding(rev_range)]


def non_utf8_encodings(rev_range: str) -> list[tuple[str, str]]:
    """(sha, encoding) for commits declaring a non-UTF-8 encoding header."""
    return [(sha, enc) for sha, enc, _ in _commits_with_encoding(rev_range) if enc and enc.lower() not in ("utf-8", "utf8")]


def range_is_two_dot(rev_range: str) -> bool:
    """`git log HEAD` means every commit; `git diff HEAD` means the WORKING TREE.

    THE SAME ARGUMENT NAMES TWO DIFFERENT THINGS TO THE TWO COMMANDS THIS GATE
    RUNS, and the divergence is silent. Caught while porting: run against a
    clean clone with `--range HEAD`, the message arm scanned 2142 commits and
    the file arm scanned NOTHING -- and the summary line printed
    "0 added lines scanned", which reads as a clean measurement of a real scan.

    A zero that means "I could not look" and a zero that means "nothing was
    there" are the same number. So the file arm now declares which it is.
    """
    return ".." in rev_range


# EVERY DIFF THAT A VERDICT READS (salt's cure, from gemini and math-gemini, 2026-12-24). git prints "Binary files differ" in place of
# the lines when an attribute says so (a .gitattributes in the pushed tree itself, `*.md -diff`), when a NUL byte stands in the file, or
# under a driver; diff.noprefix and diff.dstPrefix take the "b/" away from the name; git quotes a name that holds a letter outside ASCII;
# diff.relative shows only the folder that git stands in; diff.renames=copies prints no line of a file that was copied, and with `false`
# a file that only moved is charged for all of its lines. The options leave none of these to the repository or to the reader's own
# configuration. (A name with a tab, a quotation mark or a backslash is still printed in git's quotes; its lines are read.)
ADDED_DIFF = ["git", "-c", "core.quotePath=false", "diff", "--text", "--no-ext-diff", "--no-textconv", "--src-prefix=a/",
              "--dst-prefix=b/", "--unified=0", "--no-color", "--no-relative", "-M"]


def _stream_added(argv: list[str]):
    """(path, added text) for every added line of the diff that `argv` prints, read through a pipe.

    ⛔ THE DIFF IS NEVER HELD WHOLE (port of jyh/vir#67; the memory arm of the self-test). A `+` line is a line of the
    FILE only behind its `@@`: a text that begins with "++" prints as "+++", which is a header only before it. The text is then
    split again at every other line-break character (a carriage return, a form feed, U+2028), so what stands behind one is read too.
    ⛔ A GIT ERROR RAISES (self-test arm 14): CalledProcessError with git's own words, after the stream is
    drained so that git can never block on a full pipe. Until 2026-11-14 the exit code went unread, and a diff that git could not
    produce read as a commit that added nothing."""
    with tempfile.TemporaryFile() as err:
        p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=err)
        path = "?"
        with io.TextIOWrapper(p.stdout, encoding="utf-8", errors="replace", newline="\n") as out:
            hunk = False
            for physical in out:
                line = physical.rstrip("\n").replace("\0", "")      # what stands between the letters of UTF-16, as gate_scan.py reads it
                if line.startswith(("diff --git ", "@@")):
                    hunk = line.startswith("@@")
                elif not hunk and line.startswith("+++ "):
                    path = line[4:].removesuffix("\t").removeprefix("b/")   # git ends a name that holds a blank with a tab
                elif hunk and line.startswith("+"):
                    yield from ((path, part) for part in line[1:].splitlines() or [""])
        rc = p.wait()
        if rc != 0:
            err.seek(0)
            raise subprocess.CalledProcessError(rc, argv, stderr=err.read().decode("utf-8", "replace"))


def added_lines(rev_range: str) -> list[tuple[str, str]]:
    """(path:line-ish, added text) for lines this delta ADDS to tracked files.

    WHY ADDED LINES AND NOT WHOLE FILES. The sibling trailer gate scans whole
    tracked files, and can, because its forbidden population is zero. This
    one's is not: ~50 files already carry these shapes from before the ruling.
    Scanning whole files would red on a file somebody merely touched, which
    punishes the wrong commit and teaches the gate is noise. A delta scan
    charges each commit for what it ADDS.

    A deletion is never a finding: removing a forbidden path is the repair.
    """
    return list(_stream_added([*ADDED_DIFF, rev_range]))


def scan(rows: list[tuple[str, str]], shapes=None) -> list[tuple[str, str, str]]:
    """(id, what, line) for every violation found: of FORBIDDEN, or of the shapes given."""
    bad = []
    for ident, body in rows:
        for pattern, what in (FORBIDDEN if shapes is None else shapes):
            m = pattern.search(body)
            if m:
                line, at = m.group(0), 0        # a match over two lines is named by its own text
                for l, whole in zip(body.splitlines(), body.splitlines(keepends=True)):
                    if at <= m.start() and m.end() <= at + len(l):
                        line = l
                        break
                    at += len(whole)
                bad.append((ident, what, line.strip()))
    return bad


def mainline(rev_range: str, name=None) -> tuple:
    """What this range did not make public: ([the trees that were public before it], {its commits that the default branch has already}).
    The default branch is the one the caller names (the workflow knows it). With no name it is main or master, whichever origin has.
    The trees: every commit outside the range that one of its commits grew from, its start among them, and the default branch's ref. Where
    there is no such ref, or the range's own tip is on it, the range IS what the default branch received: no ref, and nothing landed."""
    def git_out(*a):
        return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout.split()
    default = ["refs/remotes/origin/" + n for n in (("main", "master") if name is None else (name,))]     # git takes each as a folder too: a branch master/x is no default branch
    refs = [f for f in git_out("for-each-ref", "--format=%(refname)", *default) if f in default]
    new = git_out("rev-list", rev_range, "--not", *refs) if refs else []
    trees = [c[1:] for c in git_out("rev-list", "--boundary", rev_range) if c.startswith("-")]
    return (trees + refs, set(git_out("rev-list", rev_range)) - set(new)) if new else (trees, set())


def not_landed(name=None, cwd=None):
    """HEAD's commits that origin's default branch does not have: a row of an accepted list believes nothing in them. A push is read once, so
    with the leak and its row on one branch the first push was red and the next one green (row 481). `name` is that branch's; an origin without a
    branch of that name has none of them. None: no name is given and origin has no main or master here, so nobody was asked."""
    def git_out(*a):
        return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout.split()
    default = ["refs/remotes/origin/" + n for n in (("main", "master") if name is None else (name,))]
    have = [f for f in git_out("for-each-ref", "--format=%(refname)", *default) if f in default]
    return set(git_out("rev-list", "HEAD", "--not", *have, "--")) if have or name is not None else None


def landed_words(early: int, fresh) -> str:
    """What a scan of the whole history prints about that question: how many findings it did not accept, or that nobody was asked."""
    if fresh is None:
        return "NOT ASKED: origin has no main or master in this clone, so whether an accepted commit is public is not known."
    return (f"{early} finding(s) stand in the accepted list, and origin's default branch does not have the commit: "
            "a row accepts what is public already, never what a branch brings.") if early else ""


def only_new(hits: list, trees: list) -> list:
    """The hits whose line stands in no tracked file of these commits. A line that is moved, or indented anew, was public before.

    LIMIT: `_stream_added` and gate_scan.py take the NULs out of a new line before they ask here, so a copy of an old line that has one is refused
    all the same: too much, never too little."""
    want = sorted({line for _, _, line in hits})
    if not want or not trees:
        return hits
    p = subprocess.run(["git", "grep", "-a", "-h", "--no-line-number", "--no-column", "--no-color", "-F", "-f", "-", *trees, "--", ":/"],
                       input="\n".join(max(re.split("[\0\ufffd]", l), key=len) for l in want) + "\n", capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode > 1:                # 1 is "no match"; anything else is "could not look"
        raise subprocess.CalledProcessError(p.returncode, p.args, stderr=p.stderr)
    held = {l.strip() for l in p.stdout.splitlines()}
    return [h for h in hits if h[2] not in held]


def _is_empty_scan_fatal(rows) -> bool:
    """The fail-closed rule, as a function so the self-test can prove it."""
    return len(rows) == 0


def is_shallow() -> bool:
    out = subprocess.run(["git", "rev-parse", "--is-shallow-repository"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    return out.stdout.strip() == "true"


# ---------------------------------------------------------------- the self-test's git environment
# git hands a hook GIT_* variables: every commit hook gets GIT_INDEX_FILE (an absolute path under `git commit -a` and in
# a linked worktree), and in a linked worktree GIT_DIR as well; any caller can export either. A `git init`, `add`,
# `commit` or `config` that inherits them acts on THAT repository or index, whatever directory it was pointed at. So the
# self-test runs with every GIT_* variable dropped except the identity ones, and proves the drop on a victim: a scratch
# repository is planted in GIT_DIR and GIT_INDEX_FILE before the drop and must be byte-identical after the body. The
# victim's own build is proven the same way: an OUTER repository, written by hand (no git call, so no guard of its own), is
# planted in GIT_DIR first and must be byte-identical too, so that deleting the build's guard (env=clean) writes it and reds
# the self-test, with no caller of CI's own. GIT_INDEX_FILE is planted beside it only to shadow the caller's index. The
# functions under test are not changed: outside the self-test a caller's GIT_DIR is honoured as before. LIMIT: the
# victim proves the drop for git calls that read `os.environ` while the body runs. An environment copied at import, or
# bound as a default argument, is outside it: a git call handed one acts on the caller's GIT_DIR, the victim stays
# byte-identical, and the self-test can stay green. (This block is the same text in every script that carries it.)
_GIT_IDENTITY = ("GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_AUTHOR_DATE",
                 "GIT_COMMITTER_NAME", "GIT_COMMITTER_EMAIL", "GIT_COMMITTER_DATE",
                 "GIT_NO_REPLACE_OBJECTS", "GIT_GRAFT_FILE")      # a gate that reads history sets these two where it begins


def _git_free_self_test(body):
    """Run `body()` (a self-test) with no caller GIT_* variable but the identity ones and the two that a gate sets itself; red if the planted victim changed."""
    import hashlib
    import os
    import shutil
    import subprocess
    import tempfile

    def digest(top):
        h = hashlib.sha256()
        for d, dirs, files in os.walk(top):
            dirs.sort()
            for f in sorted(files):
                p = os.path.join(d, f)
                h.update(os.path.relpath(p, top).replace(os.sep, "/").encode("utf-8", "surrogateescape") + b"\0")
                with open(p, "rb") as fh:
                    h.update(hashlib.sha256(fh.read()).digest())
        return h.hexdigest()

    clean = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") or k in _GIT_IDENTITY}
    saved = {k: v for k, v in os.environ.items() if k.startswith("GIT_")}
    tmp = tempfile.mkdtemp(prefix="selftest-victim-")
    try:
        outer = os.path.join(tmp, "outer")
        os.makedirs(os.path.join(outer, ".git", "objects"))
        os.makedirs(os.path.join(outer, ".git", "refs", "heads"))
        with open(os.path.join(outer, ".git", "HEAD"), "w", encoding="utf-8") as fh:
            fh.write("ref: refs/heads/main\n")
        outer_before = digest(outer)
        os.environ["GIT_DIR"] = os.path.join(outer, ".git")
        os.environ["GIT_INDEX_FILE"] = os.path.join(outer, ".git", "index")
        victim = os.path.join(tmp, "victim")
        os.makedirs(victim)
        with open(os.path.join(victim, "precious.txt"), "w", encoding="utf-8") as fh:
            fh.write("the victim's one file\n")
        # gc.auto / maintenance.auto OFF: a commit otherwise starts `git maintenance run --auto --detach`, whose
        # objects/maintenance.lock can outlive the commit and be read by `before` (a false victim red, 2026-12-04).
        g = ["git", "-C", victim, "-c", "user.name=victim", "-c", "user.email=victim@example.invalid",
             "-c", "commit.gpgsign=false", "-c", "gc.auto=0", "-c", "maintenance.auto=false"]
        for a in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "the victim's only commit"]):
            r = subprocess.run(g + a, env=clean, capture_output=True)
            if r.returncode != 0:
                print("SELF-TEST FAIL: the victim repository could not be built (git " + a[0] + " rc "
                      + str(r.returncode) + "), so the self-test's git environment is unproven")
                return 1
        before = digest(victim)
        os.environ["GIT_DIR"] = os.path.join(victim, ".git")
        os.environ["GIT_INDEX_FILE"] = os.path.join(victim, ".git", "index")
        dropped = [k for k in os.environ if k.startswith("GIT_") and k not in _GIT_IDENTITY]
        for k in dropped:
            del os.environ[k]
        print("self-test git environment: " + str(len(dropped)) + " GIT_* variable(s) dropped, a victim's GIT_DIR and "
              "GIT_INDEX_FILE among them; the victim is compared after the body", flush=True)
        changed = True
        try:
            rc = body()
        finally:
            changed = digest(victim) != before
            wrote_outer = digest(outer) != outer_before
            for k in [k for k in os.environ if k.startswith("GIT_")]:
                del os.environ[k]
            os.environ.update(saved)
            if changed:
                print("SELF-TEST FAIL: the self-test WROTE to the repository GIT_DIR named (the planted victim is not "
                      "byte-identical after the body): a git call of the self-test inherited the caller's GIT_* variables",
                      flush=True)
            if wrote_outer:
                print("SELF-TEST FAIL: the self-test WROTE to the OUTER repository planted before the victim's build "
                      "(not byte-identical after the body): a git call of the victim's build inherited the caller's "
                      "GIT_* variables", flush=True)
        return (rc or 1) if changed or wrote_outer else rc
    finally:
        for k in [k for k in os.environ if k.startswith("GIT_")]:
            del os.environ[k]
        os.environ.update(saved)
        shutil.rmtree(tmp, ignore_errors=True)


def self_test() -> int:
    return _git_free_self_test(_self_test_inner)


def _self_test_inner() -> int:
    """BOTH ARMS DRIVEN BEFORE TRUST. A planted path must FAIL; a role-worded
    message must PASS. The fixtures are the three real instances that were
    measured in this repository after the ruling — not invented shapes."""
    failures = []
    # The checkout's own accepted lists, as they stand before the first arm. Arm 16 reads them again at the end.
    own16 = {v: _file_mark(globals()[v]) for v in ("BASELINE", "HIST_BASELINE", "MSG_BASELINE")}

    # 1. THE EMPTY SET, FIRST. A scan with nothing in it must not read as clean.
    if scan([]) != []:
        failures.append("scan([]) should find nothing to report")

    # 1b. A PATH THAT ENDS AT A ROOT, ITS BOUNDED FORM (row 450). The reference is the form it replaced, without bounds: the same verdict
    #     on random strings of the pieces such a path is made of. Then every shape on long clean lines, in this process's own CPU seconds
    #     (a busy machine does not move them): 64,000 characters cost about 0.01 s each, and took the old form seconds. Two lengths are
    #     compared, for a limit in seconds let one lost bound go (row 454): twice the length is twice the time, and four times without a
    #     bound. Under a tenth of a second the ratio says nothing. A red line keeps the root to itself: this output is a public CI log.
    ref1b = re.compile(rf"(?:(?:~|\.\.?|{_PSEG}:~?)(?:{_SEP}{_PSEG})*|{_PSEG}{_SEP}{_PSEG}|(?<![A-Za-z0-9_.>~$:-])(?:{_SEP}{_PSEG})+)"
                       rf"{_SEP}(?:{_ROOT_ALT}){_END_NAME}(?!{_SEP}[A-Za-z0-9_.-])|(?<=[A-Za-z0-9>_-]):(?:{_ROOT_ALT}){_END_NAME}")
    new1b, rnd1b = FORBIDDEN[1][0], random.Random(407)      # the entry that a scan asks, with the quick test in front of it
    root1b = next(r for r in _ROOT_ALT.split("|") if re.fullmatch(r"[a-z0-9-]+", r))
    bits1b = ["/", "/", "/", "\\", "~", ".", "..", ":", "a", "b1", "$", ">", "-", " ", "(", "_", ",", root1b, "/" + root1b, "/" + root1b]
    said1b = [0, 0]
    for _ in range(30000):
        s1b = "".join(rnd1b.choice(bits1b) for _ in range(rnd1b.randint(1, 12)))
        want1b = bool(ref1b.search(s1b)); said1b[want1b] += 1
        if bool(new1b.search(s1b)) != want1b:
            failures.append(f"the bounded form of a path that ends at a root must say what the unbounded one says ({want1b}) of {s1b.replace(root1b, '<root>')!r}")
            break
    if min(said1b) < 3000:
        failures.append(f"the random strings must hold both verdicts often, or the comparison tests nothing: {said1b}")
    for unit1b in ("x", "./", "/", "a/", "a:", "~/", ".", "\\", "a-", "a.b-", "a$", "a>", " ", "jyh/" + root1b + " "):
        for pat1b, what1b in FORBIDDEN + NEW_ONLY:
            t1b = []
            for n1b in (32000, 64000):
                line1b = unit1b * (n1b // len(unit1b)) + " jyh/" + root1b
                t1b.append(-time.process_time()); pat1b.search(line1b); t1b[-1] += time.process_time()
                if t1b[-1] > 2 or (n1b > 32000 and t1b[1] > max(0.1, 3 * t1b[0])):
                    failures.append(f"{what1b}: {' and '.join(f'{t:.2f}' for t in t1b)} CPU seconds on a line of 32,000 characters and of twice as many "
                                    f"({unit1b.replace(root1b, '<root>')!r} again and again); a push waits for it")
                    break
    for pat1b, what1b in NEW_ONLY:
        t1b = []
        for n1b in (4000, 8000):
            t1b.append(-time.process_time()); pat1b.search(_LIST + "a" + "_" * n1b); t1b[-1] += time.process_time()
            if t1b[-1] > 0.5 or (n1b > 4000 and t1b[1] > max(0.05, 3 * t1b[0])):
                failures.append(f"{what1b}: {' and '.join(f'{t:.2f}' for t in t1b)} CPU seconds on 4,000 and 8,000 underscores behind the list's name")
                break
    # 1c. THE LINE THAT A FINDING NAMES is the one the match stands in. The matched text can stand in a clean line above it.
    if [h[2] for h in scan([("x", f"docs: x\n\nsee a/b/{root1b}s here\nand a/b/{root1b}\n")])] != [f"and a/b/{root1b}"]:
        failures.append("scan() must name the line that holds the finding, not a clean one above it that holds the matched text too")
    if [h[2] for h in scan([("x", "a b\nc d\n")], [(re.compile("b\nc"), "two lines")])] != ["b\nc"]:
        failures.append("scan() must name a finding over two lines by its own text")
    if not _is_empty_scan_fatal([]):
        failures.append("an empty scan must be FATAL, not green")

    # 2. ARM ONE — THE REAL INSTANCES. These three are verbatim fragments of
    #    commit messages that actually landed here after the ruling stamp.
    real = [
        # message arm -- the gate author's own commit, 3h26m after the ruling
        ("4787935", "AND 0 inside every .pdf in " + _SEAT + "/papers -- the control word"),
        # message arm -- 1 minute 41 seconds after the ruling
        ("5466ad9", "citations verified against " + _SEAT + "/briefs/kit-revision-0813.md"),
        # FILE arm -- 7 minutes after the ruling, and INVISIBLE to a
        # message-only census. This fixture exists because the hand census
        # missed it and the gate did not.
        # ⛔ LINE ANCHOR BLINDED 08/31 (row I(e), a sibling seat's audit): the
        # real instance carried a real line number, and this file published it
        # -- assembled parts dodge the SCANNER, not the READER, and a line
        # anchor is a pointer INTO the record's contents (this file's own
        # doctrine, above). The matched span (the path) is byte-identical, so
        # the fixture drives the same shape; only the anchor is synthetic.
        ("ee5a84a", "the council ruled this sitting (`" + _SEAT
                    + "/briefs/2026-08-19-maestro-night-bank.md:9999`)"),
        # historical, kept as the only specimen of the kit-surface shape
        ("c9d3b50", "the kit copy at ~/" + _KIT + "/bus_watch.sh"),
    ]
    for ident, text in real:
        if not scan([(ident, text)]):
            failures.append(f"real instance {ident} must be caught")
    # Count DISTINCT ROWS caught, never findings: one string can legitimately
    # match two shapes (an absolute kit path is also a path into a private repo),
    # and a findings-count assertion would fail on a correct gate.
    if len({b[0] for b in scan(real)}) != len(real):
        failures.append(f"all {len(real)} real instances, got "
                        f"{len({b[0] for b in scan(real)})}")

    # 3. ARM ONE, continued — one planted specimen per remaining shape.
    planted = [
        ("p-emp", "see " + _EMPLOYER[0] + "/notes/x.md"),
        ("p-priv", "see " + _PRIVATE_PROJ[1] + "/design/y.md"),
        # ⛔⛔ THE PLANT MUST NOT SHARE A CONSTANT WITH THE PATTERN. This row read
        #   `"~/.claude-" + _SEAT + "-evidence/…"` against a pattern built from that SAME `_SEAT`,
        #   so BOTH SIDES MOVED TOGETHER and the arm matched whatever the pattern happened to be.
        #   ⇒ 🔑 IT TESTED STRING CONCATENATION, NOT THE PATTERN, AND WOULD HAVE BEEN GREEN FOR
        #     EVERY FUTURE CONVENTION TOO.
        #   ⭐ The splits below are deliberately DIFFERENT from `_CFG_SEGS`' splits ("ac"+"count"
        #     vs "acc"+"ount"), so editing one cannot silently keep the other in step. The names
        #     are SYNTHETIC — no real config directory is spelled in a public tree.
        ("p-cfg", "config lives in ~/.claude-" + "ac" + "count" + "-EXAMPLE/settings.json"),
        ("p-cfg-short", "config lives in ~/.claude-" + "a" + "cct" + "-EXAMPLE/settings.json"),
        ("p-cfg-old", "config lives in ~/.claude-" + "se" + "at" + "-EXAMPLE/settings.json"),
        # DESK AKY (d): the segment is STRUCTURAL, so any lower-case word must be caught, never only the words a list names. The
        #   words are NEUTRAL, chosen for no lane; the second only BEGINS with the excepted segment, so the exception must end at its `-`.
        ("p-cfg-any", "config lives in ~/.claude-" + "quar" + "tz" + "-EXAMPLE/settings.json"),
        ("p-cfg-prefix", "config lives in /Users/x/.claude-" + "bench" + "mark" + "-EXAMPLE/projects/x.jsonl"),
        # The follow-up (kent's #1006 read, MED-1 and LOW-2): the Bedrock exception is `anthropic` exactly, so a dir name merely
        #   ENDING in letters is still caught; and the segment has no length bound, one letter or thirteen.
        ("p-cfg-topic", "config lives in ~/topic.claude-" + "quar" + "tz" + "-EXAMPLE/settings.json"),
        # A word that only ENDS in the excepted one is not it, and a listed segment is caught whatever stands before it (a non-author read of
        #   saltbench #539, 2026-12-21: all five passed, and the three with a listed segment were caught before the exception was added).
        ("p-cfg-phil", "config lives in ~/phil" + "anthropic.claude-" + "quar" + "tz" + "-EXAMPLE/settings.json"),
        ("p-cfg-phil-listed", "config lives in ~/phil" + "anthropic.claude-" + "ac" + "count" + "-EXAMPLE/settings.json"),
        ("p-cfg-hyphen", "config lives in ~/my-anthropic.claude-" + "quar" + "tz" + "-EXAMPLE/settings.json"),
        ("p-cfg-digit", "config lives in ~/9anthropic.claude-" + "quar" + "tz" + "-EXAMPLE/settings.json"),
        ("p-cfg-underscore", "config lives in ~/my_anthropic.claude-" + "quar" + "tz" + "-EXAMPLE/settings.json"),
        ("p-cfg-word-listed", "config lives in ~/anthropic.claude-" + "ac" + "count" + "-EXAMPLE/settings.json"),
        ("p-cfg-word-short", "config lives in ~/anthropic.claude-" + "a" + "cct" + "-EXAMPLE/settings.json"),
        ("p-cfg-one", "config lives in ~/.claude-" + "q" + "-EXAMPLE/settings.json"),
        ("p-cfg-long", "config lives in ~/.claude-" + "constel" + "lation" + "-EXAMPLE/settings.json"),
        # The bus-citation arm needs A line number, never THAT line number --
        # the anchor below is synthetic for the same reason as ee5a84a's.
        ("p-bus", "as minuted at " + _BUS.replace(chr(92), "") + ":99999"),
        # THE FOUR SHAPES THAT WERE BLIND UNTIL 08/25. Assembled, never spelled.
        ("p-bslash", "see " + _SEAT + chr(92) + "briefs" + chr(92) + "x.md"),
        # THE PAIRED OPPOSITE of c-dot-scratch: a SLASH immediately before the root is a
        # REAL absolute path into the private record and MUST still fire. The 09/09 guard
        # excludes a preceding DOT and deliberately not a preceding SLASH; without this
        # arm, widening that class would pass every test in this file.
        ("p-abs-root", "see /Users/x/projects/claude/" + _SEAT + "/briefs/x.md"),
        ("p-mixed", "see " + _SEAT + chr(92) + _ROOTLESS[0] + "/x.md"),
        ("p-unc", "see " + chr(92)*2 + "host" + chr(92) + _SEAT + chr(92) + "briefs"),
        ("p-drive", "see C:" + chr(92) + "Users" + chr(92) + "j" + chr(92)
                    + _SEAT + chr(92) + "briefs" + chr(92) + "x.md"),
        # CRLF was already caught; kept as a control so a future edit cannot
        # silently lose it.
        ("p-crlf", "see " + _SEAT + "/briefs/x.md" + chr(13)),
        # THE DURABLE LOCAL TIER (root born 08/25). Only the QUALIFIED forms;
        # the bare word is the declared hole and is controlled for below.
        ("l-qual", "see projects/claude/" + _LOCALWORD + "/x.md"),
        ("l-qual-bs", "see projects" + chr(92) + "claude" + chr(92)
                      + _LOCALWORD + chr(92) + "x.md"),
        ("l-repo", "the bare repo " + _LOCALWORD + ".git"),
        ("l-vol", "/Volumes/Content HD/" + "Salt" + "works/archives"),
        # 2026-10-24 (O54 S3): the NAS home. Split differently from `_NASHOME` ("v"+"olume1") so the plant never shares a constant with the pattern.
        ("l-nas", "the bare repo on /v" + "olume1/git/" + "Salt" + "works/archives"),
        ("l-nas-host", "pushed to oto" + "rongo:/v" + "olume1/git/" + "Salt" + "works/x.git"),
        ("l-nas-bs", "see " + chr(92) + "v" + "olume1" + chr(92) + "git" + chr(92) + "Salt" + "works" + chr(92) + "x.git"),
        # ⛔⛔ ROW VD (2026-09-22): the two ordinary-word private trees born at council 2026-09-18, and the social
        #   seat's run directory. Split DIFFERENTLY from `_LOCALONLY` ("hom"+"e" vs "ho"+"me") so that editing one
        #   cannot silently keep the other in step — the plant must never share a constant with the pattern.
        ("vd-home", "see projects/claude/" + "hom" + "e" + "/docs/x.md"),
        ("vd-social", "see projects/claude/" + "so" + "cial" + "/src/x.py"),
        ("vd-social-bs", "see projects" + chr(92) + "claude" + chr(92) + "so" + "cial" + chr(92) + "x.md"),
        ("vd-home-repo", "the bare repo " + "hom" + "e" + ".git"),
        ("vd-social-repo", "pushed to Saltworks/" + "so" + "cial" + ".git"),
        # 2026-09-27: content + studio (born 2026-09-26), qualified forms only. Split differently from `_LOCALONLY`
        #   ("co"+"ntent" vs "con"+"tent") so the plant never shares a constant with the pattern.
        ("cs-content", "see projects/claude/" + "co" + "ntent" + "/docs/x.md"),
        ("cs-content-bs", "see projects" + chr(92) + "claude" + chr(92) + "co" + "ntent" + chr(92) + "x.md"),
        ("cs-content-repo", "pushed to Saltworks/" + "co" + "ntent" + ".git"),
        ("cs-studio", "see projects/claude/" + "st" + "udio" + "/src/x.py"),
        ("cs-studio-bs", "see projects" + chr(92) + "claude" + chr(92) + "st" + "udio" + chr(92) + "x.md"),
        ("cs-studio-repo", "the bare repo " + "st" + "udio" + ".git"),
        # 2026-10-09: jaguar (the private-lane tree), qualified forms only. Split differently from `_LOCALONLY`.
        ("ja-jaguar", "see projects/claude/" + "ja" + "guar" + "/notes/x.md"),
        ("ja-jaguar-bs", "see projects" + chr(92) + "claude" + chr(92) + "ja" + "guar" + chr(92) + "x.md"),
        ("ja-jaguar-repo", "pushed to Saltworks/" + "ja" + "guar" + ".git"),
        # 2026-12-27: one more name, qualified forms only. Split differently from `_LOCALONLY`.
        ("lp-name", "see projects/claude/" + "le" + "opard" + "/notes/x.md"),
        ("lp-name-bs", "see projects" + chr(92) + "claude" + chr(92) + "le" + "opard" + chr(92) + "x.md"),
        ("lp-name-repo", "pushed to Saltworks/" + "le" + "opard" + ".git"),
        # 2026-10-20: tutor (the coaching tree), qualified forms only. Split differently from `_LOCALONLY`.
        ("tu-tutor", "see projects/claude/" + "tut" + "or" + "/log/x.md"),
        ("tu-tutor-bs", "see projects" + chr(92) + "claude" + chr(92) + "tut" + "or" + chr(92) + "x.md"),
        ("tu-tutor-repo", "pushed to Saltworks/" + "tut" + "or" + ".git"),
        # 2026-11-29: vir is PUBLIC; only its bare-repository form (the pre-rewrite history) is watched. Split differently
        #   from `_BAREONLY`.
        ("vi-vir-repo", "pushed to Saltworks/" + "vi" + "r" + ".git"),
        ("vd-run", "receipts in ~/" + "so" + "cial-run" + "/receipts.tsv"),
        # ROW XK (2026-09-24): the family, the bare tree and three real worktree shapes. Split differently from
        #   `_FAMILY` so the plant never shares a constant with the pattern.
        ("xk-bare", "see projects/claude/" + "saltbench-sys" + "tems" + "/tasks/x.md"),
        ("xk-wt", "tools from /Users/x/" + "saltbench-sys" + "tems-v3-export-2833621" + "/harness"),
        ("xk-wt2", "scorer/walk " + "saltbench-sys" + "tems-v3-gemini-abb7829" + "/harness/systems-v3"),
        ("xk-bs", "at C:" + chr(92) + "saltbench-sys" + "tems-x86r1" + chr(92) + "t.md"),
        # ⛔ A PATH THAT ENDS *AT* A ROOT (systems, 2026-10-16, the helm's item 11): saltbench #354 carried bench's exact line,
        #   unflagged beside two flagged twins, because every pattern above wants a CHILD after the root. Split differently again.
        ("end-host", "studio_export: DONE → <the run box>:~/projects/claude/" + "saltbench-sy" + "stems-v3-export-0d97b68" + " (marker)"),
        ("end-tilde", "dest ~/projects/claude/" + "saltbench-sy" + "stems-v3-export-906775a" + " · 377 files"),
        ("end-scp", "pushed to host:" + "saltbench-sy" + "stems-v3" + " tonight"),
        ("end-url", "https://github.com/jyh/" + "se" + "at" + " is the memory mirror"),
        # kent's read of #355 (2026-10-16 23:49:51): a SENTENCE-FINAL period hid the root; and a RELATIVE sibling path is a location.
        ("end-period", "the export is ~/projects/claude/" + "saltbench-sy" + "stems" + ". Next sentence"),
        ("end-dotdot", "cd ../" + "saltbench-sy" + "stems-v3" + " and build"),
        # kent's delta read of #355 (2026-10-17 00:02:08): ONE directory between the anchor and the root hid it.
        ("end-one-tilde", "dest ~/bench-dry/" + "saltbench-sy" + "stems-v3-export-0d97b68" + " (marker)"),
        ("end-one-tilde2", "dest ~/projects/" + "saltbench-sy" + "stems" + " tonight"),
        ("end-one-host", "copied to host:~/bench-dry/" + "saltbench-sy" + "stems-v3" + " and built"),
        ("end-one-abs", "dest /srv/" + "saltbench-sy" + "stems" + " on the box"),
        # ROOTLESS SHAPES (row J, 08/31). Assembled, never spelled.
        ("r-rl-b", "ruled in " + _ROOTLESS[0] + "/2026-08-30-x.md"),
        ("r-rl-f", "the row in " + _ROOTLESS[1] + "/RULING-x.md"),
        ("r-rl-bs", "see " + _ROOTLESS[1] + chr(92) + "DESK.tsv"),
        # desk AHE: one planted path PER MEMBER, generated, so a member added later is armed by construction.
        *[(f"r-rl-each-{i}", "see " + w + "/x-1.md for the run") for i, w in enumerate(_ROOTLESS)],
        # CUT NAMES (2026-11-30, saltbench #500): a receipt line cut by a column limit ended INSIDE a private tree's name,
        #   under a worktree directory, and every whole-name rule read it clean. Plants are synthetic and split differently.
        ("cut-wt", "ran tasks from /Users/x/projects/clau" + "de/wt/" + "saltbench-s" + "ys"),
        ("cut-direct", "ran tasks from /Users/x/projects/clau" + "de/" + "saltbench-sy" + "st"),
        ("cut-direct-nl", "head\ntasks from /Users/x/projects/clau" + "de/" + "saltbench-sy" + "ste\ntail line"),
        ("cut-crlf", "tasks from /Users/x/projects/clau" + "de/" + "saltbench-" + chr(13)),
        ("cut-slug", "in /Users/x/.cfg/projects/-Users-x-projects-clau" + "de-" + "saltbench-sy" + "ste"),
        ("cut-bs", "at C:" + chr(92) + "u" + chr(92) + "projects" + chr(92) + "clau" + "de" + chr(92) + "saltbench-sy" + "s"),
        ("cut-employer", "see /Users/x/projects/clau" + "de/" + "pcc-" + "bi"),
        ("cut-cfg", "config in ~/.claude-" + "acco" + "u"),
        ("cut-cfg-dash", "config in /Users/x/.claude-" + "ac" + "ct-"),
        # bench's read of #501 (2026-11-30): a cut is usually WRITTEN with a mark or inside delimiters (MED-1); the 2-character bound (LOW-1).
        *[(f"cut-mark-{i}", "see /Users/x/projects/clau" + "de/wt/" + "saltbench-sy" + "s" + m)
          for i, m in enumerate([chr(0x2026), "...", "..", "`", '"', "'", ")", "]", "}", ">", "**", " |", "`)", chr(0x2026) + "`", "...  "])],
        ("cut-mark-cfg", "config in ~/.claude-" + "acco" + "u" + chr(0x2026)),
        ("cut-two", "see /Users/x/projects/clau" + "de/" + "l" + "o"),
    ]
    if len(_ROOTLESS) != 7:
        failures.append(f"the rootless list has {len(_ROOTLESS)} members, expected 7 (desk AHE): a change to it is a change to this arm")
    for ident, text in planted:
        if not scan([(ident, text)]):
            failures.append(f"planted shape {ident} must be caught")

    # 4. ARM TWO — THE COMPLIANT FORMS MUST PASS. A gate that reds the ruled
    #    standard is worse than no gate: it teaches people to route around it.
    clean = [
        ("c-role", "as the helm minuted in its own brief, and the maestro ruled"),
        ("c-role2", "another " + _SEAT + "'s bank carries the superseded value"),
        ("c-bare", "the bus (FLEET.md) is unversioned and outside every git tree"),
        ("c-pub", "docs/QUEUE.md and SaltWorks/Silicon/TT/info.yaml both changed"),
        ("c-pubabs", "/Users/x/projects/claude/saltworks/docs/QUEUE.md is public"),
        ("c-clone", "the clone at " + _SEAT + "s/evidence/saltworks is a PUBLIC path"),
        ("c-word", "the evidence " + _SEAT + " and the silicon " + _SEAT + " agree"),
        ("c-winpub", "C:" + chr(92) + "src" + chr(92) + "saltworks" + chr(92) + "docs"),
        ("c-plural-bs", "the clone at " + _SEAT + "s" + chr(92) + "evidence"),
        # THE DECLARED HOLE, KEPT AS A CONTROL: the ordinary word must never
        # fire, or one sibling repo reds on eight pre-existing occurrences.
        ("c-usr", "installed to /usr/" + _LOCALWORD + "/bin"),
        ("c-usrlib", "on the path /usr/" + _LOCALWORD + "/lib/python3.12"),
        ("c-localprose", _LOCALWORD + "/remote divergence was the cause"),
        # ROW VD's declared hole, kept as controls: the ordinary words must never fire unqualified.
        ("vd-c-runner", "the checkout is at /" + "home" + "/runner/work/x"),
        ("vd-c-homedir", "cd to your " + "home" + " directory and run it"),
        ("vd-c-brew", "brew installs under /opt/" + "home" + "brew/bin"),
        ("vd-c-social", "the " + "social" + " cost of a false alarm"),
        ("vd-c-mid", "docs/" + "social" + "/x.md nests a PUBLIC dir"),
        # 2026-09-27: content + studio are ordinary words and must never fire unqualified.
        ("cs-c-content", "the " + "content" + " of the file"),
        ("cs-c-content-dir", "docs/" + "content" + "/x.md nests a PUBLIC dir"),
        ("cs-c-studio", "a " + "studio" + " apartment"),
        ("cs-c-studio-dir", "open src/" + "studio" + "/main.rs in Visual " + "Studio"),
        # 2026-10-09: jaguar is an ordinary word and must never fire unqualified.
        ("ja-c-jaguar", "a " + "jaguar" + " in the rainforest"),
        ("ja-c-jaguar-dir", "docs/" + "jaguar" + "/x.md nests a PUBLIC dir"),
        # 2026-10-20: tutor is an ordinary word and must never fire unqualified.
        ("tu-c-tutor", "a maths " + "tutor" + " after school"),
        ("tu-c-tutor-dir", "docs/" + "tutor" + "/x.md nests a PUBLIC dir"),
        # 2026-10-31: vir is three letters inside ordinary words and must never fire unqualified, nor as a prefix.
        ("vi-c-words", "a " + "vir" + "tual machine and an en" + "vir" + "onment variable"),
        ("vi-c-dir", "docs/" + "vir" + "/x.md nests a PUBLIC dir"),
        ("vi-c-prefix", "see projects/claude/" + "vir" + "tual/x.md, a different tree"),
        ("vi-c-repo-suffix", "pushed to Saltworks/en" + "vir" + ".git"),
        # 2026-11-29: vir is PUBLIC, so a path into its checkout must pass, like a path into any public repo.
        ("vi-c-public-path", "see projects/claude/" + "vir" + "/frozen/x.lean"),
        ("vi-c-public-path-bs", "see projects" + chr(92) + "claude" + chr(92) + "vir" + chr(92) + "x.md"),
        # ROW XK: the PUBLIC benchmark repo, and the family name in prose, must never fire.
        ("xk-c-public", "see " + "saltbench" + "/harness/systems-v3/x.md"),
        ("xk-c-prose", "the " + "saltbench-sys" + "tems" + " harness runs the cells"),
        ("xk-c-near", "a dir named " + "saltbench-sys" + "temsx" + "/x is not the tree"),
        # item 11's guard: an owner/repo COORDINATE names a repo, it is not a path, and frozen amendments carry it.
        ("end-c-coord", "repo: jyh/" + "saltbench-sy" + "stems" + "          not the public repo"),
        ("end-c-clone", "cd <a clone of jyh/" + "saltbench-sy" + "stems" + ">"),
        ("end-c-reldir", "the tree dir/" + "saltbench-sy" + "stems" + " has no anchor"),
        ("end-c-dotgit", "the bare repo ~/x/" + "saltbench-sy" + "stems" + ".git" + "x is a longer name"),
        ("c-meta", "this gate forbids paths into the private record"),
        # ROOTLESS guards: a bare name stays softened by the ruling; a MID-PATH
        # component of the same ordinary word is the declared consequence of
        # the left guard; the plain English word must never fire.
        ("c-rl-bare", "the " + _ROOTLESS[0] + " directory holds the record"),
        ("c-rl-mid", "docs/" + _ROOTLESS[0] + "/x.md nests a PUBLIC dir"),
        ("c-rl-word", "a " + _ROOTLESS[1] + " of seats sailed at dawn"),
        # desk AHE: the left guard, per member: a mid-path component and a bare name stay clean.
        *[(f"c-rl-mid-{i}", "docs/" + w + "/x.md nests a PUBLIC dir") for i, w in enumerate(_ROOTLESS)],
        *[(f"c-rl-bare-{i}", "the " + w + " directory holds the record") for i, w in enumerate(_ROOTLESS)],
        # ── THE DOT-PREFIXED SCRATCH DIRECTORY, added 2026-09-09 with its defect ──────────
        # A dot-prefixed directory whose name is a root is NOT that root: it is a cell-local
        # scratch dir in this repo's own harness. 23 of 27 findings on a live branch were this
        # shape, against 2 real ones — and the ruled ACCEPT would have baselined one of them
        # as ratified residue. These two arms are why that cannot silently return.
        # ⛔ THEY ARE PAIRED WITH p-abs-root BELOW, DELIBERATELY: a guard that has stopped
        #   matching is indistinguishable from a guard that has stopped working, so the arm
        #   proving the dot is EXCLUDED is worthless without the arm proving the SLASH is not.
        ("c-dot-scratch", "the cell wrote repo/." + _SEAT + "/rt.log"),
        ("c-dot-abs", "planted at /Users/x/cells/0b/repo/." + _SEAT + "/gitprobe-91920"),
        # CUT NAMES, the controls: a PUBLIC name or its prefix at a line end passes, and so does a private prefix that is
        #   not at a line end (the declared limit) or not under the fleet parent.
        ("cut-c-salt", "the clone at /Users/x/projects/claude/salt"),
        ("cut-c-saltb", "the clone at /Users/x/projects/claude/saltbench"),
        ("cut-c-saltpre", "cut at /Users/x/projects/claude/saltb"),
        ("cut-c-seats", "under /Users/x/projects/claude/se"),
        ("cut-c-child", "see /Users/x/projects/claude/saltbench/evidence/x.md"),
        ("cut-c-midline", "/Users/x/projects/clau" + "de/" + "saltbench-sy" + " then more words"),
        ("cut-c-noparent", "the ratio is " + "saltbench-" + "s"),
        ("cut-c-cfgdir", "settings live in ~/.claude"),
        ("cut-c-cfgfile", "see ~/.claude-code"),
        # DESK AKY (d), the two compliant shapes the structural rule must keep passing: the public benchmark's cell config dir (the one
        #   excepted segment) and a plugin manifest path (no `-` after the word).
        ("c-cfg-bench", "the S2-Rust cell runs on ~/.claude-" + "bench" + "-rust"),
        ("c-cfg-plugin", "the manifest is .claude-" + "plugin" + "/plugin.json"),
        # The follow-up (kent's #1006 read, MED-1): a public Bedrock model id names `anthropic.claude-<family>-...`, any region prefix.
        ("c-cfg-bedrock", "the model id is us.anthropic.claude-" + "son" + "net" + "-4-5-v1:0"),
        ("c-cfg-bedrock-bare", "the model id is anthropic.claude-" + "hai" + "ku" + "-4-5-v1:0"),
        ("cut-c-mark-public", "the clone at /Users/x/projects/claude/salt" + chr(0x2026)),
        ("cut-c-mark-ticks", "see `/Users/x/projects/claude/saltbench`"),
        ("cut-c-mark-paren", "(the dirs are under projects/claude/seats)"),
        ("cut-c-sentence", "the tree is not projects/claude/saltworks."),
    ]
    for ident, text in clean:
        got = scan([(ident, text)])
        if got:
            failures.append(f"compliant form {ident} must PASS, got {got[0][1]}")

    # 4c. THE PRESERVED-RECORD EXEMPTION. Byte-exactness is the whole grant,
    #     so the arm that matters is the ONE-CHARACTER change.
    if len(EXEMPT) != 5:
        failures.append(f"expected 5 pins, found {len(EXEMPT)}")
    # A line that hashes to a REAL pin cannot be constructed here, so the arms
    # are driven on a SYNTHETIC pin over a line this test controls. The real
    # pins are driven against the live branch separately, and that receipt is
    # in the commit message.
    S = "se" + "at"
    site = "see " + S + "/briefs/preserved-record-fixture.md for the verdict"
    fake = [{"repo": repo_slug() or "x", "ref": "r", "file": "docs/F.md",
             "sha": line_sha(site)}]
    found = scan([("docs/F.md", site)])
    if not found:
        failures.append("the exemption fixture must be a finding before it is exempt")
    viol, exm = partition(found, fake)
    if viol or len(exm) != 1:
        failures.append(f"an exact-match site must be EXEMPTED, got {len(viol)} viol")
    # ...and ONE CHARACTER of drift must survive as a violation.
    drift = scan([("docs/F.md", site + ".")])
    viol2, exm2 = partition(drift, fake)
    if exm2 or len(viol2) != 1:
        failures.append("a one-character drift must NOT be exempted")
    # ...and the SAME line in a DIFFERENT file must not be exempted.
    other = scan([("docs/OTHER.md", site)])
    viol3, exm3 = partition(other, fake)
    if exm3 or len(viol3) != 1:
        failures.append("an exemption is per-SITE, not per-STRING")
    # ...and with no active exemptions, nothing is muted.
    viol4, exm4 = partition(found, [])
    if exm4 or len(viol4) != 1:
        failures.append("with no active exemptions nothing may be exempted")

    # 4d. THE REPO SCOPE, WHICH HAD NO ARM AT ALL. `pins_for` promises EXACT
    #     match because two of the three repos this file ships to DIFFER BY A
    #     SUFFIX -- so a substring implementation hands one repo's grant to
    #     another, which is the adjacent-object trap wearing a ruling's
    #     authority. Driven on a FIXTURE set, so the arm does not break when
    #     the real grant changes: it is testing the selector, not the data.
    scope_pins = [{"repo": "salt", "ref": "r", "file": "f", "sha": "0" * 16},
                  {"repo": "saltworks", "ref": "r", "file": "f", "sha": "1" * 16}]
    for slug, want in (("salt", 1), ("saltworks", 1), ("jas", 0),
                       ("sal", 0), ("saltwork", 0), ("saltworks2", 0), ("", 0)):
        got = len(pins_for(slug, scope_pins))
        if got != want:
            failures.append(f"pins_for({slug!r}) must select {want}, got {got}")
    # ...and the real grant must be scoped to ONE repo, or the note printed at
    # the landing ("none are scoped here") is describing a different object.
    if len({e["repo"] for e in EXEMPT}) != 1:
        failures.append("the grant spans more than one repo; the scope note lies")

    # 4e. ⛔ audit_pins() -- THE SECOND, INDEPENDENT ARM, AND IT HAD NO TEST.
    #     Its trichotomy was driven ONCE, BY HAND, and the receipt was written
    #     into a commit message. A receipt in a commit message is not a check:
    #     it cannot fail, it does not run again, and it certifies the code as
    #     it was that afternoon. In particular the FAIL-OPEN the author found by
    #     driving it (ref PRESENT + file DELETED reported as "not applicable"
    #     instead of drift) had nothing holding it down. It does now.
    #     Driven against a REAL throwaway repository, through the SAME call
    #     shape production uses -- audit_pins(pins) with no ref argument, cwd
    #     being the repo -- so nothing here is a fixture of the test's own.
    tmp = tempfile.mkdtemp(prefix="ppgate-selftest-")
    here = os.getcwd()
    try:
        repo = os.path.join(tmp, "r")
        subprocess.run(["git", "init", "-q", "-b", "trunk", repo], capture_output=True)

        def g(*a):
            return subprocess.run(["git", "-C", repo, *a], capture_output=True,
                                  text=True, encoding="utf-8", errors="replace")

        g("config", "user.email", "selftest@example.invalid")
        g("config", "user.name", "selftest")
        g("config", "commit.gpgsign", "false")
        os.makedirs(os.path.join(repo, "docs"))
        # A PLAIN line: audit_pins HASHES, it never scans, so this fixture needs
        # no forbidden shape -- and therefore cannot make this file an instance.
        keep = "a preserved observation, recorded 2026-08-25"
        doc = os.path.join(repo, "docs", "R.md")

        def write(text):
            # newline="" is not lint-appeasement: without it this arm writes
            # CRLF on the Windows lane, and an arm whose BYTES depend on the
            # platform is not driving the same fixture everywhere.
            with open(doc, "w", encoding="utf-8", newline="") as fh:
                fh.write("preface\n" + text + "\ntrailer\n")

        write(keep)
        g("add", "-A"); g("commit", "-qm", "fixture")
        g("branch", "pres/fix")
        pin = {"repo": "x", "ref": "pres/fix", "file": "docs/R.md",
               "sha": line_sha(keep)}
        os.chdir(repo)

        def buckets(pins):
            i, d, u = audit_pins(pins)[:3]
            return len(i), len(d), len(u)

        # the detector first: an intact pin must land intact, or every red below
        # is unreadable.
        if buckets([pin]) != (1, 0, 0):
            failures.append(f"an INTACT pin must audit intact, got {buckets([pin])}")
        # a pin nobody granted must not be conjured out of the tree
        if buckets([]) != (0, 0, 0):
            failures.append("an empty grant must audit to three empty buckets")
        # ONE CHARACTER of drift on the preserved line
        write(keep + ".")
        g("add", "-A"); g("commit", "-qm", "drift"); g("branch", "-f", "pres/fix", "HEAD")
        if buckets([pin]) != (0, 1, 0):
            failures.append(f"a DRIFTED line must audit drifted, got {buckets([pin])}")
        # ⛔ THE FAIL-OPEN: the ref is PRESENT and the FILE IS GONE. That is the
        #    preserved record being destroyed; reporting it "unresolvable" reads
        #    as not-applicable and is green.
        os.remove(doc)
        g("add", "-A"); g("commit", "-qm", "delete"); g("branch", "-f", "pres/fix", "HEAD")
        if buckets([pin]) != (0, 1, 0):
            failures.append("a DELETED preserved file must be DRIFT, never "
                            f"unresolvable, got {buckets([pin])}")
        # a ref this checkout does not have is UNRESOLVABLE -- and never intact
        gone = dict(pin, ref="no/such/branch")
        if buckets([gone]) != (0, 0, 1):
            failures.append(f"an ABSENT ref must be unresolvable, got {buckets([gone])}")
        # ...and the origin/<ref> fallback must actually resolve
        head = g("rev-parse", "HEAD").stdout.strip()
        g("update-ref", "refs/remotes/origin/only-remote", head)
        write(keep)
        g("add", "-A"); g("commit", "-qm", "restore")
        g("update-ref", "refs/remotes/origin/only-remote", g("rev-parse", "HEAD").stdout.strip())
        remote_only = dict(pin, ref="only-remote")
        if buckets([remote_only]) != (1, 0, 0):
            failures.append("a pin whose ref exists only as origin/<ref> must "
                            f"resolve, got {buckets([remote_only])}")
        # 4f. ⛔ WHICH OBJECT IS THE PIN ABOUT? The ruling preserved sites on a
        #     PUBLISHED branch, so the authoritative instance of `ref` is the
        #     REMOTE one. A bare local branch of the same name is a DIFFERENT
        #     OBJECT -- the adjacent-object trap, inside the function written to
        #     defend against it -- and consulting it first produces a FALSE
        #     GREEN in the exact case that matters: the published line is
        #     destroyed, a stale local checkout still has it, the gate says
        #     intact. Driven in BOTH directions, because a precedence rule that
        #     is only tested one way is half a rule.
        div = os.path.join(tmp, "div")
        # row 292 (kent's F4 on saltbench #533, the class): a decoy TAG named origin/<ref> outranked refs/remotes/origin/<ref>, and a tag
        #   named <ref> outranked the local branch, because both candidates were spelled bare. (decoy, published?) per case.
        for label, local_text, origin_text, want, decoy, published in (
                ("published intact, local stale", keep + ".", keep, "intact", None, True),
                ("published DESTROYED, local stale", keep, keep + ".", "drifted", None, True),
                ("published intact, a TAG named origin/pres/fix on a destroyed line", keep, keep, "intact", "origin/pres/fix", True),
                ("no published ref, local intact, a TAG named pres/fix on a destroyed line", keep, keep, "intact", "pres/fix", False)):
            shutil.rmtree(div, ignore_errors=True)
            subprocess.run(["git", "init", "-q", "-b", "trunk", div], capture_output=True)

            def d(*a):
                return subprocess.run(["git", "-C", div, *a], capture_output=True,
                                      text=True, encoding="utf-8", errors="replace")

            d("config", "user.email", "selftest@example.invalid")
            d("config", "user.name", "selftest")
            d("config", "commit.gpgsign", "false")
            os.makedirs(os.path.join(div, "docs"))
            dpath = os.path.join(div, "docs", "R.md")

            def dwrite(text):
                with open(dpath, "w", encoding="utf-8", newline="") as fh:
                    fh.write("preface\n" + text + "\ntrailer\n")

            dwrite(origin_text)
            d("add", "-A"); d("commit", "-qm", "published")
            if published:
                d("update-ref", "refs/remotes/origin/pres/fix",
                  d("rev-parse", "HEAD").stdout.strip())
            d("checkout", "-q", "-b", "pres/fix")
            dwrite(local_text)
            d("add", "-A"); d("commit", "-qm", "local divergence")
            if decoy:
                d("checkout", "-q", "-b", "decoy", "trunk")
                dwrite(keep + ".")
                d("add", "-A"); d("commit", "-qm", "a destroyed line, tagged")
                d("tag", decoy)
            d("checkout", "-q", "trunk")
            dpin = {"repo": "x", "ref": "pres/fix", "file": "docs/R.md",
                    "sha": line_sha(keep)}
            os.chdir(div)
            i2, d2, u2 = audit_pins([dpin])[:3]
            got = "intact" if i2 else "drifted" if d2 else "unresolvable"
            os.chdir(repo)
            if got != want:
                failures.append(f"{label}: the PUBLISHED ref governs -- want "
                                f"{want}, got {got}")
        shutil.rmtree(div, ignore_errors=True)

        # ...and when there IS no published ref, the local one answers and the
        # gate must SAY SO rather than let a local-only verdict read as a
        # statement about the published record.
        local_only = audit_pins([pin])[3]
        if len(local_only) != 1:
            failures.append("a pin resolved from a LOCAL ref only must be "
                            f"reported as such, got {len(local_only)}")
        if audit_pins([remote_only])[3]:
            failures.append("a pin resolved from origin/<ref> is NOT local-only")
    finally:
        os.chdir(here)
        shutil.rmtree(tmp, ignore_errors=True)

    # 5. THE ARM-COVERAGE DECLARATION. A range the file arm cannot scan must be
    #    reported as a gap, never silently as a zero.
    if range_is_two_dot("HEAD"):
        failures.append("'HEAD' must be recognised as NOT a two-dot range")
    if not range_is_two_dot("abc..HEAD"):
        failures.append("'abc..HEAD' must be recognised as a two-dot range")

    # 6. THIS FILE'S OWN SOURCE must not match. A detector that trips on its own
    #    documentation cannot be committed, and this fleet has shipped that.
    try:
        with open(__file__, encoding="utf-8") as fh:
            own = fh.read()
        hits = scan([("SELF", own)])
        if hits:
            failures.append(f"this file's own source trips the gate: {hits[0][1]}")
    except OSError:
        failures.append("could not read own source for the self-match check")

    # 7. THE MESSAGE RATCHET'S VERDICT, both arms on ONE fixture set. The
    #    function is pure so this drives the real decision, not a description
    #    of it. Good and bad arms must DIFFER on the same input.
    accepted = "a" * 40
    novel = "b" * 40
    new1, abs1 = msg_ratchet_verdict([accepted], {accepted})
    if new1:
        failures.append("a baselined sha must not be NEW")
    new2, abs2 = msg_ratchet_verdict([accepted, novel], {accepted})
    if new2 != [novel]:
        failures.append(f"a novel violating sha must be NEW, got {new2}")
    new3, abs3 = msg_ratchet_verdict([], {accepted})
    if new3 or abs3 != [accepted]:
        failures.append("an unreachable baseline entry is ABSENT, never a failure")
    # The missing-baseline distinction: None is not the empty set, and only
    # None-with-findings is the unarmed state.
    if not _msg_unarmed_fatal(None, 1):
        failures.append("a MISSING baseline with findings must be fatal-unarmed")
    if _msg_unarmed_fatal(set(), 1):
        failures.append("an EMPTY baseline is armed; its findings red as NEW, not as unarmed")
    if _msg_unarmed_fatal(None, 0):
        failures.append("a missing baseline over a clean history is not fatal")
    # The same distinction on the TREE side, which carried set() for both states
    # until 2026-09-21: an EMPTY-but-present baseline read as "never armed".
    if not _tree_unarmed_fatal(None, 1):
        failures.append("a MISSING tree baseline with findings must be fatal-unarmed")
    if _tree_unarmed_fatal(set(), 1):
        failures.append("an EMPTY tree baseline is armed; its findings red as NEW, not as unarmed")
    if _tree_unarmed_fatal(None, 0):
        failures.append("a missing tree baseline over a clean tree is not fatal")
    # ⛔ AND THE ARM THAT ACTUALLY COVERS THE CHANGE. The three above exercise the pure
    #    predicate, which takes the baseline as an ARGUMENT -- so reverting load_baseline to
    #    `return set()` leaves them ALL GREEN and silently restores the defect. Driven: a mutant
    #    that did exactly that passed the suite rc 0 before this arm existed.
    #    ⇒ A PREDICATE ARM TESTS THE PREDICATE; ONLY A LOADER ARM TESTS THE LOADER.
    # ⛔ AND ONLY A tree_mode ARM TESTS THE LINE THAT CHANGED (2026-12-18). Putting the old `if not base
    #    and found:` back into tree_mode, or making load_baseline always return None, or dropping the
    #    `base is None` guard, each left the arms above green. So tree_mode itself is driven: on a planted
    #    finding and on none with the file missing, on one with it EMPTY, and with ACCEPTED ROWS in it,
    #    the state a repo with accepted residue runs in. Accepting everything once any row stands, printing
    #    the red and returning 0, a loader that drops every row, and a finding matched on its file alone, on
    #    its line alone, or on the two apart, each passed until these runs. Two rows in two files, because one
    #    row cannot tell the pair (file, line) from its halves.
    _saved_baseline, _saved_findings = BASELINE, tree_findings
    _tb = tempfile.mkdtemp(prefix="ppgate-treebase-")

    def _tree_run(found):
        globals()["tree_findings"] = lambda: found
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = tree_mode(False)
        except TypeError as e:                   # the missing guard: None - set()
            return f"raised TypeError: {e}", ""
        return rc, buf.getvalue()
    try:
        globals()["BASELINE"] = os.path.join(_tb, "baseline.tsv")
        if load_baseline() is not None:
            failures.append("load_baseline must return None when the baseline file is MISSING, "
                            "never set() -- None and empty are different verdicts")
        one = [("planted.md", "some shape", "a planted line")]
        rc, out = _tree_run(one)
        if rc != 1 or "NO BASELINE" not in out or "TREE RATCHET" in out:
            failures.append(f"tree_mode, MISSING baseline and one finding, must say NO BASELINE, rc 1 (got {rc}, {out[:80]!r})")
        rc, out = _tree_run([])
        if rc != 0:
            failures.append(f"tree_mode, MISSING baseline over a clean tree, must be rc 0 (got {rc}, {out[:80]!r})")
        open(BASELINE, "w", encoding="utf-8", newline="").close()
        rc, out = _tree_run(one)
        if rc != 1 or "TREE RATCHET" not in out or "NO BASELINE" in out:
            failures.append("tree_mode, EMPTY baseline and one finding, must red it as NEW, never as NO BASELINE "
                            f"(its remedy would accept the finding), rc 1 (got {rc}, {out[:80]!r})")
        two = one + [("other.md", "some shape", "another planted line")]
        with open(BASELINE, "w", encoding="utf-8", newline="") as fh:
            fh.write("# a comment\n" + "".join(f"{f}\t{line_sha(l)}\t{w}\n" for f, w, l in two))
        rc, out = _tree_run(two)
        if rc != 0 or "0 NEW residue" not in out:
            failures.append(f"tree_mode, two ACCEPTED rows and their findings, must be rc 0 (got {rc}, {out[:80]!r})")
        for what, line in (("a new line in an accepted FILE", "a new planted line"),
                           ("an accepted LINE copied into another accepted file", one[0][2])):
            rc, out = _tree_run(two + [("other.md", "some shape", line)])
            if rc != 1 or "TREE RATCHET: 1 " not in out:
                failures.append(f"tree_mode, two ACCEPTED rows and {what}, must red that one, rc 1 (got {rc}, {out[:80]!r})")
        # an accepted line REPLACED by another leaves its file's COUNT as it was, so a match that counts per file passes
        rc, out = _tree_run([("planted.md", "some shape", "a swapped line"), two[1]])
        if rc != 1 or "TREE RATCHET: 1 " not in out:
            failures.append("tree_mode, an accepted line REPLACED by another in its file, must red the new one, "
                            f"rc 1 (got {rc}, {out[:80]!r})")
        # THREE rows, two of them in one file, and a new line in EACH file: both are counted, and the report names those
        # two and no accepted one. The runs above read the count alone, and never had two new lines or two rows in a file.
        three = two + [("planted.md", "some shape", "a second planted line")]
        fresh = [("planted.md", "some shape", "a first new line"), ("other.md", "some shape", "a second new line")]
        with open(BASELINE, "w", encoding="utf-8", newline="") as fh:
            fh.write("".join(f"{f}\t{line_sha(l)}\t{w}\n" for f, w, l in three))
        rc, out = _tree_run(three + fresh)
        if (rc != 1 or "TREE RATCHET: 2 " not in out or "\n".join(finding_lines(fresh)) not in out
                or any(line_sha(l) in out for _, _, l in three)):
            failures.append("tree_mode, three ACCEPTED rows and a new line in each file, must red the two new ones and "
                            f"name no accepted one, rc 1 (got {rc}, {out[:80]!r})")
        # and a baseline of exactly ONE row, the smallest that can be mistaken for a switch
        with open(BASELINE, "w", encoding="utf-8", newline="") as fh:
            fh.write(f"planted.md\t{line_sha(one[0][2])}\tsome shape\n")
        rc, out = _tree_run(two)
        if rc != 1 or "TREE RATCHET: 1 " not in out:
            failures.append("tree_mode, ONE accepted row and a second finding, must red the second, "
                            f"rc 1 (got {rc}, {out[:80]!r})")
    finally:
        globals()["BASELINE"], globals()["tree_findings"] = _saved_baseline, _saved_findings
        shutil.rmtree(_tb, ignore_errors=True)

    # 8. EVERY FAIL PATH NAMES ITS FINDINGS (row I(c)). The formatter is shared
    #    by construction — armed and unarmed paths all print finding_lines() —
    #    so the arm asserts the FINDING STRING the reader will see, not an exit
    #    code: identity, shape, and excerpt must each survive into the report.
    named = finding_lines([("cafe" * 10, "some shape", "the offending excerpt")])
    if not any("cafecafe" in l for l in named):
        failures.append("finding_lines must carry the finding's identity")
    if not any("some shape" in l for l in named):
        failures.append("finding_lines must carry the finding's shape")
    # ⛔ THE EXCERPT IS WITHHELD — council 2026-09-17 ⑲, desk PX: "the scrub gates
    #    print a location + digest, never the matched text". This arm previously
    #    asserted the OPPOSITE and is the assertion the ruling reverses.
    if any("offending excerpt" in l for l in named):
        failures.append("finding_lines must NOT echo the matched text (council ⑲)")
    # ⛔ A CONSTANT DIGEST WOULD PASS THE ARM ABOVE WHILE DISCRIMINATING NOTHING.
    if not any("line_sha=" in l for l in named):
        failures.append("finding_lines must print a digest of the withheld text")
    if f"line_sha={line_sha('the offending excerpt')}" not in "\n".join(named):
        failures.append("the printed digest must BE line_sha(), the pin key")
    dig_a = finding_lines([("i", "w", "the offending excerpt")])[-1]
    dig_b = finding_lines([("i", "w", "a DIFFERENT offending line")])[-1]
    dig_a2 = finding_lines([("i", "w", "the offending excerpt")])[-1]
    if dig_a == dig_b:
        failures.append("two different excerpts must not produce the same digest")
    if dig_a != dig_a2:
        failures.append("the same excerpt must produce the same digest (stable)")
    if "len=" not in dig_a:
        failures.append("the digest line must carry the withheld text's length")
    if len(finding_lines([("x", "w", "")])) != 1:
        failures.append("an empty excerpt prints identity+shape alone, never a blank")
    long8 = "harness/systems-v3/very-long-subdirectory/target-file-name.py"
    if not any(long8 in l for l in finding_lines([(long8, "w", "excerpt")])):
        failures.append("finding_lines must print file paths longer than 40 characters whole")

    # 8b. A PATH IS READ ONCE, WHATEVER STAGES THE INDEX HOLDS. In the middle of a conflicted merge `git ls-files` names the
    #     path once for each stage, and the working file was read that many times: every line in it then stood two or three times.
    #     A copy of this gate that COUNTS its baseline rows called the extra ones new and refused the merge (x86lean's); one that tests membership
    #     printed a count too high. Driven on a real conflicted merge.
    #     A line that truly stands twice in the file must still count twice: it is the PATH that is taken once, not the row.
    tmp8 = tempfile.mkdtemp(prefix="x86lean-ppstage-selftest-")
    here8 = os.getcwd()
    try:
        def s8(*a):
            return subprocess.run(["git", "-C", tmp8, *a], capture_output=True, text=True, encoding="utf-8", errors="replace")

        def w8(name, text):
            with open(os.path.join(tmp8, name), "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
        s8("init", "-q", "-b", "trunk")
        s8("config", "user.email", "selftest@example.invalid")
        s8("config", "user.name", "selftest")
        s8("config", "commit.gpgsign", "false")
        w8("both.md", "base\n")
        w8("calm.md", "calm\n")
        s8("add", "-A"); s8("commit", "-qm", "base")
        s8("checkout", "-qb", "side")
        w8("both.md", "side\n")
        s8("commit", "-qam", "side")
        s8("checkout", "-q", "trunk")
        w8("both.md", "trunk\n")
        s8("commit", "-qam", "trunk")
        s8("merge", "-q", "side")
        w8("both.md", "once\ntwice\ntwice\n")
        stages = s8("ls-files", "-z").stdout.split("\0").count("both.md")
        if stages != 3:
            failures.append(f"tree_rows selftest: the fixture must hold a conflicted path in 3 stages (it holds {stages})")
        os.chdir(tmp8)
        got = sorted(tree_rows())
        if got != [("both.md", "once"), ("both.md", "twice"), ("both.md", "twice"), ("calm.md", "calm")]:
            failures.append("tree_rows must read a conflicted path ONCE and keep a line's own standings "
                            f"(rows read: {got})")
    finally:
        os.chdir(here8)
        shutil.rmtree(tmp8, ignore_errors=True)

    # 5. ⛔⛔ THE HISTORY ARM'S MERGE SEMANTICS, ON A REAL THROWAWAY REPOSITORY.
    #    These exist because the first cut of history_rows() diffed against the FIRST
    #    PARENT alone and therefore charged a MERGE for everything the other branch
    #    brought — content the branch commit had already been charged for, one row above
    #    it in the same scan. It is fail-closed, so nothing was missed; it inflates every
    #    baseline with duplicate shas and, worse, a future merge carrying an
    #    already-accepted line is charged as a NEW sha and REDS. A gate that reds on a
    #    correct merge is a gate people learn to override.
    #    ⇒ Both directions are driven, because fixing the first by SKIPPING merges would
    #      make an EVIL MERGE invisible — content neither parent had.
    tmp5 = tempfile.mkdtemp(prefix="ppgate-history-")
    here5 = os.getcwd()
    try:
        r5 = os.path.join(tmp5, "r")
        def g5(*a):
            return subprocess.run(["git"] + list(a), cwd=r5, capture_output=True, text=True)
        subprocess.run(["git", "init", "-q", "-b", "trunk", r5], capture_output=True)
        g5("config", "user.email", "t@t"); g5("config", "user.name", "t")
        open(os.path.join(r5, "a.txt"), "w").write("base\n")
        g5("add", "-A"); g5("-c", "core.hooksPath=/dev/null", "commit", "-qm", "root")
        g5("checkout", "-qb", "side")
        open(os.path.join(r5, "leak.md"), "w").write("see " + _SEAT + "/briefs/x.md\n")
        g5("add", "-A"); g5("-c", "core.hooksPath=/dev/null", "commit", "-qm", "side adds it")
        adding = g5("rev-parse", "HEAD").stdout.strip()[:12]
        g5("checkout", "-q", "trunk")
        open(os.path.join(r5, "b.txt"), "w").write("other\n")
        g5("add", "-A"); g5("-c", "core.hooksPath=/dev/null", "commit", "-qm", "trunk moves on")
        g5("-c", "core.hooksPath=/dev/null", "merge", "-q", "--no-ff", "side", "-m", "merge side")
        merge_sha = g5("rev-parse", "HEAD").stdout.strip()[:12]
        os.chdir(r5)
        charged = {sha for sha, _w, _l in scan(history_rows())}
        os.chdir(here5)
        if adding not in charged:
            failures.append("--history must charge the commit that ADDED the path")
        if merge_sha in charged:
            failures.append("--history must NOT charge a merge for a line a parent already had")
        # the EVIL MERGE: content NEITHER parent had, introduced by the merge itself
        g5("checkout", "-qb", "evil", "HEAD~1")
        open(os.path.join(r5, "c.txt"), "w").write("x\n")
        g5("add", "-A"); g5("-c", "core.hooksPath=/dev/null", "commit", "-qm", "evil side")
        g5("checkout", "-q", "trunk")
        g5("-c", "core.hooksPath=/dev/null", "merge", "-q", "--no-ff", "--no-commit", "evil")
        open(os.path.join(r5, "evil.md"), "w").write("see " + _SEAT + "/briefs/evil.md\n")
        g5("add", "-A"); g5("-c", "core.hooksPath=/dev/null", "commit", "-qm", "evil merge")
        evil_sha = g5("rev-parse", "HEAD").stdout.strip()[:12]
        os.chdir(r5)
        charged2 = {sha for sha, _w, _l in scan(history_rows())}
        os.chdir(here5)
        if evil_sha not in charged2:
            failures.append("--history must charge an EVIL MERGE for content no parent had")
        # ⛔⛔ AND THE PASS LINE ITSELF, WHICH NO ARM TOUCHED UNTIL NOW.
        #   The arms above call history_rows() and scan() directly, so history_mode() — the
        #   function that PRINTS THE NUMBER A READER TRUSTS — had no test. It shipped with a
        #   NameError in its new branch and this suite went green, because nothing called it.
        #   ⇒ 🔑 A SUITE THAT TESTS THE COMPUTATION AND NOT THE REPORT LEAVES THE ONE LINE A
        #     HUMAN READS UNGUARDED — and on this gate that line is how a truncated history
        #     was caught at all.
        #   ⇒ Driven on the same scratch repo, through the real entry point, with its output
        #     captured: the WALK must equal git's own count and must be labelled as the walk.
        os.chdir(r5)
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                history_mode(False)
            out5 = buf.getvalue()
            real5 = len(subprocess.run(["git", "rev-list", "HEAD"], capture_output=True,
                                       text=True, encoding="utf-8", errors="replace").stdout.split())
        finally:
            os.chdir(here5)
        if f"{real5} commits walked" not in out5.lower():
            failures.append("--history's output must report the COMMITS WALKED, counted from git "
                            f"(expected {real5}; got: {out5.strip()[:120]})")
        if "commits scanned" in out5.lower():
            failures.append("--history must not say 'commits scanned' — that label was carried by "
                            "the CONTRIBUTOR count and hid a truncated history")
        # ⛔ AND THE **OK** PATH, WHICH THE ARM ABOVE DOES NOT REACH. The scratch repo has
        #   findings, so it takes the FAIL branch — and my first negative control reverted
        #   the OK line and saw nothing fire, which read as a vacuous arm and was a control
        #   aimed at the wrong line. Two print paths, two labels, two arms.
        #   ⇒ Baseline the scratch repo's own findings, then the same call takes the OK path.
        os.chdir(r5)
        try:
            saved = HIST_BASELINE
            globals()["HIST_BASELINE"] = os.path.join(tmp5, "history-list.tsv")     # never the checkout's own (arm 16)
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                history_mode(True)          # write the scratch repo's baseline
                history_mode(False)         # now clean -> the OK path
            out6 = buf2.getvalue()
        finally:
            globals()["HIST_BASELINE"] = saved
            os.chdir(here5)
        if "OK" not in out6 or f"{real5} commits WALKED" not in out6:
            failures.append("--history's OK line must report the COMMITS WALKED too "
                            f"(expected {real5}; got: {out6.strip()[-140:]})")
    finally:
        os.chdir(here5)
        shutil.rmtree(tmp5, ignore_errors=True)

    # 12. --write-baseline MUST PRESERVE WHAT A READER WROTE (the helm's item 12, 2026-10-16 23:48:04). Until this arm,
    #     every write REGENERATED its file from the scan: `--history --write-baseline` on this repo dropped d30ef38's
    #     Captain's-word entry and row XK's text while every gate stayed green. The arm drives the three REAL write modes
    #     over a scratch repo against ANNOTATED baselines: every `#` line survives, the history and message lists are
    #     APPEND-ONLY (the old file is a byte prefix of the new one, a row the scan no longer sees is kept), and the tree
    #     list keeps its comments and live rows in place, drops a paid row BY NAME, and appends the new one.
    tmp12 = tempfile.mkdtemp()
    here12 = os.getcwd()
    saved12 = {k: globals()[k] for k in ("BASELINE", "HIST_BASELINE", "MSG_BASELINE")}
    try:
        r12 = os.path.join(tmp12, "r")
        os.makedirs(r12)
        os.chdir(r12)
        g12 = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q"], check=True)
        plant12 = ["see projects/claude/" + "saltbench-sys" + "tems" + "/tasks/a.md",
                   "see projects/claude/" + "saltbench-sys" + "tems" + "/tasks/b.md"]
        for i, text in enumerate(plant12):
            with open(f"f{i}.md", "w", encoding="utf-8", newline="") as fh:
                fh.write(text + "\n")
            subprocess.run(["git", "add", f"f{i}.md"], check=True)
            subprocess.run(g12 + ["commit", "-q", "-m", f"c{i} " + text], check=True)
        tf12 = tree_findings()
        hf12 = scan(history_rows())
        mf12 = scan(commit_messages("HEAD"))
        if len({(f, line_sha(l)) for f, _, l in tf12}) < 2 or len({(a, w) for a, w, _ in hf12}) < 2 \
                or len({a for a, _, _ in mf12}) < 2:
            failures.append("write-baseline arm: the scratch repo must carry TWO findings in each population "
                            f"(tree {len(tf12)}, history {len(hf12)}, messages {len(mf12)}) or the arm tests nothing")
        else:
            t0 = sorted(tf12)[0]
            h0 = sorted(hf12)[0]
            m0 = sorted(mf12)[0]
            cases12 = {
                "tree": ("BASELINE", tree_mode,
                         f"{t0[0]}\t{line_sha(t0[2])}\t{t0[1]}\tKEPT-THIRD-FIELD\n",
                         "gone.md\t0000000000000000\ta paid row\n"),
                "history": ("HIST_BASELINE", history_mode,
                            f"{h0[0]}\t{h0[1]}\n", "0" * 40 + "\ta row the scan no longer sees\n"),
                "messages": ("MSG_BASELINE", messages_mode,
                             f"{m0[0]}\t{m0[1]}\n", "1" * 40 + "\ta row the scan no longer sees\n"),
            }
            for kind, (var, mode, live, stale) in cases12.items():
                bpath = os.path.join(tmp12, kind + ".tsv")
                before = ("# HEADER a reader wrote\n" + live
                          + "# ON THE CAPTAIN'S WORD -- an annotation between rows\n#   and its second line\n"
                          + stale)
                with open(bpath, "w", encoding="utf-8", newline="") as fh:
                    fh.write(before)
                globals()[var] = bpath
                buf12 = io.StringIO()
                with contextlib.redirect_stdout(buf12):
                    rc12 = mode(True)
                after = open(bpath, encoding="utf-8").read()
                out12 = buf12.getvalue()
                if rc12 != 0:
                    failures.append(f"--{kind} --write-baseline must succeed (rc {rc12}): {out12.strip()[-160:]}")
                    continue
                for l in before.splitlines():
                    if l.startswith("#") and l not in after.splitlines():
                        failures.append(f"--{kind} --write-baseline DROPPED an annotation line: {l[:60]!r}")
                if live not in after:
                    failures.append(f"--{kind} --write-baseline must keep an existing live row VERBATIM")
                rows12 = [l for l in after.splitlines() if l.strip() and not l.startswith("#")]
                if len(rows12) < (2 if kind == "tree" else 3):
                    failures.append(f"--{kind} --write-baseline must APPEND the newly found row ({len(rows12)} rows)")
                if kind == "tree":
                    if stale in after:
                        failures.append("--tree --write-baseline must DROP a paid row (it shrinks after a repair)")
                    if "gone.md" not in out12:
                        failures.append("--tree --write-baseline must NAME each row it drops")
                elif not after.startswith(before):
                    failures.append(f"--{kind} --write-baseline must be APPEND-ONLY: the old file must be a byte "
                                    "prefix of the new one (this list does not shrink)")
        # 12b. WHAT A REFUSAL PRINTS MUST NOT DEPEND ON THE TEXT IT REFUSED (2026-12-18): these logs are public. A list of needles was
        #      beaten twice (by the gate's own match, a slice, upper case), so nothing here says what a leak looks like. Every mode runs for
        #      real over TWO repositories whose private lines have one shape and one length and no word in common, and the two reports must
        #      be the same lines once commit ids and line digests are masked. Each run must also refuse (rc 1) and NAME what it found: the
        #      tree its files, a ratchet its commits, the delta both. Each list is MISSING, then EMPTY; the delta goes through main. A
        #      failure names the mode and never the output. NOT SEEN: a write that goes round sys.stdout and sys.stderr, a single
        #      character that both lines hold, and a report that only a third finding reaches.
        q12 = os.path.join(tmp12, "q")
        os.makedirs(q12)
        os.chdir(q12)
        subprocess.run(["git", "init", "-q"], check=True)
        other12 = ["QF GIX WZ 012345678 ./" + "ver" + "so" + "/QZ/GGXW_WVKZQ/F0.TXT",
                   "QF GIX WZ 012345678 ./" + "ver" + "so" + "/QZ/GGXW_WVKZQ/F1.TXT"]
        for i, text in enumerate(other12):
            with open(f"f{i}.md", "w", encoding="utf-8", newline="") as fh:
                fh.write(text + "\n")
            subprocess.run(["git", "add", f"f{i}.md"], check=True)
            subprocess.run(g12 + ["commit", "-q", "-m", f"c{i} " + text], check=True)
        if [(len(t), [w for _, w, _ in scan([("x", t)])]) for t in plant12] != [(len(t), [w for _, w, _ in scan([("x", t)])]) for t in other12]:
            failures.append("the two planted texts must have one length and one shape, or the comparison tests nothing")
        modes12 = {"BASELINE": "tree_mode", "HISTORY_BASELINE": "history_mode", "HIST_BASELINE": "history_mode", "MSG_BASELINE": "messages_mode"}
        for name in sorted(n for n in globals() if n.endswith("_mode") and n not in [modes12.get(v) for v in saved12]):
            failures.append(f"{name} is a mode this arm does not run: give it a planted finding here")
        for var, name, how in [(v, modes12[v], h) for v in sorted(saved12) for h in ("missing", "empty")] + [("", "main", "--range")]:
            reports12 = []
            for repo12, texts in ((r12, plant12), (q12, other12)):
                os.chdir(repo12)
                ids12 = subprocess.run(["git", "rev-list", "HEAD"], capture_output=True, text=True, encoding="utf-8", check=True).stdout.split()
                if var:
                    globals()[var] = os.path.join(tmp12, f"{var}-{how}.tsv")
                    if how == "empty":
                        open(globals()[var], "w", encoding="utf-8", newline="").close()
                argv12, buf12 = sys.argv, io.StringIO()
                sys.argv = ["check_private_paths.py", "--range", "HEAD~1..HEAD"]
                try:
                    with contextlib.redirect_stdout(buf12), contextlib.redirect_stderr(buf12):
                        rc12 = globals()[name](False) if var else main()
                finally:
                    sys.argv = argv12
                out12 = buf12.getvalue()
                need12 = {"tree_mode": ["f0.md", "f1.md"], "main": ["f1.md", ids12[0][:8]]}.get(name, [c[:8] for c in ids12])
                if rc12 != 1 or [w for w in need12 if w not in out12]:
                    failures.append(f"{name} ({how}) over a planted finding must refuse it and NAME it (rc {rc12})")
                mask12 = [c[:7] + "[0-9a-f]*" for c in ids12] + [line_sha(p + t) for i, t in enumerate(texts) for p in ("", f"c{i} ")]
                reports12.append(sorted(re.sub("|".join(mask12), "#", out12).splitlines()))
            if reports12[0] != reports12[1]:
                failures.append(f"{name} ({how}) must NOT print anything of the text it matched: its report changed with the text")
    finally:
        os.chdir(here12)
        globals().update(saved12)
        shutil.rmtree(tmp12, ignore_errors=True)

    # 13. A CWD ON ANOTHER DRIVE (systems, 2026-10-17, measured on jas #503's Windows lane): arm 12's scratch repo sits under
    #     the temp dir, which is C: on a Windows runner while the checkout is D:, and os.path.relpath raises ValueError
    #     across drives. Driven here on any platform by making relpath raise: tree_rows must still return rows.
    _relpath13 = os.path.relpath

    def _cross_drive13(*a, **k):
        raise ValueError("path is on mount 'D:', start on mount 'C:'")
    os.path.relpath = _cross_drive13
    try:
        tree_rows()
    except ValueError:
        failures.append("tree_rows must survive a cwd on another drive (os.path.relpath raises across Windows drives)")
    finally:
        os.path.relpath = _relpath13

    # 14. A GIT ERROR IN THE HISTORY WALK IS A FAILURE, NEVER AN EMPTY DIFF (STATUS-systems row 161, named in PR 434).
    #     added_against ran `git diff` with stderr discarded and its exit code unread, so a diff git could not
    #     produce read as a commit that added nothing: that commit passed clean. Driven on a scratch repo whose
    #     second commit adds a planted path: CONTROL first (the walk charges that commit), then its blob object is
    #     deleted, so `git diff` really fails; history_rows() must now raise CalledProcessError.
    tmp14 = tempfile.mkdtemp(prefix="ppgate-giterr-")
    here14 = os.getcwd()
    try:
        r14 = os.path.join(tmp14, "r")
        os.makedirs(r14)
        os.chdir(r14)
        g14 = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q"], check=True)
        plant14 = "see projects/claude/" + "saltbench-sys" + "tems" + "/tasks/g.md"
        for name, text in (("ok.md", "nothing to see\n"), ("g.md", plant14 + "\n")):
            with open(name, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
            subprocess.run(["git", "add", name], check=True)
            subprocess.run(g14 + ["commit", "-q", "-m", "add " + name], check=True)
        head14 = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                                check=True).stdout.strip()
        charged14 = {sha for sha, _w, _l in scan(history_rows())}
        if head14[:12] not in charged14:
            failures.append("git-error arm: CONTROL failed, the intact walk must charge the planting commit "
                            f"({head14[:12]} not in {sorted(charged14)}), or the arm tests nothing")
        else:
            blob14 = subprocess.run(["git", "rev-parse", "HEAD:g.md"], capture_output=True, text=True,
                                    check=True).stdout.strip()
            os.remove(os.path.join(".git", "objects", blob14[:2], blob14[2:]))
            try:
                rows14 = history_rows()
            except subprocess.CalledProcessError:
                pass
            else:
                failures.append("history_rows must RAISE when `git diff` fails (a blob is missing); it returned "
                                f"{len(rows14)} row(s) and charged {sorted({s for s, _w, _l in scan(rows14)})}, "
                                "so the planting commit read as a commit that added nothing")
    finally:
        os.chdir(here14)
        shutil.rmtree(tmp14, ignore_errors=True)

    # 15. THE HISTORY OK LINE REPORTS THE LINES IT READ, AND NAMES THE HITS AS HITS (STATUS-systems row 162).
    #     Since PR 434 `rows` holds only the rows scan() flags, but the OK line still printed len(rows) as
    #     "added lines" and the commits holding them as "contributed added lines". On a clean history that read
    #     "0 added lines", which a non-author reader took for an empty scan. Driven on a scratch repo with three
    #     clean added lines and no findings: the OK line must carry "3 added lines READ".
    import io as _io15, contextlib as _ctx15
    tmp15 = tempfile.mkdtemp(prefix="ppgate-okline-")
    here15 = os.getcwd()
    saved15 = globals()["HIST_BASELINE"]
    try:
        r15 = os.path.join(tmp15, "r")
        os.makedirs(r15)
        os.chdir(r15)
        g15 = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q"], check=True)
        for name, text in (("a.md", "one\ntwo\n"), ("b.md", "three\n")):
            with open(name, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
            subprocess.run(["git", "add", name], check=True)
            subprocess.run(g15 + ["commit", "-q", "-m", "add " + name], check=True)
        globals()["HIST_BASELINE"] = os.path.join(tmp15, "absent-baseline.tsv")
        buf15 = _io15.StringIO()
        with _ctx15.redirect_stdout(buf15):
            rc15 = history_mode(False)
        out15 = buf15.getvalue()
        if rc15 != 0 or "3 added lines READ" not in out15:
            failures.append("--history's OK line must report the lines it READ (3 here) and never label the hit "
                            f"rows as added lines: rc {rc15}, printed {out15.strip()[-200:]!r}")
    finally:
        globals()["HIST_BASELINE"] = saved15
        os.chdir(here15)
        shutil.rmtree(tmp15, ignore_errors=True)

    mem_receipt = _history_memory_arm(failures)
    _hidden_lines_arm(failures)

    # 16. THE SELF-TEST WRITES NOTHING IN ITS OWN CHECKOUT (row 309). The --history arm wrote the tracked history list and put it back:
    #     two runs at once in one checkout read each other's half (5 of 6 failed), and a run killed between the two left the list changed.
    for var, mark in own16.items():
        if _file_mark(globals()[var]) != mark:
            failures.append(f"the self-test must not write the checkout's own {os.path.basename(globals()[var])}")
    # 17. NEW TEXT ONLY: the pointer to a row of a private work list. First the shape, then `--range` for real over a scratch repository.
    #     The pushes (a line taken out again, a merge, a move) are scripts/push_shapes_test.py's cases, pointer_* and clean_pointer_*.
    q17 = _LIST + "gate"
    for text, want in ((f"({q17} row 9)", 1), (f"{q17}.md row 9", 1), (f"`{q17}`, rows 9 and 10", 1), (f"{q17} item 9", 1), (f"{q17} 978 (s4)", 1),
                       (f"{q17}.md:12", 1), (f"see {q17} row", 1), (f"see {q17}\nrow 9", 1), (f"{q17} §9", 1), (f"{q17} section 9", 1), (f"{q17}, lines 9-12", 1),
                       (f"{q17} Row 9", 1), (f"{q17}: LINES 9-12", 1), (f"**{q17}** **row 9**", 1), (f"`{q17}` `row 9`", 1), (f"{q17} **9**", 1),
                       (f"{q17}'s row 9", 1), (f"`{q17}`\u2019s row 9", 1), (f"{q17} \u2014 row 9", 1), (f"{q17} - item 9", 1), (f"{q17}/row 9", 1),
                       (f"| {q17} | row 9 |", 1), (f"{q17} (see row 9)", 1), (f"{q17}, #9", 1), (f"{q17} row=9", 1), (f"{q17} r410", 1),
                       (f"{q17}.md#L12", 1), (f"{q17}, item Q5", 1), (f"{q17}-ARCHIVE-2026-12-20.md row 9", 1), (f"-{q17} row 9", 1),
                       (f"see {q17} item\n// 38 (iii)", 1), (f"see {q17}\n1124. A harness", 1), (f"see {q17}\n38). Three arms", 1), (f"see {q17}\n> §9", 1), (f"see {q17} row\r\n9", 1),
                       (f"{q17} items 9 and 10", 1), (f"{q17} row9", 1), (f"{q17}; row 9", 1), (f"{q17} [row 9]", 1), (f"{q17} \u2013 row 9", 1),
                       (f"{q17} row #9", 1), (f"{q17} row: 9", 1), (f"{q17} row **9**", 1), (f"{q17} row `9`", 1), (f"{q17} rows (9, 10)", 1),
                       (f"{q17}#9", 1), (f"{q17}(9)", 1), (f"{q17} (9)", 1), (f"{q17} `9`", 1), (f"({q17}) row 9", 1),
                       (f"see {q17}\r\nrow 9", 1), (f"see {q17} \n1124", 1), (f"see {q17} row\n> 9", 1), (f"see {q17} row\n#383", 1),
                       (f"{q17}\u00a0row 9", 1), (f"{q17} row\u00a09", 1), (f"{q17}\u00a09", 1), (f"{q17}. See row 9", 0), (f"{q17} (See row 9)", 1), (f"{q17}: See\u00a0item 9", 1),
                       (f"{q17} \u00a7\u00a7 9 and 10", 1), (f"[{q17}](x.md) row 9", 1), (f"[`{q17}`](a/b.md#c), item 9", 1), (f"[**{q17}**](x)'s row 9", 1), (f"{q17}(x) row 9", 0),
                       (f"**[{q17}](x)** row 9", 1), (f"{q17}\trow 9", 1), (f"{q17}\u2009row 9", 1), (f"{q17} row\u202f9", 1), (f"see {q17}\n1.\u00a0First change", 0),
                       (f"see {q17}\n\nrow 9", 0), (f"see {q17}\r\n\r\nrow 9", 0), (f"see {q17}\n\n978 of them", 0), (f"a {q17} row\n\n978 of them", 0),
                       (f"never cite a {q17} row\npointer", 0), (f"a bare {q17}.md\n\n1. First change", 0),
                       (f"a bare {q17}.md\n1. First change", 0), (f"a bare {q17}.md\n12. Next", 0), (f"a bare {q17}.md\n1) First", 0),
                       (f"the {q17} items:\n1. First change", 0), (f"{q17} rows are private\n9", 0),
                       (f"| {q17}.md | 360 |", 0), (f"{q17}.md. Row 9 is new", 0), (f"{q17}, linear in 9", 0), (f"{q17}-row-9", 0), (f"see {q17}-rows", 0),
                       (f"{q17}, L5", 0), (f"{q17}, r = 0.9", 0),
                       ("HTTP-" + _LIST + "code 404", 0),
                       ("row 9", 0), (f"its own item ({q17}).", 0), (f"{q17}.md is not here", 0), (f"{q17}, 3 rows of it", 0),
                       (_LIST + "CORRECTED 9", 0), ("HTTP_" + _LIST + "code 404", 0)):
        if len(scan([("x", text)], NEW_ONLY)) != want or scan([("x", text)]):
            failures.append(f"new-text shape: {text.replace(_LIST, '<list>-')!r} must give {want} finding(s) of NEW_ONLY and none of FORBIDDEN")
    tmp17, here17, argv17 = tempfile.mkdtemp(prefix="ppgate-newtext-"), os.getcwd(), sys.argv
    try:
        os.chdir(tmp17)
        g17 = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]

        def commit17(msg, **files):
            for name, text in files.items():
                with open(name + ".md", "w", encoding="utf-8", newline="") as fh:
                    fh.write(text + "\n")
            subprocess.run(["git", "add", "-A"], check=True)
            subprocess.run(g17 + ["commit", "-q", "--allow-empty", "-m", msg], check=True)

        def range17(rng):
            buf, sys.argv = io.StringIO(), ["check_private_paths.py", "--range", rng]
            with contextlib.redirect_stdout(buf):
                return main(), buf.getvalue()
        subprocess.run(["git", "init", "-q"], check=True)
        old17 = f"an old line ({q17} row 7)"
        commit17("base", a=old17 + "\none\n    " + old17.replace("7", "8"), b="b")
        for what, want, msg, files in (("a new line", 1, "x", dict(b=f"b\nsee {q17} row 9")),
                                       ("a message", 1, f"x\n\nfor {q17} row 9", {}),
                                       ("an old line that is edited", 1, "x", dict(a=old17 + " and more\none")),
                                       ("an old line, moved and indented", 0, "x", dict(a="one", b="b\n    " + old17)),
                                       ("an old line that stood indented, moved to the margin", 0, "x", dict(b="b\n" + old17.replace("7", "8"))),
                                       ("an old line with a new neighbour", 0, "x", dict(a=old17 + "\ntwo")),
                                       ("the row number alone", 0, "for row 9", dict(b="see row 9"))):
            commit17(msg, **files)
            rc17, out17 = range17("HEAD~1..HEAD")
            if rc17 != want or (want and (NEW_ONLY[0][1] not in out17 or "row 9" in out17)):
                failures.append(f"--range over {what} must exit {want}, name the shape and withhold the text; it exited {rc17}")
            subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], check=True)
        try:
            only_new([("x", "w", old17)], ["0" * 40])
        except subprocess.CalledProcessError:
            pass
        else:
            failures.append("only_new must RAISE when git can not read a tree it is given: that is no answer about the line")
        # an old line is found AS IT STANDS: with signs that a pattern language reads, in a file that git calls binary, and whatever the
        # caller's own configuration does to what `git grep` prints. A new line beside them is still new.
        signs17 = [f"- [ **{q17} row 7** $1 a\\.b", f"beside a NUL ({q17} row 7)"]
        commit17("signs", s=signs17[0], n="\0\n" + signs17[1])
        for key in ("", "grep.lineNumber", "grep.column", "color.ui"):
            if key:
                subprocess.run(["git", "config", key, "true" if key != "color.ui" else "always"], check=True)
            left17 = [h[2] for h in only_new([("x", "w", l) for l in (*signs17, f"new ({q17} row 7)")], ["HEAD"])]
            if left17 != [f"new ({q17} row 7)"]:
                failures.append(f"only_new must hold an old line as it stands and leave the new one ({key or 'no setting'}): {len(left17)} left, not 1")
            if key:
                subprocess.run(["git", "config", "--unset", key], check=True)
        subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], check=True)
        # an old line that carries a NUL or an invalid UTF-8 byte is held too, and a new line beside it is still left
        with open(os.path.join(tmp17, "raw17"), "wb") as fh17:
            fh17.write(b"\0 see " + q17.encode() + b" row 7\n" + b"\xff see " + q17.encode() + b" row 7\n")
        subprocess.run(["git", "add", "raw17"], check=True)
        subprocess.run(g17 + ["commit", "-q", "-m", "raw17"], check=True)
        raw17_want = [f"q\0 see {q17} row 7", f"\ufffd but see {q17} row 7"]
        raw17_in = [f"\0 see {q17} row 7", f"\ufffd see {q17} row 7", *raw17_want]
        try:
            raw17_left = [h[2] for h in only_new([("x", "w", l) for l in raw17_in], ["HEAD"])]
            if raw17_left != raw17_want:
                failures.append(f"only_new must hold old NUL/non-UTF-8 lines and leave new ones beside them: got {len(raw17_left)} left, not 2")
        except subprocess.CalledProcessError:
            failures.append("only_new must not fail git grep when a line carries a NUL byte")
        with open(os.path.join(tmp17, "raw17_copy"), "wb") as fh17:
            fh17.write(b"one\n\xff see " + q17.encode() + b" row 7\n")
        subprocess.run(["git", "add", "raw17_copy"], check=True)
        subprocess.run(g17 + ["commit", "-q", "-m", "raw17_copy"], check=True)
        if range17("HEAD~1..HEAD")[0] != 0:
            failures.append("--range over a copied old line with a non-UTF-8 byte must exit 0")
        subprocess.run(["git", "reset", "-q", "--hard", "HEAD~2"], check=True)
        # what the default branch has already is not charged to a branch that takes it in; and the default branch's own push is asked
        commit17("branch work", c="c")
        subprocess.run(["git", "checkout", "-q", "-b", "side", "HEAD~1"], check=True)
        commit17(f"on main ({q17} row 9)", b=f"b\nsee {q17} row 9")
        subprocess.run(["git", "update-ref", "refs/remotes/origin/main", "HEAD"], check=True)
        rc17 = range17("HEAD~1..HEAD")[0]
        if rc17 != 1:
            failures.append(f"--range over what the default branch itself received must be asked (exit 1); it exited {rc17}")
        subprocess.run(["git", "checkout", "-q", "-"], check=True)
        subprocess.run(g17 + ["merge", "-q", "--no-edit", "side"], check=True)
        rc17 = range17("HEAD~1..HEAD")[0]
        if rc17 != 0:
            failures.append(f"--range over a merge that brings the default branch in must not charge its lines or messages; it exited {rc17}")
        # the same where the default branch is called master, as in some of the repositories that carry this text
        subprocess.run(["git", "update-ref", "refs/remotes/origin/master", "refs/remotes/origin/main"], check=True)
        subprocess.run(["git", "update-ref", "-d", "refs/remotes/origin/main"], check=True)
        rc17 = range17("HEAD~1..HEAD")[0]
        if rc17 != 0:
            failures.append(f"--range over a merge that brings in a default branch called master must not charge it; it exited {rc17}")
        subprocess.run(["git", "update-ref", "-d", "refs/remotes/origin/master"], check=True)
        # the default branch drops a line, a branch from before copies it, the forge merges: it was public where that branch began
        third17 = f"a third line ({q17} row 5)"
        commit17("a third line, public", d="one\n" + third17)
        subprocess.run(["git", "checkout", "-q", "-b", "copy"], check=True)
        commit17("the copy", e=third17)
        subprocess.run(["git", "checkout", "-q", "-"], check=True)
        commit17("dropped", d="one")
        subprocess.run(g17 + ["merge", "-q", "--no-ff", "--no-edit", "copy"], check=True)
        subprocess.run(["git", "update-ref", "refs/remotes/origin/main", "HEAD"], check=True)
        rc17 = range17("HEAD~1..HEAD")[0]
        if rc17 != 0:
            failures.append(f"--range over a merge of an older branch that copies a line from where it began must exit 0; it exited {rc17}")
    finally:
        sys.argv = argv17
        os.chdir(here17)
        shutil.rmtree(tmp17, ignore_errors=True)

    # 18. A ROW BELIEVES NOTHING IN A COMMIT THAT origin's DEFAULT BRANCH DOES NOT HAVE (row 481). The leak and its row are on the branch and a
    #     clean commit stands on top, which is all that a second push brings. Both scans of the whole history, every answer to that question.
    tmp18, here18, saved18 = tempfile.mkdtemp(prefix="ppgate-landed-"), os.getcwd(), (MSG_BASELINE, HIST_BASELINE, sys.argv)
    try:
        os.chdir(tmp18)
        g18 = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q"], check=True)
        leak18, at18 = "see projects/claude/" + "saltbench-sys" + "tems" + "/tasks/c.md", []
        for name18, text18, msg18 in (("a", "clean", "c0"), ("b", leak18, "c1 " + leak18), ("c", "clean too", "c2")):
            with open(name18, "w", encoding="utf-8", newline="") as fh:
                fh.write(text18 + "\n")
            subprocess.run(["git", "add", name18], check=True)
            subprocess.run(g18 + ["commit", "-q", "-m", msg18], check=True)
            at18.append(subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip())
        globals()["MSG_BASELINE"], globals()["HIST_BASELINE"] = os.path.join(tmp18, "messages.tsv"), os.path.join(tmp18, "history.tsv")

        def say18(*argv):
            buf, sys.argv = io.StringIO(), ["check_private_paths.py", *argv]
            try:
                with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                    rc = main()
            except SystemExit as e:          # argparse refuses by leaving
                rc = e.code
            return rc, buf.getvalue()
        for kind18 in ("--history", "--messages"):
            if say18(kind18)[0] != 1:
                failures.append(f"CONTROL {kind18}: with no list the planted finding must be red")
            say18(kind18, "--write-baseline")
        for refs18, given18, want18, word18 in (
                ({}, None, 0, "NOT ASKED"), ({}, "main", 1, "does not have the commit"),
                ({"main": 0}, None, 1, "does not have the commit"), ({"main": 0}, "main", 1, "does not have the commit"),
                ({"main": 0, "side/x": 2}, "side", 1, "does not have the commit"),
                ({"main": 1}, "main", 0, None), ({"main": 1}, None, 0, None), ({"master": 2}, None, 0, None),
                ({"main": 0, "master": 2}, "main", 1, "does not have the commit"), ({"main": 0, "trunk": 2}, "trunk", 0, None)):
            for ref18 in ("main", "master", "side/x", "trunk"):
                subprocess.run(["git", "update-ref", *(["refs/remotes/origin/" + ref18, at18[refs18[ref18]]] if ref18 in refs18
                                                       else ["-d", "refs/remotes/origin/" + ref18])], check=True)
            for kind18 in ("--history", "--messages"):
                rc18, out18 = say18(kind18, *(["--default", given18] if given18 else []))
                said18 = [w for w in ("NOT ASKED", "does not have the commit") if w in out18]
                if rc18 != want18 or said18 != ([word18] if word18 else []):
                    failures.append(f"{kind18}, origin has {refs18}, told {given18}: an accepted finding in the second commit of three must give "
                                    f"rc {want18} and say {word18!r} (got rc {rc18}, {said18})")
        def deaf18(*_a):
            raise subprocess.CalledProcessError(128, ["git", "for-each-ref"])
        real18, globals()["not_landed"] = not_landed, deaf18
        try:
            for kind18 in ("--history", "--messages"):
                rc18, out18 = say18(kind18, "--default", "trunk")
                if rc18 != 1 or "could not read what origin's default branch has" not in out18:
                    failures.append(f"{kind18}: where git can not say what the default branch has, the scan must say so and end with 1 (got rc {rc18})")
        finally:
            globals()["not_landed"] = real18
        if say18("--tree", "--default", "main")[0] != 2:
            failures.append("--default beside --tree must be refused (2): that scan does not ask the question")
    finally:
        os.chdir(here18)
        globals()["MSG_BASELINE"], globals()["HIST_BASELINE"], sys.argv = saved18
        shutil.rmtree(tmp18, ignore_errors=True)

    for f in failures:
        print(f"SELF-TEST FAIL: {f}")
    if failures:
        return 1
    print(f"check_private_paths SELF-TEST [gate {self_id()}]: OK "
          f"(empty scan fatal proven FIRST; "
          f"{len(real)} real post-ruling instances caught; {len(planted)} planted "
          f"shapes caught; {len(clean)} compliant forms passed; own source clean; "
          f"message-ratchet verdict driven on both arms; pin audit driven on a "
          f"real scratch repo — trichotomy, published-ref precedence in BOTH "
          f"directions, local-only disclosure; every FAIL path NAMES findings; {mem_receipt})")
    return 0


def _file_mark(path: str):
    """What a write changes even when the bytes are put back: the time, the inode, the size. None: no such file."""
    try:
        st = os.stat(path)
    except FileNotFoundError:
        return None
    return st.st_mtime_ns, st.st_ino, st.st_size


def _peak_rss_bytes(ru_maxrss: int) -> int:
    """ru_maxrss is BYTES on macOS and KILOBYTES on Linux; a budget compared in the wrong unit passes everything."""
    return ru_maxrss if sys.platform == "darwin" else ru_maxrss * 1024


def _history_memory_arm(failures: list) -> str:
    """THE HISTORY WALK MUST NOT HOLD THE HISTORY IN MEMORY (port of jyh/vir#67, 2026-11-14).

    jyh/vir's Scrub hung five times on its history steps: two merges there diff 1.92 GB against one
    parent, and its walk read every diff whole, peaking at 19 GB on a 16 GB runner. THIS copy is worse
    in shape: history_rows() listed every added line of the WHOLE history before scanning. The arm: a
    scratch repo whose one commit adds a SIZE-byte text file, history_mode() run in a child, and the
    child's peak RSS compared against a child that only imports this module. The budget is derived
    from the fixture: the walk may cost less than ONE copy of the diff it read.
    """
    size = 32 * 1024 * 1024
    here = os.path.dirname(os.path.abspath(__file__))
    if sys.platform == "win32":
        # ⛔ A DECLARED LIMIT, NOT A PASS: Windows has no `resource` module, so no peak RSS can be read
        #   here. The arm runs on the Linux and macOS lanes; this lane says it did not measure.
        return "history memory arm NOT MEASURABLE on win32 (no resource module; the Linux lane carries it)"
    probe = ("import resource, sys, io, contextlib; sys.path.insert(0, sys.argv[1]); import check_private_paths as c\n"
             "with contextlib.redirect_stdout(io.StringIO()):\n"
             "    r = c.history_mode(False) if sys.argv[2] == 'walk' else 0\n"
             "print(r, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)")
    with tempfile.TemporaryDirectory() as repo:
        g = ["git", "-C", repo, "-c", "user.name=memory arm", "-c", "user.email=arm@example.invalid"]
        if subprocess.run(["git", "init", "-q", "-b", "trunk", repo], capture_output=True).returncode != 0:
            failures.append("history memory arm: git init failed (the arm could not run)")
            return "history memory arm NOT RUN"
        line = "an ordinary added line of prose, nothing private\n"
        with open(os.path.join(repo, "big.md"), "w", encoding="utf-8", newline="") as fh:
            fh.write(line * (size // len(line)))
        for a in (["add", "big.md"], ["commit", "-q", "-m", "one large added file"]):
            if subprocess.run(g + a, capture_output=True).returncode != 0:
                failures.append(f"history memory arm: git {a[0]} failed (the arm could not run)")
                return "history memory arm NOT RUN"
        peaks, rcs = {}, {}
        for mode in ("idle", "walk"):
            r = subprocess.run([sys.executable, "-c", probe, here, mode], cwd=repo, env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            parts = r.stdout.split()
            if r.returncode != 0 or len(parts) != 2 or not parts[1].isdigit():
                failures.append(f"history memory arm: the {mode} child exited {r.returncode} with no peak")
                return "history memory arm NOT RUN"
            rcs[mode], peaks[mode] = parts[0], _peak_rss_bytes(int(parts[1]))
    if rcs["walk"] != "0":
        failures.append(f"history memory arm: history_mode over a clean one-commit repo returned {rcs['walk']}, "
                        f"not 0 (a clean history must pass; an empty-scan rule must count lines READ, not lines KEPT)")
    cost = peaks["walk"] - peaks["idle"]
    if cost >= size:
        failures.append(f"history memory arm: the walk over one {size} B added file cost {cost} B of peak RSS "
                        f"beyond an idle import -- it holds the diff whole (the vir hang)")
    shown = f"{cost // 1024} KiB" if cost > 0 else "0 KiB (below the idle noise)"
    return (f"history walk cost {shown} over a {size // (1024 * 1024)} MiB diff (budget: under one copy; "
            f"walk peak {peaks['walk'] // 1024} KiB, idle peak {peaks['idle'] // 1024} KiB)")


def _hidden_lines_arm(failures: list) -> None:
    """AN ADDED LINE THAT git, OR THE READER OF ITS DIFF, HIDES IS STILL AN ADDED LINE (salt's arm, from gemini and math-gemini, 2026-12-24).

    One commit adds one forbidden line to each file of `names`, every one in a shape that --range and --history read as nothing: an
    attribute, a driver, a NUL byte, a line-break character inside the line, a text that begins with "++", a file copied from another.
    Both must charge every line, --range by its own file's name, whatever the configuration of the reader's git says. A file that only
    MOVES adds nothing (its text is public already), and that too is no matter of configuration."""
    names = ["plain.md", "attr.md", "binary.md", "driver.md", "conv.md", "nul.md", "a blank.md", "\u0142.md", "cr.md", "ff.md", "ls.md", "plus.md", "plusb.md",
             "copy.md", "utf16.md"]
    before = {"nul.md": "\0\n", "cr.md": "fine\r", "ff.md": "fine\f", "ls.md": "fine\u2028", "plus.md": "++ ", "plusb.md": "++ b/x ", "utf16.md": "fine\n"}
    bad = {n: f"cited at {_SEAT}/briefs/hidden-{i}.md" for i, n in enumerate(names + ["mv.md"])}       # each file's own line: --history names no file
    long = "".join(f"clean line {i} of a file that is long enough to be known again\n" for i in range(30))
    attributes = "attr.md -diff\nbinary.md binary\ndriver.md diff=hide\nconv.md diff=conv\n"
    settings = [("diff.hide.command", "true"), ("diff.conv.textconv", "true"), ("diff.external", "true"), ("diff.dstPrefix", "x/"),
                ("diff.noprefix", "true"), ("core.quotePath", "true"), ("color.diff", "always"), ("diff.renames", "copies"), ("diff.renames", "false"),
                ("diff.relative", "true")]      # they add up, and noprefix beats dstPrefix: so it comes after
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as repo:
        def git(*a):
            return subprocess.run(["git", "-C", repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                                   "-c", "core.autocrlf=false", "-c", "core.hooksPath=/dev/null", *a],
                                  check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()

        def put(name, text):
            with open(os.path.join(repo, name), "w", encoding="utf-16" if name == "utf16.md" else "utf-8", newline="") as fh:
                fh.write(text + "\n")

        def numbers(found):
            return {names[int(n)] if int(n) < len(names) else "moved.md" for line in found for n in re.findall(r"hidden-(\d+)", line)}
        git("init", "-q", "-b", "trunk")
        put("old.md", long + bad["copy.md"]), put("mv.md", long.replace("clean", "moved") + bad["mv.md"])
        git("add", "-A"), git("commit", "-q", "-m", "base")
        base = git("rev-parse", "HEAD")
        put(".gitattributes", attributes), put("old.md", long + bad["copy.md"] + "\none clean line more")
        os.rename(os.path.join(repo, "mv.md"), os.path.join(repo, "moved.md"))
        text = {n: (long if n == "copy.md" else before.get(n, "")) + bad[n] for n in names} | {"blank.md": ""}
        for name in text:
            put(name, text[name])
        whole = {(n, (t.splitlines() or [""])[-1]) for n, t in text.items()}              # what stands behind a break is a line of its own
        git("add", "-A"), git("commit", "-q", "-m", "hidden")
        tip = git("rev-parse", "HEAD")[:12]
        try:
            os.chdir(repo)
            for key, value in [("", "")] + settings:
                if key:
                    git("config", key, value)
                if key == "diff.relative":           # git then shows the folder that it stands in, alone
                    os.mkdir("below"), os.chdir("below")
                got, past = added_lines(f"{base}..HEAD"), [(sha, l) for sha, l in history_rows() if sha == tip]
                for arm, seen, want in (("--range must charge each hidden line to its own file", {f for f, _, _ in scan(got)}, set(names)),
                                        ("--range must charge each hidden line", numbers(l for _, _, l in scan(got)), set(names)),
                                        ("--history must charge each hidden line", numbers(l for _, _, l in scan(past)), set(names)),
                                        ("--range must give each line as it stands in its file", {f for f, _ in whole & set(got)}, set(text)),
                                        ("--history must give each line as it stands in its file", {f for f, l in whole if (tip, l) in past}, set(text))):
                    if seen != want:
                        failures.append(f"{arm} (after {key + '=' + value if key else 'no setting'}): "
                                        f"missed {sorted(want - seen)}, charged {len(seen - want)} other(s) for nothing")
            with tempfile.TemporaryDirectory() as er:
                eg = lambda *a: subprocess.run(["git", "-C", er, "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false",
                                                "-c", "core.autocrlf=false", "-c", "core.hooksPath=/dev/null", *a],
                                               check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()
                eg("init", "-q"); open(os.path.join(er, "ok.txt"), "w", encoding="utf-8").write("clean\n")
                eg("add", "-A"); eg("commit", "-q", "-m", "clean"); eb = eg("rev-parse", "HEAD")
                eg("-c", "i18n.commitEncoding=IBM037", "commit", "-q", "--allow-empty", "-m", "enc")
                eg("config", "i18n.logOutputEncoding", "UTF-16")
                me = os.path.abspath(__file__)
                for mode_lbl, argv in (("--range", ["--range", f"{eb}..HEAD"]), ("--messages", ["--messages"]), ("--history", ["--history"])):
                    r_enc = subprocess.run([sys.executable, me, *argv], cwd=er, capture_output=True, text=True, encoding="utf-8", errors="replace")
                    if r_enc.returncode != 1:
                        failures.append(f"{mode_lbl} must refuse IBM037 commit encoding (got {r_enc.returncode})")
                    if "IBM037" in (r_enc.stdout + r_enc.stderr):
                        failures.append(f"{mode_lbl} must withhold the encoding header name (free text)")
                eg("config", "--unset", "i18n.logOutputEncoding"); eg("reset", "-q", "--soft", "HEAD~1")
        finally:
            os.chdir(here)


# ---------------------------------------------------------------------------
# THE TREE RATCHET — added 2026-08-29 by the helm on the council's row m.
#
# WHY A SECOND ARM. The delta gate fired on FIVE consecutive pushes for one file
# (08/29 00:19-01:16 UTC) and nobody repaired it; the sixth push touched other
# files, its delta was clean, and the run went GREEN with the violation still
# in the tree. A delta gate charges the commit that ADDS a path; it cannot
# charge the tree for KEEPING one. That is the stale-known-hole shape: a fired
# gate that is not acted on is laundered by the next green.
#
# WHY NOT A WHOLE-TREE GATE. The tree carried 67 findings in 27 files on the
# day this was written, most of them line-anchored bus citations in 08/13-08/16
# ledgers that are RECORDS and were never in the ruling's scope to rewrite. A
# gate that reds on all of them would be routed around inside a day.
#
# SO: A RATCHET. `private_paths_baseline.tsv` lists the ACCEPTED residue as
# (file, line-sha16). `--tree` scans every tracked text file and REDS on any
# finding NOT in the baseline -- new residue, or residue that moved (a moved
# line hashes the same but its file changed; an edited line hashes anew).
# Baseline entries no longer present are reported as debt paid, never as a
# failure. The baseline shrinks by `--write-baseline` after a real repair; it
# grows only by the same explicit act, which is a reviewed diff, not a silent
# pass. The gate's own source is excluded (it assembles the shapes from parts
# and is self-tested for that separately).
# ---------------------------------------------------------------------------
BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "private_paths_baseline.tsv")


def tree_rows(exclude_self: bool = True) -> list[tuple[str, str]]:
    """(path, line) for every line of every tracked text file."""
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True,
                         check=True).stdout.decode("utf-8", "replace")
    rows: list[tuple[str, str]] = []
    try:
        own = os.path.relpath(os.path.abspath(__file__), os.getcwd())
    except ValueError:
        # Windows: the cwd is on another drive (a self-test scratch repo under C:\ beside a checkout on D:\), so this
        #   file cannot be in the scanned tree and there is nothing to exclude (systems, 2026-10-17, measured on jas #503).
        own = None
    # each path ONCE: a conflicted index names it once per stage
    for path in dict.fromkeys(out.split("\0")):
        if not path or (exclude_self and path == own):
            continue
        try:
            with open(path, "rb") as fh:
                blob = fh.read()
        except (IsADirectoryError, FileNotFoundError):
            continue
        if b"\0" in blob[:8192]:
            continue  # binary
        for line in blob.decode("utf-8", "replace").splitlines():
            rows.append((path, line))
    return rows


def load_baseline():
    """set of accepted (path, line-sha) pairs, or None when no baseline file exists.

    None and empty are DIFFERENT verdicts, exactly as in load_msg_baseline and
    load_history_baseline: a MISSING file plus findings means the ratchet was
    never armed here (arm it deliberately); an EMPTY one plus findings falls
    through to the verdict, where the finding reds as NEW.
    """
    try:
        with open(BASELINE, encoding="utf-8") as fh:
            return {tuple(l.rstrip("\n").split("\t")[:2])
                    for l in fh if l.strip() and not l.startswith("#")}
    except FileNotFoundError:
        return None


def _tree_unarmed_fatal(baseline, finding_count: int) -> bool:
    """The tree twin of _msg_unarmed_fatal. None is not the empty set.

    Until this existed, load_baseline() returned set() for BOTH a missing file
    and an armed-and-clean one, so `if not base and found:` printed "--tree has
    NO BASELINE" over a baseline that was PRESENT, ARMED and deliberately EMPTY
    -- and prescribed `--tree --write-baseline`, which would have accepted the
    very findings the gate had just caught. The message was wrong and the
    remedy it printed was the one act that must not be taken.
    """
    return baseline is None and finding_count > 0


def merge_write_baseline(path: str, header: str, key_of, rows: list, shrink: bool) -> tuple:
    """Write a baseline WITHOUT erasing what a reader wrote in it (the helm's item 12, 2026-10-16).

    `rows` is [(key, line)] for every finding the scan sees; `key_of(line)` reads the same key back from an existing
    row. Every `#` line and blank line is kept IN PLACE, and every existing row is kept VERBATIM (extra fields too).
    shrink=False (history, messages: "this list does not shrink"): nothing is dropped, so the old file is a byte prefix
    of the new one. shrink=True (tree: "shrink it after a repair"): an existing row whose key the scan no longer sees
    is dropped, and returned so the caller NAMES it. New keys are appended in sorted order. A missing file gets
    `header`. Returns (kept, added, dropped_lines).
    ⛔ Until 2026-10-16 every write REGENERATED its file from the scan, so `--history --write-baseline` on saltbench
       dropped a Captain's-word entry and a desk row's text while every gate stayed green.
    """
    want = dict(rows)
    out, seen, dropped = [], set(), []
    if os.path.exists(path):
        with open(path, encoding="utf-8", newline="") as fh:
            old = fh.read()
        if old and not old.endswith("\n"):
            old += "\n"
        for line in old.splitlines(keepends=True):
            body = line.rstrip("\r\n")
            if not body.strip() or body.startswith("#"):
                out.append(line)
                continue
            k = key_of(body)
            if shrink and k not in want:
                dropped.append(body)
                continue
            out.append(line)
            seen.add(k)
    else:
        out.append(header)
    added = 0
    for k in sorted(want):
        if k not in seen:
            out.append(want[k] + "\n")
            seen.add(k)
            added += 1
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write("".join(out))
    return len(seen) - added, added, dropped


def tree_findings() -> list[tuple[str, str, str]]:
    return scan(tree_rows())


def tree_mode(write: bool) -> int:
    found = tree_findings()
    keys = {(f, line_sha(line)) for f, _, line in found}
    if write:
        # newline="" so a write on Windows does not emit CRLF into a byte-compared file
        # (jas's encoding-hygiene gate caught this when the ratchet was ported there: a file that
        # ships byte-identical to three repos must satisfy the STRICTEST repo's gates, not the
        # source's -- a port inherits the destination's rules, measured 08/29).
        kept, added, dropped = merge_write_baseline(
            BASELINE,
            "# private_paths_baseline.tsv -- ACCEPTED residue for the tree ratchet "
            "(check_private_paths.py --tree).\n# file<TAB>line-sha16<TAB>what. "
            "Shrink it after a repair with --tree --write-baseline; a growth is a "
            "reviewed diff.\n",
            lambda l: tuple(l.split("\t")[:2]),
            [((f, line_sha(line)), f"{f}\t{line_sha(line)}\t{what}") for f, what, line in sorted(found)],
            shrink=True)
        print(f"check_private_paths --write-baseline: {len(found)} accepted residue "
              f"line(s) in {len({f for f,_,_ in found})} file(s) in {os.path.basename(BASELINE)} "
              f"({kept} kept in place, {added} appended, {len(dropped)} paid row(s) dropped; every # line kept)")
        for d in dropped:
            print(f"  dropped (paid): {d}")
        return 0
    base = load_baseline()
    if _tree_unarmed_fatal(base, len(found)):
        print(f"FAIL [gate {self_id()}]: --tree has NO BASELINE and the tree carries "
              f"{len(found)} finding(s), NAMED below. Write the baseline deliberately "
              f"with --tree --write-baseline (a reviewed act, not a fix).\n")
        print("\n".join(finding_lines(found)))
        return 1
    if base is None:      # missing AND clean: not unarmed-fatal, and the set ops below need a set
        base = set()
    new = [f for f in found if (f[0], line_sha(f[2])) not in base]
    paid = base - keys
    if new:
        print(f"FAIL [gate {self_id()}] TREE RATCHET: {len(new)} private-record path(s) "
              f"in the tree that the baseline does not accept.\n")
        print("A delta gate fired on these (or would have) and the tree still carries")
        print("them. Rewrite as ROLE wording or a bare filename; do not add to the")
        print("baseline unless the council preserved the site.\n")
        print("\n".join(finding_lines(new)))
        return 1
    print(f"check_private_paths --tree [gate {self_id()}]: OK ({len(found)} accepted residue "
          f"line(s) in {len({f for f,_,_ in found})} file(s), all in the baseline; "
          f"{len(paid)} baseline entr{'y' if len(paid)==1 else 'ies'} no longer present"
          + (" -- debt paid; shrink the baseline with --tree --write-baseline" if paid else "")
          + "). 0 NEW residue.")
    return 0


# ---------------------------------------------------------------------------
# THE MESSAGE RATCHET — added 2026-08-30 by the helm on the council's row u.
#
# WHY A THIRD ARM. The delta gate charges the PUSH that carries a violating
# message; it cannot charge history for KEEPING one. Measured on the flagship
# repo: a merge push landed four branch commits whose messages cite the
# private record, the delta gate fired ON THAT RUN — and every later push was
# green, because the four had fallen into the next scan's BASE. Same
# laundering the tree ratchet closed for FILES, in the arm that had no
# ratchet. And a message is WORSE than a file here: a tracked file can be
# repaired, a pushed message cannot be edited without a force-push, which the
# council ruled out (08/30: ACCEPT + record, NO history rewrite).
#
# SO: A RATCHET, keyed on the one immutable identity a message has — its
# commit sha. `private_paths_message_baseline.tsv` lists the ACCEPTED
# historical commits. `--messages` scans EVERY message reachable from HEAD and
# REDS on any violating commit NOT in the baseline. Baseline entries absent
# from the scanned history are reported, never failed: a branch rooted before
# them legitimately lacks them, and after a rewrite membership—not
# existence—is the only claim the sha can carry.
#
# ⛔ THE BASELINE STORES sha + shape ONLY, NEVER THE OFFENDING LINE: a quoted
# excerpt would put the private path INTO the tree, where the tree ratchet
# (correctly) reds on it. The explanation of a rule is a carrier of the rule.
# ---------------------------------------------------------------------------
MSG_BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "private_paths_message_baseline.tsv")

# ---------------------------------------------------------------------------
# ⛔⛔ THE HISTORY ARM (`--history`), ADDED 2026-09-11 ON THE HELM'S RULING.
# Measured that night across the fleet: salt, saltbench and saltworks CI run
# `--range` and `--tree` and ZERO history scans, and `argparse` REJECTED the
# flag in all three — x86lean's copy was the only one that had it.
#   ⇒ IT IS NOT THAT CI DECLINED TO RUN THE ARM. THE ARM WAS ABSENT, so the
#     population it reads had never been looked at. The exposure in this repo
#     was UNMEASURED — not clean, not dirty, UNLOOKED-AT.
#
# WHAT THE OTHER THREE ARMS CANNOT SEE, WHICH IS THE WHOLE REASON FOR THIS ONE:
#   --range     scans ONE push's delta. A push whose CI run was CANCELLED is
#               never re-scanned by any later run: each push reads its OWN
#               range. (This seat's own card, paid for on a live branch.)
#   --tree      scans the CURRENT tree. A path added in one commit and removed
#               in the next is INVISIBLE to it — and still in the history a
#               clone hands out.
#   --messages  scans commit MESSAGES across all history, never their CONTENT.
#   ⇒ A private path that entered before this gate existed, or in a push whose
#     run was cancelled, and was later tidied out of the tree, is reachable by
#     `git log -p` on a public clone and by NOTHING in this file until now.
#
# ⛔ IT IS ITS OWN RATCHET WITH ITS OWN BASELINE, and that is not bookkeeping.
# The helm's near-miss the same night: it borrowed x86lean's script to measure
# salt and got "FAIL, 84 private-record paths" — a BASELINE MISMATCH, not a
# leak, and it was one command from publishing that.
#   ⇒ 🔑 A BORROWED INSTRUMENT CARRIES ITS OWN BASELINE, SO A CROSS-REPO RUN
#     MEASURES THE DIFFERENCE BETWEEN BASELINES AND NOT THE SUBJECT.
# So this arm is implemented HERE, in this repo's own checker, against a
# baseline written from this repo's own history. Nothing is copied in.
# ---------------------------------------------------------------------------
HIST_BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "private_paths_history_baseline.tsv")


def load_hist_baseline() -> set:
    """The accepted (sha, what) pairs. Absent file = empty set, never a pass."""
    out = set()
    if not os.path.exists(HIST_BASELINE):
        return out
    with open(HIST_BASELINE, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2:
                out.add((parts[0], parts[1]))
    return out


def history_rows(keep=None, counter=None) -> list:
    """(sha, added text) for every line every commit in history ADDS; with `keep`, only the rows keep()
    accepts, and `counter[0]` counts every added line READ, kept or not (the empty-scan rule's population).

    ⛔ STREAMED, NEVER HELD WHOLE (port of jyh/vir#67). Each diff is read through a pipe. history_mode
    keeps only the rows scan() flags (scan is per-row), so memory follows the findings and not the size
    of the history; with no `keep`, the self-test's arms get every row exactly as before.

    ⛔ Per commit against its FIRST parent, so a merge is charged for what it
    brings and not for the whole of the branch it merges. A root commit is
    diffed against the empty tree, or its contents would never be read at all —
    and the first commit is exactly where a pre-gate path would sit.
    """
    EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"

    def added_against(base, sha, filt=None):
        return [l for _, l in _stream_added([*ADDED_DIFF, base, sha]) if filt is None or filt(l)]

    def kept(sha, line):
        if counter is not None:
            counter[0] += 1
        return keep is None or keep((sha[:12], line))

    shas = subprocess.run(["git", "rev-list", "HEAD"], capture_output=True,
                          text=True, encoding="utf-8", errors="replace", check=True).stdout.split()
    rows = []
    for sha in shas:
        parents = subprocess.run(["git", "rev-list", "--parents", "-n", "1", sha],
                                 capture_output=True, text=True, encoding="utf-8", errors="replace",
                                 check=True).stdout.split()[1:]
        if not parents:
            # a ROOT commit against the empty tree: the first commit is exactly where a
            # pre-gate path sits, and diffing it against nothing would never read it.
            add = added_against(EMPTY_TREE, sha, lambda l: kept(sha, l))
        elif len(parents) == 1:
            add = added_against(parents[0], sha, lambda l: kept(sha, l))
        else:
            # ⛔⛔ A MERGE IS CHARGED ONLY FOR CONTENT **NO PARENT HAD**, AND THE FIRST CUT OF
            #   THIS FUNCTION GOT IT WRONG. It diffed against the FIRST PARENT alone, so a
            #   merge was charged for everything the OTHER branch brought — content the branch
            #   commit had ALREADY been charged for, one row above it in the same scan.
            #   ⇒ Driven on a throwaway repo (root, side branch adding a path, main moves on,
            #     --no-ff merge): the arm charged TWO commits, the adding one and the merge.
            #   ⇒ It is FAIL-CLOSED, so nothing was missed — but it inflates every baseline
            #     with duplicate shas and, worse, **a future merge that carries an
            #     already-accepted line is charged as a NEW sha and REDS.** A gate that reds on
            #     a correct merge is a gate people learn to override.
            #   ⇒ 🔑 AND THE EVIL MERGE IS WHY THIS IS AN INTERSECTION AND NOT A SKIP: a merge
            #     can introduce content NEITHER parent had, and skipping merges would make that
            #     invisible. A line is the merge's own exactly when it is added against EVERY
            #     parent.
            # ⛔ SMALLEST PARENT FIRST, THEN MEMBERSHIP (port of jyh/vir#67): the intersection is a
            #   subset of every parent's added set, so it is built from the parent whose diff adds the
            #   fewest lines and each other parent's diff is streamed as a filter on it. The counter
            #   counts the FIRST-PARENT view only, as the population a merge contributes.
            order = sorted(parents, key=lambda pa: _added_line_count(pa, sha))
            common = set(added_against(order[0], sha, lambda l: keep is None or keep((sha[:12], l))))
            for pa in order[1:]:
                if not common:
                    break
                common = set(added_against(pa, sha, lambda l: l in common))
            # preserve order and multiplicity from the first-parent view
            add = added_against(parents[0], sha, lambda l: kept(sha, l) and l in common)
        for line in add:
            rows.append((sha[:12], line))
    return rows


def _added_line_count(base: str, sha: str) -> int:
    """Lines the diff base..sha adds, from --numstat (a binary file's `-` counts 0): the ORDER key for a
    merge's parents, never a verdict."""
    out = subprocess.run(["git", "diff", "--numstat", "--no-color", base, sha],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    return sum(int(f) for f in (l.split("\t", 1)[0] for l in out.splitlines()) if f.isdigit())


def _is_hit(row) -> bool:
    """scan() is a per-row predicate, so keeping only the rows it flags changes no verdict."""
    return bool(scan([row]))


def history_mode(write: bool, name=None) -> int:
    if is_shallow():
        print("FAIL: this is a SHALLOW clone. A full-history ratchet on a "
              "truncated history scans the truncation, not the history.\n"
              "      CI must check out with `fetch-depth: 0` for this job.")
        return 1
    read = [0]
    try:
        rows = history_rows(keep=_is_hit, counter=read)
    except subprocess.CalledProcessError as e:
        print(f"FAIL: could not read history from HEAD: {e}")
        return 1
    # ⛔ AN EMPTY SCAN IS NOT A CLEAN SCAN. Same refusal as every other arm:
    #   this gate reports a NEGATIVE, and a negative from a population of zero
    #   is the shape every silent failure in this campaign has taken.
    #   ⛔ The population is the lines READ, not the rows KEPT: `rows` now holds only findings, and a
    #   clean history keeps none.
    if _is_empty_scan_fatal(range(read[0])):
        print("FAIL: scanned ZERO added lines across HEAD's history. An empty "
              "scan is not a clean scan — this gate refuses to report success "
              "on it.")
        return 1
    found = scan(rows)
    per = {}
    for sha, what, line in found:
        per.setdefault((sha, what), line)
    if write:
        kept, added, _ = merge_write_baseline(
            HIST_BASELINE,
            "# private_paths_history_baseline.tsv -- ACCEPTED historical commits whose "
            "ADDED LINES carry a private-record path (check_private_paths.py --history).\n"
            "# sha<TAB>what. NEVER the line itself: an excerpt would put the path into the "
            "tree, where the tree ratchet reds on it.\n"
            "# A pushed commit's content cannot be repaired without a force-push (ruled out "
            "08/30), so this list does not shrink; a growth is a reviewed diff.\n",
            lambda l: tuple(l.split("\t")[:2]),
            [(k, f"{k[0]}\t{k[1]}") for k in sorted(per)],
            shrink=False)
        print(f"check_private_paths --history --write-baseline: {len(per)} accepted "
              f"finding(s) in {os.path.basename(HIST_BASELINE)} (APPEND-ONLY: {kept} kept, "
              f"{added} appended; every # line kept)")
        return 0
    bad_enc = non_utf8_encodings("HEAD")
    if bad_enc:
        print(f"FAIL [gate {self_id()}] HISTORY RATCHET: {len(bad_enc)} commit(s) declare a non-UTF-8 encoding header:")
        for sha, _ in bad_enc[:20]:
            print(f"  {sha[:12]}  (its encoding header is not UTF-8)")
        return 1
    base = load_hist_baseline()
    try:
        fresh = not_landed(name)
    except subprocess.CalledProcessError as e:
        print(f"FAIL: could not read what origin's default branch has: {e}")
        return 1
    young = {sha[:12] for sha in fresh or ()}       # a row and a finding hold 12 digits; the commits were asked with all of theirs
    early = {k for k in per if k in base and k[0] in young}
    if landed_words(len(early), fresh):
        print(landed_words(len(early), fresh))
    base = base - early
    new = [k for k in sorted(per) if k not in base]
    # ⛔⛔ TWO NUMBERS, BECAUSE ONE OF THEM USED TO CARRY THE OTHER'S LABEL.
    #   This line said "N commits scanned" and reported `len(set(sha for sha in rows))` —
    #   the commits that CONTRIBUTED ADDED LINES, not the commits walked. Harmless until
    #   the merge-semantics fix landed, at which point merges correctly contribute nothing
    #   and the figure fell from 359 to 254 on an unchanged history.
    #   ⇒ 🔑 AND IT IS THE WORST POSSIBLE FIELD TO MISLABEL: **this number is how the
    #     shallow-clone defect was caught** — a CI run printing "OK (1 commits scanned)"
    #     while its sibling printed 358. A reader who cannot trust the denominator has lost
    #     the one signal that distinguishes "passed" from "ran on anything".
    #   ⇒ So: the WALK is reported, the CONTRIBUTORS are reported, and neither wears the
    #     other's name. A truncated history now shows up in the first number, where it
    #     cannot hide inside a plausible-looking smaller one.
    #   ⛔ Counted from git, not from `rows`: the walk is the thing being reported, and
    #     deriving it from the findings is how the two got conflated in the first place.
    nwalked = len(subprocess.run(["git", "rev-list", "HEAD"], capture_output=True,
                                 text=True, encoding="utf-8", errors="replace", check=True).stdout.split())
    ncommits = len(set(r[0] for r in rows))
    if new:
        print(f"FAIL: {len(new)} NEW private-record path(s) in history, not accepted by "
              f"{os.path.basename(HIST_BASELINE)} ({nwalked} commits walked):")
        for sha, what in new[:20]:
            print(f"  {sha}  {what}")
        return 1
    # ⛔ `rows` holds only the rows scan() flags (PR 434), so len(rows) is HITS, never added lines; the lines
    #   READ are read[0], the same population the empty-scan refusal above is keyed on (self-test arm 15).
    print(f"check_private_paths --history: OK ({nwalked} commits WALKED, "
          f"{read[0]} added lines READ; {len(rows)} hit row(s) in {ncommits} commit(s); "
          f"{len(base)} accepted historical finding(s), 0 new)")
    return 0


def load_msg_baseline():
    """set of accepted shas, or None when no baseline file exists.

    None and empty are DIFFERENT verdicts: a missing file plus findings means
    the ratchet was never armed here (fatal, arm it deliberately); an empty
    file plus findings means the repo was measured clean and something NEW
    arrived (fatal, and the finding is the point)."""
    try:
        with open(MSG_BASELINE, encoding="utf-8") as fh:
            return {l.split("\t")[0].strip() for l in fh
                    if l.strip() and not l.startswith("#")}
    except FileNotFoundError:
        return None


def msg_ratchet_verdict(found_shas, baseline):
    """(new, absent) — pure, so the self-test can drive both arms without git."""
    new = [s for s in found_shas if s not in baseline]
    absent = sorted(baseline - set(found_shas))
    return new, absent


def _msg_unarmed_fatal(baseline, finding_count: int) -> bool:
    """None is not the empty set: a MISSING baseline plus findings means the
    ratchet was never armed here (arm it deliberately); an EMPTY one plus
    findings falls through to the verdict, where the finding reds as NEW."""
    return baseline is None and finding_count > 0


def messages_mode(write: bool, name=None) -> int:
    if is_shallow():
        print("FAIL: this is a SHALLOW clone. A full-history ratchet on a "
              "truncated history scans the truncation, not the history.\n"
              "      CI must check out with `fetch-depth: 0` for this job.")
        return 1
    try:
        raw_rows = _commits_with_encoding("HEAD")
        rows = [(sha, body) for sha, _, body in raw_rows]
        bad_enc = [(sha, enc) for sha, enc, _ in raw_rows if enc and enc.lower() not in ("utf-8", "utf8")]
        if bad_enc and not write:
            print(f"FAIL [gate {self_id()}] MESSAGE RATCHET: {len(bad_enc)} commit(s) declare a non-UTF-8 encoding header:")
            for sha, _ in bad_enc[:20]:
                print(f"  {sha[:12]}  (its encoding header is not UTF-8)")
            return 1
    except subprocess.CalledProcessError as e:
        print(f"FAIL: could not read history from HEAD: {e}")
        return 1
    if _is_empty_scan_fatal(rows):
        print("FAIL: scanned ZERO commits from HEAD. An empty scan is not a "
              "clean scan — this gate refuses to report success on it.")
        return 1
    found = scan(rows)
    per_sha: dict = {}
    for sha, what, line in found:
        per_sha.setdefault(sha, (what, line))
    if write:
        # newline="" for the same reason as the tree baseline: a file shipped
        # byte-identical to three repos must satisfy the STRICTEST repo's
        # encoding gate (jas), not the source's.
        kept, added, _ = merge_write_baseline(
            MSG_BASELINE,
            "# private_paths_message_baseline.tsv -- ACCEPTED historical commits whose "
            "MESSAGES carry a private-record path (check_private_paths.py --messages).\n"
            "# sha<TAB>what. NEVER the line itself: an excerpt would put the path into "
            "the tree, where the tree ratchet reds on it.\n"
            "# A pushed message cannot be repaired without a force-push (ruled out "
            "08/30), so this list does not shrink; a growth is a reviewed diff that "
            "should be nearly impossible to justify.\n",
            lambda l: l.split("\t")[0].strip(),
            [(sha, f"{sha}\t{per_sha[sha][0]}") for sha in sorted(per_sha)],
            shrink=False)
        print(f"check_private_paths --messages --write-baseline: {len(per_sha)} accepted "
              f"commit(s) in {os.path.basename(MSG_BASELINE)} (APPEND-ONLY: {kept} kept, "
              f"{added} appended; every # line kept)")
        return 0
    base = load_msg_baseline()
    if _msg_unarmed_fatal(base, len(per_sha)):
        print(f"FAIL [gate {self_id()}]: --messages has NO BASELINE and history carries "
              f"{len(per_sha)} violating message(s), NAMED below. Arm it deliberately "
              f"with --messages --write-baseline (a reviewed act, not a fix).\n")
        print("\n".join(finding_lines(
            [(sha, per_sha[sha][0], per_sha[sha][1]) for sha in sorted(per_sha)])))
        return 1
    try:
        fresh = not_landed(name)
    except subprocess.CalledProcessError as e:
        print(f"FAIL: could not read what origin's default branch has: {e}")
        return 1
    early = {sha for sha in per_sha if sha in (base or ()) and sha in (fresh or ())}
    if landed_words(len(early), fresh):
        print(landed_words(len(early), fresh))
    new, absent = msg_ratchet_verdict(list(per_sha), (base or set()) - early)
    if new:
        print(f"FAIL [gate {self_id()}] MESSAGE RATCHET: {len(new)} commit message(s) "
              f"citing the private record that the baseline does not accept.\n")
        print("The delta gate charges a push once; this arm makes sure a fired-and-")
        print("unrepaired message cannot launder into the next scan's base. A pushed")
        print("message cannot be edited without a force-push — which is why the ONLY")
        print("acceptable fix is catching it BEFORE the push, and why growing the")
        print("baseline needs a council word, not a green build.\n")
        print("\n".join(finding_lines(
            [(sha, per_sha[sha][0], per_sha[sha][1]) for sha in new])))
        return 1
    print(f"check_private_paths --messages [gate {self_id()}]: OK ({len(rows)} messages "
          f"scanned from HEAD; {len(per_sha)} accepted historical commit(s), all in the "
          f"baseline; {len(absent)} baseline entr{'y' if len(absent)==1 else 'ies'} not in "
          f"this history (a branch may predate them — membership, never existence). "
          f"0 NEW violating messages.")
    return 0


# --range could not look (a shallow clone, a range that git could not read): no commit was judged. The same 3 as in the two sibling gates.
COULD_NOT_LOOK = 3


def main() -> int:
    ap = argparse.ArgumentParser(description="council 5b firewall gate")
    ap.add_argument("--range", default=None,
                    help="git revision range to scan (messages + added lines)")
    ap.add_argument("--default", default=None, metavar="NAME",
                    help="with --range, --messages and --history: origin's default branch, where the caller knows it (else main or master, "
                         "whichever origin has)")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--tree", action="store_true",
                    help="ratchet: whole-tree residue vs the committed baseline")
    ap.add_argument("--messages", action="store_true",
                    help="ratchet: every message reachable from HEAD vs the committed baseline")
    ap.add_argument("--history", action="store_true",
                    help="ratchet: added lines of EVERY commit in history vs the "
                         "committed baseline (the arm --range and --tree cannot see)")
    ap.add_argument("--write-baseline", action="store_true",
                    help="with --tree/--messages: (re)write that accepted-residue baseline")
    args = ap.parse_args()

    if sum(bool(x) for x in (args.tree, args.messages, args.history)) > 1:
        print("FAIL: --tree, --messages and --history are separate ratchets with "
              "separate baselines; run them as separate steps so a red names its arm.")
        return 1

    if args.default is not None and (args.tree or args.self_test):
        ap.error("--default applies only to --range, --messages and --history")       # a flag that is taken and ignored runs another check

    if args.history:
        return history_mode(args.write_baseline, args.default)

    if args.tree:
        return tree_mode(args.write_baseline)

    if args.messages:
        return messages_mode(args.write_baseline, args.default)

    if args.self_test:
        return self_test()

    if args.range is None:
        print("FAIL: --range is required. This gate scans a DELTA by design; "
              "see the module docstring for why a full-history scan is red.")
        return 1

    if is_shallow():
        print("FAIL: this is a SHALLOW clone. A delta gate on a one-commit "
              "checkout scans one commit and reports success.\n"
              "      CI must check out with `fetch-depth: 0` for this job.")
        return COULD_NOT_LOOK

    file_arm = range_is_two_dot(args.range)
    try:
        raw_msgs = _commits_with_encoding(args.range)
        msgs = [(sha, body) for sha, _, body in raw_msgs]
        bad_enc = [(sha, "an encoding header that is not UTF-8: unset i18n.commitEncoding, then make the commit again", "") for sha, enc, _ in raw_msgs if enc and enc.lower() not in ("utf-8", "utf8")]
        lines = added_lines(args.range) if file_arm else []
        public, landed = mainline(args.range, args.default)
        fresh = scan([m for m in msgs if m[0] not in landed], NEW_ONLY)
        if file_arm:
            fresh += only_new(scan(lines, NEW_ONLY), public)
    except subprocess.CalledProcessError as e:
        print(f"FAIL: could not read '{args.range}': {e}")
        return COULD_NOT_LOOK

    # FAIL CLOSED: nothing scanned is not the same as nothing wrong. A push that
    # genuinely adds no commit does not reach this gate at all.
    if _is_empty_scan_fatal(msgs):
        print(f"FAIL: scanned ZERO commits for '{args.range}'. An empty scan is "
              f"not a clean scan — this gate refuses to report success on it.")
        return 1

    exempt = active_exemptions()
    bad, exempted = partition(scan(msgs) + scan(lines), exempt)
    bad += fresh + bad_enc

    # THE PIN AUDIT — the arm a delta scan cannot have. Run before the verdict,
    # because a drifted pin is a failure even on a push that touches nothing.
    intact, drifted, unresolvable, local_only = audit_pins(exempt)
    if drifted:
        print(f"FAIL [gate {self_id()}]: {len(drifted)} PRESERVED-RECORD PIN(S) "
              f"HAVE DRIFTED.\n")
        print("The 2026-08-25 ruling preserved these sites EXACTLY. A pin that no")
        print("longer matches means the preserved record changed -- which the")
        print("exemption does not cover and was never intended to hide.\n")
        for e in drifted:
            print(f'  {e["file"]}  @{e["ref"]}  pin {e["sha"]} no longer matches')
        print("\nEither restore the line byte-for-byte, or take a new ruling.")
        return 1

    if bad:
        print(f"FAIL [gate {self_id()}]: {len(bad)} private-record path(s) "
              f"entering a PUBLIC repo.\n")
        print("Council 2026-08-25 ruled the firewall line at PATHS: paths into")
        print("the private record are forbidden on public repos. Bare filenames")
        print("are softened; role-wording is the standard. Rewrite the reference")
        print("as a ROLE ('the helm's brief') or a bare filename, not a path.\n")
        print("\n".join(finding_lines(bad)))
        print("\nIF YOU ARE DEMONSTRATING A FORBIDDEN FORM rather than citing one:")
        print("assemble it from parts or describe it in words. A literal example")
        print("is still an instance -- this gate tripped ITSELF three times that")
        print("way on its first run, and the paragraph explaining how to avoid it")
        print("sits in this script, which is the one file nobody opens while")
        print("fixing a commit the tool just refused. (compiler seat, 08/25.)")
        print("\nA commit message already pushed cannot be edited without a")
        print("force-push; fix it BEFORE the push, which is why this runs here.")
        return 1

    if exempted:
        print(f"NOTE [gate {self_id()}]: {len(exempted)} finding(s) EXEMPTED BY "
              f"RULING (2026-08-25) -- preserved-record sites, pinned byte-exact.")
        print("      THIS IS NOT A CLEAN RESULT. These lines DO cite the private")
        print("      record; they are preserved deliberately and are green only")
        print("      while they match their pins exactly.")
        for e in exempted:
            print(f"        {e[0]}  {e[1]}")
    if exempt:
        print(f"  PIN AUDIT: {len(intact)} intact, {len(drifted)} drifted, "
              f"{len(unresolvable)} unresolvable"
              + (" (ref not in this checkout -- NOT counted as intact)"
                 if unresolvable else "")
              + (f"; {len(local_only)} resolved from a LOCAL ref only -- a "
                 f"verdict about this checkout, not the published record"
                 if local_only else ""))
    else:
        print(f"  PIN AUDIT: not applicable in '{repo_slug() or 'unknown repo'}'"
              f" -- {len(EXEMPT)} pin(s) exist and none are scoped here."
              f" Stated rather than silently skipped.")

    if file_arm:
        arm2 = f"{len(lines)} added lines scanned"
    else:
        arm2 = ("FILE ARM NOT RUN -- '" + args.range + "' is not a two-dot "
                "range, so `git diff` would compare the working tree, not the "
                "delta. This is a DECLARED GAP, not a clean result")
    print(f"check_private_paths [gate {self_id()}]: OK ({len(msgs)} commit messages scanned and "
          f"{arm2}, for '{args.range}'; " + ("0 paths into the private record" if not exempted else f"0 UNEXEMPTED paths, {len(exempted)} EXEMPTED BY RULING -- see the NOTE above; this line is NOT a clean bill") + "). "
          f"Not scanned, by ruling: {'; '.join(PRESERVED)}.\n"
          f"  WATCHING {len(FORBIDDEN)} shapes: "
          + "; ".join(w for _, w in FORBIDDEN) + ".\n"
          f"  AND IN NEW TEXT ONLY {len(NEW_ONLY)}: " + "; ".join(w for _, w in NEW_ONLY) + ".\n"
          f"  ROOTS ARE A HAND-COPIED SNAPSHOT of a fleet map that lives OUTSIDE"
          f" these repos and MOVES. ROOT-SET DIGEST {ROOTS_DIGEST} -- DERIVED from the list, so"
          f" two gated repos printing the same digest are PROVABLY reconciled and the date below"
          f" is prose that decides nothing (row MK). Last reconciled {ROOTS_RECONCILED} by"
          f" {ROOTS_OWNER}; NEXT RE-MEASURE DUE {ROOTS_REMEASURE_DUE}. WATCHING"
          f" {len(_ROOTS)} ROOTS BY NAME. A private root born after that date is"
          f" NOT watched until this list is edited -- and the count is printed"
          f" so a reader can compare it against the fleet map instead of"
          f" trusting the date, which is the check the date alone cannot carry.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

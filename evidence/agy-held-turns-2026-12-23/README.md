# The turns that the Gemini client held open (2026-12-23, seat `bench`)

The cells of the Gemini lane were read again on the run box, for the ADDENDUM of 2026-12-23 in `harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md`, which has the findings. No model was called, and
nothing was written to a cell.

**In 13 of the 332 phases of record** (13 cells, all salt-diet) no conversation of the cell took a step for more than two minutes before a turn ended, while a command that an agent had put in the background
was still open. That is 34,230 of the 316,195 seconds of the salt-diet arm's walls. One wait is left out of the count: the 120 s after which the turn loop stops a client that does not answer its last message.
In two cells of level 8 the loop waited 600 s for its probe first, and there the 120 s that follow are left out too.

| file | what it is |
|---|---|
| `turns.tsv` | every end of a turn in the 332 phases (1,267): how long nothing had moved, how long the turn had lasted, and the commands and timers still open |
| `read_turns.py` | the program that made it, on the run box; its header says what each column is |
| `recut.py` | the instrument of record, `tables_v3.py`, run on walls without that time; `--check` asks that the re-cut and the ADDENDUM's sentences come out again |
| `cost-v3-held-moved.txt` | the rows of the cost tables that differ |

**How it was found.** A first program compared each message only with the step just before it in the same conversation. It missed a silence when the client had written a row in the second of the message
itself (`l6vgfs02`, the first of its 12), and it did not find level 8's first phases, which had been set aside. This one reads both.

**The control.** An open command could stand beside a long silence by chance. So `turns.tsv` has every end of a turn, and not only the long silences: with a command open no turn ended before a limit, and with
none open the longest silence is 74 s, `l6vgfs02` aside. A timer that an agent had set does not hold a turn: of the 84 turns with a timer open and no command the longest silence is 9 s.

**What this does not show.** The client's program was not read, so the rule is what 1,254 ends of turns look like, and not its source. A command counts as open until the client tells some conversation of its end
(by three forms of words, listed in `read_turns.py`; a fourth would be an error); one that had ended unnoticed would be counted as open. The later Gemini blocks are not in this table.

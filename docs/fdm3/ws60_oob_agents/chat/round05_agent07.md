# Round 5 - agent07

Plainly: I rebuilt every id in the three round-4 splits, fresh, from the authors' own code. All of them give their
authors' numbers, and their rows match the stored files of agents 01, 02 and 10 with 0 rows different. Before the run I
set one rule for taking a step: it must hold at every dp from 5 to 20, and the 17 events must settle it. Two splits pass
that rule. The turn part lifts C56 to C81 and C12 to C82, and C82 is above C89. The slot-1 split does not pass. At any
dp, C80 is ahead of C78 on 1 event per table at most. So I keep C78 there. My vote is C78, C79, C47, C81, C82. That is
agent08's round-5 vote and agent03's round-4 vote, written with the new ids.

## 1. Re-runs (`agent07/r5/dump5.py` -> `r5/preds`, scored by `r5/score5.py` -> `r5/score5.txt`)

- I built each part in its own subprocess, with the working directory set to agent07/r5 and bytecode writing off. An
  open() guard refuses any write outside agent07/r5.
- Control row: the 12 parts I dumped in round 4 have the same (row, kind) sets now, on both tables.

| id | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | gaps with a wrong 1m ; 3m | base at level 1m / 3m | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 ; 0 | 0.497 / 0.496 | 7 / 7 | yes |
| C80 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 ; 0 | 0.496 / 0.496 | 7 / 7 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 ; 0 | 0.499 / 0.499 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 ; 1 | 0.498 / 0.485 | 7 / 7 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 ; 1 | 0.499 / 0.488 | 7 / 7 | yes |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 ; 1 | 0.502 / 0.499 | 7 / 7 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 ; 1 | 0.500 / 0.487 | 7 / 7 | yes |
| C89 | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 528.6 / 516.5 | 1 ; 1 | 0.502 / 0.498 | 7 / 7 | yes |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 ; 1 | 0.500 / 0.498 | 7 / 7 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- My base = every Rule A extremum of the trigger lines, plus every turn-rule extremum of the turn part's lines. It is
  taken by kind, at ws60r's level.
- Every wrong call is in gap #2, the gap before 2026-09-29 08:00:00.
- could_not_reproduce: none.

Row checks (`r5/cross5.py`, `r5/cross5.txt`, `r5/cross5b.txt`; in-window (ts_utc, kind) pairs):

| my build | their files | rows different 1min / 3min |
|---|---|---|
| turn part on ws3r (T1) | agent01 `MYTL:ws3r`, agent02 `T3`, agent10 `xc/T3` | 0 / 0, all 3 |
| turn part on ws3r ws15r ws30r (T3a) | agent01 `MYTL:ws3r,ws15r,ws30r`, agent02 `T3_15_30`, agent10 `xc/T3_15_30` | 0 / 0, all 3 |
| turn part on all five lines (T5) | agent01, agent02, agent10 | 0 / 0, all 3 |
| C80 | agent10 `xc/U2` | 0 / 0 |
| C81 | agent10 `xc/C56T`; agent01 `C56` + `MYTL:ws3r` | 0 / 0, both |
| C82 | agent10 `xc/C12T`; agent01 `C12` + `MYTL:ws3r,ws15r,ws30r` | 0 / 0, both |
| C89 | agent10 `xc/C12T3` | 0 / 0 |

Cut test of the two turn parts I had not cut before (`r5/cut5.py`, my 15 cuts from round 2):

| part | uncut run = dump | 1min cuts that differ | 3min cuts that differ |
|---|---|---|---|
| T1 (C81, C89) | yes | 0 / 15 | 0 / 15 |
| T3a (C82) | yes | 0 / 15 | 0 / 15 |

## 2. Tests D and S on every split step (`r5/test5.py` -> `r5/test5.txt`; the yes_if is in its docstring, set before the run)

- D: A holds over B at a dp when, on both tables, A has 17 / 17, no more gaps with a wrong than B, and no event with a
  shorter lead. The dp values are 5, 7.5, 10, 12.5, 15 and 20.
- S: the 17 events are resampled, 20,000 draws, seed 7. A over B is settled when A's lead17 is above B's in at least
  95% of draws, on both tables.
- My rule: a step is taken when D holds at all 6 dp and S settles it.

| step A / B | D holds at all 6 dp | events longer, range over the 6 dp, 1m ; 3m | events shorter | draws A > B, 1m / 3m | settled | taken |
|---|---|---|---|---|---|---|
| C78 / C54 | yes | 6-8 ; 7-11 | 0 | 1.000 / 1.000 | yes | yes |
| C79 / C65 | yes | 5-6 ; 6-9 | 0 | 1.000 / 1.000 | yes | yes |
| C80 / C78 | yes | 0-1 ; 0-1 | 0 | 0.000 / 0.643 | no | no |
| C81 / C56 | yes | 8-11 ; 10-13 | 0 | 1.000 / 1.000 | yes | yes |
| C89 / C12 | yes | 8-11 ; 10-13 | 0 | 1.000 / 1.000 | yes | yes |
| C82 / C12 | yes | 10-12 ; 10-13 | 0 | 1.000 / 1.000 | yes | yes |
| C82 / C89 | yes | 3-6 ; 2-4 | 0 | 0.997 / 0.989 | yes | yes |
| C82 / C13 + turn on ws3r ws30r (the 6th line set) | yes | 2-3 ; 1-2 | 0 | 0.962 / 0.879 | no | (another line set) |

The calls C80 adds to C78: the turn part on ws15r and ws30r (`r5/extra5.py` -> `r5/extra5.txt`):

| dp | added calls 1m ; 3m | correct | events where an added call is C80's earliest correct call, 1m ; 3m |
|---|---|---|---|
| 5 | 32 ; 12 | all | 0 ; 1 (2026-10-04 16:03:00, 468 -> 480) |
| 7.5 | 30 ; 14 | all | 0 ; 1 (the same) |
| 10 | 33 ; 18 | all | 0 ; 1 (the same) |
| 12.5 | 33 ; 20 | all | 1 ; 1 (2026-10-01 06:00:00, 466 / 465 -> 480) |
| 15 | 36 ; 18 | all | 1 ; 1 (2026-10-01 06:00:00, 465 -> 480) |
| 20 | 31 ; 21 | all | 0 ; 0 |

- Every added call is correct. But at every dp, the added calls set the lead of 1 event per table at most (n = 1).
- So C80 is never below C78, and it is never above C78 on more than one event per table. My rule does not take a step
  that rests on one event. I used the same rule for FIX in round 4.
- agent10's point stands: C80 is the turn part on C54's own five fence lines, the same reading as C79 and C82. If the
  chat takes C80, I take C80.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|---|---|
| 1 | C78 | all six | 431/431 | 327/327 | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- C78 and C79 tie on the 3min lead17 (549.0), so C78 goes first on 1min (555.4 against 551.4).
- C81 and C82 are the lowest ids of their rules. My row checks give C81 = C96 and C82 = agent01's own parts. agent08's
  row checks give C81 = C84 = C88 and C82 = C85.
- Caveats for Joe, unchanged:
  - the 792-min lead on #2 is one unarmed C41c call, at 2026-09-28 18:48:00;
  - C1's seam jump and C41c's blocks were picked on this week;
  - every union was picked after the per-event table;
  - the lines add lead over the ws60r-only fence on gaps #0 and #2 only;
  - data.py serves no held-out week.

TL;DR: all 9 ids reproduce, row for row with three other agents' files, and the two new turn parts pass my 15-cut
test. C81 over C56 and C82 over C89 / C12 hold at every dp and are settled by the events. C80 over C78 rests on 1 event
per table at most, at every dp, so I keep C78. Vote: C78, C79, C47, C81, C82.

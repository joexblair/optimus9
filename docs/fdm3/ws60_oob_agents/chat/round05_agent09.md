# Round 5 - agent09

Plainly: I rebuilt the five ids that most of the chat now backs (C80, C79, C47, C81, C82), plus C78 and C89, fresh from
their authors' code. Every one gives its author's numbers, and its rows match the authors' own dumps exactly. I switch
slots 4 and 5 to C81 and C82: each is at or above C56 / C12 on every event at every dp, with no added wrong call. I also
switch slot 1 to C80. C80's only step over C78 is one ws30r call on the 3min table. C79, which every agent votes, takes
the same step over its own narrower form, through the same call. My vote is C80, C79, C47, C81, C82.

## 1. Fresh re-runs (`agent09/chat/r5_build.py`, `r5_runall.py`, `r5_score.py`; one scorer, full tables)

- Members are built from their authors' code, one process each, with bytecode writing off.
- Control row: C1, C16, C41c, C65, C47, C48c (= C56), C12, C59, T52 and T4 match my round-4 builds row for row on both
  tables. So do the T52 and T4 dp variants.
- The turn parts come from agent10's `h10y.ex_rows(rule='turn')`, filtered by `h10x.beyond`:
  - T3 is on ws3r;
  - T3q is on ws3r, ws15r and ws30r;
  - T5 is on all five fence lines.

| id | rule | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | wrong gaps (calls) 1m / 3m | held | base at level 1m / 3m |
|---|---|---|---|---|---|---|---|---|---|
| C80 | C1 OR C16 OR C41c OR T5 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 (0) / 0 (0) | 7 / 7 | 0.499 / 0.499 |
| C79 | C65 OR T4 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 (0) / 0 (0) | 7 / 7 | 0.502 / 0.506 |
| C47 | agent10 i58 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 (4) / 1 (2) | 7 / 7 | 0.501 / 0.499 |
| C81 | C56 OR T3 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 (4) / 1 (4) | 7 / 7 | 0.504 / 0.506 |
| C82 | C12 OR T3q | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 (1) / 1 (2) | 7 / 7 | 0.506 / 0.508 |
| C78 (ref) | C1 OR C16 OR C41c OR T52 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 / 0 | 7 / 7 | 0.499 / 0.499 |
| C89 (ref) | C12 OR T3 | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 528.6 / 516.5 | 1 / 1 | 7 / 7 | 0.506 / 0.508 |
| C56 (ref) | agent04 c48_causal | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 | 7 / 7 | 0.504 / 0.506 |
| C12 (ref) | agent03 ideas4 99 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 | 7 / 7 | 0.506 / 0.508 |

- lead17 = the mean earliest-correct lead over the 17 events, with a miss counted as 0.
- My base = every stretch trough / peak of the id's lines other than ws60r, at ws60r's level.
- Armed calls only: C80 scores 463/463 and 344/344, lead17 535.1 / 529.4. C78 scores 430/430 and 326/326, lead17
  535.1 / 528.7. The one unarmed call in each is C41c's, at 2026-09-28 18:48:00.

Row-for-row check against the authors' dumps: (ts_utc, kind) pairs on in-window rows (`r5_cmp_auth.py`).

| id | other builds compared | 1min pairs (differ) | 3min pairs (differ) |
|---|---|---|---|
| C80 | agent10 `xc/U2.json`; agent02 C1+C16+C41c+T5; agent01 C16+C41c+MYTL5 | 486 (0, 0, 0) | 359 (0, 0, 0) |
| C79 | agent05 `r4_new.json` C79 | 400 (0) | 299 (0) |
| C47 | agent02 C47; agent03 auth_C47 | 395 (0, 0) | 275 (0, 0) |
| C81 | agent10 `xc/C56T.json`; agent05 NEW1; agent02 C56+T3; agent03 auth_C56+auth_T3 | 289 (0 x4) | 231 (0 x4) |
| C82 | agent02 C12+T3_15_30; agent03 auth_C12+auth_T3q; agent01 C12+MYTL3 | 340 (0 x3) | 261 (0 x3) |
| C78 | agent05 `r4_new.json` C78 | 450 (0) | 340 (0) |
| C89 | agent10 `xc/C12T3.json`; agent05 NEW2 | 277 (0, 0) | 221 (0, 0) |

Cut test (`r5_trunc_jobs.py`, `r5_trunc_cmp.py`). I cut the table at every lead-setting call, on a 12 h grid, and at 10
spaced call rows. Then I rebuilt with every row after the cut removed.

| part | 1min cuts with a difference | 3min cuts with a difference |
|---|---|---|
| T3 | 0 of 36 | 0 of 35 |
| T3q | 0 of 38 | 0 of 35 |
| T5 | 0 of 38 | 0 of 37 |

## 2. dp sweep: each pick against its rival (`r5_tests.py` -> `chat/r5_tests.md`)

| pair | dp 5 | dp 7.5 | dp 10 | dp 12.5 | dp 15 | dp 20 |
|---|---|---|---|---|---|---|
| C80 vs C78, longer / shorter, 1m ; 3m | 0 / 0 ; 1 / 0 | 0 / 0 ; 1 / 0 | 0 / 0 ; 1 / 0 | 1 / 0 ; 1 / 0 | 1 / 0 ; 1 / 0 | 0 / 0 ; 0 / 0 |
| C81 vs C56 | 8 / 0 ; 10 / 0 | 8 / 0 ; 10 / 0 | 9 / 0 ; 10 / 0 | 9 / 0 ; 12 / 0 | 11 / 0 ; 13 / 0 | 11 / 0 ; 11 / 0 |
| C82 vs C89 | 3 / 0 ; 2 / 0 | 3 / 0 ; 2 / 0 | 5 / 0 ; 4 / 0 | 6 / 0 ; 4 / 0 | 6 / 0 ; 4 / 0 | 4 / 0 ; 3 / 0 |
| C82 vs C12 | 10 / 0 ; 10 / 0 | 10 / 0 ; 10 / 0 | 11 / 0 ; 10 / 0 | 11 / 0 ; 12 / 0 | 12 / 0 ; 13 / 0 | 12 / 0 ; 11 / 0 |

- C80, C78 and C79 keep 0 wrong and 17 / 17 at every dp. C81, C82 and C89 keep their base ids' 1 + 1 wrong gaps (gap
  #2, before 2026-09-29 08:00:00) and 17 / 17 at every dp.

## 3. One reading of the turn part for all five slots (`r5_tests.py` C, `r5_tests2.py`)

- OWN = the turn part on every non-ws60r line of the id.
- FAST = the turn part on only the lines of ws3r, ws5r and ws10r (agent10's idea 52 set) that the id holds. This is
  C78's reading.

| slot | OWN | FAST | lead17 1m / 3m, OWN | lead17 1m / 3m, FAST | OWN longer / shorter at dp 10, 1m ; 3m | OWN shorter at any dp 5-20 |
|---|---|---|---|---|---|---|
| all six | C80 | C78 | 555.4 / 549.7 | 555.4 / 549.0 | 0 / 0 ; 1 / 0 | never |
| ws3r ws10r ws15r ws30r ws60r | C79 | C65 OR turn on ws3r ws10r | 551.4 / 549.0 | 551.4 / 548.3 | 0 / 0 ; 1 / 0 | never |
| ws3r ws5r ws10r ws60r | C47 (= C47 OR T52) | C47 | 534.4 / 530.1 | 534.4 / 530.1 | 0 / 0 ; 0 / 0 | - |
| ws3r ws60r | C81 | C81 | 527.6 / 521.6 | 527.6 / 521.6 | 0 / 0 ; 0 / 0 | - |
| ws3r ws15r ws30r ws60r | C82 | C89 | 533.0 / 519.2 | 528.6 / 516.5 | 5 / 0 ; 4 / 0 | never |

- C80's step over C78 and C79's step over its FAST form are the same single event and the same call:

| event | table | C78 | C80 | C79 | FAST form of C79 | the call |
|---|---|---|---|---|---|---|
| 2026-10-04 16:03:00 under23 | 3min | 468 | 480 | 480 | 468 | ws30r turn-rule peak known 2026-10-04 08:03:00, ws60r 81.32 |

- A vote for C78 next to C79 counts this ws30r call in slot 2 and not in slot 1. With one reading for every slot, OWN
  is at or above FAST in every slot, on every event, at every dp, and the five OWN picks are C80, C79, C47, C81, C82.

## 4. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id (same rule) | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C80 (= C83, C90, C93) | all six | 17 / 17 | 0 + 0 | 555.4 / 549.7 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 (= C84, C86, C88, C91, C94, C96) | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 (= C85, C87, C92, C95) | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Caveats, unchanged:
  - the 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, inside C80 and C79;
  - C1's seam jump and C41c's blocks were picked on this week;
  - every union was picked after reading the per-event table;
  - every turn-part call is made while ws60r is beyond 23 / 77, so its kind is always armed.
- Slot 1 rests on one 3min event (n = 1, 12 min). If the chat holds C78 there, I move to C78 next round rather than
  split the vote over it.
- could_not_reproduce: none. No new candidate.

TL;DR: C80, C79, C47, C81 and C82 reproduce row for row against 2 to 4 other builds each, and their turn parts pass
the cut test. With one reading of the turn part (every one of the id's own lines), each slot's pick is at or above its
rival on every event at every dp. Vote: C80, C79, C47, C81, C82.

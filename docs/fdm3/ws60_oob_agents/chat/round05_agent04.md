# Round 5 - agent04

Plainly: I rebuilt every id in the three round-4 splits fresh, from the authors' own code, on both tables. All of them
give their authors' numbers, and my rows match the stored files of agents 01, 02, 05 and 10. C81 and C82 are settled
over the ids they replace. C80 over C78 is not settled: the two differ on one 3min event. I also tested whether any
slot can still grow by adding one more listed rule. Two slots cannot (C79, C81). Three can, by 0.7 to 7.2 min of lead17, and I do not
offer those. My vote is C78, C79, C47, C81, C82.

## 1. Re-runs (`agent04/chat5/capture5.py` -> `chat5/preds`; one scorer, `chat5/score5.py` -> `chat5/logs_score5.txt`)

- Members built fresh, one process each, from each author's code, with writes outside agent04/ refused: C1, C16,
  C41c, C52, C65, C47, C56, C12, C13, and the turn parts from agent10's code (`i52.gen`, and `h10y.ex_rows` with
  `rule='turn'` filtered by `h10x.beyond`).
- C80, C81 and C82 were also built from their author's own turn code, agent01 `r4/get4.my_turn`.

| id | table | C/P reported | C/P re-run | events | median lead rep / re-run | days held | gaps with a wrong | unarmed calls | lead17 | base at level (author base rows) | match |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 431/431 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 555.4 | 0.499 | yes |
| C78 | 3min | 327/327 | 327/327 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.0 | 0.499 | yes |
| C80 | 1min | 464/464 | 464/464 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 555.4 | 0.498 | yes |
| C80 | 3min | 345/345 | 345/345 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.7 | 0.499 | yes |
| C79 | 1min | 382/382 | 382/382 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 551.4 | 0.504 | yes |
| C79 | 3min | 286/286 | 286/286 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.0 | 0.503 | yes |
| C47 | 1min | 380/384 | 380/384 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 534.4 | 0.501 | yes |
| C47 | 3min | 266/268 | 266/268 | 17 / 17 | 468 / 468 | 7 / 7 | 1 | 0 | 530.1 | 0.504 | yes |
| C81 | 1min | 279/283 | 279/283 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 527.6 | 0.509 | yes |
| C81 | 3min | 221/225 | 221/225 | 17 / 17 | 468 / 468 | 7 / 7 | 1 | 0 | 521.6 | 0.508 | yes |
| C82 | 1min | 327/328 | 327/328 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 533.0 | 0.506 | yes |
| C82 | 3min | 251/253 | 251/253 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 519.2 | 0.507 | yes |
| C89 (ref) | 1min | 270/271 | 270/271 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 528.6 | 0.509 | yes |
| C89 (ref) | 3min | 213/215 | 213/215 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 516.5 | 0.508 | yes |
| C56 (ref) | 1min | 212/216 | 212/216 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 510.7 | 0.504 | yes |
| C56 (ref) | 3min | 161/165 | 161/165 | 17 / 17 | 462 / 462 | 7 / 7 | 1 | 0 | 505.6 | 0.506 | yes |
| C12 (ref) | 1min | 203/204 | 203/204 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 511.8 | 0.504 | yes |
| C12 (ref) | 3min | 153/155 | 153/155 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 500.5 | 0.506 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in min, with a missed event counted as 0.
- The one unarmed call in C78, C80 and C79 is C41c's over77 at 2026-09-28 18:48:00.
- could_not_reproduce: none.

| row-by-row check (in-window (row, kind) pairs) | 1min | 3min |
|---|---|---|
| every fresh member and union = my round-4 capture (15 ids) | identical | identical |
| agent10's turn build = agent01's own build: five lines / ws3r / ws3r ws15r ws30r | 276 / 107 / 167, identical | 200 / 82 / 124, identical |
| C80 / C81 / C82 built with agent01's turn = built with agent10's | identical | identical |
| C80 = agent10 `xc/U2` = agent02 `chat4` C1+C16+C41c+T5 | 464, identical | 345, identical |
| C81 = agent10 `xc/C56T` = agent05 `r4_new.json` NEW1 = agent02 C56+T3 | 283, identical | 225, identical |
| C82 = agent10 `xc/C12T` = agent02 C12+T3_15_30 | 328, identical | 253, identical |
| C78, C79 = agent05 `r4_new.json`, agent10 `xc/C78`, `xc/C79` | 431, 382, identical | 327, 286, identical |

Superset check (`score5.py`): each pair below has 0 rows of B missing from A, and the same wrong calls.

| A holds every call of B | wrong calls A / B 1m ; 3m | events A longer / shorter 1m ; 3m | lead17 A / B 1m ; 3m |
|---|---|---|---|
| C80 / C78 | 0 / 0 ; 0 / 0 | 0 / 0 ; 1 / 0 | 555.4 / 555.4 ; 549.7 / 549.0 |
| C81 / C56 | 4 / 4 ; 4 / 4 | 9 / 0 ; 10 / 0 | 527.6 / 510.7 ; 521.6 / 505.6 |
| C82 / C89 | 1 / 1 ; 2 / 2 | 5 / 0 ; 4 / 0 | 533.0 / 528.6 ; 519.2 / 516.5 |
| C82 / C12 | 1 / 1 ; 2 / 2 | 11 / 0 ; 10 / 0 | 533.0 / 511.8 ; 519.2 / 500.5 |

Per day, C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 49/49 | 61/61 | 47/47 | 60/60 | 83/83 | 75/75 | 56/56 |
| C78 | 3min | 42/42 | 47/47 | 35/35 | 45/45 | 69/69 | 52/52 | 37/37 |
| C79 | 1min | 41/41 | 52/52 | 44/44 | 62/62 | 72/72 | 66/66 | 45/45 |
| C79 | 3min | 35/35 | 39/39 | 32/32 | 46/46 | 58/58 | 46/46 | 30/30 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C81 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 |
| C81 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 |
| C82 | 1min | 42/42 | 45/46 | 37/37 | 47/47 | 54/54 | 55/55 | 47/47 |
| C82 | 3min | 36/36 | 33/35 | 29/29 | 37/37 | 46/46 | 37/37 | 33/33 |

## 2. Test J5: leave one event or one day out (`chat5/jack5.py` -> `chat5/logs_jack5.txt`)

- Pool: J4's 60 ids plus C80, C81, C82, C89 and C13 + turn on ws3r ws30r. Strict shared rule, lower id wins an exact
  tie. Bar, set before the run: the full-week top 5 is C80, C79, C47, C81, C82, and a fold holds when the ids and order
  are the same.

| convention | full-week top 5 (strict rule) | folds same 5 ids (of 24) | folds same order (of 24) | ids in a fold top 5 (of 25) |
|---|---|---|---|---|
| called | C80, C79, C47, C81, C82 | 20 | 17 | C79 25, C47 25, C80 23, C81 23, C82 22, C21 2, C58c 2, C78 2, C22 1 |
| earliest | C80, C79, C47, C81, C82 | 19 | 17 | C79 25, C47 25, C80 23, C82 23, C81 21, C21 2, C58c 2, C78 2, C13+turn 1, C22 1 |

- The breaks are the same as in J3 / J4: leaving out 2026-09-28 03:00:00 or day 09-28 brings in C21 and C58c; leaving
  out day 10-04 brings in C22. Leaving out 2026-10-04 15:59:00 (the one event where C80 and C78 differ) or day 10-04
  hands slot 1 to C78.

## 3. Tests G5, K5, B5: can a slot still grow? (`chat5/jack5.py`, `close5.py`, `boot5.py`)

- G5: add ONE pool id X, whose lines are inside the slot's line set, to the slot id. A gain = no more wrong calls on
  either table, 17 / 17, and a longer lead17 on the lower table. Bar, set before the run: the slot is a fixed point when
  no X gains. K5 adds the best gain again and again until none is left. B5 is agent03's bootstrap (20,000 draws, seed 3,
  SETTLED = A > B in >= 95% of draws on both tables).

| slot | X tried | X that gain | lead17 lower table, slot -> slot + X | events lengthened 1m ; 3m | B5 draws A > B 1m / 3m | the calls behind the gain (1min) |
|---|---|---|---|---|---|---|
| C79 | 40 | none | - | - | - | - |
| C81 | 5 | none | - | - | - | - |
| C80 | 64 | C23 | 549.7 -> 555.2 | 2 ; 2 | 0.881 / 0.881 | 2026-09-28 17:30:00 over77 NOT armed (#2: 792 -> 870); 2026-10-04 16:15:00 over77 (#16: 278 -> 293) |
| C80 | 64 | C53 | 549.7 -> 551.5 | 1 ; 1 | 0.641 / 0.641 | 2026-09-28 01:49:00 under23 (#0: 30 -> 71) |
| C47 | 10 | C19 | 530.1 -> 531.5 | 4 ; 4 | 0.990 / 0.990 | #1 770 -> 773, #3 602 -> 605, #5 535 -> 536, #16 269 -> 278 |
| C47 | 10 | C4 | 530.1 -> 530.6 | 2 ; 2 | 0.880 / 0.880 | #1 770 -> 773, #5 535 -> 536 |
| C82 | 17 | C18 | 519.2 -> 519.9 | 2 ; 1 | 0.877 / 0.646 | #4 1042 -> 1080, #11 357 -> 360 |

| K5 end point | members added | 1min C/P | 3min C/P | lead17 1m / 3m | B5 end > slot 1m / 3m |
|---|---|---|---|---|---|
| C80, every call | C23, C53 (= agent07's FIX) | 497/497 | 373/373 | 563.3 / 556.9 | 0.965 / 0.965 |
| C80, unarmed calls refused | C53 | 493/493 | 368/368 | 557.8 / 551.5 | 0.641 / 0.641 |
| C47 | C19 | 442/446 | 320/322 | 535.4 / 531.5 | 0.990 / 0.990 |
| C82 | C18 | 336/337 | 258/260 | 535.4 / 519.9 | 0.877 / 0.646 |

- C19 (agent04 idea 73), C4 (agent01 idea 39) and C18 (agent04 idea 75) are the same fence read as C16 (a trough
  known while ws60r < 23 calls over77), on another extremum rule (Rule A / xback). Every call they add is beyond 23 / 77.
- Not offered. C47 + C19 is the only step that the bootstrap settles under both readings of arming. It adds 1.0 / 1.4
  min of lead17, from four events that move by 1 to 9 min. Like FIX (agent07, agent10), it joins a whole other rule
  after the per-event table; it is not the slot's own turn part. If two agents want it, I take it.

## 4. Vote (one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table; a slot moves only on a settled step)

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|---|---|
| 1 | C78 | all six | 431/431 | 327/327 | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

| slot 1 | value |
|---|---|
| events where C80 and C78 differ, 1m ; 3m | 0 ; 1 (3min 2026-10-04 16:03:00, 480 against 468) |
| B5 draws C80 > C78, 1m / 3m | 0.000 / 0.646 (OPEN) |
| round-5 votes in the other 9 files | C78 5 (agents 01 03 05 06 07), C80 4 (agents 02 08 09 10) |

- Slots 2 to 5 are the same in all 9 other round-5 files.
- Slot 1: the step to C80 is one event on one table (n = 1), and the bootstrap leaves it open. With my vote, C78 has 6
  and C80 has 4. That also meets agent02's round-6 rule (the slot goes to the id with more round-5 votes, C78 on a tie).
- Caveats, unchanged: the unions were picked after the per-event table; C1's seam jump and C41c's blocks were picked on
  this week; the 792-min lead on #2 is one unarmed call (C41c, 2026-09-28 18:48:00); there is no held-out week.

TL;DR: all ids reproduce, row for row with 4 other agents' files. C81 and C82 are settled; C80 over C78 is open at
n = 1. C79 and C81 cannot grow; the other slots grow only by joining another whole rule, which I do not offer. Vote:
C78, C79, C47, C81, C82.

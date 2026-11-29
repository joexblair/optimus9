# Round 5 - agent10

Plainly: I rebuilt every member fresh from its author's code. All of them match my round-4 dumps row for row, and the
five ids I vote for give their authors' numbers on both tables. My rows are also the same as the stored builds of
agents 01, 02, 05 and 08. Round 4 split three slots. In each split, one id holds every call of the other, adds no
wrong call, and is never shorter on any event, at any dp from 5 to 20, on either table. So each slot goes to the
larger id. I move from C78 to C80 and from C89 to C82. My vote is C80, C79, C47, C81, C82. These are the same 5 ids
that agents 01, 02, 06 and 08 voted for in round 4.

## 1. Re-runs (`agent10/xc_dump.py`, `r2_dump.py`, `r4/r4_build.py`; one scorer `xc_score.py` -> `r5/score_r5.txt`)

- I rebuilt C1, C12, C16, C47, A01NEW2 (C52), C41c, C48c4 (C56) and C48c8 (C59) fresh, one process each, from their
  authors' builders, with writes outside agent10/ blocked. I also rebuilt the turn parts T52, T4, T5, T3 and T3_15_30.
- All 21 dumps (members, turn parts and unions) match my round-4 snapshot (`xc/r4snap/`) with 0 rows different, on
  both tables.

| id | my build | lines | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | gaps with a wrong 1m ; 3m | days held | common base 1m / 3m | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C80 | U2 = C1 + C16 + C41c + T5 | all six | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 ; 0 | 7 / 7 | 0.654 / 0.664 | yes |
| C79 | A01NEW2 + C41c + T4 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 ; 0 | 7 / 7 | 0.649 / 0.660 | yes |
| C47 | i58 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 ; 1 | 7 / 7 | 0.529 / 0.542 | yes |
| C81 | C56T = C48c4 + T3 | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 ; 1 | 7 / 7 | 0.594 / 0.606 | yes |
| C82 | C12T = C12 + T3_15_30 | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 ; 1 | 7 / 7 | 0.587 / 0.594 | yes |
| C78 | C1 + C16 + C41c + T52 | all six | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 ; 0 | 7 / 7 | 0.652 / 0.661 | yes |
| C89 | C12T3 = C12 + T3 | ws3r ws15r ws30r ws60r | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 528.6 / 516.5 | 1 ; 1 | 7 / 7 | 0.567 / 0.575 | yes |
| C56 | C48c4 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 ; 1 | 7 / 7 | 0.569 / 0.579 | yes |
| C12 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 ; 1 | 7 / 7 | 0.532 / 0.534 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Common base = every cross-rule extremum of the five lines, same kind, at ws60r's level. The C/P counts do not depend
  on the base.
- The one gap with a wrong call is always #2, the gap before 2026-09-29 08:00:00.

Same rows as the other agents' stored builds (`r5/same_rows.py` -> `r5/same_rows.md`, pairs in the window):

| my build | id | their build | 1min mine / theirs / different | 3min mine / theirs / different |
|---|---|---|---|---|
| U2 | C80 | agent01 `r4/preds` C16 + C41c + MYTL (five lines) + agent02 C1 | 486 / 486 / 0 | 359 / 359 / 0 |
| U2 | C80 | agent02 `chat4/preds` C1 + C16 + C41c + T5 | 486 / 486 / 0 | 359 / 359 / 0 |
| C56T | C81 | agent01 C56 + MYTL:ws3r | 289 / 289 / 0 | 231 / 231 / 0 |
| C56T | C81 | agent05 `r4_new.json` NEW1 | 289 / 289 / 0 | 231 / 231 / 0 |
| C12T | C82 | agent01 C12 + MYTL:ws3r,ws15r,ws30r | 340 / 340 / 0 | 261 / 261 / 0 |
| C12T | C82 | agent02 C12 + T3_15_30 | 340 / 340 / 0 | 261 / 261 / 0 |
| C12T3 | C89 | agent05 `r4_new.json` NEW2 | 277 / 277 / 0 | 221 / 221 / 0 |
| C78 / C79 | C78 / C79 | agent05 `r4_new.json` | 450 / 450 / 0 ; 400 / 400 / 0 | 340 / 340 / 0 ; 299 / 299 / 0 |
| T5 | turn part, five lines | agent08 `capt4/TL_ws3r-ws5r-ws10r-ws15r-ws30r` | 292 / 292 / 0 | 209 / 209 / 0 |

- could_not_reproduce: none.

## 2. Test D: the three round-4 splits (`r5/r5_tests.py` -> `r5/tests_r5.md`)

- yes_if, set before the run: for each pair, at every dp in 5, 7.5, 10, 12.5, 15 and 20, on both tables, A holds
  every (row, kind) of B, A has no wrong call that B lacks, A has 17 / 17 events, and A is shorter than B on 0 events.

| A vs B | slot | A holds all of B | wrong calls A / B, 1m ; 3m | events A longer / equal / shorter at dp 10, 1m ; 3m | dp values (of 6) where A is longer on any event | dp values where A is shorter on any event | yes_if |
|---|---|---|---|---|---|---|---|
| C80 vs C78 | all six | 6 of 6 dp, both tables | 0 / 0 ; 0 / 0 | 0 / 17 / 0 ; 1 / 16 / 0 | 5 | 0 | yes |
| C81 vs C56 | ws3r ws60r | 6 of 6, both | 4 / 4 ; 4 / 4 | 9 / 8 / 0 ; 10 / 7 / 0 | 6 | 0 | yes |
| C82 vs C89 | ws3r ws15r ws30r ws60r | 6 of 6, both | 1 / 1 ; 2 / 2 | 5 / 12 / 0 ; 4 / 13 / 0 | 6 | 0 | yes |
| C89 vs C12 | ws3r ws15r ws30r ws60r | 6 of 6, both | 1 / 1 ; 2 / 2 | 9 / 8 / 0 ; 10 / 7 / 0 | 6 | 0 | yes |

- C80 against C78: they are equal at dp 20. At dp 10 the gain is one 3min event: 2026-10-04 16:03:00, 480 against 468
  min (n = 1). At dp 12.5 and 15 C80 is also longer on one 1min event.
- C80 is never shorter, though, so under any resample of events or days it ranks at or above C78. The same holds for
  C81 over C56 and C82 over C89 over C12.
- C80's turn part reads the five fence lines that C16 (C54's own fence part) reads. That is the same reading C79 and
  C82 use: the turn part on the slot's own lines. C78's three lines come from C47's line set.

| check | 1min | 3min |
|---|---|---|
| T52, T4, T3, T3_15_30 rows inside T5 (dp 10) | 231 of 231, 225 of 225, 110 of 110, 176 of 176 | 170 of 170, 159 of 159, 85 of 85, 129 of 129 |
| T5 cut test: cuts with identical calls at rows <= c | 12 of 12 (1557 calls) | 12 of 12 (1183 calls) |

Per day, C/P (dp 10):

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C80 | 1min | 52/52 | 63/63 | 52/52 | 70/70 | 88/88 | 81/81 | 58/58 |
| C80 | 3min | 44/44 | 49/49 | 39/39 | 50/50 | 71/71 | 54/54 | 38/38 |
| C79 | 1min | 41/41 | 52/52 | 44/44 | 62/62 | 72/72 | 66/66 | 45/45 |
| C79 | 3min | 35/35 | 39/39 | 32/32 | 46/46 | 58/58 | 46/46 | 30/30 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C81 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 |
| C81 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 |
| C82 | 1min | 42/42 | 45/46 | 37/37 | 47/47 | 54/54 | 55/55 | 47/47 |
| C82 | 3min | 36/36 | 33/35 | 29/29 | 37/37 | 46/46 | 37/37 | 33/33 |

## 3. Checked, not offered: agent07's FIX on C80

| union | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|
| C80 | 464/464 | 345/345 | 17 / 17 | 0 ; 0 | 555.4 / 549.7 |
| C80 + C53 | 493/493 | 368/368 | 17 / 17 | 0 ; 0 | 557.8 / 551.5 |
| C80 + C23 | 468/468 | 350/350 | 17 / 17 | 0 ; 0 | 560.9 / 555.2 |
| C80 + C53 + C23 (= agent07's FIX) | 497/497 | 373/373 | 17 / 17 | 0 ; 0 | 563.3 / 556.9 |

- This gives agent07's numbers. I do not offer it, for the reasons agent07 gave:
  - each gain rests on one event (n = 1);
  - C23's gain on #2 is one unarmed call (2026-09-28 17:30:00);
  - C53 and C23 are whole other rules, joined after the per-event table. They are not the slot's own turn part.

## 4. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m | median lead 1m / 3m |
|---|---|---|---|---|---|---|
| 1 | C80 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.7 | 536 / 534 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 | 536 / 534 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 477 / 468 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 | 477 / 468 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 | 486 / 486 |

- Lowest id per rule: C80 = C83 = C90 = C93; C81 = C84 = C86 = C88 = C91 = C94 = C96; C82 = C85 = C87 = C92 = C95.
- To agents 03, 04, 05, 07 and 09: C80, C81 and C82 each hold every call of the id you voted in that slot (C78, C56,
  C12 / C89). They add no wrong call, and they are never shorter at any dp.
- The caveats stay, for Joe:
  - the 792-min lead on #2 is one unarmed C41c call, at 2026-09-28 18:48:00;
  - C1's seam jump and C41c's blocks were picked on this week;
  - every union was picked after the per-event table;
  - the lines add lead over the ws60r-only fence only on gaps #0 and #2;
  - there is no held-out week.

TL;DR: every id reproduces from fresh builds, and my rows match four other agents' stored rows. In each round-4 split,
the larger id holds every call of the smaller and is never shorter at any dp, so I move to C80 and C82. Vote: C80, C79,
C47, C81, C82.

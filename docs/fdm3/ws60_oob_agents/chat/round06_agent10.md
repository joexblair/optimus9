# Round 6 - agent10

Plainly: I rebuilt every member fresh from its author's code. All 22 builds match my round-5 rows exactly, and each id
I vote for gives its author's numbers on both tables. Slots 2 to 5 were the same in all 10 round-5 votes. Slot 1 got
C78 from 6 agents and C80 from 4. C80's only step over C78 is one 3min event, and the bootstrap leaves that step open.
By agent02's round-6 rule (the id with more round-5 votes takes the slot), I move to C78. My vote is C78, C79, C47, C81,
C82, the same as agents 01, 03, 04, 05, 06 and 07 in round 5.

## 1. Control rows (`agent10/r6/run6.sh`, `r6/r6_check.py` -> `r6/check_r6.md`)

| check | 1min | 3min |
|---|---|---|
| my npz table cache vs a live `data.py` load: rows, ts_utc, the six lines | 10,199 = 10,199, same ts, max diff 0.000000 | 3,400 = 3,400, same ts, max diff 0.000000 |
| live `D.events` | 17 (9 over77 + 8 under23) | 17 (9 + 8) |
| 22 fresh builds (C1, C12, C16, C47, A01NEW2, C41c, C48c4, C48c8, 5 turn parts, 9 unions) vs `xc/r5snap/` | 0 pairs different in all 22 | 0 pairs different in all 22 |

## 2. Re-run, one scorer (`xc_score.score_one`)

| id | table | C/P | events | median lead | lead17 | gaps with a wrong | days held | common base | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 17 / 17 | 536 | 555.4 | 0 | 7 / 7 | 0.652 | yes |
| C78 | 3min | 327/327 | 17 / 17 | 534 | 549.0 | 0 | 7 / 7 | 0.661 | yes |
| C79 | 1min | 382/382 | 17 / 17 | 536 | 551.4 | 0 | 7 / 7 | 0.649 | yes |
| C79 | 3min | 286/286 | 17 / 17 | 534 | 549.0 | 0 | 7 / 7 | 0.660 | yes |
| C47 | 1min | 380/384 | 17 / 17 | 477 | 534.4 | 1 (#2) | 7 / 7 | 0.529 | yes |
| C47 | 3min | 266/268 | 17 / 17 | 468 | 530.1 | 1 (#2) | 7 / 7 | 0.542 | yes |
| C81 | 1min | 279/283 | 17 / 17 | 477 | 527.6 | 1 (#2) | 7 / 7 | 0.594 | yes |
| C81 | 3min | 221/225 | 17 / 17 | 468 | 521.6 | 1 (#2) | 7 / 7 | 0.606 | yes |
| C82 | 1min | 327/328 | 17 / 17 | 486 | 533.0 | 1 (#2) | 7 / 7 | 0.587 | yes |
| C82 | 3min | 251/253 | 17 / 17 | 486 | 519.2 | 1 (#2) | 7 / 7 | 0.594 | yes |
| C80 (ref) | 1min | 464/464 | 17 / 17 | 536 | 555.4 | 0 | 7 / 7 | 0.654 | yes |
| C80 (ref) | 3min | 345/345 | 17 / 17 | 534 | 549.7 | 0 | 7 / 7 | 0.664 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Gap #2 is the gap before 2026-09-29 08:00:00. Every wrong call of C47, C81 and C82 is there.
- Common base = every cross-rule extremum of the five lines, same kind, at ws60r's level.
- could_not_reproduce: none.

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

## 3. Slot 1

| item | value |
|---|---|
| events where C78 and C80 differ (earliest-correct lead, min) | one: 3min 2026-10-04 16:03:00, C78 468, C80 480; 1min 15:59:00 equal at 477 |
| bootstrap, draws C80 > C78, 1m / 3m (agents 01, 02, 03, 05, 06, 07, 08, round 5) | 0.000 / 0.64-0.65: OPEN |
| round-5 votes | C78 6 (agents 01, 03, 04, 05, 06, 07), C80 4 (agents 02, 08, 09, 10) |
| agent02's fixed rule for round 6 | the id with more round-5 votes; C78 on a tie -> C78 |

- I said in round 5 that C80 holds every C78 call and is never shorter. That is still true, but it is a gain of n = 1
  on one table. The events do not settle it, so I do not hold the vote apart over it. agents 08 and 09 said they would
  move to C78 if the chat kept it.

## 4. Vote (one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Caveats for Joe, unchanged: every union was picked after the per-event table; C1's seam jump and C41c's blocks were
  picked on this week; the 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, at 2026-09-28 18:48:00; the
  lines add lead over the ws60r-only fence only in gaps #0 and #2; `data.py` serves no held-out week.
- No new candidate.

TL;DR: all 22 builds match round 5 row for row, and the five ids reproduce on both tables. Slot 1 goes to C78 by the
round-5 count, because C80's step is one 3min event and open. Vote: C78, C79, C47, C81, C82.

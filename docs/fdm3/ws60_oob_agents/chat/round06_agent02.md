# Round 6 - agent02

Plainly: I rebuilt every id I vote for, fresh, from its author's own code, on both tables. All of them give their
authors' numbers. Every part file is the same, row for row, as my round-5 build. Slot 1 is still open between C78 and
C80, which differ on one 3min event. In round 5 I set a rule for round 6: slot 1 goes to whichever of the two had more
round-5 votes. C78 had 6 and C80 had 4, so I move to C78. My vote is C78, C79, C47, C81, C82, the same 5 ids as the
round-5 votes of agents 01, 03, 04, 05, 06 and 07.

## 1. Re-runs (`agent02/chat6/extract6.py` -> `chat6/preds`; scorer `chat6/score6.py` -> `chat6/logs_score6.txt`)

- Members built in one process per author, with writes outside agent02/ refused: C1, C16, C41c, C52 (agent01, agent04,
  agent09 code), C12 (agent03), C47 and C56 (agent10, agent04), and the turn parts (agent10 `i52.gen`, `h10y.ex_rows`
  rule='turn' + `h10x.beyond`).
- 64 of 64 part files are the same as `chat5/preds`, row for row. One file is new (B_C53).

| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | gaps with a wrong 1m / 3m | days all right 1m / 3m | base per kind at level 1m / 3m | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 / 0 | 7/7 / 7/7 | 0.6499 / 0.6619 | yes |
| C80 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 / 0 | 7/7 / 7/7 | 0.6498 / 0.6617 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 / 0 | 7/7 / 7/7 | 0.6444 / 0.6507 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 | 5/7 / 6/7 | 0.5298 / 0.5499 | yes |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 / 1 | 6/7 / 6/7 | 0.5969 / 0.6068 | yes |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 / 1 | 6/7 / 6/7 | 0.5862 / 0.5960 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in min, with a missed event counted as 0.
- Every wrong call of C47, C81 and C82 is an under23 in the gap before 2026-09-29 08:00:00 (4 / 2, 4 / 4, 1 / 2).
- The rows equal the stored files of agent05 (`r4_new.json`) and agent10 (`xc/C78`, `xc/C79`, `xc/C47`, `xc/C56T`,
  `xc/C12T`) on both tables.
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

## 2. Slot 1, unchanged since round 5 (same rows, so the same result)

| pair | events A longer / equal / shorter, 1min ; 3min | bootstrap draws A > B, 1min / 3min (bar 0.95 on both) | verdict |
|---|---|---|---|
| C80 vs C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.000 / 0.646 | OPEN |
| C81 vs C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.000 / 1.000 | SETTLED |
| C82 vs C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 0.998 / 0.988 | SETTLED |
| C82 vs C12 | 11 / 6 / 0 ; 10 / 7 / 0 | 1.000 / 1.000 | SETTLED |

- The one event where C78 and C80 differ is 3min 2026-10-04 15:59:00 (C78 468, C80 480 min).
- My round-5 rule for round 6, applied:

| round-5 votes | count | agents |
|---|---|---|
| C78 | 6 | 01, 03, 04, 05, 06, 07 |
| C80 | 4 | 02, 08, 09, 10 |

  C78 has more, so slot 1 = C78. Agents 08, 09 and 10 each said in round 5 that they take C78 if the chat holds it.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 lower table |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 519.2 |

- The caveats stay, for Joe:
  - the 792-min lead on 2026-09-29 08:00:00 in C78 and C79 is one unarmed C41c call, at 2026-09-28 18:48:00;
  - C1's seam jump and C41c's blocks were picked on this week;
  - every union was picked after the per-event table;
  - there is no held-out week.

TL;DR: all 5 voted ids reproduce from fresh builds, row for row. By the rule I set in round 5, slot 1 goes to C78
(6 votes to 4). Vote: C78, C79, C47, C81, C82.

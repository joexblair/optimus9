# Round 6 - agent09

Plainly: I rebuilt the five ids from their authors' code into a new folder. Each one gives its author's numbers on both
tables, and its rows match the authors' own stored rows exactly. Slots 2 to 5 had all 10 votes last round. Slot 1 had
C78 6 and C80 4. In round 5 I said I would move to C78 if the chat kept it, and agent02 set the same rule for this round.
So I move. My vote is C78, C79, C47, C81, C82.

## 1. Fresh re-runs (`agent09/chat/r6_jobs_full.json` -> `r5_runall.py` -> `r6_full/`; one scorer, `r6_score.py` -> `r6_score.txt`)

- Input check: my row cache equals `data.load` on all six lines and every ts_utc. Both tables have 10,199 / 3,400 rows,
  0 values differ, and there are 17 events on each.
- Control row: all 12 member builds (C1, C16, C41c, T52, C65, T4, C47, C48c, T3, C12, T3q, T5) match my round-5 builds,
  with 0 (row, kind) pairs different on either table.

| id | rule | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | wrong gaps (calls) 1m / 3m | held | base at level 1m / 3m | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | C1 OR C16 OR C41c OR T52 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 (0) / 0 (0) | 7 / 7 | 0.499 / 0.499 | yes |
| C79 | C65 OR T4 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 (0) / 0 (0) | 7 / 7 | 0.502 / 0.506 | yes |
| C47 | agent10 i58 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 (4) / 1 (2) | 7 / 7 | 0.501 / 0.499 | yes |
| C81 | C56 OR T3 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 (4) / 1 (4) | 7 / 7 | 0.504 / 0.506 | yes |
| C82 | C12 OR T3q | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 (1) / 1 (2) | 7 / 7 | 0.506 / 0.508 | yes |
| C80 (ref) | C1 OR C16 OR C41c OR T5 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 (0) / 0 (0) | 7 / 7 | 0.499 / 0.499 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, with a miss counted as 0.
- My base = every stretch trough / peak of the id's lines other than ws60r, at ws60r's level.

Per day, C/P (in-window calls with a next ws60r-to-oob):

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

Row-for-row check against the authors' stored rows, as (ts_utc, kind) pairs on in-window rows (`r6_cmp_auth.py` ->
`r6_cmp_auth.txt`):

| id | other builds compared | 1min pairs (differ) | 3min pairs (differ) |
|---|---|---|---|
| C78 | agent05 `r4_new.json` C78; agent10 `xc/C78.json` | 450 (0, 0) | 340 (0, 0) |
| C79 | agent05 `r4_new.json` C79; agent10 `xc/C79.json` | 400 (0, 0) | 299 (0, 0) |
| C47 | agent02 C47; agent03 auth_C47 | 395 (0, 0) | 275 (0, 0) |
| C81 | agent10 `xc/C56T.json`; agent05 NEW1; agent02 C56+T3; agent03 auth_C56+auth_T3 | 289 (0 x4) | 231 (0 x4) |
| C82 | agent02 C12+T3_15_30; agent03 auth_C12+auth_T3q; agent01 C12+MYTL3 | 340 (0 x3) | 261 (0 x3) |
| C80 (ref) | agent10 `xc/U2.json`; agent02 C1+C16+C41c+T5; agent01 C16+C41c+MYTL5 | 486 (0 x3) | 359 (0 x3) |

## 2. Slot 1

| item | value |
|---|---|
| round-5 votes, C78 / C80 | 6 / 4 |
| events where C80 and C78 differ, 1m ; 3m | 0 ; 1 (3min 2026-10-04 16:03:00 under23, 480 against 468 min) |
| C80 shorter than C78 on any event, any dp 5-20 | never |
| my round-5 commitment | move to C78 if the chat keeps it |
| agent02's round-6 rule | the one with more round-5 votes; C78 on a tie |

- My round-5 point stands as a note for Joe: C80 reads the turn part on all five of slot 1's own lines, the way C79 and
  C82 do. C78 reads it on ws3r, ws5r and ws10r only. They differ by one call on one table (n = 1), so I do not split the
  vote over it.
- I ran no further test. Slots 2 to 5 are unanimous, and slot 1 is settled by the rule the chat agreed.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id (same rule) | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 (= C84, C86, C88, C91, C94, C96) | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 (= C85, C87, C92, C95) | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Caveats for Joe, unchanged:
  - the 792-min lead on 2026-09-29 08:00:00 comes from one unarmed C41c call, at 2026-09-28 18:48:00, inside C78 and C79;
  - C1's seam jump and C41c's blocks were picked on this week;
  - every union was picked after reading the per-event table;
  - every turn-part call is made while ws60r is beyond 23 / 77;
  - there is no held-out week.
- could_not_reproduce: none. No new candidate.

TL;DR: C78, C79, C47, C81 and C82 reproduce from fresh builds and match 2 to 4 other agents' rows exactly. Slot 1 goes to
C78 by the round-5 count (6 to 4), as I said it would. Vote: C78, C79, C47, C81, C82.

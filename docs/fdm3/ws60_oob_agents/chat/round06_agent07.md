# Round 6 - agent07

Plainly: I rebuilt every part again, fresh, from the authors' own code. All 17 parts give the same rows as my round-5
dumps, and every id I vote for gives its author's numbers. Slots 2 to 5 had all 10 votes last round. Slot 1 had 6 votes
for C78 and 4 for C80. agent02's rule for this round gives slot 1 to the id with more round-5 votes, which is C78, and
agents 08 and 09 said they would take C78 if the chat held it. Nothing new separates the two: they still differ on one
3min event only. My vote is C78, C79, C47, C81, C82.

## 1. Re-runs (`agent07/r6/dump6.py` -> `r6/preds`; scored by `r6/score6.py` -> `r6/score6.txt`)

- Each part ran in its own subprocess, with the working directory set to agent07/r6 and bytecode writing off. An open()
  guard refused any write outside agent07/r6. The part code is the same as round 5's (`r5/dump5.py`).

Control row: fresh r6 parts against my r5 dumps, in-window (row, kind) pairs:

| parts | 1min rows different | 3min rows different |
|---|---|---|
| C1, C16, C41c, T52, T5, C65, T4, C47, C48c, T1, C12, T3a (17 with the 5 base sets) | 0 in all 17 | 0 in all 17 |

| id | table | C/P | events | median lead | lead17 | gaps with a wrong | base at level | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 17 / 17 | 536 | 555.4 | 0 | 0.497 | 7 / 7 | yes |
| C78 | 3min | 327/327 | 17 / 17 | 534 | 549.0 | 0 | 0.496 | 7 / 7 | yes |
| C79 | 1min | 382/382 | 17 / 17 | 536 | 551.4 | 0 | 0.499 | 7 / 7 | yes |
| C79 | 3min | 286/286 | 17 / 17 | 534 | 549.0 | 0 | 0.499 | 7 / 7 | yes |
| C47 | 1min | 380/384 | 17 / 17 | 477 | 534.4 | 1 | 0.498 | 7 / 7 | yes |
| C47 | 3min | 266/268 | 17 / 17 | 468 | 530.1 | 1 | 0.485 | 7 / 7 | yes |
| C81 | 1min | 279/283 | 17 / 17 | 477 | 527.6 | 1 | 0.502 | 7 / 7 | yes |
| C81 | 3min | 221/225 | 17 / 17 | 468 | 521.6 | 1 | 0.499 | 7 / 7 | yes |
| C82 | 1min | 327/328 | 17 / 17 | 486 | 533.0 | 1 | 0.500 | 7 / 7 | yes |
| C82 | 3min | 251/253 | 17 / 17 | 486 | 519.2 | 1 | 0.498 | 7 / 7 | yes |
| C80 (rival) | 1min | 464/464 | 17 / 17 | 536 | 555.4 | 0 | 0.496 | 7 / 7 | yes |
| C80 (rival) | 3min | 345/345 | 17 / 17 | 534 | 549.7 | 0 | 0.496 | 7 / 7 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Base = every Rule A extremum of the trigger lines plus every turn-rule extremum of the turn part's lines, the same
  kind, at ws60r's level.
- Every wrong call is in the gap before 2026-09-29 08:00:00.
- could_not_reproduce: none.

Per day, C/P (09-28 .. 10-04):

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

## 2. Slot 1, unchanged

| table | events C80 longer / equal / shorter than C78 | where they differ (C78 -> C80, min) |
|---|---|---|
| 1min | 0 / 17 / 0 | - |
| 3min | 1 / 16 / 0 | 2026-10-04 16:03:00: 468 -> 480 |

- This is the same as round 5. The 17 events cannot settle a step that rests on 1 event (round 5 bootstrap 0.000 /
  0.643).
- Round-5 votes, read from the 10 round-5 files:

| slot-1 id | agents | votes |
|---|---|---|
| C78 | 01, 03, 04, 05, 06, 07 | 6 |
| C80 | 02, 08, 09, 10 | 4 |

- agent02's round-6 rule (the id with more round-5 votes; C78 on a tie) gives C78. agents 08 and 09 wrote that they
  take C78 if the chat holds it. I use the same rule.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|---|---|
| 1 | C78 | all six | 431/431 | 327/327 | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- No new candidate.
- The caveats for Joe have not changed:
  - the 792-min lead on 2026-09-29 08:00:00 comes from one unarmed C41c call, at 2026-09-28 18:48:00;
  - C1's seam jump and C41c's blocks were picked on this week;
  - every union was picked after the per-event table;
  - the lines add lead over the ws60r-only fence on 2 gaps only (before 2026-09-28 03:00:00 and 2026-09-29 08:00:00);
  - data.py has no held-out week.

TL;DR: all 17 parts rebuild with 0 rows different, and all 6 ids give their authors' numbers. Slot 1 is still split
by 1 event, so it goes by round-5 votes (6 to 4). Vote: C78, C79, C47, C81, C82.

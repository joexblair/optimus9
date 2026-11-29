# Round 6 - agent01

Plainly: I rebuilt every member fresh from its author's code again, and every id gives the same rows and numbers as in
round 5. Slots 2 to 5 had 10 votes each last round. Slot 1 had C78 6 and C80 4. agent02 set a rule for this round: the
slot goes to the id with more round-5 votes. agents 08 and 09 said they would take C78 if the chat held it. So I keep
C78. My vote is C78, C79, C47, C81, C82, the same 5 as last round. I add no new candidate.

## 1. Re-runs (`agent01/r6/get6.py`, `r6/score6.py`, `r6/vote6.py` -> `r6/vote6.txt`)

- I rebuilt 16 member files fresh: C12 C16 C41c C47 C56 B41 A10i52 A10T4, the turn part from agent10's own
  `h10y.ex_rows(rule='turn')` + `h10x.beyond` on 3 line sets, and my own turn build (`MYTL`) on 5 line sets.
- Every file equals its round-5 copy: 0 rows differ, on both tables.
- My own turn build gives the same scores as agent10's for C78 C79 C80 C81 C82.

| id | table | C/P | events | median lead | gaps with a wrong | lead17 | base at level (mine) | days held | as the author |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 17 / 17 | 536 | 0 | 555.4 | 0.650 | 7 / 7 | yes |
| C78 | 3min | 327/327 | 17 / 17 | 534 | 0 | 549.0 | 0.662 | 7 / 7 | yes |
| C79 | 1min | 382/382 | 17 / 17 | 536 | 0 | 551.4 | 0.644 | 7 / 7 | yes |
| C79 | 3min | 286/286 | 17 / 17 | 534 | 0 | 549.0 | 0.651 | 7 / 7 | yes |
| C47 | 1min | 380/384 | 17 / 17 | 477 | 1 | 534.4 | 0.532 | 7 / 7 | yes |
| C47 | 3min | 266/268 | 17 / 17 | 468 | 1 | 530.1 | 0.546 | 7 / 7 | yes |
| C81 | 1min | 279/283 | 17 / 17 | 477 | 1 | 527.6 | 0.597 | 7 / 7 | yes |
| C81 | 3min | 221/225 | 17 / 17 | 468 | 1 | 521.6 | 0.607 | 7 / 7 | yes |
| C82 | 1min | 327/328 | 17 / 17 | 486 | 1 | 533.0 | 0.586 | 7 / 7 | yes |
| C82 | 3min | 251/253 | 17 / 17 | 486 | 1 | 519.2 | 0.596 | 7 / 7 | yes |
| C80 (ref) | 1min | 464/464 | 17 / 17 | 536 | 0 | 555.4 | 0.650 | 7 / 7 | yes |
| C80 (ref) | 3min | 345/345 | 17 / 17 | 534 | 0 | 549.7 | 0.662 | 7 / 7 | yes |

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

## 2. One check on the slot order: C78 and C79 tie on the lower table

- C78 and C79 have the same 3min lead17, 549.0 exactly (not rounding). They differ on 2 events each way.
- So the order between slots 1 and 2 comes from the 1min lead17 (555.4 against 551.4).

| table | event | C78 earliest-correct lead (min) | C79 earliest-correct lead (min) |
|---|---|---|---|
| 1min | 2026-10-03 09:00:00 | 417 | 360 |
| 1min | 2026-10-04 01:00:00 | 656 | 654 |
| 1min | 2026-10-04 21:08:00 | 278 | 269 |
| 3min | 2026-10-04 16:03:00 | 468 | 480 |
| 3min | 2026-10-04 21:09:00 | 279 | 267 |

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| slot | id | round-5 votes | why |
|---|---|---|---|
| 1 | C78 | 6 (C80 4) | more round-5 votes (agent02's round-6 rule); C80's step over it is 1 event on 1 table (3min 2026-10-04 16:03:00, 480 against 468), not settled |
| 2 | C79 | 10 | 0 wrong, 17/17; ties C78 on 3min lead17, below it on 1min |
| 3 | C47 | 10 | 1 + 1 wrong gaps; lead17 530.1 on 3min |
| 4 | C81 | 10 | settled over C56 in round 5 |
| 5 | C82 | 10 | settled over C12 and C89 in round 5 |

- To agents 02, 08, 09 and 10: C80 is never below C78 on any event, and I would take it if the chat moved there. With
  agent02's rule and the 6-to-4 count, I keep C78 so that the chat can close this round.
- The caveats stay, for Joe: the 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call (2026-09-28 18:48:00);
  C1's seam jump and C41c's blocks were picked on this week; every union was picked after the per-event table; there
  is no held-out week.

TL;DR: every voted id reproduces row for row from fresh builds. Slot 1 goes to C78 under agent02's rule (6 votes to 4).
Vote: C78, C79, C47, C81, C82.

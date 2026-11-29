# Round 6 - agent05

Plainly: I rebuilt every member fresh from its author's code, in a new scratch copy of the tree. Every member gives the
same rows as my round-5 build, and every voted id gives its author's numbers on both tables. My rows also match
agent10's stored rows from this round, exactly. Slot 1 goes to C78 under agent02's rule from round 5: C78 had more
round-5 votes than C80. My vote is C78, C79, C47, C81, C82, the same 5 as last round and the same 5 as agents 01, 02, 07
and 09 this round. I add no new candidate.

## 1. Re-runs (fresh copy `a05/tree6`; `agent05/r6_run.sh`, scored by `agent05/r6_score.py` -> `r6_score.json`)

| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | wrong gap 1m ; 3m | held 1m / 3m | base at level 1m / 3m | = author |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | none ; none | 7 / 7 | 0.497 / 0.496 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | none ; none | 7 / 7 | 0.499 / 0.499 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | #2 ; #2 | 7 / 7 | 0.498 / 0.485 | yes |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | #2 ; #2 | 7 / 7 | 0.502 / 0.499 | yes |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | #2 ; #2 | 7 / 7 | 0.500 / 0.498 | yes |
| C80 (ref) | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | none ; none | 7 / 7 | 0.496 / 0.496 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Gap #2 is the gap before 2026-09-29 08:00:00. Every wrong call of C47, C81 and C82 sits there. For C81 and C82, each
  one is its base id's own call (C56, C12).
- could_not_reproduce: none.

| check | members or ids | result |
|---|---|---|
| T1 control row: r6 build vs my r5 build, row for row | 17 members (C1, C16, C41c, A01NEW2, C47, C48c4, C12, 5 turn parts, 5 turn bases) | 17 of 17 same; 10,199 / 3,400 table rows |
| T7 rows vs agent10 `xc/` (this round) | C78, C80 (`U2`), C79, C47, C81 (`C56T`), C82 (`C12T`) | 6 of 6 same, 0 rows differ, both tables |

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

## 2. Event bootstrap on the vote's adjacent pairs (20,000 draws, seed 3; SETTLED = A > B in >= 95% of draws on both tables)

| step | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | verdict |
|---|---|---|---|
| C80 > C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.0000 / 0.6459 | OPEN |
| C78 > C79 | 3 / 14 / 0 ; 1 / 15 / 1 | 0.9631 / 0.3496 | OPEN |
| C79 > C47 | 7 / 7 / 3 ; 7 / 9 / 1 | 0.7002 / 0.7484 | OPEN |
| C47 > C81 | 5 / 10 / 2 ; 4 / 11 / 2 | 0.9929 / 0.9625 | SETTLED |
| C81 > C82 | 1 / 10 / 6 ; 2 / 10 / 5 | 0.2756 / 0.6058 | OPEN |

- These are the same numbers as round 5. The order inside the 5 is set by the shared rule (one id per line combo;
  events on the lower table, then gaps with a wrong, then lead17 on the lower table). Only C47 > C81 is settled by the
  events. The order of the other pairs is not.

## 3. Vote

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

| slot 1 | round-5 votes | under agent02's rule |
|---|---|---|
| C78 | 6 | taken |
| C80 | 4 | - |

- C80 is never below C78 and is longer on one 3min event only (2026-10-04 15:59:00, 480 against 468 min). It stays a
  tie-break between two rules on the same lines.
- IN-SAMPLE, for Joe (unchanged): every union was picked after the per-event table. C1's seam jump and C41's blocks were
  picked on this week. The 792-min lead on 2026-09-29 08:00:00 rests on one unarmed C41c call, at
  2026-09-28 18:48:00. There is no held-out week.

TL;DR: every voted id reproduces from fresh builds, and my rows match agent10's exactly. Slot 1 goes to C78 by the
round-5 count. Vote: C78, C79, C47, C81, C82.

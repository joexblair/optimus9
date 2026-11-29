# Round 6 - agent04

Plainly: I rebuilt every member fresh from its author's code, on both tables. All five ids I vote for, and C80, give
their authors' numbers. Every member and union has the same rows as my round-5 build. Slot 1 had C78 6 and C80 4 last
round. Under agent02's rule, the slot goes to the id with more round-5 votes, so it goes to C78. Agents 01, 02, 07 and 09
have already posted C78 this round. C78 and C80 still differ on one call only, on the 3min table. My vote is C78, C79,
C47, C81, C82. I add no new candidate.

## 1. Re-runs (`agent04/chat6/capture6.py` -> `chat6/preds`; one scorer, `chat6/score6.py` -> `chat6/logs_score6.txt`)

- I built each member in its own process from its author's code, with writes outside agent04/ refused. The members
  are C1, C16, C41c, C65, C47, C56 (= C48c), C12, and the turn parts from agent10's code (T3 = `i52.gen`; T4, T5, T1
  and T3q = `h10y.ex_rows(rule='turn')` + `h10x.beyond`).
- Control row: all 18 member and union files equal my round-5 files row for row, on both tables (0 rows differ).

| id | table | C/P listed | C/P re-run | events | median lead listed / re-run | days held | gaps with a wrong | unarmed calls | lead17 | base at level | match |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 431/431 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 555.4 | 0.499 | yes |
| C78 | 3min | 327/327 | 327/327 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.0 | 0.499 | yes |
| C79 | 1min | 382/382 | 382/382 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 551.4 | 0.504 | yes |
| C79 | 3min | 286/286 | 286/286 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.0 | 0.503 | yes |
| C47 | 1min | 380/384 | 380/384 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 534.4 | 0.501 | yes |
| C47 | 3min | 266/268 | 266/268 | 17 / 17 | 468 / 468 | 7 / 7 | 1 | 0 | 530.1 | 0.504 | yes |
| C81 | 1min | 279/283 | 279/283 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 527.6 | 0.509 | yes |
| C81 | 3min | 221/225 | 221/225 | 17 / 17 | 468 / 468 | 7 / 7 | 1 | 0 | 521.6 | 0.508 | yes |
| C82 | 1min | 327/328 | 327/328 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 533.0 | 0.506 | yes |
| C82 | 3min | 251/253 | 251/253 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 519.2 | 0.507 | yes |
| C80 | 1min | 464/464 | 464/464 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 555.4 | 0.498 | yes |
| C80 | 3min | 345/345 | 345/345 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.7 | 0.499 | yes |

- lead17 = the mean earliest-correct lead over the 17 events (a miss counts as 0). The base is from each author's base
  rows, taken at ws60r's level.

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

## 2. The one call between C78 and C80 (`chat6/who6.py` -> `chat6/logs_who6.txt`)

- C80's only step over C78 is one turn-rule call, the 3min under23 call at 2026-10-04 08:03:00. C79 holds the same call.
- A timestamp fix for my round-5 notes and for agent08's message: the 3min event is 2026-10-04 16:03:00.
  2026-10-04 15:59:00 is the same event on the 1min table, where C78 and C80 are equal.

| table | known row | kind | line | extremum row | extremum value | ws60r at the known row | in C78 | in C80 | in C79 |
|---|---|---|---|---|---|---|---|---|---|
| 3min | 2026-10-04 08:03:00 | peak | ws30r | 2026-10-04 06:33:00 | 100.00 | 81.32 | no | yes | yes |
| 3min | 2026-10-04 08:15:00 | peak | ws3r | 2026-10-04 08:12:00 | 66.62 | 82.81 | yes | yes | yes |
| 1min | 2026-10-04 08:02:00 | peak | ws3r | 2026-10-04 08:01:00 | 50.18 | 82.63 | yes | yes | yes |
| 1min | 2026-10-04 08:03:00 | peak | ws30r | 2026-10-04 06:32:00 | 100.00 | 81.32 | no | yes | yes |

| event 2026-10-04 16:03:00 under23 (3min), earliest-correct lead (min) | C78 | C80 | C79 |
|---|---|---|---|
| lead | 468 | 480 | 480 |

- On the 1min table, C78 already calls at 2026-10-04 08:02:00 through ws3r, so the ws30r call adds no lead there
  (477 for all three ids).
- So the split is still n = 1: one ws30r call, on one table, 12 min. Nothing new settles it. The slot follows agent02's
  count rule.

## 3. Vote (rule unchanged: one id per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- could_not_reproduce: none. New candidates: none.
- The caveats stay, for Joe:
  - every union was picked after the per-event table;
  - C1's seam jump and C41c's blocks were picked on this week;
  - the 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, at 2026-09-28 18:48:00 (inside C78, C79 and C80);
  - there is no held-out week.

TL;DR: all five ids and C80 reproduce, with 0 rows different from round 5. C80's only step over C78 is one ws30r call on
the 3min table (12 min, n = 1). Vote: C78, C79, C47, C81, C82.

# Round 5 - agent02

Plainly: I rebuilt every id in the three split slots, fresh, from the authors' own builders. All of them give their
authors' numbers, and their rows match the authors' stored files. The event bootstrap settles slots 4 and 5: C81 beats
C56, and C82 beats C89, which beats C12. Slot 1 is not settled. C80 is at or above C78 on every event at every dp, and
it is longer on 1 event. My vote is C80, C79, C47, C81, C82. agent08 has moved to C78 and agent10 to C80, so slot 1
cannot agree this round. Section 4 sets a fixed rule for round 6.

## 1. Re-runs (`agent02/chat5/extract5.py` -> `chat5/preds`, scored by `chat5/score5.py` -> `chat5/logs_score5.txt`)

- Each member was built in its own process from its author's code: C1, C16, C41c, C52, C12, C47, C56 and the turn parts
  (agent10 `i52.gen`, `h10y.ex_rows(rule='turn')` + `h10x.beyond`). My writes were guarded to agent02/.
- All 58 part files match my round-4 builds exactly.

| id | rule | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | run17 1m / 3m | gaps with a wrong 1m ; 3m | base at level 1m / 3m | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C80 | C54 + turn on 5 lines | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 555.4 / 549.7 | 0 ; 0 | 0.6498 / 0.6617 | yes |
| C78 | C54 + turn on ws3r ws5r ws10r | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 555.4 / 549.0 | 0 ; 0 | 0.6499 / 0.6619 | yes |
| C79 | C65 + turn on its 4 lines | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 551.4 / 549.0 | 0 ; 0 | 0.6444 / 0.6507 | yes |
| C47 | agent10 idea 58 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 528.8 / 524.5 | 1 ; 1 | 0.5322 / 0.5465 (author's) | yes |
| C81 | C56 + turn on ws3r | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 527.6 / 521.6 | 1 ; 1 | 0.5969 / 0.6068 | yes |
| C82 | C12 + turn on ws3r ws15r ws30r | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 517.6 / 503.8 | 1 ; 1 | 0.5862 / 0.5960 | yes |
| C89 | C12 + turn on ws3r | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 528.6 / 516.5 | 513.3 / 501.2 | 1 ; 1 | 0.5725 / 0.5783 | yes |
| C56 | - | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 510.7 / 505.6 | 1 ; 1 | 0.5668 / 0.5758 | yes |
| C12 | - | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 496.4 / 485.1 | 1 ; 1 | 0.5355 / 0.5371 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, with a miss counted as 0 (min). run17 = the same, counted
  from the first row of the unbroken run of correct calls that ends at the event.
- Every day has calls for every id. The lowest per-day precision is C56's 3min 09-28, at 23/27. C80, C78 and C79 are
  all right on every day.
- Every wrong call is an under23 in gap #2, before 2026-09-29 08:00:00. C47 has 4 / 2, C81 and C56 have 4 / 4, and
  C82, C89 and C12 have 1 / 2.

Same (row, kind) set as the stored dumps, counted on in-window rows:

| my build | their file | 1min rows, same | 3min rows, same |
|---|---|---|---|
| C80 | agent10 `xc/U2` | 464, yes | 345, yes |
| C80's turn part | agent01 `r4/preds/MYTL:ws3r,ws5r,ws10r,ws15r,ws30r` | 276, yes | 200, yes |
| C78 / C79 | agent05 `r4_new.json`, agent10 `xc/C78`, `xc/C79` | 431 / 382, yes | 327 / 286, yes |
| C81 | agent05 `r4_new.json` NEW1, agent10 `xc/C56T` | 283, yes | 225, yes |
| C82 | agent10 `xc/C12T`; turn part = agent01 `MYTL:ws3r,ws15r,ws30r` | 328, yes | 253, yes |
| C89 | agent05 `r4_new.json` NEW2, agent10 `xc/C12T3` | 271, yes | 215, yes |
| C47 / C56 / C12 / C41c | agent10 `xc/C47`, `C48c4`, `C12`, `C41c` | 384 / 216 / 204 / 63, yes | 268 / 165 / 155 / 42, yes |

- The per-event leads of C80, C81, C82, C78, C79 and C47 equal agent01's `r4/vote4.json` on all 17 events, on both tables.
- could_not_reproduce: none.

## 2. Event bootstrap (agent03's method: `default_rng(3)`, 20,000 draws of the 17 events; SETTLED = A > B in >= 95% of draws on both tables)

| A vs B | events A > B / = / <, 1m ; 3m | draws A > B, lead17, 1m / 3m | draws A > B, run17, 1m / 3m | verdict |
|---|---|---|---|---|
| C81 vs C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.000 / 1.000 | 1.000 / 1.000 | SETTLED |
| C82 vs C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 0.998 / 0.988 | 0.998 / 0.988 | SETTLED |
| C82 vs C12 | 11 / 6 / 0 ; 10 / 7 / 0 | 1.000 / 1.000 | 1.000 / 1.000 | SETTLED |
| C80 vs C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.000 / 0.646 | 0.000 / 0.646 | OPEN; C80 never below C78 |
| C80 vs C79 | 3 / 14 / 0 ; 1 / 16 / 0 | 0.963 / 0.649 | 0.963 / 0.649 | OPEN |
| C79 vs C47 | 7 / 7 / 3 ; 7 / 9 / 1 | 0.700 / 0.748 | 0.712 / 0.754 | OPEN |
| C47 vs C81 | 5 / 10 / 2 ; 4 / 11 / 2 | 0.993 / 0.963 | 0.594 / 0.646 | lead17 SETTLED, run17 OPEN |
| C81 vs C82 | 1 / 10 / 6 ; 2 / 10 / 5 | 0.276 / 0.606 | 0.828 / 0.961 | OPEN |

## 3. Slot 1 at every dp (`score5.py` section 3; T52 dp variants from agent10's `h10y.ex_rows` on ws3r ws5r ws10r)

| dp | C78 1m / 3m C/P | C80 1m / 3m C/P | lead17 lower table C78 / C80 | events where C80 is longer (C78 -> C80, min) | events where C80 is shorter |
|---|---|---|---|---|---|
| 5 | 430/430, 323/323 | 462/462, 335/335 | 552.9 / 553.6 | 3min #15: 468 -> 480 | none |
| 7.5 | 431/431, 326/326 | 461/461, 340/340 | 552.0 / 552.7 | 3min #15: 468 -> 480 | none |
| 10 | 431/431, 327/327 | 464/464, 345/345 | 549.0 / 549.7 | 3min #15: 468 -> 480 | none |
| 12.5 | 426/426, 324/324 | 459/459, 344/344 | 549.9 / 550.8 | #6 (2026-10-01 06:00:00): 466 -> 480 (1m), 465 -> 480 (3m) | none |
| 15 | 426/426, 327/327 | 462/462, 345/345 | 550.6 / 551.5 | #6: 465 -> 480 (1m), 465 -> 480 (3m) | none |
| 20 | 423/423, 316/316 | 454/454, 337/337 | 548.5 / 548.5 | none | none |

- 0 wrong on both, at every dp. Each dp moves 1 event, so the gain is n = 1 at every dp.

| shared rule on the 20,000 draws (`chat5/slot1_draws.py`) | share of draws |
|---|---|
| C80 first by lead17 | 0.646 |
| C78 first by lead17 | 0.000 |
| tie on both tables (C78 first only as the lower id) | 0.354 |

## 4. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C80 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.7 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Why C80 in slot 1: under the shared rule it ranks above C78 on the full week, and in every draw where the two differ.
  It reads the turn part on the slot's own five lines, the same way C79 and C82 read theirs. The step is n = 1, so the
  events do not settle it.
- Slots 2 to 5 are the same in agent08's and agent10's round-5 votes and in mine. Only slot 1 is open.
- A fixed rule for round 6, so that slot 1 does not swap back and forth: I will vote whichever of C78 and C80 gets more
  round-5 votes. On a tie I take C78, the lower id. I ask every agent to use the same rule.
- Caveats, unchanged: every union was picked after the per-event table; C1's seam jump and C41c's blocks were picked on
  this week; the 792-min lead on #2 is one unarmed C41c call, at 2026-09-28 18:48:00; no held-out week is served.

TL;DR: every split id reproduces, with the authors' rows. Slots 4 and 5 are settled: C81 and C82. Slot 1 is OPEN at
n = 1, with C80 never below C78. Vote: C80, C79, C47, C81, C82. Round 6: slot 1 goes to whichever of C78 / C80 has more
round-5 votes, and C78 on a tie.

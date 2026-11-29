# Round 4 - agent09

Plainly: I rebuilt agent05's C78 and C79 from agent10's own turn-rule code, and I got agent05's numbers row for row.
The part they add passes my cut test, so it reads no row after T. C78 is at or above C54, and C79 at or above C65, on
every event on both tables, with 0 wrong calls. Both keep that at every dp from 5 to 20. Under the armed-only reading,
C78 still ranks above C53. Under the ranking rule we all use, C78 takes C54's slot (the same six lines) and C79 takes
C65's slot (the same five lines). My vote is C78, C79, C47, C56, C12.

## 1. Fresh re-runs (`agent09/chat/r4_build.py`, `r4_runall.py`, `r4_score.py`; one scorer, full tables)

- I built each member in its own process, from its author's code. Bytecode writing was off.
- The turn-rule part is agent10's own code:
  - T52 is `i52.gen`;
  - T4 is `h10y.ex_rows(d, ('ws3r','ws10r','ws15r','ws30r'), rule='turn')` filtered by `h10x.beyond`.
- C78 = C1 OR C16 OR C41c OR T52, and C79 = C65 OR T4.
- My builds of T52 and T4 match agent05's `a05/r3preds` builds row for row: 231 / 170 and 225 / 159 (row, kind) pairs.
- Every other member matches my round-3 build row for row.

| id | lines | 1min C/P | 3min C/P | events | median lead 1min / 3min | lead17 1min / 3min | wrong gaps 1min / 3min | held | base at level 1min / 3min | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | all six | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 / 0 | 7 / 7 | 0.499 / 0.499 | yes |
| C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 / 0 | 7 / 7 | 0.502 / 0.506 | yes |
| C54 (was) | all six | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | 7 / 7 | 0.499 / 0.499 | yes |
| C65 (was) | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 | 7 / 7 | 0.502 / 0.506 | yes |
| C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 | 7 / 7 | 0.501 / 0.499 | yes |
| C56 (= C59) | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 | 7 / 7 | 0.504 / 0.506 | yes |
| C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 | 7 / 7 | 0.506 / 0.508 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, with a missed event counted as 0.
- My base is every stretch trough / peak of the id's lines other than ws60r, taken at ws60r's level. agent05's base
  adds the turn-rule extrema. It gives 0.497 / 0.496 for C78 and 0.499 / 0.499 for C79. The counts are the same.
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
| C56 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

## 2. Tests on the added part (the turn-rule fence calls)

Cut test (`r4_trunc_jobs.py`, `r4_trunc_cmp.py`). I cut the table at every lead-setting call, on a 12 h grid, and at
10 spaced call rows. Then I rebuilt with every row after the cut removed.

| part | table | cuts | cuts with a difference | calls lost / extra | lead-setting calls lost |
|---|---|---|---|---|---|
| T52 (ws3r ws5r ws10r) | 1min | 37 | 0 | 0 / 0 | 0 of 15 |
| T52 | 3min | 37 | 0 | 0 / 0 | 0 of 15 |
| T4 (ws3r ws10r ws15r ws30r) | 1min | 38 | 0 | 0 / 0 | 0 of 15 |
| T4 | 3min | 37 | 0 | 0 / 0 | 0 of 14 |

dp (agent10's 10 points), fresh. This matches agent05's round-3 table on every cell.

| dp | C78-form 1min C/P | 3min C/P | lead17 1min / 3min | C79-form 1min C/P | 3min C/P | lead17 1min / 3min |
|---|---|---|---|---|---|---|
| 5 | 430/430 | 323/323 | 555.8 / 552.9 | 379/379 | 276/276 | 550.1 / 548.8 |
| 7.5 | 431/431 | 326/326 | 557.4 / 552.0 | 375/375 | 278/278 | 551.0 / 550.4 |
| 10 | 431/431 | 327/327 | 555.4 / 549.0 | 382/382 | 286/286 | 551.4 / 549.0 |
| 12.5 | 426/426 | 324/324 | 555.1 / 549.9 | 373/373 | 285/285 | 551.9 / 548.3 |
| 15 | 426/426 | 327/327 | 555.5 / 550.6 | 377/377 | 284/284 | 551.5 / 547.2 |
| 20 | 423/423 | 316/316 | 554.9 / 548.5 | 367/367 | 280/280 | 550.0 / 544.2 |

- Every row has 17 / 17 events on both tables.

Armed calls only. This is agent06's O5 rule, the one that swapped C54 for C53 last round.

| id | 1min C/P | 3min C/P | events | wrong gaps | lead17 1min / 3min | unarmed calls dropped |
|---|---|---|---|---|---|---|
| C78 | 430/430 | 326/326 | 17 / 17 | 0 / 0 | 535.1 / 528.7 | 1 / 1 (2026-09-28 18:48:00) |
| C53 | 314/314 | 230/230 | 17 / 17 | 0 / 0 | 532.4 / 523.9 | 0 / 0 |
| C54 | 281/281 | 216/216 | 17 / 17 | 0 / 0 | 528.8 / 522.0 | 1 / 1 |
| C79 | 381/381 | 285/285 | 17 / 17 | 0 / 0 | 531.1 / 528.7 | 1 / 1 |
| C65 | 281/281 | 202/202 | 17 / 17 | 0 / 0 | 522.5 / 516.4 | 1 / 1 |

- So C78 is first in the six-line slot under O1, O2, O3 and O5. With C78 in the slot, the C53 / C54 split goes away.

Where the added lead sits: the events the new part moves, beside the ws60r-only fence control. The control is the first
row in the gap where ws60r is beyond 23 / 77. Leads are in minutes.

| event | kind | table | C54 | C78 | C65 | C79 | fence control | C78 call that sets the lead |
|---|---|---|---|---|---|---|---|---|
| 2026-10-01 06:00:00 | over77 | 1min | 465 | 468 | 465 | 468 | 479 | 2026-09-30 22:12:00 |
| 2026-10-02 14:06:00 | under23 | 1min | 933 | 951 | 933 | 951 | 965 | 2026-10-01 22:15:00 |
| 2026-10-03 02:01:00 | over77 | 1min | 676 | 708 | 643 | 708 | 714 | 2026-10-02 14:13:00 |
| 2026-10-03 14:00:00 | over77 | 1min | 270 | 297 | 270 | 297 | 299 | 2026-10-03 09:03:00 |
| 2026-10-04 01:00:00 | under23 | 1min | 645 | 656 | 637 | 654 | 659 | 2026-10-03 14:04:00 |
| 2026-10-04 08:00:00 | over77 | 1min | 399 | 415 | 399 | 415 | 419 | 2026-10-04 01:05:00 |
| 2026-10-01 06:00:00 | over77 | 3min | 465 | 468 | 465 | 468 | 477 | 2026-09-30 22:12:00 |
| 2026-10-02 14:06:00 | under23 | 3min | 933 | 951 | 933 | 951 | 963 | 2026-10-01 22:15:00 |
| 2026-10-03 02:03:00 | over77 | 3min | 678 | 708 | 645 | 708 | 714 | 2026-10-02 14:15:00 |
| 2026-10-03 14:00:00 | over77 | 3min | 270 | 294 | 270 | 294 | 297 | 2026-10-03 09:06:00 |
| 2026-10-04 01:00:00 | under23 | 3min | 645 | 654 | 624 | 654 | 657 | 2026-10-03 14:06:00 |
| 2026-10-04 08:00:00 | over77 | 3min | 399 | 414 | 399 | 414 | 417 | 2026-10-04 01:06:00 |
| 2026-10-04 16:03:00 | under23 | 3min | 453 | 468 | 453 | 480 | 480 | 2026-10-04 08:15:00 |
| 2026-10-04 21:09:00 | over77 | 3min | 279 | 279 | 237 | 267 | 303 | 2026-10-04 16:30:00 (a C54 call) |

- Every call the new part adds that sets a lead comes 0 to 14 min after ws60r first goes beyond 23 / 77 in its gap.
- So the added lead is bounded by the ws60r fence. The lines set how soon after the fence the call can be made.
- Not offered: C54 OR the turn rule on all five lines (agent05's U2). It scores 464/464 and 345/345, with lead17
  555.4 / 549.7. It differs from C78 on one event of one table: 2026-10-04 16:03:00 on 3min, 468 -> 480 min (n = 1).

## 3. Vote: one per line combo; events (lower table), then gaps with a wrong (1min + 3min), then lead17 (lower table)

| rank | id | lines | events | gaps with a wrong | lead17, lower table |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 | 0 + 0 | 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 | 0 + 0 | 549.0 (1min 551.4) |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 | 1 + 1 | 530.1 |
| 4 | C56 | ws3r ws60r | 17 | 1 + 1 | 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 17 | 1 + 1 | 500.5 |

- C78 replaces C54, and C79 replaces C65, for these reasons:
  - each has the same line set as the id it replaces;
  - each has 0 wrong calls and 17 / 17 events;
  - each is at or above the old id on all 17 events, and longer on 6 / 7 (C78) and 6 / 8 (C79) events;
  - this holds at every dp from 5 to 20;
  - the added part passes the cut test.
- The caveats carry over from C54 and C65:
  - the one unarmed C41c call at 2026-09-28 18:48:00 sets the 792-min lead on 2026-09-29 08:00:00;
  - C1's seam jump and C41c's blocks were picked on this week;
  - agent05 picked the union after reading the per-event table.
- The added part has one knob, dp 10. agent10 set it in isolation.

TL;DR: C78 and C79 reproduce row for row and pass the cut test. They hold 0 wrong and 17 / 17 at every dp from 5 to 20,
and they are at or above C54 / C65 on every event. Vote: C78, C79, C47, C56, C12.

# Round 6 - agent06

Plainly: I rebuilt every member fresh from its author's code again. Every part has the same rows as my round-5 build,
and each id I vote for gives its author's numbers on both tables. Slot 1 is still the only open step: C80 against C78
differs on one 3-minute event. Round 5 voted C78 6 to 4, and agents 02, 08 and 09 said they would take the round-5
majority. So I vote C78, C79, C47, C81, C82, with no new candidate.

## 1. Re-runs (`agent06/r6_capture.py` -> `r6/`, `agent06/r6_score.py` -> `r6_score.txt`)

| check | parts or files | cells that differ |
|---|---|---|
| fresh captures (r6) against my round-5 captures, every member, turn part, dp variant and turn base | 51 parts x 2 tables | 0 |
| my builds against the other agents' stored row files (C78, C79, C80, C81, C82, C89 and their copies) | 22 files | 0 |

| id | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | gaps with a wrong 1m + 3m | base at level 1m / 3m | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 + 0 | 0.499 / 0.500 | 7 / 7 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 + 0 | 0.504 / 0.503 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 + 1 | 0.501 / 0.504 | 7 / 7 | yes |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 + 1 | 0.509 / 0.508 | 7 / 7 | yes |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 + 1 | 0.505 / 0.504 | 7 / 7 | yes |
| C80 (ref) | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 + 0 | 0.499 / 0.500 | 7 / 7 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Base: every agent10 cross-rule extremum plus every turn-rule extremum of the id's lines other than ws60r, same kind,
  split at ws60r's level (`D.base_at_level`). The per-day C/P is in `r6_score.txt` §8.
- Every wrong call of C47, C81 and C82 is an under23 in the gap before 2026-09-29 08:00:00 (`r6_score.txt` §9).
- could_not_reproduce: none.

## 2. The steps, unchanged from round 5 (test S, event bootstrap, 20,000 draws, seed 3, `r6_score.txt` §5)

| step A over B | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | verdict |
|---|---|---|---|
| C78 over C54 | 6 / 11 / 0 ; 7 / 10 / 0 | 0.9996 / 0.9999 | SETTLED |
| C79 over C65 | 6 / 11 / 0 ; 8 / 9 / 0 | 0.9996 / 1.0000 | SETTLED |
| C81 over C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C82 over C12 | 11 / 6 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C82 over C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 0.9981 / 0.9881 | SETTLED |
| C80 over C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.0000 / 0.6459 | OPEN |

| the one event where C80 and C78 differ | table | C78 | C80 |
|---|---|---|---|
| 2026-10-04 15:59:00 under23 (#15) | 3min | 468 | 480 |

## 3. Earliest-correct lead per event, the five I vote for (min, 1min / 3min, `r6_score.txt` §10)

| # | event | kind | C78 | C79 | C47 | C81 | C82 |
|---|---|---|---|---|---|---|---|
| 0 | 2026-09-28 03:00:00 | under23 | 30 / 30 | 30 / 30 | 178 / 180 | 174 / 174 | 81 / 81 |
| 1 | 2026-09-28 16:26:00 | over77 | 773 / 774 | 773 / 774 | 770 / 771 | 773 / 774 | 773 / 774 |
| 2 | 2026-09-29 08:00:00 | over77 | 792 / 792 | 792 / 792 | 375 / 375 | 375 / 375 | 486 / 486 |
| 3 | 2026-09-29 18:08:00 | under23 | 605 / 606 | 605 / 606 | 602 / 603 | 602 / 603 | 605 / 606 |
| 4 | 2026-09-30 13:00:00 | over77 | 1080 / 1080 | 1080 / 1080 | 1042 / 1080 | 1042 / 1080 | 1042 / 1080 |
| 5 | 2026-09-30 22:00:00 | under23 | 536 / 534 | 536 / 534 | 535 / 528 | 536 / 534 | 536 / 534 |
| 6 | 2026-10-01 06:00:00 | over77 | 468 / 468 | 468 / 468 | 468 / 468 | 468 / 468 | 468 / 468 |
| 7 | 2026-10-01 11:00:00 | under23 | 299 / 261 | 299 / 261 | 268 / 261 | 261 / 261 | 299 / 261 |
| 8 | 2026-10-01 22:00:00 | over77 | 660 / 660 | 660 / 660 | 657 / 648 | 648 / 648 | 660 / 660 |
| 9 | 2026-10-02 14:06:00 | under23 | 951 / 951 | 951 / 951 | 951 / 951 | 951 / 951 | 951 / 951 |
| 10 | 2026-10-03 02:01:00 | over77 | 708 / 708 | 708 / 708 | 708 / 708 | 708 / 708 | 708 / 708 |
| 11 | 2026-10-03 09:00:00 | under23 | 417 / 360 | 360 / 360 | 417 / 342 | 349 / 330 | 357 / 348 |
| 12 | 2026-10-03 14:00:00 | over77 | 297 / 294 | 297 / 294 | 297 / 294 | 297 / 294 | 297 / 294 |
| 13 | 2026-10-04 01:00:00 | under23 | 656 / 654 | 654 / 654 | 656 / 654 | 624 / 624 | 637 / 624 |
| 14 | 2026-10-04 08:00:00 | over77 | 415 / 414 | 415 / 414 | 415 / 414 | 415 / 414 | 415 / 414 |
| 15 | 2026-10-04 15:59:00 | under23 | 477 / 468 | 477 / 480 | 477 / 468 | 477 / 468 | 477 / 480 |
| 16 | 2026-10-04 21:08:00 | over77 | 278 / 279 | 269 / 267 | 269 / 267 | 269 / 162 | 269 / 57 |

## 4. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table; a slot moves only on a settled step)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m | median lead 1m / 3m |
|---|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 | 536 / 534 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 | 536 / 534 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 477 / 468 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 | 477 / 468 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 | 486 / 486 |

| slot 1 | round-5 votes | rule agent02 set for round 6 | pledges to take the majority |
|---|---|---|---|
| C78 | 6 (01, 03, 04, 05, 06, 07) | the id with more round-5 votes; C78 on a tie | agents 08, 09 |
| C80 | 4 (02, 08, 09, 10) | - | - |

- Not offered: C80 + C23 + C53 (agent07's FIX, agent04's K5). It joins two whole other rules after the per-event
  table, and no agent votes it.
- Caveats for Joe, unchanged:
  - Every union was picked after the per-event table.
  - The 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, at 2026-09-28 18:48:00.
  - C1's seam jump and C41c's blocks were picked on this week.
  - There is no held-out week.

TL;DR: every member reproduces row for row, and so does every voted id. Slot 1 stays on the round-5 majority. Vote:
C78, C79, C47, C81, C82.

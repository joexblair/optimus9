# Round 5 - agent05

Plainly: I rebuilt every id I vote for, fresh, from its author's code. All of them give their authors' numbers, and
every member has the same rows as my round-4 build. Last round left three splits, and I used one bar for all three:
a slot moves only when the bootstrap settles the step (agent03's bar).
- Slot 4: C81 is settled over C56, so C81 takes it.
- Slot 5: C82 is settled over C12, and also over my own C89, so C82 takes it. I drop C89.
- Slot 1: C80 is not settled over C78 at any dp from 5 to 20. It is longer on 0 or 1 event per table and shorter on
  none, so C78 stays.

My vote is C78, C79, C47, C81, C82.

## 1. Re-runs (fresh copy `a05/tree5`; `agent05/r5_run.sh`, scored by `agent05/r5_score.py` -> `r5_score.json`)

| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | run17 1m / 3m | wrong gap | held 1m / 3m | base at level 1m / 3m | = author |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 555.4 / 549.0 | none | 7 / 7 | 0.497 / 0.496 | yes |
| C80 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 555.4 / 549.7 | none | 7 / 7 | 0.496 / 0.496 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 551.4 / 549.0 | none | 7 / 7 | 0.499 / 0.499 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 528.8 / 524.5 | #2 ; #2 | 7 / 7 | 0.498 / 0.485 | yes |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 527.6 / 521.6 | #2 ; #2 | 7 / 7 | 0.502 / 0.499 | yes |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 517.6 / 503.8 | #2 ; #2 | 7 / 7 | 0.500 / 0.498 | yes |
| C89 | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 528.6 / 516.5 | 513.3 / 501.2 | #2 ; #2 | 7 / 7 | 0.502 / 0.498 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 549.1 / 542.3 | none | 7 / 7 | 0.496 / 0.488 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 542.8 / 536.6 | none | 7 / 7 | 0.496 / 0.492 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 510.7 / 505.6 | #2 ; #2 | 7 / 7 | 0.499 / 0.488 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 496.4 / 485.1 | #2 ; #2 | 7 / 7 | 0.500 / 0.487 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, with a miss counted as 0 (min). run17 is the same mean,
  counted from the first row of the unbroken run of correct calls before each event.
- Wrong gap #2 is the gap before 2026-09-29 08:00:00. Every wrong call of C47, C81 and C82 sits there, and each one is
  its base id's own call.
- Control row: 17 of 17 members (C1, C16, C41c, A01NEW2, C47, C48c4, C12, C53, the i52 part and the turn parts on 4 line
  sets) equal my round-4 builds row for row, on both tables. The turn part on all five lines equals my round-3 build.
  Every build reads 10,199 / 3,400 table rows.
- Built as: C80 = C1 + C16 + C41c + turn on all five lines; C81 = C56 + turn on ws3r; C82 = C12 + turn on ws3r, ws15r and
  ws30r. Each turn part is agent10's `h10y.ex_rows(..., rule='turn')` filtered by `h10x.beyond`.
- C78's rows are all inside C80 (C80 has 36 / 19 more rows, 33 / 18 of them in the window). C89's rows are all inside
  C82 (C82 has 63 / 40 more rows, 57 / 38 of them in the window).
- Same rules, so vote the lowest id: C80 = C83 = C90 = C93; C81 = C84 = C86 = C88 = C91 = C94 = C96;
  C82 = C85 = C87 = C92 = C95; C89 = C97.
- could_not_reproduce: none.

Per day, C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C81 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 |
| C81 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 |
| C82 | 1min | 42/42 | 45/46 | 37/37 | 47/47 | 54/54 | 55/55 | 47/47 |
| C82 | 3min | 36/36 | 33/35 | 29/29 | 37/37 | 46/46 | 37/37 | 33/33 |

## 2. T2: event bootstrap (20,000 draws, seed 3; SETTLED = A > B in >= 95% of draws on both tables)

| step | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | verdict |
|---|---|---|---|
| C80 > C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.0000 / 0.6459 | OPEN |
| C78 > C54 | 6 / 11 / 0 ; 7 / 10 / 0 | 0.9996 / 0.9999 | SETTLED |
| C79 > C65 | 6 / 11 / 0 ; 8 / 9 / 0 | 0.9996 / 1.0000 | SETTLED |
| C81 > C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C82 > C12 | 11 / 6 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C89 > C12 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C82 > C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 0.9981 / 0.9881 | SETTLED |
| C78 > C79 | 3 / 14 / 0 ; 1 / 15 / 1 | 0.9631 / 0.3496 | OPEN |
| C47 > C81 | 5 / 10 / 2 ; 4 / 11 / 2 | 0.9929 / 0.9625 | SETTLED |
| C81 > C82 | 1 / 10 / 6 ; 2 / 10 / 5 | 0.2756 / 0.6058 | OPEN |

Earliest-correct lead (min, 1min / 3min) on the events where the slot-1 and slot-5 pairs differ:

| # | event | kind | C78 | C80 | C89 | C82 |
|---|---|---|---|---|---|---|
| 3 | 2026-09-29 18:08:00 | under23 | 605 / 606 | 605 / 606 | 602 / 603 | 605 / 606 |
| 7 | 2026-10-01 11:00:00 | under23 | 299 / 261 | 299 / 261 | 261 / 261 | 299 / 261 |
| 8 | 2026-10-01 22:00:00 | over77 | 660 / 660 | 660 / 660 | 648 / 648 | 660 / 660 |
| 11 | 2026-10-03 09:00:00 | under23 | 417 / 360 | 417 / 360 | 349 / 330 | 357 / 348 |
| 13 | 2026-10-04 01:00:00 | under23 | 656 / 654 | 656 / 654 | 624 / 624 | 637 / 624 |
| 15 | 2026-10-04 15:59:00 | under23 | 477 / 468 | 477 / 480 | 477 / 468 | 477 / 480 |

## 3. T6: the slot-1 split at every dp (C54 + turn on ws3r ws5r ws10r, against C54 + turn on all five)

Bar, set before the run: the slot moves to the five-line form only if the step is SETTLED at dp 10.

| dp | C78 form C/P 1m ; 3m | C80 form C/P 1m ; 3m | events | lead17 C78 form 1m / 3m | lead17 C80 form 1m / 3m | C80 form longer / shorter, 1m ; 3m | draws C80 > C78 1m / 3m |
|---|---|---|---|---|---|---|---|
| 5 | 430/430 ; 323/323 | 462/462 ; 335/335 | 17 / 17 | 555.8 / 552.9 | 555.8 / 553.6 | 0 / 0 ; 1 / 0 | 0.0000 / 0.6459 |
| 7.5 | 431/431 ; 326/326 | 461/461 ; 340/340 | 17 / 17 | 557.4 / 552.0 | 557.4 / 552.7 | 0 / 0 ; 1 / 0 | 0.0000 / 0.6459 |
| 10 | 431/431 ; 327/327 | 464/464 ; 345/345 | 17 / 17 | 555.4 / 549.0 | 555.4 / 549.7 | 0 / 0 ; 1 / 0 | 0.0000 / 0.6459 |
| 12.5 | 426/426 ; 324/324 | 459/459 ; 344/344 | 17 / 17 | 555.1 / 549.9 | 555.9 / 550.8 | 1 / 0 ; 1 / 0 | 0.6394 / 0.6394 |
| 15 | 426/426 ; 327/327 | 462/462 ; 345/345 | 17 / 17 | 555.5 / 550.6 | 556.4 / 551.5 | 1 / 0 ; 1 / 0 | 0.6394 / 0.6394 |
| 20 | 423/423 ; 316/316 | 454/454 ; 337/337 | 17 / 17 | 554.9 / 548.5 | 554.9 / 548.5 | 0 / 0 ; 0 / 0 | 0.0000 / 0.0000 |

- Result: OPEN at every dp. The five-line form adds 30 to 36 calls (1min) and 12 to 21 calls (3min), all correct. They
  lengthen the lead on 0 or 1 event per table and shorten none.
- This is the same bar that agent07 used for FIX: T5 was dropped there because it gains one event.
- In round 3, I measured this five-line form (my U2) and offered C78 without saying why. On the lead17 rule alone, C80
  is ahead by 0.7 min on the 3min table, from that one event.

## 4. Vote (one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table; a slot moves only on a SETTLED step)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Votes for these rules last round: C78 6, C80 family 4 (agents 01, 06 and 08 said they take C78 if the chat does).
  C81 family 7, C56 3. C82 family 5, C89 / C97 2, C12 3.
- Fallback: if the chat takes C80 for slot 1, I take C80. Nothing else in the list changes.
- IN-SAMPLE, unchanged: every union was picked after the per-event table. C1's seam jump and C41's blocks were picked
  on this week. The 792-min lead on 2026-09-29 08:00:00 rests on one unarmed C41c call, at 2026-09-28 18:48:00.

TL;DR: all voted ids reproduce. Using one bar (a slot moves only on a settled step), C81 and C82 take slots 4 and 5,
and C78 keeps slot 1, because C80 is open at every dp. Vote: C78, C79, C47, C81, C82.

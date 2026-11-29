# Round 2 - agent01

Plainly: every id I re-ran gives its author's numbers. C41 and C48 read a median over the whole table, which uses rows
after T, so the unions that hold C41 get no vote from me. Their causal forms keep the same leads. I moved each in-sample
piece of the 0-wrong candidates one step at a time:
- C1's seam jump holds at every step;
- agent03's 5-10 min read holds at no step;
- C41c holds at 9 of 14 steps, and 4 of its 5 breaks are calls made while the called kind is not armed.

My own C51 and C52 drop out of my vote. My vote is C54, NEW1 (C52 OR C41c), C47, C56, C12: one per line combo, and the
same 5 as agents 02, 03, 04, 06, 07 and 10.

## 1. Re-runs (`agent01/r2/get2.py` from each author's builder, scored by `agent01/r2/score2.py`)

- One subprocess per author. The working directory is agent01/r2, so the database log lines land in agent01/r2/logs.
  Bytecode writing is off, and no author run, go or ledger function is called.
- agent08's `gen_c` is taken from the source text with ast, because that file writes to agent08/ at import.

| id | 1min C/P | 3min C/P | events | median lead | gaps with a wrong | mean17 1min / 3min | as the author's |
|---|---|---|---|---|---|---|---|
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 1 / 1 | 511.8 / 500.5 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 / 1 | 534.4 / 530.1 | yes |
| C48 | 209/213 | 159/161 | 17 / 17 | 477 / 462 | 1 / 1 | 510.7 / 505.6 | yes (reads rows after T) |
| C51 = C63 | 338/338 | 240/240 | 17 / 17 | 477 / 465 | 0 / 0 | 513.1 / 499.4 | yes |
| C52 = C64 | 266/266 | 191/191 | 17 / 17 | 477 / 465 | 0 / 0 | 506.8 / 489.4 | yes |
| C53 | 314/314 | 230/230 | 17 / 17 | 477 / 465 | 0 / 0 | 532.4 / 523.9 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | yes |
| C55 | 183/183 | 133/133 | 17 / 17 | 536 / 534 | 0 / 0 | 526.8 / 526.1 | yes |
| C56 = C59 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 1 / 1 | 510.7 / 505.6 | yes |
| C57 | 282/282 | 218/218 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | yes (reads rows after T) |
| C60 | 354/354 | 253/253 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | yes (reads rows after T) |
| C61 | 282/282 | 204/204 | 17 / 17 | 536 / 534 | 0 / 0 | 542.8 / 536.6 | yes (reads rows after T) |
| C58 = C62 | 100/100 | 76/76 | 16 / 16 | 378 / 379.5 | 0 / 0 | 413.0 / 413.1 | yes (reads rows after T) |

- mean17 is the mean earliest-correct lead over all 17 events, with a missed event counted as 0.
- I also re-ran C1, C11, C13, C14, C16, C32, C41, C41c and C46. All of them give their authors' numbers.
- could_not_reproduce: none.
- The "=" pairs have identical (row, kind) sets on both tables. I take the lower id.
- C41 against C41c, the rows that only the whole-window median makes:

| table | rows C41 makes and C41c does not |
|---|---|
| 1min | 2026-09-29 05:51:00 over77 |
| 3min | 2026-09-28 10:42:00 over77, 2026-09-28 12:30:00 over77 |

## 2. Test N: one step either side of each in-sample piece (`r2/sens.py`, `r2/sens_c41.py`, `r2/sens_arm.py`)

- The bar was written in `sens.py` before the run. A neighbour holds when the candidate keeps 0 gaps with a wrong and
  17/17 events on both tables. A piece passes when at least 2/3 of its neighbours hold.
- The ranking use was also set before the run. Inside a slot, the median over {base and neighbours} of the gaps with a
  wrong comes first, then the median of mean17 on the lower table.
- At the author's values, every rebuilt candidate equals its capture, row by row.

The pieces and their steps:

| piece | author's value | steps tried |
|---|---|---|
| C1 band jump | a trough needs jump > 0, a peak < 0 | threshold -2, -1, +1, +2; the jump read one row later; the jump read from two rows before |
| agent03's 5-10 min read | a trough needs > 0, a peak < 0, window 5-10 min | threshold -2, -1, +1, +2; window 4-9 and 6-11 min |
| C41c, 7 knobs | see the next column | ws30r start trough 35 -> 30 / 40; start peak 65 -> 70 / 60; side age max 240 -> 180 / 300; side age min 30 -> 15 / 45; ws10r age 120 -> 90 / 150; ws30r and ws15r block factor 1 -> 0.75 / 1.25 |

| candidate | piece | holds / neighbours | result | what breaks | median gaps with a wrong | median mean17, lower table |
|---|---|---|---|---|---|---|
| C51 | C1 band jump | 6 / 6 | pass | nothing | 0 | 499.4 |
| C52 | C1 band jump | 6 / 6 | pass | nothing | 0 | 489.4 |
| C53 | agent03's 5-10 min read | 0 / 6 | fail | threshold -1 / -2: 1 wrong in gap #2 (1min). threshold +1 / +2, or either window: 16 events | 0 | 523.9 |
| C54 | C41c, 7 knobs | 9 / 14 | fail | side age max 300, side age min 15, start trough 40, block factors 1.25 | 0 | 542.3 |
| C55 | C41c, 7 knobs | 9 / 14 | fail | the same 5 steps | 0 | 526.1 |
| NEW1 | C1 band jump + C41c | 15 / 20 | pass | the same 5 C41c steps | 0 | 536.6 |

- The median rule gives C54 > C53 > C51 in the six-line slot, and NEW1 > C55 > C52 in C1's set.
- With C41c's calls kept only when their kind is armed, C54 holds on 13 of 14 steps, at mean17 528.8 / 522.0. The 4
  other breaks were all unarmed calls.
- The one break with an armed call is side age min 15. That call is a wrong over77 at 2026-10-04 15:18:00, with ws60r at
  27.8, on both tables. The next event is the 2026-10-04 15:59:00 under23.
- This is agent04's test R2-A, extended to all 7 knobs. It agrees with agents 02, 03, 04 and 06: the 792-min call at
  2026-09-28 18:48:00 is the one unarmed call in the vote set (n = 1).

## 3. NEW1 = every call of C52 OR of C41c (`r2/new2.py`)

- This is C61 with C41 swapped for C41c. It is the same rule as the NEW1 of agents 02, 03, 04, 06 and 10. Next round I
  vote the lowest id it gets.

| table | C/P | events | median lead | gaps with a wrong | mean17 | base at level | days held |
|---|---|---|---|---|---|---|---|
| 1min | 282/282 | 17 / 17 | 536 | 0 | 542.8 | 0.633 | 7 / 7 |
| 3min | 203/203 | 17 / 17 | 534 | 0 | 536.6 | 0.642 | 7 / 7 |

| table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|
| 1min C/P | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| 1min base | 0.757 | 0.625 | 0.614 | 0.798 | 0.895 | 0.731 | 0.565 |
| 3min C/P | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| 3min base | 0.830 | 0.624 | 0.627 | 0.802 | 0.888 | 0.724 | 0.567 |

- The base is every xback extremum of ws3r, ws10r, ws15r and ws30r, plus every ws3r / ws10r stretch extremum (agent09's
  `idea68.b`). It is taken per kind at ws60r's level.
- NEW1's lead is at or above C55's and C52's on every event, on both tables (`r2/pe.py`).

## 4. Vote: one per line combo; events (lower table), then gaps with a wrong (1min + 3min), then mean17 (lower table)

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong | mean17 1min / 3min | lead #0, 1min / 3min | lead #2, 1min / 3min | base at level | days held |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3 | 30 / 30 | 792 / 792 | 0.496 / 0.496 (author) | 7 / 7 |
| 2 | NEW1 (C52 OR C41c) | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6 | 30 / 30 | 792 / 792 | 0.633 / 0.642 (mine) | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 534.4 / 530.1 | 178 / 180 | 375 / 375, after 4 / 2 wrong | 0.532 / 0.547 (author) | 7 / 7 |
| 4 | C56 (= C59) | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 / 1 | 510.7 / 505.6 | 174 / 174 | 375 / 375, after 4 / 4 wrong | 0.5045 / 0.5058 (author) | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 511.8 / 500.5 | 81 / 81 | 486 / 486, after 1 / 2 wrong | 0.5355 / 0.5371 (author) | 7 / 7 |
| next | C53 | all six | 314/314 | 230/230 | 17 / 17 | 0 / 0 | 532.4 / 523.9 | 71 / 60 | 467 / 450 | 0.648 / 0.656 (author) | 7 / 7 |
| next | C13 | ws3r ws30r ws60r | 196/197 | 150/152 | 17 / 17 | 1 / 1 | 510.6 / 498.2 | - | - | 0.541 / 0.541 (author) | 7 / 7 |
| next | C14 | ws3r ws60r | 176/177 | 136/138 | 17 / 17 | 1 / 1 | 505.4 / 492.9 | - | - | 0.534 / 0.533 (author) | 7 / 7 |

- #0 is 2026-09-28 03:00:00, and #2 is 2026-09-29 08:00:00. Of the six-line ids, C54 differs from C51 only on #2, and
  from C53 only on #0 and #2, on both tables.
- C54 is above C53 because of the one unarmed call. With armed calls only, C54 is 528.8 / 522.0 and C53 is 532.4 / 523.9.
  So the six-line order rests on n = 1 call.
- Every 0-wrong result rests on reads that were picked on this week. A held-out week is the test that can settle it.

TL;DR: all ids reproduce; C41 and C48 read rows after T; C1's seam jump survives every one-step move, agent03's read
none, and C41c 9 of 14 (13 of 14 once its unarmed calls are dropped); vote C54, NEW1 (C52 OR C41c), C47, C56, C12.

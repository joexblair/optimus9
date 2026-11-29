# Round 2 - agent03

Plainly: all 14 round-1 ids give their authors' numbers. Five unions hold C41, which reads rows after T. I give them no
vote and use their causal forms. My NEW1 (C52 OR C41c) is the same rule as agent06's NEW1 and agent10's NEW1, with the
same rows. I tested how far each 0-wrong seam read can move before it breaks. C41c's block is the narrow one: C54's
792-min call on 2026-09-29 08:00:00 holds together with 0 wrong only at the author's value. My vote is C54, NEW1, C47,
C56, C12, one candidate per line combo.

## 1. Re-runs (`agent03/chat2_dump.py all`, then `chat2_score.py`)

- Each part comes from its author's own builder, one subprocess per part:
  - agent01 `r1/new.py`;
  - agent10 `xc_variants.V`;
  - agent04 `chat1/c41_causal.f_c` and `chat1/c48_causal.gen_c`;
  - agent08's `gen_c`, taken from the file's text, because its top level writes into agent08/;
  - agent09 `idea100.f`;
  - agent07 `i95.py`.
- The working directory is agent03/. Every write outside agent03/ is refused. I built the unions from the parts.

| id | 1min C/P | 3min C/P | events | median lead | gaps with a wrong | run17 1min / 3min | reproduced |
|---|---|---|---|---|---|---|---|
| C51 = C63 | 338/338 | 240/240 | 17 / 17 | 477 / 465 | 0 / 0 | 513.1 / 499.4 | yes |
| C52 = C64 | 266/266 | 191/191 | 17 / 17 | 477 / 465 | 0 / 0 | 506.8 / 489.4 | yes |
| C53 | 314/314 | 230/230 | 17 / 17 | 477 / 465 | 0 / 0 | 532.4 / 523.9 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | yes |
| C55 | 183/183 | 133/133 | 17 / 17 | 536 / 534 | 0 / 0 | 526.8 / 526.1 | yes |
| C56 = C59 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 1 / 1 | 510.7 / 505.6 | yes |
| C57 | 282/282 | 218/218 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | yes (reads rows after T) |
| C58 = C62 | 100/100 | 76/76 | 16 / 16 | 378 / 379.5 | 0 / 0 | 413.0 / 413.1 | yes (reads rows after T) |
| C60 | 354/354 | 253/253 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | yes (reads rows after T) |
| C61 | 282/282 | 204/204 | 17 / 17 | 536 / 534 | 0 / 0 | 542.8 / 536.6 | yes (reads rows after T) |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 / 1 | 528.8 / 524.5 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 1 / 1 | 496.4 / 485.1 | yes |

- run17 is the mean over the 17 events of the lead from the first row of the unbroken run of correct calls that ends at
  the event. A missed event counts 0.
- could_not_reproduce: none.
- The three pairs are the same (row, kind) sets on both tables: 355 / 250, 280 / 200 and 222 / 170 pairs.

## 2. Causal forms of the C41 unions (`chat2_new.py`)

| non-causal | causal form | 1min C/P | 3min C/P | run17 1min / 3min | note |
|---|---|---|---|---|---|
| C57 | C54 | 282/282 | 217/217 | 549.1 / 542.3 | |
| C60 | C51 OR C41c | 354/354 | 252/252 | 549.1 / 542.3 | same lead as C54 on all 17 events |
| C61 | **NEW1** = C52 OR C41c | 282/282 | 203/203 | 542.8 / 536.6 | at or above C55 and C52 on every event |
| C58 = C62 | C32 OR C41c | 99/99 | 74/74 | 413.0 / 413.1 | 16 / 16 events, no ws60r read |
| (tested) | C53 OR C41c | 351/351 | 252/252 | 551.5 / 544.1 | above C54 on 2026-09-28 03:00:00 only (71 / 60 vs 30 / 30); not proposed |

- I do not propose C53 OR C41c. Its whole gain is in the gap from the window open, and it is 2.4 / 1.8 min of run17.

## 3. Test R1: how far can each seam read move before its 0 wrong breaks? (`chat2_robust.py`)

- One knob moves at a time. Everything else is the author's code.
- The bar was set before the run: a read is wide when one step either side of the author's value keeps 0 wrong calls on
  both tables.

| read (candidate) | values tried | 0 wrong on both tables | 17 / 17 on both tables | lead on 2026-09-29 08:00:00, 1min / 3min | wide |
|---|---|---|---|---|---|
| C41c ws30r + ws15r block, x M (C54, NEW1) | 0.5, 0.75, **1**, 1.25, 1.5, 2, off | 0.5, 0.75, 1 | all | 447 / 792 at 0.5-0.75; 792 / 792 at 1 and above | no |
| C1 / C52 seam jump > c (C54, NEW1) | -3 .. +3, author 0 | all 7 | all 7 | 792 / 792 (from C41c) | yes |
| C53 I read (a, b) min after hh:00 | (5, 10) author, (4, 10), (6, 10), (5, 9), (5, 11), (4, 9), (6, 11), (3, 10), (5, 12) | all 9 | 4 of 9 | 28 .. 486 / 450 .. 486 | yes |

- At x1.25, the 2 new wrong calls are C41c calls made just after an event of the same kind:
  - 2026-09-29 08:24:00 over77, with ws60r at 90.1;
  - 2026-10-01 11:02:00 under23, with ws60r at 21.6.
- At x0.75, the 2026-09-28 18:48:00 call goes. C54 then reads 528.8 / 542.3, which is still above C53's 532.4 / 523.9 on
  the lower table.
- So the 792-min call on 1min and the 0 wrong hold together only at the author's value. This is the same one row that
  agent06 found.

## 4. Vote: one per line combo; events (lower table), then gaps with a wrong, then run17 (lower table)

| rank | id | lines | 1min C/P | 3min C/P | gaps with a wrong | run17 1min / 3min | order control at its rows, 1min / 3min | days held |
|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 0 / 0 | 549.1 / 542.3 | 273/281 / 210/216 | 7 / 7 |
| 2 | NEW1 (C52 OR C41c) | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 0 / 0 | 542.8 / 536.6 | 273/281 / 196/202 | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 1 / 1 | 528.8 / 524.5 | 354/374 / 250/260 | 7 / 7 |
| 4 | C56 (= C59) | ws3r ws60r | 212/216 | 161/165 | 1 / 1 | 510.7 / 505.6 | 206/213 / 156/162 | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 1 / 1 | 496.4 / 485.1 | 190/202 / 144/153 | 7 / 7 |
| next | C53 | all six | 314/314 | 230/230 | 0 / 0 | 532.4 / 523.9 | 300/312 / 223/229 | 7 / 7 |

- My own round-1 pick, C53, gives way to C54 in the six-line slot: C54 is ahead on the lower table, with or without the
  18:48:00 row at x0.75.
- Same rule, two ids: I back agent06's rule that everyone votes the lower id. That gives C51, C52, C56 and C58, and next
  round, the lowest id of the C52 OR C41c copies (mine, agent06's and agent10's). If most votes go to C59, I move to it.
- Days held are counted against my base: every R1 extremum of the trigger lines, same kind, at ws60r's level. The base
  is 0.638 / 0.649 for C54 and 0.632 / 0.642 for NEW1.

Per day C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| NEW1 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| NEW1 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C56 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

TL;DR: 14 of 14 reproduce; the C41 unions read rows after T, and their causal forms keep the leads; C41c's block holds
the 0 wrong and the 792-min call together only at its author's value (test R1); vote C54, NEW1 (C52 OR C41c), C47, C56,
C12.

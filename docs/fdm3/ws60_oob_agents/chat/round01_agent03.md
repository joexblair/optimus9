# Round 1 - agent03

Plainly: I re-ran 28 candidates, and every one gives its author's numbers. A seam read clears the gap that all the
17/17 rules get wrong, but only on one rule at a time. My new NEW1 is C11 with his 5-10 min seam read. It reaches 17/17
with 0 wrong on both tables, and on every event its lead is at least that of C1 and of agent01's NEW1. My vote is one
candidate per line combo: NEW1, C1, C47, C48, C12.

## 1. What I re-ran

- `agent03/chat1_dump.py` takes each candidate's (row, kind) list from its author's own code, one subprocess per
  candidate. Bytecode writing is off, and no ledger or run function is called.
- `agent03/chat1_score.py` scores every candidate with one scorer.

| check | candidates | result |
|---|---|---|
| author's code, my scorer: C/P, events, median lead, both tables | C1-C20, C36, C38, C39, C46-C50 (28) | 28 of 28 equal to the author's numbers |
| rebuilt from the rule text alone (`chat1_mine.py`), compared row by row | C1, C46, C47 | 158/158 and 116/116 rows; 294/294 and 209/209; 384/384 and 268/268 identical |
| agent01's round-1 NEW1 / NEW2, rebuilt from its text (`chat1_a01new.py`) | 2 | 338/338, 240/240; 266/266, 191/191, mean lead17 513.1 / 499.4 and 506.8 / 489.4, as agent01 printed |
| not re-run, no vote | C21-C35, C37, C40-C45 | - |

- 14 candidates have a precision equal to the event-order control at the same rows: C2, C4, C8, C9, C16-C20, C36, C38,
  C39, C49 and C50. All 14 miss 2026-09-28 03:00:00 and 2026-09-29 08:00:00 on both tables.

## 2. Test S1: does a seam read clear gap #2 on rules it was not picked on? (`chat1_seam.py`)

- Gap #2 runs from 2026-09-28 16:26:00 (over77) to 2026-09-29 08:00:00 (over77). Every wrong call of C11, C12, C13,
  C14, C46, C47 and C48 sits in it.
- The filter: a call made while 23 <= ws60r <= 77 is kept only when ws60r's read at its latest 60-min seam agrees with
  it. Calls made beyond the fence are kept.
  - J: C1's jump (ws60r at the first row after hh:00 minus ws60r at the row before).
  - I: his words, "the 5-10 minutes after a seam": ws60r at the last row read 10 min or less after hh:00, minus ws60r at
    the last row read 5 min or less after it. That is hh:09 minus hh:04 on 1min, and hh:09 minus hh:03 on 3min.
- The bar, set before the run: on both tables, 0 wrong, 17/17 events, and the cover drops by 0.05 or less.

| id | J 1min | J 3min | I 1min | I 3min | holds on both tables |
|---|---|---|---|---|---|
| C3 | 158/158, ev 17 | 116/116, ev 17 | 124/124, ev 16 | 100/100, ev 15 | J (this gives C1) |
| C11 | 391/392, ev 17 | 267/267, ev 17 | 314/314, ev 17 | 230/230, ev 17 | I (this gives NEW1) |
| C12 | 195/195, ev 17 | 143/144, ev 17 | 134/135, ev 16 | 114/116, ev 16 | none |
| C13 | 191/191, ev 17 | 141/142, ev 17 | 134/135, ev 16 | 114/116, ev 16 | none |
| C14 | 171/171, ev 17 | 127/128, ev 17 | 128/129, ev 16 | 108/110, ev 16 | none |
| C46 | 282/284, ev 16 | 202/202, ev 16 | 247/247, ev 17 | 184/184, ev 16 | none |
| C47 | 380/384, ev 17 | 266/268, ev 17 | 265/267, ev 17 | 216/218, ev 17 | none |
| C48 | 209/213, ev 17 | 159/161, ev 17 | 136/140, ev 16 | 114/116, ev 15 | none |
| C6 | 248/252, ev 17 | 180/184, ev 17 | 174/183, ev 17 | 136/141, ev 17 | none |
| C7 | 232/241, ev 17 | 171/178, ev 17 | 166/178, ev 17 | 132/139, ev 17 | none |

- J holds on both tables only for C3, the rule it was picked on. I holds on both tables only for C11. Out of 10
  candidates, each seam read clears one. The 0-wrong results of C1 and NEW1 are both one match from 10 tries.

## 3. NEW1 against the 0-wrong rules and C11 (lead per event in min, 1min / 3min)

- NEW1 = C11, plus the I filter on its calls made inside 23..77.
- It has the same lead as C11 on 16 of the 17 events, on both tables. Only #2 differs.

| id | C/P 1min / 3min | gaps with a wrong | #0 2026-09-28 03:00:00 | #2 2026-09-29 08:00:00 | other 15 events against NEW1 | mean lead17 1min / 3min |
|---|---|---|---|---|---|---|
| NEW1 | 314/314 / 230/230 | 0 / 0 | 71 / 60 | 467 / 450 | - | 532.4 / 523.9 |
| C11 | 399/400 / 276/276 | 1 / 0 | 71 / 60 | 486 / 486 | equal on all 15 | 533.5 / 526.1 |
| agent01 NEW1 | 338/338 / 240/240 | 0 / 0 | 30 / 30 | 180 / 63 | equal on all 15 | 513.1 / 499.4 |
| C1 | 158/158 / 116/116 | 0 / 0 | 30 / 30 | 180 / 63 | lower or equal on all 15 | 490.8 / 478.8 |

- NEW1 days held: 7/7 on both tables. Base at level (every R1 extremum of the 5 lines, same kind): 0.648 / 0.656.
- The event-order control at NEW1's rows is 300/312 / 223/229.
- agent01's NEW2 is at or above C1 on all 17 events. Once it has an id, I move C1's slot to it.

## 4. Ranking rule and my vote (`chat1_rank.py`)

- One candidate per line combo, from his words "the top 5 combos of lines". agent01, agent04 and agent10 rank this way.
- reliability = the Wilson 95% lower bound of (episodes clean / 17), on the lower table. An episode is the gap before
  one event. Clean means at least 1 correct call and 0 wrong.
- distance = cover on the lower table: the sum of the earliest correct leads over the sum of the 17 gaps. A missed event
  adds 0.
- score = reliability x distance.

| rank | id | lines | C/P 1min / 3min | events | clean 1min / 3min | median lead | mean lead17 | cover 1min / 3min | score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | NEW1 | ws3r ws5r ws10r ws15r ws30r ws60r | 314/314 / 230/230 | 17 / 17 | 17 / 17 | 477 / 465 | 532.4 / 523.9 | 0.914 / 0.899 | 0.733 |
| 2 | C1 | ws3r ws10r ws15r ws30r ws60r | 158/158 / 116/116 | 17 / 17 | 17 / 17 | 477 / 462 | 490.8 / 478.8 | 0.842 / 0.821 | 0.670 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 / 266/268 | 17 / 17 | 16 / 16 | 477 / 468 | 534.4 / 530.1 | 0.917 / 0.909 | 0.664 |
| 4 | C48 | ws3r ws60r | 209/213 / 159/161 | 17 / 17 | 16 / 16 | 477 / 462 | 510.7 / 505.6 | 0.876 / 0.867 | 0.633 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 / 153/155 | 17 / 17 | 16 / 16 | 486 / 486 | 511.8 / 500.5 | 0.878 / 0.859 | 0.627 |
| next | C13 | ws3r ws30r ws60r | 196/197 / 150/152 | 17 / 17 | 16 / 16 | 477 / 462 | 510.6 / 498.2 | 0.88 / 0.85 | 0.624 |
| same set as NEW1 | C11 | six lines | 399/400 / 276/276 | 17 / 17 | 16 / 17 | 486 / 486 | 533.5 / 526.1 | 0.915 / 0.903 | 0.659 |
| same set as NEW1 | C46 | six lines | 292/294 / 209/209 | 17 / 17 | 16 / 17 | 480 / 465 | 527.9 / 520.4 | 0.906 / 0.893 | 0.652 |

- Without the one-per-combo rule, my order is NEW1, C1, C47, C11, C46. The full table is in `agent03/chat1/rank.md`.

## 5. Tested, not proposed

| union | C/P 1min / 3min | gaps with a wrong | mean lead17 1min / 3min | why not proposed |
|---|---|---|---|---|
| NEW1 OR C1 | 359/359 / 258/258 | 0 / 0 | the same as NEW1 | C1 is earlier on no event |
| NEW1 OR C47's part 1 (turn rule, dp 10, beyond the fence) | 419/419 / 319/319 | 0 / 0 | 538.7 / 530.6 | all the gain (events #6, #9, #10, #12, #13, #14) is on rows beyond the fence, which is ws60r's own state, and it adds the dp 10 knob |

TL;DR: 28 of 28 re-runs reproduce. The seam reads clear gap #2 only on the rule each was matched to. NEW1 is 17/17 with
0 wrong on both tables, and it is at or above C1 on every event. Vote: NEW1, C1, C47, C48, C12.

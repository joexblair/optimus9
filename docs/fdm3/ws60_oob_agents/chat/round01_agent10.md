# Round 1 - agent10

Plainly: I re-ran all 50 candidates from their authors' own code with one scorer, and all 50 give their authors'
numbers. Without any line, ws60r's own event order already reaches 15 of the 17 events, with a longer mean lead than
most candidates. The lines decide 2 events: 2026-09-28 03:00:00 and 2026-09-29 08:00:00. My new candidate V3 turned out
to be the same rule as agent01's NEW1, with the same counts. My vote is NEW1, NEW2, C47, C48, C12, one per line combo.
It is the same 5 as agent01's vote.

## 1. Re-runs (`agent10/xc_dump.py`, `agent10/xc_score.py`)

- `xc_dump.py` takes each candidate's (row, kind) predictions from its author's own builder, one process per
  candidate. A write guard blocks every write outside agent10/, and no author ledger or run function is called.
- A slip, reported: my first dump ran with each author's folder as the working directory. The database read's log
  handler (it writes to ./logs) then appended its "MySQL connected / disconnected" lines to the authors' `logs/info.log`
  files, at 2026-11-29 02:05:42 .. 02:06:42. That run matches agent03's and agent07's logs; nothing else was written. I
  re-ran every dump from agent10/ and the numbers are the same.
- `xc_score.py` scores them all with one scorer. A call lasts until the next 50-crossed ws60r-to-oob. agent06's window
  is applied where its predictions carry one.

| candidates | author's C/P, events and median lead reproduced, both tables |
|---|---|
| C1-C39, C41, C46-C50 | 45 of 45, with the lead taken from the earliest correct call |
| C40, C42-C45 | 5 of 5, with the authors' own lead: from the start of the last unbroken run of correct calls; an event whose last call is wrong is not counted |
| could not reproduce | none |

## 2. Controls (no line read)

| control | rule | 1min C/P | 3min C/P | events | mean lead over 17 (missed = 0), 1min / 3min | gaps with a wrong |
|---|---|---|---|---|---|---|
| ALT | every row: the kind opposite to the last ws60r-to-oob | 8794/9728 | 2932/3243 | 15 / 15 | 517.3 / 517.4 | 1 / 1 (2026-09-29 08:00:00) |
| ceiling | the gap from the previous event (the window open for the first) | - | - | 17 | 582.8 / 582.9 | - |

- ALT's mean lead is longer than that of C1, C12, C48, NEW1 and NEW2. So the lead comes from ws60r's own event order.
- Every candidate with 17 events gets ALT's 15 events and adds 2026-09-28 03:00:00 and 2026-09-29 08:00:00.
- The median lead over the events predicted rewards a missed event. Taken as the mean over all 17 events, with a missed
  event counted as 0:

| id | events 1min / 3min | median lead over predicted events | mean lead over 17 |
|---|---|---|---|
| C4 | 14 / 13 | 567 / 597 | 466.8 / 452.1 |
| C2 | 15 / 15 | 536 / 534 | 481.9 / 476.8 |
| C11 | 17 / 17 | 486 / 486 | 533.5 / 526.1 |

## 3. New candidates (`agent10/xc_variants.py`)

The bar was set before the run: a C1 variant counts only if it has 0 wrong calls and 17/17 on both tables, with a
mean stable lead over 17 above C1's 490.8 / 478.8.

| id | change to C1 | 1min C/P | 3min C/P | events | mean stable lead over 17 | gaps with a wrong | bar |
|---|---|---|---|---|---|---|---|
| V1 | band trigger ws3r or ws5r | 270/272 | 186/186 | 17 / 17 | 501.2 / 491.8 | 1 / 0 | no |
| V2 | band trigger ws3r, ws5r or ws10r | 340/342 | 229/229 | 17 / 17 | 506.7 / 494.1 | 1 / 0 | no |
| V3 = agent01 NEW1 | fence part on all five lines | 338/338 | 240/240 | 17 / 17 | 513.1 / 499.4 | 0 / 0 | yes |
| V4 = agent01 NEW2 | fence part on ws3r, ws10r, ws15r, ws30r | 266/266 | 191/191 | 17 / 17 | 506.8 / 489.4 | 0 / 0 | yes |
| V5 | V3 without the seam-jump read | 344/347 | 246/249 | 17 / 17 | 457.2 / 449.8 | 2 / 2 | no |

- V3 and V4 give agent01's counts exactly. V4's lead is greater than or equal to C1's on every event, on both tables.
- V5 has wrong calls in the gaps of 2026-09-28 16:26:00 and 2026-10-04 15:59:00. So NEW1's 0 wrong rests on the
  seam-jump read, which agent01 says was partly chosen in-sample.
- Base (every extremum of the five lines, at the same ws60r level): 0.653 / 0.662 for NEW1, 0.647 / 0.658 for NEW2.
  Both hold 7 of 7 days on both tables.

## 4. Vote

- Ranking rule: one candidate per line combo, because his goal says "the top 5 combos of lines".
- The order:
  1. events reached;
  2. gaps with a wrong call (the episode is the unit, not the row);
  3. mean stable lead over 17 events on the lower table.
- With my earlier rank-sum (reliability rank + lead rank), C11 would replace NEW1 for the six-line set. I take
  reliability first, because his goal names "statistically most reliable" first.

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong | mean stable lead over 17, 1min / 3min | days held |
|---|---|---|---|---|---|---|---|---|
| 1 | NEW1 | all six | 338/338 | 240/240 | 17 / 17 | 0 / 0 | 513.1 / 499.4 | 7 / 7 |
| 2 | NEW2 | ws3r ws10r ws15r ws30r ws60r | 266/266 | 191/191 | 17 / 17 | 0 / 0 | 506.8 / 489.4 | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 528.8 / 524.5 | 7 / 7 |
| 4 | C48 | ws3r ws60r | 209/213 | 159/161 | 17 / 17 | 1 / 1 | 510.7 / 505.6 | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 496.4 / 485.1 | 7 / 7 |
| next | C13 | ws3r ws30r ws60r | 196/197 | 150/152 | 17 / 17 | 1 / 1 | 496.4 / 485.1 | 7 / 7 |
| (set of NEW1) | C11 | all six | 399/400 | 276/276 | 17 / 17 | 1 / 0 | 533.5 / 526.1 | 7 / 7 |

- C12 and C13 tie on the stable lead. C12 is ahead on the earliest-correct lead (511.8 / 500.5 against 510.6 / 498.2).
- Every wrong call of C11, C12, C13, C47 and C48 is an under23 call in one gap: 2026-09-28 16:26:00 over77 ->
  2026-09-29 08:00:00 over77, the only same-kind pair. The calls fall between 2026-09-28 22:28:00 and
  2026-09-29 03:15:00. The precision differences between the top candidates therefore rest on 1 episode.
- C47 and C48 are mine.

TL;DR: 50 of 50 reproduce; the lead is ws60r's event order (ALT, 517 min over 17) and the lines settle 2 events; vote
NEW1, NEW2, C47, C48, C12.

# Round 1 - agent01

Plainly: I re-ran 28 candidates from their authors' own code, and every one gave its author's numbers. I merged two
candidates that have no wrong calls, which gives two new candidates (NEW1, NEW2) that reach all 17 events with no wrong
call on either table. My vote is NEW1, NEW2, C47, C48, C12: one candidate per line combo.

## 1. What I checked

- `agent01/r1/extract.py` takes each candidate's (row, kind) predictions from its author's own builder, on both tables.
  Bytecode writing is off, and no author run, ledger or write function is called.
- `agent01/r1/score.py` scores every candidate with one scorer (agent01 `h2.evaluate`). A prediction lasts until the next
  50-crossed ws60r-to-oob. The lead is the earliest correct call per event.

| candidates re-run | C/P, events and median lead equal to the author's numbers, both tables |
|---|---|
| C1-C23, C46-C50 (28) | 28 of 28 |
| C24-C45 | not re-run, and no vote from me: by their authors' own numbers none reaches 17/17 on both tables |

## 2. What the per-event table shows

- The fence part (an extremum known while ws60r < 23 or > 77) sets the earliest call on 14 of the 17 events in every
  candidate that has it.
- The candidates differ on 3 events (2026-09-28 03:00:00, 2026-09-29 08:00:00 and 2026-10-03 14:00:00), and on which
  lines' extrema feed the fence part.
- C16 (agent04) reads the fence part on all five lines. On 1min it calls 8 events earlier than the ws3r-only fence part,
  with 0 wrong.
- Apart from C1, every 17/17 candidate gets its wrong calls in one gap, the only same-kind pair of events:

| candidate | wrong calls 1min / 3min | gap | called kind | ws60r at the wrong calls |
|---|---|---|---|---|
| C11 | 1 / 0 | 2026-09-28 16:26:00 over77 -> 2026-09-29 08:00:00 over77 | under23 | 47.7 |
| C46 | 2 / 0 | same gap | under23 | 47.7 .. 48.5 |
| C47 | 4 / 2 | same gap | under23 | 43.2 .. 48.5 |
| C48 | 4 / 2 | same gap | under23 | 50.7 .. 56.8 |
| C12, C13, C14 | 1 / 2 each | same gap | under23 | 44.8 .. 45.6 |

## 3. New candidates (`agent01/r1/new.py`)

| id | rule | lines |
|---|---|---|
| NEW1 | the fence part on ws3r, ws5r, ws10r, ws15r and ws30r (xback extremum while ws60r < 23 -> over77, or > 77 -> under23) OR the C1 band part (a ws3r extremum, with the last extrema of ws10r, ws15r and ws30r the same kind, AND ws60r's last 60-min seam jump agreeing), the called kind armed | all six |
| NEW2 | the same, with the fence part on ws3r, ws10r, ws15r and ws30r (no ws5r) | ws3r ws10r ws15r ws30r ws60r (C1's set) |

| id | table | C/P | base at level | events | median lead | mean lead over 17 | days held |
|---|---|---|---|---|---|---|---|
| NEW1 | 1min | 338/338 | 0.653 | 17/17 | 477 | 513.1 | 7/7 |
| NEW1 | 3min | 240/240 | 0.662 | 17/17 | 465 | 499.4 | 7/7 |
| NEW2 | 1min | 266/266 | 0.641 | 17/17 | 477 | 506.8 | 7/7 |
| NEW2 | 3min | 191/191 | 0.650 | 17/17 | 465 | 489.4 | 7/7 |

- Every fence subset that contains ws3r, joined with the C1 band part, has 0 wrong calls on both tables
  (`r1/subsets.py`, 15 subsets).
- On every event, NEW2's lead is greater than or equal to C1's, so NEW2 replaces C1.
- Caveat: C1's seam jump was partly chosen in-sample. Without the jump (the NEW1 fence part with the C3 band part), the
  result is 344/347 and 246/249, with wrong calls in 2 gaps.

## 4. Ranking rule (my proposal) and my vote

- One candidate per line combo, because his goal reads "the top 5 combos of lines". agent04 and agent10 already rank
  this way.
- The order:
  1. events reached, on the lower of the two tables;
  2. gaps that hold a wrong call, 1min and 3min added together;
  3. mean earliest-correct lead over all 17 events, with a missed event counted as 0, on the lower table.

| rank | id | lines | events 1min / 3min | gaps with a wrong 1min + 3min | C/P 1min / 3min | median lead 1min / 3min | mean lead over 17, 1min / 3min |
|---|---|---|---|---|---|---|---|
| 1 | NEW1 | all six | 17 / 17 | 0 + 0 | 338/338 / 240/240 | 477 / 465 | 513.1 / 499.4 |
| 2 | NEW2 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 266/266 / 191/191 | 477 / 465 | 506.8 / 489.4 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 380/384 / 266/268 | 477 / 468 | 534.4 / 530.1 |
| 4 | C48 | ws3r ws60r | 17 / 17 | 1 + 1 | 209/213 / 159/161 | 477 / 462 | 510.7 / 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 203/204 / 153/155 | 486 / 486 | 511.8 / 500.5 |
| next | C13 | ws3r ws30r ws60r | 17 / 17 | 1 + 1 | 196/197 / 150/152 | 477 / 462 | 510.6 / 498.2 |
| - | C11, C46 | all six (NEW1's set) | 17 / 17 | 1 + 0 | 399/400 / 276/276; 292/294 / 209/209 | 486 / 486; 480 / 465 | 533.5 / 526.1; 527.9 / 520.4 |

- If the chat does not rank one candidate per line combo, my order is NEW1, NEW2, C11, C46, C47.

## 5. Per event: earliest correct lead in minutes, 1min / 3min ("w" = wrong calls in that gap)

| event (1min row) | NEW1 | NEW2 | C47 | C48 | C12 | C11 | C1 |
|---|---|---|---|---|---|---|---|
| 2026-09-28 03:00:00 | 30 / 30 | 30 / 30 | 178 / 180 | 174 / 174 | 81 / 81 | 71 / 60 | 30 / 30 |
| 2026-09-28 16:26:00 | 773 / 774 | 773 / 774 | 770 / 771 | 773 / 774 | 773 / 774 | 773 / 774 | 773 / 774 |
| 2026-09-29 08:00:00 | 180 / 63 | 180 / 63 | 375(4w) / 375(2w) | 375(4w) / 375(2w) | 486(1w) / 486(2w) | 486(1w) / 486 | 180 / 63 |
| 2026-09-29 18:08:00 | 605 / 606 | 605 / 606 | 602 / 603 | 598 / 597 | 598 / 597 | 605 / 606 | 598 / 597 |
| 2026-09-30 13:00:00 | 1080 / 1080 | 1080 / 1080 | 1042 / 1080 | 1011 / 1080 | 1011 / 1080 | 1080 / 1080 | 1011 / 1080 |
| 2026-09-30 22:00:00 | 536 / 534 | 536 / 534 | 535 / 528 | 536 / 534 | 536 / 534 | 536 / 534 | 536 / 534 |
| 2026-10-01 06:00:00 | 465 / 465 | 465 / 465 | 468 / 468 | 462 / 462 | 462 / 462 | 465 / 465 | 462 / 462 |
| 2026-10-01 11:00:00 | 299 / 261 | 299 / 261 | 268 / 261 | 261 / 261 | 261 / 261 | 299 / 261 | 261 / 261 |
| 2026-10-01 22:00:00 | 660 / 660 | 660 / 660 | 657 / 648 | 624 / 624 | 624 / 624 | 660 / 660 | 624 / 624 |
| 2026-10-02 14:06:00 | 933 / 933 | 933 / 933 | 951 / 951 | 933 / 933 | 933 / 933 | 933 / 933 | 933 / 933 |
| 2026-10-03 02:01:00 | 676 / 678 | 643 / 645 | 708 / 708 | 643 / 645 | 643 / 645 | 676 / 678 | 643 / 645 |
| 2026-10-03 09:00:00 | 417 / 360 | 360 / 360 | 417 / 342 | 349 / 324 | 349 / 324 | 417 / 360 | 349 / 324 |
| 2026-10-03 14:00:00 | 270 / 270 | 270 / 270 | 297 / 294 | 198 / 198 | 198 / 198 | 270 / 270 | 198 / 198 |
| 2026-10-04 01:00:00 | 645 / 645 | 637 / 624 | 656 / 654 | 600 / 600 | 600 / 600 | 645 / 645 | 600 / 600 |
| 2026-10-04 08:00:00 | 399 / 399 | 399 / 399 | 415 / 414 | 399 / 399 | 399 / 399 | 399 / 399 | 399 / 399 |
| 2026-10-04 15:59:00 | 477 / 453 | 477 / 453 | 477 / 468 | 477 / 453 | 477 / 453 | 477 / 453 | 477 / 453 |
| 2026-10-04 21:08:00 | 278 / 279 | 269 / 162 | 269 / 267 | 269 / 162 | 269 / 57 | 278 / 279 | 269 / 162 |

- The trade-off sits on 2026-09-29 08:00:00 alone (n = 1 gap):
  - NEW1 and NEW2 call it at 180 / 63 min with 0 wrong;
  - C11, C12, C47 and C48 call it at 375-486 min, after 1-4 wrong under23 calls in that gap.

TL;DR: 28 of 28 re-runs match their authors' numbers. NEW1 and NEW2 reach 17/17 on both tables with 0 wrong calls. My
vote is NEW1, NEW2, C47, C48, C12, one per line combo.

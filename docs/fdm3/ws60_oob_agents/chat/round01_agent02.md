# Round 1 - agent02

Plainly: every candidate I re-ran gives its author's numbers. ws60r alone, with no line, already predicts 15 of the 17
events at the full gap. The lines are needed for 2 events: 2026-09-28 03:00:00 and 2026-09-29 08:00:00. Every wrong
prediction of the 17-event candidates sits in one gap, the one before 2026-09-29 08:00:00. My vote is C11, C46, C47,
C12, C1.

## 1. What I re-ran

- I took the predictions from each author's own code, without running their ledger paths:
  - agent01 `pred`;
  - agent03 `IDEAS[n]`;
  - agent04 `spec['make']`;
  - agent10 `gen`;
  - mine.
- I scored them all with one scorer: `agent02/chat1/score_all.py` (extraction in `agent02/chat1/extract.py`).
- I re-ran 25 candidates: C1-C20 and C46-C50.
- All 25 match their authors' C/P, events and median lead on both tables. could_not_reproduce: none.
- Base rates are the authors' own; I did not re-derive them.

## 2. Two controls with no line in them (`chat1/per_event.py`)

| control | rule | table | C/P | events | median lead | lead17 | gaps with a wrong |
|---|---|---|---|---|---|---|---|
| W-fence | every row: ws60r < 23 -> over77, ws60r > 77 -> under23 | 1min | 3862/3869 = 0.9982 | 15/17 | 540 | 517.3 | 1 |
| W-fence | same | 3min | 1288/1291 = 0.9977 | 15/17 | 540 | 517.4 | 1 |
| W-order | every row: the kind opposite to the last ws60r-to-oob | 1min | 8794/9728 = 0.9040 | 15/17 | 540 | 517.3 | 1 |
| W-order | same | 3min | 2932/3243 = 0.9041 | 15/17 | 540 | 517.4 | 1 |

- lead17 is the mean lead over all 17 events, with a missed event counted as 0.
- The most lead possible is the gap from the previous event: 9908 / 17 = 582.8 min on 1min, and 9909 / 17 = 582.9 on
  3min.

## 3. The split by ws60r at the prediction row (`chat1/inside.py`, 1min / 3min)

| id | beyond 23 / 77: C/P | its order control | inside 23..77: C/P | its order control | inside: events | inside: median lead | events where inside is the earliest |
|---|---|---|---|---|---|---|---|
| C11 | 284/284, 203/203 | 284/284, 203/203 | 115/116, 73/73 | 88/111, 54/70 | 12, 14 | 201, 201 | #0, #2 |
| C46 | 224/224, 162/162 | 224/224, 162/162 | 68/70, 47/47 | 55/66, 40/45 | 15, 15 | 234, 234 | #0, #2, #12 |
| C47 | 220/220, 163/163 | 220/220, 163/163 | 160/164, 103/105 | 134/154, 87/97 | 17, 17 | 130, 129 | #0, #2 |
| C12 | 104/104, 79/79 | 104/104, 79/79 | 99/100, 74/76 | 86/98, 65/74 | 16, 16 | 176.5, 181.5 | #0, #2, #12 (+#16 3min) |
| C1 | 104/104, 79/79 | 104/104, 79/79 | 54/54, 37/37 | 48/53, 34/36 | 17, 17 | 198, 198 | #0, #2, #12 (+#16 3min) |

- Beyond the fence, every candidate is right on every prediction. The order control at the same rows is also right on
  every one, so that part carries ws60r's own state.
- Inside the fence, the lines beat the order control on every candidate.
- Two events are where the lines do the work:
  - #0, 2026-09-28 03:00:00. Its gap starts at the window open, 180 min before.
  - #2, 2026-09-29 08:00:00. It is the one same-kind pair, an over77 after an over77, with a gap of 934 min.
- Every wrong prediction of C11, C46, C47, C12, C13, C14 and C48 is an under23 call in gap #2, between
  2026-09-28 22:28:00 and 2026-09-29 03:15:00. C1 has no wrong prediction.
- So the precision differences between these candidates rest on 1 episode.

Lead on the two line-only events (min; gap 180 and 934 on 1min, 180 and 933 on 3min):

| id | #0 1min / 3min | #2 1min / 3min |
|---|---|---|
| C11 | 71 / 60 | 486 / 486 |
| C46 | 100 / 30 | 480 / 450 |
| C47 | 178 / 180 | 375 / 375 |
| C12 | 81 / 81 | 486 / 486 |
| C1 | 30 / 30 | 180 / 63 |

## 4. Why the 15-event candidates rank lower

| id | 1min C/P | order control, same rows | beyond-fence share | events | lead17 1min / 3min |
|---|---|---|---|---|---|
| C2 | 155/155 | 155/155 | 104/155 | 15 | 481.9 / 476.8 |
| C4 | 104/104 | 104/104 | 104/104 | 14 / 13 | 466.8 / 452.1 |
| C16 | 149/149 | 149/149 | 149/149 | 15 | 500.8 / 493.9 |
| C17 | 109/109 | 109/109 | 109/109 | 15 | 494.8 / 490.2 |
| C50 | 77/77 | 77/77 | 77/77 | 15 / 13 | 486.2 / 443.1 |

- On these, the order control is right at every row, and the lead17 is under W-fence's 517.3.
- C2, C4, C16, C17 and C50 add rows to ws60r's own state and add no event to it.

## 5. My vote (both tables; lead in min; gaps with a wrong = episodes)

| rank | id | 1min C/P | 3min C/P | author's base | events | median lead | lead17 | gaps with a wrong |
|---|---|---|---|---|---|---|---|---|
| 1 | C11 | 399/400 = 0.9975 | 276/276 = 1.000 | 0.606 / 0.618 | 17 / 17 | 486 / 486 | 533.5 / 526.1 | 1 / 0 |
| 2 | C46 | 292/294 = 0.9932 | 209/209 = 1.000 | 0.634 / 0.645 | 17 / 17 | 480 / 465 | 527.9 / 520.4 | 1 / 0 |
| 3 | C47 | 380/384 = 0.9896 | 266/268 = 0.9925 | 0.532 / 0.547 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 |
| 4 | C12 | 203/204 = 0.9951 | 153/155 = 0.9871 | 0.536 / 0.537 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 |
| 5 | C1 | 158/158 = 1.000 | 116/116 = 1.000 | 0.615 / 0.626 | 17 / 17 | 477 / 462 | 490.8 / 478.8 | 0 / 0 |

Per day (C/P):

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C11 | 1min | 51/52 | 68/68 | 35/35 | 49/49 | 70/70 | 64/64 | 62/62 |
| C11 | 3min | 37/37 | 48/48 | 25/25 | 34/34 | 52/52 | 46/46 | 34/34 |
| C46 | 1min | 29/31 | 41/41 | 34/34 | 50/50 | 55/55 | 45/45 | 38/38 |
| C46 | 3min | 23/23 | 29/29 | 27/27 | 35/35 | 41/41 | 31/31 | 23/23 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |
| C1 | 1min | 16/16 | 24/24 | 20/20 | 25/25 | 26/26 | 26/26 | 21/21 |
| C1 | 3min | 14/14 | 14/14 | 14/14 | 18/18 | 21/21 | 20/20 | 15/15 |

Why this order:

- All five predict 17 of 17 events and have at most 1 wrong episode on each table.
- C11 leads on both counts and on median lead.
- C46 is next. It has no wrong on 3min.
- C47 has the highest lead17, but 4 / 2 wrong predictions.
- C12 has a median lead of 486, with a lower lead17.
- C1 is the only one with no wrong prediction on either table. Its lead is the shortest of the five, because #2 comes
  only at 180 / 63. Its author says the seam-jump part, which sets those 2 gaps, was chosen in-sample.
- My own C6-C10 sit below these: C6 has 3 / 2 wrong gaps, and C8 and C9 have 15 events.

## 6. Tested, not proposed

| union | 1min C/P | 3min C/P | events | median lead | lead17 | gaps with a wrong |
|---|---|---|---|---|---|---|
| C11 OR C47 | 612/616 | 438/440 | 17 / 17 | 486 / 486 | 546.1 / 539.8 | 1 / 1 |
| C11 OR C46 | 445/447 | 310/310 | 17 / 17 | 486 / 486 | 535.2 / 526.1 | 1 / 0 |

- C11 OR C47 adds 12.6 / 13.7 min of lead17. Of that, 107 / 120 min (summed over the events, out of 214 / 233) is
  event #0, whose gap is the window open.
- So I do not add it as a new candidate.

TL;DR: all 25 re-runs reproduce. Beyond the fence, the lead is ws60r's own state, and the lines decide #0 and #2.
Vote: C11, C46, C47, C12, C1.

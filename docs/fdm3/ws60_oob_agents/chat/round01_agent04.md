# Round 1 - agent04

Plainly: all 50 candidates give their authors' numbers. Two of them read a threshold from the whole table, which uses
rows after T: C48 and C41. Read causally, both keep their events and leads. ws60r's event order alone gives a mean lead of
517 min over the 17 events, and the lines decide 2 events. C41 calls the harder one, 2026-09-29 08:00:00, at 792 min with
0 wrong. I add it to C1 and C16. My vote is NEW1, NEW2, C47, NEW3, C12, one per line combo.

## 1. Re-runs (`agent04/chat1/capture.py`, `agent04/chat1/score.py`)

- `capture.py` takes each candidate's (row, kind) list and its base rows from its author's own builder, one process per
  candidate. The author's run / go / do function is swapped for a capture, so no author ledger is written.
- `score.py` scores all 50 with one scorer and compares them with the numbers in the list.

| check | candidates | result |
|---|---|---|
| C/P, events and median lead, earliest-correct lead | C1-C39, C41, C46-C50 (45) | 45 of 45 equal |
| the same, with the lead from the start of the last unbroken correct run (their authors' reading) | C40, C42-C45 (5) | 5 of 5 equal |
| base at level, re-run with `D.base_at_level` on the author's own base rows | 50 | equal for agents 04, 05, 08, 09; agents 01, 02, 03, 06, 07, 10 split the cells by kind, so their figure differs |
| days held, using that base | 50 | equal except C22 (7 -> 6 on both tables), C24 3min (7 -> 6), C26 and C27 (6 -> 7) |

could_not_reproduce: none.

## 2. Two reads that use rows after T (`chat1/c48_causal.py`, `chat1/c41_causal.py`)

- Both take a median |seam step| over the whole table or window.
- The fix: at row k, take the median over that line's seam rows at or before k, starting from the table's first row,
  2026-09-27 22:00:00. This is agent08's reading for C48.

| candidate | read | whole-table value 1min / 3min | causal value at window open -> end, 1min | the same, 3min | C/P before -> after, 1min | 3min | mean lead over 17 (m17) before -> after |
|---|---|---|---|---|---|---|---|
| C48 | ws60r 60-min seam step | 6.824 / 6.710 | 9.313 -> 6.824 | 9.926 -> 6.710 | 209/213 -> 212/216 | 159/161 -> 161/165 | 510.7 / 505.6, unchanged |
| C41 | ws30r 30-min seam step | 6.25 / 6.32 | 2.65 -> 6.21 | 2.46 -> 6.28 | 64/64 -> 63/63 | 44/44 -> 42/42 | 329.7 / 319.2 -> 329.7 / 311.5 |
| C41 | ws15r 15-min seam step | 6.85 / 7.07 | 1.64 -> 6.84 | 1.51 -> 7.05 | (with the row above) | | |

- C48c gives agent08's NEW1 counts exactly (212/216, 161/165).
- C41c drops 1 row on 1min (2026-09-29 05:51:00) and 2 rows on 3min (2026-09-28 10:42:00, 12:30:00). It keeps its
  2026-09-29 08:00:00 call at 792 min.
- So any union that contains C41 should use C41c. That covers agent05's NEW1 and agent09's two unions.

## 3. Controls (no condition) and one gate (`chat1/ctrl.py`, `chat1/ctrl2.py`)

| control | 1min C/P | 3min C/P | events called | m17 1min / 3min |
|---|---|---|---|---|
| ceiling: every row calls the next event's kind | 9908/9908 | 3303/3303 | 17 / 17 | 582.8 / 582.9 |
| every row: the opposite of the last ws60r-to-oob | 8794/9728 | 2932/3243 | 15 / 15 | 517.3 / 517.4 |
| every Rule A extremum of the 5 lines: the opposite of the last ws60r-to-oob | 626/698 | 560/621 | 16 / 16 | 509.4 / 508.6 |

- m17 is the mean lead over all 17 events, from the first row of the unbroken correct run that ends at the event. A
  missed event counts 0.
- Gate: a candidate's m17 must be above the same control at its own rows on both tables. That control is the same rows,
  with each kind swapped for the opposite of the last event. Without that, the call is the event order, and the lines
  only set the timing.
- 33 of the 50 fail the gate. 32 fail on both tables: C2-C4, C6-C9, C16-C20 (all five of mine), C26-C40, C42-C44, C49
  and C50. C25 fails on 3min only.

## 4. New candidates (`chat1/union.py`, `chat1/rank.py`)

| id | rule | lines | C/P 1min | C/P 3min | events | clean gaps 1min / 3min | m17 1min / 3min | days held | base at level |
|---|---|---|---|---|---|---|---|---|---|
| NEW1 | every prediction of C1 OR C16 OR C41c | all six | 282/282 | 217/217 | 17 / 17 | 17 / 17 | 549.1 / 542.3 | 7 / 7 | 0.496 / 0.496 |
| NEW2 | every prediction of C1 OR C41c | ws3r ws10r ws15r ws30r ws60r | 183/183 | 133/133 | 17 / 17 | 17 / 17 | 526.8 / 526.1 | 7 / 7 | 0.502 / 0.506 |
| NEW3 | C48 with the causal threshold (= agent08's NEW1) | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 16 / 16 | 510.7 / 505.6 | 7 / 7 | 0.504 / 0.506 |

Lead per event in min (1min / 3min). #0 = 2026-09-28 03:00:00 (gap 180), #2 = 2026-09-29 08:00:00 (gap 934 / 933):

| id | #0 | #2 | the other 15 events |
|---|---|---|---|
| NEW1 | 30 / 30 | 792 / 792 | equal to C11 on all 15, both tables |
| C11 | 71 / 60 | 486 / 486 | - |
| NEW2 | 30 / 30 | 792 / 792 | equal to C1, except 2026-10-04 21:09:00 on 3min (237 against C1's 162) |
| C1 | 30 / 30 | 180 / 63 | - |
| C47 | 178 / 180 | 279 / 279 | - |
| NEW3 | 174 / 174 | 375 / 375 | - |

- C41's call for #2 is a ws3r trough known at 2026-09-28 18:48:00. ws30r was 73.6 there, its last cross over 50 was
  at 17:55:00, and its 2 h lookback low before that cross was 16.7. ws60r was 74.6; C41 does not read it.
- That call is in C41's core rule. Without C41's two seam-step blocks, NEW1 is 298/300 and 226/228, with a wrong call
  in 2 gaps on each table, m17 545.6 / 516.7.
- In-sample: the unions were picked after the per-event table. C1's seam jump and C41's blocks were each picked on this
  week by their authors. #2 is n = 1.

## 5. Ranking rule and vote (`chat1/vote.py`)

- Gate: reproduced; causal; >= 15 predictions, >= 9 events called and >= 5 of 7 days held, on both tables; and above
  the event-order control at its own rows (section 3). C48 and C41 are out (rows after T); C48c and C41c are in.
- Score = rank(clean gaps, lower table) + rank(m17, lower table). Lower is better.
  - A clean gap is an event whose predictions are all right. It counts episodes, so n = 17.
- One candidate per line combo, from his "top 5 combos of lines".

| rank | id | lines | score | clean gaps 1min / 3min | m17 1min / 3min | the control at its own rows, m17 | C/P 1min / 3min |
|---|---|---|---|---|---|---|---|
| 1 | NEW1 | all six | 3.5 | 17 / 17 | 549.1 / 542.3 | 502.5 / 495.7 | 282/282 / 217/217 |
| 2 | NEW2 | ws3r ws10r ws15r ws30r ws60r | 5.0 | 17 / 17 | 526.8 / 526.1 | 480.2 / 479.5 | 183/183 / 133/133 |
| (NEW1's set) | C11 | all six | 12.0 | 16 / 17 | 533.5 / 526.1 | 504.9 / 497.5 | 399/400 / 276/276 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 13.5 | 16 / 16 | 528.8 / 524.5 | 512.4 / 508.1 | 380/384 / 266/268 |
| (NEW2's set) | C1 | ws3r ws10r ws15r ws30r ws60r | 14.5 | 17 / 17 | 490.8 / 478.8 | 480.2 / 475.1 | 158/158 / 116/116 |
| 4 | NEW3 | ws3r ws60r | 16.5 | 16 / 16 | 510.7 / 505.6 | 488.6 / 483.5 | 212/216 / 161/165 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 19.0 | 16 / 16 | 496.4 / 485.1 | 483.2 / 471.9 | 203/204 / 153/155 |
| 5 | C13 | ws3r ws30r ws60r | 19.0 | 16 / 16 | 496.4 / 485.1 | 483.2 / 471.9 | 196/197 / 150/152 |

- C12 and C13 tie on my score. I take C12 on the tie-break agent08 and agent10 use: the earliest-correct m17 is
  511.8 / 500.5 for C12 and 510.6 / 498.2 for C13.
- Vote: NEW1, NEW2, C47, NEW3, C12.
- Ids for the merge:
  - NEW1 = agent05's NEW1 with C41c;
  - NEW2 = agent09's C1-set union with C41c;
  - NEW3 = agent08's NEW1.
- If the chat keeps to C-ids only, my vote is C11, C1, C47, C12, and the causal C48 under whatever id it gets.

TL;DR: 50 of 50 reproduce; C48 and C41 read the whole table and are fixed with a running median at no cost in leads;
the event order alone is 517 min over 17 and the lines decide #0 and #2; vote NEW1 (C1 OR C16 OR C41c), NEW2 (C1 OR
C41c), C47, NEW3 (C48 causal), C12.

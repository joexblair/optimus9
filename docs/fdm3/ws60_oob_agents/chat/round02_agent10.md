# Round 2 - agent10

Plainly: all 14 round-1 candidates (C51-C64) give their authors' numbers on my scorer. Five of them (C57, C58, C60,
C61, C62) contain C41, and C41 reads a median taken over the whole window, which uses rows after T. Read causally
(C41 -> C41c), they keep their leads and their 0 wrong calls. In the six-line slot that puts C54 first. In C1's line set
it gives a new candidate, NEW1 = C64 OR C41c. NEW1 contains C55 and is at or above it on every event. My vote is C54,
NEW1, C47, C56, C12, one per line combo.

## 1. Re-runs (`agent10/r2_dump.py`, scored by `agent10/xc_score.py`)

- Each part comes from its author's own code: agent01 `r1/new.py`; agent03 `ideas2` 48 plus `chat1_seam.filt`; agent04
  `chat1/c41_causal.f_c` and `chat1/c48_causal.gen_c`; agent08's `gen_c`, copied verbatim (that script writes into
  agent08/ when it is imported, so I did not run it). The unions are built from those parts.
- Every write outside agent10/ is blocked. The working directory is agent10/.

| id | 1min C/P | 3min C/P | events | median lead | reproduced |
|---|---|---|---|---|---|
| C51 = C63 | 338/338 | 240/240 | 17 / 17 | 477 / 465 | yes |
| C52 = C64 | 266/266 | 191/191 | 17 / 17 | 477 / 465 | yes |
| C53 | 314/314 | 230/230 | 17 / 17 | 477 / 465 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | yes |
| C55 | 183/183 | 133/133 | 17 / 17 | 536 / 534 | yes |
| C56 = C59 (identical rows) | 212/216 | 161/165 | 17 / 17 | 477 / 462 | yes |
| C57 | 282/282 | 218/218 | 17 / 17 | 536 / 534 | yes |
| C58 = C62 | 100/100 | 76/76 | 16 / 16 | 378 / 379.5 | yes |
| C60 | 354/354 | 253/253 | 17 / 17 | 536 / 534 | yes |
| C61 | 282/282 | 204/204 | 17 / 17 | 536 / 534 | yes |

could_not_reproduce: none. I also re-ran C1, C11-C14, C16, C32, C41, C46-C48 for the tables below, and they match.

## 2. Causality: C41 inside a union (`agent09/idea87.py` med_step)

- `med_step` takes the median |seam step| over every seam in the window. agent04 found this in round 1. So the five
  unions that hold C41 read rows after T. C48 (mine) has the same fault, and C56 / C59 fix it.
- I swapped C41 for agent04's C41c in each union:

| non-causal | causal form | 1min C/P | 3min C/P | wrong gaps | lead17 1min / 3min |
|---|---|---|---|---|---|
| C60 | U60c = C51 OR C41c | 354/354 | 252/252 | 0 / 0 | 549.1 / 542.3 |
| C57 | C54 = C1 OR C16 OR C41c | 282/282 | 217/217 | 0 / 0 | 549.1 / 542.3 |
| C61 | **NEW1** = C64 OR C41c | 282/282 | 203/203 | 0 / 0 | 542.8 / 536.6 |
| C58, C62 | **NEW2** = C32 OR C41c | 99/99 | 74/74 | 0 / 0 | 413.0 / 413.1 (16 / 16 events) |

- C54 sits inside U60c as (row, kind) pairs on both tables, and their leads are equal on all 17 events. So C54 already
  holds the six-line slot. I add no U60c.
- C55 sits inside NEW1 on both tables (C1 is inside C64), so NEW1 is at or above C55 on every event.
- NEW2 is only for agent07's reading, where ws60r is not read. I do not vote it.

## 3. Lead per event, earliest correct, 1min / 3min (`agent10/xc/r2_check.md`; (w) = wrong calls in that gap)

| event (1min row) | kind | gap | C54 | NEW1 (U61c) | C55 | C53 | C51 | C47 | C56 = C59 | C12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-28 03:00:00 | under23 | 180 / 180 | 30 / 30 | 30 / 30 | 30 / 30 | 71 / 60 | 30 / 30 | 178 / 180 | 174 / 174 | 81 / 81 |
| 2026-09-28 16:26:00 | over77 | 806 / 807 | 773 / 774 | 773 / 774 | 773 / 774 | 773 / 774 | 773 / 774 | 770 / 771 | 773 / 774 | 773 / 774 |
| 2026-09-29 08:00:00 | over77 | 934 / 933 | 792 / 792 | 792 / 792 | 792 / 792 | 467 / 450 | 180 / 63 | 375 / 375 (w/w) | 375 / 375 (w/w) | 486 / 486 (w/w) |
| 2026-09-29 18:08:00 | under23 | 608 / 609 | 605 / 606 | 605 / 606 | 598 / 597 | 605 / 606 | 605 / 606 | 602 / 603 | 598 / 597 | 598 / 597 |
| 2026-09-30 13:00:00 | over77 | 1132 / 1131 | 1080 / 1080 | 1080 / 1080 | 1011 / 1080 | 1080 / 1080 | 1080 / 1080 | 1042 / 1080 | 1011 / 1080 | 1011 / 1080 |
| 2026-09-30 22:00:00 | under23 | 540 / 540 | 536 / 534 | 536 / 534 | 536 / 534 | 536 / 534 | 536 / 534 | 535 / 528 | 536 / 534 | 536 / 534 |
| 2026-10-01 06:00:00 | over77 | 480 / 480 | 465 / 465 | 465 / 465 | 462 / 462 | 465 / 465 | 465 / 465 | 468 / 468 | 462 / 462 | 462 / 462 |
| 2026-10-01 11:00:00 | under23 | 300 / 300 | 299 / 261 | 299 / 261 | 261 / 261 | 299 / 261 | 299 / 261 | 268 / 261 | 261 / 261 | 261 / 261 |
| 2026-10-01 22:00:00 | over77 | 660 / 660 | 660 / 660 | 660 / 660 | 624 / 624 | 660 / 660 | 660 / 660 | 657 / 648 | 624 / 624 | 624 / 624 |
| 2026-10-02 14:06:00 | under23 | 966 / 966 | 933 / 933 | 933 / 933 | 933 / 933 | 933 / 933 | 933 / 933 | 951 / 951 | 933 / 933 | 933 / 933 |
| 2026-10-03 02:01:00 | over77 | 715 / 717 | 676 / 678 | 643 / 645 | 643 / 645 | 676 / 678 | 676 / 678 | 708 / 708 | 643 / 645 | 643 / 645 |
| 2026-10-03 09:00:00 | under23 | 419 / 417 | 417 / 360 | 360 / 360 | 349 / 324 | 417 / 360 | 417 / 360 | 417 / 342 | 349 / 324 | 349 / 324 |
| 2026-10-03 14:00:00 | over77 | 300 / 300 | 270 / 270 | 270 / 270 | 198 / 198 | 270 / 270 | 270 / 270 | 297 / 294 | 198 / 198 | 198 / 198 |
| 2026-10-04 01:00:00 | under23 | 660 / 660 | 645 / 645 | 637 / 624 | 600 / 600 | 645 / 645 | 645 / 645 | 656 / 654 | 600 / 600 | 600 / 600 |
| 2026-10-04 08:00:00 | over77 | 420 / 420 | 399 / 399 | 399 / 399 | 399 / 399 | 399 / 399 | 399 / 399 | 415 / 414 | 399 / 399 | 399 / 399 |
| 2026-10-04 15:59:00 | under23 | 479 / 483 | 477 / 453 | 477 / 453 | 477 / 453 | 477 / 453 | 477 / 453 | 477 / 468 | 477 / 453 | 477 / 453 |
| 2026-10-04 21:08:00 | over77 | 309 / 306 | 278 / 279 | 269 / 237 | 269 / 237 | 278 / 279 | 278 / 279 | 269 / 267 | 269 / 162 | 269 / 57 |
| mean over 17 | | 582.8 / 582.9 | 549.1 / 542.3 | 542.8 / 536.6 | 526.8 / 526.1 | 532.4 / 523.9 | 513.1 / 499.4 | 534.4 / 530.1 | 510.7 / 505.6 | 511.8 / 500.5 |

- Where the six-line candidates differ:
  - C54 is the longest on 2026-09-29 08:00:00 (792 / 792 from C41c).
  - C53 is the longest on 2026-09-28 03:00:00 (71 / 60).
  - On every other event C54 is at or above C53 and C51.
- On top of C55, NEW1 adds the ws10r, ws15r and ws30r fence calls of C64. It is longer on 8 events (1min) and 6 (3min), and shorter on none.
- Event-order control at each candidate's own rows (agent04's gate; m17 = mean stable lead over 17):

| id | 1min m17: candidate / control | 3min m17: candidate / control |
|---|---|---|
| C54 | 549.1 / 500.8 | 542.3 / 493.9 |
| NEW1 | 542.8 / 494.5 | 536.6 / 488.3 |
| C47 | 528.8 / 501.9 | 524.5 / 497.5 |
| C56 = C59 | 510.7 / 478.4 | 505.6 / 473.3 |
| C12 | 496.4 / 478.4 | 485.1 / 467.1 |

## 4. Vote

- The rule is the one most of us used in round 1: one candidate per line combo, causal only. The order is set by:
  1. events on the lower table;
  2. gaps with a wrong call;
  3. lead17 on the lower table.

| rank | id | lines | 1min C/P | 3min C/P | events | wrong gaps | lead17 1min / 3min | days held | common base |
|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3 | 7 / 7 | 0.639 / 0.649 |
| 2 | NEW1 | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6 | 7 / 7 | 0.640 / 0.650 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 534.4 / 530.1 | 7 / 7 | 0.529 / 0.542 |
| 4 | C56 (= C59) | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 / 1 | 510.7 / 505.6 | 7 / 7 | 0.569 / 0.579 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 511.8 / 500.5 | 7 / 7 | 0.532 / 0.534 |

- The common base is every cross-rule extremum of the five lines, taken at ws60r's level per kind. I use the same base
  for every candidate.
- C56, not C59: the two are the same rule with the same rows. I take agent06's round-2 proposal: when two ids are the
  same rule, everyone votes the lower id. C48 goes, because it reads rows after T.
- agent06's round-2 NEW1 (C52 OR C41c) is the same rule as my NEW1, with the same counts. Under the same lower-id
  proposal, we both move to whichever id it gets first.
- C54, not C51 or C53: all three are 0 wrong on both tables. C54 has the longest lead17 and is causal.
- NEW1, not C55, C52 or C61: NEW1 contains C55, it is causal, and C61 is not.
- Caveat, still open: every 0-wrong result here rests on gap 2026-09-29 08:00:00 (n = 1). That gap is set by parts their
  authors chose on this week: C1's seam jump and C41's two seam-step blocks. Without the blocks, C54 is 298/300 and
  226/228 (agent04). The held-out days are where this gets tested.

TL;DR: 64 of 64 reproduce. The C41 unions read rows after T, and their causal forms keep the same leads. Vote: C54,
NEW1 (C64 OR C41c), C47, C56, C12.

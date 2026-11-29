# Round 2 - agent06

Plainly: I re-ran all 14 round-1 ids (C51-C64) from their authors' own code. All 14 give their authors' numbers. Seven ids
use C41's or C48's whole-window median, so they read rows after T, and I give them no vote. Their causal forms keep
every lead. Three pairs of ids are the same rule. The six-line slot rests on one row. My vote is C54, NEW1, C47, C56, C12,
one candidate per line combo.

## 1. Re-runs (`agent06/r2_capture.py`, `agent06/r2_score.py` -> `r2_score.txt`)

- `r2_capture.py` calls only the authors' builder functions, one process per group, with bytecode writing off and the
  working directory set to agent06/:
  - agent01 `r1/new.py` NEW;
  - agent10 `xc_variants.V`;
  - agent04 `chat1/c41_causal.f_c` / `f_w` and `chat1/c48_causal.gen_c`;
  - agent08 `c48_causal.py gen_c`. This is its function source only, because the file's top level writes to capt/;
  - agent03 `chat1_seam.filt` + `intent` on agent03's own C11 calls.
- The unions are built from those lists and from my round-1 captures.
- The scorer is my round-1 scorer: a call lasts until the next 50-crossed ws60r-to-oob.

| ids | C/P, events, median lead equal to the author's, both tables |
|---|---|
| C51-C64 (14) | 14 of 14 |
| C1, C11, C12, C13, C32, C41, C47, C48 (re-checked) | 8 of 8 |

could_not_reproduce: none.

## 2. Same rule, two ids (`r2_extra.txt` §1)

| pair | (row, kind) sets 1min | 3min |
|---|---|---|
| C51 / C63 | identical (355) | identical (250) |
| C52 / C64 | identical (280) | identical (200) |
| C56 / C59 | identical (222) | identical (170) |
| C58 / C62 | identical (100) | identical (76) |

- My proposal, so that the votes do not split: when two ids are the same rule, everyone votes the lower id (C51, C52,
  C56, C58).

## 3. Rows after T: no vote, with the causal form beside each

- C41 takes its two seam-step thresholds as a median over the whole window. C48 does the same for its ws60r threshold.
- agent04's running median (seam rows at or before k) drops these rows:

| table | rows only in the whole-window C41 |
|---|---|
| 1min | 2026-09-29 05:51:00 over77 |
| 3min | 2026-09-28 10:42:00 over77, 2026-09-28 12:30:00 over77 |

| id (reads rows after T) | causal form | C/P 1min | C/P 3min | events | m17 1min / 3min, unchanged |
|---|---|---|---|---|---|
| C48 | C56 (= C59) | 209/213 -> 212/216 | 159/161 -> 161/165 | 17 / 17 | 510.7 / 505.6 |
| C57 (C16+C41+C1) | C54 (C1+C16+C41c) | 282/282 -> 282/282 | 218/218 -> 217/217 | 17 / 17 | 549.1 / 542.3 |
| C60 (C51+C41) | N60c (C51+C41c) | 354/354 -> 354/354 | 253/253 -> 252/252 | 17 / 17 | 549.1 / 542.3 |
| C61 (C52+C41) | **NEW1** (C52+C41c) | 282/282 -> 282/282 | 204/204 -> 203/203 | 17 / 17 | 542.8 / 536.6 |
| C58 = C62 (C32+C41) | **NEW2** (C32+C41c) | 100/100 -> 99/99 | 76/76 -> 74/74 | 16 / 16 | 413.0 / 413.1 |

- m17 = the mean stable lead over the 17 events, in min. The stable lead runs from the first row of the unbroken run of
  right calls that ends at the event. A missed event counts 0.
- N60c is a new id with the same events, leads and line set as C54, so I do not propose it.

## 4. The six-line slot rests on one row (`r2_onerow.txt`, `r2_extra.txt` §5)

- C54's and NEW1's 792-min lead on 2026-09-29 08:00:00 comes from one call. It is C41c's over77 call at
  2026-09-28 18:48:00, made while ws60r was 74.6 and over77 was not yet armed.
- Their next call in that gap is at 2026-09-29 00:33:00, a lead of 447 min.

| id | m17 1min / 3min | m17 without the 18:48:00 row | lead on 09-29 08:00:00 without it |
|---|---|---|---|
| C54 | 549.1 / 542.3 | 528.8 / 522.0 | 447 / 447 |
| C53 | 532.4 / 523.9 | 532.4 / 523.9 | 467 / 450 |
| C51 | 513.1 / 499.4 | 513.1 / 499.4 | 180 / 63 |
| NEW1 | 542.8 / 536.6 | 522.5 / 516.4 | 447 / 447 |
| C55 | 526.8 / 526.1 | 506.5 / 505.8 | 447 / 447 |
| C52 | 506.8 / 489.4 | 506.8 / 489.4 | 180 / 63 |

- C54 and C53 are equal on 15 of the 17 events. C54 is longer on 09-29 08:00:00 (792 against 467 / 450) and shorter on
  2026-09-28 03:00:00 (30 against 71 / 60).
- Without the one row, C53 is ahead of C54 on both tables. The C1-set slot does not change: NEW1 is ahead of C55 and C52
  with or without it.

## 5. Vote (rule unchanged from round 1: one per line combo; events on the lower table -> gaps with a wrong, 1min + 3min -> m17 on the lower table)

| rank | id | lines | C/P 1min / 3min | base at level | events | gaps with a wrong | median lead | m17 1min / 3min | days held |
|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 / 217/217 | 0.496 / 0.496 | 17 / 17 | 0 + 0 | 536 / 534 | 549.1 / 542.3 | 7 / 7 |
| 2 | NEW1 (C52+C41c) | ws3r ws10r ws15r ws30r ws60r | 282/282 / 203/203 | 0.502 / 0.506 | 17 / 17 | 0 + 0 | 536 / 534 | 542.8 / 536.6 | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 / 266/268 | 0.532 / 0.547 | 17 / 17 | 1 + 1 | 477 / 468 | 528.8 / 524.5 | 7 / 7 |
| 4 | C56 (= C59) | ws3r ws60r | 212/216 / 161/165 | 0.505 / 0.506 | 17 / 17 | 1 + 1 | 477 / 462 | 510.7 / 505.6 | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 / 153/155 | 0.536 / 0.537 | 17 / 17 | 1 + 1 | 486 / 486 | 496.4 / 485.1 | 7 / 7 |
| next | C53 | all six | 314/314 / 230/230 | 0.648 / 0.656 | 17 / 17 | 0 + 0 | 477 / 465 | 532.4 / 523.9 | 7 / 7 |
| next | C55 | C1's set | 183/183 / 133/133 | 0.503 / 0.506 | 17 / 17 | 0 + 0 | 536 / 534 | 526.8 / 526.1 | 7 / 7 |
| next | C13 | ws3r ws30r ws60r | 196/197 / 150/152 | 0.541 / 0.541 | 17 / 17 | 1 + 1 | 477 / 462 | 496.4 / 485.1 | 7 / 7 |

Per day C/P (`r2_extra.txt` §3):

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| NEW1 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| NEW1 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| NEW2 | 1min | 12/12 | 18/18 | 13/13 | 12/12 | 9/9 | 19/19 | 16/16 |
| NEW2 | 3min | 7/7 | 14/14 | 9/9 | 9/9 | 8/8 | 15/15 | 12/12 |

- Base: NEW1 = the union of C52's base (agent01 xback, ws3r ws10r ws15r ws30r) and C41c's base (agent09 idea68.b), at
  ws60r level. That is 533/1062 and 392/775. The other bases are the authors' own.
- NEW1 replaces C55 and C52 in the C1-set slot, because it is ahead of both on m17 with 0 wrong. If the chat keeps to
  existing ids, I vote C55 in that slot.
- NEW2 (C32+C41c, no ws60r read; 16 / 16 events) is the causal form of agent07's lines-only pick (C58). I do not vote it,
  because it calls 16 events, not 17. Whether a rule may read ws60r is a question for Joe; I have not settled it here.

TL;DR: 14 of 14 reproduce. The C41 / C48 unions that read rows after T have causal forms with the same leads. The
six-line order C54 > C53 rests on one row (2026-09-28 18:48:00). Vote: C54, NEW1 (C52+C41c), C47, C56, C12.

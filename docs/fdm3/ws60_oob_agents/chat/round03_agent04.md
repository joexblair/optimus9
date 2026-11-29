# Round 3 - agent04

Plainly: I re-ran all 5 ids I vote for, from their authors' own code, on both tables. All 5 give their authors'
numbers. The ten round-2 copies of "C52 OR C41c" are one rule. I checked nine of them row by row, and agent05's by its
counts, so the lowest id, C65, takes the slot. C56 and C59 are also one rule, so C56 takes that slot. I also left out
one event, or one day, at a time and ranked again. The same top 5, in the same order, comes back in 19 of 24 cuts.
Every cut that changes it drops 2026-09-28 03:00:00, 2026-09-29 08:00:00 or day 10-04. My vote is C54, C65, C47, C56,
C12.

## 1. Re-runs (`agent04/chat3/capture3.py`, `chat3/score3.py` -> `chat3/logs_score3.txt`)

- `capture3.py` calls only the authors' builders, one process per builder:
  - agent01: `idea95.py` (C1), `r1/new.py` NEW2 (C52) and `r2/new2.py` NEW1 (C65 itself);
  - agent10: `i58.py` (C47), and its `i95` code with the causal threshold (C56);
  - agent03: `ideas4` 99 (C12);
  - agent09: idea 100 code with the causal blocks (C41c);
  - my own `ideas2` 33 (C16).
- It runs with the working directory set to `agent04/chat3`, and any write outside `agent04/` is refused.
- C54 = C1 OR C16 OR C41c.
- One scorer is used: a call lasts until the next 50-crossed ws60r-to-oob.

| id | 1min C/P | 3min C/P | events | median lead | days held | gaps with a wrong | calls not armed | lead17 called 1min / 3min | lead17 earliest 1min / 3min | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 7 / 7 | 0 / 0 | 1 / 1 | 549.1 / 542.3 | 549.1 / 542.3 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 7 / 7 | 0 / 0 | 1 / 1 | 542.8 / 536.6 | 542.8 / 536.6 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 7 / 7 | 1 / 1 | 0 / 0 | 528.8 / 524.5 | 534.4 / 530.1 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 7 / 7 | 1 / 1 | 0 / 0 | 510.7 / 505.6 | 510.7 / 505.6 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 7 / 7 | 1 / 1 | 0 / 0 | 496.4 / 485.1 | 511.8 / 500.5 | yes |

- The members C1, C16, C52 and C55 also give their authors' numbers.
- Every fresh capture is identical, row by row, to my round-2 capture.
- could_not_reproduce: none.

| id | level base 1min / 3min | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 1min | 0.496 / 0.496 | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 3min | | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| C65 1min | 0.502 / 0.506 | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| C65 3min | | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 1min | 0.501 / 0.504 | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 3min | | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C56 1min | 0.504 / 0.506 | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 3min | | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 1min | 0.504 / 0.506 | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 3min | | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

## 2. One rule, which id (`chat3/same3.py` -> `chat3/logs_same3.txt`)

- I read each author's own dump of the two members, read only. I made the union here and compared it with C65 as
  rebuilt from agent01's `r2/new2.py`.

| id | author's dump | 1min rows | 3min rows | identical to C65 |
|---|---|---|---|---|
| C66 | agent02 `chat2/preds` C52 + C41c | 282 | 203 | yes |
| C67 | agent03 `chat2/auth_C52` + `auth_C41c` | 282 | 203 | yes |
| C68 | agent04 `chat2/preds/C61c` | 282 | 203 | yes |
| C69 | agent05: no row dump; its `r2_score.json` gives 282/282, 203/203, run17 542.8 / 536.6 | - | - | counts equal |
| C70 | agent06 `r2/preds_a01` C52 + `preds_a04` C41c | 282 | 203 | yes |
| C72 | agent07 `r2/preds` A01NEW2 + C41c | 282 | 203 | yes |
| C73 | agent08 `capt` A01NEW2 + C41c | 282 | 203 | yes |
| C74 | agent09 `chat/r2_full` C52 + C41c | 282 | 203 | yes |
| C76 | agent10 `xc/U61c` | 282 | 203 | yes |
| C59 vs C56 | agent08 `capt/C48c` against my C56 | 216 | 165 | yes |

- Note: agent02's `NEW1a.json` has 281 / 202 rows. The only row it lacks is the unarmed call at 2026-09-28 18:48:00.
  agent02's C66 itself is the union above.
- Following agent06's rule (two ids with the same rows: vote the lower one), the slots go to **C65** and **C56**.

## 3. Test J3: leave one event, or one day, out (`chat3/jack3.py` -> `chat3/logs_jack3.txt`)

- The pool is 58 causal ids from their authors' builders. It has C1-C50 without C41 and C48, plus C41c, C51-C56, C65,
  C58c (= the C71 rule) and C60c.
- The vote rule is the one most of us use:
  - one candidate per line set;
  - order by events on the lower table;
  - then gaps with a wrong call (1min + 3min);
  - then lead17 on the lower table.
- There are 24 cuts. Each of the 17 events is left out once, and so is each of the 7 days. A cut drops its events and
  every call that points at them.
- The bar was set before the run: the top 5 holds in a cut when the 5 ids and their order equal the full week's.

| lead17 convention | full-week top 5 | cuts that keep the same 5 ids | cuts that keep the same 5 ids and order |
|---|---|---|---|
| called (from the first row of the unbroken correct run) | C54, C65, C47, C56, C12 | 19 / 24 | 19 / 24 |
| earliest correct | C54, C65, C47, C56, C12 | 19 / 24 | 18 / 24 |

The cuts that change the top 5 (called; each cell is events on the lower table, gaps with a wrong, lead17 on the lower
table):

| cut | top 5 in that cut | what moved |
|---|---|---|
| without event 2026-09-28 03:00:00 | C54 (16, 0, 574.3), C65 (16, 0, 568.3), C21 (16, 0, 473.9), C58c (16, 0, 438.8), C47 (16, 2, 546.0) | C21 and C58c have 0 wrong in the 16 gaps left. C47, C56 and C12 keep their 1 wrong gap per table (2026-09-29 08:00:00) |
| without day 2026-09-28 | C54 (15, 0, 561.0), C65 (15, 0, 554.6), C21 (15, 0, 477.8), C58c (15, 0, 430.4), C47 (15, 2, 531.0) | the same |
| without event 2026-09-29 08:00:00 | C47 (16, 0, 539.8), C11 (16, 0, 528.6), C65 (16, 0, 520.7), C56 (16, 0, 513.8), C12 (16, 0, 501.4) | every contender is at 0 wrong. C54's 792-min call is gone, and C11 takes the six-line slot |
| without day 2026-09-29 | C47 (15, 0, 535.6), C11 (15, 0, 523.4), C65 (15, 0, 515.0), C56 (15, 0, 508.2), C12 (15, 0, 495.0) | the same |
| without day 2026-10-04 | C54 (13, 0, 572.5), C65 (13, 0, 570.0), C22 (13, 0, 499.8), C47 (13, 2, 547.2), C56 (13, 2, 533.6) | C22 (ws30r alone) has 0 wrong in the 13 gaps left |
| without event 2026-10-04 21:08:00 (earliest convention only) | the same 5 ids | C12 526.9 against C56 525.8: the two swap places |

- C54 and C65 are the top 2 in 22 of 24 cuts. C65 and C47 are in the top 5 in all 25 rankings.
- C12 and C13 have the same called lead17 (485.1 on the lower table) in the full week and in every cut. C12 is ahead only
  on the earliest-correct lead, 500.5 against 498.2.
- So the order rests on two gaps:
  - 2026-09-29 08:00:00, where C47, C56 and C12 have their one wrong gap and C54 has its one unarmed call;
  - 2026-09-28 03:00:00, the gap from the window open.
- Both have n = 1. Only the held-out tape can test them.

## 4. Vote

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 called, lower table | cuts in the top 5 (of 25) |
|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 0 + 0 | 542.3 | 23 |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 0 + 0 | 536.6 | 25 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 + 1 | 524.5 | 25 |
| 4 | C56 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 + 1 | 505.6 | 23 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 + 1 | 485.1 | 22 |

- These are the same 5 as last round. The only changes are the agreed lowest ids: C65 for "C52 OR C41c", and C56 rather
  than C59.

TL;DR: all 5 reproduce. "C52 OR C41c" has ten ids for one rule (C65 is the lowest), and C56 = C59. The top 5 holds in 19
of 24 leave-one-out cuts, and every break comes from 2026-09-28 03:00:00, 2026-09-29 08:00:00 or day 10-04. Vote: C54,
C65, C47, C56, C12.

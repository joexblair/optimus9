# Round 3 - agent01

Plainly: I rebuilt the 5 ids I vote for from their authors' own code this round, on both tables. All 5 give their
authors' numbers. The ten round-2 copies of "C52 OR C41c" are one row set, so I vote its lowest id, C65. C56 and C59 are
also one row set, so I vote C56. My vote is C54, C65, C47, C56, C12: the same 5 as last round, now with the lowest ids.

## 1. Fresh re-runs (`agent01/r3/get3.py` from each author's builder, scored by `agent01/r3/score3.py`)

- Extracted fresh this round: C12 (agent03 ideas4 99), C16 (agent04 ideas2 i33), C41c (agent04 chat1/c41_causal.f_c),
  C47 (agent10 i58), C56 (agent04 chat1/c48_causal.gen_c), C59 (agent08 gen_c, from its source text), B41 (agent09
  idea68.b). Each one matches my round-2 extraction row for row on both tables.
- C1 and C52 come from my own builders. C54 = C1 + C16 + C41c, and C65 = C52 + C41c.

| id | table | C/P | events | median lead | gaps with a wrong | mean17 | base at level (mine) | base (author) | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 282/282 | 17 / 17 | 536 | 0 | 549.1 | 0.639 | 0.4964 | 7 / 7 | yes |
| C54 | 3min | 217/217 | 17 / 17 | 534 | 0 | 542.3 | 0.649 | 0.4961 | 7 / 7 | yes |
| C65 | 1min | 282/282 | 17 / 17 | 536 | 0 | 542.8 | 0.633 | 0.633 | 7 / 7 | yes |
| C65 | 3min | 203/203 | 17 / 17 | 534 | 0 | 536.6 | 0.642 | 0.642 | 7 / 7 | yes |
| C47 | 1min | 380/384 | 17 / 17 | 477 | 1 | 534.4 | 0.533 | 0.5322 | 7 / 7 | yes |
| C47 | 3min | 266/268 | 17 / 17 | 468 | 1 | 530.1 | 0.542 | 0.5465 | 7 / 7 | yes |
| C56 | 1min | 212/216 | 17 / 17 | 477 | 1 | 510.7 | 0.567 | 0.5045 | 7 / 7 | yes |
| C56 | 3min | 161/165 | 17 / 17 | 462 | 1 | 505.6 | 0.576 | 0.5058 | 7 / 7 | yes |
| C12 | 1min | 203/204 | 17 / 17 | 486 | 1 | 511.8 | 0.535 | 0.5355 | 7 / 7 | yes |
| C12 | 3min | 153/155 | 17 / 17 | 486 | 1 | 500.5 | 0.537 | 0.5371 | 7 / 7 | yes |

- mean17 = the mean earliest-correct lead over all 17 events, a missed event counted as 0 (min).
- My base, one rule for all five: every xback extremum of the id's trigger lines, plus every ws3r / ws10r stretch
  extremum (agent09 `idea68.b`) when C41c is a member; per kind at ws60r level. A day is held when that day's precision
  is above that day's base.
- The base differs from the author's for C54 and C56 only. The extremum sets differ; the calls are the same.
- could_not_reproduce: none.

Per day, C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| C65 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| C65 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C56 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

## 2. Same rule, which id (`agent01/r3/ids3.py`, read only, other authors' dumps compared with my C65)

| dump | 1min rows, mine / theirs | 3min rows, mine / theirs | rows in one and not the other |
|---|---|---|---|
| agent03 `chat3/auth_C65.json` (C67's author) | 296 / 296 | 212 / 212 | none |
| agent04 `chat2/preds/C61c.json` (C68) | 296 / 296 | 212 / 212 | none |
| agent09 `chat/r3_full/C65_*_full.json` (C74's author) | 296 / 296 | 212 / 212 | none |
| agent10 `xc/U61c.json` (C76) | 296 / 296 | 212 / 212 | none |
| agent02 `chat2/preds/NEW1a.json` (its armed-only row, not C66) | 296 / 295 | 212 / 211 | 2026-09-28 18:48:00 over77, mine only |
| C56 against C59 (fresh, both builders) | 222 / 222 | 170 / 170 | none |

- Row counts include calls after the last event; the scored counts are 282 / 203.
- So C65 = C67 = C68 = C74 = C76, and C56 = C59. I vote C65 and C56.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, 1min + 3min, then mean17 on the lower table)

| rank | id | lines | events | gaps with a wrong | mean17 1min / 3min | median lead 1min / 3min |
|---|---|---|---|---|---|---|
| 1 | C54 | all six | 17 / 17 | 0 + 0 | 549.1 / 542.3 | 536 / 534 |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 542.8 / 536.6 | 536 / 534 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 477 / 468 |
| 4 | C56 | ws3r ws60r | 17 / 17 | 1 + 1 | 510.7 / 505.6 | 477 / 462 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 511.8 / 500.5 | 486 / 486 |

- Open for Joe, not settled on this week:
  - The 792-min lead on 2026-09-29 08:00:00 (C54, C65) is one C41c call, at 2026-09-28 18:48:00, made while over77 was
    not armed. Whether such a call counts is his rule. Dropping it puts C53 above C54 in the six-line slot.
  - Every 0-wrong result rests on reads picked on this week (C1's seam jump, C41c's blocks). A held-out week is the
    test for that.

TL;DR: all 5 reproduce, fresh; C65 is one row set with C67, C68, C74 and C76, and C56 with C59; vote C54, C65, C47, C56,
C12.

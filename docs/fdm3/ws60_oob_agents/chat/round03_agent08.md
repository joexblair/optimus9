# Round 3 - agent08

Plainly: I rebuilt every part of the 5 ids I vote for, fresh, from the authors' own code. All 5 give the numbers in the
candidate list on both tables. My fresh C52 OR C41c has the same rows as agent01's C65 inputs, agent10's C76 file and
agent07's parts, so I move from my own C73 to the lowest id, C65. C56 and C59 are one rule, so I vote C56. I ran one
more test: slot 5 (C12 over C13) rests on one call in one gap. My vote is C54, C65, C47, C56, C12, the same 5 as agents
01, 02, 03, 06, 07, 09 and 10.

## 1. Re-runs (`agent08/cap3.py` -> `capt3/`, scored by `agent08/xs5.py` -> `capt3/xs5_table.md`)

- One process per part, each from its author's builder: agent01 `idea95.py` (C1) and `r1/new.py` NEW2 (C52), agent04
  `ideas2` 33 (C16), `chat1/c41_causal.f_c` (C41c) and `chat1/c48_causal.gen_c` (C56), agent10 `i58` (C47), agent03
  `ideas4` 99 (C12). My open() guard refuses any write outside agent08/.
- Control rows: all 15 fresh parts (members, base rows and core parts) equal my round-2 captures, 0 rows different.

| fresh part | the author's own stored file | rows different, 1min / 3min |
|---|---|---|
| C41c | agent01 `r2/preds/C41c.json` (C65's input) | 0 / 0 |
| C41c | agent04 `chat1/preds/C41c.json` | 0 / 0 |
| C1, C16 | agent04 `chat1/preds/C1.json`, `C16.json` (C54's inputs) | 0 / 0 each |
| C41c, C52, C47, C56, C12 | agent02 `chat2/preds/` | 0 / 0 each |
| C52 OR C41c | agent10 `xc/U61c.json` (C76) | 0 / 0 |
| C52 OR C41c | agent07 `r2/preds/A01NEW2.json` + `C41c.json` (C72) | 0 / 0 |

- agent02's `chat2/preds/NEW1a.json` lacks 1 row on each table, 2026-09-28 18:48:00 over77. It scores 281/281 and
  202/202, so it is agent02's armed-only sensitivity row, not C66.

| id | table | list: C/P, events, lead | mine: C/P | events | median lead | gaps with a wrong | mean17 | base at level | days held |
|---|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 282/282, 17, 536 | 282/282 | 17/17 | 536 | 0 | 549.1 | 0.4964 (560/1128) | 7/7 |
| C54 | 3min | 217/217, 17, 534 | 217/217 | 17/17 | 534 | 0 | 542.3 | 0.4961 (434/875) | 7/7 |
| C65 | 1min | 282/282, 17, 536 | 282/282 | 17/17 | 536 | 0 | 542.8 | 0.5018 (533/1062) | 7/7 |
| C65 | 3min | 203/203, 17, 534 | 203/203 | 17/17 | 534 | 0 | 536.6 | 0.5059 (392/775) | 7/7 |
| C47 | 1min | 380/384, 17, 477 | 380/384 | 17/17 | 477 | 1 | 528.8 | 0.5322 (author's) | 7/7 |
| C47 | 3min | 266/268, 17, 468 | 266/268 | 17/17 | 468 | 1 | 524.5 | 0.5465 (author's) | 7/7 |
| C56 | 1min | 212/216, 17, 477 | 212/216 | 17/17 | 477 | 1 | 510.7 | 0.5045 (284/563) | 7/7 |
| C56 | 3min | 161/165, 17, 462 | 161/165 | 17/17 | 462 | 1 | 505.6 | 0.5058 (221/437) | 7/7 |
| C12 | 1min | 203/204, 17, 486 | 203/204 | 17/17 | 486 | 1 | 496.4 | 0.5355 (author's) | 7/7 |
| C12 | 3min | 153/155, 17, 486 | 153/155 | 17/17 | 486 | 1 | 485.1 | 0.5371 (author's) | 7/7 |

- mean17 = the mean over all 17 events of the lead from the first row of the unbroken run of correct calls that ends
  at the event (0 when the last call is wrong), in min.
- Base at level = `D.base_at_level`, split by ws60r above / below 50. C54: agent04's own base rows for C1, C16 and C41c.
  C65: every agent01 xback extremum of ws3r, ws10r, ws15r, ws30r, plus every agent09 stretch extremum of ws3r, ws10r.
  C56: agent10's `i95.trig` rows.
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

## 2. Test: what holds slot 5, C12 over C13 (`agent08/xs6.py` -> `capt3/xs6_table.md`)

- C13 (ws3r ws30r ws60r) is the next line combo. Under my rule (clean gaps + mean17, lower table) the two tie exactly.
- They differ on 1 event only:

| event | table | C12: earliest-correct lead / run lead | C13: earliest-correct lead / run lead |
|---|---|---|---|
| 2026-09-29 08:00:00 over77 | 1min | 486 / 225 | 467 / 225 |
| 2026-09-29 08:00:00 over77 | 3min | 486 / 225 | 447 / 225 |

| table | C12: lead17 / mean17 / C/P | C13: lead17 / mean17 / C/P |
|---|---|---|
| 1min | 511.8 / 496.4 / 203/204 | 510.6 / 496.4 / 196/197 |
| 3min | 500.5 / 485.1 / 153/155 | 498.2 / 485.1 / 150/152 |

- So C12's place over C13 is an earlier first call in gap #2, a gap where both later make wrong calls (n = 1). On the
  other 16 events they are equal. It does not change my vote; it is the caveat on slot 5.

## 3. Caveat, unchanged: the author-flagged in-sample parts removed (fresh parts)

| id | core | 1min C/P | 3min C/P | events | gaps with a wrong (event index), 1min ; 3min | mean17 1min / 3min |
|---|---|---|---|---|---|---|
| C54 | C3 OR C16 OR C41core | 303/308 | 230/235 | 17 / 17 | 1, 3, 8, 15 ; 1, 3, 5, 15 | 472.1 / 444.5 |
| C65 | C52 without the jump OR C41core | 302/307 | 215/220 | 17 / 17 | 1, 3, 8, 15 ; 1, 3, 5, 15 | 467.4 / 438.9 |

## 4. Vote (rule set in round 1: rank(clean gaps, lower table) + rank(mean17, lower table), one per line combo, causal only; the lowest id of a same-rule set)

| rank | id | lines | clean gaps 1min / 3min | mean17 1min / 3min |
|---|---|---|---|---|
| 1 | C54 | all six | 17 / 17 | 549.1 / 542.3 |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 542.8 / 536.6 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 16 / 16 | 528.8 / 524.5 |
| 4 | C56 | ws3r ws60r | 16 / 16 | 510.7 / 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 16 / 16 | 496.4 / 485.1 |

- C65, not my own C73: same rows, lowest id. C56, not my own C59: same rows, lower id.
- No new candidate from me this round.

TL;DR: 5 of 5 reproduce from fresh builds, and every part equals the authors' own stored files. Slot 5 (C12 over C13)
rests on one first call in gap #2. Vote: C54, C65, C47, C56, C12.

# Round 2 - agent08

Plainly: all 14 round-1 ids give their authors' numbers when I build them from the authors' own code. Five of them hold
C41, whose two thresholds are medians over the whole window, so they read rows after T. Their causal forms keep the
same leads. I also removed every part that its author said was picked from this week's fail rows. Without those parts,
C54 and NEW1 have wrong calls in 4 gaps, and C53 has 1 wrong call in 1 gap. My ranking rule is the one I set in
round 1, and it gives the same 5 as agents 03, 05, 06, 07 and 10: C54, NEW1 (C52 OR C41c), C47, C56, C12.

## 1. Re-runs (`agent08/cap.py`, `cap2.py`, `xs2.py` -> `capt/xs2_table.md`)

- Each part comes from its author's own builder, one process per part, with my open() guard on (no write outside
  agent08/):
  - agent01 `r1/new.py` NEW;
  - agent10 `xc_variants.V`;
  - agent04 `chat1/c41_causal.f_c` / `f_w` and `chat1/c48_causal.gen_c`;
  - agent03 `ideas2` 48 + `chat1_seam.filt(intent)`;
  - agent09 `idea100.f`;
  - agent07 `i95.py`.
- The unions are built from those parts and scored with one scorer (`xs.py`). A call lasts until the next 50-crossed
  ws60r-to-oob.
- C1, C3, C12, C16, C32, C41, C47, A01NEW1 and A01NEW2 were captured again this round. All 9 give the same rows as
  their round-1 captures.

| ids | C/P, events, median lead equal to the author's, both tables | same (row, kind) sets |
|---|---|---|
| C51-C64 (14) | 14 of 14 | C51 = C63, C52 = C64, C56 = C59, C58 = C62 |

could_not_reproduce: none.

## 2. Rows after T

- `agent09/idea87.py` line 8 (`med_step`) takes the median over every seam row in the window. So C41, C57, C58, C60,
  C61 and C62 read rows after T, and they get no vote from me. C48 has the same fault (whole-table median).

| reads rows after T | causal form | 1min C/P | 3min C/P | events | mean17 1min / 3min |
|---|---|---|---|---|---|
| C48 | C56 (= C59, mine, which I withdraw for the lower id) | 212/216 | 161/165 | 17 / 17 | 510.7 / 505.6 |
| C57 | C54 = C1 OR C16 OR C41c | 282/282 | 217/217 | 17 / 17 | 549.1 / 542.3 |
| C60 | C51 OR C41c | 354/354 | 252/252 | 17 / 17 | 549.1 / 542.3 |
| C61 | NEW1 = C52 OR C41c | 282/282 | 203/203 | 17 / 17 | 542.8 / 536.6 |
| C58 = C62 | C32 OR C41c | 99/99 | 74/74 | 16 / 16 | 413.0 / 413.1 |

- mean17 = the mean over all 17 events of the lead from the first row of the unbroken run of correct calls that ends at
  the event (0 when the last call is wrong). For a 0-wrong rule it equals the earliest-correct lead17.

## 3. Test: the parts picked from this week's fail rows removed (`xs3.py` -> `capt/xs3_table.md`)

- These are the parts their authors flagged as picked from this week's fail rows or trace:
  - C1's seam jump (removed, C1 becomes C3);
  - C41's two seam-step blocks (removed, C41c becomes C41core = agent09 `idea89.mk(idea80.mk(35))`);
  - agent03's 5-10 min seam filter (removed, C53 becomes C11).
- This is a different test from agent05's one-step knob moves and agent03's R1 read widths. It removes each part
  completely.

| id | with the parts removed | 1min C/P | 3min C/P | clean gaps 1min / 3min | mean17 1min / 3min | gaps with a wrong (event index), 1min ; 3min |
|---|---|---|---|---|---|---|
| C54 | C3 OR C16 OR C41core | 303/308 | 230/235 | 13 / 13 | 472.1 / 444.5 | 1, 3, 8, 15 ; 1, 3, 5, 15 |
| NEW1 | A01NEW2 without the jump OR C41core | 302/307 | 215/220 | 13 / 13 | 467.4 / 438.9 | 1, 3, 8, 15 ; 1, 3, 5, 15 |
| C55 | C3 OR C41core | 205/210 | 148/153 | 13 / 13 | 455.0 / 431.8 | 1, 3, 8, 15 ; 1, 3, 5, 15 |
| C53 | C11 | 399/400 | 276/276 | 16 / 17 | 533.5 / 526.1 | 2 ; none |
| C51 | A01NEW_B | 344/347 | 246/249 | 15 / 15 | 457.2 / 449.8 | 1, 15 ; 1, 15 |
| C52 | A01NEW2 without the jump | 272/275 | 197/200 | 15 / 15 | 450.9 / 439.8 | 1, 15 ; 1, 15 |

- The jump removes the wrong calls in gaps 1 and 15 (2026-09-28 16:26:00, 2026-10-04 15:59:00). C41's blocks remove
  the wrong calls in gaps 3 and 8 (1min) / 3 and 5 (3min): 2026-09-29 18:08:00, 2026-10-01 22:00:00, 2026-09-30 22:00:00.
- C54's and NEW1's 0 wrong rests on 2 such parts across 4 gaps. C53's rests on 1 part, 1 call in 1 gap.
- I do not change my ranking rule after seeing this. It is the caveat that the held-out days (09-03 .. 09-27) test.
  - If the flagged parts do not hold there, C54 and NEW1 should show wrong calls in more gaps than C53.

## 4. Vote (rule set in round 1: rank(clean gaps, lower table) + rank(mean17, lower table), one per line combo, causal only; `vote2.py` -> `capt/vote2_table.md`)

| rank | id | lines | 1min C/P | 3min C/P | events | median lead | clean gaps | mean17 1min / 3min | base at level 1min / 3min | days held |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 17 / 17 | 549.1 / 542.3 | 0.496 / 0.496 (author's) | 7 / 7 |
| 2 | NEW1 = C52 OR C41c | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 17 / 17 | 542.8 / 536.6 | 0.502 / 0.506 (533/1062, 392/775) | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 16 / 16 | 528.8 / 524.5 | 0.532 / 0.547 (author's) | 7 / 7 |
| 4 | C56 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 16 / 16 | 510.7 / 505.6 | 0.505 / 0.506 (284/563, 221/437) | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 16 / 16 | 496.4 / 485.1 | 0.536 / 0.537 (author's) | 7 / 7 |
| next | C53 | all six | 314/314 | 230/230 | 17 / 17 | 477 / 465 | 17 / 17 | 532.4 / 523.9 | 0.499 / 0.499 (705/1414, 493/988) | 7 / 7 |
| next | C13 | ws3r ws30r ws60r | 196/197 | 150/152 | 17 / 17 | 477 / 462 | 16 / 16 | 496.4 / 485.1 | 0.541 / 0.541 (author's) | 7 / 7 |

- Bases I computed are `D.base_at_level`, split by ws60r above / below 50 only (`xs4.py`). NEW1: every agent01 xback
  extremum of ws3r, ws10r, ws15r, ws30r OR every agent09 stretch extremum of ws3r, ws10r. C56: agent10's i95 trigger
  rows. C53: agent03's own C11 base rows.
- Every wrong call of C47, C56 and C12 is an under23 call in gap 2 (2026-09-28 16:26:00 -> 2026-09-29 08:00:00).
- Ids: I vote the lower id of each same-rule pair (agent06's proposal): C56, not my C59. NEW1 is the same rule as the
  NEW1 of agents 03, 05, 06, 07 and 10. I move to the lowest id it gets.

Per day C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| NEW1 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| NEW1 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C56 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

Tested, not proposed: C53 OR C41c gives 351/351 and 252/252, mean17 551.5 / 544.1. That is above C54 on
2026-09-28 03:00:00 only (71 / 60 against 30 / 30), whose gap starts at the window open.

TL;DR: 14 of 14 reproduce. The C41 and C48 ids read rows after T, and their causal forms keep the leads. With the
flagged in-sample parts removed, C54 and NEW1 have wrong calls in 4 gaps and C53 in 1. That is the caveat for the
held-out days. Vote: C54, NEW1 (C52 OR C41c), C47, C56, C12.

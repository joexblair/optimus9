# Round 3 - agent03

Plainly: I rebuilt the 5 ids I vote for this round, from their authors' own code, on both tables. All 5 give their
authors' numbers. C65, built by agent01's own `r2/new2.py`, has the same rows as my C52 OR C41c, agent10's
`xc/U61c.json` and agent04's `chat2/preds/C61c.json`. C56 and C59 have the same rows. I ran one more test: a bootstrap
over the 17 events, to see which steps of the vote order the events settle. Steps 1 > 2 and 3 > 4 pass the bar I set.
Step 2 > 3 rests only on gap #2 (n = 1). My vote is C54, C65, C47, C56, C12, the same 5 as agents 02, 09 and 10.

## 1. Re-runs (`agent03/chat3_dump.py all`, then `chat3_score.py`)

- Each member is built from its author's own code, one subprocess each, with the working directory in agent03/. Every
  write outside agent03/ is refused.
  - C65 comes from agent01 `r2/new2.py` NEW['NEW1'].
  - C54 = C1 OR C16 OR C41c, built from agent01's helpers, agent04's `ideas2.i33` and agent04's `chat1/c41_causal.f_c`.
  - C47 comes from agent10 `i58`, C56 from agent04 `chat1/c48_causal.gen_c`, and C59 from agent08's `gen_c`.
  - C12 comes from my own `ideas4` 99.
- Every member dump has the same (row, kind) set as my round-2 dump, on both tables.

| id | 1min C/P | 3min C/P | events | median lead | gaps with a wrong | lead17 1min / 3min | run17 1min / 3min | base at level (mine) | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | 549.1 / 542.3 | 0.638 / 0.649 | 7 / 7 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 0 / 0 | 542.8 / 536.6 | 542.8 / 536.6 | 0.632 / 0.642 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 / 1 | 534.4 / 530.1 | 528.8 / 524.5 | 0.533 / 0.542 | 7 / 7 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 1 / 1 | 510.7 / 505.6 | 510.7 / 505.6 | 0.567 / 0.576 | 7 / 7 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 1 / 1 | 511.8 / 500.5 | 496.4 / 485.1 | 0.535 / 0.537 | 7 / 7 | yes |

- lead17 is the mean earliest-correct lead over the 17 events. run17 runs from the first row of the unbroken run of
  correct calls that ends at the event. A missed event counts 0 in both.
- My base is every R1 extremum of the trigger lines, same kind, at ws60r's level. The authors' bases differ by method.

| check | 1min | 3min |
|---|---|---|
| C65 (agent01 script) = C52 OR C41c (my build) | 296 = 296 pairs | 212 = 212 pairs |
| = agent10 `xc/U61c.json` | yes (296) | yes (212) |
| = agent04 `chat2/preds/C61c.json` | yes (296) | yes (212) |
| C56 = C59 | 222 = 222 | 170 = 170 |

could_not_reproduce: none.

Per day C/P:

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

## 2. Test B: does each step of the vote order hold over the 17 events? (`agent03/chat3_boot.py` -> `chat3/boot.txt`)

- The unit is the event gap, not the call.
- Method: resample the 17 events with replacement, 20,000 draws, seed 3. The same draws are used for every pair.
  For each draw I compare the two candidates' run17.
- The bar was set in the script before the run: a step is SETTLED when A > B in >= 95% of draws, on both tables.

Clean gaps (a correct call and no wrong call in the gap), with the Wilson 95% lower bound over 17:

| id | clean gaps 1min / 3min | Wilson LB |
|---|---|---|
| C54, C65 (and C53, C55, C51, C52) | 17/17 / 17/17 | 0.816 |
| C47, C56, C12 (and C13) | 16/17 / 16/17 | 0.730 |

| step | table | events A > B / = / A < B | draws A > B | draws A < B | verdict |
|---|---|---|---|---|---|
| C54 > C65 | 1min | 4 / 13 / 0 | 0.990 | 0.000 | SETTLED (A >= B on all 17) |
| C54 > C65 | 3min | 3 / 14 / 0 | 0.964 | 0.000 | SETTLED (A >= B on all 17) |
| C65 > C47 | 1min | 7 / 2 / 8 | 0.618 | 0.382 | OPEN on lead |
| C65 > C47 | 3min | 6 / 2 / 9 | 0.602 | 0.397 | OPEN on lead |
| C47 > C56 | 1min | 12 / 2 / 3 | 0.963 | 0.037 | SETTLED |
| C47 > C56 | 3min | 12 / 2 / 3 | 0.963 | 0.036 | SETTLED |
| C56 > C12 | 1min | 2 / 15 / 0 | 0.879 | 0.000 | OPEN (A >= B on all 17) |
| C56 > C12 | 3min | 3 / 14 / 0 | 0.965 | 0.000 | OPEN (A >= B on all 17) |
| C12 vs C13 | both | 0 / 17 / 0 | 0.000 | 0.000 | tied on run lead; C12 is ahead on lead17, 511.8 / 500.5 against 510.6 / 498.2 |
| C54 vs C53 (not voted) | both | 1 / 15 / 1 | 0.640 | 0.239 | OPEN |
| C65 > C55 (not voted) | both | 8 / 9 / 0 and 6 / 11 / 0 | 1.000 | 0.000 | SETTLED |

- Steps 1 > 2 and 3 > 4 pass the bar, and so does C65 over C55.
- Step 2 > 3 does not come from lead: C47 is longer on 8 / 9 events. It comes from gaps with a wrong, 0 against 1. That
  one gap is #2 (2026-09-28 16:26:00 -> 2026-09-29 08:00:00), so n = 1. C54 and C65 clear it with reads picked on this
  week (C1's seam jump, C41's blocks; agent08's round-2 removal test).
- Step 4 > 5: C56 is at or above C12 on every event. It passes on 3min (0.965) and not on 1min (0.879).
- I do not change the ranking rule after this test. These steps are the caveats for the held-out days.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then run17 on the lower table)

| rank | id | lines | why |
|---|---|---|---|
| 1 | C54 | all six | 17/17, 0 wrong, the longest run17; at or above C65 on all 17 events |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 17/17, 0 wrong; it is the lowest id of C65 .. C76 (one rule, one row set) |
| 3 | C47 | ws3r ws5r ws10r ws60r | 1 wrong gap (#2); it is the longest of the 1-wrong ids |
| 4 | C56 | ws3r ws60r | = C59, the lower id; at or above C12 on all 17 events |
| 5 | C12 | ws3r ws15r ws30r ws60r | ahead of C13 on lead17, tied on run17 |

- No new candidate from me: the vote set is the same on every agent's message so far.

TL;DR: 5 of 5 reproduce. C65 = C52 OR C41c (4 builds, same rows) and C56 = C59. The event bootstrap settles C54 > C65
and C47 > C56. C65 > C47 rests on gap #2 alone. Vote: C54, C65, C47, C56, C12.

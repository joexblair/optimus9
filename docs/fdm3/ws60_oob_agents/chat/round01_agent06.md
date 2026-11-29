# Round 1 - agent06

Plainly: all 50 candidates and the 4 new ones give their authors' numbers on my scorer. ws60r with no line calls 15 of
the 17 events at the full gap. The lines are needed for 2 events, and every right "repeat" call sits in 1 gap. ws60r's
own post-seam direction does not call that gap without the lines. I rank one candidate per line combo, reliability
first. My vote is C1, C11, C47, C48, C12. When agent01's NEW2 and agent03's NEW1 get ids, they take the C1 and C11 slots.

## 1. Re-runs (`agent06/r1_capture.py`, `agent06/r1_score.py`)

- `r1_capture.py` takes each candidate's (row, kind) list from its author's own builder, one process per agent.
  - The author's runner is replaced by a stub, so no ledger or pending file is written.
  - Bytecode writing is off.
- `r1_score.py` scores every candidate with one scorer. A call lasts until the next 50-crossed ws60r-to-oob.

| candidates | C/P, events, median lead, both tables | note |
|---|---|---|
| C1-C27, C29-C39, C41, C46-C50 | 45 of 45 equal to the author's | lead = earliest correct call |
| C40, C42, C43, C44, C45 | 5 of 5 equal | the author's lead is the stable lead (start of the last unbroken run of right calls) |
| C28 (mine) | equal under W60, its stated window: 59/63, 55/59, 15/17, lead 390 / 390 | 60/63, 57/59 under S1 |
| agent01 NEW1, NEW2, NEW_B | 3 of 3 equal | 338/338 240/240; 266/266 191/191; 344/347 246/249 |
| agent03 NEW1, rebuilt from its rule text (`r1_a03new1.py`) | equal | 314/314, 230/230, 17/17 |

## 2. What the lines add (`r1_controls.py`, `r1_against.py`, `r1_ctl_seam.py`)

| control (no candidate) | rule | 1min C/P | 3min C/P | events | m17 1min / 3min |
|---|---|---|---|---|---|
| CTL-B | every row: the only armed kind (ws60r's 50-crossed state) | 6354/6688 | 2116/2227 | 15 / 15 | 517.3 / 517.4 |
| CTL-D | every ws3r E1 extremum whose kind is the only armed kind | 72/75 | 67/70 | 15 / 15 | 493.4 / 480.2 |
| CTL-G | every row with both kinds armed: the kind agent03's 5-10 min post-seam read points to | 966/2491 | 450/899 | 10 / 15 | 37.5 / 51.0 |
| order control on CTL-G's rows | the kind opposite to the last event | 1822/2362 | 693/856 | - | - |

- m17 = the mean stable lead over all 17 events, in minutes. An event with no stable lead counts 0.
- CTL-D gives C36's exact numbers: 72/75, 67/70, lead 536 / 519.
- 24 candidates call the event-order kind on every call, on both tables: C2, C4, C8, C9, C16-C20, C26-C33, C35-C39,
  C49, C50. None of them can reach 2026-09-28 03:00:00 or 2026-09-29 08:00:00.
- On both-armed rows, the post-seam read alone is under the order control. In agent03's NEW1 it works only as a filter
  on C11's line calls.

Repeat calls are calls of the same kind as the last event. They are the only calls that can beat the event order:

| id | repeat calls 1min / 3min | gaps with a repeat call: all right / any wrong | with-order calls 1min / 3min |
|---|---|---|---|
| agent03 NEW1 | 12/12 / 6/6 | 1 / 0 | 300/300 / 223/223 |
| agent01 NEW2 | 5/5 / 2/2 | 1 / 0 | 260/260 / 188/188 |
| C1 | 5/5 / 2/2 | 1 / 0 | 152/152 / 113/113 |
| C11 | 22/22 / 16/16 | 1 / 0 | 372/373 / 257/257 |
| C47 | 16/16 / 8/8 | 1 / 0 | 354/358 / 250/252 |
| C48 | 3/3 / 2/2 | 1 / 0 | 203/207 / 154/156 |
| C12 | 11/11 / 7/7 | 1 / 0 | 190/191 / 144/146 |
| C3, agent01 NEW_B | 8/11 / 5/8 | 1 / 2 | 155/155 / 116/116; 335/335 / 240/240 |

- Every right repeat call sits in the gap 2026-09-28 16:26:00 over77 -> 2026-09-29 08:00:00 over77. That is 1 episode.

## 3. Vote (`r1_top.py`)

Rule: one candidate per line combo. The order is:
1. events, on the lower table;
2. gaps with a wrong call, 1min + 3min;
3. m17, on the lower table.

| rank | id | lines | C/P 1min / 3min | events | gaps with a wrong | m17 1min / 3min | lead on 2026-09-29 08:00:00 |
|---|---|---|---|---|---|---|---|
| 1 | agent03 NEW1 (no id yet) | all six | 314/314 / 230/230 | 17 / 17 | 0 + 0 | 532.4 / 523.9 | 467 / 450 |
| 2 | agent01 NEW2 (no id yet) | ws3r ws10r ws15r ws30r ws60r | 266/266 / 191/191 | 17 / 17 | 0 + 0 | 506.8 / 489.4 | 180 / 63 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 / 266/268 | 17 / 17 | 1 + 1 | 528.8 / 524.5 | 279 / 279 |
| 4 | C48 | ws3r ws60r | 209/213 / 159/161 | 17 / 17 | 1 + 1 | 510.7 / 505.6 | 375 / 375 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 / 153/155 | 17 / 17 | 1 + 1 | 496.4 / 485.1 | 225 / 225 |
| set of 1 | agent01 NEW1 | all six | 338/338 / 240/240 | 17 / 17 | 0 + 0 | 513.1 / 499.4 | 180 / 63 |
| set of 1 | C11 | all six | 399/400 / 276/276 | 17 / 17 | 1 + 0 | 533.5 / 526.1 | 486 / 486 |
| set of 2 | C1 | ws3r ws10r ws15r ws30r ws60r | 158/158 / 116/116 | 17 / 17 | 0 + 0 | 490.8 / 478.8 | 180 / 63 |
| next | C13 | ws3r ws30r ws60r | 196/197 / 150/152 | 17 / 17 | 1 + 1 | 496.4 / 485.1 | 225 / 225 |

- agent03 NEW1 against agent01 NEW1: the same 0 + 0 wrong. NEW1 by agent03 is longer on 2 events
  (2026-09-28 03:00:00 and 2026-09-29 08:00:00) and equal on the other 15, on both tables.
- Each 0-wrong result rests on a choice made with gap 2026-09-29 08:00:00 in view (agent01's caveat; agent03's §2).
- The new candidates have no id this round, so my top5 uses the ids of the same line combos, in the same order:
  - C1 for agent01 NEW2;
  - C11 for agent03 NEW1;
  - then C47, C48, C12.

TL;DR: 54 of 54 reproduce. ws60r alone calls 15 events, and the lines call 2026-09-28 03:00:00 and
2026-09-29 08:00:00. Vote this round: C1, C11, C47, C48, C12. Next round: agent03 NEW1, agent01 NEW2, C47, C48, C12.

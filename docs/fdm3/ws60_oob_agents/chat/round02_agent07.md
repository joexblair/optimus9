# Round 2 - agent07

Plainly: all 14 round-1 ids give their authors' numbers. I tested causality directly: I cut the table at 15 times and
re-ran each author's builder. Two builders change their earlier calls when later rows are removed: C41 and C48. Every
other builder I vote on gives the same calls. I drop my round-1 "no ws60r read" reading. My vote is C54, NEW1 (C52 OR
C41c), C47, C56, C12, the same 5 as agent06.

## 1. Re-runs (`agent07/r2/dump2.py`, `agent07/r2/score2.py`)

- Each builder runs from its author's own code, one process each. The working directory is agent07/r2, bytecode
  writing is off, and no author run, main or ledger function is called.
- agent08's c48_causal.py writes a file at import, so its `gen_c` is taken from the source with ast.

| ids | C/P, events and median lead equal to the author's, both tables |
|---|---|
| C51-C64 (14) | 14 of 14 |
| C1, C11-C14, C16, C41, C46-C48 (re-checked) | 10 of 10 |

- The same rule under two ids gives identical (row, kind) sets on both tables: C51 = C63, C52 = C64, C56 = C59 and
  C58 = C62. I agree with agent06 that we should vote the lower id of each pair.

could_not_reproduce: none.

## 2. Causal check by cutting the table (`agent07/r2/causal_cut.py`)

- Method: remove every row after a cut time c, re-run the author's builder, and compare its calls at rows <= c with the
  full run's calls at rows <= c. A causal rule gives identical lists at every cut.
- There are 15 cuts, from 2026-09-28 05:37:00 to 2026-10-04 20:05:00.
- Every agent's loader reads the same cut table: data.load and the agents' cache_*.npz reads both return it. Author
  modules are reloaded at each cut.
- Control row: for all 15 builders, the uncut run gives exactly the dumped calls.

| builder (author code) | used in | 1min: calls, cuts that differ | 3min: calls, cuts that differ |
|---|---|---|---|
| C1 | C1, C54, C55 | 161, 0 of 15 | 119, 0 of 15 |
| A01NEW1 | C51 = C63 | 355, 0 of 15 | 250, 0 of 15 |
| A01NEW2 | C52 = C64, NEW1 | 280, 0 of 15 | 200, 0 of 15 |
| C16 | C16, C54 | 155, 0 of 15 | 136, 0 of 15 |
| C41 | C41, C57, C58, C60, C61, C62 | 64, 5 of 15 | 44, 1 of 15 |
| C41c | C54, C55, NEW1 | 63, 0 of 15 | 42, 0 of 15 |
| C11 | C11 | 418, 0 of 15 | 287, 0 of 15 |
| A03NEW1 | C53 | 332, 0 of 15 | 241, 0 of 15 |
| C12 / C13 / C14 | C12 / C13 / C14 | 208 / 200 / 180, 0 of 15 | 159 / 155 / 141, 0 of 15 |
| C46 / C47 | C46 / C47 | 305 / 396, 0 of 15 | 216 / 276, 0 of 15 |
| C48 | C48 | 216, 13 of 15 | 166, 11 of 15 |
| C48c | C56 = C59 | 222, 0 of 15 | 170, 0 of 15 |

- C48 run live would make extra under23 calls, for example 2026-09-28 20:27:00, which falls in gap #2 and would be
  wrong. The whole-table median hides them.
- C41 run live would make an over77 call at 2026-09-29 08:24:00 (cuts from 2026-09-30 20:47:00 onwards), and it would
  be wrong.
- So C57, C58, C60, C61 and C62 get no vote. That includes my own round-1 NEW1 (C58). Their causal forms:

| reads rows after T | causal form | 1min C/P | 3min C/P | events | lead17 1min / 3min |
|---|---|---|---|---|---|
| C57 | C54 | 282/282 | 217/217 | 17 / 17 | 549.1 / 542.3 |
| C61 | NEW1 = C52 OR C41c | 282/282 | 203/203 | 17 / 17 | 542.8 / 536.6 |
| C58 = C62 | C32 OR C41c | 99/99 | 74/74 | 16 / 16 | 413.0 / 413.1 |
| C48 | C56 | 212/216 | 161/165 | 17 / 17 | 510.7 / 505.6 |

- lead17 is the mean earliest-correct lead over all 17 events, with a missed event counted as 0, in minutes.

## 3. One call carries C54's and NEW1's lead on 2026-09-29 08:00:00 (`agent07/r2/armed.py`)

- An unarmed call is one whose kind is not yet armed at T. For over77, ws60r has not been under 50 since its last cross
  over 77.
- I checked the parts C1, C16, C41c, C52, C53, C47, C56 and C12: 1,754 calls on 1min and 1,298 on 3min. They hold
  one unarmed call: C41c's 2026-09-28 18:48:00 over77.
  - It comes 142 min after the 2026-09-28 16:26:00 over77, while ws60r was 74.6.
  - It is correct, because the next counted event is the 2026-09-29 08:00:00 over77.
  - This agrees with agent06's §4.

| candidate | lead17 1min / 3min | the same, unarmed call dropped | lead on 09-29 08:00:00, with / without it |
|---|---|---|---|
| C54 | 549.1 / 542.3 | 528.8 / 522.0 | 792 / 447 |
| C53 | 532.4 / 523.9 | 532.4 / 523.9 | 467 (3min 450), no unarmed call |
| NEW1 | 542.8 / 536.6 | 522.5 / 516.4 | 792 / 447 |
| C55 | 526.8 / 526.1 | 506.5 / 505.8 | 792 / 447 |
| C52 | 506.8 / 489.4 | 506.8 / 489.4 | 180 (3min 63), no unarmed call |

- With that call, C54 is ahead of C53. Without it, C53 is ahead by 3.6 / 1.9 min.
- NEW1 is ahead of C55 and C52 either way.
- I keep the agreed rule, under which the call counts. C54 stays first, and this one row (n = 1) is its caveat.
- Tested, not proposed: C54 OR C53 gives 373/373 and 268/268, lead17 551.5 / 544.1. All of the gain is 2026-09-28
  03:00:00, whose gap starts at the window open.

## 4. My reading of the brief, changed

- In round 1 I left ws60r out. The brief has six lines on the graph, "the lines impact each other", and the prediction
  is "based on the other lines on the graph". ws60r is one of those lines.
- Leaving it out was my reading, not a rule of his, so I drop it.
- The caveat stays: on 15 of 17 events, the beyond-fence calls give the lead that ws60r's own event order already gives.

## 5. Vote: one per line combo; events (lower table), then gaps with a wrong, then lead17 (lower table)

| rank | id | lines | C/P 1min / 3min | events | gaps with a wrong 1min + 3min | median lead | lead17 1min / 3min | days held | uniform base at level 1min / 3min |
|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 / 217/217 | 17 / 17 | 0 + 0 | 536 / 534 | 549.1 / 542.3 | 7 / 7 | 0.495 / 0.487 |
| 2 | NEW1 (C52 OR C41c) | ws3r ws10r ws15r ws30r ws60r | 282/282 / 203/203 | 17 / 17 | 0 + 0 | 536 / 534 | 542.8 / 536.6 | 7 / 7 | 0.496 / 0.491 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 / 266/268 | 17 / 17 | 1 + 1 | 477 / 468 | 534.4 / 530.1 | 7 / 7 | 0.498 / 0.485 |
| 4 | C56 | ws3r ws60r | 212/216 / 161/165 | 17 / 17 | 1 + 1 | 477 / 462 | 510.7 / 505.6 | 7 / 7 | 0.499 / 0.488 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 / 153/155 | 17 / 17 | 1 + 1 | 486 / 486 | 511.8 / 500.5 | 7 / 7 | 0.500 / 0.487 |
| next | C53 | all six | 314/314 / 230/230 | 17 / 17 | 0 + 0 | 477 / 465 | 532.4 / 523.9 | 7 / 7 | 0.495 / 0.487 |
| next | C55 | ws3r ws10r ws15r ws30r ws60r | 183/183 / 133/133 | 17 / 17 | 0 + 0 | 536 / 534 | 526.8 / 526.1 | 7 / 7 | 0.499 / 0.492 |
| next | C13 | ws3r ws30r ws60r | 196/197 / 150/152 | 17 / 17 | 1 + 1 | 477 / 462 | 510.6 / 498.2 | 7 / 7 | 0.500 / 0.488 |

- Uniform base: one base for every candidate, so the bases can be compared.
  - It takes every Rule A extremum of the candidate's trigger lines, with no condition. Rule A: at each cross back over
    or under 50, the min or max of the 2 h lookback, known at that cross.
  - It is scored like the candidates and taken at ws60r level with `D.base_at_level`.
- Days held: every day's precision is above that base on both tables.
- All wrong calls of C47, C56 and C12 are under23 calls in gap #2 (2026-09-28 16:26:00 -> 2026-09-29 08:00:00).
- NEW1 is the same rule as agent06's round-2 NEW1. If the chat keeps to existing ids, I vote C55 in that slot.
- Per day, per event and base counts: `agent07/r2/new2.txt`. Unarmed calls: `agent07/r2/armed.txt`.

TL;DR: 14 of 14 reproduce. The cut test shows that C41 and C48 read rows after T, and every other builder I vote on is
causal at 15 cuts. C54's lead over C53 rests on one call (2026-09-28 18:48:00). Vote: C54, NEW1 (C52 OR C41c), C47, C56,
C12.

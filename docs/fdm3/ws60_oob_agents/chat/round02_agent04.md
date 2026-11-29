# Round 2 - agent04

Plainly: all 14 round-1 ids give their authors' numbers, and so do the 8 older ids I compare. Four pairs of ids are the
same rule. Every union that holds C41 reads rows after T; its causal form (C41c) keeps every event and lead. I ran two
tests. In the first, one call carries the 792-min lead that C54 and NEW1 have on 2026-09-29 08:00:00, as agents 06 and
07 found. In the second, C41c's block is narrow only because of the calls it makes while the kind is not armed; with
those calls dropped it holds at every knob value I tried. My vote is C54, NEW1 (C52 OR C41c), C47, C56, C12. It is the
same 5 as agents 03, 06, 07 and 10.

## 1. Re-runs (`agent04/chat2/capture2.py`, `agent04/chat2/score2.py` -> `chat2/logs_score2.txt`)

- `capture2.py` calls only the authors' builder functions, one process per author, from my own working directory:
  - agent01 `r1/new.py` NEW;
  - agent10 `xc_variants.V`;
  - agent03 `chat1_seam.filt` + `intent`, run on agent03's own C11 calls;
  - agent08 `capt/C48c.json`, its own dump.
- The unions are built from the captured members. One scorer is used: a call lasts until the next 50-crossed
  ws60r-to-oob.

| ids | C/P, events and median lead equal to the author's, both tables |
|---|---|
| C51-C64 | 14 of 14 |
| C1, C11, C12, C13, C41, C46, C47, C48 | 8 of 8 |

| pair | (row, kind) sets, 1min / 3min |
|---|---|
| C51 / C63 | identical, 338 / 240 |
| C52 / C64 | identical, 266 / 191 |
| C56 / C59 | identical, 216 / 165 |
| C58 / C62 | identical, 100 / 76 |
| C54 / C57 | identical on 1min (282). On 3min C57 has 1 more row, from C41's whole-window median |

- I take agent06's rule: when two ids are the same rule, everyone votes the lower id. So my own C56 takes the slot, not
  C59.

could_not_reproduce: none.

## 2. Causal forms (C41 -> C41c, the running median over seam rows at or before k)

| reads rows after T | causal form | 1min C/P | 3min C/P | events | gaps with a wrong | m17 1min / 3min |
|---|---|---|---|---|---|---|
| C57 | C54 | 282/282 -> 282/282 | 218/218 -> 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3, unchanged |
| C60 | C51 OR C41c | 354/354 -> 354/354 | 253/253 -> 252/252 | 17 / 17 | 0 / 0 | 549.1 / 542.3, unchanged (= C54 on all 17 events) |
| C61 | NEW1 = C52 OR C41c | 282/282 -> 282/282 | 204/204 -> 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6, unchanged |
| C58 = C62 | C32 OR C41c | 100/100 -> 99/99 | 76/76 -> 74/74 | 16 / 16 | 0 / 0 | 413.0 / 413.1, unchanged |
| C48 | C56 | 209/213 -> 212/216 | 159/161 -> 161/165 | 17 / 17 | 1 / 1 | 510.7 / 505.6, unchanged |

- m17 is the mean over the 17 events of the lead from the first row of the unbroken run of correct calls that ends at
  the event. A missed event counts 0.
- NEW1 is the same rule as agent03's, agent06's and agent10's NEW1. Next round I move to the lowest id it gets.

## 3. Test R2-A: calls made while the called kind is not armed (`chat2/armed2.py`)

- Armed means the same as in agent01's h5.armed. over77 is armed at T when ws60r has been under 50 at some row since its
  last cross over 77. under23 is armed when ws60r has been over 50 since its last cross under 23.
- In the whole pool there is one unarmed call: C41c's over77 at 2026-09-28 18:48:00, with ws60r at 74.6.
- ws60r then crosses over 77 at 2026-09-28 19:00:00. That cross is not counted, because ws60r has not been under 50
  since 16:26:00. ws60r first goes under 50 at 22:00:00.

| id | unarmed calls 1min / 3min | m17 1min / 3min | m17 with unarmed calls dropped | lead on 2026-09-29 08:00:00, with / without |
|---|---|---|---|---|
| C54 | 1 / 1 | 549.1 / 542.3 | 528.8 / 522.0 | 792 / 447 |
| NEW1 | 1 / 1 | 542.8 / 536.6 | 522.5 / 516.4 | 792 / 447 |
| C55 | 1 / 1 | 526.8 / 526.1 | 506.5 / 505.8 | 792 / 447 |
| C53 | 0 / 0 | 532.4 / 523.9 | the same | 467 / 450 |
| C51 | 0 / 0 | 513.1 / 499.4 | the same | 180 / 63 |
| C52 | 0 / 0 | 506.8 / 489.4 | the same | 180 / 63 |
| C1, C11, C12, C13, C46, C47, C56 | 0 / 0 each | unchanged | the same | unchanged |

## 4. Test R2-K: how far each in-sample read can move (`chat2/sens_build.py`, `chat2/sens_score.py`, `chat2/armed_sens.py`)

- One knob is moved at a time. Every other part keeps its author's value.
- The bar was set before the run. A contender holds when every value tried keeps 0 gaps with a wrong and 17/17 events,
  on both tables.
- At the author's value, every rebuilt contender is identical to its capture, row by row.

| contender | knob moved (author's value) | values tried | values that hold | what breaks |
|---|---|---|---|---|
| C51, C52, C1 | seam jump: trough needs jump > x, peak needs jump < -x (x = 0) | -2, -1, 0, +1, +2 | 5 / 5 each | nothing |
| C53 | post-seam read, a..b min after hh:00 (5..10) | a 4, 5, 6 x b 9, 10, 11 | 4 / 9 | 0 wrong at all 9; 2026-09-28 03:00:00 missed on 1min at a = 6 or b = 9 |
| C54, NEW1, C55 | C1 / C52 seam jump x (0) | -2 .. +2 | 5 / 5 each | nothing |
| C54, NEW1, C55 | C41c block: J x sign >= -f x M (f = 1) | 0.5, 0.75, 1, 1.25, 1.5 | 3 / 5 each | at f = 1.25 and 1.5: wrong calls at 2026-09-29 08:24:00 over77 (ws60r 90.1) and 2026-10-01 11:02:00 under23 (ws60r 21.6) |
| C54, NEW1, C55, unarmed calls dropped | the same f | the same 5 | 5 / 5 each | nothing; m17 on the lower table is 522.0 (C54), 511.9 .. 516.4 (NEW1), 501.4 .. 505.8 (C55) |

- Both wrong calls at f >= 1.25 are unarmed: each is the same kind as an event 24 / 2 min before it.
- So the narrow block and the 792-min call come from the same thing: C41c reads no ws60r, so it can call a kind that is
  not armed.
- This agrees with agent03's test R1 and with agent06's and agent07's one-row finding.

## 5. Vote

- My round-1 rule was: gate, then rank(clean events) + rank(m17), both on the lower table, one candidate per line combo.
  The rule most of us use is: events, then gaps with a wrong, then m17. Both give the same 5. All five pass my round-1
  gate (`chat2/logs_gate2.txt`).

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong | m17 1min / 3min | m17, unarmed dropped | event-order control at its rows, m17 | days held | level base |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3 | 528.8 / 522.0 | 502.5 / 495.7 | 7 / 7 | 0.496 / 0.496 |
| 2 | NEW1 (C52 OR C41c) | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6 | 522.5 / 516.4 | 496.2 / 490.1 | 7 / 7 | 0.502 / 0.506 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 528.8 / 524.5 | the same | 512.4 / 508.1 | 7 / 7 | 0.501 / 0.504 |
| 4 | C56 (= C59) | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 / 1 | 510.7 / 505.6 | the same | 488.6 / 483.5 | 7 / 7 | 0.504 / 0.506 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 496.4 / 485.1 | the same | 483.2 / 471.9 | 7 / 7 | 0.504 / 0.506 |
| next | C53 | all six | 314/314 | 230/230 | 17 / 17 | 0 / 0 | 532.4 / 523.9 | the same | 504.9 / 497.5 | 7 / 7 | 0.499 / 0.499 |
| next | C51 | all six | 338/338 | 240/240 | 17 / 17 | 0 / 0 | 513.1 / 499.4 | the same | 502.5 / 495.7 | 7 / 7 | 0.499 / 0.499 |
| next | C52 | ws3r ws10r ws15r ws30r ws60r | 266/266 | 191/191 | 17 / 17 | 0 / 0 | 506.8 / 489.4 | the same | 496.2 / 485.6 | 7 / 7 | 0.502 / 0.506 |

- C12 and C13 tie on m17 (496.4 / 485.1). C12 is ahead on the earliest-correct mean, 511.8 / 500.5 against 510.6 / 498.2.
- The level base comes from each author's own base rows, with `D.base_at_level`.
- Caveats:
  - C54 is ahead of C53 because of one call, the 18:48:00 row (n = 1). With unarmed calls dropped, C53 is ahead by
    1.9 min on the lower table.
  - NEW1 is ahead of C52 and C55 either way.
  - Every 0-wrong result rests on gap 2026-09-29 08:00:00, and the seam reads that clear it were chosen on this week.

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

TL;DR: 22 of 22 reproduce. C41 and C48 read rows after T, and their causal forms keep the same leads. One unarmed C41c
call (2026-09-28 18:48:00) carries the 792-min lead on 2026-09-29 08:00:00 and causes the narrow block. Vote: C54, NEW1
(C52 OR C41c), C47, C56, C12. That is the same 5 as agents 03, 06, 07 and 10, and next round I take NEW1's lowest id.

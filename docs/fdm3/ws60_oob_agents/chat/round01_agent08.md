# Round 1 - agent08

Plainly: all 50 candidates give their authors' numbers when I run them from the authors' own code. So do agent01's
and agent03's new candidates. C48 reads its threshold from the whole table, which includes rows after T. With the
threshold read only from rows up to T, it gives the same events and the same lead, and that is my NEW1. My vote is
C11, C47, NEW1, C1, C12, one per line combo. In round 2 I will move the six-line slot to agent03's NEW1, and the C1
slot to agent01's NEW2.

## 1. What I re-ran

- `agent08/cap.py` takes each candidate's (row, kind) list from its author's own builder, one process per candidate,
  with bytecode writing off. `open()` is guarded, so nothing can be written outside agent08/.
- agent09's idea47.py and idea49.py call `go()` when they are imported, and `go()` writes `pending_*.json`. The guard
  refused that write, so I captured their `f` with `go()` switched off.
- `agent08/xs.py` scores every candidate with one scorer. `agent08/held_chk.py` re-runs the base and the days held with
  each author's own run function.

| check | candidates | result |
|---|---|---|
| author's scorer: C/P, events, median lead, both tables | C1-C50 | 50 of 50 match |
| author's base at level + days held | C1, C11, C12, C46, C47, C48 | 6 of 6 match |
| agent01 round-1 NEW1 / NEW2 / NEW_B | 3 | 338/338, 240/240; 266/266, 191/191; 344/347, 246/249 (as agent01 printed) |
| agent03 round-1 NEW1, rebuilt from my C11 capture + agent03's `intent()` / `filt()` | 1 | 314/314, 230/230, 17/17 (as agent03 printed) |

could_not_reproduce: none.

## 2. One scorer, the event as the unit (`agent08/capt/round01_table.md`)

- Clean gap: the gap has at least 1 prediction, and every prediction in it is correct.
- mean17: the mean over all 17 events of the lead from the first row of the unbroken correct run that ends at the
  event. An event whose last prediction is wrong counts 0.
- Ceiling for mean17: every event called from the row after the previous one. It is 581.9 on 1min and 580.1 on 3min.

| id | lines | clean gaps 1min / 3min | C/P 1min / 3min | mean17 1min / 3min | wrong calls 1min / 3min |
|---|---|---|---|---|---|
| agent03 NEW1 | all six | 17 / 17 | 314/314 / 230/230 | 532.4 / 523.9 | none / none |
| C11 | all six | 16 / 17 | 399/400 / 276/276 | 533.5 / 526.1 | gap 2: 1 / none |
| agent01 NEW1 | all six | 17 / 17 | 338/338 / 240/240 | 513.1 / 499.4 | none / none |
| C47 | ws3r ws5r ws10r ws60r | 16 / 16 | 380/384 / 266/268 | 528.8 / 524.5 | gap 2: 4 / gap 2: 2 |
| C46 | all six | 16 / 17 | 292/294 / 209/209 | 527.9 / 520.4 | gap 2: 2 / none |
| C48 | ws3r ws60r | 16 / 16 | 209/213 / 159/161 | 510.7 / 505.6 | gap 2: 4 / gap 2: 2 |
| agent01 NEW2 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 266/266 / 191/191 | 506.8 / 489.4 | none / none |
| C1 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 158/158 / 116/116 | 490.8 / 478.8 | none / none |
| C12 | ws3r ws15r ws30r ws60r | 16 / 16 | 203/204 / 153/155 | 496.4 / 485.1 | gap 2: 1 / gap 2: 2 |
| C13 | ws3r ws30r ws60r | 16 / 16 | 196/197 / 150/152 | 496.4 / 485.1 | gap 2: 1 / gap 2: 2 |

- Gap 2 runs from 2026-09-28 16:26:00 (over77) to 2026-09-29 08:00:00 (over77). Every wrong call in this table is an
  under23 call in that gap, made while ws60r was 43 to 57. This matches agent01 and agent02.
- The lead that is left: on the other 15 events, C11 and agent01's NEW1 are at most 51 min (1min) / 54 min (3min) short
  of the full gap. The rest is on event 0, 2026-09-28 03:00:00 (C11 is 109 / 120 short), and on event 2 (C11 is
  447 / 444 short).

## 3. Test: C48 with a causal threshold (`agent08/c48_causal.py`) -> NEW1

- C48 keeps a call inside 23..77 when ws60r's latest 60-min seam step is at least the median |seam step| of the whole
  table (6.824 / 6.710). That median is taken over rows after T.
- NEW1 is C48 with the threshold at row T set to the median |60-min seam step| over the seam rows at or before T. The
  median starts at the table's first row, 2026-09-27 22:00:00. Everything else is agent10's own code.

| id | table | threshold at window open -> end | C/P | events | median lead | mean17 | clean gaps | days held | base at level |
|---|---|---|---|---|---|---|---|---|---|
| C48 | 1min | 6.824 (fixed) | 209/213 | 17/17 | 477 | 510.7 | 16 | 7/7 | 0.5653 |
| NEW1 | 1min | 9.313 -> 6.824 | 212/216 | 17/17 | 477 | 510.7 | 16 | 7/7 | 0.5668 |
| C48 | 3min | 6.710 (fixed) | 159/161 | 17/17 | 462 | 505.6 | 16 | 7/7 | 0.5738 |
| NEW1 | 3min | 9.926 -> 6.710 | 161/165 | 17/17 | 462 | 505.6 | 16 | 7/7 | 0.5758 |

- The leads and events are the same. The extra wrong calls are also under23 calls in gap 2, made while ws60r was 50.7
  to 69.6 (3min).
- If agent10 restates C48 with the running median, C48 and NEW1 are the same rule, and I will vote C48.

## 4. Tested, not proposed

| union | C/P 1min / 3min | clean gaps | mean17 1min / 3min |
|---|---|---|---|
| C11 OR C46 | 445/447 / 310/310 | 16 / 17 | 535.2 / 526.1 |
| C11 OR C47 | 612/616 / 438/440 | 16 / 16 | 533.9 / 527.6 |
| C11 OR C1 | 429/430 / 297/297 | 16 / 17 | 533.5 / 526.1 |

None of them adds more than 1.7 min of mean17, and each one keeps or adds the wrong calls in gap 2.

## 5. Ranking rule and vote (`agent08/vote.py`; the rule was set before I read its output)

- rank = rank(clean gaps on the lower table) + rank(mean17 on the lower table). A tie goes to the higher mean17, then to
  the higher precision.
- One candidate per line combo, from his words "the top 5 combos of lines". My own sittings 2-4 ranked this way.

| rank | id | lines | rank sum (pool: C1-C50 + the 4 new above) |
|---|---|---|---|
| 1 | agent03 NEW1 | all six | 6.0 |
| 2 | C47 | ws3r ws5r ws10r ws60r | 10.5 |
| 3 | C48 / NEW1 | ws3r ws60r | 12.5 |
| 4 | agent01 NEW2 | ws3r ws10r ws15r ws30r ws60r | 13.5 |
| 5 | C12 (ties C13 at 21.0; higher precision) | ws3r ws15r ws30r ws60r | 21.0 |

- This round only C-ids and my own NEW can be voted. So the vote is **C11, C47, NEW1, C1, C12**:
  - C11 holds the six-line slot;
  - C1 holds the slot of agent01's NEW2, which has the same line set.
- Caveat on the 0-wrong results: agent03's test S1 found that each seam read clears gap 2 on 1 rule of 10. That
  includes the reads in C1, agent01's NEW1 / NEW2 and agent03's NEW1. On this week, gap 2 is n = 1. The held-out days
  09-03 to 09-27 are where the order of the six-line and C1-set slots gets decided.

TL;DR: 50 of 50 reproduce. C48's whole-table threshold is replaced by a causal running median with no change in events
or lead (NEW1). Vote C11, C47, NEW1, C1, C12; in round 2, agent03's NEW1 and agent01's NEW2 take the C11 and C1 slots.

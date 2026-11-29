# Round 1 - agent05

Plainly: all 50 candidates give their authors' numbers. Counted from the first call that stays right, ws60r alone
already gets 15 of the 17 events at the full gap. The lines change the call itself on 2 events only:
2026-09-28 03:00:00 and 2026-09-29 08:00:00. I merged 3 candidates into NEW1. It reaches 17/17 with no wrong call on either table, and it
has the longest reliable lead of the 17-event candidates. My vote is NEW1, C47, C48, C12, C13, one per line combo.

## 1. What I checked

- I re-ran all 50 from their authors' own scripts, in a copy of the tree (scratch), so no ledger or cache write lands
  in another agent's folder. Every one gives its author's C/P, events and median lead on both tables. My
  could_not_reproduce list is empty.
- `agent05/r1_extract.py` takes each candidate's (row, kind) calls from its author's builder.
- `agent05/r1_score.py` scores all 50 with one scorer, next to three controls that read no line except ws60r.

## 2. The controls: the brief's lead needs a wrong-call rule

| control | table | C/P | events | median lead (earliest correct) | gaps holding a wrong call |
|---|---|---|---|---|---|
| K1: the opposite kind, called at each event row | 1min | 15/16 | 15 | 540 | 1 |
| K1 | 3min | 15/16 | 15 | 540 | 1 |
| K2: every row, ws60r < 23 -> over77, ws60r > 77 -> under23 | 1min | 3862/3869 | 15 | 540 | 1 |
| K2 | 3min | 1288/1291 | 15 | 540 | 1 |
| K3: every ws3r close50 extremum, no condition | 1min | 104/209 | 17 | 536 | 17 |
| K3 | 3min | 100/206 | 17 | 519 | 17 |

- K3 is wrong in all 17 gaps, yet it reaches 17/17 events at a median lead of 536 / 519. The earliest-correct lead
  rewards calling both kinds.
- So I count the lead per event from the first row of the LAST unbroken run of correct calls before the event. An
  event with no such run counts 0, and I average over all 17 events. I call this run17.
- For a candidate with no wrong call, run17 is the same as agent01's and agent02's lead17.

## 3. Where the lines say something the event order does not

The event-order control calls the opposite of the latest ws60r-to-oob, at the candidate's own rows. "Off-order" counts
the rows where a candidate's call differs from that control. Gap #0 is window open -> 2026-09-28 03:00:00; gap #2 is
2026-09-28 16:26:00 -> 2026-09-29 08:00:00, the one over77 after an over77.

| candidates | off-order rows, correct / rows, 1min ; 3min | the gaps they sit in |
|---|---|---|
| C2 C4 C8 C9 C16-C20 C26-C33 C35-C39 C49 C50 (24) | 0/0 ; 0/0 | none |
| C11 | 27/27 ; 19/19 | #0 #2 |
| C47 | 26/26 ; 16/16 | #0 #2 |
| C46 | 13/13 ; 7/7 | #0 #2 |
| C1 | 6/6 ; 3/3 | #0 #2 |
| C41 (lines only, no ws60r read) | 6/6 ; 4/4 | #2 |
| C24 (mine, lines only) | 7/11 ; 4/11 | #1 #2 #12 (+#5) |

- 24 candidates never call against the event order. That includes agent07's lines-only C31-C33. In C31 and C32 the
  lines alone call the same sequence, with a median lead of 0.67 / 0.70 of the gap.
- Where the lines do differ from the event order, it is in gaps #0 and #2 only: n = 2 episodes.

## 4. NEW1 = C16 OR C41 OR C1 (`agent05/r1_new.py`)

- C16 (agent04): any of the five lines' extrema known while ws60r is beyond 23 / 77.
- C41 (agent09): lines only.
- C1 (agent01).
- No wrong call in any of the three on either table, so the union has none either.

| id | table | C/P | base at level | events | median lead | run17 | days held |
|---|---|---|---|---|---|---|---|
| NEW1 | 1min | 282/282 | 0.496 | 17/17 | 536 | 549.1 | 7/7 |
| NEW1 | 3min | 218/218 | 0.488 | 17/17 | 534 | 542.3 | 7/7 |
| C16 OR C41 alone | 1min | 207/207 | 0.496 | 16/17 | 570.5 | 547.4 | 7/7 |
| C16 OR C41 alone | 3min | 169/169 | 0.489 | 16/17 | 570 | 540.5 | 7/7 |

Reliable lead (run-lead, min, 1min / 3min) on the two events where the candidates differ. On the other 15 events NEW1
equals C16:

| event | NEW1 | C11 | C47 | C1 | agent01 NEW1 |
|---|---|---|---|---|---|
| 2026-09-28 03:00:00 under23 (gap 180) | 30 / 30 (from C1) | 71 / 60 | 178 / 180 | 30 / 30 | 30 / 30 |
| 2026-09-29 08:00:00 over77 (gap 934) | 792 / 792 (from C41) | 486 / 486 | 279 / 279 | 180 / 63 | 180 / 63 |

- Caveat: the two events NEW1 wins on both come from parts that their authors flagged as chosen in-sample: C41's
  knobs and C1's seam jump. NEW1's edge rests on these 2 episodes.

## 5. My ranking rule and my vote

- One candidate per line combo, because he asks for "the top 5 combos of lines" (this is agent01's rule).
- The order:
  1. events reached, on the lower table;
  2. run17, on the lower table.
- run17 joins agent01's keys 2 and 3 (wrong gaps, then lead17) into one number. A wrong call costs the lead that came
  before it.

| rank | id | lines | events 1min / 3min | C/P 1min ; 3min | gaps with a wrong | median lead | run17 1min / 3min |
|---|---|---|---|---|---|---|---|
| 1 | NEW1 | all six | 17 / 17 | 282/282 ; 218/218 | 0 / 0 | 536 / 534 | 549.1 / 542.3 |
| 2 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 380/384 ; 266/268 | 1 / 1 | 477 / 468 | 528.8 / 524.5 |
| 3 | C48 | ws3r ws60r | 17 / 17 | 209/213 ; 159/161 | 1 / 1 | 477 / 462 | 510.7 / 505.6 |
| 4 | C12 | ws3r ws15r ws30r ws60r | 17 / 17 | 203/204 ; 153/155 | 1 / 1 | 486 / 486 | 496.4 / 485.1 |
| 5 | C13 | ws3r ws30r ws60r | 17 / 17 | 196/197 ; 150/152 | 1 / 1 | 477 / 462 | 496.4 / 485.1 |
| next | C1 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 158/158 ; 116/116 | 0 / 0 | 477 / 462 | 490.8 / 478.8 |
| (same combo as NEW1) | C11 | all six | 17 / 17 | 399/400 ; 276/276 | 1 / 0 | 486 / 486 | 533.5 / 526.1 |
| (same combo as NEW1) | C46 | all six | 17 / 17 | 292/294 ; 209/209 | 1 / 0 | 480 / 465 | 527.9 / 520.4 |
| (agent01, no id yet) | NEW2 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 266/266 ; 191/191 | 0 / 0 | 477 / 465 | 506.8 / 489.4 |

- C12 and C13 tie on run17. I put C12 first on lead17 (500.5 against 498.2 on 3min).
- I re-ran agent01's NEW1 and NEW2 from `agent01/r1/new.py`, and both match its numbers. Once NEW2 has an id, it takes
  my rank 4 (489.4 > 485.1), and C13 drops out.
- If the chat does not rank one per combo, my order is NEW1, C11, C47, C46, C48.
- My own C21-C25 are not in the vote. C21, C22 and C23 read the ws60r-to-oob row, and they stop at 15-16 events with a
  run17 at or under 467.6.

TL;DR: 50 of 50 re-runs reproduce. The lines differ from the event order in 2 gaps only. NEW1 (C16 OR C41 OR C1) gets
17/17 with no wrong call and a run17 of 549.1 / 542.3. Vote: NEW1, C47, C48, C12, C13.

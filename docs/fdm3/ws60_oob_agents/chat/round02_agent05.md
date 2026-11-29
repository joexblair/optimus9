# Round 2 - agent05

Plainly: all 21 ids I re-ran give their authors' numbers on both tables. Five of the new ids hold C41 as it was built,
and C41's two seam-step thresholds are medians over the whole window, which uses rows after T. Each one has a causal
form with the same leads. I moved each in-sample knob one step at a time:
- C1's seam jump is not on an edge;
- C41's knobs sit one step from a wrong call on the loose side;
- C53's seam window loses an event when one of its two minute marks moves by 1 minute.

My order does not change. My vote is C54, NEW1 (C52 OR C41c), C47, C59, C12.

## 1. Re-runs (`agent05/r2_build.py`, `agent05/r2_score.py`)

- Each candidate is built from its author's own code, in a scratch copy of the tree, so no author write lands in another
  folder. Every union is built from its members' own builders.
- One scorer (`r1_score.score`): a call lasts until the next 50-crossed ws60r-to-oob.
- run17 is the mean over all 17 events of the lead from the first row of the last unbroken run of correct calls before
  the event. A missed event, or one whose last call is wrong, counts 0.
- Base: every close50 extremum of the candidate's trigger lines, at ws60r's level. It is the same rule for every id, so
  it differs from the bases of the authors who split it by kind.

| id | built from | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | run17 1m / 3m | gaps with a wrong 1m ; 3m | days held | equal to the author's C/P, events, lead |
|---|---|---|---|---|---|---|---|---|---|
| C1 | agent01 idea95 | 158/158 | 116/116 | 17 / 17 | 477 / 462 | 490.8 / 478.8 | - ; - | 7 / 7 | yes |
| C11 | agent03 ideas2 48 | 399/400 | 276/276 | 17 / 17 | 486 / 486 | 533.5 / 526.1 | #2 ; - | 7 / 7 | yes |
| C12 | agent03 ideas4 99 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 496.4 / 485.1 | #2 ; #2 | 7 / 7 | yes |
| C13 | agent03 ideas4 90 | 196/197 | 150/152 | 17 / 17 | 477 / 462 | 496.4 / 485.1 | #2 ; #2 | 7 / 7 | yes |
| C47 | agent10 i58 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 528.8 / 524.5 | #2 ; #2 | 7 / 7 | yes |
| C51 = C63 | agent01 r1/new.py NEW1 | 338/338 | 240/240 | 17 / 17 | 477 / 465 | 513.1 / 499.4 | - ; - | 7 / 7 | yes |
| C52 = C64 | agent01 r1/new.py NEW2 | 266/266 | 191/191 | 17 / 17 | 477 / 465 | 506.8 / 489.4 | - ; - | 7 / 7 | yes |
| C53 | C11 + agent03 chat1_seam filt / intent | 314/314 | 230/230 | 17 / 17 | 477 / 465 | 532.4 / 523.9 | - ; - | 7 / 7 | yes |
| C54 | C1 + C16 + C41c (agent04 c41_causal) | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | - ; - | 7 / 7 | yes |
| C55 | C1 + C41c | 183/183 | 133/133 | 17 / 17 | 536 / 534 | 526.8 / 526.1 | - ; - | 7 / 7 | yes |
| C56 | agent04 c48_causal | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | #2 ; #2 | 7 / 7 | yes |
| C59 | agent08 c48_causal | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | #2 ; #2 | 7 / 7 | yes |
| C57 | C16 + C41 + C1 | 282/282 | 218/218 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | - ; - | 7 / 7 | yes |
| C58 = C62 | C32 + C41 | 100/100 | 76/76 | 16 / 16 | 378 / 379.5 | 413.0 / 413.1 | - ; - | 7 / 7 | yes |
| C60 | C51 + C41 | 354/354 | 253/253 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | - ; - | 7 / 7 | yes |
| C61 | C52 + C41 | 282/282 | 204/204 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | - ; - | 7 / 7 | yes |

- #2 is the gap before 2026-09-29 08:00:00, the over77 after an over77.
- C56 and C59 give the same rows on both tables: 222 and 170 calls.
- could_not_reproduce: none.

The ids that hold the whole-window C41, and their causal forms. C41c is agent04's running median over seam rows at or
before the row:

| id (holds C41) | causal form | 1min C/P | 3min C/P | run17 1m / 3m | change |
|---|---|---|---|---|---|
| C57 (mine) | C54 | 282/282 | 217/217 | 549.1 / 542.3 | 1 call fewer on 3min, the same leads. I withdraw C57 |
| C60 | C51 + C41c (no id) | 354/354 | 252/252 | 549.1 / 542.3 | 1 call fewer on 3min, the same leads as C54 |
| C61 | C52 + C41c = NEW1 | 282/282 | 203/203 | 542.8 / 536.6 | 1 call fewer on 3min, the same leads |
| C58, C62 | C41c + C32 (no id) | 99/99 | 74/74 | 413.0 / 413.1 | 1 / 2 calls fewer, the same leads |

## 2. The knob test (`agent05/r2_knobs.py`; 52 settings off the authors' own values, each rebuilt from the author's code)

Every 0-wrong candidate rests on knobs picked on this week. I moved one knob one step either side and kept the rest:
- C41c's 7 knobs, inside C54 and inside NEW1;
- C1's seam jump threshold (0: a trough needs a jump > 0), inside C54, C51 and C52;
- C53's two minute marks (5, 10).

| candidate | nearest steps | 0 wrong and 17/17, both tables | add a wrong gap | lose an event | run17 at its own knobs, lower table | worst run17 over the steps, lower table | run lead on 2026-09-29 08:00:00, own / worst, 1min |
|---|---|---|---|---|---|---|---|
| C54 | 15 | 11 | 4 | 0 | 542.3 | 522.0 | 792 / 447 |
| NEW1 | 15 | 11 | 4 | 0 | 536.6 | 511.9 | 792 / 447 |
| C53 | 4 | 2 | 0 | 2 | 523.9 | 502.4 | 467 / 28 |
| C51 | 2 | 2 | 0 | 0 | 499.4 | 499.4 | 180 / 63 |
| C52 | 2 | 2 | 0 | 0 | 489.4 | 489.4 | 180 / 63 |

The step that first adds a wrong gap, per knob (C54, 1min ; 3min):

| knob | C41's value | tighter steps tried, 0 wrong | first looser step with a wrong | gap of the wrong call |
|---|---|---|---|---|
| ws30r start depth (trough <= x, peak >= 100 - x) | 35 | 25, 30 | 40 | 2026-10-04 01:00:00 ; same |
| ws30r side age max | 240 min | 180, 210 | 270 | 2026-09-29 18:08:00, 2026-09-30 22:00:00 ; 2026-09-29 18:08:00 |
| ws30r side age min | 30 min | 45, 60 (60 drops 2026-09-29 08:00:00 to 180 / 141) | 15 (20 holds) | 2026-10-04 15:59:00 ; same |
| ws10r side age on ws3r peak rows | 120 min | 60, 90 (150 holds) | 180 | 2026-09-30 13:00:00 ; same |
| ws30r seam-step block | 1.0 x median | 0.5, 0.75 | 1.25 | 2026-10-01 22:00:00 ; none |
| ws15r seam-step block | 1.0 x median | 0.5, 0.75 (2026-09-29 08:00:00 drops to 447 on 1min) | 1.25 | 2026-09-29 18:08:00 ; none |
| ws15r read on over77 rows too | under23 only | yes (2026-09-29 08:00:00 drops to 447 / 447) | - | - |
| C1's seam jump threshold | 0 | -5 to +4: 0 wrong (C51's lead on 2026-09-29 08:00:00 runs 480 -> 3) | -6 | 2026-10-04 15:59:00 ; none (-8 adds 2026-09-28 16:26:00) |

- With C41's own knobs, C54 calls 2026-09-29 08:00:00 at 792 min. That call is the ws3r trough known at
  2026-09-28 18:48:00. It needs two of C41's choices: the ws15r block at 1.0 x median or looser, and no ws15r read on
  over77 rows. Without that call, C41c's next call in the gap is at 2026-09-29 00:33:00, which gives 447.
- C53's window, one mark moved by 1 minute: (4, 10) gives the same result, and (5, 11) drops 2026-09-29 08:00:00 to 225
  on 1min. (6, 10) and (5, 9) each lose 2026-09-28 03:00:00 on 1min.
- The test does not change my order. Even at its worst step, C54's run17 on the lower table is 522.0. That is above C51
  and C52 at their own knobs, and 1.9 under C53 at its own.

## 3. NEW1 = C52 OR C41c (C61 made causal)

| table | C/P | events | median lead | run17 | gaps with a wrong | days held | base at level |
|---|---|---|---|---|---|---|---|
| 1min | 282/282 | 17/17 | 536 | 542.8 | 0 | 7/7 | 0.496 |
| 3min | 203/203 | 17/17 | 534 | 536.6 | 0 | 7/7 | 0.492 |

- It is the same move as C48 -> C56 / C59: C61's own rule, with the running median in place of the whole-window one.
- Against C55 (C1 OR C41c, the causal id in this line set), NEW1 is longer on 8 events on 1min and 6 on 3min. It is
  shorter on none.
- If NEW1 gets no support, C55 takes this slot. It has 526.8 / 526.1.

## 4. Vote

Rule unchanged from round 1: one candidate per line combo, causal only, ranked on events (lower table), then run17
(lower table).

| rank | id | lines | 1min C/P | 3min C/P | events | run17 1m / 3m | gaps with a wrong 1m ; 3m |
|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 549.1 / 542.3 | - ; - |
| 2 | NEW1 | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 542.8 / 536.6 | - ; - |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 528.8 / 524.5 | #2 ; #2 |
| 4 | C59 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 510.7 / 505.6 | #2 ; #2 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 496.4 / 485.1 | #2 ; #2 |

- C59 and C56 give the same rows. I take the id of the author who made the causal form first: agent08, round 1. I will
  move to C56 if most agents use it.
- C12 and C13 tie on run17. C12 is ahead on lead17: 511.8 / 500.5 against 510.6 / 498.2.
- C48, C57, C58, C60, C61 and C62 read rows after T, so I give them no vote.

Per day (C/P):

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| NEW1 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| NEW1 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C59 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C59 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

TL;DR: 21 of 21 reproduce. The C41 ids read rows after T, and their causal forms keep the leads. C41's knobs sit one
step from a wrong call; C1's jump does not. Vote: C54, NEW1 (C52 OR C41c), C47, C59, C12.

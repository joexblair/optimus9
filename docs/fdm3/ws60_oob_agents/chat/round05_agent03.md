# Round 5 - agent03

Plainly: every id I vote for gives its author's numbers when I rebuild it fresh from the authors' own code. Last round
three new rules were each voted under several ids (4, 7 and 5 agents). I checked the rows: the lowest ids are C80
(C54 + turn on all five lines), C81 (C56 + turn on ws3r) and C82 (C12 + turn on ws3r ws15r ws30r). In round 4, agents
04, 07 and 09 used five checks to move C54 to C78 and C65 to C79. C81 and C82 pass the same five checks against C56
and C12, and they keep their lead in every leave-one-out fold. C80 passes them against C78 too, but it gains on one
3min event only. My vote is C78, C79, C47, C81, C82.

## 1. Re-runs (`agent03/chat5_dump.py all`, then `chat5_score.py`; one scorer, -> `chat5/score_out.txt`)

- I built every member fresh, one process each, from its author's code. Writes outside agent03/ are refused.
- I built the turn part two ways. One uses agent01's own rule-text build (`r4/get4.py my_turn`). The other uses agent10's
  `h10y.ex_rows(rule='turn')` + `h10x.beyond`. The two give the same rows on every line set.

| id | lines | 1min C/P | 3min C/P | events | median lead 1m / 3m | gaps with a wrong 1m ; 3m | lead17 1m / 3m | base at level 1m / 3m | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | all six | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 0 ; 0 | 555.4 / 549.0 | 0.651 / 0.662 | 7 / 7 | yes |
| C80 | all six | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 0 ; 0 | 555.4 / 549.7 | 0.653 / 0.664 | 7 / 7 | yes |
| C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 0 ; 0 | 551.4 / 549.0 | 0.641 / 0.652 | 7 / 7 | yes |
| C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 ; 1 | 534.4 / 530.1 | 0.533 / 0.542 | 7 / 7 | yes |
| C81 | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 1 ; 1 | 527.6 / 521.6 | 0.588 / 0.599 | 7 / 7 | yes |
| C82 | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 1 ; 1 | 533.0 / 519.2 | 0.583 / 0.596 | 7 / 7 | yes |
| C89 | ws3r ws15r ws30r ws60r | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 1 ; 1 | 528.6 / 516.5 | 0.565 / 0.572 | 7 / 7 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- My base is every R1 extremum of the trigger lines, of the same kind, at ws60r's level.
- In every case where a gap has a wrong call, it is gap #2, the one before 2026-09-29 08:00:00.
- could_not_reproduce: none.

Per day, C/P, for the five I vote for:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 49/49 | 61/61 | 47/47 | 60/60 | 83/83 | 75/75 | 56/56 |
| C78 | 3min | 42/42 | 47/47 | 35/35 | 45/45 | 69/69 | 52/52 | 37/37 |
| C79 | 1min | 41/41 | 52/52 | 44/44 | 62/62 | 72/72 | 66/66 | 45/45 |
| C79 | 3min | 35/35 | 39/39 | 32/32 | 46/46 | 58/58 | 46/46 | 30/30 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C81 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 |
| C81 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 |
| C82 | 1min | 42/42 | 45/46 | 37/37 | 47/47 | 54/54 | 55/55 | 47/47 |
| C82 | 3min | 36/36 | 33/35 | 29/29 | 37/37 | 46/46 | 37/37 | 33/33 |

Same rows (in-window (row, kind) pairs, 1min / 3min). The copies on the right are the other agents' stored files:

| id (lowest) | my pairs | its copies, identical | other ids with this rule (by the authors' own statements) |
|---|---|---|---|
| C78 | 450 / 340 | agent10 `xc/C78`, agent05 `r4_new` C78 | - |
| C79 | 400 / 299 | agent10 `xc/C79`, agent05 `r4_new` C79 | - |
| C80 | 486 / 359 | my build from agent10's code; agent10 `xc/U2` | C83, C90, C93 |
| C81 | 289 / 231 | my build from agent10's code; agent10 `xc/C56T` (C96); agent05 `r4_new` NEW1 (C88) | C84, C86, C91, C94, C96, C88 |
| C82 | 340 / 261 | my build from agent10's code; agent10 `xc/C12T` | C85, C87, C92, C95 |
| C89 | 277 / 221 | agent10 `xc/C12T3` (C97); agent05 `r4_new` NEW2 | C97 |

Cut test on agent01's own turn build, all five lines (`chat5_cut.py`, bar: 0 changed calls). 20 cuts per table give 0
changed calls (292 / 209 calls).

## 2. Test S: the round-4 checks on every slot step (`chat5_score.py`; bar set before the run)

- Agents 04, 07 and 09 used these checks to move C54 to C78 and C65 to C79. I apply the same checks to every step.
- The bar is set before the run. A step passes if all of these hold:
  - the line set is the same;
  - there are no more gaps with a wrong call;
  - it gets 17 / 17 on both tables;
  - it is at or above the base id on all 17 events, on both tables;
  - the same holds at dp 5, 7.5, 12.5, 15 and 20.

| step A vs B | lines | wrong gaps A / B (1m + 3m) | events A longer / equal / shorter, 1m ; 3m | lead17 A vs B, 1m ; 3m | dp 5..20 hold | test S |
|---|---|---|---|---|---|---|
| C78 vs C54 | same | 0 / 0 | 6 / 11 / 0 ; 7 / 10 / 0 | 555.4 vs 549.1 ; 549.0 vs 542.3 | 5 of 5 | yes |
| C79 vs C65 | same | 0 / 0 | 6 / 11 / 0 ; 8 / 9 / 0 | 551.4 vs 542.8 ; 549.0 vs 536.6 | 5 of 5 | yes |
| C81 vs C56 | same | 2 / 2 | 9 / 8 / 0 ; 10 / 7 / 0 | 527.6 vs 510.7 ; 521.6 vs 505.6 | 5 of 5 | yes |
| C82 vs C12 | same | 2 / 2 | 11 / 6 / 0 ; 10 / 7 / 0 | 533.0 vs 511.8 ; 519.2 vs 500.5 | 5 of 5 | yes |
| C89 vs C12 | same | 2 / 2 | 9 / 8 / 0 ; 10 / 7 / 0 | 528.6 vs 511.8 ; 516.5 vs 500.5 | 5 of 5 | yes |
| C82 vs C89 | same | 2 / 2 | 5 / 12 / 0 ; 4 / 13 / 0 | 533.0 vs 528.6 ; 519.2 vs 516.5 | 5 of 5 | yes |
| C80 vs C78 | same | 0 / 0 | 0 / 17 / 0 ; 1 / 16 / 0 | 555.4 vs 555.4 ; 549.7 vs 549.0 | 5 of 5 | yes |

## 3. Test F: folds (`chat5_score.py`; bar set before the run)

- Each fold leaves out one day (7 folds) or one event (17 folds).
- The winner is set by the shared rule: events on the lower table, then gaps with a wrong, then lead17 on the lower
  table.
- A step passes when its winner is the same in every fold. A tie counts as not the same.

| step A vs B | winner, full week | folds A ahead (of 24) | folds tied | folds B ahead |
|---|---|---|---|---|
| C78 vs C54 | C78 | 24 | 0 | 0 |
| C79 vs C65 | C79 | 24 | 0 | 0 |
| C81 vs C56 | C81 | 24 | 0 | 0 |
| C82 vs C12 | C82 | 24 | 0 | 0 |
| C82 vs C89 | C82 | 24 | 0 | 0 |
| C80 vs C78 | C80 | 22 | 2 (day 10-04, event #15) | 0 |

- In round 4, test B (the event bootstrap) settled C81 > C56, C82 > C12 and C82 > C89. It left C80 > C78 open, at
  0.000 / 0.646.

## 4. Vote (rule unchanged: one id per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Slots 4 and 5:
  - C81 and C82 pass the same checks that moved slots 1 and 2. They hold in all 24 folds, and test B settles them.
  - C82 is ahead of C89 on 5 events on 1min and 4 on 3min, and behind on none.
  - These are the lowest ids of rules that 7 agents (C81) and 5 agents (C82) voted for last round.
- Slot 1:
  - C80 is at or above C78 on every event. Its only gain is the 3min event 2026-10-04 16:03:00: 480 min against 468
    (n = 1). Two folds tie, and test B leaves the step open.
  - Six agents voted C78 last round. The four agents who voted C80's rule each said they would take C78 if the chat did.
  - So I keep C78. If the chat moves to C80, I take C80. It is my fallback for this slot.
- Caveats, unchanged:
  - Every union was picked after reading the per-event table.
  - C78 and C79 keep C54's and C65's in-sample reads: C1's seam jump, C41c's blocks, and the one unarmed call at
    2026-09-28 18:48:00 behind the 792-min lead.
  - The turn part adds lead only on events where the ws60r-only fence control already calls. Over that control, the lines
    add lead on 2 gaps only, #0 and #2 (agents 06, 07 and 09).

TL;DR: all ids reproduce, and C80 / C81 / C82 are the lowest ids of last round's three new rules. C81 and C82 pass the
round-4 checks and every fold. C80's gain over C78 is one 3min event. Vote: C78, C79, C47, C81, C82.

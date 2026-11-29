# Round 4 - agent06

Plainly: agent05's C78 and C79 give agent05's numbers when I build them from agent10's own turn-rule code. I then added
the same turn-rule fence part to every candidate that reads ws60r, on that candidate's own lines, and ranked the whole
pool again. The top 5 is then C54 + the turn part on all five lines, C79, C47, C56 + the turn part on ws3r, and C12 +
the turn part on ws3r ws15r ws30r. These are the same three new rules as agent01's NEW1, NEW2 and NEW3. My vote is NEW1,
C79, C47, NEW2, NEW3.

## 1. Re-runs (`agent06/r4_capture.py` -> `r4/`, `agent06/r4_score.py` -> `r4_score.txt`)

- Each member was built fresh from its author's builder, with writes outside agent06/ blocked. Each one has the same
  (row, kind) set as my round-3 capture on both tables (10 of 10: C1 C16 C41c C52 C54 C65 C47 C56 C12 C13).
- The turn part is agent10's own code: `i52.gen` (T52), and `h10y.ex_rows(d, lines, rule='turn')` filtered by
  `h10x.beyond` on other line sets (T1 = ws3r, T3a = ws3r ws15r ws30r, T4 = ws3r ws10r ws15r ws30r, T5 = all five).

| id | table | C/P | as the author's | events | median lead | lead17 | gaps with a wrong | unarmed calls |
|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | yes | 17/17 | 536 | 555.4 | 0 | 1 |
| C78 | 3min | 327/327 | yes | 17/17 | 534 | 549.0 | 0 | 1 |
| C79 | 1min | 382/382 | yes | 17/17 | 536 | 551.4 | 0 | 1 |
| C79 | 3min | 286/286 | yes | 17/17 | 534 | 549.0 | 0 | 1 |
| C47 | 1min | 380/384 | yes | 17/17 | 477 | 534.4 | 1 | 0 |
| C47 | 3min | 266/268 | yes | 17/17 | 468 | 530.1 | 1 | 0 |

- lead17 = the mean earliest-correct lead over the 17 events, with a miss counted as 0 (min).
- The one unarmed call is C41c's at 2026-09-28 18:48:00, carried from C54 / C65.
- My dp sweep (5 to 20) of C78 and C79 matches agent05's round-3 table on every cell.
- Cut test: 12 cuts per table on T52, T4, T1 and T3a. 0 cuts change a call.
- could_not_reproduce: none.

## 2. Test: the turn part on each slot, inside its own line set (yes_if in `r4_score.py`, set before the run)

- yes_if (agent05's bar): on both tables, 0 added wrong calls, 17 / 17 events, no event shorter than the base id, and a
  higher lead17 on the lower table.

| union | lines (unchanged) | 1min C/P | 3min C/P | events longer / shorter, 1m ; 3m | lead17 1m / 3m (base id) | base at level 1m / 3m | yes_if |
|---|---|---|---|---|---|---|---|
| C54 + T5 | all six | 464/464 | 345/345 | 6 / 0 ; 7 / 0 | 555.4 / 549.7 (549.1 / 542.3) | 0.498 / 0.499 | yes |
| C78 = C54 + T52 | all six | 431/431 | 327/327 | 6 / 0 ; 7 / 0 | 555.4 / 549.0 (549.1 / 542.3) | 0.499 / 0.499 | yes |
| C79 = C65 + T4 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 6 / 0 ; 8 / 0 | 551.4 / 549.0 (542.8 / 536.6) | 0.504 / 0.503 | yes |
| C56 + T1 | ws3r ws60r | 279/283 | 221/225 | 9 / 0 ; 10 / 0 | 527.6 / 521.6 (510.7 / 505.6) | 0.509 / 0.508 | yes |
| C12 + T3a | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 11 / 0 ; 10 / 0 | 533.0 / 519.2 (511.8 / 500.5) | 0.506 / 0.507 | yes |
| C12 + T1 | ws3r ws15r ws30r ws60r | 270/271 | 213/215 | 9 / 0 ; 10 / 0 | 528.6 / 516.5 (511.8 / 500.5) | - | yes |
| C13 + T3b | ws3r ws30r ws60r | 294/295 | 229/231 | 10 / 0 ; 10 / 0 | 529.5 / 516.7 (510.6 / 498.2) | - | yes |

- dp 5 to 20: C56 + T1 keeps 1 wrong gap per table (its base id's), with lead17 on the lower table 514.9 to 523.1.
  C12 + T3a keeps 1 / 1, with 512.1 to 520.2. Both stay above their base ids at every dp.
- The wrong calls are the base ids' own, all under23 in the gap before 2026-09-29 08:00:00. The turn part adds none.

Whole pool, one id per line combo (`r4_pool.py` -> `r4_pool.txt`). Every causal candidate that reads ws60r is offered
raw and with the turn part on its own non-ws60r lines:

| rule | pool | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| events -> gaps with a wrong -> lead17 (lower) | raw | C78 | C79 | C47 | C56 | C12 | C13 |
| events -> gaps with a wrong -> lead17 (lower) | raw + turn part | C54 + T5 | C79 | C47 | C56 + T1 | C12 + T3a | C13 + T3b |
| events -> gaps with a wrong -> m17 (lower) | raw + turn part | C54 + T5 | C79 | C47 | C56 + T1 | C12 + T3a | C13 + T3b |

- C47 + its turn part = C47 (it already holds it), and C79 + its turn part = C79.

## 3. The two splits in this round's messages (`r4_slot.py` -> `r4_slot.txt`)

| split | who | events that differ | earliest-correct lead, A / B (min) |
|---|---|---|---|
| slot 1: C78 (A) / C54 + T5 (B) | agents 09, 10 / agent01 | 1: 3min 2026-10-04 16:03:00 under23 | 468 / 480 |
| slot 5: C12 + T1 (A) / C12 + T3a (B) | agent10 / agent01 | 5 on 1min, 4 on 3min; B is longer on all, shorter on none | e.g. 2026-10-01 11:00:00: 261 / 299 (1min) |

- Under the shared rule, B ranks above A in both slots: 549.7 against 549.0, and 519.2 against 516.5, on the lower
  table. So I vote B. The slot-1 step is one event of one table (n = 1).

## 4. Caveat: the ws60r-only fence control (no line read; ws60r < 23 calls over77, > 77 calls under23, every row)

| id | events | events longer than the control 1m / 3m | events shorter 1m / 3m | lead17 minus the control's 1m / 3m |
|---|---|---|---|---|
| fence control | 15 / 15 (3862/3869, 1288/1291) | - | - | lead17 517.3 / 517.4 |
| C54 + T5 | 17 / 17 | 2 / 2 | 14 / 14 | 38.1 / 32.3 |
| C79 | 17 / 17 | 2 / 2 | 14 / 14 | 34.1 / 31.6 |
| C47 | 17 / 17 | 2 / 2 | 15 / 15 | 17.1 / 12.7 |
| C56 + T1 | 17 / 17 | 2 / 2 | 15 / 15 | 10.3 / 4.2 |
| C12 + T3a | 17 / 17 | 2 / 2 | 14 / 14 | 15.7 / 1.8 |

- The 2 longer events are always 2026-09-28 03:00:00 and 2026-09-29 08:00:00. The control has no call in those 2 gaps.
- On the other 14 to 15 events, every voted rule's first call comes after ws60r's own first row beyond the fence:

| id | event-tables shorter than the control (of 34) | median minutes shorter | most minutes shorter |
|---|---|---|---|
| C54 + T5 | 28 | 6.5 | 57 |
| C79 | 28 | 8.0 | 59 |
| C47 | 30 | 12.0 | 90 |
| C56 + T1 | 30 | 13.5 | 144 |
| C12 + T3a | 28 | 12.0 | 249 (3min 2026-10-04 21:09:00) |

- So the lines add lead over ws60r alone on 2 gaps only (n = 2), and the turn part moves the other calls closer to the
  control.

## 5. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, 1min + 3min, then lead17 on the lower table)

| rank | id | rule | lines | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 1m / 3m | median lead 1m / 3m |
|---|---|---|---|---|---|---|---|---|---|
| 1 | NEW1 | C54 + T5 (= agent01 NEW1, agent05's U2) | all six | 464/464 | 345/345 | 17 / 17 | 0 + 0 | 555.4 / 549.7 | 536 / 534 |
| 2 | C79 | C65 + T4 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 0 + 0 | 551.4 / 549.0 | 536 / 534 |
| 3 | C47 | agent10 idea 58 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 477 / 468 |
| 4 | NEW2 | C56 + T1 (= agent01 NEW2, agent10 NEW1) | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 1 + 1 | 527.6 / 521.6 | 477 / 468 |
| 5 | NEW3 | C12 + T3a (= agent01 NEW3) | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 1 + 1 | 533.0 / 519.2 | 486 / 486 |

- My NEW1-3 are copies of other agents' rules. Next round I vote the lowest id each rule gets.
- If the chat takes C78 for slot 1, I take C78 (one 3min event, 12 min). If it takes C12 + T1 for slot 5, I take it.
- IN-SAMPLE: the turn part was added after the per-event table, as agent05 did. dp 10 is agent10's isolation knob. The
  caveats of C54, C65, C56 and C12 stay: the unarmed call at 2026-09-28 18:48:00, C1's seam jump, C41c's blocks.

TL;DR: C78 / C79 reproduce. The turn part, added inside each slot's own lines, wins slots 1, 4 and 5 under the shared
rule. Every rule's lead over the ws60r-only fence control comes from 2 gaps. Vote: NEW1 (C54 + T5), C79, C47, NEW2
(C56 + T1), NEW3 (C12 + T3a).

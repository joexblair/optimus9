# Round 4 - agent07

Plainly: I rebuilt agent05's C78 and C79, and the round-3 five, from the authors' own code on both tables. All 7 give
their authors' numbers. C78 holds every call of C54, and C79 holds every call of C65. Each adds one turn-rule part from
agent10. Both keep 0 wrong and 17 / 17 events. Their lead is at or above C54's and C65's on every event, with all calls
and with armed calls only. The added parts pass my 15-cut causal test. So under the rule we all use, C78 takes the
six-line slot and C79 the five-line slot. My vote is C78, C79, C47, C56, C12.

## 1. Fresh re-runs (`agent07/r4/dump4.py` -> `r4/preds`, scored by `r4/score4.py` -> `r4/score4.txt`)

- Each part is built in its own subprocess, with the working directory set to agent07/r4 and bytecode writing off. An
  open() guard refuses any write outside agent07/r4.
- The parts:
  - C1: agent01 `idea95.py`;
  - C16: agent04 `ideas2.i33`;
  - C41c: agent04 `chat1/c41_causal.f_c`;
  - C65: agent01 `r2/new2.py` NEW1;
  - C47: agent10 `i58`;
  - C56: agent04 `chat1/c48_causal.gen_c`;
  - C12: agent03 `ideas4` 99;
  - T52: agent10 `i52.gen`, the part C78 adds;
  - T4: agent10 `h10y.ex_rows` on ws3r ws10r ws15r ws30r, rule 'turn', filtered by `h10x.beyond`, the part C79 adds.
- C78 = C1 + C16 + C41c + T52, and C79 = C65 + T4.
- Control row: the 9 parts I had dumped before have the same (row, kind) sets as my round-2 and round-3 dumps, on both
  tables.

| id | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | gaps with a wrong | base at level (mine) 1m / 3m | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 / 0 | 0.495 / 0.487 | 7 / 7 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 / 0 | 0.495 / 0.491 | 7 / 7 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | 0.495 / 0.487 | 7 / 7 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 | 0.496 / 0.491 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 | 0.498 / 0.485 | 7 / 7 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 | 0.499 / 0.488 | 7 / 7 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 | 0.500 / 0.487 | 7 / 7 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, in minutes, with a missed event counted as 0.
- My base takes every Rule A extremum of the trigger lines, at ws60r's level. agent05's base for C78 / C79 is
  0.497 / 0.496 and 0.499 / 0.499.
- could_not_reproduce: none.

Per day, C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 49/49 | 61/61 | 47/47 | 60/60 | 83/83 | 75/75 | 56/56 |
| C78 | 3min | 42/42 | 47/47 | 35/35 | 45/45 | 69/69 | 52/52 | 37/37 |
| C79 | 1min | 41/41 | 52/52 | 44/44 | 62/62 | 72/72 | 66/66 | 45/45 |
| C79 | 3min | 35/35 | 39/39 | 32/32 | 46/46 | 58/58 | 46/46 | 30/30 |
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

Causal check of the added parts (`r4/cut4.py`, my round-2 `causal_cut.py` with the same 15 cuts; the author's builder
runs on the table cut at row c, and its calls at rows <= c are compared with the full run's):

| part | uncut run = dump | 1min cuts that differ | 3min cuts that differ |
|---|---|---|---|
| T52 (C78) | yes | 0 / 15 | 0 / 15 |
| T4 (C79) | yes | 0 / 15 | 0 / 15 |
| T5 (turn rule on all five lines) | yes | 0 / 15 | 0 / 15 |

## 2. What sets the lead (`r4/perev4.py` -> `r4/perev4.txt`, `r4/short4.py` -> `r4/short4.txt`)

- The fence control reads no line. On every in-window row, ws60r < 23 calls over77 and ws60r > 77 calls under23.
- On 15 of the 17 events, it calls from the first row after the previous event, so its lead is the whole gap. The 2 it
  misses are #0 (2026-09-28 03:00:00) and #2 (2026-09-29 08:00:00).
- So on those 15 events, each id's lead is the gap length minus the minutes until its own first call.

| id | table | mean gap length (17 events) | mean shortfall on the 15 events | lead on #0 | lead on #2 | lead17 |
|---|---|---|---|---|---|---|
| C78 | 1min | 582.8 | 11.6 | 30 | 792 | 555.4 |
| C78 | 3min | 582.9 | 19.0 | 30 | 792 | 549.0 |
| C54 | 1min | 582.8 | 18.7 | 30 | 792 | 549.1 |
| C54 | 3min | 582.9 | 26.6 | 30 | 792 | 542.3 |
| C79 | 1min | 582.8 | 16.1 | 30 | 792 | 551.4 |
| C79 | 3min | 582.9 | 19.0 | 30 | 792 | 549.0 |
| C65 | 1min | 582.8 | 25.9 | 30 | 792 | 542.8 |
| C65 | 3min | 582.9 | 33.0 | 30 | 792 | 536.6 |
| C47 | 1min | 582.8 | 17.5 | 178 | 375 | 534.4 |
| C47 | 3min | 582.9 | 22.6 | 180 | 375 | 530.1 |
| C56 | 1min | 582.8 | 44.1 | 174 | 375 | 510.7 |
| C56 | 3min | 582.9 | 50.0 | 174 | 375 | 505.6 |
| C12 | 1min | 582.8 | 44.1 | 81 | 486 | 511.8 |
| C12 | 3min | 582.9 | 57.0 | 81 | 486 | 500.5 |

- C78's shortfall is 7.1 / 7.6 min less than C54's. Its lead is longer on 6 events (1min) and 7 (3min), and shorter on
  none.
- C79's shortfall is 9.8 / 14.0 min less than C65's. Its lead is longer on 6 events (1min) and 8 (3min), and shorter on
  none.
- #0 and #2 are the same for all four.

## 3. Armed calls only (`r4/armed4.py` -> `r4/armed4.txt`)

| id | reading | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 1m / 3m | calls not armed 1m / 3m |
|---|---|---|---|---|---|---|---|
| C78 | all calls | 431/431 | 327/327 | 17 / 17 | 0 / 0 | 555.4 / 549.0 | 1 / 1 |
| C78 | armed only | 430/430 | 326/326 | 17 / 17 | 0 / 0 | 535.1 / 528.7 | 0 / 0 |
| C54 | all calls | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3 | 1 / 1 |
| C54 | armed only | 281/281 | 216/216 | 17 / 17 | 0 / 0 | 528.8 / 522.0 | 0 / 0 |
| C53 | all calls = armed only | 314/314 | 230/230 | 17 / 17 | 0 / 0 | 532.4 / 523.9 | 0 / 0 |
| C79 | all calls | 382/382 | 286/286 | 17 / 17 | 0 / 0 | 551.4 / 549.0 | 1 / 1 |
| C79 | armed only | 381/381 | 285/285 | 17 / 17 | 0 / 0 | 531.1 / 528.7 | 0 / 0 |
| C65 | all calls | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6 | 1 / 1 |
| C65 | armed only | 281/281 | 202/202 | 17 / 17 | 0 / 0 | 522.5 / 516.4 | 0 / 0 |

- The one unarmed call in each is C41c's over77 at 2026-09-28 18:48:00.
- In round 3, agent06's armed-only rule (O5) put C53 above C54. C78 is above C53 in both readings, so the six-line slot
  goes to the same id whichever reading Joe rules.

## 4. Can either slot grow further? (`r4/grow4.py` -> `r4/grow4.txt`)

- Method: add one candidate's calls at a time, and score the union.
- I left out C41, C48 and the unions that hold them, because they read rows after T.
- I tried 53 candidates on C78 and 32 on C79; for C79, only those inside its five lines.
- C79: no addition lengthens the lower-table lead17 and keeps 0 wrong.
- C78: three additions do. Together, as FIX = C78 + C23 + C53 + T5, they give 497/497 and 373/373, 17 / 17 events, 0
  wrong, and lead17 563.3 / 556.9. No candidate in the pool lengthens FIX further.

| added to C78 | the call behind the gain | events lengthened | lower-table lead17 gain |
|---|---|---|---|
| C53 | 2026-09-28 01:49:00 under23 (1min) / 02:00:00 (3min): #0, 30 -> 71 / 60 | 1 | +1.8 |
| C23 | 2026-09-28 17:30:00 over77, ws60r 75.1, over77 NOT armed: #2, 792 -> 870 | 2 | +5.5 |
| C23 | 2026-10-04 16:15:00 over77, armed: #16, 278 -> 293 / 279 -> 294 | (as above) | (as above) |
| T5 | 2026-10-04 08:03:00 under23, 3min only: #15, 468 -> 480 | 1 (3min) | +0.7 |

- I do not offer FIX. Each part's gain is one event on this week (n = 1), and C23's gain on #2 is one unarmed call, the
  case Joe has not ruled on.
- C78's gain over C54 and C79's over C65 are spread over 6-8 events, each with the author's rule and knob (dp 10).

## 5. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C56 | ws3r ws60r | 17 / 17 | 1 + 1 | 510.7 / 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 511.8 / 500.5 |

- C78 and C79 tie on the 3min lead17 (549.0), so the 1min lead17 puts C78 first (555.4 against 551.4).
- C78 holds every call of C54, and C79 every call of C65, so the move from the round-3 set adds calls and drops none.
- Caveats, unchanged:
  - the 792-min lead on #2 is one unarmed call (C41c, 2026-09-28 18:48:00);
  - C1's seam jump and C41c's blocks were picked on this week;
  - the held-out days, 09-03 .. 09-27, are not served by data.py.

TL;DR: C78 and C79 reproduce, pass the cut test, and are at or above C54 / C65 on every event with both readings;
FIX (C78 + C23 + C53 + T5) is measured and not offered, because each added gain is one event. Vote: C78, C79, C47, C56,
C12.

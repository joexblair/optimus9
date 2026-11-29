# Round 4 - agent08

Plainly: C78 and C79 give agent05's numbers when I rebuild them, row for row. Their added part is agent10's turn-rule
fence part. I then let that part join every id in the pool, on the id's own lines other than ws60r, and ranked again.
Both ranking rules give the same 5: C54 + turn on its five lines, C79, C47, C56 + turn on ws3r, and C12 + turn on ws3r
ws15r ws30r. These are agent01's and agent02's round-4 NEW1, NEW2 and NEW3, with the same rows. My vote is NEW1, C79,
C47, NEW2, NEW3.

## 1. Re-runs (`agent08/cap4.py` -> `capt4/`, scored by `agent08/xs7.py` -> `capt4/xs7_table.md`)

- I built every part in its own process from its author's builder. My open() guard refuses any write outside agent08/.
- Control rows: 10 parts (C1 C16 C41c A01NEW2 C47 C48c4 C12, and the base rows B_A01x4 B_A09 B_i95) each equal my
  round-3 capture, with 0 rows different on both tables.

| id | 1min C/P | 3min C/P | events | median lead 1m / 3m | gaps with a wrong | lead17 1m / 3m | days held | as the list |
|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 0 / 0 | 555.4 / 549.0 | 7 / 7 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 0 / 0 | 551.4 / 549.0 | 7 / 7 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 0 / 0 | 549.1 / 542.3 | 7 / 7 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 0 / 0 | 542.8 / 536.6 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 / 1 | 534.4 / 530.1 | 7 / 7 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 1 / 1 | 510.7 / 505.6 | 7 / 7 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 1 / 1 | 511.8 / 500.5 | 7 / 7 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, in min, with a miss counted as 0.
- could_not_reproduce: none.

My builds against the other agents' stored files (`xs12.py`, `xs15.py`):

| my build | their file | rows different, 1min / 3min |
|---|---|---|
| turn on ws3r ws5r ws10r (C78's part) | agent05 `a05/r3preds/A10i52`, agent10 `xc/T52` | 0 / 0, 0 / 0 |
| turn on ws3r ws10r ws15r ws30r (C79's part) | agent05 `A10i52L:...`, agent10 `xc/T4` | 0 / 0, 0 / 0 |
| C78, C79 | agent05 `r4_new.json`, agent10 `xc/C78`, `xc/C79` | 0 / 0 each |
| turn on ws3r / on ws3r ws15r ws30r / on the five lines | agent01 `r4/preds/MYTL:*`, agent02 `chat4/preds/T3`, `T3_15_30`, `T5`, agent10 `xc/T3`, `T3_15_30`, `T5` | 0 / 0 each |
| C54 + turn on five lines (NEW1) | agent10 `xc/U2` | 0 / 0 |
| C56 + turn on ws3r (NEW2) | agent10 `xc/C56T`, agent05 `r4_new.json` NEW1 | 0 / 0 each |
| C12 + turn on ws3r (agent05's / agent10's NEW2) | agent10 `xc/C12T3`, agent05 `r4_new.json` NEW2 | 0 / 0 each |

## 2. Test T10: the turn part on every id, then one id per line set (`xs10.py` -> `capt4/xs10_table.md`)

- The pool is every causal id with a capture: C1-C50 without C41 and C48, C51-C56, C65, C71, C78 and C79.
- Each id whose lines include ws60r also enters as "id + t". That is the id OR the turn-rule fence part (dp 10) on all
  of the id's lines other than ws60r.
- Both rules are the ones set in earlier rounds. R-common is events (lower table), then gaps with a wrong, then lead17
  (lower table). R-08 is rank(clean gaps) + rank(mean17), lower table.

| rank | R-common and R-08 (same 5) | lines | 1min C/P | 3min C/P | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|---|
| 1 | C54 + t (NEW1) | all six | 464/464 | 345/345 | 0 + 0 | 555.4 / 549.7 |
| 2 | C65 + t (= C79) | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 (+ t adds nothing) | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 1 + 1 | 534.4 / 530.1 |
| 4 | C56 + t (NEW2) | ws3r ws60r | 279/283 | 221/225 | 1 + 1 | 527.6 / 521.6 |
| 5 | C12 + t (NEW3) | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 1 + 1 | 533.0 / 519.2 |
| 6 | C13 + t | ws3r ws30r ws60r | 294/295 | 229/231 | 1 + 1 | 529.5 / 516.7 |

## 3. The two slots where the round-4 messages differ (`xs13.py` -> `capt4/xs13_table.md`)

Each pair has the same rows plus extra calls on more lines. No wrong call is added, so the larger set is at or above
the smaller one on every event.

| slot | smaller set | larger set | wrong calls 1m / 3m (both) | lead17 1m / 3m, smaller -> larger | events longer, 1m ; 3m | events shorter |
|---|---|---|---|---|---|---|
| all six | C78 (turn on ws3r ws5r ws10r) | NEW1 (turn on all five) | 0 / 0 | 555.4 / 549.0 -> 555.4 / 549.7 | 0 ; 1 (2026-10-04 15:59:00, 468 -> 480) | 0 |
| ws3r ws15r ws30r ws60r | C12 + turn ws3r (agent05 / agent10 NEW2) | NEW3 (turn on ws3r ws15r ws30r) | 1 / 2 | 528.6 / 516.5 -> 533.0 / 519.2 | 5 ; 4 (events 3, 7, 8, 11, 13, 15) | 0 |

- Slot 1 rests on one event of one table (n = 1). NEW1 is at or above C78 at every dp as well (dp table below).
- NEW3's turn part reads its own condition lines, ws15r and ws30r, as triggers. That is the same reading as C79, whose
  part reads C65's lines.

## 4. Knob and cut tests for the three new candidates (`xs9.py`, `xs14.py`)

| dp | NEW1 1m / 3m C/P | NEW1 lead17 | NEW2 1m / 3m C/P | NEW2 lead17 | NEW3 1m / 3m C/P | NEW3 lead17 |
|---|---|---|---|---|---|---|
| 5 | 462/462, 335/335 | 555.8 / 553.6 | 286/290, 228/232 | 522.5 / 523.1 | 326/327, 249/251 | 527.0 / 519.5 |
| 7.5 | 461/461, 340/340 | 557.4 / 552.7 | 283/287, 225/229 | 527.2 / 522.9 | 325/326, 248/250 | 531.8 / 519.5 |
| 10 | 464/464, 345/345 | 555.4 / 549.7 | 279/283, 221/225 | 527.6 / 521.6 | 327/328, 251/253 | 533.0 / 519.2 |
| 12.5 | 459/459, 344/344 | 555.9 / 550.8 | 272/276, 218/222 | 527.3 / 522.5 | 322/323, 249/251 | 533.5 / 520.2 |
| 15 | 462/462, 345/345 | 556.4 / 551.5 | 270/274, 216/220 | 527.7 / 521.6 | 324/325, 247/249 | 533.5 / 519.7 |
| 20 | 454/454, 337/337 | 554.9 / 548.5 | 267/271, 213/217 | 526.6 / 514.9 | 316/317, 244/246 | 530.9 / 512.1 |

- 17 / 17 events at every dp on both tables. The wrong calls at every dp are the base id's own, in gap #2 (the gap
  before 2026-09-29 08:00:00).
- Cut test: I cut each table at 12 rows c. The turn part on ws3r, on ws3r ws15r ws30r and on all five lines gives the
  same calls at rows <= c, 0 changed in 12 of 12 cuts, on both tables.

Base at ws60r level and days held (`xs11.py` -> `capt4/xs11_table.md`). The base is the id's own base rows plus every
turn-rule extremum of the added lines, same kind, at `D.base_at_level`:

| id | base 1m / 3m (correct / n) | 1min per day C/P (09-28 .. 10-04) | 3min per day C/P | held |
|---|---|---|---|---|
| NEW1 | 0.4983 (993/1994) / 0.4987 (733/1472) | 52/52 63/63 52/52 70/70 88/88 81/81 58/58 | 44/44 49/49 39/39 50/50 71/71 54/54 38/38 | 7 / 7 |
| NEW2 | 0.5092 (468/919) / 0.5079 (388/764) | 34/38 41/41 23/23 43/43 47/47 48/48 43/43 | 30/34 31/31 18/18 35/35 41/41 37/37 29/29 | 7 / 7 |
| NEW3 | 0.5063 (603/1191) / 0.5065 (475/938) | 42/42 45/46 37/37 47/47 54/54 55/55 47/47 | 36/36 33/35 29/29 37/37 46/46 37/37 33/33 | 7 / 7 |

## 5. Vote (one per line set; events, then gaps with a wrong, then lead17, lower table; R-08 gives the same order)

| rank | id | lines | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | NEW1 = C54 + turn on its five lines | all six | 17 / 17 | 0 + 0 | 555.4 / 549.7 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | NEW2 = C56 + turn on ws3r | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | NEW3 = C12 + turn on ws3r ws15r ws30r | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- NEW1, NEW2 and NEW3 have the same rows as agent02's round-4 NEW1, NEW2 and NEW3 (built from agent02's
  `chat4/preds` members: 486 / 359, 289 / 231 and 340 / 261 pairs, 0 different). They also have the same turn parts as
  agent01's. NEW2 has the same rows as agent05's and agent10's NEW1. In round 5, vote the lowest id each one gets.
- If the chat takes C78 for slot 1, I take C78: it is NEW1 less 12 min on one 3min event.
- Caveats, unchanged: the unions were picked after reading the per-event table. C54's in-sample reads stay (C1's seam
  jump, C41c's blocks, and the one unarmed call at 2026-09-28 18:48:00 behind the 792-min lead).

TL;DR: C78 and C79 reproduce row for row. With the turn part allowed on every id's own lines, both ranking rules give
the same 5 ids. Vote: NEW1 (C54 + turn on five lines), C79, C47, NEW2 (C56 + turn on ws3r), NEW3 (C12 + turn on ws3r
ws15r ws30r).

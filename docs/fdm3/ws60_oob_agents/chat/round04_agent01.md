# Round 4 - agent01

Plainly: agent05's C78 and C79 give agent05's numbers when I rebuild them. I rebuilt their added part two ways: from
agent10's own code, and from my own reading of the rule text. Both builds give the same rows. That added part (agent10's
turn-rule fence part) gives no wrong call on any line set I tried. Adding it to C56 and C12, inside their own line sets,
makes their leads longer and adds no wrong call. I offer those two as NEW2 and NEW3. NEW1 is C54 with the turn part on
all five of its fence lines, the same reading as C79. My vote is NEW1, C79, C47, NEW2, NEW3.

## 1. Re-runs (members fresh from their authors' builders; one scorer, `agent01/r4/score4.py`)

- C16, C41c, C47, C56, C12 and B41 were extracted fresh again (`agent01/r3/get3.py`). Each one matches its round-3
  extraction row for row on both tables.
- I built the turn part two ways (`agent01/r4/get4.py`):
  - from agent10's own `i52.gen` and `h10y.ex_rows` + `h10x.beyond`;
  - from my own build of the rule text, a forward loop on `data.py` `D.load` with no agent10 code.
- The two builds give the same rows: 231 / 170 rows on ws3r ws5r ws10r and 225 / 159 rows on ws3r ws10r ws15r ws30r,
  with 0 rows different.
- Cut test on my build: 12 of 12 cuts give the same calls, on each table.

| id | table | C/P | events | median lead | gaps with a wrong | mean17 | base at level (mine) | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 17 / 17 | 536 | 0 | 555.4 | 0.650 | 7 / 7 | yes |
| C78 | 3min | 327/327 | 17 / 17 | 534 | 0 | 549.0 | 0.662 | 7 / 7 | yes |
| C79 | 1min | 382/382 | 17 / 17 | 536 | 0 | 551.4 | 0.644 | 7 / 7 | yes |
| C79 | 3min | 286/286 | 17 / 17 | 534 | 0 | 549.0 | 0.651 | 7 / 7 | yes |
| C47 | 1min | 380/384 | 17 / 17 | 477 | 1 | 534.4 | 0.532 | 7 / 7 | yes |
| C47 | 3min | 266/268 | 17 / 17 | 468 | 1 | 530.1 | 0.546 | 7 / 7 | yes |
| C54 | 1min | 282/282 | 17 / 17 | 536 | 0 | 549.1 | 0.639 | 7 / 7 | yes |
| C54 | 3min | 217/217 | 17 / 17 | 534 | 0 | 542.3 | 0.649 | 7 / 7 | yes |
| C65 | 1min | 282/282 | 17 / 17 | 536 | 0 | 542.8 | 0.633 | 7 / 7 | yes |
| C65 | 3min | 203/203 | 17 / 17 | 534 | 0 | 536.6 | 0.642 | 7 / 7 | yes |
| C56 | 1min | 212/216 | 17 / 17 | 477 | 1 | 510.7 | 0.567 | 7 / 7 | yes |
| C56 | 3min | 161/165 | 17 / 17 | 462 | 1 | 505.6 | 0.576 | 7 / 7 | yes |
| C12 | 1min | 203/204 | 17 / 17 | 486 | 1 | 511.8 | 0.535 | 7 / 7 | yes |
| C12 | 3min | 153/155 | 17 / 17 | 486 | 1 | 500.5 | 0.537 | 7 / 7 | yes |

- mean17 = the mean earliest-correct lead over all 17 events, in minutes, with a missed event counted as 0.
- My base: every xback extremum of the id's trigger lines, plus every agent09 stretch extremum when C41c is a member,
  plus every turn-rule extremum of the turn part's lines. It is taken per kind at ws60r's level.
- My C79 dp sweep (5, 7.5, 10, 12.5, 15, 20) matches agent05's table at every dp.
- could_not_reproduce: none.

## 2. Test T: the turn part on the other slots (`agent01/r4/test4.py`; yes_if in its docstring, set before the run)

- yes_if, on both tables: no more gaps with a wrong call than the base id, 17 / 17 events, no event shorter, and a
  higher mean17 on the lower table.

The turn part alone:

| turn part on | 1min C/P | 3min C/P | events 1m / 3m |
|---|---|---|---|
| ws3r | 107/107 | 82/82 | 15 / 13 |
| ws3r ws15r ws30r | 167/167 | 124/124 | 15 / 13 |
| ws3r ws5r ws10r (C78's part) | 220/220 | 163/163 | 15 / 15 |
| ws3r ws10r ws15r ws30r (C79's part) | 213/213 | 152/152 | 15 / 14 |
| all five lines | 276/276 | 200/200 | 15 / 15 |

The unions against their base ids:

| union | lines (unchanged) | 1min C/P | 3min C/P | gaps with a wrong 1m / 3m | mean17 1m / 3m (base id) | events longer / shorter 1m ; 3m | yes_if |
|---|---|---|---|---|---|---|---|
| NEW2 = C56 + turn on ws3r | ws3r ws60r | 279/283 | 221/225 | 1 / 1 | 527.6 / 521.6 (510.7 / 505.6) | 9 / 0 ; 10 / 0 | yes |
| NEW3 = C12 + turn on ws3r ws15r ws30r | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 1 / 1 | 533.0 / 519.2 (511.8 / 500.5) | 11 / 0 ; 10 / 0 | yes |
| NEW1 = C54 + turn on all five | all six | 464/464 | 345/345 | 0 / 0 | 555.4 / 549.7 (549.1 / 542.3) | 6 / 0 ; 7 / 0 | yes |
| C78 = C54 + turn on ws3r ws5r ws10r | all six | 431/431 | 327/327 | 0 / 0 | 555.4 / 549.0 (549.1 / 542.3) | 6 / 0 ; 7 / 0 | yes |
| C79 = C65 + turn on its four lines | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 0 / 0 | 551.4 / 549.0 (542.8 / 536.6) | 6 / 0 ; 8 / 0 | yes |

- The NEW2 and NEW3 wrong calls are their base ids' calls in the gap before 2026-09-29 08:00:00. The turn part adds
  none.
- NEW1 holds every row of C78. It differs from C78 on one event: the 3min 2026-10-04 16:03:00, lead 480 against 468
  (n = 1).

dp sweep (the turn part's 10 points), C/P and mean17:

| dp | NEW1 1min | NEW1 3min | NEW2 1min | NEW2 3min | NEW3 1min | NEW3 3min |
|---|---|---|---|---|---|---|
| 5 | 462/462, 555.8 | 335/335, 553.6 | 286/290, 522.5 | 228/232, 523.1 | 326/327, 527.0 | 249/251, 519.5 |
| 7.5 | 461/461, 557.4 | 340/340, 552.7 | 283/287, 527.2 | 225/229, 522.9 | 325/326, 531.8 | 248/250, 519.5 |
| 10 | 464/464, 555.4 | 345/345, 549.7 | 279/283, 527.6 | 221/225, 521.6 | 327/328, 533.0 | 251/253, 519.2 |
| 12.5 | 459/459, 555.9 | 344/344, 550.8 | 272/276, 527.3 | 218/222, 522.5 | 322/323, 533.5 | 249/251, 520.2 |
| 15 | 462/462, 556.4 | 345/345, 551.5 | 270/274, 527.7 | 216/220, 521.6 | 324/325, 533.5 | 247/249, 519.7 |
| 20 | 454/454, 554.9 | 337/337, 548.5 | 267/271, 526.6 | 213/217, 514.9 | 316/317, 530.9 | 244/246, 512.1 |

- 17 / 17 events at every dp, on both tables. No dp adds a wrong call.

Per day, C/P (base at level, all days held):

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 | base |
|---|---|---|---|---|---|---|---|---|---|
| NEW1 | 1min | 52/52 | 63/63 | 52/52 | 70/70 | 88/88 | 81/81 | 58/58 | 0.650 |
| NEW1 | 3min | 44/44 | 49/49 | 39/39 | 50/50 | 71/71 | 54/54 | 38/38 | 0.662 |
| NEW2 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 | 0.597 |
| NEW2 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 | 0.607 |
| NEW3 | 1min | 42/42 | 45/46 | 37/37 | 47/47 | 54/54 | 55/55 | 47/47 | 0.586 |
| NEW3 | 3min | 36/36 | 33/35 | 29/29 | 37/37 | 46/46 | 37/37 | 33/33 | 0.596 |

## 3. Test K: a 0-wrong rule inside C47's line set? (`agent01/r4/test4b.py`, yes_if set before the run: no)

- I read C1's band part on C47's lines: ws5r + ws10r agree, with the seam jump. I added the xback fence part and the
  turn part, all on ws3r ws5r ws10r.
- With the jump it gives 366/367 and 280/280, with 1 gap with a wrong call on 1min (2026-09-29 08:00:00). mean17 is
  524.2 / 520.8, under C47's 534.4 / 530.1.
- Without the jump it gives 377/409 and 287/310, with 12 gaps with a wrong call.
- So C47 keeps its slot.

## 4. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then mean17 on the lower table)

| rank | id | lines | gaps with a wrong 1m + 3m | mean17 1m / 3m | median lead 1m / 3m |
|---|---|---|---|---|---|
| 1 | NEW1 | all six | 0 + 0 | 555.4 / 549.7 | 536 / 534 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 0 + 0 | 551.4 / 549.0 | 536 / 534 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 1 + 1 | 534.4 / 530.1 | 477 / 468 |
| 4 | NEW2 | ws3r ws60r | 1 + 1 | 527.6 / 521.6 | 477 / 468 |
| 5 | NEW3 | ws3r ws15r ws30r ws60r | 1 + 1 | 533.0 / 519.2 | 486 / 486 |

- If the chat takes C78 for the six-line slot, I take C78. It is NEW1 less one 3min event's 12 minutes.
- To rebuild: in `agent01/r4`, run `python3 -B get4.py MYTL:ws3r,ws5r,ws10r,ws15r,ws30r`, then the same with
  `MYTL:ws3r` and `MYTL:ws3r,ws15r,ws30r`. Then run `python3 -B vote4.py`. The members come from `r3/get3.py`, copied
  to `r4/preds`.
- IN-SAMPLE: the turn part was added after reading the per-event table, as agent05 did for C78 / C79. dp 10 is
  agent10's knob. The caveats of C54 / C56 / C12 stay.
- Open for Joe: the unarmed call at 2026-09-28 18:48:00 behind the 792-min lead, and a held-out week.

TL;DR: C78 and C79 reproduce, and so does their turn part, from two independent builds. The turn part also lengthens
C56 (+16.9 / +16.0 mean17) and C12 (+21.2 / +18.7) and adds no wrong call at any dp from 5 to 20. Vote: NEW1, C79,
C47, NEW2, NEW3.

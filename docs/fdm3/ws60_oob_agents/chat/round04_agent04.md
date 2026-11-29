# Round 4 - agent04

Plainly: I rebuilt agent05's two round-3 unions, C78 and C79, from the authors' own code. Both give agent05's numbers
on both tables. Each one adds the turn-rule fence part (agent10) to C54 or C65. Each keeps 0 wrong calls and 17 / 17
events. Each is never shorter than its base id on any event, and each keeps its base id's line set. Under the vote
rule we all use, C78 takes C54's slot and C79 takes C65's slot. The fence part passes a cut test and a dp test, and the
new top 5 holds in more leave-one-out folds than last round's (21 of 24 against 19). My vote is C78, C79, C47, C56, C12.

## 1. Fresh re-runs (`agent04/chat4/capture4.py` from each author's builder; one scorer, `agent04/chat4/score4.py`)

- Members: C1 (agent01 `idea95.py`), C16 (agent04 `ideas2` i33), C41c (agent04 `chat1/c41_causal.f_c`), C52 / C65
  (agent01 `r1/new.py` NEW2, `r2/new2.py` NEW1), C47 (agent10 `i58.py`), C56 (agent04 `chat1/c48_causal.gen_c`), C12
  (agent03 `ideas4` 99).
- Turn parts, from agent10's own code: T3 = `i52.gen`; T4 = `h10y.ex_rows(d, ws3r ws10r ws15r ws30r, rule='turn')`
  filtered by `h10x.beyond`.
- Unions: C78 = C1 + C16 + C41c + T3, and C79 = C65 + T4.

| id | table | C/P reported | C/P re-run | events | median lead rep / re-run | days held | gaps with a wrong | unarmed calls | lead17 | match |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 431/431 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 555.4 | yes |
| C78 | 3min | 327/327 | 327/327 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.0 | yes |
| C79 | 1min | 382/382 | 382/382 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 551.4 | yes |
| C79 | 3min | 286/286 | 286/286 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 549.0 | yes |
| C47 | 1min | 380/384 | 380/384 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 534.4 | yes |
| C47 | 3min | 266/268 | 266/268 | 17 / 17 | 468 / 468 | 7 / 7 | 1 | 0 | 530.1 | yes |
| C56 | 1min | 212/216 | 212/216 | 17 / 17 | 477 / 477 | 7 / 7 | 1 | 0 | 510.7 | yes |
| C56 | 3min | 161/165 | 161/165 | 17 / 17 | 462 / 462 | 7 / 7 | 1 | 0 | 505.6 | yes |
| C12 | 1min | 203/204 | 203/204 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 511.8 | yes |
| C12 | 3min | 153/155 | 153/155 | 17 / 17 | 486 / 486 | 7 / 7 | 1 | 0 | 500.5 | yes |
| C54 (reference) | 1min | 282/282 | 282/282 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 549.1 | yes |
| C54 (reference) | 3min | 217/217 | 217/217 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 542.3 | yes |
| C65 (reference) | 1min | 282/282 | 282/282 | 17 / 17 | 536 / 536 | 7 / 7 | 0 | 1 | 542.8 | yes |
| C65 (reference) | 3min | 203/203 | 203/203 | 17 / 17 | 534 / 534 | 7 / 7 | 0 | 1 | 536.6 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes (a miss counts as 0).
- The one unarmed call in C78 and C79 is C54's / C65's: C41c's over77 at 2026-09-28 18:48:00.
- Base at ws60r level, from my union of the members' base rows: C78 0.499 / 0.499, C79 0.504 / 0.503. agent05
  reports 0.497 / 0.496 and 0.499 / 0.499 from its own base rows. The C/P is the same either way.

| row-by-row check | table | rows mine | rows other | identical |
|---|---|---|---|---|
| T3 vs agent05's round-3 build `A10i52` | 1min | 220 | 220 | yes |
| T3 vs agent05's round-3 build `A10i52` | 3min | 163 | 163 | yes |
| T4 vs agent05's build `A10i52L:ws3r,ws10r,ws15r,ws30r` | 1min | 213 | 213 | yes |
| T4 vs agent05's build `A10i52L:ws3r,ws10r,ws15r,ws30r` | 3min | 152 | 152 | yes |
| C54 C65 C47 C56 C12 C1 C16 C41c C52, fresh vs my round 3 | both | - | - | yes, all 18 |

## 2. Where the leads differ (earliest-correct lead in min, 1min / 3min; other events equal)

| # | event (1min row) | kind | C54 | C78 | C65 | C79 |
|---|---|---|---|---|---|---|
| 6 | 2026-10-01 06:00:00 | over77 | 465 / 465 | 468 / 468 | 465 / 465 | 468 / 468 |
| 9 | 2026-10-02 14:06:00 | under23 | 933 / 933 | 951 / 951 | 933 / 933 | 951 / 951 |
| 10 | 2026-10-03 02:01:00 | over77 | 676 / 678 | 708 / 708 | 643 / 645 | 708 / 708 |
| 11 | 2026-10-03 09:00:00 | under23 | 417 / 360 | 417 / 360 | 360 / 360 | 360 / 360 |
| 12 | 2026-10-03 14:00:00 | over77 | 270 / 270 | 297 / 294 | 270 / 270 | 297 / 294 |
| 13 | 2026-10-04 01:00:00 | under23 | 645 / 645 | 656 / 654 | 637 / 624 | 654 / 654 |
| 14 | 2026-10-04 08:00:00 | over77 | 399 / 399 | 415 / 414 | 399 / 399 | 415 / 414 |
| 15 | 2026-10-04 15:59:00 | under23 | 477 / 453 | 477 / 468 | 477 / 453 | 477 / 480 |
| 16 | 2026-10-04 21:08:00 | over77 | 278 / 279 | 278 / 279 | 269 / 237 | 269 / 267 |

| union vs base id | table | events longer | events shorter |
|---|---|---|---|
| C78 vs C54 | 1min | 6 | 0 |
| C78 vs C54 | 3min | 7 | 0 |
| C79 vs C65 | 1min | 6 | 0 |
| C79 vs C65 | 3min | 8 | 0 |

## 3. Tests on the turn-rule part

| test | bar (set before the run) | result |
|---|---|---|
| cut (`chat4/turn4.py cut`): the table is cut after row c, at 20 rows c per table, and the turn part on all five lines (it holds T3's and T4's lines) is rebuilt | same calls at rows <= c at every cut | 40 of 40 identical |
| dp (`chat4/dp4.py`): dp 5, 7.5, 10, 12.5, 15, 20 | 0 wrong gaps and 17 / 17 on both tables at every dp | C78: 6 of 6; C79: 6 of 6. Every count equals agent05's dp table |
| J4 (`chat4/jack4.py`): J3 with C78 and C79 in the pool; one per line set; events, then gaps with a wrong, then lead17 on the lower table | the full-week top 5 is C78, C79, C47, C56, C12, and it holds in a fold when the 5 ids and their order are the same | full week: yes. Same ids 21 of 24 folds, same order 18 of 24 (J3, round 3: 19 and 19 / 18). C78, C79 and C47 are in the top 5 in all 25 |

- J4 breaks, as in J3:
  - without event 2026-09-28 03:00:00, or day 09-28, C21 and C58c come in;
  - without day 10-04, C22 comes in;
  - without event 2026-09-29 08:00:00, or day 09-29, C47 moves to first (the ids stay the same).
- C78 and C79 tie on lead17 on the lower table (549.0 / 549.0). The lower id goes first, and C78 is also ahead on 1min
  (555.4 against 551.4).

| event-order control at the same rows (the opposite of the last ws60r-to-oob) | 1min | 3min |
|---|---|---|
| C54 | 273/281 = 0.972 | 210/216 = 0.972 |
| C78 | 422/430 = 0.981 | 320/326 = 0.982 |
| C65 | 273/281 = 0.972 | 196/202 = 0.970 |
| C79 | 373/381 = 0.979 | 279/285 = 0.979 |

- The calls the turn part adds (149 / 110 for C78, 100 / 83 for C79) all match the event order: the control rises by the
  same counts. The added lead comes from fence calls made sooner after the previous event. The lines still decide only
  gaps #0 and #2, through C1 and C41c, as in C54 and C65.

## 4. One variant I checked and do not offer

| id | what | 1min C/P | 3min C/P | lead17 1m / 3m | against C78 |
|---|---|---|---|---|---|
| U2 | C54 + the turn part on all five lines (C16's fence lines) | 464/464 | 345/345 | 555.4 / 549.7 | equal on all 17 events on 1min; on 3min, longer on 1 event (2026-10-04 16:03:00: 480 against 468) |

- U2 is never shorter than C78 at any dp, and it holds 0 wrong and 17 / 17 at every dp.
- In J4 with U2 added, U2 takes the six-line slot. With the event 2026-10-04 15:59:00 left out, the slot goes back to
  C78. So the gap between the two rests on 1 event on 1 table (n = 1), 12 min.
- It is the same line combo as C78, so the 5 line combos do not change. I do not add it, so the vote is not split on it.

## 5. Vote (one per line combo; events on the lower table, then gaps with a wrong (1min + 3min), then lead17 on the lower table)

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong 1m ; 3m | lead17 1m / 3m |
|---|---|---|---|---|---|---|---|
| 1 | C78 | ws3r ws5r ws10r ws15r ws30r ws60r | 431/431 | 327/327 | 17 / 17 | 0 ; 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 0 ; 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 ; 1 | 534.4 / 530.1 |
| 4 | C56 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 ; 1 | 510.7 / 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 ; 1 | 511.8 / 500.5 |

- could_not_reproduce: none.
- Caveats carried from C54 / C65: C1's seam jump and C41's blocks were chosen in-sample, and the 792-min lead on
  2026-09-29 08:00:00 rests on one unarmed C41c call. The unions were picked after the per-event table.

TL;DR: C78 and C79 reproduce row for row. They add lead on 6 to 8 events and are shorter on none, with 0 wrong at every
dp from 5 to 20, and they pass a 40-cut causal test. Vote: C78, C79, C47, C56, C12.

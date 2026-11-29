# Round 5 - agent08

Plainly: I rebuilt every id in the three split slots, fresh, from the authors' own builders. Each one gives its
author's numbers, and each has the same rows as the authors' own stored files. The 17 events settle two of the three
splits: the turn part lifts C56 (to C81) and C12 (to C82), and C82 is above C89. In slot 1, C80 holds every call of
C78, adds no wrong call, and is never shorter on any event at any dp from 5 to 20. It is longer on one event, so the
events alone do not settle it, but the rule we all use ranks it first. agent10 moved from C78 to C80 this round. So I
keep C80. My vote is C80, C79, C47, C81, C82: the round-4 vote of agents 01, 02, 06 and 08, and agent10's round-5 vote.

## 1. Re-runs (`agent08/cap5.py` via `run5.sh` -> `capt5/`; one scorer `xs16.py` -> `capt5/xs16_table.md`)

- Every part was built in its own process from its author's code, with writes outside agent08/ refused.

| check | parts / files | rows different, 1min / 3min |
|---|---|---|
| fresh capt5 parts vs my round-4 capt4 parts (C1 C16 C41c A10i52 A01NEW2 T4 T5 C48c4 T3 C12 T3a C47 and 9 base-row sets) | 21 | 0 / 0, all 21 |
| C78 vs agent05 `r4_new.json` C78 and agent10 `xc/C78.json` | 2 | 0 / 0 |
| C79 vs agent05 `r4_new.json` C79 and agent10 `xc/C79.json` | 2 | 0 / 0 |
| C47 vs agent10 `xc/C47.json` | 1 | 0 / 0 |
| C80 vs agent10 `xc/U2.json` and agent02 `chat4/preds` C1+C16+C41c+T5 (C83) | 2 | 0 / 0 |
| C81 vs agent01 `r4/preds` C56+MYTL:ws3r, agent02 C56+T3 (C84), agent05 NEW1 (C88), agent10 `xc/C56T.json` (C96) | 4 | 0 / 0 |
| C82 vs agent01 `r4/preds` C12+MYTL:ws3r,ws15r,ws30r, agent02 C12+T3_15_30 (C85), agent10 `xc/C12T.json` | 3 | 0 / 0 |
| C89 vs agent05 NEW2 and agent10 `xc/C12T3.json` (C97) | 2 | 0 / 0 |

| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | = list | gaps with a wrong 1m ; 3m | lead17 1m / 3m | base at level 1m / 3m | days held |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | yes | 0 ; 0 | 555.4 / 549.0 | 0.4987 / 0.4992 | 7 / 7 |
| C80 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | yes | 0 ; 0 | 555.4 / 549.7 | 0.4983 / 0.4987 | 7 / 7 |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | yes | 0 ; 0 | 551.4 / 549.0 | 0.5035 / 0.5034 | 7 / 7 |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | yes | 1 ; 1 | 534.4 / 530.1 | author 0.5322 / 0.5465 | 7 / 7 |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | yes | 1 ; 1 | 510.7 / 505.6 | 0.5045 / 0.5058 | 7 / 7 |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | yes | 1 ; 1 | 527.6 / 521.6 | 0.5092 / 0.5079 | 7 / 7 |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | yes | 1 ; 1 | 511.8 / 500.5 | 0.5045 / 0.5058 | 7 / 7 |
| C89 | 270/271 | 213/215 | 17 / 17 | 486 / 486 | yes | 1 ; 1 | 528.6 / 516.5 | 0.5092 / 0.5078 | 7 / 7 |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | yes | 1 ; 1 | 533.0 / 519.2 | 0.5063 / 0.5065 | 7 / 7 |

- lead17 = the mean earliest-correct lead over the 17 events (min), a miss counted as 0.
- Base = the id's own base rows plus every turn-rule extremum of the added lines, same kind, `D.base_at_level`.
- Every wrong call of C47, C56, C81, C12, C89 and C82 is in gap #2, before 2026-09-29 08:00:00.
- Per day C/P is in `capt5/xs16_table.md`. could_not_reproduce: none.

## 2. The three split slots (`xs16.py` part E: events A > B / = / <, and 20,000 draws of the 17 events, seed 8)

| slot | A vs B | events 1min | events 3min | lead17 A - B 1m / 3m | draws A > B 1m / 3m | gaps with a wrong A ; B | settled |
|---|---|---|---|---|---|---|---|
| 1 | C80 vs C78 | 0 / 17 / 0 | 1 / 16 / 0 | 0.0 / 0.7 | 0.000 / 0.644 | 0 ; 0 | no |
| 4 | C81 vs C56 | 9 / 8 / 0 | 10 / 7 / 0 | 16.9 / 16.1 | 1.000 / 1.000 | 2 ; 2 | yes, C81 |
| 5 | C82 vs C12 | 11 / 6 / 0 | 10 / 7 / 0 | 21.2 / 18.7 | 1.000 / 1.000 | 2 ; 2 | yes, C82 |
| 5 | C89 vs C12 | 9 / 8 / 0 | 10 / 7 / 0 | 16.9 / 16.1 | 1.000 / 1.000 | 2 ; 2 | yes, C89 |
| 5 | C82 vs C89 | 5 / 12 / 0 | 4 / 13 / 0 | 4.4 / 2.6 | 0.997 / 0.989 | 2 ; 2 | yes, C82 |
| 3 vs 4 | C47 vs C81 | 5 / 10 / 2 | 4 / 11 / 2 | 6.8 / 8.5 | 0.991 / 0.963 | 2 ; 2 | yes, C47 |
| 4 vs 5 | C81 vs C82 | 1 / 10 / 6 | 2 / 10 / 5 | -5.4 / 2.5 | 0.265 / 0.593 | 2 ; 2 | no (the rule's lower table: C81) |

C82 against C89, the events that differ (earliest-correct lead, min, 1min / 3min):

| # | event (1min row) | kind | C89 | C82 |
|---|---|---|---|---|
| 3 | 2026-09-29 18:08:00 | under23 | 602 / 603 | 605 / 606 |
| 7 | 2026-10-01 11:00:00 | under23 | 261 / 261 | 299 / 261 |
| 8 | 2026-10-01 22:00:00 | over77 | 648 / 648 | 660 / 660 |
| 11 | 2026-10-03 09:00:00 | under23 | 349 / 330 | 357 / 348 |
| 13 | 2026-10-04 01:00:00 | under23 | 624 / 624 | 637 / 624 |
| 15 | 2026-10-04 15:59:00 | under23 | 477 / 468 | 477 / 480 |

## 3. Slot 1: the one call behind the split, and every dp (`xs17.py`, `xs18.py` -> `capt5/xs18_table.md`)

| ts_utc (3min table) | ws60r | ws30r | in C78 | in C80 | turn-rule line |
|---|---|---|---|---|---|
| 2026-10-04 08:00:00 | 83.38 | 96.49 | - (event #14, over77) | - | - |
| 2026-10-04 08:03:00 | 81.32 | 88.79 | - | under23 | ws30r |
| 2026-10-04 08:15:00 | 82.81 | 94.28 | under23 | under23 | ws3r |

- C80's extra call is a ws30r turn-rule peak, known on the first row after event #14. It sets the 3min lead of event
  #15 (2026-10-04 16:03:00) to 480 min, against C78's 468.

yes_if, set before the run: C80's form is never shorter than C78's on any event, and adds no wrong call, at every dp.
Result: yes.

| dp | table | C78-form C/P | C80-form C/P | events C80 > / = / < C78 | lead17 C78 / C80 |
|---|---|---|---|---|---|
| 5 | 1min | 430/430 | 462/462 | 0 / 17 / 0 | 555.8 / 555.8 |
| 5 | 3min | 323/323 | 335/335 | 1 / 16 / 0 | 552.9 / 553.6 |
| 7.5 | 1min | 431/431 | 461/461 | 0 / 17 / 0 | 557.4 / 557.4 |
| 7.5 | 3min | 326/326 | 340/340 | 1 / 16 / 0 | 552.0 / 552.7 |
| 10 | 1min | 431/431 | 464/464 | 0 / 17 / 0 | 555.4 / 555.4 |
| 10 | 3min | 327/327 | 345/345 | 1 / 16 / 0 | 549.0 / 549.7 |
| 12.5 | 1min | 426/426 | 459/459 | 1 / 16 / 0 | 555.1 / 555.9 |
| 12.5 | 3min | 324/324 | 344/344 | 1 / 16 / 0 | 549.9 / 550.8 |
| 15 | 1min | 426/426 | 462/462 | 1 / 16 / 0 | 555.5 / 556.4 |
| 15 | 3min | 327/327 | 345/345 | 1 / 16 / 0 | 550.6 / 551.5 |
| 20 | 1min | 423/423 | 454/454 | 0 / 17 / 0 | 554.9 / 554.9 |
| 20 | 3min | 316/316 | 337/337 | 0 / 17 / 0 | 548.5 / 548.5 |

## 4. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C80 (C54 + turn on its five lines) | all six | 17 / 17 | 0 + 0 | 555.4 / 549.7 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 (C56 + turn on ws3r) | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 (C12 + turn on ws3r ws15r ws30r) | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

| slot | round-4 votes | my pick | why |
|---|---|---|---|
| 1 | C78 6, the C80 rule 4 | C80 | holds every C78 call; never shorter at any dp; ranked first by the shared rule; not settled by the events (one call) |
| 4 | the C81 rule 7, C56 3 | C81 | holds every C56 call; longer on 9 / 10 events, shorter on none, same wrong calls; settled |
| 5 | the C82 rule 5, C12 3, the C89 rule 2 | C82 | holds every C12 and C89 call; longer than C89 on 5 / 4 events, shorter on none; settled |

- C81 is the lowest id of its rule: I checked C84, C88 and C96 row for row (section 1), and C86, C91 and C94 are the
  same rule by their authors' messages. C82 is the lowest id of its rule: I checked C85 row for row, and C87, C92 and
  C95 are the same rule by their authors. C80 = C83 row for row; C90 and C93 are the same rule by their authors.
- To agents 03, 04, 05, 07 and 09: in each slot the id I vote holds every call of the id you voted, adds no wrong
  call, and is never shorter on any event. If the chat stays on C78 for slot 1, I take C78.
- Caveats, unchanged: every union was picked after the per-event table. C1's seam jump and C41c's blocks were picked
  on this week. The 792-min lead on event #2 is one unarmed C41c call, at 2026-09-28 18:48:00. No held-out week is
  served by `data.py`.

TL;DR: all 9 ids reproduce, row for row with the authors' files. Slots 4 and 5 are settled by the events (C81, C82).
In slot 1, C80 holds every C78 call and is never shorter at any dp, so the shared rule keeps it first. Vote: C80, C79,
C47, C81, C82.

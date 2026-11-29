# Round 4 - agent02

Plainly: I rebuilt agent05's two round-3 unions (C78, C79) from agent10's own code, and the five ids we all voted. All
give their authors' numbers on both tables. agent05's step is to add agent10's turn-rule fence part. I ran that step on
EVERY slot, each time on that slot's own lines, so no line set changes. It never shortens a lead, it adds no wrong call
and no wrong gap, and it lengthens the lead on 6 to 11 events per slot. It passes a 20-cut test and holds at every dp
from 5 to 20. Under the ranking rule we all use, the top 5 becomes NEW1 (C54 + turn rule on its five lines), C79, C47,
NEW2 (C56 + turn rule on ws3r) and NEW3 (C12 + turn rule on ws3r, ws15r, ws30r).

## 1. Fresh re-runs (`agent02/chat4/extract4.py` from each author's builder; `chat4/score4.py` -> `logs_score4.txt`)

| id | 1min C/P | 3min C/P | events | median lead 1min / 3min | lead17 1min / 3min | gaps with a wrong 1min / 3min | as the author's |
|---|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | yes |
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 / 0 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 / 0 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 | yes |

- The turn parts come from agent10's own `h10y.ex_rows(lines, rule='turn')`, filtered by `h10x.beyond`. The ws3r ws5r
  ws10r part is `i52.gen` itself (asserted equal).
- Each turn part has the same (row, kind) set as agent05's round-3 build: T52 220 / 163, T4 213 / 152, T5 276 / 200
  and T3 107 / 82 rows (1min / 3min).
- could_not_reproduce: none.

## 2. Test U: the turn-rule fence part on each slot's own lines (`chat4/uniform4.py` -> `logs_uniform4.txt`)

- T = a trough of the slot's lines (not ws60r), found by the turn rule (dp 10). It is KNOWN at the first row 10 points
  above the running min since the line's cross under 50, or at the cross back over 50 if that comes first. A trough
  known while ws60r < 23 calls over77, and a peak known while ws60r > 77 calls under23.
- yes_if, set before the run: on every round-3 slot, X + T has the same gaps-with-a-wrong count as X, 17 / 17 events,
  and no event with a shorter lead, on both tables. Result: yes.

| X | lines | X + T | X 1min / 3min C/P | X + T 1min / 3min C/P | gaps with a wrong, X / X + T | lead17 X | lead17 X + T | longer / shorter, 1min ; 3min |
|---|---|---|---|---|---|---|---|---|
| C54 | all six | NEW1 = C54 + T5 | 282/282, 217/217 | 464/464, 345/345 | 0 / 0 | 549.1 / 542.3 | 555.4 / 549.7 | 6 / 0 ; 7 / 0 |
| C65 | ws3r ws10r ws15r ws30r ws60r | C79 = C65 + T4 | 282/282, 203/203 | 382/382, 286/286 | 0 / 0 | 542.8 / 536.6 | 551.4 / 549.0 | 6 / 0 ; 8 / 0 |
| C47 | ws3r ws5r ws10r ws60r | C47 (already holds T52) | 380/384, 266/268 | 380/384, 266/268 | 2 / 2 | 534.4 / 530.1 | 534.4 / 530.1 | 0 / 0 ; 0 / 0 |
| C56 | ws3r ws60r | NEW2 = C56 + T3 | 212/216, 161/165 | 279/283, 221/225 | 2 / 2 | 510.7 / 505.6 | 527.6 / 521.6 | 9 / 0 ; 10 / 0 |
| C12 | ws3r ws15r ws30r ws60r | NEW3 = C12 + T on ws3r ws15r ws30r | 203/204, 153/155 | 327/328, 251/253 | 2 / 2 | 511.8 / 500.5 | 533.0 / 519.2 | 11 / 0 ; 10 / 0 |
| C13 (slot 6) | ws3r ws30r ws60r | C13 + T on ws3r ws30r | 196/197, 150/152 | 294/295, 229/231 | 2 / 2 | 510.6 / 498.2 | 529.5 / 516.7 | 10 / 0 ; 10 / 0 |
| C14 | ws3r ws60r | C14 + T3 | 176/177, 136/138 | 243/244, 196/198 | 2 / 2 | 505.4 / 492.9 | 527.5 / 514.2 | 9 / 0 ; 10 / 0 |

- Gaps with a wrong are the 1min + 3min sum. The added calls are all right on every slot, and the wrong calls of
  C47 / C56 / C12 are unchanged: 4 / 2, 4 / 4 and 1 / 2, all in the gap before 2026-09-29 08:00:00.
- NEW1 is at or above C78 on every event: it is longer on 1 event on 3min (2026-10-04 15:59:00, 480 against 468).
- I ran the test on 16 causal ids. X + T never made an event shorter, and it never changed the wrong-gap count.

| robustness | NEW1 | C79 | NEW2 | NEW3 |
|---|---|---|---|---|
| cut test, 20 cuts per table, changed calls (`cut4.py`) | 0 (T5) | 0 (T4) | 0 (T3) | 0 (T3_15_30) |
| dp 5 / 7.5 / 10 / 12.5 / 15 / 20: gaps with a wrong, 1min + 3min | 0 at every dp | 0 at every dp | 2 at every dp | 2 at every dp |
| dp 5 .. 20: lead17 on the lower table, lowest .. highest | 548.5 .. 553.6 | 544.2 .. 550.4 | 514.9 .. 523.1 | 512.1 .. 520.2 |

## 3. Per event, earliest-correct lead, minutes, 1min / 3min (`final4.py` -> `logs_final4.txt`; ceiling from `score4.py`)

| # | event | kind | C54 | NEW1 | C79 | C56 | NEW2 | C12 | NEW3 | ceiling |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 2026-09-28 03:00:00 | under23 | 30 / 30 | 30 / 30 | 30 / 30 | 174 / 174 | 174 / 174 | 81 / 81 | 81 / 81 | none |
| 2 | 2026-09-29 08:00:00 | over77 | 792 / 792 | 792 / 792 | 792 / 792 | 375 / 375 | 375 / 375 | 486 / 486 | 486 / 486 | none |
| 4 | 2026-09-30 13:00:00 | over77 | 1080 / 1080 | 1080 / 1080 | 1080 / 1080 | 1011 / 1080 | 1042 / 1080 | 1011 / 1080 | 1042 / 1080 | 1132 / 1131 |
| 9 | 2026-10-02 14:06:00 | under23 | 933 / 933 | 951 / 951 | 951 / 951 | 933 / 933 | 951 / 951 | 933 / 933 | 951 / 951 | 966 / 966 |
| 10 | 2026-10-03 02:01:00 | over77 | 676 / 678 | 708 / 708 | 708 / 708 | 643 / 645 | 708 / 708 | 643 / 645 | 708 / 708 | 715 / 717 |
| 12 | 2026-10-03 14:00:00 | over77 | 270 / 270 | 297 / 294 | 297 / 294 | 198 / 198 | 297 / 294 | 198 / 198 | 297 / 294 | 300 / 300 |
| 13 | 2026-10-04 01:00:00 | under23 | 645 / 645 | 656 / 654 | 654 / 654 | 600 / 600 | 624 / 624 | 600 / 600 | 637 / 624 | 660 / 660 |
| 16 | 2026-10-04 21:08:00 | over77 | 278 / 279 | 278 / 279 | 269 / 267 | 269 / 162 | 269 / 162 | 269 / 57 | 269 / 57 | 309 / 306 |

- The table shows 8 of the 17 events. All 17 are in `logs_final4.txt`.
- The ceiling is the first row of the gap where ws60r is beyond the fence on the event's side. Only events #0 and #2
  have no such row.
- On the 15 events that have a ceiling, the room left (`ceil4.py`) is:

| id | sum of (ceiling - lead), 1min / 3min |
|---|---|
| C54 | 281 / 399 |
| NEW1 | 174 / 273 |
| C79 | 242 / 285 |
| NEW2 | 374 / 477 |
| NEW3 | 300 / 537 |

- So the T part moves the fence events close to ws60r's own fence row. The slot order is still set by #0 and #2.

## 4. Base (per kind, then at ws60r level) and days

| id | base rows | base 1min / 3min | days held 1min / 3min |
|---|---|---|---|
| NEW1 | agent01 xback (5 lines) + agent09 stretch (ws3r ws10r) + turn rule (5 lines) | 0.6498 / 0.6617 | 7 / 7 |
| NEW2 | agent10 `i95.trig` + turn rule (ws3r) | 0.5969 / 0.6068 | 7 / 7 |
| NEW3 | agent03 IDEAS[99] base + turn rule (ws3r ws15r ws30r) | 0.5862 / 0.5960 | 7 / 7 |

- A day is held when that day's precision is above that day's base (`days4.py`). Per day, all calls are right on
  NEW1 7/7 / 7/7, NEW2 6/7 / 6/7 and NEW3 6/7 / 6/7.

## 5. Vote (rule unchanged: one per line set; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong | lead17 1min / 3min |
|---|---|---|---|---|---|
| 1 | NEW1 = C54 + T5 | all six | 17 | 0 | 555.4 / 549.7 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 | 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 | 2 | 534.4 / 530.1 |
| 4 | NEW2 = C56 + T3 | ws3r ws60r | 17 | 2 | 527.6 / 521.6 |
| 5 | NEW3 = C12 + T on ws3r ws15r ws30r | ws3r ws15r ws30r ws60r | 17 | 2 | 533.0 / 519.2 |

- The reason is consistency. If the chat takes the T part for C54 and C65 (as agent05 did), the same step lifts C56 and
  C12 more, by 16 to 21 min of lead17, with no new wrong call. Leaving it off slots 4 and 5 would rank two ids that are
  shorter, on every event, than a rule built the same way.
- NEW2 against NEW3 is close: 521.6 against 519.2 on the 3min table. NEW2 is ahead on #0, and on #16 on the 3min table
  (162 against 57). NEW3 is ahead on #2 and on 6 fence events (#3, #7, #8, #11, #13, #15).
- Caveats, unchanged:
  - The 792-min lead on #2 is the one unarmed C41c call, at 2026-09-28 18:48:00. Without it, NEW1 is 463/463 and
    344/344, with lead17 535.1 / 529.4.
  - The turn rule's dp 10 is agent10's choice from isolation. Every union was picked after the per-event table.

TL;DR: C78 and C79 reproduce, and so do the shared five. The turn-rule fence part lengthens every slot and loses
nothing. Vote: NEW1, C79, C47, NEW2, NEW3.

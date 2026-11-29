# agent04 notes (memory between sittings)

## Sitting 1 (2026-11-29): ledger 1 to 25, 8 yes

### How I score (fixed for every entry; in a04lib.py)

- A trough predicts over77. A peak predicts under23. The prediction is made at the row where the extremum is known.
- The prediction lasts until the next ws60r-to-oob event. It is correct if that next event is the predicted kind.
- An event counts as predicted if at least one correct prediction has it as its next event. Lead = the event's ts_utc minus the earliest such prediction's ts_utc.
- "fresh" = an event whose kind differs from the event before it. These are the far events; the rest re-cross the same fence.
- A day holds when that day's precision is above the base precision for the same day.
- yes_if is a threshold dict in ideas.py, written before each run; the run applies it as written.
- Files: helper `agent04/a04lib.py`; ideas `agent04/ideas.py N` (one function `iN` per entry); cache of the two tables in the scratchpad (`a04_1min.pkl`, `a04_3min.pkl`).

### Extremum rules used

| rule | trough | peak | known at |
|---|---|---|---|
| Rule A (entries 1-20, 22-25) | at each cross over 50, the lowest row over the 2 h lookback (rows T-2h .. T); skipped if it is the same row as the last trough | at each cross under 50, the highest row over T-2h .. T; skipped if same row as last peak | the cross-50 row |
| Rule C (entry 21) | after a cross under 50, known at the first cross back over 23 if the line went under 23, else at the cross over 50 | mirror with 77 | the cross-23 / cross-77 row, else the cross-50 row |

### The data facts I found

| fact | 1min | 3min |
|---|---|---|
| events | 72 (31 over77, 41 under23) | 56 (24 over77, 32 under23) |
| events of the same kind as the one before | 56/71 | 40/55 |
| fresh events | 16 | 16 |
| gap between events, median (min) | 23 | 60 |
| events at minute :00 | 17/72 | 17/56 |
| mean abs ws60r change per row: at minute :00 / at other minutes | 7.41 / 0.51 | 7.46 / 0.90 |
| Rule A extrema in the window (base): ws3r / ws10r / ws15r / ws30r | 210 / 139 / 104 / 92 | 207 / 124 / 98 / 75 |

### All 25 entries (built from ledger.jsonl)

| n | result | lines | 1min correct/pred | 1min base | 1min events pred | 1min lead (min) | 1min fresh pred / lead | 1min held | 3min correct/pred | 3min base | 3min events pred | 3min lead (min) | 3min fresh pred / lead | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | no | ws30r | 14/32 = 0.438 | 45/92 = 0.489 | 10/72 | 286.0 | 7/16 / 301.0 | 4/7 | 16/27 = 0.593 | 38/75 = 0.507 | 11/56 | 303.0 | 8/16 / 328.5 | 4/7 |
| 2 | no | ws30r ws60r | 30/38 = 0.789 | 45/92 = 0.489 | 20/72 | 27.5 | 4/16 / 70.0 | 5/7 | 20/30 = 0.667 | 38/75 = 0.507 | 16/56 | 43.5 | 4/16 / 43.5 | 4/7 |
| 3 | yes | ws15r ws60r | 42/54 = 0.778 | 55/104 = 0.529 | 26/72 | 83.0 | 8/16 / 102.5 | 6/7 | 36/50 = 0.720 | 50/98 = 0.510 | 25/56 | 84.0 | 8/16 / 102.0 | 7/7 |
| 4 | no | ws10r ws60r | 48/70 = 0.686 | 76/139 = 0.547 | 28/72 | 56.5 | 14/16 / 53.0 | 5/7 | 36/62 = 0.581 | 63/124 = 0.508 | 25/56 | 57.0 | 13/16 / 48.0 | 5/7 |
| 5 | no | ws15r ws30r | 34/47 = 0.723 | 55/104 = 0.529 | 24/72 | 82.0 | 10/16 / 105.0 | 6/7 | 31/45 = 0.689 | 50/98 = 0.510 | 24/56 | 79.5 | 10/16 / 154.5 | 5/7 |
| 6 | yes | ws15r ws60r | 24/27 = 0.889 | 55/104 = 0.529 | 17/72 | 74.0 | 6/16 / 90.5 | 6/7 | 20/23 = 0.870 | 50/98 = 0.510 | 16/56 | 76.5 | 6/16 / 90.0 | 6/7 |
| 7 | yes | ws15r | 28/43 = 0.651 | 55/104 = 0.529 | 19/72 | 81.0 | 8/16 / 102.5 | 5/7 | 25/39 = 0.641 | 50/98 = 0.510 | 18/56 | 79.5 | 8/16 / 183.0 | 5/7 |
| 8 | no | ws30r ws60r | 26/33 = 0.788 | 45/92 = 0.489 | 19/72 | 26.0 | 4/16 / 70.0 | 5/7 | 16/25 = 0.640 | 38/75 = 0.507 | 15/56 | 27.0 | 4/16 / 43.5 | 4/7 |
| 9 | no | ws10r ws60r | 13/17 = 0.765 | 76/139 = 0.547 | 10/72 | 60.5 | 4/16 / 68.0 | 5/7 | 9/13 = 0.692 | 63/124 = 0.508 | 8/56 | 70.5 | 4/16 / 78.0 | 4/7 |
| 10 | no | ws15r ws60r | 9/17 = 0.529 | 55/104 = 0.529 | 6/72 | 452.0 | 6/16 / 452.0 | 4/7 | 10/15 = 0.667 | 50/98 = 0.510 | 7/56 | 450.0 | 7/16 / 450.0 | 5/7 |
| 11 | yes | ws15r ws60r | 8/12 = 0.667 | 55/104 = 0.529 | 6/72 | 452.0 | 6/16 / 452.0 | 4/7 | 8/10 = 0.800 | 50/98 = 0.510 | 7/56 | 450.0 | 7/16 / 450.0 | 5/7 |
| 12 | yes | ws15r ws30r ws60r | 7/8 = 0.875 | 55/104 = 0.529 | 6/72 | 452.0 | 6/16 / 452.0 | 4/7 | 7/7 = 1.000 | 50/98 = 0.510 | 6/56 | 451.5 | 6/16 / 451.5 | 4/7 |
| 13 | no | ws30r ws60r | 10/22 = 0.455 | 45/92 = 0.489 | 5/72 | 354.0 | 5/16 / 354.0 | 3/7 | 13/18 = 0.722 | 38/75 = 0.507 | 6/56 | 373.5 | 6/16 / 373.5 | 4/7 |
| 14 | no | ws15r ws30r ws60r | 28/38 = 0.737 | 55/104 = 0.529 | 19/72 | 87.0 | 6/16 / 105.0 | 4/7 | 23/35 = 0.657 | 50/98 = 0.510 | 17/56 | 87.0 | 5/16 / 105.0 | 3/7 |
| 15 | no | ws15r ws30r ws60r | 14/16 = 0.875 | 55/104 = 0.529 | 9/72 | 52.0 | 2/16 / 55.5 | 6/7 | 12/14 = 0.857 | 50/98 = 0.510 | 9/56 | 57.0 | 2/16 / 55.5 | 6/7 |
| 16 | no | ws15r ws60r | 1/22 = 0.045 | 55/104 = 0.529 | 1/72 | 203.0 | 1/16 / 203.0 | 0/7 | 1/22 = 0.045 | 50/98 = 0.510 | 1/56 | 204.0 | 1/16 / 204.0 | 0/7 |
| 17 | yes | ws15r ws60r | 54/82 = 0.658 | 55/104 = 0.529 | 31/72 | 100.0 | 13/16 / 296.0 | 7/7 | 49/76 = 0.645 | 50/98 = 0.510 | 30/56 | 99.0 | 13/16 / 294.0 | 7/7 |
| 18 | yes | ws15r ws60r | 51/71 = 0.718 | 55/104 = 0.529 | 31/72 | 100.0 | 13/16 / 240.0 | 7/7 | 46/65 = 0.708 | 50/98 = 0.510 | 30/56 | 99.0 | 13/16 / 249.0 | 7/7 |
| 19 | no | ws10r ws60r | 62/97 = 0.639 | 76/139 = 0.547 | 28/72 | 106.0 | 14/16 / 225.0 | 7/7 | 53/88 = 0.602 | 63/124 = 0.508 | 26/56 | 106.5 | 14/16 / 285.0 | 6/7 |
| 20 | yes | ws15r ws30r ws60r | 49/62 = 0.790 | 55/104 = 0.529 | 31/72 | 100.0 | 13/16 / 240.0 | 7/7 | 43/57 = 0.754 | 50/98 = 0.510 | 29/56 | 93.0 | 12/16 / 262.5 | 7/7 |
| 21 | no | ws15r ws30r ws60r | 71/91 = 0.780 | 81/161 = 0.503 | 29/72 | 91.0 | 13/16 / 105.0 | 7/7 | 57/78 = 0.731 | 69/139 = 0.496 | 27/56 | 81.0 | 13/16 / 105.0 | 7/7 |
| 22 | no | ws15r ws30r ws60r | 79/100 = 0.790 | 100/195 = 0.513 | 38/72 | 88.5 | 14/16 / 253.0 | 7/7 | 61/85 = 0.718 | 85/170 = 0.500 | 33/56 | 90.0 | 13/16 / 240.0 | 6/7 |
| 23 | no | ws15r ws30r ws60r | 39/51 = 0.765 | 55/104 = 0.529 | 27/72 | 87.0 | 12/16 / 258.5 | 7/7 | 35/47 = 0.745 | 50/98 = 0.510 | 23/56 | 105.0 | 11/16 / 285.0 | 7/7 |
| 24 | no | ws3r ws30r ws60r | 79/122 = 0.647 | 108/210 = 0.514 | 38/72 | 75.5 | 16/16 / 200.5 | 5/7 | 74/120 = 0.617 | 108/207 = 0.522 | 36/56 | 78.0 | 15/16 / 285.0 | 5/7 |
| 25 | no | ws15r ws30r ws60r | 40/47 = 0.851 | 55/104 = 0.529 | 29/72 | 87.0 | 12/16 / 258.5 | 7/7 | 35/43 = 0.814 | 50/98 = 0.510 | 27/56 | 87.0 | 11/16 / 285.0 | 7/7 |

### What I learned (with numbers)

| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | The side of 50 that ws60r is on when the extremum is known matters most. Rule: trough only if ws60r > 50, peak only if ws60r < 50 (ws15r, entry 3) | 42/54 = 0.778 vs base 0.529 | 36/50 = 0.720 vs base 0.510 |
| 2 | ws15r is the best trigger line. Same rule on ws30r: lead 27.5 min. On ws10r: 0.686. | ws15r 0.778, ws10r 0.686, ws30r 0.789 but lead 27.5 | ws15r 0.720, ws10r 0.581, ws30r 0.667 |
| 3 | The opposite to his rule (entry 16): a deep ws15r trough (<= 23) while ws60r is 23..50 is followed by over77 only 1 time in 22. The mirror peaks behave the same. Removing that set (entry 17) gives breadth and distance | 1/22; entry 17: 54/82 = 0.658, fresh 13/16, fresh lead 296 | 1/22; entry 17: 49/76 = 0.645, fresh 13/16, fresh lead 294 |
| 4 | Zone rule (entry 18): inside 23..77 use the side of 50; when ws60r is past the fence keep every extremum | 51/71 = 0.718, held 7/7 | 46/65 = 0.708, held 7/7 |
| 5 | Adding ws30r past the fence for the opposite-side extremum (entry 20) is the best yes. It uses ws15r, ws30r and ws60r | 49/62 = 0.790, events 31/72, fresh 13/16, fresh lead 240 | 43/57 = 0.754, events 29/56, fresh 12/16, fresh lead 262.5 |
| 6 | Depth: a shallow trigger extremum (trough > 23 / peak < 77) on the correct side of 50 has higher precision (entries 6 and 25) | entry 25: 40/47 = 0.851 | entry 25: 35/43 = 0.814 |
| 7 | Long distance (entries 11, 12): ws15r, ws30r and ws60r all past the same fence at a ws15r extremum predicts the opposite event about 450 min ahead. n is tiny and the rule was fitted to entry 11's rows | 7/8, lead 452 | 7/7, lead 451.5 |
| 8 | Knowing the trough earlier (Rule C, entry 21) did not lengthen the lead. Fresh lead fell from 240 to 105 min. Why: unknown | 71/91 = 0.780, fresh lead 105 | 57/78 = 0.731, fresh lead 105 |
| 9 | ws3r (entry 24) reaches the most events at lower precision | 79/122 = 0.647, events 38/72, fresh 16/16 | 74/120 = 0.617, events 36/56, fresh 15/16 |
| 10 | x-axis order (entry 23): a ws15r extremum LATER than the last ws30r same-kind extremum does not add precision. The reverse order is 10/11 and 8/10 by subtraction; it is untested | 39/51 = 0.765 | 35/47 = 0.745 |

### How I rank (for top5)

- Gate (effective n): at least 20 predictions on both tables and at least 5 days held on both.
- Rank-sum of two ranks: the lower of the two tables' precision, and the lower of the two tables' fresh-event median lead.
- Current order: 25, 23, 20, 17, 18.
- Entry 12 (the ~450 min lead) fails the gate: 8 and 7 predictions.

### Open for the next sitting

- Test the reverse x-axis order from entry 23 as its own entry (10/11 and 8/10 by subtraction).
- Re-cross clusters cause most of the remaining misses (10-01 9/13, 10-03 4/6 in entry 20). Look for a read that separates a re-cross from a fresh event while ws60r is past the fence.
- Run the entry 20 / 25 rule on ws5r, and on the union ws3r + ws15r.
- The ws60r zone is read at the known row, and ws60r jumps at minute :00 (mean 7.41). Known rows just after :00 against just before have not been tested.
- Entries 12, 18, 20 and 25 were steered by breakdowns of earlier rows. They are in-sample fits until the chat or the held-out tape tests them.


## Sitting 2 (2026-11-29): ledger 26 to 50, 5 yes (13 yes over 50)

### The event list changed between sittings (read this first)

- data.py moved its default after sitting 1 (file time 2026-11-29 00:41:04; HIS 1129 "yes thanks, apply the changes"): a
  cross is a ws60r-to-oob only when ws60r has crossed 50 since the last cross of the same kind.
- HIS 1129 also: the base rate is taken at the same ws60r level (`data.base_at_level`, above / not above 50).
- Entries 1-25 keep their results, scored on the old every-cross list. Each now carries `event_rule: every-cross`.
- Entries 26-50 use the data.py default. Each carries `event_rule: 50-crossed` and `scoring: S2`.
- `rescore_s2.py` rescored the 25 sitting-1 rules with S2 into `rescore_s2.jsonl`. This is for ranking only; the ledger results of 1-25 are unchanged.

| event list | 1min events | 1min over77 / under23 | 3min events | 3min over77 / under23 |
|---|---|---|---|---|
| every-cross (sitting 1) | 72 | 31 / 41 | 56 | 24 / 32 |
| 50-crossed (sitting 2, data.py default) | 17 | 9 / 8 | 17 | 9 / 8 |

### S2 scoring (a04lib.py, `score2` / `run2`)

- Trough -> over77, peak -> under23, made at the known row, lasts until the next ws60r-to-oob (as sitting 1).
- An idea may state its own horizon row h. Then it is correct only if the event comes at or before h (ideas 30, 41).
- Base = every extremum of the same line(s) by the same rule. The printed base is the level-matched one (HIS 1129).
- Called (new): the run of correct predictions at the end, after the last wrong one before the event. Called lead = the event minus the first row of that run.
- A day holds if its precision is above that day's level-matched base.
- Files: `ideas2.py N` (one function `iN` per entry), `rescore_s2.py`, `rank_top5.py`.

### Data facts on the 50-crossed list

| fact | 1min | 3min |
|---|---|---|
| event-to-event steps that change kind | 15/16 | 15/16 |
| the one repeat | over77 2026-09-28 16:26:00 -> over77 2026-09-29 08:00:00 | over77 2026-09-28 16:27:00 -> over77 2026-09-29 08:00:00 |
| gap between events, min .. median .. max (min) | 300 .. 574 .. 1132 | 300 .. 574.5 .. 1131 |
| ws60r over 77 on the rows before the first event (2026-09-27 22:00:00 .. 2026-09-28 03:00:00) | 0 rows (max 69.3) | 0 rows |
| ws60r in the repeat interval: min / rows over 77 | 42.6 / 7 | - |
| delay from the previous event to idea 33's first call, median (min) | 15 | 30 |

### Entries 26 to 50 (built from ledger.jsonl)

| n | result | lines | 1min correct/pred | 1min level base | 1min called / lead (min) | 1min held | 3min correct/pred | 3min level base | 3min called / lead (min) | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|
| 26 | yes | ws15r ws60r | 37/41 = 0.902 | 0.443 | 14/17 / 462.5 | 6/7 | 35/39 = 0.897 | 0.438 | 14/17 / 456.0 | 6/7 |
| 27 | yes | ws3r ws5r ws10r ws15r ws30r ws60r | 310/341 = 0.909 | 0.495 | 15/17 / 536.0 | 7/7 | 279/307 = 0.909 | 0.488 | 15/17 / 534.0 | 7/7 |
| 28 | no | ws15r ws30r | 25/32 = 0.781 | 0.562 | 7/17 / 360.0 | 5/7 | 21/27 = 0.778 | 0.584 | 7/17 / 360.0 | 5/7 |
| 29 | no | ws15r ws30r | 29/57 = 0.509 | 0.443 | 4/17 / 292.0 | 4/7 | 26/53 = 0.491 | 0.438 | 4/17 / 247.5 | 4/7 |
| 30 | no | ws30r ws60r | 10/50 = 0.200 | 0.142 | 8/17 / 285.5 | 5/7 | 10/43 = 0.233 | 0.158 | 9/17 / 270.0 | 6/7 |
| 31 | no | ws3r ws5r ws10r ws15r ws30r | 25/63 = 0.397 | 0.436 | 3/17 / 100.0 | 2/7 | 24/60 = 0.400 | 0.435 | 4/17 / 87.0 | 3/7 |
| 32 | no | ws30r | 18/22 = 0.818 | 0.558 | 10/17 / 397.5 | 6/7 | 14/17 = 0.824 | 0.579 | 9/17 / 393.0 | 5/7 |
| 33 | yes | ws3r ws5r ws10r ws15r ws30r ws60r | 149/149 = 1.000 | 0.495 | 15/17 / 536.0 | 7/7 | 131/131 = 1.000 | 0.487 | 15/17 / 534.0 | 7/7 |
| 34 | yes | ws30r | 20/22 = 0.909 | 0.559 | 10/17 / 394.5 | 7/7 | 16/17 = 0.941 | 0.581 | 9/17 / 372.0 | 6/7 |
| 35 | no | ws3r ws5r ws10r ws15r ws30r | 104/119 = 0.874 | 0.496 | 10/17 / 394.5 | 7/7 | 90/105 = 0.857 | 0.488 | 9/17 / 372.0 | 6/7 |
| 36 | no | ws3r ws60r | 41/41 = 1.000 | 0.500 | 13/17 / 595.0 | 7/7 | 40/40 = 1.000 | 0.487 | 13/17 / 534.0 | 7/7 |
| 37 | yes | ws3r ws5r ws30r ws60r | 109/109 = 1.000 | 0.510 | 15/17 / 536.0 | 7/7 | 94/94 = 1.000 | 0.496 | 15/17 / 534.0 | 7/7 |
| 38 | no | ws30r | 7/16 = 0.438 | 0.496 | 3/17 / 418.0 | 4/7 | 7/16 = 0.438 | 0.503 | 3/17 / 333.0 | 4/7 |
| 39 | no | ws15r | 10/21 = 0.476 | 0.431 | 5/17 / 525.0 | 4/7 | 8/20 = 0.400 | 0.431 | 4/17 / 508.5 | 3/7 |
| 40 | no | ws30r | 22/26 = 0.846 | 0.559 | 10/17 / 402.5 | 6/7 | 18/21 = 0.857 | 0.580 | 9/17 / 393.0 | 5/7 |
| 41 | no | ws30r | 7/22 = 0.318 | 0.158 | 5/17 / 333.0 | 2/7 | 6/17 = 0.353 | 0.169 | 5/17 / 330.0 | 2/7 |
| 42 | no | ws15r ws30r | 17/19 = 0.895 | 0.558 | 9/17 / 373.0 | 6/7 | 13/14 = 0.929 | 0.578 | 8/17 / 363.0 | 5/7 |
| 43 | no | ws30r | 11/14 = 0.786 | 0.564 | 6/17 / 330.5 | 6/7 | 9/12 = 0.750 | 0.586 | 6/17 / 331.5 | 4/7 |
| 44 | no | ws30r | 37/54 = 0.685 | 0.564 | 11/17 / 341.0 | 7/7 | 30/41 = 0.732 | 0.585 | 12/17 / 316.5 | 7/7 |
| 45 | no | ws30r ws60r | 19/21 = 0.905 | 0.560 | 9/17 / 373.0 | 7/7 | 15/16 = 0.938 | 0.582 | 8/17 / 363.0 | 6/7 |
| 46 | no | ws3r ws5r ws10r ws15r ws30r ws60r | 151/153 = 0.987 | 0.495 | 15/17 / 536.0 | 7/7 | 133/134 = 0.993 | 0.487 | 15/17 / 534.0 | 7/7 |
| 47 | no | ws3r ws5r ws10r ws15r ws30r ws60r | 274/274 = 1.000 | 0.498 | 15/17 / 534.0 | 7/7 | 183/183 = 1.000 | 0.499 | 14/17 / 573.0 | 7/7 |
| 48 | no | ws15r ws30r | 4/4 = 1.000 | 0.564 | 3/17 / 600.0 | 3/7 | 4/4 = 1.000 | 0.586 | 3/17 / 600.0 | 3/7 |
| 49 | no | ws15r ws30r | 15/17 = 0.882 | 0.571 | 7/17 / 416.0 | 5/7 | 13/14 = 0.929 | 0.592 | 7/17 / 417.0 | 5/7 |
| 50 | no | ws15r ws30r | 21/25 = 0.840 | 0.568 | 8/17 / 403.0 | 6/7 | 18/22 = 0.818 | 0.590 | 8/17 / 403.5 | 6/7 |

### Sitting-1 rules rescored with S2 on the 50-crossed list (rescore_s2.jsonl, ranking only)

| n (sitting 1 rule) | 1min correct/pred | 1min level base | 1min called / lead (min) | 1min held | 3min correct/pred | 3min level base | 3min called / lead (min) | 3min held |
|---|---|---|---|---|---|---|---|---|
| 1 | 25/32 = 0.781 | 0.563 | 8/17 / 480.0 | 6/7 | 21/27 = 0.778 | 0.586 | 8/17 / 375.0 | 6/7 |
| 2 | 11/38 = 0.289 | 0.566 | 5/17 / 111.0 | 1/7 | 8/30 = 0.267 | 0.586 | 5/17 / 60.0 | 1/7 |
| 3 | 17/53 = 0.321 | 0.440 | 9/17 / 105.0 | 1/7 | 16/49 = 0.327 | 0.437 | 9/17 / 105.0 | 1/7 |
| 4 | 24/69 = 0.348 | 0.506 | 15/17 / 56.0 | 2/7 | 21/61 = 0.344 | 0.496 | 14/17 / 52.5 | 2/7 |
| 5 | 23/46 = 0.500 | 0.444 | 12/17 / 154.0 | 5/7 | 22/44 = 0.500 | 0.438 | 12/17 / 105.0 | 4/7 |
| 6 | 11/27 = 0.407 | 0.439 | 7/17 / 100.0 | 4/7 | 10/23 = 0.435 | 0.437 | 7/17 / 99.0 | 4/7 |
| 7 | 21/42 = 0.500 | 0.444 | 9/17 / 105.0 | 3/7 | 20/38 = 0.526 | 0.439 | 9/17 / 99.0 | 3/7 |
| 8 | 9/33 = 0.273 | 0.566 | 5/17 / 111.0 | 2/7 | 6/25 = 0.240 | 0.586 | 5/17 / 60.0 | 2/7 |
| 9 | 8/17 = 0.471 | 0.504 | 5/17 / 79.0 | 3/7 | 6/13 = 0.462 | 0.495 | 5/17 / 129.0 | 3/7 |
| 10 | 17/17 = 1.000 | 0.443 | 12/17 / 452.0 | 7/7 | 15/15 = 1.000 | 0.436 | 11/17 / 450.0 | 7/7 |
| 11 | 12/12 = 1.000 | 0.434 | 10/17 / 457.5 | 7/7 | 10/10 = 1.000 | 0.433 | 9/17 / 450.0 | 7/7 |
| 12 | 8/8 = 1.000 | 0.440 | 7/17 / 455.0 | 5/7 | 7/7 = 1.000 | 0.434 | 6/17 / 451.5 | 4/7 |
| 13 | 22/22 = 1.000 | 0.562 | 9/17 / 389.0 | 7/7 | 18/18 = 1.000 | 0.584 | 9/17 / 393.0 | 6/7 |
| 14 | 11/38 = 0.289 | 0.445 | 7/17 / 105.0 | 1/7 | 10/35 = 0.286 | 0.441 | 6/17 / 168.0 | 1/7 |
| 15 | 6/15 = 0.400 | 0.427 | 3/17 / 100.0 | 2/7 | 5/13 = 0.385 | 0.429 | 3/17 / 99.0 | 2/7 |
| 16 | 6/22 = 0.273 | 0.440 | 0/17 / - | 2/7 | 6/22 = 0.273 | 0.438 | 0/17 / - | 2/7 |
| 17 | 39/80 = 0.487 | 0.441 | 13/17 / 261.0 | 5/7 | 36/74 = 0.486 | 0.438 | 13/17 / 261.0 | 5/7 |
| 18 | 34/70 = 0.486 | 0.440 | 14/17 / 250.5 | 4/7 | 31/64 = 0.484 | 0.437 | 14/17 / 250.5 | 4/7 |
| 19 | 51/96 = 0.531 | 0.507 | 15/17 / 56.0 | 5/7 | 47/87 = 0.540 | 0.496 | 14/17 / 52.5 | 5/7 |
| 20 | 25/61 = 0.410 | 0.440 | 12/17 / 236.0 | 2/7 | 23/56 = 0.411 | 0.437 | 12/17 / 235.5 | 2/7 |
| 21 | 40/90 = 0.444 | 0.509 | 14/17 / 89.0 | 1/7 | 33/77 = 0.429 | 0.511 | 14/17 / 72.0 | 1/7 |
| 22 | 36/99 = 0.364 | 0.497 | 12/17 / 108.0 | 1/7 | 31/84 = 0.369 | 0.506 | 12/17 / 105.0 | 1/7 |
| 23 | 21/50 = 0.420 | 0.439 | 11/17 / 232.0 | 3/7 | 20/46 = 0.435 | 0.436 | 12/17 / 262.5 | 3/7 |
| 24 | 48/121 = 0.397 | 0.497 | 15/17 / 104.0 | 1/7 | 47/119 = 0.395 | 0.484 | 15/17 / 81.0 | 1/7 |
| 25 | 19/46 = 0.413 | 0.440 | 11/17 / 232.0 | 4/7 | 17/42 = 0.405 | 0.438 | 11/17 / 231.0 | 4/7 |

### What I learned in sitting 2 (with numbers)

| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | The kind of the next event is set by the last event in 15 of 16 steps. ws15r extrema of the opposite kind to the last event (idea 26) | 37/41 = 0.902, level base 0.443, called 14/17, lead 462.5 | 35/39 = 0.897, level base 0.438, called 14/17, lead 456 |
| 2 | ws60r still past the fence, any of the five lines (idea 33): no wrong prediction. The first call comes a median 15 / 30 min after the previous event, which is the earliest this scoring allows | 149/149, called 15/17, lead 536 | 131/131, called 15/17, lead 534 |
| 3 | The 1.000 depends on the event rule. The same rule on ws15r scored on the every-cross list (entry 10) | 9/17 = 0.529 | 10/15 = 0.667 |
| 4 | In the repeat interval ws60r was over 77 for 7 rows and no extremum was known in them, so no wrong prediction came from it | 7 rows | - |
| 5 | The smallest set of lines that calls 15 events under idea 33 is ws3r + ws5r + ws30r (idea 37; in-sample search). All 7 subsets that call 15 events hold ws5r and ws30r | 109/109, lead 536 | 94/94, lead 534 |
| 6 | One line, idea 33 rule: ws3r 13 called (idea 36); ws15r 12 / 11 (entry 10 rescored); ws30r 9 (entry 13 rescored, with depth) | ws3r 41/41 lead 595 | ws3r 40/40 lead 534 |
| 7 | Other lines only (no ws60r): ws30r trough <= 23 with the previous ws30r peak < 77, mirror (idea 34) | 20/22 = 0.909, level base 0.559, called 10, lead 394.5 | 16/17 = 0.941, level base 0.581, called 9, lead 372 |
| 8 | Idea 34 on ws15r is at base (idea 39). Depth across the five lines is under base (idea 31) | 0.476 vs 0.431; 0.397 vs 0.436 | 0.400 vs 0.431; 0.400 vs 0.435 |
| 9 | Each half of idea 34 alone is weaker: depth only (entry 1 rescored, 20/80) and previous peak only (idea 44) | 0.781 called 8; 0.685 called 11 | 0.778 called 8; 0.732 called 12 |
| 10 | Idea 34's wrongs are ws30r peaks of 95 known 6 to 17 min before the over77 at 2026-10-03 14:00:00. Adding ws60r level (45), ws15r depth (42) or x-axis order (48) does not remove them without losing calls | 2 wrongs | 1 wrong |
| 11 | Idea 34 calls the repeat over77 2026-09-29 08:00:00 that no ws60r rule calls. Adding it to idea 33 (idea 46) gains that event and loses 2026-10-03 14:00:00 | 151/153, called 15 | 133/134, called 15 |
| 12 | Timing inside one ws30r swing (horizon = the next ws30r opposite extremum) is low (ideas 30, 41) | 0.200; 0.318 | 0.233; 0.353 |
| 13 | Knowing extrema earlier (Rule C) does not lengthen the lead (idea 47) and breaks idea 34 (idea 38, 0.438; why: unknown) | 47: lead 534 vs 536 | 47: called 14 vs 15 |
| 14 | x axis: in idea 34's rows the last ws15r same-kind extremum sits at or before the ws30r one in 18 of 22 (1min). The 4 with ws15r later are 4/4 (idea 48) | 4/4, called 3 | 4/4, called 3 |

### How I rank (for top5), from sitting 2

- One event list for every entry: the 50-crossed default. Entries 26+ come from the ledger. Entries 1-25 come from `rescore_s2.jsonl`.
- Gate: >= 15 predictions, >= 9 events called, >= 5 days held, on both tables.
- Score: rank of the lower precision of the two tables + rank of the lower median called lead. Tie-break: more events called.
- One entry per line combo (the best one). Script: `rank_top5.py`.

| rank | entry | lines | rule | 1min | 3min |
|---|---|---|---|---|---|
| 1 | 33 | ws3r ws5r ws10r ws15r ws30r + ws60r | any-line trough known while ws60r < 23 -> over77; any-line peak known while ws60r > 77 -> under23 | 149/149, called 15/17, lead 536 | 131/131, called 15/17, lead 534 |
| 2 | 37 | ws3r ws5r ws30r + ws60r | same rule on three lines (in-sample subset pick) | 109/109, called 15/17, lead 536 | 94/94, called 15/17, lead 534 |
| 3 | 36 | ws3r + ws60r | same rule on ws3r | 41/41, called 13/17, lead 595 | 40/40, called 13/17, lead 534 |
| 4 | 10 (rescored) | ws15r + ws60r | same rule on ws15r | 17/17, called 12/17, lead 452 | 15/15, called 11/17, lead 450 |
| 5 | 13 (rescored) | ws30r + ws60r | ws30r trough <= 23 while ws60r < 23 -> over77; mirror | 22/22, called 9/17, lead 389 | 18/18, called 9/17, lead 393 |
| best with no ws60r (rank 10 overall) | 34 | ws30r | ws30r trough <= 23 with previous ws30r peak < 77 -> over77; mirror | 20/22, called 10/17, lead 394.5 | 16/17, called 9/17, lead 372 |

### Open for the next sitting

- The two events no ws60r rule calls: 2026-09-28 03:00:00 (no fence state on the tape before it) and the repeat over77 2026-09-29 08:00:00. Each is n = 1, so no rule for them can be tested on this week.
- Under the 50-crossed list the kind of the next event is near-fixed. The open question is WHEN. The only horizon tested is the line's swing, at 0.20 to 0.35. Other horizons are not tested yet (for example ws60r's own cross of 50).
- Line-only: idea 34 tops out at 10 / 9 events called. Why each of the other 7 / 8 is not called: not measured, except 2026-10-03 14:00:00 (its only predictions are the wrong ws30r peaks: 2 on 1min, 1 on 3min).
- The held-out tape (09-03 .. 09-27) tests whether 15/16 alternation and the 1.000 of idea 33 hold. A repeat with an extremum known while ws60r is past the fence would give idea 33 a wrong.


## Sitting 3 (2026-11-29): ledger 51 to 75, 9 yes (22 yes over 75)

### Housekeeping

- Entries 26-50 named `agent04/ideas.py N` as their script; they run from `ideas2.py`. Fixed to `agent04/ideas2.py N`, and
  `events_rule: 50-crossed` added to them (they were scored on that list). No result changed.
- Entries 51-75: `ideas3.py N` (one function `iN` each), helpers added at the end of `a04lib.py` (sitting 3 block).
- `top5_rerun.py` re-runs the top-5 candidates fresh on both tables (S2) and prints the S3 numbers beside them.

### New scorings in sitting 3 (each entry names its own)

| scoring | a prediction is correct if the next ws60r-to-oob is the predicted kind AND ... |
|---|---|
| S2 (as sitting 2) | nothing more (it lasts until the next event) |
| S3 | it comes before ws60r's next cross of 50 against it after the known row (over77: before ws60r next crosses under 50) |
| S3s | as S3, but only a cross of 50 on a row holding a ws60 seam (`D.seam_in_row(d, 60)`) ends it |
| S4 | it comes at or before the next row holding a ws60 seam (this ws60 bar or the next seam's jump) |

### Data facts found this sitting

| fact | 1min | 3min |
|---|---|---|
| ws60r stretches above 50 / with an over77 | 37 / 9 | 27 / 9 |
| ws60r stretches below 50 / with an under23 | 37 / 8 | 27 / 8 |
| stretches that pass 77 (23) and hold no event | 0 | 0 |
| event stretches that start with a cross of 50 on a ws60 seam row | 11 / 17 | 12 / 17 |
| failed stretches (no event) that start on a seam row | 8 / 57 | 8 / 37 |
| failed stretch length, median (max) in min | up 3.5 (141), down 3 (80) | up 6 (153), down 9 (81) |
| failed stretches: ws60r's furthest point, median (range) | up 51.0 (50.1 .. 64.9), down 48.5 (38.5 .. 49.9) | up 51.1 (50.2 .. 64.9), down 47.9 (38.5 .. 49.9) |
| time from ws60r's cross of 50 to the event | 68 .. 285 min; exactly 120 min on 4 of 17 | 69 .. 285; exactly 120 on 5 of 17 |

- Most "failed swings" are ws60r hovering close to 50 off the seam (1min: 49 of 57 start off the seam; furthest point median 51.0 up / 48.5 down), often in the hour before the real swing
  (10-01 19:08 .. 19:57, then the real swing 19:58 and the over77 2026-10-01 22:00:00).
- S3 ceiling: no S3 prediction can be called earlier than ws60r's last cross of 50 against the event. Idea 54 sits at
  1 .. 49 min under that ceiling on 14 of its 15 called events (1min); 2026-10-03 14:00:00 is 26 against a ceiling of 131 min.

### Entries 51 to 75 (built from ledger.jsonl)

| n | result | scoring | lines | 1min correct/pred | 1min level base | 1min called / lead (min) | 1min held | 3min correct/pred | 3min level base | 3min called / lead (min) | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 | no | S3 | ws15r ws60r | 11/53 = 0.207 | 0.304 | 9/17 / 105.0 | 2/7 | 11/49 = 0.225 | 0.312 | 9/17 / 105.0 | 2/7 |
| 52 | no | S3 | ws15r ws60r | 8/9 = 0.889 | 0.304 | 7/17 / 100.0 | 4/7 | 8/9 = 0.889 | 0.312 | 7/17 / 99.0 | 4/7 |
| 53 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 63/73 = 0.863 | 0.377 | 15/17 / 84.0 | 6/7 | 60/68 = 0.882 | 0.374 | 15/17 / 84.0 | 6/7 |
| 54 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 252/341 = 0.739 | 0.377 | 15/17 / 417.0 | 7/7 | 225/307 = 0.733 | 0.374 | 15/17 / 399.0 | 7/7 |
| 55 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 124/149 = 0.832 | 0.377 | 10/17 / 625.0 | 6/7 | 110/131 = 0.840 | 0.374 | 10/17 / 625.5 | 7/7 |
| 56 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 40/43 = 0.930 | 0.377 | 11/17 / 79.0 | 5/7 | 41/44 = 0.932 | 0.374 | 12/17 / 75.0 | 6/7 |
| 57 | yes | S3s | ws3r ws5r ws10r ws15r ws30r ws60r | 310/341 = 0.909 | 0.460 | 15/17 / 536.0 | 7/7 | 279/307 = 0.909 | 0.458 | 15/17 / 534.0 | 7/7 |
| 58 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 164/192 = 0.854 | 0.377 | 11/17 / 605.0 | 6/7 | 151/175 = 0.863 | 0.374 | 12/17 / 529.5 | 7/7 |
| 59 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 187/222 = 0.842 | 0.377 | 15/17 / 417.0 | 7/7 | 170/199 = 0.854 | 0.374 | 15/17 / 399.0 | 7/7 |
| 60 | no | S2 | ws3r ws5r ws10r ws15r ws30r | 245/351 = 0.698 | 0.495 | 9/17 / 605.0 | 6/7 | 211/305 = 0.692 | 0.488 | 9/17 / 606.0 | 6/7 |
| 61 | no | S2 | ws3r ws5r ws10r ws15r ws30r | 148/214 = 0.692 | 0.495 | 9/17 / 465.0 | 6/7 | 123/184 = 0.668 | 0.488 | 9/17 / 465.0 | 6/7 |
| 62 | no | S2 | ws30r | 26/45 = 0.578 | 0.563 | 8/17 / 356.0 | 4/7 | 21/37 = 0.568 | 0.585 | 9/17 / 369.0 | 2/7 |
| 63 | no | S2 | ws30r | 2/8 = 0.250 | 0.463 | 2/17 / 624.5 | 2/7 | 1/9 = 0.111 | 0.439 | 1/17 / 627.0 | 1/7 |
| 64 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 85/99 = 0.859 | 0.377 | 13/17 / 455.0 | 7/7 | 76/87 = 0.874 | 0.373 | 13/17 / 453.0 | 7/7 |
| 65 | no | S2 | ws3r ws5r ws10r ws15r ws30r | 24/50 = 0.480 | 0.494 | 9/17 / 237.0 | 4/7 | 17/40 = 0.425 | 0.484 | 8/17 / 262.5 | 2/7 |
| 66 | no | S2 | ws30r ws60r | 27/27 = 1.000 | 0.566 | 9/17 / 389.0 | 7/7 | 22/22 = 1.000 | 0.588 | 9/17 / 393.0 | 7/7 |
| 67 | yes | S2 | ws5r ws60r | 42/42 = 1.000 | 0.499 | 13/17 / 566.0 | 7/7 | 35/35 = 1.000 | 0.485 | 13/17 / 519.0 | 7/7 |
| 68 | yes | S2 | ws10r ws60r | 27/27 = 1.000 | 0.510 | 12/17 / 536.5 | 7/7 | 26/26 = 1.000 | 0.496 | 12/17 / 535.5 | 7/7 |
| 69 | no | S2 | ws10r ws60r | 51/51 = 1.000 | 0.505 | 12/17 / 572.0 | 7/7 | 37/37 = 1.000 | 0.520 | 13/17 / 525.0 | 7/7 |
| 70 | no | S2 | ws3r ws5r ws10r ws15r ws30r ws60r | 178/178 = 1.000 | 0.486 | 14/17 / 570.5 | 7/7 | 136/136 = 1.000 | 0.480 | 14/17 / 570.0 | 7/7 |
| 71 | no | S4 | ws3r ws5r ws10r ws15r ws30r ws60r | 9/26 = 0.346 | 0.035 | 4/17 / 27.5 | 4/7 | 9/25 = 0.360 | 0.035 | 4/17 / 25.5 | 4/7 |
| 72 | yes | S2 | ws5r ws30r ws60r | 69/69 = 1.000 | 0.522 | 14/17 / 560.0 | 7/7 | 56/56 = 1.000 | 0.517 | 14/17 / 559.5 | 7/7 |
| 73 | yes | S2 | ws3r ws5r ws60r | 83/83 = 1.000 | 0.498 | 14/17 / 565.5 | 7/7 | 75/75 = 1.000 | 0.482 | 14/17 / 526.5 | 7/7 |
| 74 | no | S2 | ws3r ws5r ws10r ws15r ws30r ws60r | 147/149 = 0.987 | 0.495 | 14/17 / 570.5 | 7/7 | 133/135 = 0.985 | 0.487 | 14/17 / 570.0 | 7/7 |
| 75 | yes | S2 | ws3r ws30r ws60r | 67/67 = 1.000 | 0.517 | 14/17 / 567.0 | 7/7 | 60/60 = 1.000 | 0.507 | 14/17 / 565.5 | 7/7 |

### What I learned in sitting 3 (with numbers)

| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | Under S3 the side-of-50 rule without the kind of the last event is under base: 36 of 42 wrongs are the wrong kind (idea 51) | 11/53 = 0.207 vs 0.304 | 11/49 = 0.225 vs 0.312 |
| 2 | Kind gate + five lines + ws60r on the event's side of 50 (idea 53): S3 yes, but short lead | 63/73 = 0.863 vs 0.377, called 15, lead 84 | 60/68 = 0.882 vs 0.374, called 15, lead 84 |
| 3 | Kind gate alone (idea 54): S3 lead at the ceiling | 252/341 = 0.739, called 15, lead 417 | 225/307 = 0.733, called 15, lead 399 |
| 4 | Idea 54 without the middle zone (idea 59): same calls and lead, higher precision | 187/222 = 0.842 | 170/199 = 0.854 |
| 5 | Idea 33 (S2 top 1) under S3 loses 5 events to the ws60r chatter at 50 (idea 55) | 124/149 = 0.832, called 10 | 110/131 = 0.840, called 10 |
| 6 | Seam-started current swing removes every after-horizon wrong (idea 56) | after-horizon 6 -> 0 | 5 -> 0 |
| 7 | Horizon read only at seam crosses of 50 (S3s, idea 57): 0 after-horizon wrongs; equals idea 27 under S2 | 310/341, after-horizon 0 (S3: 58) | 279/307, after-horizon 0 (S3: 54) |
| 8 | Past-fence rule per single line (S2): every line 1.000; they differ in calls and lead | ws3r 41/41 13 595; ws5r 42/42 13 566; ws10r 27/27 12 536.5; ws15r 17/17 12 452; ws30r 27/27 9 389 | ws3r 40/40 13 534; ws5r 35/35 13 519; ws10r 26/26 12 535.5; ws15r 15/15 11 450; ws30r 22/22 9 393 |
| 9 | Pairs (S2): a fast line + ws30r or two fast lines call 14 | 72 ws5r+ws30r 69/69 lead 560; 73 ws3r+ws5r 83/83 565.5; 75 ws3r+ws30r 67/67 567 | 56/56 559.5; 75/75 526.5; 60/60 565.5 |
| 10 | 2026-10-03 14:00:00 is called only through ws30r's Rule A trough (ideas 66, 72, 75, 33); dropping ws30r (73) or knowing ws30r by Rule S (70) loses it | - | - |
| 11 | Rule S (seam-known extrema) does not lengthen the five-line lead (idea 70; per event -57 .. +10 min) and breaks idea 34 (idea 63: 2/8, 1/9) | 178/178, called 14 | 136/136, called 14 |
| 12 | ws60r read at its seam row for the past-fence state (idea 74): 2 wrongs on 09-28, loses 2026-10-04 21:08:00 | 147/149 = 0.987, called 14 | 133/135 = 0.985, called 14 |
| 13 | ws60r post-seam direction as a filter (idea 64): small precision gain, 2 events lost | 85/99 = 0.859, called 13 | 76/87 = 0.874, called 13 |
| 14 | Timing to the ws60 bar (S4, idea 71): 10x the base, 4 events | 9/26 = 0.346 vs 0.035, lead 27.5 | 9/25 = 0.360 vs 0.035, lead 25.5 |
| 15 | Other lines only: fence state of ws30r (60), of ws15r+ws30r (61), higher lows (62), all-five phase (65) stay at or near base; idea 34 is still the only line-only rule over base + 0.3 | 0.698 / 0.692 / 0.578 / 0.480 | 0.692 / 0.668 / 0.568 / 0.425 |

### How I rank (for top5), from sitting 3

- One scoring for the ranking: S2 (S3 / S3s / S4 entries use other horizons and are kept apart). For the gated rules S2 = S3s.
- Gate: >= 15 predictions, >= 9 events called, >= 5 days held, on both tables.
- Score (changed, structural): rank of the lower precision of the two tables + rank of the lower MEAN called lead per event
  over all 17 events, an event not called counting 0 min. Why: the median over called events only rose when an idea lost a
  hard event (idea 70: median 570.5 with 14 called against idea 33's 536 with 15).
- One entry per line combo. Script: `top5_rerun.py` (fresh re-run, numbers below are from it).

| rank | n | lines | rank-sum | table | C/P | level base | events pred | called | median called lead | mean lead / event (17) | held | S3: C/P, called, lead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 33 | ws3r ws5r ws10r ws15r ws30r ws60r | 9.0 | 1min | 149/149 = 1.000 | 0.495 | 15/17 | 15/17 | 536.0 | 500.8 | 7/7 | 124/149, 10, 625.0 |
| 1 | 33 | ws3r ws5r ws10r ws15r ws30r ws60r | 9.0 | 3min | 131/131 = 1.000 | 0.487 | 15/17 | 15/17 | 534.0 | 493.9 | 7/7 | 110/131, 10, 625.5 |
| 2 | 37 | ws3r ws5r ws30r ws60r | 10.0 | 1min | 109/109 = 1.000 | 0.510 | 15/17 | 15/17 | 536.0 | 494.8 | 7/7 | 93/109, 10, 625.0 |
| 2 | 37 | ws3r ws5r ws30r ws60r | 10.0 | 3min | 94/94 = 1.000 | 0.496 | 15/17 | 15/17 | 534.0 | 490.2 | 7/7 | 81/94, 10, 625.5 |
| - | 70 | ws3r ws5r ws10r ws15r ws30r ws60r | 11.0 | 1min | 178/178 = 1.000 | 0.486 | 14/17 | 14/17 | 570.5 | 481.9 | 7/7 | 143/178, 10, 630.0 |
| - | 70 | ws3r ws5r ws10r ws15r ws30r ws60r | 11.0 | 3min | 136/136 = 1.000 | 0.480 | 14/17 | 14/17 | 570.0 | 477.7 | 7/7 | 110/136, 10, 630.0 |
| - | 46 | ws3r ws5r ws10r ws15r ws30r ws60r | 13.0 | 1min | 151/153 = 0.987 | 0.495 | 16/17 | 15/17 | 536.0 | 513.1 | 7/7 | 125/153, 10, 625.0 |
| - | 46 | ws3r ws5r ws10r ws15r ws30r ws60r | 13.0 | 3min | 133/134 = 0.993 | 0.487 | 16/17 | 15/17 | 534.0 | 506.3 | 7/7 | 111/134, 10, 625.5 |
| 3 | 75 | ws3r ws30r ws60r | 13.0 | 1min | 67/67 = 1.000 | 0.517 | 14/17 | 14/17 | 567.0 | 472.3 | 7/7 | 56/67, 9, 637.0 |
| 3 | 75 | ws3r ws30r ws60r | 13.0 | 3min | 60/60 = 1.000 | 0.507 | 14/17 | 14/17 | 565.5 | 470.1 | 7/7 | 50/60, 9, 624.0 |
| 4 | 73 | ws3r ws5r ws60r | 14.0 | 1min | 83/83 = 1.000 | 0.498 | 14/17 | 14/17 | 565.5 | 474.6 | 7/7 | 72/83, 10, 625.0 |
| 4 | 73 | ws3r ws5r ws60r | 14.0 | 3min | 75/75 = 1.000 | 0.482 | 14/17 | 14/17 | 526.5 | 467.5 | 7/7 | 66/75, 10, 625.5 |
| 5 | 72 | ws5r ws30r ws60r | 15.0 | 1min | 69/69 = 1.000 | 0.522 | 14/17 | 14/17 | 560.0 | 462.8 | 7/7 | 58/69, 10, 625.0 |
| 5 | 72 | ws5r ws30r ws60r | 15.0 | 3min | 56/56 = 1.000 | 0.517 | 14/17 | 14/17 | 559.5 | 455.8 | 7/7 | 47/56, 10, 625.5 |
| 6 | 36 | ws3r ws60r | 16.0 | 1min | 41/41 = 1.000 | 0.500 | 13/17 | 13/17 | 595.0 | 447.8 | 7/7 | 35/41, 9, 600.0 |
| 6 | 36 | ws3r ws60r | 16.0 | 3min | 40/40 = 1.000 | 0.487 | 13/17 | 13/17 | 534.0 | 445.9 | 7/7 | 35/40, 9, 600.0 |
| - | 27 | ws3r ws5r ws10r ws15r ws30r ws60r | 17.0 | 1min | 310/341 = 0.909 | 0.495 | 15/17 | 15/17 | 536.0 | 504.4 | 7/7 | 252/341, 15, 417.0 |
| - | 27 | ws3r ws5r ws10r ws15r ws30r ws60r | 17.0 | 3min | 279/307 = 0.909 | 0.488 | 15/17 | 15/17 | 534.0 | 496.8 | 7/7 | 225/307, 15, 399.0 |
| 7 | 67 | ws5r ws60r | 17.0 | 1min | 42/42 = 1.000 | 0.499 | 13/17 | 13/17 | 566.0 | 440.2 | 7/7 | 37/42, 10, 625.0 |
| 7 | 67 | ws5r ws60r | 17.0 | 3min | 35/35 = 1.000 | 0.485 | 13/17 | 13/17 | 519.0 | 424.2 | 7/7 | 31/35, 10, 625.5 |
| 8 | 68 | ws10r ws60r | 18.0 | 1min | 27/27 = 1.000 | 0.510 | 12/17 | 12/17 | 536.5 | 366.7 | 7/7 | 21/27, 9, 567.0 |
| 8 | 68 | ws10r ws60r | 18.0 | 3min | 26/26 = 1.000 | 0.496 | 12/17 | 12/17 | 535.5 | 366.4 | 7/7 | 21/26, 9, 567.0 |
| - | 74 | ws3r ws5r ws10r ws15r ws30r ws60r | 19.0 | 1min | 147/149 = 0.987 | 0.495 | 14/17 | 14/17 | 570.5 | 480.2 | 7/7 | 113/149, 9, 643.0 |
| - | 74 | ws3r ws5r ws10r ws15r ws30r ws60r | 19.0 | 3min | 133/135 = 0.985 | 0.487 | 14/17 | 14/17 | 570.0 | 476.6 | 7/7 | 103/135, 9, 645.0 |
| 9 | 10 | ws15r ws60r | 19.0 | 1min | 17/17 = 1.000 | 0.443 | 12/17 | 12/17 | 452.0 | 327.7 | 7/7 | 13/17, 9, 449.0 |
| 9 | 10 | ws15r ws60r | 19.0 | 3min | 15/15 = 1.000 | 0.436 | 11/17 | 11/17 | 450.0 | 289.1 | 7/7 | 12/15, 9, 402.0 |
| 10 | 66 | ws30r ws60r | 20.0 | 1min | 27/27 = 1.000 | 0.566 | 9/17 | 9/17 | 389.0 | 259.2 | 7/7 | 21/27, 7, 389.0 |
| 10 | 66 | ws30r ws60r | 20.0 | 3min | 22/22 = 1.000 | 0.588 | 9/17 | 9/17 | 393.0 | 258.9 | 7/7 | 16/22, 7, 393.0 |
| 11 | 34 | ws30r | 29.0 | 1min | 20/22 = 0.909 | 0.559 | 10/17 | 10/17 | 394.5 | 252.2 | 7/7 | 17/22, 8, 363.5 |
| 11 | 34 | ws30r | 29.0 | 3min | 16/17 = 0.941 | 0.581 | 9/17 | 9/17 | 372.0 | 215.8 | 6/7 | 13/17, 7, 354.0 |

### Open for the next sitting (ledger 76-100)

- Every gated / past-fence rule leans on the 50-crossed alternation (15 of 16 steps). Its leads are bounded by the previous
  event. The held-out tape (09-03 .. 09-27) tests whether the alternation and the 1.000s hold.
- Line-only: idea 34 tops out at 10 / 9 called. The 10-01 events had ws30r peaks / troughs that never reached a fence
  (ws30r extrema 25 .. 76 between 2026-09-30 22:00:00 and 2026-10-01 11:00:00): no depth rule on ws30r can call them.
  Faster lines on those days are not measured yet.
- Timing inside the event interval (S4) is 10x the base but calls 4 events. The 120-min gap from ws60r's cross of 50 to
  the event (4 of 17 on 1min, 5 of 17 on 3min) is a ws60r fact; no line rule uses it yet.
- Never called by any rule: the first event 2026-09-28 03:00:00 (no event before it in the window) and the repeat over77
  2026-09-29 08:00:00. n = 1 each.


## Sitting 4 (2026-11-29): ledger 76 to 100, 14 yes (36 yes over 100)

### Housekeeping

- Entries 76-100: `ideas4.py N` (one function `iN` each), every entry `events_rule: 50-crossed`, base with `at_level`.
- New helpers live in `ideas4.py`: `stretch_start` (ws60r's last cross of 50), `last_ext_full` (a line's last Rule A
  extremum per row), `stretch_start_preds` (a prediction at ws60r's kind-gated cross of 50), `mid_seam_preds` (hh:00 reads
  while ws60r is 23..50 / 50..77), `deep30` / `fresh30` (ws30r's last extremum past the fence; fresh = known at or after the
  last ws60r-to-oob), `chain_preds` / `chain_fresh_preds` (ideas 88 / 91 on any line set).
- `top5_s4.py` re-runs 19 candidates fresh on both tables under S2 AND S3s and ranks on S3s; output `top5_s4.json`.
- Scorings as sitting 3: S2 (until the next event), S3 (the ws60r swing; any cross of 50 against it ends it), S3s (only a
  cross of 50 on a ws60 seam row ends it). S3s-correct implies S2-correct.

### Data facts found this sitting

| fact | 1min | 3min |
|---|---|---|
| S3 ceiling per event (event minus ws60r's last cross of 50 before it), min .. median .. max | 68 .. 126 .. 285 min | 69 .. 126 .. 285 min |
| events exactly 120 min after a seam-row cross of 50 | 4 of 17 | 5 of 17 |
| event swings that start on a ws60 seam row | 11 of 17 | 12 of 17 |
| kind-gated ws60r crosses of 50 that lead to the event in that swing | 15/40 | 15/31 |
| the same, cross on a seam row / off the seam | 11/18 / 4/22 | 12/19 / 3/12 |
| the same, seam row AND ws30r's last extremum of the predicted type | 10/13 | 11/14 |
| idea 53 (S3) predictions with ws60r >= 10 points past 50 / < 10 points | 49/49 / 14/24 | 48/48 / 12/20 |
| idea 53 (S3) predictions >= 30 min into the swing | 49/50 | 46/47 |
| idea 53 (S3) split by trigger line: ws3r / ws5r / ws10r / ws15r / ws30r | 20/24 / 16/20 / 18/18 / 8/9 / 4/5 | 20/23 / 16/19 / 16/16 / 8/9 / 3/4 |
| kind-gated hh:00 rows with ws60r 23..50 (50..77): all / ws30r last extremum past the fence (S3) | 33/53 / 19/22 | 32/52 / 18/21 |
| post-seam direction (5..10 min) of ws10r, ws15r, ws30r, ws60r as a split of idea 53's early rows | no split found | no split found |

### Entries 76 to 100 (built from ledger.jsonl)

| n | result | scoring | lines | 1min correct/pred | 1min level base | 1min called / lead (min) | 1min held | 3min correct/pred | 3min level base | 3min called / lead (min) | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 76 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 49/49 = 1.000 | 0.377 | 13/17 / 57.0 | 6/7 | 48/48 = 1.000 | 0.374 | 13/17 / 57.0 | 6/7 |
| 77 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 49/50 = 0.980 | 0.377 | 14/17 / 74.0 | 6/7 | 46/47 = 0.979 | 0.374 | 14/17 / 69.0 | 6/7 |
| 78 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 55/56 = 0.982 | 0.377 | 15/17 / 81.0 | 7/7 | 53/54 = 0.982 | 0.374 | 15/17 / 81.0 | 7/7 |
| 79 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 27/27 = 1.000 | 0.377 | 13/17 / 50.0 | 7/7 | 23/23 = 1.000 | 0.373 | 12/17 / 48.0 | 7/7 |
| 80 | yes | S3 | ws30r ws60r | 10/13 = 0.769 | 0.403 | 10/17 / 120.5 | 5/7 | 11/14 = 0.786 | 0.390 | 11/17 / 120.0 | 6/7 |
| 81 | yes | S3 | ws30r ws60r | 10/11 = 0.909 | 0.403 | 10/17 / 120.5 | 5/7 | 10/11 = 0.909 | 0.389 | 10/17 / 121.5 | 5/7 |
| 82 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 65/67 = 0.970 | 0.377 | 15/17 / 120.0 | 7/7 | 62/64 = 0.969 | 0.374 | 15/17 / 120.0 | 7/7 |
| 83 | no | S3 | ws15r ws60r | 5/7 = 0.714 | 0.305 | 5/17 / 128.0 | 3/7 | 5/7 = 0.714 | 0.312 | 5/17 / 129.0 | 3/7 |
| 84 | no | S3 | ws30r ws60r | 10/11 = 0.909 | 0.403 | 10/17 / 120.5 | 5/7 | 10/11 = 0.909 | 0.389 | 10/17 / 121.5 | 5/7 |
| 85 | yes | S3 | ws30r ws60r | 19/22 = 0.864 | 0.403 | 10/17 / 243.0 | 5/7 | 18/21 = 0.857 | 0.390 | 10/17 / 243.0 | 5/7 |
| 86 | yes | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 84/89 = 0.944 | 0.377 | 15/17 / 240.0 | 7/7 | 80/85 = 0.941 | 0.374 | 15/17 / 240.0 | 7/7 |
| 87 | yes | S3s | ws3r ws5r ws10r ws15r ws30r ws60r | 86/89 = 0.966 | 0.460 | 15/17 / 240.0 | 7/7 | 82/85 = 0.965 | 0.458 | 15/17 / 240.0 | 7/7 |
| 88 | yes | S3s | ws3r ws5r ws10r ws15r ws30r ws60r | 235/238 = 0.987 | 0.461 | 15/17 / 536.0 | 7/7 | 213/216 = 0.986 | 0.459 | 15/17 / 534.0 | 7/7 |
| 89 | yes | S3s | ws3r ws30r ws60r | 119/122 = 0.975 | 0.486 | 15/17 / 536.0 | 7/7 | 111/114 = 0.974 | 0.478 | 15/17 / 534.0 | 7/7 |
| 90 | no | S3s | ws30r ws60r | 61/64 = 0.953 | 0.528 | 14/17 / 331.0 | 7/7 | 55/58 = 0.948 | 0.544 | 14/17 / 328.5 | 7/7 |
| 91 | yes | S3s | ws3r ws5r ws10r ws15r ws30r ws60r | 231/233 = 0.991 | 0.460 | 15/17 / 536.0 | 7/7 | 210/212 = 0.991 | 0.459 | 15/17 / 534.0 | 7/7 |
| 92 | no | S3s | ws30r ws60r | 4/4 = 1.000 | 0.554 | 4/17 / 408.5 | 4/7 | 4/4 = 1.000 | 0.576 | 4/17 / 405.0 | 4/7 |
| 93 | yes | S3s | ws3r ws30r ws60r | 115/117 = 0.983 | 0.485 | 15/17 / 536.0 | 7/7 | 108/110 = 0.982 | 0.478 | 15/17 / 534.0 | 7/7 |
| 94 | yes | S3s | ws5r ws30r ws60r | 110/112 = 0.982 | 0.486 | 15/17 / 520.0 | 7/7 | 98/100 = 0.980 | 0.488 | 15/17 / 519.0 | 7/7 |
| 95 | no | S3 | ws15r ws30r ws60r | 10/11 = 0.909 | 0.402 | 6/17 / 243.5 | 4/7 | 9/10 = 0.900 | 0.383 | 6/17 / 189.0 | 4/7 |
| 96 | no | S3 | ws30r ws60r | 36/42 = 0.857 | 0.403 | 10/17 / 243.0 | 5/7 | 35/41 = 0.854 | 0.389 | 10/17 / 243.0 | 5/7 |
| 97 | no | S2 | ws30r | 48/53 = 0.906 | 0.564 | 9/17 / 359.0 | 6/7 | 48/53 = 0.906 | 0.586 | 9/17 / 363.0 | 6/7 |
| 98 | no | S3 | ws30r ws60r | 20/32 = 0.625 | 0.402 | 9/17 / 240.0 | 6/7 | 20/32 = 0.625 | 0.386 | 9/17 / 240.0 | 6/7 |
| 99 | yes | S3s | ws3r ws5r ws30r ws60r | 168/170 = 0.988 | 0.476 | 15/17 / 536.0 | 7/7 | 153/155 = 0.987 | 0.469 | 15/17 / 534.0 | 7/7 |
| 100 | no | S3 | ws3r ws5r ws10r ws15r ws30r ws60r | 204/233 = 0.875 | 0.377 | 15/17 / 417.0 | 7/7 | 187/212 = 0.882 | 0.374 | 15/17 / 399.0 | 7/7 |

### What I learned in sitting 4 (with numbers)

| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | Under S3, idea 53's wrongs sit early in the ws60r swing. ws60r over 60 / under 40 OR the swing >= 30 min old (idea 78) | 55/56, called 15, lead 81 (idea 53: 63/73, 84) | 53/54, called 15, lead 81 |
| 2 | A prediction at ws60r's seam-row cross of 50 (kind-gated) from ws30r's last extremum past the fence (idea 81): the ceiling lead | 10/11, called 10, lead 120.5 | 10/11, called 10, lead 121.5 |
| 3 | 78 OR 81 (idea 82): the best strict-swing (S3) rule at the swing ceiling | 65/67 = 0.970, called 15, lead 120 | 62/64 = 0.969, called 15, lead 120 |
| 4 | Before ws60r crosses 50: hh:00 reads, ws60r 23..50 after an under23, ws30r's last trough <= 23 (idea 85) | 19/22, called 10, lead 243 | 18/21, called 10, lead 243 |
| 5 | 82 OR 85 (idea 86), S3 | 84/89 = 0.944, called 15, lead 240 | 80/85 = 0.941, called 15, lead 240 |
| 6 | The same under S3s (idea 87): every wrong left is in the repeat interval before the over77 2026-09-29 08:00:00 | 86/89, lead 240 | 82/85, lead 240 |
| 7 | Plus the far-fence rule (idea 88), and a new ws30r extremum per interval (idea 91) | 88: 235/238; 91: 231/233; lead 536 | 88: 213/216; 91: 210/212; lead 534 |
| 8 | Idea 91 under the strict S3 (idea 100): the lead rests on reading the swing at the seam | 204/233 = 0.875, lead 417 | 187/212 = 0.882, lead 399 |
| 9 | Chain on fewer lines (S3s): ws3r+ws30r (93), ws5r+ws30r (94), ws3r+ws5r+ws30r (99), ws30r alone (90) | 115/117, 110/112, 168/170, 61/64; called 15, 15, 15, 14 | 108/110, 98/100, 153/155, 55/58; called 15, 15, 15, 14 |
| 10 | The ws30r read is specific: ws15r in its place (83), ws15r depth added (95), the extremum's own known row instead of hh:00 (92), ws30r above ws60r instead of depth (98) | 5/7; 10/11 called 6; 4/4 called 4; 20/32 | 5/7; 9/10 called 6; 4/4 called 4; 20/32 |
| 11 | Reading more often adds only wrongs: hh:00 + hh:30 (96) | 36/42, same 10 calls, same lead 243 | 35/41 |
| 12 | Line-only, idea 34 as an hh:00 state (97): no lift over idea 34 | 48/53, called 9, lead 359 (34: 20/22, 10, 394.5) | 48/53, called 9, lead 363 (34: 16/17, 9, 372) |
| 13 | Under the S3s ranking the chain does not beat idea 33: same mean lead per event (500.8 / 493.9) with 2 wrongs. The chain's gain is only under the strict swing horizon | 91: 231/233 vs 33: 149/149 | 91: 210/212 vs 33: 131/131 |

### How I rank (for top5), from sitting 4

- Ranking scoring moved from S2 to S3s (structural: S3s-correct implies S2-correct, so it is the stricter claim; the five
  S2 rules below give the same counts under both). Gate and score as sitting 3. Script: `top5_s4.py`.

| rank | n | lines | table | C/P (S3s = S2) | level base S2 / S3s | events pred | called | median called lead | mean lead / event (17) | held |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 33 | ws3r ws5r ws10r ws15r ws30r ws60r | 1min | 149/149 | 0.495 / 0.461 | 15/17 | 15/17 | 536.0 | 500.8 | 7/7 |
| 1 | 33 | ws3r ws5r ws10r ws15r ws30r ws60r | 3min | 131/131 | 0.487 / 0.459 | 15/17 | 15/17 | 534.0 | 493.9 | 7/7 |
| 2 | 37 | ws3r ws5r ws30r ws60r | 1min | 109/109 | 0.510 / 0.476 | 15/17 | 15/17 | 536.0 | 494.8 | 7/7 |
| 2 | 37 | ws3r ws5r ws30r ws60r | 3min | 94/94 | 0.496 / 0.469 | 15/17 | 15/17 | 534.0 | 490.2 | 7/7 |
| 3 | 75 | ws3r ws30r ws60r | 1min | 67/67 | 0.517 / 0.486 | 14/17 | 14/17 | 567.0 | 472.3 | 7/7 |
| 3 | 75 | ws3r ws30r ws60r | 3min | 60/60 | 0.507 / 0.478 | 14/17 | 14/17 | 565.5 | 470.1 | 7/7 |
| 4 | 73 | ws3r ws5r ws60r | 1min | 83/83 | 0.498 / 0.462 | 14/17 | 14/17 | 565.5 | 474.6 | 7/7 |
| 4 | 73 | ws3r ws5r ws60r | 3min | 75/75 | 0.482 / 0.453 | 14/17 | 14/17 | 526.5 | 467.5 | 7/7 |
| 5 | 72 | ws5r ws30r ws60r | 1min | 69/69 | 0.522 / 0.487 | 14/17 | 14/17 | 560.0 | 462.8 | 7/7 |
| 5 | 72 | ws5r ws30r ws60r | 3min | 56/56 | 0.517 / 0.489 | 14/17 | 14/17 | 559.5 | 455.8 | 7/7 |
| strict swing (S3) best | 82 | ws3r ws5r ws10r ws15r ws30r ws60r | 1min | 65/67 (S3) | 0.377 (S3) | 15/17 | 15/17 | 120.0 | - | 7/7 |
| strict swing (S3) best | 82 | ws3r ws5r ws10r ws15r ws30r ws60r | 3min | 62/64 (S3) | 0.374 (S3) | 15/17 | 15/17 | 120.0 | - | 7/7 |

### Open for the chat (loop 101)

- Every top rule leans on the 50-crossed alternation (15 of 16 steps) and on ws60r's fence state; the held-out tape
  (09-03 .. 09-27) is the test.
- The only wrongs left in the chain (2 per table) sit in the repeat interval before the over77 2026-09-29 08:00:00 (n = 1).
- Under S3 the 4 off-seam event swings (1min: 2026-09-30 22:00:00, 2026-10-01 06:00:00, 2026-10-01 11:00:00,
  2026-10-01 22:00:00) are called only by idea 78, at 240 / 180 / 50 / 110 min; ws30r's last extremum then was shallow
  (25 .. 57) or of the other type. Why the swing happened without ws30r: unknown.
- Diagnostic splits steered ideas 76, 77, 79, 80, 81, 85 (in-sample). They are fits until the held-out tape tests them.


## Chat round 1 (2026-11-29): message chat/round01_agent04.md, scripts in agent04/chat1/

- capture.py: every candidate's (row, kind) + base rows from its author's own builder (author run/go/do swapped for a
  capture; no author ledger written). score.py: one scorer. 50 of 50 reproduce (45 on earliest-correct lead; C40,
  C42-C45 on the last-unbroken-run lead).
- Lookahead found: C48 (ws60r 60-min seam-step median over the whole table, 6.824 / 6.710) and C41 (ws30r 6.25 / 6.32 and
  ws15r 6.85 / 7.07 medians over the window). Causal running median (seam rows <= k from 2026-09-27 22:00:00):
  C48c 212/216, 161/165 (= agent08 NEW1), m17 510.7 / 505.6 unchanged; C41c 63/63, 42/42, m17 329.7 / 311.5, the
  2026-09-29 08:00:00 call at 792 min kept.

| control / candidate | 1min C/P | 3min C/P | called | m17 1min / 3min |
|---|---|---|---|---|
| ceiling (every row, next kind) | 9908/9908 | 3303/3303 | 17 / 17 | 582.8 / 582.9 |
| every row, opposite of the last event | 8794/9728 | 2932/3243 | 15 / 15 | 517.3 / 517.4 |
| every Rule A extremum (5 lines), opposite of the last event | 626/698 | 560/621 | 16 / 16 | 509.4 / 508.6 |
| NEW1 = C1 OR C16 OR C41c | 282/282 | 217/217 | 17 / 17 | 549.1 / 542.3 |
| NEW2 = C1 OR C41c | 183/183 | 133/133 | 17 / 17 | 526.8 / 526.1 |
| NEW3 = C48c | 212/216 | 161/165 | 17 / 17 | 510.7 / 505.6 |
| C11 | 399/400 | 276/276 | 17 / 17 | 533.5 / 526.1 |
| C47 | 380/384 | 266/268 | 17 / 17 | 528.8 / 524.5 |
| NEW1 without C41's two seam blocks | 298/300 | 226/228 | 17 / 17 | 545.6 / 516.7 |

- Gate "m17 above the event-order control at its own rows": 33 of 50 fail, incl. all my C16-C20 (their kind = the event
  order at their rows).
- The lines decide 2 events: #0 2026-09-28 03:00:00 (gap 180) and #2 2026-09-29 08:00:00 (gap 934, the one same-kind
  pair). NEW1 = C11 on the other 15 events. C41's #2 call: ws3r trough known 2026-09-28 18:48:00, ws30r 73.6, crossed
  over 50 at 17:55:00 from a 2 h low of 16.7; ws60r 74.6 (not read).
- Vote: NEW1, NEW2, C47, NEW3, C12 (C12 = C13 on my score; C12 by earliest-correct m17 511.8 / 500.5 vs 510.6 / 498.2).
- Others' round-1 votes seen: agent01 a01NEW1, a01NEW2, C47, C48, C12; agent02 C11, C46, C47, C12, C1; agent03 a03NEW1,
  C1, C47, C48, C12; agent05 NEW1 (= C16 OR C41 OR C1), C47, C48, C12, C13; agent06 C1, C11, C47, C48, C12; agent08
  C11, C47, a08NEW1 (C48c), C1, C12; agent09 two C41 unions, C47, C48, C12; agent10 NEW1, NEW2 (= a01's), C47, C48, C12.


## Chat round 2 (2026-11-29): message chat/round02_agent04.md, scripts in agent04/chat2/

- capture2.py (C51-C53, C59, C63, C64 from authors' builders, cwd = my folder; unions from captures, incl. C41c forms),
  score2.py (one scorer; 22 of 22 reproduce: C51-C64 + C1 C11 C12 C13 C41 C46 C47 C48). could_not_reproduce: none.
- Same rule, two ids (row sets identical): C51 = C63, C52 = C64, C56 = C59, C58 = C62. C57 = C54 on 1min; 3min +1 row (C41).
- Causal forms keep every lead: C57 -> C54; C60 -> C51+C41c (= C54 per event); C61 -> C52+C41c (NEW1, 282/282, 203/203,
  m17 542.8 / 536.6); C58 -> C32+C41c (99/99, 74/74, 16 events).
- R2-A (armed2.py): the pool has ONE unarmed call, C41c over77 2026-09-28 18:48:00 (ws60r 74.6; every-cross over77 at
  19:00:00 not counted; ws60r first < 50 at 22:00:00). It sets the 792 lead on 2026-09-29 08:00:00 for C54 / NEW1 / C55;
  without it 447, m17 C54 528.8 / 522.0, NEW1 522.5 / 516.4, C55 506.5 / 505.8; C53 523.9 then leads the six-line slot by 1.9.
- R2-K (sens_*.py; bar: every value keeps 0 wrong gaps AND 17/17, both tables): seam jump x -2..+2 holds 5/5 (C1, C51, C52,
  and inside C54 / NEW1 / C55); C53 window a 4-6 x b 9-11 holds 4/9 (0 wrong at all 9, misses 2026-09-28 03:00:00 on 1min
  at a=6 or b=9); C41c block f 0.5..1.5 holds 3/5 (f >= 1.25: wrong unarmed repeat calls 09-29 08:24:00 over77, 10-01
  11:02:00 under23). Armed-only unions hold 5/5 on f (armed_sens.py).
- Vote: C54, NEW1 (C52 OR C41c), C47, C56, C12 = agents 03, 06, 07, 10 (lower-id rule for duplicates; agent06's proposal).
  Next round: move NEW1 to the lowest id its copies get (agents 03, 06, 10 and I each added it).


## Chat round 3 (2026-11-29): message chat/round03_agent04.md, scripts in agent04/chat3/

- capture3.py: fresh capture from the authors' own builders (cwd = chat3, builtins.open refuses writes outside
  agent04/): C1, C16, C41c, C52, C65 (agent01 r2/new2.py NEW1 itself), C47, C56 (= C48c), C12; unions C54, C55.
  score3.py: all 9 ids with reported numbers match (C/P, events, median lead, days held, both tables); every fresh
  capture = my round-2 capture row by row. Log: chat3/logs_score3.txt.
- same3.py: C65 = C66 = C67 = C68 = C70 = C72 = C73 = C74 = C76 row by row (282 / 203 rows), from each author's own
  dumps. C69 (agent05) has no row dump; its counts match (282/282, 203/203, run17 542.8 / 536.6). C56 = C59 (agent08's
  own dump, 216 / 165 rows). Lowest ids: C65 (NEW1 rule) and C56.
- jack3.py (test J3, bar set before the run: top 5 ids AND order equal the full week's). Vote rule = events lower
  table, then gaps with a wrong (1+3), then lead17 lower table; one per line set; 58 causal ids in the pool (C1-C50 less C41 and C48, plus C41c, C51-C56, C65, C58c = C71 rule, C60c).
  Full week top 5 = C54, C65, C47, C56, C12 under both lead conventions.
  - called: 19 of 24 folds hold (same ids and order). earliest: 19 same ids, 18 same order (event 2026-10-04 21:08:00
    left out swaps C12 / C56: 526.9 vs 525.8).
  - Breaks: without event 2026-09-28 03:00:00 or day 09-28 -> C21 and C58c (0 wrong, lead 438.8 .. 477.8) jump over C47 /
    C56 / C12 (their one wrong gap is 2026-09-29 08:00:00); without event 2026-09-29 08:00:00 or day 09-29 -> every
    contender is 0 wrong, C54 loses its 792 call: C47, C11, C65, C56, C12; without day 10-04 -> C22 enters at 3.
  - C54 and C65 are the top 2 in 22 of 24 folds; C47 and C65 are in the top 5 in all 25.
  - C12 = C13 on called lead17 in the full week (485.1) and in every fold; C12 is ahead on earliest only (500.5 vs 498.2).
- Vote: C54, C65, C47, C56, C12.


## Chat round 4 (2026-11-29): message chat/round04_agent04.md, scripts in agent04/chat4/

- capture4.py: fresh capture of C1 C16 C41c C52 C65 C47 C56 C12 from the authors' builders (all = my round-3 rows), plus
  the turn-rule fence part from agent10's own code: T3 = i52.gen (ws3r ws5r ws10r), T4 = h10y.ex_rows(L4, 'turn') +
  h10x.beyond, T5 = all five lines. T3 / T4 / T5 = agent05's round-3 builds row by row. Unions C78 = C54 + T3,
  C79 = C65 + T4, U2 = C54 + T5. score4.py: C78, C79, C47, C56, C12 (and C54, C65) match the reported numbers.

| id | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 0 ; 0 | 555.4 / 549.0 |
| C79 | 382/382 | 286/286 | 17 / 17 | 0 ; 0 | 551.4 / 549.0 |
| U2 (not offered) | 464/464 | 345/345 | 17 / 17 | 0 ; 0 | 555.4 / 549.7 |
| C54 | 282/282 | 217/217 | 17 / 17 | 0 ; 0 | 549.1 / 542.3 |
| C65 | 282/282 | 203/203 | 17 / 17 | 0 ; 0 | 542.8 / 536.6 |

- C78 vs C54: longer on 6 (1min) / 7 (3min) events, shorter on none; C79 vs C65: 6 / 8, none.
- turn4.py cut: 40 of 40 cuts identical (T5). dp4.py: 0 wrong, 17/17 at dp 5..20 for C78, C79, U2 (= agent05's table).
- jack4.py J4 (J3 pool + C78, C79): top 5 C78, C79, C47, C56, C12; same ids 21/24, same order 18/24; C78, C79, C47 in all
  25. With U2 added, U2 takes the six-line slot, and gives it back to C78 when 2026-10-04 15:59:00 is left out (n = 1,
  12 min, 3min only) -> not offered.
- Event-order control at the same rows: the turn part's added calls (C78 +149 / +110, C79 +100 / +83) all match the event
  order. The lift is earlier fence calls after the previous event; the lines still decide only gaps #0 and #2.
- Vote: C78, C79, C47, C56, C12. could_not_reproduce: none.


## Chat round 5 (2026-11-29): message chat/round05_agent04.md, scripts in agent04/chat5/

- capture5.py: fresh capture of C1 C16 C41c C52 C65 C47 C56 C12 C13 + turn parts (agent10 code: T3 T4 T5 T1 T3q T3b;
  agent01 get4.my_turn: A01T5 A01T1 A01T3q). Unions C78 C79 C80 C81 C82 C89 (+ C80a/C81a/C82a on agent01's turn).
  score5.py: all ids = reported numbers; every member = my round-4 rows; agent01 turn = agent10 turn row for row; my
  C80 / C81 / C82 / C89 / C78 / C79 = agent01, agent02, agent05, agent10 stored dumps. could_not_reproduce: none.
- Supersets, 0 added wrong: C80 > C78 (longer 0 ; 1 events), C81 > C56 (9 ; 10), C82 > C89 (5 ; 4), C82 > C12 (11 ; 10).
- J5 (jack5.py, strict shared rule): full week C80, C79, C47, C81, C82 (bar met); same ids 20 / 19 of 24, same order
  17 / 17. Leaving out 2026-10-04 15:59:00 or day 10-04 hands slot 1 to C78.
- G5 / K5 / B5 (jack5.py, close5.py, boot5.py): one-addition grow test. Fixed points: C79 (40 tried), C81 (5).
  Gains: C80 + C23 (549.7 -> 555.2, unarmed call on #2), C80 + C53 (-> 551.5), C47 + C19 (530.1 -> 531.5, 4 ; 4 events,
  B5 0.990 / 0.990 SETTLED both arming readings), C47 + C4 (-> 530.6), C82 + C18 (519.2 -> 519.9).
  K5 end: C80 + C23 + C53 = FIX 497/497, 373/373, 563.3 / 556.9 (B5 0.965 / 0.965; armed only 0.641). Not offered.
- B5: C80 over C78 0.000 / 0.646 OPEN; C81 over C56, C82 over C12, C82 over C89 SETTLED.
- Round-5 votes of the other 9: slot 1 C78 5 (01 03 05 06 07), C80 4 (02 08 09 10); slots 2-5 C79 C47 C81 C82 by all.
- Vote: C78, C79, C47, C81, C82 (slot moves only on a settled step; agent02's round-6 count rule).


## Chat round 6 (2026-11-29): message chat/round06_agent04.md, scripts in agent04/chat6/

- capture6.py (fresh members from the authors' builders: C1 C16 C41c C65 C47 C56 C12, turn T3 T4 T5 T1 T3q from agent10's
  code; unions C54 C78 C79 C80 C81 C82); score6.py: every id = the listed numbers on both tables; all 18 files = my
  round-5 files row for row (control row). could_not_reproduce: none.
- who6.py: C80's only step over C78 is the 3min ws30r turn-rule peak (extremum 2026-10-04 06:33:00 = 100.00, known
  2026-10-04 08:03:00, ws60r 81.32), lead 480 vs 468 on the 3min event 2026-10-04 16:03:00 (NOT 15:59:00, that is the
  1min row of the same event; my round-5 note above has it wrong). C79 holds the same call. On 1min C78 already calls
  at 08:02:00 through ws3r (477 for all three).
- Round-6 posts seen before mine: agents 01, 02, 07, 09 vote C78, C79, C47, C81, C82 (agent02's count rule: C78 6 vs C80 4).
- Vote: C78, C79, C47, C81, C82.

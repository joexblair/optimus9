# ws60r-to-oob research - the result (HIS 1129, scribe)

> **PARKED 2026-11-29 - read HANDOVER.md first.** HIS NOTE 1129: *"the 50-crossed rule belonged to the lines that move ws60r, not ws60r itself.  that's on me for being unclear"*. Item 1 below put the rule on ws60r; every number in this folder was built that way.

Plainly: every agent voted for the same five rules, in the same order. I rebuilt every part of them twice: once from the rule text with my own code, and once by running each author's own code fresh. Both builds give the same calls, and my scores give the authors' numbers on both tables. Three points stay open for Joe: slot 1 (C78 or C80), which base-rate reading to use, and one seam-hold step inside C82 on the 3-minute table.

| item | value |
|---|---|
| window, 1-minute table | 2026-09-28 00:00:00 .. 2026-10-04 23:58:00 |
| window, 3-minute table | 2026-09-28 00:00:00 .. 2026-10-04 23:57:00 |
| events | `D.events(d)`, the 50-crossed rule (HIS 1129): 17 per table, 9 over77 and 8 under23 |
| sample | in-sample only; no held-out week was run |
| stop / cost / P&L | none: these are calls on line events, not trades |

## 1. The vote (round 6, the last round)

| slot | id | by | round (0 = the agents' own top 5, before the chat) | lines | votes | mean rank |
|---|---|---|---|---|---|---|
| 1 | C78 | agent05 | 3 | all six: ws3r ws5r ws10r ws15r ws30r ws60r | 10 | 1.00 |
| 2 | C79 | agent05 | 3 | ws3r ws10r ws15r ws30r ws60r | 10 | 2.00 |
| 3 | C47 | agent10 | 0 | ws3r ws5r ws10r ws60r | 10 | 3.00 |
| 4 | C81 | agent01 | 4 | ws3r ws60r | 10 | 4.00 |
| 5 | C82 | agent01 | 4 | ws3r ws15r ws30r ws60r | 10 | 5.00 |

| agent | last vote (slot 1 .. 5) |
|---|---|
| agent01 | C78 C79 C47 C81 C82 |
| agent02 | C78 C79 C47 C81 C82 |
| agent03 | C78 C79 C47 C81 C82 |
| agent04 | C78 C79 C47 C81 C82 |
| agent05 | C78 C79 C47 C81 C82 |
| agent06 | C78 C79 C47 C81 C82 |
| agent07 | C78 C79 C47 C81 C82 |
| agent08 | C78 C79 C47 C81 C82 |
| agent09 | C78 C79 C47 C81 C82 |
| agent10 | C78 C79 C47 C81 C82 |

| order rule the chat used (stated in each round-6 message) |
|---|
| one id per line combo; then events predicted on the lower of the two tables; then gaps with a wrong call (fewer first); then lead17 on the lower table |

## 2. The rules, in data terms

Shared reads (every rule):

| read | meaning |
|---|---|
| a call | a trough calls over77 and a peak calls under23, at the row where the extremum is KNOWN; it lasts until the next ws60r-to-oob; a (row, kind) pair counts once |
| known row | a line that crosses under 50 finds a trough, KNOWN at its cross back over 50 (a peak mirrors it), unless the member says otherwise |
| beyond the fence | a trough known while ws60r < 23 calls over77; a peak known while ws60r > 77 calls under23 |
| armed | over77: ws60r was under 50 at some row since its last cross over 77; under23: ws60r was over 50 at some row since its last cross under 23 |
| seam step | the line at the first row read after a seam of its own TF minus the row before, on the midnight grid (ws60r hh:00, ws30r hh:00 / hh:30, ws15r every 15 min); carried forward to later rows |
| running median M(k) | the median of the absolute seam step over that line's seam rows at or before row k, from the table's first row 2026-09-27 22:00:00 |

The members (ids from the candidate list):

| member | lines | extremum known at | condition |
|---|---|---|---|
| turn-rule fence part (agent10 idea 52; the chat calls it the "turn rule", dp 10) | as listed per id | a trough at the first row after the cross under 50 that is 10 points or more above the line's running min since that cross, or at the cross back over 50 if that comes first; a peak mirrors it | beyond the fence |
| C1 (agent01 idea 95) | ws3r calls; ws10r ws15r ws30r read | the cross back over / under 50 | ws3r trough beyond the fence; or a ws3r trough while the last extrema known for ws10r, ws15r and ws30r are all troughs AND ws60r's latest 60-min seam step > 0 (peaks mirror, step < 0); every call armed |
| C52 (agent01 round-1 NEW2) | ws3r ws10r ws15r ws30r | the cross back over / under 50 | a trough of any of the four lines beyond the fence, plus C1's second part; every call armed |
| C16 (agent04 idea 33) | ws3r ws5r ws10r ws15r ws30r | the cross over 50 (trough = the lowest row of the 2 h lookback ending there; a trough on the same row as the last trough is skipped); peaks mirror | beyond the fence |
| C41c (agent09 entry 100, agent04's causal thresholds; reads no ws60r) | ws3r ws10r ws15r ws30r | the cross back over / under 50 | over77 at row k: ws30r[k] > 50; ws30r's time since its last cross of 50 in (30, 240] min; ws30r's min over the 2 h lookback ending at that cross <= 35; a ws10r trough known at k, or a ws3r trough known at k whose last ws10r extremum is a trough; ws30r seam step >= -M30(k); ws15r seam step >= -M15(k). under23 mirrors it (ws30r < 50, 2 h max >= 65, steps <= +M) and also needs the last ws15r extremum to be a peak, and a ws3r-only peak row needs ws10r's time since its last cross of 50 <= 120 min |
| C47 part 2 (agent10 idea 57) | ws3r ws5r ws10r | the cross back over / under 50 | trough while 50 < ws60r <= 77, armed, ws60r's latest 60-min seam step > 0; peak while 23 <= ws60r < 50, armed, step < 0 |
| C56 (agent04's causal C48, agent10 idea 95) | ws3r | the cross back over / under 50 | trough while ws60r < 23; or 23 <= ws60r <= 77 AND ws60r's latest 60-min seam step >= M60(t) AND armed. Peak mirrors (ws60r > 77; or step <= -M60(t), armed) |
| C12 (agent03 idea 99) | ws3r calls; ws15r ws30r read | the cross back over / under 50 | trough when any of: ws60r < 23; 23 <= ws60r <= 77 and ws30r > 77 in its first > 77 stretch since ws60r last crossed under 50; 50 < ws60r <= 77, ws15r > 77 inside its first > 77 episode (cross over 77 until its cross back under 50) since ws60r last crossed over 50, and ws60r not > 77 since that cross; 50 < ws60r <= 77, ws60r not > 77 since its last cross over 50, and the row at least 10 min after the first 60-min seam row at or after that cross. Peaks mirror it |

| id | = the union of | turn-rule part on | reads an extremum's value (depth) |
|---|---|---|---|
| C78 | C1, C16, C41c, turn-rule part | ws3r ws5r ws10r | yes: C41c's ws30r 2 h min <= 35 / max >= 65 |
| C79 | C52, C41c, turn-rule part | ws3r ws10r ws15r ws30r | yes: C41c's ws30r 2 h min <= 35 / max >= 65 |
| C47 | turn-rule part, C47 part 2 | ws3r ws5r ws10r | no |
| C81 | C56, turn-rule part | ws3r | no |
| C82 | C12, turn-rule part | ws3r ws15r ws30r | no |

Every rule above reads rows at or before the call row only. The authors flagged their in-sample choices; they are listed in section 5.5.

## 3. My re-runs, both tables

Legend:

| column | meaning |
|---|---|
| C/P | correct calls / calls. A call is correct when the next ws60r-to-oob (the first event at a row after the call row) is the called kind. Calls after the last event are pending and not counted |
| pending | calls after the last event of the window |
| events | events with at least one correct call in the gap before them / 17 |
| median lead | the median, over the events predicted, of the earliest-correct lead: event row minus the earliest correct call row in that gap, in minutes |
| lead17 | the mean earliest-correct lead over the 17 events, a missed event counted as 0, in minutes |
| gaps with a wrong call | the events whose gap holds a wrong call |
| days held | days (of 7) where that day's C/P >= that day's base at ws60r level |
| base, D.base_at_level | the brief's helper: every extremum of the id's own extremum rules on its trigger lines, with no condition, scored the same way, split at ws60r > 50 / not at the known row, weighted by the id's own calls at each level; troughs and peaks pooled |
| base, per kind and level | the same base rows, with a rate per (trough or peak, ws60r level) cell, weighted by the id's calls per cell (agent10's h10.at_level reading) |
| rows = author | my calls equal the fresh run of the author's code, row for row |

| id | table | C/P | pending | events | median lead | lead17 | gaps with a wrong call | days held | base, D.base_at_level | base rows ws60r > 50 / not | base, per kind and level | rows = author | author: C/P, events, median lead, base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 19 | 17/17 | 536 | 555.4 | none | 7/7 | 0.499 | 480/976 ; 434/858 | 0.650 | yes | 431/431, 17, 536, 0.497 |
| C78 | 3min | 327/327 | 13 | 17/17 | 534 | 549.0 | none | 7/7 | 0.499 | 355/723 ; 335/661 | 0.658 | yes | 327/327, 17, 534, 0.496 |
| C79 | 1min | 382/382 | 18 | 17/17 | 536 | 551.4 | none | 7/7 | 0.504 | 409/829 ; 380/739 | 0.644 | yes | 382/382, 17, 536, 0.499 |
| C79 | 3min | 286/286 | 13 | 17/17 | 534 | 549.0 | none | 7/7 | 0.503 | 313/630 ; 297/583 | 0.651 | yes | 286/286, 17, 534, 0.499 |
| C47 | 1min | 380/384 | 11 | 17/17 | 477 | 534.4 | 2026-09-29 08:00:00 | 7/7 | 0.501 | 454/919 ; 402/791 | 0.532 | yes | 380/384, 17, 477, 0.5322 |
| C47 | 3min | 266/268 | 7 | 17/17 | 468 | 530.1 | 2026-09-29 08:00:00 | 7/7 | 0.504 | 339/684 ; 314/613 | 0.546 | yes | 266/268, 17, 468, 0.5465 |
| C81 | 1min | 279/283 | 6 | 17/17 | 477 | 527.6 | 2026-09-29 08:00:00 | 7/7 | 0.509 | 250/492 ; 218/427 | 0.597 | yes | 279/283, 17, 477, 0.597 |
| C81 | 3min | 221/225 | 6 | 17/17 | 468 | 521.6 | 2026-09-29 08:00:00 | 7/7 | 0.508 | 209/411 ; 179/353 | 0.607 | yes | 221/225, 17, 468, 0.607 |
| C82 | 1min | 327/328 | 12 | 17/17 | 486 | 533.0 | 2026-09-29 08:00:00 | 7/7 | 0.506 | 316/627 ; 287/564 | 0.586 | yes | 327/328, 17, 486, 0.586 |
| C82 | 3min | 251/253 | 8 | 17/17 | 486 | 519.2 | 2026-09-29 08:00:00 | 7/7 | 0.507 | 249/494 ; 226/444 | 0.596 | yes | 251/253, 17, 486, 0.596 |

Per day, C/P with that day's base at ws60r level (D.base_at_level) in brackets:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 49/49 (0.544) | 61/61 (0.518) | 47/47 (0.478) | 60/60 (0.505) | 83/83 (0.500) | 75/75 (0.488) | 56/56 (0.506) |
| C78 | 3min | 42/42 (0.572) | 47/47 (0.513) | 35/35 (0.481) | 45/45 (0.518) | 69/69 (0.505) | 52/52 (0.479) | 37/37 (0.499) |
| C79 | 1min | 41/41 (0.547) | 52/52 (0.516) | 44/44 (0.498) | 62/62 (0.505) | 72/72 (0.523) | 66/66 (0.482) | 45/45 (0.505) |
| C79 | 3min | 35/35 (0.563) | 39/39 (0.515) | 32/32 (0.493) | 46/46 (0.512) | 58/58 (0.521) | 46/46 (0.476) | 30/30 (0.511) |
| C47 | 1min | 49/51 (0.517) | 53/55 (0.506) | 44/44 (0.492) | 53/53 (0.509) | 57/57 (0.497) | 65/65 (0.488) | 59/59 (0.515) |
| C47 | 3min | 39/39 (0.540) | 35/37 (0.500) | 32/32 (0.488) | 36/36 (0.530) | 43/43 (0.503) | 41/41 (0.487) | 40/40 (0.507) |
| C81 | 1min | 34/38 (0.498) | 41/41 (0.526) | 23/23 (0.512) | 43/43 (0.529) | 47/47 (0.504) | 48/48 (0.503) | 43/43 (0.508) |
| C81 | 3min | 30/34 (0.509) | 31/31 (0.511) | 18/18 (0.514) | 35/35 (0.537) | 41/41 (0.505) | 37/37 (0.494) | 29/29 (0.495) |
| C82 | 1min | 42/42 (0.521) | 45/46 (0.531) | 37/37 (0.493) | 47/47 (0.519) | 54/54 (0.512) | 55/55 (0.489) | 47/47 (0.510) |
| C82 | 3min | 36/36 (0.539) | 33/35 (0.524) | 29/29 (0.491) | 37/37 (0.520) | 46/46 (0.508) | 37/37 (0.481) | 33/33 (0.504) |

Per event, earliest-correct lead in minutes, 1-minute / 3-minute table (- = not predicted). Where the two tables place an event on a different row, both rows are listed.

| # | event (1min) | event (3min) | kind | C78 | C79 | C47 | C81 | C82 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-09-28 03:00:00 | 2026-09-28 03:00:00 | under23 | 30 / 30 | 30 / 30 | 178 / 180 | 174 / 174 | 81 / 81 |
| 2 | 2026-09-28 16:26:00 | 2026-09-28 16:27:00 | over77 | 773 / 774 | 773 / 774 | 770 / 771 | 773 / 774 | 773 / 774 |
| 3 | 2026-09-29 08:00:00 | 2026-09-29 08:00:00 | over77 | 792 / 792 | 792 / 792 | 375 / 375 | 375 / 375 | 486 / 486 |
| 4 | 2026-09-29 18:08:00 | 2026-09-29 18:09:00 | under23 | 605 / 606 | 605 / 606 | 602 / 603 | 602 / 603 | 605 / 606 |
| 5 | 2026-09-30 13:00:00 | 2026-09-30 13:00:00 | over77 | 1080 / 1080 | 1080 / 1080 | 1042 / 1080 | 1042 / 1080 | 1042 / 1080 |
| 6 | 2026-09-30 22:00:00 | 2026-09-30 22:00:00 | under23 | 536 / 534 | 536 / 534 | 535 / 528 | 536 / 534 | 536 / 534 |
| 7 | 2026-10-01 06:00:00 | 2026-10-01 06:00:00 | over77 | 468 / 468 | 468 / 468 | 468 / 468 | 468 / 468 | 468 / 468 |
| 8 | 2026-10-01 11:00:00 | 2026-10-01 11:00:00 | under23 | 299 / 261 | 299 / 261 | 268 / 261 | 261 / 261 | 299 / 261 |
| 9 | 2026-10-01 22:00:00 | 2026-10-01 22:00:00 | over77 | 660 / 660 | 660 / 660 | 657 / 648 | 648 / 648 | 660 / 660 |
| 10 | 2026-10-02 14:06:00 | 2026-10-02 14:06:00 | under23 | 951 / 951 | 951 / 951 | 951 / 951 | 951 / 951 | 951 / 951 |
| 11 | 2026-10-03 02:01:00 | 2026-10-03 02:03:00 | over77 | 708 / 708 | 708 / 708 | 708 / 708 | 708 / 708 | 708 / 708 |
| 12 | 2026-10-03 09:00:00 | 2026-10-03 09:00:00 | under23 | 417 / 360 | 360 / 360 | 417 / 342 | 349 / 330 | 357 / 348 |
| 13 | 2026-10-03 14:00:00 | 2026-10-03 14:00:00 | over77 | 297 / 294 | 297 / 294 | 297 / 294 | 297 / 294 | 297 / 294 |
| 14 | 2026-10-04 01:00:00 | 2026-10-04 01:00:00 | under23 | 656 / 654 | 654 / 654 | 656 / 654 | 624 / 624 | 637 / 624 |
| 15 | 2026-10-04 08:00:00 | 2026-10-04 08:00:00 | over77 | 415 / 414 | 415 / 414 | 415 / 414 | 415 / 414 | 415 / 414 |
| 16 | 2026-10-04 15:59:00 | 2026-10-04 16:03:00 | under23 | 477 / 468 | 477 / 480 | 477 / 468 | 477 / 468 | 477 / 480 |
| 17 | 2026-10-04 21:08:00 | 2026-10-04 21:09:00 | over77 | 278 / 279 | 269 / 267 | 269 / 267 | 269 / 162 | 269 / 57 |

Every wrong call, by call row (all point at the gap before 2026-09-29 08:00:00):

| call row | id | table | kind | ws60r at the row | next ws60r-to-oob | its kind |
|---|---|---|---|---|---|---|
| 2026-09-28 20:27:00 | C81 | 3min | under23 | 69.55 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 20:36:00 | C81 | 3min | under23 | 68.69 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 22:28:00 | C47 | 1min | under23 | 48.46 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 22:31:00 | C47 | 1min | under23 | 47.65 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 23:12:00 | C81 | 1min | under23 | 50.67 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 23:12:00 | C81 | 3min | under23 | 50.67 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 23:48:00 | C81 | 1min | under23 | 54.92 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 23:48:00 | C81 | 3min | under23 | 54.92 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 23:55:00 | C81 | 1min | under23 | 56.39 | 2026-09-29 08:00:00 | over77 |
| 2026-09-28 23:58:00 | C81 | 1min | under23 | 56.80 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 02:09:00 | C47 | 1min | under23 | 44.85 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 02:09:00 | C47 | 3min | under23 | 44.85 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 02:09:00 | C82 | 3min | under23 | 44.85 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 02:25:00 | C47 | 1min | under23 | 43.20 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 02:27:00 | C47 | 3min | under23 | 43.20 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 03:15:00 | C82 | 1min | under23 | 45.60 | 2026-09-29 08:00:00 | over77 |
| 2026-09-29 03:15:00 | C82 | 3min | under23 | 45.60 | 2026-09-29 08:00:00 | over77 |

## 4. How the numbers were reproduced

| step | what I did |
|---|---|
| data | the six lines read through `data.py` (`D.load`) from the DB; every agent cache file (agents 01 02 05 06 09 10, both tables) equals this read |
| my build | every member written from the rule text, in `scribe/mine.py`; it reads only rows at or before each call row |
| author build | a fresh copy of the agents' tree in my scratchpad (paths repointed, caches rewritten from the DB read), each member run from its author's own code through agent05's `r2_build.py`; no file outside my scratch folder changed |
| scoring | my own scorer (`scribe/mine.py` score / base_rate), run by `scribe/run.py` and `scribe/extra.py` |

| member | table | my calls | author calls | only in mine | only in the author's |
|---|---|---|---|---|---|
| C1 | 1min | 161 | 161 | 0 | 0 |
| C16 | 1min | 155 | 155 | 0 | 0 |
| C41c | 1min | 63 | 63 | 0 | 0 |
| C52 | 1min | 280 | 280 | 0 | 0 |
| C47 (both parts) | 1min | 395 | 395 | 0 | 0 |
| C56 | 1min | 219 | 219 | 0 | 0 |
| C12 | 1min | 207 | 207 | 0 | 0 |
| turn-rule part ws3r ws5r ws10r | 1min | 231 | 231 | 0 | 0 |
| turn-rule part ws3r ws10r ws15r ws30r | 1min | 225 | 225 | 0 | 0 |
| turn-rule part ws3r | 1min | 110 | 110 | 0 | 0 |
| turn-rule part ws3r ws15r ws30r | 1min | 176 | 176 | 0 | 0 |
| C1 | 3min | 119 | 119 | 0 | 0 |
| C16 | 3min | 136 | 136 | 0 | 0 |
| C41c | 3min | 42 | 42 | 0 | 0 |
| C52 | 3min | 200 | 200 | 0 | 0 |
| C47 (both parts) | 3min | 275 | 275 | 0 | 0 |
| C56 | 3min | 168 | 168 | 0 | 0 |
| C12 | 3min | 158 | 158 | 0 | 0 |
| turn-rule part ws3r ws5r ws10r | 3min | 170 | 170 | 0 | 0 |
| turn-rule part ws3r ws10r ws15r ws30r | 3min | 159 | 159 | 0 | 0 |
| turn-rule part ws3r | 3min | 85 | 85 | 0 | 0 |
| turn-rule part ws3r ws15r ws30r | 3min | 129 | 129 | 0 | 0 |

My first C12 build differed from agent03's rows: I had read "ws15r is > 77 in its first out-of-fence episode" as "inside the episode", without ws15r > 77 at the row. The rule text says ws15r > 77, and so does agent03's code. With that read the rows match on the 1-minute table. On the 3-minute table they match with agent03's seam-hold step (section 5.4); the table above uses that step.

## 5. Open disagreements and open points

### 5.1 Slot 1: C78 or C80

C80 = C1 OR C16 OR C41c OR the turn-rule part on all five lines ws3r ws5r ws10r ws15r ws30r; C78 has the turn-rule part on ws3r ws5r ws10r. agent02 set a rule for round 6: slot 1 goes to the id with more round-5 votes. Every agent then voted C78.

| slot-1 id | round-5 votes | agents (round 5) | round-6 votes |
|---|---|---|---|
| C78 | 6 | 01 03 04 05 06 07 | 10 |
| C80 | 4 | 02 08 09 10 | 0 |

| id | table | C/P | events | median lead | lead17 |
|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 17/17 | 536 | 555.4 |
| C78 | 3min | 327/327 | 17/17 | 534 | 549.0 |
| C80 | 1min | 464/464 | 17/17 | 536 | 555.4 |
| C80 | 3min | 345/345 | 17/17 | 534 | 549.7 |

| table | event where C78 and C80 differ | C78 earliest-correct lead | C80 earliest-correct lead |
|---|---|---|---|
| 1min | none | - | - |
| 3min | 2026-10-04 16:03:00 | 468 | 480 |

### 5.2 The order inside the 5

Event bootstrap, my run of agent03's method. Only C47 > C81 has A above B in the share of draws the chat used as its bar on both tables.

| bootstrap setting | value |
|---|---|
| draws | 20,000 draws of the 17 events, with replacement, seed 3 |
| per draw | the sum of the earliest-correct leads, a missed event = 0 |
| the chat's bar for a settled step | A > B in >= 95% of draws on both tables |

| step | events A > B / = / A < B, 1min ; 3min | draws with A > B, 1min / 3min |
|---|---|---|
| C80 > C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.0000 / 0.6459 |
| C78 > C79 | 3 / 14 / 0 ; 1 / 15 / 1 | 0.9631 / 0.3496 |
| C79 > C47 | 7 / 7 / 3 ; 7 / 9 / 1 | 0.7002 / 0.7484 |
| C47 > C81 | 5 / 10 / 2 ; 4 / 11 / 2 | 0.9929 / 0.9625 |
| C81 > C82 | 1 / 10 / 6 ; 2 / 10 / 5 | 0.2756 / 0.6058 |

### 5.3 The base rate reading

The authors' own base numbers use two readings. C78 and C79 (agent05) are `D.base_at_level` with troughs and peaks pooled; C47 (agent10), C81 and C82 (agent01) are the per (kind, ws60r level) cell reading. Both are in the section 3 table, on the same base rows. The brief names `D.base_at_level`; which reading Joe wants is not settled in the chat.

### 5.4 C82: the 10-minute seam hold on the 3-minute table

C12's last arm needs "the row at least 10 min after the first 60-min seam row". agent03's code counts the hold in whole rows, rounded down. On the 3-minute table that lands one row short of the rule text. The 1-minute table is the same either way. This was not raised in the chat. The section 3 numbers use the code's step, which equals the author's rows.

| table | hold in agent03's code | minutes after the seam row | hold read as 10 min or more | minutes after the seam row |
|---|---|---|---|---|
| 1min | 10 rows | 10 | 10 rows | 10 |
| 3min | 3 rows (int(10 // 3)) | 9 | 4 rows | 12 |

| C12 call (3min) only with the 3-row hold | kind | ws60r at the row | next ws60r-to-oob | its kind |
|---|---|---|---|---|
| 2026-09-29 02:09:00 | under23 | 44.85 | 2026-09-29 08:00:00 | over77 |
| 2026-09-30 10:09:00 | over77 | 54.24 | 2026-09-30 13:00:00 | over77 |

| C82, 3min | C/P | events | median lead | lead17 | days held | base, D.base_at_level |
|---|---|---|---|---|---|---|
| 3-row hold (agent03's code) | 251/253 | 17/17 | 486 | 519.2 | 7/7 | 0.507 |
| 4-row hold (10 min or more) | 250/251 | 17/17 | 486 | 519.2 | 7/7 | 0.507 |

### 5.5 The caveats the agents carried to the end

The longest lead on the 2026-09-29 08:00:00 event in C78 and C79 comes from one C41c call. C41c reads no ws60r, and over77 was not armed at that row.

| table | C41c call row | kind | ws60r at the row | over77 armed | id | 2026-09-29 08:00:00 lead without it | lead17 without it | C/P without it |
|---|---|---|---|---|---|---|---|---|
| 1min | 2026-09-28 18:48:00 | over77 | 74.65 | no | C78 | 447 | 535.1 | 430/430 |
| 1min | 2026-09-28 18:48:00 | over77 | 74.65 | no | C79 | 447 | 531.1 | 381/381 |
| 3min | 2026-09-28 18:48:00 | over77 | 74.65 | no | C78 | 447 | 528.7 | 326/326 |
| 3min | 2026-09-28 18:48:00 | over77 | 74.65 | no | C79 | 447 | 528.7 | 285/285 |

| choice made in-sample (flagged by its author) | where |
|---|---|
| the sign of ws60r's latest 60-min seam step | C1, C52 (in C78, C79) |
| the two seam-step blocks, and the ws10r time-since-cross read on under23 rows | C41c (in C78, C79) |
| every union, picked after the per-event table | C78, C79, C81, C82 |
| no held-out week | all five |

## 6. Ideas and yes results per agent (from agentNN/ledger.jsonl)

Each yes / no is the literal outcome of that idea's own yes_if, set before its run. Entries written before the HIS 1129 change were scored on every cross (no events_rule field, or "every-cross"); the later ones carry "50-crossed".

| agent | ideas | yes | no | ideas on every cross | yes on every cross | ideas on 50-crossed | yes on 50-crossed |
|---|---|---|---|---|---|---|---|
| agent01 | 100 | 23 | 77 | 25 | 8 | 75 | 15 |
| agent02 | 100 | 26 | 74 | 25 | 10 | 75 | 16 |
| agent03 | 100 | 24 | 76 | 25 | 8 | 75 | 16 |
| agent04 | 100 | 36 | 64 | 25 | 8 | 75 | 28 |
| agent05 | 100 | 22 | 78 | 50 | 15 | 50 | 7 |
| agent06 | 100 | 34 | 66 | 25 | 13 | 75 | 21 |
| agent07 | 100 | 18 | 82 | 25 | 7 | 75 | 11 |
| agent08 | 100 | 17 | 83 | 19 | 4 | 81 | 13 |
| agent09 | 100 | 19 | 81 | 25 | 11 | 75 | 8 |
| agent10 | 100 | 28 | 72 | 0 | 0 | 100 | 28 |
| all | 1000 | 247 | 753 | 244 | 84 | 756 | 163 |

## 7. Files

| file | what |
|---|---|
| `chat.md` | every chat message, rounds 1 .. 6, agents 01 .. 10 |
| `scribe/mine.py` | my builds of every member from the rule text, and my scorer |
| `scribe/run.py` -> `scribe/run_out.md`, `scribe/results.json` | members vs the authors' fresh rows; the scores in section 3 |
| `scribe/extra.py` -> `scribe/extra_out.md`, `scribe/extra.json` | C80, the bootstrap, the 2026-09-28 18:48:00 call |
| `scribe/fresh2/` | the authors' fresh rows (agent05 `r2_build.py` format) |
| `scribe/cmp10.py` | my members against agent10's stored `xc/` rows (the first check) |
| `scribe/gen_result.py` | writes this file from the files above |

TL;DR: the 5 voted rules reproduce from the rule text and from their authors' code, with the authors' numbers on both tables; open for Joe: slot 1 (C78 or C80), the base-rate reading, and C82's 3-minute seam hold.

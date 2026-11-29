# agent02 notes (sitting 4 done: ledger entries 1-100; 26 yes)

## READ FIRST: HIS 1129 change hit between sitting 1 and sitting 2

- `D.events` now counts a ws60r-to-oob only when ws60r crossed 50 since the last cross of the same kind: 17 events per
  table (9 over77, 8 under23), was 72 / 56.
- The base rate is taken at ws60r's own level (above / below 50 at the known row).
- Ledger entries 1-25 were scored on every cross. They stay as results. Entries 26-50 carry `"events_rule": "50-crossed"`.
- Sitting-1 ideas re-run on the new rules: `rescore.py` -> `rescore_s1.jsonl` (NOT the ledger). Table below.

## How I score (h2.py)

| item | rule |
|---|---|
| prediction | (row T, kind). A trough -> over77, a peak -> under23. T = the row where the extremum and the condition are KNOWN |
| how long it lasts | until the next ws60r-to-oob (the first event at a row > T). Correct = that event is the predicted kind |
| unresolved | no event after T before the tape ends: not counted (`unres`) |
| lead | event ts_utc minus the EARLIEST correct prediction aimed at it; median over predicted events |
| stable lead | the earliest row after which every prediction of the idea up to the event was the event's kind; median |
| first a/b | per interval between events: the first prediction made; a = right |
| base (sitting 2) | `h2.level_base`: the same kind of extremum without the condition, split by ws60r > 50 / < 50 at the known row (`D.base_at_level`), done per kind and weighted by the idea's own count of each kind and level. The module's both-kinds form is printed beside it as `lvlM` and banked as `precision_at_level_module` |
| days_held | days where day precision > the day's base at level, or day precision 1.0 |
| STD2 yes_if | on BOTH tables: precision >= base at level + 0.10, correct >= 8, days_held >= 5 of 7 (most entries add a bar) |
| armed (entry 47) | over77 armed = ws60r under 50 at some row since its last cross over 77; under23 armed = ws60r over 50 since its last cross under 23 (the 50-crossed rule read forward) |

## Data facts on the new rules (not ideas)

The 17 events (1min): 09-28 03:00 u23, 09-28 16:26 o77, 09-29 08:00 o77, 09-29 18:08 u23, 09-30 13:00 o77,
09-30 22:00 u23, 10-01 06:00 o77, 10-01 11:00 u23, 10-01 22:00 o77, 10-02 14:06 u23, 10-03 02:01 o77, 10-03 09:00 u23,
10-03 14:00 o77, 10-04 01:00 u23, 10-04 08:00 o77, 10-04 15:59 u23, 10-04 21:08 o77. One same-kind pair (09-28 16:26 ->
09-29 08:00 over77; ws60r min 42.6 between). Gaps between events 180 - 1132 min.

Per line, every seg extremum, split by kind and ws60r level (from `logs/s2_base_cells.txt`):

| table | line | trough, ws60r>50 | trough, ws60r<50 | peak, ws60r>50 | peak, ws60r<50 |
|---|---|---|---|---|---|
| 1min | ws3r | 64/153 = 0.42 | 91/128 = 0.71 | 89/150 = 0.59 | 40/132 = 0.30 |
| 1min | ws5r | 44/107 = 0.41 | 75/92 = 0.82 | 61/105 = 0.58 | 20/94 = 0.21 |
| 1min | ws10r | 19/63 = 0.30 | 40/53 = 0.75 | 44/66 = 0.67 | 15/51 = 0.29 |
| 1min | ws15r | 19/37 = 0.51 | 30/42 = 0.71 | 18/40 = 0.45 | 9/40 = 0.23 |
| 1min | ws30r | 14/36 = 0.39 | 34/41 = 0.83 | 27/41 = 0.66 | 8/36 = 0.22 |
| 3min | ws3r | 51/118 = 0.43 | 73/100 = 0.73 | 68/117 = 0.58 | 29/102 = 0.28 |
| 3min | ws5r | 25/67 = 0.37 | 52/62 = 0.84 | 40/66 = 0.61 | 14/64 = 0.22 |
| 3min | ws10r | 14/42 = 0.33 | 29/41 = 0.71 | 28/45 = 0.62 | 14/39 = 0.36 |
| 3min | ws15r | 16/30 = 0.53 | 27/38 = 0.71 | 15/33 = 0.45 | 7/36 = 0.19 |
| 3min | ws30r | 8/21 = 0.38 | 24/25 = 0.96 | 18/26 = 0.69 | 2/20 = 0.10 |

- The over77 side (trough while ws60r < 50) is the strong cell; the under23 side (peak while ws60r > 50) is the weak one.

## Sitting-1 ideas re-run on the new rules (`rescore_s1.jsonl`, from `logs/s2_rescore_table.txt`)

Swing-scope reads (9, 17, 20, 24, 25) now read the 50-crossed events (`h2.last_event50`).

| n | 1m C/P | prec | base lvl | ev | lead | stable | 3m C/P | prec | base lvl | ev | lead | stable |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16/23 | 0.696 | 0.645 | 13/17 | 390.0 | 375.0 | 16/23 | 0.696 | 0.693 | 13/17 | 393.0 | 375.0 |
| 2 | 35/75 | 0.467 | 0.525 | 13/17 | 373.0 | 196.5 | 20/42 | 0.476 | 0.485 | 12/17 | 376.5 | 282.0 |
| 3 | 110/172 | 0.64 | 0.51 | 17/17 | 360.0 | 210.0 | 74/118 | 0.627 | 0.522 | 17/17 | 360.0 | 210.0 |
| 5 | 92/153 | 0.601 | 0.471 | 17/17 | 359.0 | 231.0 | 60/104 | 0.577 | 0.485 | 17/17 | 360.0 | 231.0 |
| 9 | 73/75 | 0.973 | 0.908 | 15/17 | 359.0 | 359.0 | 49/51 | 0.961 | 0.918 | 15/17 | 360.0 | 360.0 |
| 17 | 177/192 | 0.922 | 0.913 | 15/17 | 390.0 | 390.0 | 126/136 | 0.926 | 0.919 | 15/17 | 390.0 | 390.0 |
| 20 | 58/59 | 0.983 | 0.912 | 14/17 | 257.0 | 257.0 | 34/35 | 0.971 | 0.928 | 13/17 | 264.0 | 264.0 |
| 23 | 59/97 | 0.608 | 0.482 | 17/17 | 258.0 | 269.0 | 41/66 | 0.621 | 0.503 | 17/17 | 258.0 | 244.5 |
| 24 | 49/49 | 1.0 | 0.92 | 15/17 | 258.0 | 258.0 | 35/35 | 1.0 | 0.924 | 15/17 | 258.0 | 258.0 |
| 25 | 32/32 | 1.0 | 0.919 | 14/17 | 255.0 | 255.0 | 21/21 | 1.0 | 0.94 | 14/17 | 225.0 | 225.0 |

- On the new events the swing scope base is 0.91 - 0.94, so the lines add at most 0.06 - 0.09 there. Sitting 2 drops
  the swing scope and reads ws60r's level instead.

## Sitting 2 results (ledger 26-50, all on the 50-crossed rule; lead / stable in minutes)

| n | yes | 1m C/P | prec | base lvl | ev | lead | stable | held | 3m C/P | prec | base lvl | ev | lead | stable | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26 | no | 14/18 | 0.778 | 0.744 | 12/17 | 389.5 | 390.0 | 4 | 14/18 | 0.778 | 0.826 | 12/17 | 391.5 | 390.0 | 3 |
| 27 | no | 69/128 | 0.539 | 0.517 | 16/17 | 355.5 | 254.0 | 4 | 39/71 | 0.549 | 0.523 | 16/17 | 351.0 | 252.0 | 4 |
| 28 | yes | 79/90 | 0.878 | 0.68 | 15/17 | 360.0 | 281.0 | 7 | 56/64 | 0.875 | 0.681 | 15/17 | 360.0 | 282.0 | 7 |
| 29 | yes | 56/62 | 0.903 | 0.676 | 15/17 | 359.0 | 323.0 | 7 | 39/44 | 0.886 | 0.688 | 15/17 | 360.0 | 324.0 | 7 |
| 30 | no | 36/41 | 0.878 | 0.686 | 15/17 | 258.0 | 269.0 | 7 | 27/31 | 0.871 | 0.694 | 14/17 | 273.0 | 288.0 | 7 |
| 31 | no | 13/15 | 0.867 | 0.671 | 10/17 | 375.0 | 375.0 | 6 | 13/15 | 0.867 | 0.698 | 9/17 | 390.0 | 390.0 | 6 |
| 32 | yes | 43/44 | 0.977 | 0.662 | 13/17 | 288.0 | 288.0 | 7 | 29/30 | 0.967 | 0.674 | 13/17 | 288.0 | 288.0 | 7 |
| 33 | no | 54/57 | 0.947 | 0.684 | 15/17 | 355.0 | 320.5 | 7 | 37/40 | 0.925 | 0.698 | 15/17 | 288.0 | 283.5 | 7 |
| 34 | no | 48/58 | 0.828 | 0.68 | 13/17 | 455.0 | 452.5 | 6 | 34/41 | 0.829 | 0.686 | 13/17 | 450.0 | 357.0 | 6 |
| 35 | no | 70/80 | 0.875 | 0.693 | 15/17 | 359.0 | 323.0 | 7 | 48/54 | 0.889 | 0.706 | 15/17 | 360.0 | 324.0 | 7 |
| 36 | no | 83/126 | 0.659 | 0.666 | 15/17 | 449.0 | 242.5 | 4 | 57/87 | 0.655 | 0.668 | 15/17 | 444.0 | 241.5 | 4 |
| 37 | yes | 108/135 | 0.8 | 0.672 | 15/17 | 390.0 | 375.0 | 6 | 78/97 | 0.804 | 0.688 | 15/17 | 390.0 | 375.0 | 6 |
| 38 | no | 103/124 | 0.831 | 0.678 | 15/17 | 363.0 | 360.0 | 6 | 73/87 | 0.839 | 0.698 | 15/17 | 363.0 | 358.5 | 6 |
| 39 | no | 74/110 | 0.673 | 0.66 | 14/17 | 449.5 | 242.5 | 6 | 51/78 | 0.654 | 0.667 | 14/17 | 447.0 | 241.5 | 6 |
| 40 | yes | 56/58 | 0.966 | 0.682 | 15/17 | 359.0 | 323.0 | 7 | 39/41 | 0.951 | 0.695 | 15/17 | 360.0 | 324.0 | 7 |
| 41 | no | 61/76 | 0.803 | 0.751 | 14/17 | 433.0 | 433.0 | 4 | 42/47 | 0.894 | 0.835 | 14/17 | 433.5 | 450.0 | 5 |
| 42 | no | 56/58 | 0.966 | 0.682 | 15/17 | 359.0 | 323.0 | 7 | 39/41 | 0.951 | 0.695 | 15/17 | 360.0 | 324.0 | 7 |
| 43 | yes | 66/72 | 0.917 | 0.684 | 15/17 | 360.0 | 354.0 | 7 | 47/50 | 0.94 | 0.709 | 15/17 | 360.0 | 357.0 | 7 |
| 44 | no | 107/121 | 0.884 | 0.68 | 15/17 | 390.0 | 390.0 | 6 | 77/87 | 0.885 | 0.698 | 15/17 | 390.0 | 390.0 | 6 |
| 45 | yes | 95/102 | 0.931 | 0.657 | 15/17 | 360.0 | 354.0 | 7 | 70/75 | 0.933 | 0.671 | 15/17 | 360.0 | 354.0 | 7 |
| 46 | no | 39/41 | 0.951 | 0.682 | 14/17 | 357.0 | 354.0 | 7 | 31/35 | 0.886 | 0.707 | 13/17 | 360.0 | 357.0 | 6 |
| 47 | no | 153/173 | 0.884 | 0.551 | 17/17 | 360.0 | 293.0 | 7 | 108/123 | 0.878 | 0.572 | 17/17 | 360.0 | 294.0 | 7 |
| 48 | no | 88/96 | 0.917 | 0.556 | 17/17 | 359.0 | 235.5 | 7 | 58/65 | 0.892 | 0.579 | 17/17 | 360.0 | 235.5 | 7 |
| 49 | no | 75/98 | 0.765 | 0.671 | 16/17 | 433.0 | 210.0 | 5 | 48/59 | 0.814 | 0.749 | 16/17 | 433.5 | 210.0 | 5 |
| 50 | no | 80/90 | 0.889 | 0.714 | 15/17 | 360.0 | 360.0 | 7 | 54/60 | 0.9 | 0.764 | 15/17 | 363.0 | 360.0 | 7 |

Short names: "side" = over77 only while ws60r < 50, under23 only while ws60r > 50. "2 h read" = under23 also needs
ws60r > 77 at some row in the 2 hour lookback. "five-line state" = all five last known seg extremums the same kind.

## What I learned (numbers)

| # | learning | numbers |
|---|---|---|
| 1 | ws30r is load-bearing on the new events; without it the state sits at the base | five + side 0.903 / 0.886 (29); four fast lines + side 0.659 / 0.655 vs base 0.666 / 0.668 (36) |
| 2 | ws30r's cross back over / under 50 carries it, not its extremum value or row | ws30r on rev k=10: 0.673 / 0.654 vs base 0.660 / 0.667 (39); depth <= 23 / >= 77: 0.778 / 0.778 vs base 0.744 / 0.826 (26) |
| 3 | reading ws60r's side of 50 lifts the lines-only state by 0.24 - 0.30 | (10,15,30) at all levels 0.640 / 0.627 (rescore 3); with side 0.878 / 0.875 (28) |
| 4 | the under23 side is the weak side; ws60r over 77 in the 2 h lookback fixes it | five + side: under23 27/31 1min; + 2 h read 56/58 = 0.966, 39/41 = 0.951 (40) |
| 5 | fewer lines = longer stable lead, lower precision (all with side + 2 h read) | ws30r 0.803 / 0.894 at 433 / 450; ws3r+ws30r 0.884 / 0.885 at 390; ws15r+ws30r 0.917 / 0.940 at 354 / 357; ws3r+ws15r+ws30r 0.931 / 0.933 at 354; five 0.966 / 0.951 at 323 / 324 |
| 6 | completers no longer lift (sitting-1 learning 3 does not hold on the new events) | ws3r/ws5r completer 0.878 / 0.871, lead 258 / 273 (30); ws15r/ws30r completer 13/15, 10 / 9 events (31) |
| 7 | the armed read (the 50-crossed rule read forward) gives the largest lift and all 17 events, but a shorter stable lead | (3,15,30) armed 0.884 / 0.878 vs base 0.551 / 0.572, 17 / 17, stable 293 / 294 (47) |
| 8 | 09-28 is the weak day for every ws30r-led combo; the one same-kind event pair (09-28 16:26 -> 09-29 08:00 over77) sits in it | 44: 09-28 4/12 and 4/8; 43: 4/8 and 3/5 |
| 9 | the five-line state never already holds on the row ws60r turns side or its 2 h max turns over 77 | 42 identical to 40 on both tables |
| 10 | the extremum known at 10 points off its min/max buys ~100 min of lead for ~0.07 of precision | 455 / 450 at 0.828 / 0.829 (34) vs 359 / 360 at 0.903 / 0.886 (29) |

CAVEAT on the 2 h read: "ws60r > 77 in the last 2 h" sits close to "ws60r crossed over 77 in the last 2 h", i.e. near
ws60r's own event history. Every top-5 combo below carries it on its under23 side.

## Sitting 3 (ledger 51-75, all on the 50-crossed rule; `ideas3.py` ideas, `run3.py N [bank 'learned']`, builders `h3.py`)

New in `h3.py`:

| item | rule |
|---|---|
| seam window (HIS 1129 seam jump, BRIEF item 4) | per seam of the line's own TF: `seam5` = the rows 5 to 10 min after the seam (1min hh:05..hh:09, 3min hh:06..hh:09); `seamj` = from the jump row (first row after the seam) to the last row inside 10 min. Direction = line at the last window row minus at the first |
| seam-known extremum | after the cross under 50, the trough is KNOWN at the end row of the first window inside the segment whose direction is up; trough = running min to that row; else at the cross back (seg). Peak mirrored |
| kind-mixed rule | troughs on one rule, peaks on another, e.g. `('seg', 'seamj')` |
| `by_kind` | over77 fires from one build, under23 fires from another |
| mirrored 2 h read | over77 also needs ws60r under 23 at some row in the 2 h lookback (the entry-40 read mirrored) |
| held2h | the extremum is known once it has stayed the running min / max for 2 h (else at the cross back) |
| slow-first | ws30r's last extremum row (min / max row inside its 50-segment) earlier than ws15r's |
| stable / gap | per event: stable lead / minutes from the previous event (window start for the first); median. 1.0 = the prediction stands from the previous event onwards |

Gap from the previous event (the most lead any prediction can have under "lasts until the next ws60r-to-oob"):

| table | per event (min) | median |
|---|---|---|
| 1min | 180, 806, 934, 608, 1132, 540, 480, 300, 660, 966, 715, 419, 300, 660, 420, 479, 309 | 540 |
| 3min | 180, 807, 933, 609, 1131, 540, 480, 300, 660, 966, 717, 417, 300, 660, 420, 483, 306 | 540 |

Results (lead / stable in minutes):

| n | yes | 1m C/P | prec | base lvl | ev | lead | stable | held | 3m C/P | prec | base lvl | ev | lead | stable | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 | no | 86/108 | 0.796 | 0.665 | 15/17 | 501.0 | 583.0 | 6 | 57/71 | 0.803 | 0.669 | 15/17 | 459.0 | 459.0 | 6 |
| 52 | no | 95/124 | 0.766 | 0.648 | 14/17 | 462.5 | 460.0 | 5 | 68/87 | 0.782 | 0.668 | 14/17 | 462.0 | 459.0 | 6 |
| 53 | no | 97/106 | 0.915 | 0.615 | 13/17 | 450.0 | 457.5 | 6 | 69/74 | 0.932 | 0.62 | 14/17 | 451.5 | 450.0 | 7 |
| 54 | no | 114/125 | 0.912 | 0.633 | 15/17 | 449.0 | 416.0 | 7 | 82/89 | 0.921 | 0.643 | 15/17 | 450.0 | 417.0 | 7 |
| 55 | no | 92/97 | 0.948 | 0.653 | 15/17 | 373.0 | 357.0 | 7 | 67/71 | 0.944 | 0.667 | 15/17 | 363.0 | 324.0 | 7 |
| 56 | no | 92/118 | 0.78 | 0.637 | 15/17 | 373.0 | 326.0 | 7 | 67/89 | 0.753 | 0.643 | 15/17 | 363.0 | 310.5 | 7 |
| 57 | no | 80/103 | 0.777 | 0.648 | 13/17 | 449.0 | 480.0 | 6 | 55/73 | 0.753 | 0.663 | 13/17 | 450.0 | 480.0 | 6 |
| 58 | no | 114/124 | 0.919 | 0.635 | 15/17 | 449.0 | 416.0 | 7 | 82/89 | 0.921 | 0.645 | 15/17 | 450.0 | 417.0 | 7 |
| 59 | yes | 123/128 | 0.961 | 0.633 | 15/17 | 460.0 | 460.0 | 7 | 91/94 | 0.968 | 0.643 | 15/17 | 459.0 | 459.0 | 7 |
| 60 | no | 252/271 | 0.93 | 0.638 | 15/17 | 536.0 | 536.0 | 7 | 189/200 | 0.945 | 0.648 | 15/17 | 534.0 | 534.0 | 7 |
| 61 | yes | 194/199 | 0.975 | 0.664 | 15/17 | 465.0 | 465.0 | 7 | 146/149 | 0.98 | 0.68 | 15/17 | 465.0 | 465.0 | 7 |
| 62 | no | 41/46 | 0.891 | 0.657 | 13/17 | 293.0 | 306.5 | 6 | 22/25 | 0.88 | 0.671 | 12/17 | 291.0 | 294.0 | 5 |
| 63 | no | 207/214 | 0.967 | 0.668 | 15/17 | 465.0 | 472.5 | 7 | 155/160 | 0.969 | 0.685 | 15/17 | 465.0 | 472.5 | 7 |
| 64 | no | 57/83 | 0.687 | 0.622 | 14/17 | 447.0 | 445.0 | 5 | 37/56 | 0.661 | 0.626 | 14/17 | 439.5 | 435.0 | 6 |
| 65 | yes | 168/178 | 0.944 | 0.646 | 15/17 | 536.0 | 536.0 | 7 | 130/138 | 0.942 | 0.649 | 15/17 | 534.0 | 534.0 | 7 |
| 66 | no | 23/24 | 0.958 | 0.676 | 10/17 | 335.0 | 335.0 | 7 | 18/19 | 0.947 | 0.685 | 9/17 | 390.0 | 390.0 | 7 |
| 67 | no | 41/45 | 0.911 | 0.652 | 11/17 | 383.0 | 368.5 | 6 | 31/34 | 0.912 | 0.656 | 10/17 | 388.5 | 387.0 | 6 |
| 68 | no | 27/29 | 0.931 | 0.655 | 15/17 | 540.0 | 540.0 | 7 | 23/25 | 0.92 | 0.664 | 15/17 | 540.0 | 540.0 | 7 |
| 69 | no | 15/18 | 0.833 | 0.682 | 9/17 | 399.0 | 318.0 | 5 | 12/15 | 0.8 | 0.644 | 8/17 | 291.0 | 237.0 | 5 |
| 70 | no | 40/43 | 0.93 | 0.713 | 13/17 | 280.0 | 280.0 | 6 | 30/33 | 0.909 | 0.721 | 12/17 | 283.5 | 283.5 | 6 |
| 71 | no | 65/80 | 0.812 | 0.662 | 15/17 | 417.0 | 417.0 | 7 | 39/51 | 0.765 | 0.678 | 15/17 | 390.0 | 412.5 | 6 |
| 72 | no | 2/3 | 0.667 | 0.649 | 2/17 | 720.0 | 720.0 | 1 | 2/3 | 0.667 | 0.649 | 2/17 | 720.0 | 720.0 | 1 |
| 73 | no | 27/30 | 0.9 | 0.699 | 11/17 | 389.0 | 371.5 | 6 | 23/25 | 0.92 | 0.719 | 11/17 | 390.0 | 343.5 | 7 |
| 74 | no | 45/50 | 0.9 | 0.68 | 13/17 | 359.0 | 262.0 | 7 | 28/32 | 0.875 | 0.691 | 11/17 | 363.0 | 279.0 | 7 |
| 75 | no | 64/68 | 0.941 | 0.563 | 14/17 | 368.5 | 368.5 | 7 | 46/49 | 0.939 | 0.583 | 12/17 | 388.5 | 387.0 | 7 |

Short names: "2 h read" = under23 needs ws60r over 77 in the 2 h lookback; "mirrored 2 h read" = over77 needs ws60r under 23 in
the 2 h lookback; "side" = over77 only while ws60r < 50, under23 only while ws60r > 50.

## What I learned in sitting 3 (numbers)

| # | learning | numbers |
|---|---|---|
| 11 | the ws60r 2 h reads ARE ws60r's last ws60r-to-oob: alone, with no line, fired at their onset rows, they reach the whole gap | 68: 27/29 = 0.931, 23/25 = 0.920, ev 15 / 15, lead = stable = 540 / 540, stable / gap 1.0 |
| 12 | with both 2 h reads, every line combo's over77 side is perfect and every wrong fire sits in ONE episode: under23 fires on 09-28 (18:28 .. 20:42 across 53 - 65) aimed at the 09-29 08:00 over77 (the one same-kind pair). Effective n of the precision differences in this family = 1 episode | 60: over77 126/126, 99/99; 61 wrong 5 / 3, all 09-28 19:06 .. 20:42 |
| 13 | the two events no 2 h-read idea predicts are structural: 09-28 03:00 under23 (no over77 in the 2 h before) and 09-29 08:00 over77 (follows an over77, ws60r min 42.6 between) | 61, 59, 60, 63, 65, 68: ev 15 / 17 |
| 14 | the lines in that family set the fire rows; the fastest line fires first, so a single ws3r is at the lead ceiling | 65 ws3r: 0.944 / 0.942 at 536 / 534 (stable / gap 0.959); 61 (all-three under23 state): 0.975 / 0.980 at 465 / 465 |
| 15 | the seam jump buys lead only on the under23 side and only with the 2 h read | ws30r peaks seam-known: 53 lead 450 / 451.5 at 0.915 / 0.932; without the 2 h read (64) 0.687 / 0.661 |
| 16 | seam-known troughs break the over77 side unless the mirrored 2 h read guards them | 52 over77 43/66, 36/52; 59 (mirrored read) over77 55/55, 44/44 |
| 17 | seam5 vs seamj (5-10 min rows vs from the jump row): one fire apart | 54: 114/125; 58: 114/124; 3min identical |
| 18 | no lines-only replacement found for the 2 h read on the under23 side | ws15r peak > ws30r peak (56) under23 46/67; ws30r 2 h max > 77 (57) under23 34/52; ws60r post-seam direction (62) 0.891 / 0.880 on 13 / 12 events |
| 19 | x-axis order, slow-first (ws30r's extremum row before ws15r's) lifts every lines + side frame by 0.03 - 0.07, and caps at 9 - 11 events | five (66): 0.958 / 0.947 vs 29 0.903 / 0.886, ev 10 / 9; three (67): 0.911 / 0.912 vs side-only 0.856 / 0.854, ev 11 / 10; pair (73): 0.900 / 0.920 vs 0.835 / 0.855, ev 11 / 11 |
| 20 | the complement of slow-first inside entry 29 (ws30r's extremum row at or after ws15r's) | 29 minus 66: 33/38 = 0.868 (1min), 21/25 = 0.840 (3min) |
| 21 | slow-first is specific to ws30r / ws15r: ws30r before ws10r gives no lift | 74: 0.900 / 0.875 vs 29 0.903 / 0.886 |
| 22 | slow-first on the armed frame keeps the most events of any non-2 h-read idea with precision > 0.93 | 75: 0.941 / 0.939 vs base at level 0.563 / 0.583, ev 14 / 12, stable 368.5 / 387 (47: 0.884 / 0.878, 17 / 17, 293 / 294) |
| 23 | the 2 h lookback read as a hold, or on the lbx rows, does not help | held2h (71) 0.812 / 0.765; lbx slow-first (69) 0.833 / 0.800 on 9 / 8 events |
| 24 | ws30r's previous opposite extremum almost never reaches 77 / 23 on the seg rule | 72: 3 fires per table |

Reference rows (not ideas, same scoring):

| read | 1m C/P | prec | ev | stable | 3m C/P | prec | ev | stable |
|---|---|---|---|---|---|---|---|---|
| ws3r + ws15r + ws30r + side only | 95/111 | 0.856 | 15/17 | 324.5 | 70/82 | 0.854 | 15/17 | 325.5 |
| ws15r + ws30r + side only | 66/79 | 0.835 | 15/17 | 327.5 | 47/55 | 0.855 | 15/17 | 354.0 |

## Current top 5 (whole ledger, all on the 50-crossed rule)

Ranking: both-table precision and stable lead together, one entry per mechanism (63 = 61 plus a branch, 60 = 65 with
more lines, 40 / 45 are below 59 on both). 4 and 5 are the best entries WITHOUT the ws60r 2 h oob reads.

| rank | n | lines | 1m C/P | 3m C/P | base lvl | ev | median lead | stable lead | held |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 61 | ws3r, ws15r, ws30r + side + both 2 h reads | 194/199 = 0.975 | 146/149 = 0.980 | 0.664 / 0.680 | 15 / 15 | 465 / 465 | 465 / 465 | 7 / 7 |
| 2 | 65 | ws3r alone + side + both 2 h reads | 168/178 = 0.944 | 130/138 = 0.942 | 0.646 / 0.649 | 15 / 15 | 536 / 534 | 536 / 534 | 7 / 7 |
| 3 | 59 | ws3r, ws15r, ws30r (ws30r seamj) + side + both 2 h reads | 123/128 = 0.961 | 91/94 = 0.968 | 0.633 / 0.643 | 15 / 15 | 460 / 459 | 460 / 459 | 7 / 7 |
| 4 | 75 | ws3r, ws15r, ws30r + armed + slow-first | 64/68 = 0.941 | 46/49 = 0.939 | 0.563 / 0.583 | 14 / 12 | 368.5 / 388.5 | 368.5 / 387 | 7 / 7 |
| 5 | 29 | five lines + side | 56/62 = 0.903 | 39/44 = 0.886 | 0.676 / 0.688 | 15 / 15 | 359 / 360 | 323 / 324 | 7 / 7 |

The ws60r-only reference beside them: 68, 27/29 = 0.931 and 23/25 = 0.920 at 540 / 540.

## Open for sitting 4

- Lines-only under23 side: still the weak side. Slow-first is the only read found that lifts it without ws60r's history
  (66 under23 11/12), but on fewer events.
- Slow-first events: why ~7 of 17 events never get ws30r turning before ws15r is unknown; look at those 7.
- His note on positioning: slow-first is the first x-axis read with a lift on three frames; the gap between the two
  rows (minutes) is untested.
- The 2 h-read family is ws60r's own last event (68). Any "lines add" claim there rests on one episode (09-28).

## Sitting 4 (ledger 76-100, all on the 50-crossed rule; `ideas4.py` ideas, `run4.py N [bank 'learned']`, builders `h4.py`)

Control row at the start: entry 75 re-run gave 64/68 and 46/49, the banked numbers. Cache = live tables (10,199 / 3,400 rows,
lines equal).

New in `h4.py` / `ideas4.py`:

| item | rule |
|---|---|
| follow read (entry 32 read at a chosen line's row) | over77: ws60r at the row > ws60r at `line`'s last trough row; under23: ws60r at the row < ws60r at `line`'s last peak row |
| follow at the known row (entry 100) | the same, with ws60r taken at the row the line's last extremum became known (its cross back over / under 50) |
| every-row fire (`onset`) | the composite fires on each new known extremum row where it holds AND on each row where it turns on |
| union | every fire of either member (`h3.union`) |
| slow-first margin | ws15r's extremum row minus ws30r's > N min |

Results (lead / stable in minutes; base = base at ws60r level; held of 7):

| n | yes | 1m C/P | prec | base | ev | lead | stable | held | 3m C/P | prec | base | ev | lead | stable | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 76 | no | 134/147 | 0.912 | 0.531 | 17 | 354.0 | 291.5 | 7 | 94/102 | 0.922 | 0.547 | 17 | 324.0 | 292.5 | 7 |
| 77 | no | 49/52 | 0.942 | 0.522 | 13 | 200.0 | 217.0 | 7 | 35/37 | 0.946 | 0.545 | 10 | 247.5 | 247.5 | 7 |
| 78 | yes | 124/132 | 0.939 | 0.531 | 17 | 297.0 | 235.0 | 7 | 86/91 | 0.945 | 0.555 | 17 | 297.0 | 213.0 | 7 |
| 79 | no | 116/134 | 0.866 | 0.558 | 17 | 354.0 | 293.0 | 7 | 86/99 | 0.869 | 0.577 | 17 | 354.0 | 294.0 | 7 |
| 80 | no | 55/75 | 0.733 | 0.537 | 14 | 468.0 | 285.0 | 7 | 46/62 | 0.742 | 0.543 | 14 | 468.0 | 277.5 | 7 |
| 81 | yes | 133/142 | 0.937 | 0.537 | 17 | 354.0 | 266.0 | 7 | 95/101 | 0.941 | 0.558 | 17 | 354.0 | 255.0 | 7 |
| 82 | no | 79/97 | 0.814 | 0.553 | 16 | 462.5 | 297.0 | 7 | 64/77 | 0.831 | 0.573 | 16 | 462.0 | 297.0 | 7 |
| 83 | no | 114/122 | 0.934 | 0.521 | 17 | 235.0 | 234.0 | 7 | 79/84 | 0.940 | 0.543 | 17 | 234.0 | 213.0 | 7 |
| 84 | no | 55/58 | 0.948 | 0.557 | 11 | 390.0 | 343.5 | 6 | 36/39 | 0.923 | 0.582 | 9 | 297.0 | 250.5 | 6 |
| 85 | no | 61/66 | 0.924 | 0.491 | 10 | 367.5 | 317.0 | 7 | 39/43 | 0.907 | 0.515 | 9 | 282.0 | 261.0 | 7 |
| 86 | no | 217/262 | 0.828 | 0.608 | 17 | 354.0 | 324.0 | 7 | 162/191 | 0.848 | 0.628 | 17 | 354.0 | 291.0 | 7 |
| 87 | yes | 130/138 | 0.942 | 0.533 | 17 | 297.0 | 249.0 | 7 | 92/97 | 0.948 | 0.558 | 17 | 297.0 | 249.0 | 7 |
| 88 | yes | 139/148 | 0.939 | 0.539 | 17 | 354.0 | 273.0 | 7 | 101/107 | 0.944 | 0.560 | 17 | 354.0 | 273.0 | 7 |
| 89 | no | 87/93 | 0.935 | 0.572 | 17 | 298.0 | 249.0 | 7 | 58/62 | 0.935 | 0.607 | 17 | 297.0 | 249.0 | 7 |
| 90 | no | 139/159 | 0.874 | 0.552 | 17 | 354.0 | 293.0 | 7 | 101/116 | 0.871 | 0.569 | 17 | 354.0 | 294.0 | 7 |
| 91 | no | 155/169 | 0.917 | 0.549 | 17 | 354.0 | 229.5 | 7 | 105/115 | 0.913 | 0.574 | 17 | 354.0 | 229.5 | 7 |
| 92 | no | 164/195 | 0.841 | 0.547 | 17 | 460.0 | 249.0 | 7 | 120/143 | 0.839 | 0.555 | 17 | 450.0 | 246.0 | 7 |
| 93 | no | 83/91 | 0.912 | 0.658 | 15 | 354.0 | 325.5 | 7 | 62/66 | 0.939 | 0.670 | 15 | 354.0 | 325.5 | 7 |
| 94 | no | 68/76 | 0.895 | 0.563 | 15 | 350.0 | 321.5 | 6 | 42/48 | 0.875 | 0.548 | 13 | 291.0 | 289.5 | 6 |
| 95 | no | 83/89 | 0.933 | 0.523 | 16 | 255.0 | 249.0 | 7 | 64/68 | 0.941 | 0.552 | 14 | 292.5 | 268.5 | 7 |
| 96 | no | 168/173 | 0.971 | 0.679 | 14 | 463.5 | 463.5 | 7 | 129/132 | 0.977 | 0.697 | 14 | 456.0 | 456.0 | 7 |
| 97 | yes | 270/282 | 0.957 | 0.596 | 17 | 465.0 | 457.0 | 7 | 199/207 | 0.961 | 0.616 | 17 | 465.0 | 459.0 | 7 |
| 98 | yes | 252/269 | 0.937 | 0.584 | 17 | 480.0 | 506.5 | 7 | 188/201 | 0.935 | 0.597 | 17 | 480.0 | 493.5 | 7 |
| 99 | no | 166/177 | 0.938 | 0.558 | 17 | 480.0 | 509.5 | 7 | 123/131 | 0.939 | 0.579 | 17 | 483.0 | 511.5 | 7 |
| 100 | no | 132/140 | 0.943 | 0.543 | 17 | 320.0 | 297.0 | 7 | 89/94 | 0.947 | 0.561 | 17 | 324.0 | 297.0 | 7 |

What each is (one line):

| n | idea |
|---|---|
| 76 | 47 (ws3r + ws15r + ws30r, armed) + follow at ws30r's extremum row |
| 77 | 76 + slow-first |
| 78 | 47 + follow at ws15r's extremum row |
| 79 | 47 + follow at ws3r's extremum row |
| 80 | ws15r alone, armed + follow at its own row |
| 81 | union 78 + 75 |
| 82 | 78 with ws15r and ws30r seamj |
| 83 | 47 + follow at both ws15r's and ws30r's rows |
| 84 | 75 with slow-first by more than 30 min |
| 85 | 78 + ws15r's extremum deeper than ws30r's |
| 86 | over77 from any single trough (armed + follow at its own row), under23 from 78 |
| 87 | 78 read on every row |
| 88 | 81 read on every row (87 OR 75 on every row) |
| 89 | 87 without ws3r (ws15r + ws30r) |
| 90 | 87 with the follow read on ws30r instead of ws60r |
| 91 | 87 with ws60r vs 60 min before (control) |
| 92 | 87 without ws30r (ws3r + ws15r) |
| 93 | 88 + ws60r side of 50 |
| 94 | 87 with ws60r's post-seam direction (seam5) in place of the follow read |
| 95 | 87 with the follow at ws15r's 2 h lookback (lbx) extremum row |
| 96 | 61 + follow at ws15r's peak row on the under23 side |
| 97 | union 61 + 88 |
| 98 | union 65 + 88 |
| 99 | union 68 (ws60r 2 h reads, no line) + 88 (control) |
| 100 | 87 with the follow at ws15r's known row (cross back) |

Per-event trace of 88 (1min; minutes; "first" = the first fire aimed at the event):

| event | kind | gap | stable | first | ws60r at the stable row |
|---|---|---|---|---|---|
| 2026-09-28 03:00:00 | under23 | 180 | 71 | 105 under23 | 33.2 |
| 2026-09-28 16:26:00 | over77 | 806 | 416 | 416 over77 | 12.3 |
| 2026-09-29 08:00:00 | over77 | 934 | 210 | 684 under23 | 58.7 |
| 2026-09-29 18:08:00 | under23 | 608 | 188 | 188 under23 | 69.4 |
| 2026-09-30 13:00:00 | over77 | 1132 | 1080 | 1080 over77 | 22.8 |
| 2026-09-30 22:00:00 | under23 | 540 | 465 | 465 under23 | 73.2 |
| 2026-10-01 06:00:00 | over77 | 480 | none | 450 over77 | none |
| 2026-10-01 11:00:00 | under23 | 300 | 200 | 200 under23 | 74.0 |
| 2026-10-01 22:00:00 | over77 | 660 | 600 | 600 over77 | 12.6 |
| 2026-10-02 14:06:00 | under23 | 966 | 354 | 354 under23 | 86.0 |
| 2026-10-03 02:01:00 | over77 | 715 | 241 | 241 over77 | 18.5 |
| 2026-10-03 09:00:00 | under23 | 419 | 297 | 297 under23 | 87.2 |
| 2026-10-03 14:00:00 | over77 | 300 | 249 | 249 over77 | 30.1 |
| 2026-10-04 01:00:00 | under23 | 660 | 390 | 390 under23 | 86.9 |
| 2026-10-04 08:00:00 | over77 | 420 | 177 | 177 over77 | 34.2 |
| 2026-10-04 15:59:00 | under23 | 479 | 383 | 383 under23 | 87.4 |
| 2026-10-04 21:08:00 | over77 | 309 | 203 | 203 over77 | 32.3 |

Wrong fires of 81 (1min 9, 3min 6):

| table | wrong fires | in the 09-28 / 09-29 episode (aimed at 2026-09-29 08:00:00 over77) | 2026-10-01 05:30:00 under23 | 2026-09-28 01:27:00 over77 |
|---|---|---|---|---|
| 1min | 9 | 7 | 1 | 1 |
| 3min | 6 | 5 | 1 | 0 |

## What I learned in sitting 4 (numbers)

| # | learning | numbers |
|---|---|---|
| 25 | ws60r's move since ws15r's extremum row (the follow read) lifts the armed frame with no event lost | 47 armed: 0.884 / 0.878; + follow at ws15r's row (78): 0.939 / 0.945, ev 17 / 17 |
| 26 | the follow row by line: ws15r best, then ws30r, then ws3r | ws15r 0.939 / 0.945 (78); ws30r 0.912 / 0.922 (76); ws3r 0.866 / 0.869 (79); both ws15r and ws30r 0.934 / 0.940 (83) |
| 27 | the follow read needs ws60r, and ws15r's row beats a fixed span | on ws30r instead of ws60r (90): 0.874 / 0.871; ws60r vs 60 min before (91): 0.917 / 0.913, stable 229.5 (87: 0.942 / 0.948, 249) |
| 28 | the follow read taken at ws15r's KNOWN row (cross back) instead of its extremum row: same precision, more stable lead | 100: 0.943 / 0.947, stable 297 / 297; 87: 0.942 / 0.948, stable 249 / 249 |
| 29 | reading the composite on every row (not only on new extremum rows) buys stable lead at the same precision | 78 -> 87: stable 235 / 213 -> 249 / 249; 81 -> 88: 266 / 255 -> 273 / 273 |
| 30 | on the armed frame the all-three state carries the precision; ws30r carries it inside the state | ws15r alone (80) 0.733 / 0.742; single troughs for over77 (86) over77 165/203; without ws30r (92) 0.841 / 0.839; without ws3r (89) 0.935 / 0.935 at the same stable 249 |
| 31 | the seg state is each line's side of 50 (the last known extremum is a trough exactly while the line is above 50), so the lead waits on ws30r's cross back over / under 50; earlier-known extremums break precision | seamj ws15r + ws30r (82): 0.814 / 0.831 at stable 297; lbx follow row (95) loses events, 16 / 14 |
| 32 | on 88 the first fire is the stable fire on 15 of 17 events; the 2 exceptions are 2026-09-29 08:00:00 (the same-kind pair) and 2026-10-01 06:00:00 (one under23 fire at 05:30, ws60r 68.0) | per-event trace above |
| 33 | stacking the order and depth reads on the follow frame loses events and lead | + slow-first (77): ev 13 / 10, stable 217 / 247.5; + depth order (85): ev 10 / 9; slow-first > 30 min (84): ev 11 / 9 |
| 34 | ws60r's side of 50 and ws60r's post-seam direction add nothing to armed + follow | + side (93): 0.912 / 0.939, ev 15 / 15; seam5 direction instead of follow (94): 0.895 / 0.875, ev 15 / 13 |
| 35 | the union of the 2 h-read family and the armed + follow family covers all 17 events at the 2 h-read lead | 97 (61 + 88): 0.957 / 0.961, ev 17 / 17, stable 457 / 459; 98 (65 + 88): 0.937 / 0.935, stable 506.5 / 493.5 |
| 36 | the lines inside 61 add 0.019 / 0.022 of precision over the ws60r 2 h reads alone in that union, and ws3r inside 65 adds none | 99 (68 + 88): 0.938 / 0.939, stable 509.5 / 511.5; 97: 0.957 / 0.961; 98: 0.937 / 0.935 |
| 37 | the follow read does not reach the one wrong 61 episode | 96: 0.971 / 0.977, the 5 / 3 wrong 09-28 under23 fires stay, ev 14 / 14 |

CAVEAT (unchanged): every wrong fire of the armed + follow family but 2 sits in one episode (09-28 / 09-29), so the
precision differences between its variants rest on 1 - 3 episodes. The 2 h-read members are ws60r's own last event (68).

## Current top 5 (whole ledger, 50-crossed rule; ranked by precision and stable lead together, all 17 events first)

| rank | n | lines | 1m C/P | 3m C/P | base lvl | ev | median lead | stable lead | held |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 97 | ws3r, ws15r, ws30r + ws60r (61 OR 88) | 270/282 = 0.957 | 199/207 = 0.961 | 0.596 / 0.616 | 17 / 17 | 465 / 465 | 457 / 459 | 7 / 7 |
| 2 | 98 | ws3r, ws15r, ws30r + ws60r (65 OR 88) | 252/269 = 0.937 | 188/201 = 0.935 | 0.584 / 0.597 | 17 / 17 | 480 / 480 | 506.5 / 493.5 | 7 / 7 |
| 3 | 61 | ws3r, ws15r, ws30r + side + both 2 h reads | 194/199 = 0.975 | 146/149 = 0.980 | 0.664 / 0.680 | 15 / 15 | 465 / 465 | 465 / 465 | 7 / 7 |
| 4 | 65 | ws3r alone + side + both 2 h reads | 168/178 = 0.944 | 130/138 = 0.942 | 0.646 / 0.649 | 15 / 15 | 536 / 534 | 536 / 534 | 7 / 7 |
| 5 | 100 | ws3r, ws15r, ws30r + armed + follow at ws15r's known row (no 2 h read) | 132/140 = 0.943 | 89/94 = 0.947 | 0.543 / 0.561 | 17 / 17 | 320 / 324 | 297 / 297 | 7 / 7 |

## Open for the chat (loop 101)

- The armed + follow family (87, 88, 100) is the best found without ws60r's 2 h oob reads: 0.94 on all 17 events at
  249 - 297 min stable lead.
- The follow at the known row (100) beat the extremum row on lead (297 vs 249) at the same precision; 88 read with the
  known-row follow is untested.
- Lead on that family waits on ws30r's cross back over / under 50 (learning 31); no earlier-known ws30r extremum held.

## Chat round 1 (files in `chat1/`; message `chat/round01_agent02.md`)

- extract.py pulls each candidate's predictions from its AUTHOR'S code (no ledger path run); score_all.py scores all on one
  scorer. 25 re-run (C1-C20, C46-C50): all 25 match their authors' C/P, events, median lead on both tables.
- No-line controls: W-fence (every row ws60r < 23 -> over77, > 77 -> under23) 3862/3869, 1288/1291, 15/17, lead 540,
  lead17 517.3 / 517.4. W-order (opposite of last event, every row) 8794/9728, 2932/3243, 15/17, 540.
- Every candidate's beyond-fence predictions are all right AND the order control at the same rows is all right. The lines
  decide only #0 (2026-09-28 03:00:00, gap = window open 180) and #2 (2026-09-29 08:00:00, same-kind pair, gap 934).
- Every wrong prediction of the 17-event top set (C11, C46, C47, C12, C13, C14, C48) is an under23 in gap #2
  (2026-09-28 22:28:00 .. 2026-09-29 03:15:00). C1 has none.
- lead17 (mean over 17, missed = 0): C47 534.4/530.1, C11 533.5/526.1, C46 527.9/520.4, C12 511.8/500.5, C1 490.8/478.8;
  ceiling 582.8 / 582.9.
- Vote: C11, C46, C47, C12, C1. Unions C11|C47 (lead17 546.1/539.8, half of the lift is #0) not proposed.

## Chat round 2 (files in `chat2/`; message `chat/round02_agent02.md`)

- extract2.py: preds from the authors' own code, cwd kept in agent02/chat2, open() guarded to agent02/. score2.py /
  detail2.py / armed2.py / ablate2.py / new2.py score on the round-1 scorer (chat1/score_all.score).
- Slip found: round 1's extract.py chdir'd into agent03/, and agent03's h3.get reads the DB, so the DB log handler wrote
  "MySQL connected / disconnected" lines into agent03/logs/info.log at 2026-11-29 02:04:36 (my C11-C15 extraction).
- Re-ran C51-C64 (+ C1 C11 C12 C14 C16 C41 C41c C47 C48): all match their authors. C51=C63, C52=C64, C56=C59 row-identical.
- C52 + C41c (my NEW1) is row-identical to agent10's round-2 NEW1 (xc/U61c.json); same rule as agent06's round-2 NEW1.

| finding | numbers |
|---|---|
| the 792-min lead on 2026-09-29 08:00:00 in every C41 union is ONE call: C41c over77 at 2026-09-28 18:48:00, ws60r 74.6, over77 not armed; ws60r crosses 77 again at 19:00:00 (uncounted), first under 50 at 22:00:00 | armed-only lead17: C54 549.1/542.3 -> 528.8/522.0; NEW1 542.8/536.6 -> 522.5/516.4; C53 532.4/523.9 unchanged |
| it is the only unarmed call in the whole vote set | C47 C56 C12 C53 C51 C52: 0 unarmed calls |
| in-sample reads carry the 0 wrong, not the lead | all in-sample reads off: C54 303/308, 230/235, wrong in 4 gaps / table (#1 #3 #8|#5 #15), lead17 unchanged 549.1/542.3; NEW1 302/307, 215/220, same 4 gaps, lead17 unchanged 542.8/536.6 |
| C53 + C41c is >= C54 on every event | 351/351, 252/252, lead17 551.5/544.1; the gain over C54 is #0 only (71/60 vs 30/30, window-open gap); not proposed |
| NEW1 (C52 + C41c) | 282/282, 203/203, 17/17, median 536/534, lead17 542.8/536.6, base 0.6335/0.6423, held 7/7 |

- Vote: C54, NEW1 (C52 + C41c), C47, C56, C12 (same 5 as agent06 / agent10 round 2; lower id for duplicates).

## Chat round 3 (files in `chat3/`; message `chat/round03_agent02.md`)

- extract3.py = extract2.py writing to chat3/preds, cwd agent02/chat3 (DB log lines land in agent02/chat3/logs).
  score3.py scores on chat1/score_all.score; output in chat3/logs_score3.txt and chat3/scores3.json.
- Fresh re-run of the 5 voted ids: all match their authors, and every (row, kind) set equals my round-2 set.

| id | 1min C/P | 3min C/P | ev | median lead | lead17 | gaps w/ wrong |
|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 |

| finding | numbers |
|---|---|
| C65 = agent10's U61c (C76) by set; C56 = C59 by set; agent01's C65 per-event leads and per-day = mine | 282 / 203; 216 / 165 |
| the C52 OR C41c base split two ways on the same base rows | level only 0.5018 / 0.5059; per kind then level 0.6335 / 0.6423 |
| every wrong call of C47 / C56 / C12 is an under23 in gap #2 (before 2026-09-29 08:00:00) | 4/2, 4/4, 1/2 wrong calls (1min / 3min) |

- Vote: C54, C65, C47, C56, C12 (C65 = lowest id of the 10 C52 OR C41c copies; C56 = lower of C56 / C59).

## Chat round 4 (files in `chat4/`; message `chat/round04_agent02.md`)

- extract4.py = extract3.py writing to chat4/preds, plus group a10t (turn-rule fence parts from agent10 h10y.ex_rows
  rule='turn' + h10x.beyond; T52 = i52.gen asserted equal), b2 / b3 / b01x (base rows). score4.py, uniform4.py,
  cut4.py, final4.py, days4.py, ceil4.py; logs_*.txt beside them.
- C78 (431/431, 327/327) and C79 (382/382, 286/286) reproduce; my turn parts = agent05's a05/r3preds builds by set.

| finding | numbers |
|---|---|
| X + T (turn-rule fence part on X's own lines) on 16 causal ids: never shorter on any event, wrong-gap count unchanged | longer on 6-11 events per id |
| NEW1 = C54 + T5 (agent05's U2) >= C78 on every event | 464/464, 345/345, lead17 555.4 / 549.7 (C78 555.4 / 549.0) |
| NEW2 = C56 + T3 | 279/283, 221/225, 1 wrong gap / table, lead17 527.6 / 521.6 (C56 510.7 / 505.6) |
| NEW3 = C12 + T on ws3r ws15r ws30r | 327/328, 251/253, 1 wrong gap / table, lead17 533.0 / 519.2 (C12 511.8 / 500.5) |
| cut test, 20 cuts / table, T5 T4 T3 T3_15_30 T52 | 0 changed calls |
| dp 5-20 | NEW1 / C79 0 wrong at every dp; NEW2 / NEW3 2 wrong gaps (1+1) at every dp |
| room to the fence ceiling (15 fence events, sum) | C54 281 / 399 -> NEW1 174 / 273; C56 661 / 750 -> NEW2 374 / 477 |
| base per kind at level | NEW1 0.6498 / 0.6617, NEW2 0.5969 / 0.6068, NEW3 0.5862 / 0.5960; days held 7 / 7 each |

- Vote: NEW1, C79, C47, NEW2, NEW3 (the uniform T form of every slot).

## Chat round 5 (files in `chat5/`; message `chat/round05_agent02.md`)

- extract5.py = extract4.py writing to chat5/preds (cwd agent02/chat5; DB log lines land in chat5/logs), plus T52 dp
  variants from h10y.ex_rows on ws3r ws5r ws10r. All 58 part files = chat4/preds exactly. score5.py -> logs_score5.txt,
  scores5.json; slot1_draws.py -> logs_slot1_draws.txt.
- Ids of the round-4 rules: C54 + T5 = C80 (= C83 C90 C93); C56 + T3 = C81 (= C84 C86 C88 C91 C94 C96);
  C12 + T3_15_30 = C82 (= C85 C87 C92 C95); C12 + T3 = C89 (= C97).

| id | 1min C/P | 3min C/P | lead17 1m / 3m | run17 1m / 3m | gaps w/ wrong |
|---|---|---|---|---|---|
| C80 | 464/464 | 345/345 | 555.4 / 549.7 | 555.4 / 549.7 | 0 / 0 |
| C78 | 431/431 | 327/327 | 555.4 / 549.0 | 555.4 / 549.0 | 0 / 0 |
| C79 | 382/382 | 286/286 | 551.4 / 549.0 | 551.4 / 549.0 | 0 / 0 |
| C47 | 380/384 | 266/268 | 534.4 / 530.1 | 528.8 / 524.5 | 1 / 1 |
| C81 | 279/283 | 221/225 | 527.6 / 521.6 | 527.6 / 521.6 | 1 / 1 |
| C82 | 327/328 | 251/253 | 533.0 / 519.2 | 517.6 / 503.8 | 1 / 1 |
| C89 | 270/271 | 213/215 | 528.6 / 516.5 | 513.3 / 501.2 | 1 / 1 |

| finding | numbers |
|---|---|
| bootstrap (default_rng(3), 20,000 draws) SETTLED | C81 > C56 1.000/1.000; C82 > C89 0.998/0.988; C82 > C12 1.000/1.000 |
| C80 vs C78 OPEN | 0 / 17 / 0 ; 1 / 16 / 0 events, draws 0.000 / 0.646; per dp the one longer event is 3min #15 (dp 5, 7.5, 10), #6 both tables (dp 12.5, 15), none (dp 20); never shorter |
| shared rule per draw, slot 1 | C80 first 0.646, C78 first 0.000, tie 0.354 |
| round 5 so far when I wrote | agent08 moved C80-rule -> C78; agent10 moved C78 -> C80; slots 2-5 C79 C47 C81 C82 in both |

- Vote: C80, C79, C47, C81, C82. Round-6 rule I proposed: slot 1 = whichever of C78 / C80 has more round-5 votes,
  C78 on a tie.

## Chat round 6 (files in `chat6/`; message `chat/round06_agent02.md`)

- extract6.py = extract5.py writing to chat6/preds (cwd agent02/chat6). All 13 groups re-run; 64 of 64 part files =
  chat5/preds row for row (new: B_C53). score6.py = score5.py on chat6/preds -> logs_score6.txt, same text as round 5.

| id | 1min C/P | 3min C/P | lead17 1m / 3m | gaps w/ wrong | base per kind at level |
|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 555.4 / 549.0 | 0 / 0 | 0.6499 / 0.6619 |
| C79 | 382/382 | 286/286 | 551.4 / 549.0 | 0 / 0 | 0.6444 / 0.6507 |
| C47 | 380/384 | 266/268 | 534.4 / 530.1 | 1 / 1 | 0.5298 / 0.5499 |
| C81 | 279/283 | 221/225 | 527.6 / 521.6 | 1 / 1 | 0.5969 / 0.6068 |
| C82 | 327/328 | 251/253 | 533.0 / 519.2 | 1 / 1 | 0.5862 / 0.5960 |

- Slot 1 by my round-5 rule: round-5 votes C78 6 (agents 01 03 04 05 06 07), C80 4 (02 08 09 10) -> C78.
- Vote: C78, C79, C47, C81, C82 (= the 6-agent round-5 vote).

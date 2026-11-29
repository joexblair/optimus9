# agent06 notes

# SITTING 1 (ledger entries 1-25, scored on EVERY cross: 72 / 56 events - the rule before HIS 1129 change)

## How I score (fixed for every entry unless the entry says otherwise)

| item | rule |
|---|---|
| prediction | (row T where the extremum is KNOWN, side). trough -> over77, peak -> under23 |
| correct | the first ws60r-to-oob strictly after row T is the predicted kind (the prediction lasts until the next event) |
| unresolved | no event after T (end of tape): not counted |
| event predicted | at least 1 correct prediction points to it; lead = event ts_utc minus the EARLIEST correct prediction's ts_utc |
| fresh event | ws60r crossed 50 between the previous event and this one: 17 of 72 (1min), 17 of 56 (3min) |
| base | the same line's E1 extrema, no condition |
| day held | that day's precision > that day's base precision |
| STD yes_if | both tables: precision >= base + 0.10, predictions >= 20, held >= 5 of 7 days |

| extremum rule | text |
|---|---|
| E1 | at a cross over 50 at row b, the trough = min of the line over [b-2h, b]; at a cross under 50, the peak = max over [b-2h, b]; known at b; a new extremum only if it sits on a different row from the previous one of that kind |
| E2(delta) | after a cross under 50, trough = min over the 2 h lookback inside that under-50 stretch; known at the first row >= min + delta; one per stretch; peaks mirror |
| ws60r level guard | a trough counts only while ws60r <= 77 at T; a peak only while ws60r >= 23 at T |

Code: `h6.py` (load from cache_*.npz, extrema, score), `ideas.py` (one function per entry; `python3 ideas.py N`).

## Orientation (not ledger entries)

| line | E1 base 1min | E1 base 3min |
|---|---|---|
| ws3r | 0.514 (n 210) | 0.522 (n 207) |
| ws5r | 0.476 (n 189) | 0.482 (n 170) |
| ws10r | 0.547 (n 139) | 0.508 (n 124) |
| ws15r | 0.529 (n 104) | 0.510 (n 98) |
| ws30r | 0.489 (n 92) | 0.507 (n 75) |

| fact | 1min | 3min |
|---|---|---|
| events (over77 / under23) | 72 (31 / 41) | 56 (24 / 32) |
| events after a ws60r 50-cross (fresh) | 17 | 17 |
| median gap between events, min | 23 | 60 |
| median ws60r 50-cross -> fresh event, min | 126 | 126 |
| ws60r big moves at minute | :00 (mean abs diff 7.41 vs ~0.8 other minutes) | - |

## Ledger (from ledger.jsonl)

| n | result | lines | 1min c/n=prec | base | ev | lead | fresh (lead) | held | 3min c/n=prec | base | ev | lead | fresh (lead) | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | no | ws30r | 26/43=0.605 | 0.489 | 19/72 | 29.0 | 6/17 (155.5) | 2 | 16/33=0.485 | 0.507 | 15/56 | 27.0 | 6/17 (123.0) | 1 |
| 2 | no | ws30r+ws60r | 30/38=0.789 | 0.489 | 20/72 | 27.5 | 5/17 (111.0) | 5 | 20/30=0.667 | 0.507 | 16/56 | 43.5 | 5/17 (60.0) | 4 |
| 3 | yes | ws15r+ws30r | 34/47=0.723 | 0.529 | 24/72 | 82.0 | 11/17 (105.0) | 6 | 30/44=0.682 | 0.510 | 23/56 | 78.0 | 10/17 (154.5) | 5 |
| 4 | yes | ws10r+ws30r | 47/65=0.723 | 0.547 | 25/72 | 124.0 | 16/17 (254.0) | 5 | 36/53=0.679 | 0.508 | 22/56 | 136.5 | 15/17 (270.0) | 5 |
| 5 | no | ws5r+ws30r | 57/97=0.588 | 0.476 | 31/72 | 130.0 | 17/17 (190.0) | 4 | 52/87=0.598 | 0.482 | 30/56 | 133.5 | 17/17 (252.0) | 5 |
| 6 | no | ws10r+ws30r | 18/23=0.783 | 0.547 | 10/72 | 204.0 | 8/17 (238.0) | 4 | 14/18=0.778 | 0.508 | 10/56 | 202.5 | 8/17 (253.5) | 5 |
| 7 | yes | ws10r+ws30r | 32/51=0.627 | 0.481 | 22/72 | 120.0 | 14/17 (202.5) | 5 | 31/49=0.633 | 0.481 | 21/56 | 135.0 | 14/17 (247.5) | 5 |
| 8 | no | ws10r+ws60r | 48/70=0.686 | 0.547 | 28/72 | 56.5 | 15/17 (56.0) | 5 | 36/62=0.581 | 0.508 | 25/56 | 57.0 | 14/17 (52.5) | 5 |
| 9 | yes | ws10r+ws15r+ws30r | 30/37=0.811 | 0.547 | 16/72 | 204.0 | 13/17 (238.0) | 7 | 20/27=0.741 | 0.508 | 13/56 | 270.0 | 11/17 (270.0) | 7 |
| 10 | yes | ws5r+ws10r+ws15r+ws30r | 21/34=0.618 | 0.476 | 13/72 | 165.0 | 11/17 (165.0) | 5 | 19/28=0.679 | 0.482 | 14/56 | 162.0 | 11/17 (165.0) | 7 |
| 11 | yes | ws10r+ws15r | 33/49=0.673 | 0.547 | 17/72 | 238.0 | 13/17 (270.0) | 6 | 22/35=0.629 | 0.508 | 14/56 | 270.0 | 12/17 (289.5) | 6 |
| 12 | no | ws10r+ws15r+ws30r | 19/23=0.826 | 0.547 | 11/72 | 170.0 | 10/17 (170.0) | 7 | 14/18=0.778 | 0.508 | 11/56 | 168.0 | 10/17 (219.0) | 7 |
| 13 | yes | ws10r+ws15r+ws30r | 25/32=0.781 | 0.547 | 10/72 | 315.5 | 8/17 (337.5) | 5 | 20/26=0.769 | 0.508 | 10/56 | 319.5 | 8/17 (327.0) | 5 |
| 14 | no | ws10r+ws30r | 30/39=0.769 | 0.547 | 12/72 | 274.0 | 9/17 (310.0) | 4 | 26/34=0.765 | 0.508 | 12/56 | 309.0 | 9/17 (309.0) | 6 |
| 15 | yes | ws10r+ws15r+ws30r | 39/57=0.684 | 0.547 | 16/72 | 278.0 | 11/17 (310.0) | 5 | 32/51=0.627 | 0.508 | 15/56 | 309.0 | 11/17 (309.0) | 6 |
| 16 | yes | ws10r+ws15r+ws30r | 43/55=0.782 | 0.547 | 19/72 | 270.0 | 14/17 (290.0) | 7 | 32/44=0.727 | 0.508 | 17/56 | 309.0 | 13/17 (309.0) | 7 |
| 17 | no | ws10r+ws15r+ws30r | 15/21=0.714 | 0.547 | 9/72 | 270.0 | 5/17 (398.0) | 4 | 8/14=0.571 | 0.508 | 7/56 | 270.0 | 4/17 (484.5) | 3 |
| 18 | no | ws10r+ws15r+ws30r | 11/14=0.786 | 0.547 | 7/72 | 321.0 | 5/17 (398.0) | 3 | 10/13=0.769 | 0.508 | 6/56 | 319.5 | 5/17 (309.0) | 3 |
| 19 | no | ws10r+ws15r+ws30r+ws60r | 38/46=0.826 | 0.547 | 17/72 | 270.0 | 14/17 (290.0) | 6 | 29/36=0.806 | 0.508 | 15/56 | 309.0 | 13/17 (309.0) | 7 |
| 20 | no | ws10r+ws30r | 50/89=0.562 | 0.547 | 23/72 | 207.0 | 14/17 (269.0) | 5 | 46/87=0.529 | 0.508 | 21/56 | 270.0 | 15/17 (309.0) | 3 |
| 21 | yes | ws5r+ws15r+ws30r+ws60r | 45/64=0.703 | 0.476 | 18/72 | 177.5 | 15/17 (190.0) | 6 | 42/55=0.764 | 0.482 | 18/56 | 220.5 | 15/17 (252.0) | 7 |
| 22 | yes | ws10r+ws15r+ws30r+ws60r | 25/31=0.806 | 0.547 | 10/72 | 315.5 | 8/17 (337.5) | 5 | 20/25=0.800 | 0.508 | 10/56 | 319.5 | 8/17 (327.0) | 5 |
| 23 | no | ws10r+ws15r+ws30r+ws60r | 25/28=0.893 | 0.547 | 14/72 | 204.0 | 13/17 (238.0) | 6 | 17/19=0.895 | 0.508 | 11/56 | 270.0 | 11/17 (270.0) | 7 |
| 24 | yes | ws15r+ws30r+ws60r | 30/41=0.732 | 0.529 | 19/72 | 105.0 | 14/17 (232.0) | 6 | 28/38=0.737 | 0.510 | 19/56 | 204.0 | 13/17 (261.0) | 7 |
| 25 | yes | ws10r+ws15r+ws30r+ws60r | 38/55=0.691 | 0.547 | 17/72 | 270.0 | 14/17 (290.0) | 6 | 30/43=0.698 | 0.508 | 15/56 | 309.0 | 13/17 (309.0) | 7 |

Totals: 25 entries, 13 yes.

## What I learned (numbers from the table above)

| # | finding | evidence |
|---|---|---|
| 1 | An extremum with no condition is a coin flip | E1 base 0.476-0.547 on every line, both tables |
| 2 | A ws10r E1 extremum on the 50-side of the slower lines works; the slower line chosen sets the lead | ws30r side (4): lead 124/136.5; ws15r side (11): 238/270; ws60r side (8): 56.5/57 |
| 3 | ws15r side + ws30r side together (9) | 0.811/0.741, held 7/7, lead 204/270 |
| 4 | Depth of ws15r's AND ws30r's latest same-kind extremum (trough <= 20 / peak >= 80) gives the longest lead (13) | lead 315.5/319.5; 0.781/0.769; but 09-30 and 10-01 have 0 predictions |
| 5 | The 50-side gate and the depth gate find different events; their union keeps precision (16) | 0.782/0.727, held 7/7, lead 270/309, fresh 14/17 and 13/17 |
| 6 | ws60r level guard (no trough while ws60r > 77, no peak while ws60r < 23) adds precision, no lead lost (19, 22, 23) | 16 -> 19: 0.782 -> 0.826 and 0.727 -> 0.806 |
| 7 | ws10r is the best predictor line; ws5r and ws15r reach more fresh events but with less lead | 21 (ws5r) lead 177.5/220.5; 24 (ws15r) lead 105/204; 19 (ws10r) lead 270/309 |
| 8 | ws10r's own depth does not separate inside idea 9 (12); E2 known-earlier did not buy lead (7) | 12: 0.826/0.778 at lower lead; 7: lead 120/135 vs 124/136.5 |
| 9 | x-axis positioning, as I tested it, is no better than base: bunching (17) and ordering (20) | 17: 0.714/0.571; 20: 0.562/0.529 |
| 10 | Wrong predictions in idea 16 (1min, 12 rows) are mostly ws60r already past the predicted threshold, or a peak/trough while ws60r sits on the far side | 10-03 19:50 peak while ws60r 92; 09-29 11:40 trough while ws60r 100 |

## Open, for the next sitting

| # | next idea |
|---|---|
| 1 | the ws10r extremum read at the ws15r / ws30r 50-cross row itself (earlier known rows) |
| 2 | depth thresholds 15/85 and 25/75 on the union + guard |
| 3 | other x-axis readings: the age of the ws30r 50-side at T; the rows between ws15r's and ws30r's 50-crosses |
| 4 | E1's "new extremum on a different row" rule drops a re-found 2 h minimum on fast lines (ws5r); test a reading without it |
| 5 | the 3 fresh events idea 19 misses: which ones, and what the lines show before them |


# SITTING 2 (ledger entries 26-50, HIS 1129 rules: 50-crossed events, base at ws60r's level)

## What changed (BRIEF READ FIRST, items 1-4)

| item | rule |
|---|---|
| events | `D.events(d)` 50-crossed: 17 per table (9 over77, 8 under23); every entry from 26 carries `events_rule: 50-crossed` |
| base | same extremum kind, no condition, split by side (trough / peak) AND ws60r above / below 50 at the known row, weighted by the idea's own cells (h6b, `D.base_at_level` per side) |
| item 4 (arrived 00:55, after entry 49) | the seam jump: *"the 5-10 minutes after a seam show the true intent of the line"*; `D.seam_in_row`, `D.minutes_since_seam`. Not used in 26-50 |

Code: `h6b.py` (new rules, windows, base at level, base at last event), `ideas2.py` (entries 26-50, `python3 ideas2.py N`),
`rescore.py` (entries 1-25 re-run on the new rules -> `rescore_1_25.json`, not ledger entries), `scan.py` (orientation scan).

## Windows (how long a prediction lasts; each entry states its own)

| window | rule |
|---|---|
| S1 | until the next ws60r-to-oob (sitting 1's rule) |
| S2 | until the predictor line's next opposite E1 extremum is known (the line crosses back through 50) |
| W60 | until ws60r's next cross against the prediction (trough: next cross under 50; peak: next cross over 50) |

Correct (S2, W60) = the first ws60r-to-oob after T is the predicted kind AND comes before the window's end row.
`base@lastev` (information only, not in any yes_if before 30): the same base split by side and the kind of the latest
ws60r-to-oob at T.

## The event sequence (measured)

| fact | 1min | 3min |
|---|---|---|
| kinds in order | UOOUOUOUOUOUOUOUO | UOOUOUOUOUOUOUOUO |
| next event is the opposite kind | 15 of 16 | 15 of 16 |
| the one same-kind pair | 09-28 16:26 O -> 09-29 08:00 O | 09-28 16:27 O -> 09-29 08:00 O |
| gaps between events, min | 300 .. 1132 | 300 .. 1131 |
| gaps where ws60r crossed 50 once | 10 of 16 | 10 of 16 |
| ws60r last 50-cross -> event, min | 68 .. 285 (median ~122) | 69 .. 285 |

| S1, ws10r E1 extrema | 1min | 3min |
|---|---|---|
| all | 70/138 | 61/123 |
| kind opposite to the latest event | 63/68 | 55/60 |
| kind same as the latest event | 6/69 | 5/62 |

Under S1 the latest event's kind sets the precision. W60 is the window where the lines decide timing.

## Entries 1-25 re-run on the new rules (S1 window; not ledger entries)

| n | 1min c/n=prec | base@lvl | base@lastev | ev | lead | held | 3min c/n=prec | base@lvl | base@lastev | ev | lead | held | STD yes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17/43=0.395 | 0.431 | 0.467 | 9/17 | 417.0 | 1 | 13/33=0.394 | 0.440 | 0.466 | 9/17 | 417.0 | 0 | no |
| 2 | 11/38=0.289 | 0.289 | 0.286 | 5/17 | 111.0 | 0 | 8/30=0.267 | 0.267 | 0.277 | 5/17 | 60.0 | 0 | no |
| 3 | 23/46=0.500 | 0.401 | 0.479 | 12/17 | 297.0 | 5 | 21/43=0.488 | 0.401 | 0.468 | 11/17 | 297.0 | 5 | no |
| 4 | 39/64=0.609 | 0.468 | 0.590 | 16/17 | 298.0 | 6 | 32/52=0.615 | 0.460 | 0.581 | 15/17 | 309.0 | 5 | yes |
| 5 | 52/97=0.536 | 0.445 | 0.507 | 17/17 | 301.0 | 7 | 45/87=0.517 | 0.436 | 0.494 | 17/17 | 300.0 | 7 | no |
| 6 | 20/22=0.909 | 0.550 | 0.850 | 10/17 | 295.0 | 4 | 15/17=0.882 | 0.535 | 0.810 | 10/17 | 294.0 | 4 | no |
| 7 | 29/51=0.569 | 0.436 | 0.554 | 14/17 | 312.5 | 6 | 27/49=0.551 | 0.430 | 0.537 | 14/17 | 310.5 | 6 | yes |
| 8 | 24/69=0.348 | 0.348 | 0.324 | 15/17 | 56.0 | 0 | 21/61=0.344 | 0.344 | 0.316 | 14/17 | 52.5 | 0 | no |
| 9 | 25/37=0.676 | 0.507 | 0.643 | 13/17 | 270.0 | 4 | 18/27=0.667 | 0.501 | 0.610 | 11/17 | 279.0 | 4 | no |
| 10 | 21/34=0.618 | 0.458 | 0.517 | 12/17 | 255.0 | 4 | 16/28=0.571 | 0.454 | 0.489 | 11/17 | 165.0 | 4 | no |
| 11 | 31/49=0.633 | 0.541 | 0.610 | 13/17 | 398.0 | 4 | 20/35=0.571 | 0.534 | 0.559 | 12/17 | 294.0 | 2 | no |
| 12 | 18/23=0.783 | 0.530 | 0.713 | 11/17 | 170.0 | 4 | 12/18=0.667 | 0.513 | 0.599 | 10/17 | 219.0 | 4 | no |
| 13 | 26/32=0.812 | 0.568 | 0.745 | 9/17 | 398.0 | 4 | 20/26=0.769 | 0.561 | 0.716 | 9/17 | 363.0 | 4 | no |
| 14 | 30/38=0.789 | 0.545 | 0.718 | 10/17 | 381.5 | 4 | 24/33=0.727 | 0.528 | 0.667 | 10/17 | 354.0 | 4 | no |
| 15 | 39/56=0.696 | 0.568 | 0.667 | 12/17 | 407.5 | 4 | 33/50=0.660 | 0.570 | 0.645 | 12/17 | 457.5 | 4 | no |
| 16 | 38/55=0.691 | 0.530 | 0.642 | 15/17 | 310.0 | 5 | 30/44=0.682 | 0.528 | 0.629 | 14/17 | 327.0 | 5 | yes |
| 17 | 8/21=0.381 | 0.458 | 0.419 | 7/17 | 402.0 | 1 | 5/14=0.357 | 0.454 | 0.384 | 4/17 | 484.5 | 0 | no |
| 18 | 10/14=0.714 | 0.572 | 0.611 | 5/17 | 575.0 | 2 | 9/13=0.692 | 0.568 | 0.633 | 5/17 | 309.0 | 2 | no |
| 19 | 38/46=0.826 | 0.564 | 0.748 | 15/17 | 310.0 | 6 | 30/36=0.833 | 0.568 | 0.749 | 14/17 | 327.0 | 6 | yes |
| 20 | 50/88=0.568 | 0.528 | 0.562 | 15/17 | 488.0 | 5 | 47/86=0.546 | 0.517 | 0.541 | 15/17 | 486.0 | 3 | no |
| 21 | 48/64=0.750 | 0.556 | 0.688 | 17/17 | 330.0 | 7 | 41/55=0.746 | 0.537 | 0.683 | 16/17 | 312.0 | 7 | yes |
| 22 | 26/31=0.839 | 0.577 | 0.769 | 9/17 | 398.0 | 4 | 20/25=0.800 | 0.571 | 0.744 | 9/17 | 363.0 | 4 | no |
| 23 | 25/28=0.893 | 0.556 | 0.815 | 13/17 | 270.0 | 6 | 18/19=0.947 | 0.565 | 0.830 | 11/17 | 279.0 | 6 | no |
| 24 | 29/40=0.725 | 0.443 | 0.638 | 15/17 | 376.0 | 7 | 26/37=0.703 | 0.439 | 0.624 | 14/17 | 337.5 | 6 | yes |
| 25 | 41/55=0.746 | 0.581 | 0.700 | 15/17 | 402.0 | 7 | 31/43=0.721 | 0.581 | 0.680 | 14/17 | 354.0 | 5 | yes |

## Ledger 26-50

| n | result | window | lines | 1min c/n=prec | base@lvl | base@lastev | ev | lead | held | 3min c/n=prec | base@lvl | base@lastev | ev | lead | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26 | yes | S1 | ws10r+ws60r | 63/68=0.926 | 0.581 | 0.926 | 15/17 | 488.0 | 6 | 55/60=0.917 | 0.563 | 0.917 | 15/17 | 486.0 | 6 |
| 27 | no | S2 | ws30r+ws60r | 10/51=0.196 | 0.156 | 0.196 | 8/17 | 285.5 | 3 | 10/44=0.227 | 0.168 | 0.227 | 9/17 | 270.0 | 4 |
| 28 | no | S2 | ws30r+ws60r | 7/25=0.280 | 0.162 | 0.199 | 6/17 | 317.0 | 2 | 6/21=0.286 | 0.172 | 0.233 | 6/17 | 316.5 | 2 |
| 29 | yes | W60 | ws10r+ws60r | 53/68=0.779 | 0.455 | 0.779 | 15/17 | 300.0 | 7 | 46/60=0.767 | 0.448 | 0.767 | 15/17 | 300.0 | 7 |
| 30 | no | W60 | ws10r+ws15r+ws30r+ws60r | 20/23=0.870 | 0.462 | 0.779 | 10/17 | 225.0 | 6 | 14/17=0.824 | 0.457 | 0.766 | 9/17 | 270.0 | 5 |
| 31 | yes | W60 | ws10r+ws30r+ws60r | 27/29=0.931 | 0.453 | 0.779 | 9/17 | 365.0 | 5 | 22/24=0.917 | 0.456 | 0.765 | 9/17 | 345.0 | 5 |
| 32 | yes | W60 | ws10r+ws15r+ws30r+ws60r | 32/37=0.865 | 0.457 | 0.779 | 12/17 | 295.0 | 7 | 26/31=0.839 | 0.454 | 0.765 | 12/17 | 294.0 | 7 |
| 33 | no | W60 | ws10r+ws15r+ws60r | 34/41=0.829 | 0.468 | 0.780 | 11/17 | 450.0 | 6 | 28/35=0.800 | 0.467 | 0.767 | 11/17 | 450.0 | 6 |
| 34 | yes | W60 | ws10r+ws15r+ws30r+ws60r | 23/25=0.920 | 0.456 | 0.781 | 8/17 | 381.5 | 5 | 18/20=0.900 | 0.462 | 0.767 | 8/17 | 354.0 | 5 |
| 35 | yes | W60 | ws3r+ws30r+ws60r | 41/47=0.872 | 0.469 | 0.764 | 9/17 | 363.0 | 6 | 44/49=0.898 | 0.456 | 0.765 | 10/17 | 343.5 | 6 |
| 36 | yes | W60 | ws10r+ws30r+ws60r | 27/38=0.711 | 0.435 | 0.597 | 9/17 | 365.0 | 5 | 23/33=0.697 | 0.435 | 0.560 | 10/17 | 327.0 | 5 |
| 37 | yes | W60 | ws10r+ws30r+ws60r | 36/42=0.857 | 0.467 | 0.778 | 11/17 | 365.0 | 7 | 29/35=0.829 | 0.463 | 0.764 | 11/17 | 345.0 | 6 |
| 38 | no | W60 | ws10r+ws30r+ws60r | 36/45=0.800 | 0.466 | 0.779 | 11/17 | 365.0 | 5 | 31/39=0.795 | 0.453 | 0.767 | 10/17 | 441.0 | 5 |
| 39 | yes | W60 | ws10r+ws60r | 46/55=0.836 | 0.449 | 0.779 | 15/17 | 300.0 | 7 | 41/50=0.820 | 0.446 | 0.766 | 15/17 | 300.0 | 7 |
| 40 | yes | W60 | ws10r+ws15r+ws30r+ws60r | 28/30=0.933 | 0.443 | 0.779 | 12/17 | 295.0 | 7 | 23/25=0.920 | 0.443 | 0.765 | 12/17 | 294.0 | 7 |
| 41 | yes | W60 | ws10r+ws15r+ws30r+ws60r | 29/42=0.691 | 0.410 | 0.560 | 13/17 | 280.0 | 7 | 24/39=0.615 | 0.402 | 0.499 | 13/17 | 279.0 | 6 |
| 42 | no | W60 | ws10r+ws15r+ws60r | 31/36=0.861 | 0.465 | 0.780 | 11/17 | 450.0 | 6 | 26/31=0.839 | 0.465 | 0.766 | 11/17 | 450.0 | 6 |
| 43 | no | W60 | ws10r+ws30r+ws60r | 49/62=0.790 | 0.464 | 0.779 | 14/17 | 332.5 | 7 | 44/57=0.772 | 0.454 | 0.766 | 14/17 | 331.5 | 7 |
| 44 | no | W60 | ws10r+ws15r+ws30r+ws60r | 22/26=0.846 | 0.430 | 0.732 | 11/17 | 295.0 | 7 | 20/24=0.833 | 0.436 | 0.721 | 10/17 | 325.5 | 6 |
| 45 | no | W60 | ws10r+ws15r+ws30r+ws60r | 37/43=0.861 | 0.460 | 0.779 | 13/17 | 365.0 | 7 | 32/38=0.842 | 0.458 | 0.766 | 13/17 | 363.0 | 7 |
| 46 | yes | W60 | ws10r+ws60r | 33/37=0.892 | 0.446 | 0.779 | 9/17 | 365.0 | 6 | 27/31=0.871 | 0.445 | 0.766 | 9/17 | 363.0 | 6 |
| 47 | no | W60 | ws10r+ws15r+ws30r+ws60r | 21/21=1.000 | 0.439 | 0.778 | 7/17 | 346.0 | 5 | 16/16=1.000 | 0.438 | 0.763 | 7/17 | 309.0 | 5 |
| 48 | no | W60 | ws10r+ws60r | 29/32=0.906 | 0.439 | 0.779 | 9/17 | 365.0 | 6 | 24/27=0.889 | 0.439 | 0.765 | 9/17 | 309.0 | 6 |
| 49 | yes | W60 | ws10r+ws15r+ws30r+ws60r | 32/34=0.941 | 0.425 | 0.780 | 15/17 | 238.0 | 7 | 27/29=0.931 | 0.421 | 0.766 | 15/17 | 237.0 | 7 |
| 50 | yes | S1 | ws10r+ws15r+ws30r+ws60r | 33/34=0.971 | 0.535 | 0.929 | 15/17 | 280.0 | 6 | 28/29=0.966 | 0.517 | 0.911 | 15/17 | 279.0 | 6 |

Totals: 50 entries, 27 yes (sitting 2: 14 of 25).

## What I learned in sitting 2 (numbers from the tables above)

| # | finding | evidence (1min / 3min) |
|---|---|---|
| 1 | The 17 events alternate 15 of 16; under S1 a ws10r extremum opposite to the latest event is right 0.926 / 0.917 with the longest lead | 26: 63/68, 55/60; lead 488 / 486 |
| 2 | The predictor line's own 50-side stretch (S2) is too short a window: most stretches end before ws60r reaches the oob | 27: 10/51=0.196, 10/44=0.227 |
| 3 | W60 (until ws60r crosses 50 against the prediction) with the alternation gate | 29: 53/68=0.779, 46/60=0.767, base 0.455 / 0.448, 15/15 events, lead 300 |
| 4 | Depth of ws30r's latest same-kind extremum (<= 20 / >= 80) separates the ws60r swings that reach the oob | 31: 27/29=0.931, 22/24=0.917, lead 365 / 345, 9 events; looser 25/75 (37): 0.857 / 0.829, 11 events |
| 5 | ws15r's depth gives the longest lead but less precision | 33: 0.829 / 0.800, lead 450 / 450; 42 (+quick): 0.861 / 0.839, lead 450 |
| 6 | x-axis, one line: the ws10r extremum <= 60 min before its 50-cross (quick return) keeps all 15 reachable events | 39: 46/55=0.836, 41/50=0.820, lead 300 |
| 7 | quick return + (ws15r/ws30r 50-side OR ws30r deep) | 40: 28/30=0.933, 23/25=0.920, 12 events, lead 295 / 294, held 7/7 |
| 8 | adding "ws60r crossed 50 >= 2 times since the latest event" to 40 reaches all 15 reachable events | 49: 32/34=0.941, 27/29=0.931, lead 238 / 237, held 7/7 |
| 9 | ws60r's own depth past the oob after the latest event (<= 10 / >= 90) removes the O->O pair's wrong peaks | 46: 0.892 / 0.871; 47 (with 40): 21/21, 16/16 but 7 events |
| 10 | Without the alternation gate the same lines lose 0.22-0.30 | 36: 0.711 / 0.697 vs 31; 41: 0.691 / 0.615 vs 40 |
| 11 | No gain: the order of the ws10r and ws30r extrema on the x axis (43), E2 known-earlier (44), the opposite extremum's shallowness (38) | 43: 0.790 / 0.772; 44: 0.846 / 0.833; 38: 0.800 / 0.795 |
| 12 | A faster predictor line adds predictions, not lead: the gate line's known row sets the lead | 35 (ws3r): 41/47, 44/49, lead 363 / 343.5 vs 31's 365 / 345 |

## Open, for sitting 3

| # | next idea |
|---|---|
| 1 | the seam jump (BRIEF item 4): read each line's direction 5-10 min after its own seam (`D.minutes_since_seam`) as a condition on 40 / 49 |
| 2 | 11 of 17 events pass the level on the ws60r 60-min seam bar: a prediction made just before an hh:00 seam with ws60r's previous bar close 67-76 / 24-38 |
| 3 | ws15r depth (lead 450) with the ws60r-depth gate (removes the O->O wrong) |
| 4 | 49's gates on ws3r / ws5r (more predictions) |
| 5 | the 10-01 misses: 2/6 on 46, gaps with many ws60r 50-crosses |

## Top 5 after sitting 2 (whole ledger, on the new rules)

Ranking rule: precision >= 0.90 on BOTH tables with >= 20 predictions on both, then ranked by the smaller median
lead of the two tables. Entries 1-25 were checked on their re-run (`rescore_1_25.json`); none reached 0.90 on both
(best: 23 at 0.893 / 0.947). Next after the 5: 49 (W60, 0.941 / 0.931, all 15 reachable events, lead 238 / 237).

| rank | n | window | lines | 1min c/n | base@lvl | ev | lead | held | 3min c/n | base@lvl | ev | lead | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26 | S1 | ws10r+ws60r | 63/68 | 0.581 | 15/17 | 488 | 6 | 55/60 | 0.563 | 15/17 | 486 | 6 |
| 2 | 34 | W60 | ws10r+ws15r+ws30r+ws60r | 23/25 | 0.456 | 8/17 | 381.5 | 5 | 18/20 | 0.462 | 8/17 | 354 | 5 |
| 3 | 31 | W60 | ws10r+ws30r+ws60r | 27/29 | 0.453 | 9/17 | 365 | 5 | 22/24 | 0.456 | 9/17 | 345 | 5 |
| 4 | 40 | W60 | ws10r+ws15r+ws30r+ws60r | 28/30 | 0.443 | 12/17 | 295 | 7 | 23/25 | 0.443 | 12/17 | 294 | 7 |
| 5 | 50 | S1 | ws10r+ws15r+ws30r+ws60r | 33/34 | 0.535 | 15/17 | 280 | 6 | 28/29 | 0.517 | 15/17 | 279 | 6 |


# SITTING 3 (ledger entries 51-75, HIS 1129 rules: 50-crossed events, base at ws60r's level)

## What I used (BRIEF READ FIRST item 4, the seam jump)

Control check at the start: my cached arrays (`cache_*.npz`) match `D.load` on all six lines and ts_ms, both tables
(1min 10,199 rows, 3min 3,400 rows); ideas 29 and 40 re-ran to their ledger numbers (53/68, 46/60; 28/30, 23/25).

| item | rule (h6c.py) |
|---|---|
| seam read | for a line: r0 = first row read after its own TF seam; pre = the row before r0; r10 = last row of that seam bar read <= 10 min after the seam (9.92 min on both tables for ws15r / ws30r / ws60r) |
| jump | x[r0] - x[pre], known at r0 |
| post-jump direction | x[r10] - x[r0], known at r10 |
| E-seam | after a cross under 50, at each own-TF seam with jump > 0: trough = min over the 2 h lookback inside the stretch, known at r0 when the min sits before r0 and on a new row; peaks mirror (cross over 50, jump < 0) |
| E-turn (control) | E-seam with every row in place of the seams (step > 0 at any row) |
| E-seam-post | E-seam with the post-jump direction (> 0 / < 0) in place of the jump, known at r10 |

Code: `h6c.py` (seam reads, E-seam, E-turn, E-seam-post), `ideas3.py` (entries 51-75, `python3 ideas3.py N`),
`add.py` (appends an idea block to ideas3.py).

## Orientation (not ledger entries)

| seam fact, in window | 1min ws15r | 1min ws30r | 1min ws60r | 3min ws60r |
|---|---|---|---|---|
| seams with a post read | 566 | 297 | 149 | 149 |
| post direction = rest-of-bar direction | 183 | 89 | 52 | 54 |
| post direction = jump direction | 236 | 134 | 75 | 77 |
| post direction = next seam's jump | 298 | 155 | 86 | 84 |
| median abs jump (r points) | 6.85 | 6.25 | 6.95 | 6.74 |
| median abs post (r points) | 2.19 | 1.62 | 1.12 | 1.12 |

| W60 lead ceiling (event minus ws60r's last cross against it, min), 1min | value |
|---|---|
| per event, in order | 130, 806, 278, 608, 1132, 323, 225, 89, 126, 966, 715, 419, 131, 660, 420, 479, 309 |

| idea 29's predictions split (1min) | correct / predictions |
|---|---|
| ws60r already on the predicted side of 50, jump agrees | 18/18 |
| ws60r on the far side, jump agrees, quick | 17/19 |
| ws60r on the far side, jump against, quick | 13/20 |
| ws60r on the far side, jump against, slow | 0/4 |

| ws30r predictor, alternation, W60 | 1min | 3min |
|---|---|---|
| E1 (known at the 50 re-cross) | 33/50=0.660, lead 374.5, 12 ev | 27/43=0.628, lead 376.5, 12 ev |
| E-seam (63) | 34/39=0.872, lead 529, 10 ev | 34/40=0.850, lead 529.5, 10 ev |

## Ledger 51-75 (built from ledger.jsonl)

| n | result | window | lines | 1min c/n=prec | base@lvl | base@lastev | ev | lead | held | 3min c/n=prec | base@lvl | base@lastev | ev | lead | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 | yes | W60 | ws10r+ws60r | 25/30=0.833 | 0.471 | 0.779 | 11/17 | 346.0 | 7 | 24/29=0.828 | 0.461 | 0.767 | 11/17 | 345.0 | 7 |
| 52 | yes | W60 | ws10r+ws60r | 40/44=0.909 | 0.424 | 0.780 | 15/17 | 270.0 | 7 | 33/38=0.868 | 0.422 | 0.767 | 15/17 | 300.0 | 7 |
| 53 | yes | W60 | ws10r+ws60r | 33/35=0.943 | 0.409 | 0.780 | 15/17 | 238.0 | 7 | 29/30=0.967 | 0.413 | 0.767 | 15/17 | 300.0 | 7 |
| 54 | no | W60 | ws10r+ws30r+ws60r | 24/31=0.774 | 0.499 | 0.779 | 10/17 | 458.5 | 6 | 23/30=0.767 | 0.483 | 0.766 | 11/17 | 393.0 | 6 |
| 55 | no | W60 | ws5r+ws60r | 37/44=0.841 | 0.458 | 0.745 | 14/17 | 282.0 | 7 | 32/40=0.800 | 0.438 | 0.747 | 14/17 | 262.5 | 7 |
| 56 | no | W60 | ws10r+ws60r | 19/19=1.000 | 0.384 | 0.780 | 13/17 | 124.0 | 6 | 14/14=1.000 | 0.360 | 0.766 | 12/17 | 82.5 | 6 |
| 57 | no | W60 | ws10r+ws15r+ws30r+ws60r | 26/28=0.929 | 0.398 | 0.781 | 15/17 | 180.0 | 7 | 22/23=0.957 | 0.404 | 0.767 | 15/17 | 180.0 | 7 |
| 58 | no | W60 | ws10r+ws60r | 104/118=0.881 | 0.419 | 0.779 | 15/17 | 300.0 | 7 | 93/106=0.877 | 0.419 | 0.767 | 15/17 | 300.0 | 7 |
| 59 | no | W60 | ws10r+ws30r+ws60r | 21/22=0.955 | 0.422 | 0.781 | 9/17 | 238.0 | 5 | 17/18=0.944 | 0.434 | 0.767 | 9/17 | 327.0 | 5 |
| 60 | no | W60 | ws10r+ws15r+ws60r | 24/25=0.960 | 0.428 | 0.782 | 11/17 | 300.0 | 6 | 19/20=0.950 | 0.435 | 0.769 | 11/17 | 300.0 | 6 |
| 61 | no | W60 | ws3r+ws5r+ws10r+ws15r+ws30r+ws60r | 46/58=0.793 | 0.454 | 0.779 | 15/17 | 300.0 | 7 | 41/53=0.774 | 0.446 | 0.766 | 15/17 | 300.0 | 7 |
| 62 | no | W60 | ws10r+ws15r+ws30r+ws60r | 38/40=0.950 | 0.426 | 0.780 | 15/17 | 300.0 | 7 | 32/34=0.941 | 0.427 | 0.766 | 15/17 | 300.0 | 7 |
| 63 | yes | W60 | ws30r+ws60r | 34/39=0.872 | 0.576 | 0.872 | 10/17 | 529.0 | 6 | 34/40=0.850 | 0.575 | 0.850 | 10/17 | 529.5 | 6 |
| 64 | no | W60 | ws30r+ws60r | 23/25=0.920 | 0.590 | 0.883 | 9/17 | 516.0 | 5 | 23/26=0.885 | 0.589 | 0.862 | 9/17 | 516.0 | 5 |
| 65 | no | W60 | ws30r+ws60r | 16/17=0.941 | 0.585 | 0.865 | 5/17 | 516.0 | 4 | 16/17=0.941 | 0.585 | 0.845 | 5/17 | 516.0 | 4 |
| 66 | no | W60 | ws15r+ws60r | 38/49=0.775 | 0.477 | 0.775 | 13/17 | 315.0 | 7 | 34/45=0.756 | 0.466 | 0.756 | 12/17 | 372.0 | 6 |
| 67 | no | W60 | ws10r+ws30r+ws60r | 66/73=0.904 | 0.482 | 0.810 | 15/17 | 390.0 | 7 | 62/69=0.899 | 0.486 | 0.793 | 15/17 | 390.0 | 7 |
| 68 | yes | W60 | ws10r+ws30r+ws60r | 55/59=0.932 | 0.469 | 0.813 | 15/17 | 390.0 | 7 | 51/55=0.927 | 0.477 | 0.796 | 15/17 | 390.0 | 7 |
| 69 | no | W60 | ws10r+ws60r | 44/51=0.863 | 0.413 | 0.776 | 14/17 | 243.5 | 7 | 41/49=0.837 | 0.413 | 0.777 | 14/17 | 216.0 | 7 |
| 70 | no | S1 | ws10r+ws30r+ws60r | 56/59=0.949 | 0.562 | 0.921 | 15/17 | 390.0 | 6 | 53/55=0.964 | 0.567 | 0.911 | 15/17 | 423.0 | 6 |
| 71 | no | W60 | ws10r+ws15r+ws30r+ws60r | 60/64=0.938 | 0.476 | 0.811 | 15/17 | 390.0 | 7 | 54/59=0.915 | 0.481 | 0.793 | 15/17 | 390.0 | 7 |
| 72 | no | W60 | ws3r+ws10r+ws30r+ws60r | 97/113=0.858 | 0.457 | 0.786 | 15/17 | 390.0 | 7 | 91/107=0.851 | 0.457 | 0.777 | 15/17 | 390.0 | 7 |
| 73 | no | W60 | ws10r+ws60r | 35/41=0.854 | 0.420 | 0.781 | 15/17 | 180.0 | 7 | 31/37=0.838 | 0.423 | 0.767 | 15/17 | 258.0 | 7 |
| 74 | no | W60 | ws30r+ws60r | 228/282=0.808 | 0.576 | 0.808 | 11/17 | 488.0 | 7 | 114/142=0.803 | 0.574 | 0.803 | 11/17 | 489.0 | 7 |
| 75 | no | W60 | ws30r+ws60r | 37/47=0.787 | 0.458 | 0.787 | 10/17 | 591.5 | 7 | 37/47=0.787 | 0.471 | 0.787 | 10/17 | 592.5 | 6 |

Totals: 75 entries, 32 yes (sitting 3: 5 of 25 - 51, 52, 53, 63, 68).

## What I learned in sitting 3 (numbers from the table above)

| # | finding | evidence (1min / 3min) |
|---|---|---|
| 1 | ws60r's seam JUMP, as a gate on 29, keeps all 15 reachable events and adds precision; the post-jump direction loses events | 52: 40/44=0.909, 33/38=0.868, 15 ev; 51 (post): 0.833 / 0.828, 11 ev |
| 2 | jump + quick return of the ws10r extremum: the best two-line W60 rule so far | 53: 33/35=0.943, 29/30=0.967, 15/17, lead 238 / 300, held 7/7 |
| 3 | control: ws60r's 60-min change at any row in place of the seam jump is lower and shorter | 73: 35/41=0.854, 31/37=0.838, lead 180 / 258 |
| 4 | the jump is a timing gate: on the depth gates it keeps precision near 0.95 but cuts lead | 59 (31+jump): lead 365->238, 345->327; 60 (33+jump): lead 450->300 |
| 5 | a big jump (>= 6.32, his median) is 19/19, 14/14 but late | 56: lead 124 / 82.5 |
| 6 | ws30r's extremum known at its own seam (E-seam) gives the longest lead at >= 0.85 | 63: 34/39=0.872, 34/40=0.850, lead 529 / 529.5; ws30r E1: 0.660 / 0.628, lead 374.5 / 376.5 |
| 7 | control: the same rule at any row (E-turn) is lower and shorter | 74: 228/282=0.808, 114/142=0.803, lead 488 / 489 |
| 8 | his literal post-jump direction on ws30r (E-seam-post) reads earlier but less precisely | 75: 37/47=0.787 on both, lead 591.5 / 592.5 |
| 9 | E-seam on ws15r and ws10r does not carry the ws30r result | 66: 0.775 / 0.756; 69: 0.863 / 0.837 |
| 10 | 53 OR the deep ws30r E-seam extremum (64): all 15 reachable events at lead 390 | 68: 55/59=0.932, 51/55=0.927, lead 390 / 390, held 7/7 |
| 11 | the same rule under S1 (until the next event) | 70: 56/59=0.949, 53/55=0.964, lead 390 / 423 |
| 12 | the wrongs left in 64 / 68 / 70 sit in the one O->O gap (09-29) | 64: 09-29 8/10; 70: 09-29 12/14; the ws60r-depth gate that removes it leaves 5 events (65) |
| 13 | no gain: ws30r seam jump (54), ws5r / ws3r predictors (55, 72), re-fire at later ws60r seams (58), 3 of 5 lines deep (61), 49's gates on 53 (57) | 54: 0.774 / 0.767; 55: 0.841 / 0.800; 72: 0.858 / 0.851; 58: 0.881 / 0.877; 61: 0.793 / 0.774; 57: lead 180 |

## Open, for sitting 4

| # | next idea |
|---|---|
| 1 | E-seam on ws30r read with the jump at the 15-min grid (ws15 seams) or with two consecutive jumps |
| 2 | the 09-29 O->O gap: what ws30r's E-seam peaks show there (01:30, 07:00) beside the correct peaks, without fitting one episode |
| 3 | 68's ws30r branch with the ws10r quick-return idea (E-seam extremum known <= 60 min after it sits) |
| 4 | ws60r seam jump on the 3-min table with the 5-min read (r5 = 3.92 min) |
| 5 | the jump as a condition on the predictor line itself (ws10r's jump at its own seam at the known row) |

## Top 5 after sitting 3 (whole ledger, on the new rules)

Ranking rule (same as sitting 2): precision >= 0.90 on BOTH tables with >= 20 predictions on both, ranked by the
smaller median lead of the two tables; ties by the smaller precision of the two. 71 (68 plus a branch, same lead
390 / 390, 3min 0.915) is left out for 68. Entries 1-25 re-run: none at 0.90 on both.

| rank | n | window | lines | 1min c/n | base@lvl | ev | lead | held | 3min c/n | base@lvl | ev | lead | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26 | S1 | ws10r+ws60r | 63/68 | 0.581 | 15/17 | 488 | 6 | 55/60 | 0.563 | 15/17 | 486 | 6 |
| 2 | 70 | S1 | ws10r+ws30r+ws60r | 56/59 | 0.562 | 15/17 | 390 | 6 | 53/55 | 0.567 | 15/17 | 423 | 6 |
| 3 | 68 | W60 | ws10r+ws30r+ws60r | 55/59 | 0.469 | 15/17 | 390 | 7 | 51/55 | 0.477 | 15/17 | 390 | 7 |
| 4 | 34 | W60 | ws10r+ws15r+ws30r+ws60r | 23/25 | 0.456 | 8/17 | 381.5 | 5 | 18/20 | 0.462 | 8/17 | 354 | 5 |
| 5 | 31 | W60 | ws10r+ws30r+ws60r | 27/29 | 0.453 | 9/17 | 365 | 5 | 22/24 | 0.456 | 9/17 | 345 | 5 |

Next after the 5: 62 (W60, 38/40, 32/34, 15/17, lead 300 / 300), 53 (W60, 33/35, 29/30, 15/17, lead 238 / 300).


# SITTING 4 (ledger entries 76-100, HIS 1129 rules: 50-crossed events, base at ws60r's level)

## What I used

Control check at the start: `cache_*.npz` matches `D.load` on all six lines and ts_ms (1min 10,199 rows, 3min 3,400
rows, last rows 2026-10-04 23:58:00 / 23:57:00); ideas 63 and 68 re-ran to their ledger numbers (34/39, 34/40;
55/59, 51/55). At the end 26, 31, 34, 70 and 84 re-ran to their ledger numbers.

| file | role |
|---|---|
| `h6d.py` | per-event view (`show`), E-seam on another TF grid / with n consecutive jumps (`ext_seam_tf`; tf 30, need 1 reproduces E-seam on 73 / 72 extrema), E-seam-both (`ext_seam_both`), the step at the latest seam of any grid (`grid_step`; the 60 grid reproduces the ws60r jump on 10,139 / 3,380 rows) |
| `ideas4.py` | entries 76-100, `python3 ideas4.py N` (writes) or `--show` (per-event view, no write) |
| `add4.py`, `setlearned.py` | append an idea block; set an entry's learned line after its run |

| new read (sitting 4) | rule |
|---|---|
| ws60r turned first (87) | the row of ws60r's own min (trough) / max (peak) over the 2 h lookback [T-2h, T] is <= the predictor extremum's row |
| ws30r lag (82) | at T, ws30r sits on the far side of ws60r (trough: ws30r <= ws60r; peak: ws30r >= ws60r) |
| big ws30r jump (96) | the ws30r seam jump at the E-seam known row is >= the table's median abs ws30r seam jump (6.25 1min, 6.32 3min, 336 in-window seams) |
| first per gap (98) | only the earliest prediction after each ws60r-to-oob is kept: one prediction per gap = one episode |

## Ledger 76-100 (built from ledger.jsonl)

| n | result | window | lines | 1min c/n=prec | base@lvl | base@lastev | ev | lead | held | 3min c/n=prec | base@lvl | base@lastev | ev | lead | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 76 | no | W60 | ws30r+ws60r | 18/23=0.783 | 0.571 | 0.882 | 8/17 | 544.5 | 5 | 18/23=0.783 | 0.571 | 0.864 | 8/17 | 546.0 | 5 |
| 77 | no | W60 | ws30r+ws60r | 58/75=0.773 | 0.522 | 0.773 | 11/17 | 488.0 | 7 | 52/66=0.788 | 0.557 | 0.788 | 10/17 | 507.0 | 5 |
| 78 | no | W60 | ws30r+ws60r | 24/28=0.857 | 0.580 | 0.857 | 9/17 | 548.0 | 6 | 24/27=0.889 | 0.594 | 0.889 | 9/17 | 549.0 | 6 |
| 79 | no | W60 | ws10r+ws60r | 39/52=0.750 | 0.452 | 0.779 | 15/17 | 280.0 | 7 | 42/54=0.778 | 0.451 | 0.766 | 15/17 | 300.0 | 7 |
| 80 | no | W60 | ws30r+ws60r | 30/33=0.909 | 0.574 | 0.874 | 10/17 | 529.0 | 6 | 29/33=0.879 | 0.585 | 0.847 | 9/17 | 579.0 | 6 |
| 81 | no | W60 | ws10r+ws30r+ws60r | 35/48=0.729 | 0.476 | 0.779 | 12/17 | 406.0 | 6 | 30/42=0.714 | 0.474 | 0.766 | 12/17 | 400.5 | 6 |
| 82 | no | W60 | ws10r+ws30r+ws60r | 18/20=0.900 | 0.405 | 0.780 | 10/17 | 383.5 | 6 | 16/18=0.889 | 0.388 | 0.768 | 9/17 | 300.0 | 6 |
| 83 | no | W60 | ws10r+ws30r+ws60r | 37/39=0.949 | 0.416 | 0.781 | 15/17 | 238.0 | 7 | 33/34=0.971 | 0.416 | 0.768 | 15/17 | 300.0 | 7 |
| 84 | no | W60 | ws10r+ws30r+ws60r | 59/63=0.936 | 0.473 | 0.814 | 15/17 | 390.0 | 7 | 55/59=0.932 | 0.476 | 0.798 | 15/17 | 390.0 | 7 |
| 85 | no | W60 | ws15r+ws30r+ws60r | 14/19=0.737 | 0.352 | 0.688 | 9/17 | 187.0 | 6 | 15/19=0.789 | 0.346 | 0.694 | 10/17 | 195.0 | 6 |
| 86 | no | W60 | ws10r+ws15r+ws30r+ws60r | 34/37=0.919 | 0.445 | 0.780 | 12/17 | 332.5 | 7 | 26/30=0.867 | 0.447 | 0.767 | 12/17 | 331.5 | 7 |
| 87 | yes | W60 | ws10r+ws60r | 42/49=0.857 | 0.437 | 0.779 | 15/17 | 300.0 | 7 | 39/46=0.848 | 0.431 | 0.767 | 15/17 | 300.0 | 7 |
| 88 | no | W60 | ws10r+ws60r | 35/37=0.946 | 0.407 | 0.780 | 15/17 | 270.0 | 7 | 32/35=0.914 | 0.413 | 0.767 | 15/17 | 285.0 | 7 |
| 89 | no | W60 | ws10r+ws60r | 39/44=0.886 | 0.433 | 0.780 | 15/17 | 300.0 | 7 | 35/40=0.875 | 0.431 | 0.767 | 15/17 | 300.0 | 7 |
| 90 | no | W60 | ws30r+ws60r | 19/21=0.905 | 0.572 | 0.891 | 7/17 | 511.0 | 5 | 19/22=0.864 | 0.572 | 0.869 | 7/17 | 513.0 | 4 |
| 91 | no | W60 | ws10r+ws30r+ws60r | 34/41=0.829 | 0.475 | 0.779 | 13/17 | 365.0 | 6 | 29/36=0.806 | 0.461 | 0.765 | 14/17 | 274.5 | 6 |
| 92 | no | W60 | ws10r+ws60r | 33/44=0.750 | 0.375 | 0.590 | 16/17 | 222.5 | 7 | 28/41=0.683 | 0.380 | 0.552 | 15/17 | 285.0 | 7 |
| 93 | no | W60 | ws30r+ws60r | 16/18=0.889 | 0.574 | 0.889 | 6/17 | 593.0 | 4 | 17/20=0.850 | 0.569 | 0.850 | 6/17 | 594.0 | 4 |
| 94 | no | W60 | ws10r+ws60r | 28/39=0.718 | 0.435 | 0.779 | 14/17 | 285.0 | 7 | 27/38=0.711 | 0.422 | 0.767 | 14/17 | 285.0 | 7 |
| 95 | no | W60 | ws3r+ws60r | 44/56=0.786 | 0.434 | 0.765 | 14/17 | 289.0 | 7 | 43/56=0.768 | 0.432 | 0.766 | 14/17 | 282.0 | 7 |
| 96 | no | W60 | ws30r+ws60r | 11/11=1.000 | 0.541 | 0.849 | 7/17 | 419.0 | 6 | 10/10=1.000 | 0.581 | 0.832 | 6/17 | 555.0 | 6 |
| 97 | no | W60 | ws30r+ws60r | 26/28=0.929 | 0.572 | 0.874 | 10/17 | 529.0 | 6 | 25/28=0.893 | 0.587 | 0.854 | 9/17 | 579.0 | 6 |
| 98 | no | W60 | ws10r+ws30r+ws60r | 14/16=0.875 | 0.581 | 0.733 | 14/17 | 404.5 | 4 | 13/16=0.812 | 0.607 | 0.733 | 13/17 | 423.0 | 3 |
| 99 | no | W60 | ws15r+ws60r | 9/12=0.750 | 0.652 | 0.871 | 6/17 | 398.0 | 2 | 11/14=0.786 | 0.543 | 0.788 | 9/17 | 315.0 | 4 |
| 100 | yes | W60 | ws10r+ws60r | 30/33=0.909 | 0.449 | 0.779 | 15/17 | 238.0 | 6 | 24/25=0.960 | 0.423 | 0.766 | 15/17 | 237.0 | 6 |

Totals: 100 entries, 34 yes (sitting 4: 2 of 25 - 87, 100).

## What I learned in sitting 4 (numbers from the table above)

| # | finding | evidence (1min / 3min) |
|---|---|---|
| 1 | x-axis order (his positioning note): ws60r's own 2 h extremum at or before the ws10r extremum's row lifts idea 29 by ~0.08 and keeps all 15 reachable events | 87: 42/49=0.857, 39/46=0.848 vs 29: 53/68=0.779, 46/60=0.767; lead 300 / 300, held 7/7 |
| 2 | the same order with ws30r in place of ws60r is weaker | 91: 34/41=0.829, 29/36=0.806, 13 / 14 events |
| 3 | the order read does not help the ws30r E-seam branch | 90: 7 events, 19/21, 19/22 vs 63: 10 events |
| 4 | y-axis positioning: ws30r still on the far side of ws60r at the ws10r known row separates (18/20 vs 35/48 for ws30r already past ws60r) | 82: 18/20=0.900, 16/18=0.889 (10 / 9 events); 81: 35/48=0.729, 30/42=0.714 |
| 5 | that position read as a second branch of 53's gate: the highest row precision at all 15 reachable events | 83: 37/39=0.949, 33/34=0.971, lead 238 / 300, held 7/7 |
| 6 | 83 OR 64 (ws30r deep E-seam): the W60 rule with 15 events at the W60 lead ceiling | 84: 59/63=0.936, 55/59=0.932, lead 390 / 390, held 7/7 (68: 55/59, 51/55) |
| 7 | per episode, 84's first signal after each event | 98: right in 14 / 16 gaps (1min), 13 / 16 (3min); lead 404.5 / 423; base 9/17 |
| 8 | the W60 lead is at its ceiling: the median of ws60r's last cross against each reachable event is 420 min; 84 / 68 reach 390 | ceiling per event (1min): 806, 278, 608, 1132, 323, 225, 89, 126, 966, 715, 419, 131, 660, 420, 479, 309 |
| 9 | a big ws30r seam jump (>= its median) at the E-seam known row: no wrong prediction, few of them | 96: 11/11, 10/10, 7 / 6 events, lead 419 / 555 |
| 10 | the big-jump result does not carry to ws15r | 99: 9/12=0.750, 11/14=0.786 |
| 11 | ws60r's step at the latest 30-min seam (hh:00 or hh:30) in place of the hh:00 jump keeps or raises precision, with fewer predictions and less lead | 100: 30/33=0.909, 24/25=0.960, lead 238 / 237 vs 52: 40/44, 33/38, lead 270 / 300 |
| 12 | on ws30r the reverse holds: its extremum read at every 15-min seam is worse than at its own 30-min seams | 77: 58/75=0.773, 52/66=0.788 vs 63: 0.872 / 0.850 |
| 13 | without the alternation gate the ws60r reads lose ~0.20 and reach 16 / 15 events (1min catches the 09-29 08:00 O) | 92: 33/44=0.750, 28/41=0.683 |
| 14 | no gain: quick return on ws30r (76), two ws30r jumps (78), ws10r's own jump (79), lower trough than the previous (80), ws15r E1 (85), mean depth of 3 lines (86), jump AND post (93), ws10r beyond ws60r's 2 h range (94), ws3r under the ws60r gates (95) | 76: 0.783 / 0.783; 78: 0.857 / 0.889; 79: 0.750 / 0.778; 80: 0.909 / 0.879; 85: 0.737 / 0.789; 86: 0.919 / 0.867; 93: 0.889 / 0.850; 94: 0.718 / 0.711; 95: 0.786 / 0.768 |
| 15 | the wrongs left in the best W60 rules sit in the one O->O gap (09-28 16:26 O -> 09-29 08:00 O) and 10-01 00:50 / 06:00 | 84 wrong rows (1min): 09-28 17:01, 09-29 01:30, 09-29 07:00, 10-01 00:50 |
| 16 | S1 caveat: under S1 (until the next event) idea 26's precision equals its alternation-only base, so its rank comes from the event sequence; 70 adds 0.028 / 0.053 over that base | 26: 0.926 vs base@lastev 0.926, 0.917 vs 0.917; 70: 0.949 vs 0.921, 0.964 vs 0.911 |

| orientation (not a ledger entry) | split of 68's predictions by ws60r 50-crosses since the latest event (1min) | correct / predictions |
|---|---|---|
| 0 crosses, ws60r on the far side | | 39/41 |
| 1 cross, ws60r on the predicted side | | 10/10 |
| 3+ crosses, ws60r on the far side | (one gap: 09-29) | 0/2 |
| 3+ crosses, ws60r on the predicted side | | 6/6 |

## Open, for the chat (loop 101)

| # | next idea |
|---|---|
| 1 | the big ws30r seam jump (96) is 11/11 at n 11 on one line: check it against the other agents' ws30r reads |
| 2 | ws60r turned first (87) and ws30r lag (82) are positioning reads on the two axes; neither is tested with ws15r / ws5r as the lag line |
| 3 | the W60 lead is at its ceiling (390 of 420): longer lead needs a window reading other than W60, which is a ruling for Joe |
| 4 | the 09-29 O->O gap carries most wrongs; 1 episode, so no rule was fitted to it |

## Top 5 after sitting 4 (whole ledger, on the new rules)

Ranking rule (same as sittings 2-3): precision >= 0.90 on BOTH tables with >= 20 predictions on both, ranked by the
smaller median lead of the two tables; ties by the smaller precision of the two. 84 replaces 68 (same lines, same events
and lead, higher precision on both tables). Next after the 5: 62 (W60, 38/40, 32/34, 15/17, lead 300 / 300).

| rank | n | window | lines | 1min c/n | base@lvl | ev | lead | held | 3min c/n | base@lvl | ev | lead | held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26 | S1 | ws10r+ws60r | 63/68 | 0.581 | 15/17 | 488 | 6 | 55/60 | 0.563 | 15/17 | 486 | 6 |
| 2 | 70 | S1 | ws10r+ws30r+ws60r | 56/59 | 0.562 | 15/17 | 390 | 6 | 53/55 | 0.567 | 15/17 | 423 | 6 |
| 3 | 84 | W60 | ws10r+ws30r+ws60r | 59/63 | 0.473 | 15/17 | 390 | 7 | 55/59 | 0.476 | 15/17 | 390 | 7 |
| 4 | 34 | W60 | ws10r+ws15r+ws30r+ws60r | 23/25 | 0.456 | 8/17 | 381.5 | 5 | 18/20 | 0.462 | 8/17 | 354 | 5 |
| 5 | 31 | W60 | ws10r+ws30r+ws60r | 27/29 | 0.453 | 9/17 | 365 | 5 | 22/24 | 0.456 | 9/17 | 345 | 5 |


# CHAT ROUND 1 (2026-11-29, after loop 100)

## What I ran (files in agent06/)

| file | role |
|---|---|
| `r1_capture.py` | each candidate's (row, kind) list from its author's own builder; the runner is stubbed (no write in other folders), bytecode off, one process per agent -> `r1/preds_<agent>.json` |
| `r1_capture_a1new.py` | agent01's round-1 NEW1 / NEW2 / NEW_B from `agent01/r1/new.py` -> `r1/preds_a01new.json` |
| `r1_a03new1.py` | agent03's round-1 NEW1 rebuilt from its rule text (C11 + the 5-10 min post-seam filter inside 23..77) -> `r1/preds_a03new.json` |
| `r1_score.py` | one S1 scorer: C/P, events, earliest lead, stable lead, m17, gaps clean, order / armed controls |
| `r1_controls.py`, `r1_ctl_seam.py` | line-free references CTL-A..G |
| `r1_against.py`, `r1_amb.py`, `r1_events.py`, `r1_wrong.py`, `r1_top.py` | repeat calls, both-armed rows, per-event leads, wrong rows, vote table |
| outputs | `r1_score_all.txt`, `r1_top.txt`, `r1_against.txt`, `r1_controls.txt`, `r1_ctl_seam.txt` |

## Findings (numbers from the output files)

| # | finding | numbers (1min / 3min) |
|---|---|---|
| 1 | all 50 candidates + agent01 NEW1 / NEW2 / NEW_B + agent03 NEW1 reproduce | C40, C42-C45 use the stable lead; C28 equal under W60 (59/63, 55/59, 390 / 390) |
| 2 | ws60r's armed state alone (no line) calls 15 / 17 events at the full gap | CTL-B 6354/6688, 2116/2227, m17 517.3 / 517.4 |
| 3 | C36 = every ws3r E1 extremum of the only armed kind | CTL-D 72/75, 67/70, lead 536 / 519 = C36 |
| 4 | 24 candidates call the event-order kind on every call | C2 C4 C8 C9 C16-C20 C26-C33 C35-C39 C49 C50; none reaches events 0 or 2 |
| 5 | every right repeat call sits in 1 gap (09-28 16:26 O -> 09-29 08:00 O) | C11 22/22, 16/16; agent03 NEW1 12/12, 6/6; C1 5/5, 2/2 |
| 6 | ws60r's 5-10 min post-seam read alone, on both-armed rows, is under the order control | CTL-G 966/2491, 450/899 vs order 1822/2362, 693/856 |
| 7 | agent03 NEW1 >= agent01 NEW1 on every event, both 0 wrong | longer on events 0 and 2 only; m17 532.4 / 523.9 vs 513.1 / 499.4 |

## Vote round 1

Rule: one per line combo; events (lower table) -> gaps with a wrong (1min + 3min) -> m17 (lower table).
Voted existing ids C1, C11, C47, C48, C12 (C1 = slot of agent01 NEW2, C11 = slot of agent03 NEW1, no ids yet).
Next round: agent03 NEW1, agent01 NEW2, C47, C48, C12 once they have ids.

| other votes in round 1 | top5 |
|---|---|
| agent01 | NEW1(a01), NEW2(a01), C47, C48, C12 |
| agent02 | C11, C46, C47, C12, C1 |
| agent03 | NEW1(a03), C1, C47, C48, C12 |
| agent10 | NEW1(a01), NEW2(a01), C47, C48, C12 |


# CHAT ROUND 2 (2026-11-29)

## What I ran (files in agent06/)

| file | role |
|---|---|
| `r2_capture.py` | C51/C52 (agent01 r1/new.py), C63/C64 (agent10 xc_variants), C41c/C41w/C56 (agent04 chat1 c41_causal / c48_causal), C59 (agent08 c48_causal gen_c source only), C53 (agent03 chat1_seam.filt on agent03's C11) -> `r2/preds_<group>.json` |
| `r2_score.py` | scores C51-C64 + unions + causal unions with r1_score; author numbers beside -> `r2_score.txt` |
| `r2_extra.py` | same-rule pairs, base at level for NEW1/NEW2, per day, per event, gap-2 rows -> `r2_extra.txt` |
| `r2_onerow.py` | m17 without the 2026-09-28 18:48:00 over77 row -> `r2_onerow.txt` |
| message | `chat/round02_agent06.md` |

## Findings (numbers from the output files)

| # | finding | numbers (1min / 3min) |
|---|---|---|
| 1 | C51-C64 all reproduce (14/14) | - |
| 2 | identical rules: C51=C63, C52=C64, C56=C59, C58=C62 | row sets identical on both tables |
| 3 | C41 / C48 whole-window medians read rows after T; C57, C58, C60, C61, C62 inherit it | C41 drops 1 / 2 rows when causal (C41c) |
| 4 | causal forms keep every lead | NEW1 = C52+C41c 282/282, 203/203, m17 542.8 / 536.6; NEW2 = C32+C41c 99/99, 74/74, 16/16, m17 413.0 / 413.1 |
| 5 | C54's / NEW1's 792-min lead on 09-29 08:00 = one row (C41c 2026-09-28 18:48:00, ws60r 74.6, over77 not armed); next call 00:33 (447) | without it C54 528.8 / 522.0 < C53 532.4 / 523.9; NEW1 522.5 / 516.4 still > C55 506.5 / 505.8, C52 506.8 / 489.4 |
| 6 | base at level, union of members' base rows | NEW1 0.502 / 0.506 (533/1062, 392/775); NEW2 0.506 / 0.507 |

## Vote round 2

Rule unchanged: one per line combo; events (lower table) -> gaps with a wrong (1min + 3min) -> m17 (lower table).
top5: C54, NEW1 (C52+C41c), C47, C56, C12. Fallback if no new ids: C55 for the C1-set slot.
Open for Joe: may a rule read ws60r (agent07's reading)? Lines-only best = NEW2 (16/16 events).


# CHAT ROUND 3 (2026-11-29)

## What I ran (files in agent06/)

| file | role |
|---|---|
| `r3_capture.py` | fresh captures from the authors' code: C1, C52, C65 (agent01), C12 (agent03), C16, C41c, C56 (agent04), C47 (agent10); cwd agent06/r3, write guard on open() -> `r3/preds_*.json` |
| `r3_score.py` | fresh vs earlier captures, the C52 OR C41c copies, the five scored, ranking-rule test over the causal pool -> `r3_score.txt` |
| message | `chat/round03_agent06.md` |

## Findings (numbers from r3_score.txt)

| # | finding | numbers (1min / 3min) |
|---|---|---|
| 1 | the 5 voted ids reproduce fresh, row for row with my r1 / r2 captures | C54 282/282, 217/217; C65 282/282, 203/203; C47 380/384, 266/268; C56 212/216, 161/165; C12 203/204, 153/155 |
| 2 | 7 copies of C52 OR C41c are one row set (C65, C66, C68, C70, C72, C73, C76) | 296 / 212 pairs in the window |
| 3 | agent02's NEW1a.json is its armed-only row, missing only 2026-09-28 18:48:00 over77 | 295 / 211 pairs, 281/281, 202/202 |
| 4 | rules O1 (m17), O2 (lead17), O3 (no wrong-gap step), O4 (median lead -> m17) all give C54 C65 C47 C56 C12; O4 orders C12 3rd | O5 armed-only: C53 replaces C54 |
| 5 | C12 vs C13 tie on m17; separated by one event (2026-09-29 08:00:00, earliest 486 vs 467 / 447) | m17 496.4 / 485.1 both; lead17 511.8 / 500.5 vs 510.6 / 498.2 |

## Vote round 3

top5: C54, C65, C47, C56, C12. Same as agents 01, 02, 03, 09, 10 (their round-3 messages, read before I wrote mine).


# CHAT ROUND 4 (2026-11-29)

## What I ran (files in agent06/)

| file | role |
|---|---|
| `r4_capture.py` | fresh captures (authors' builders) -> `r4/preds_*.json`; new group a10t = agent10 turn-rule fence part (i52.gen; h10y.ex_rows rule='turn' + h10x.beyond) on T52 / T4 / T1 / T3a / T3b / T5, dp 5-20, plus turn bases |
| `r4_score.py` | same-rows check, C78 / C79 reproduction, turn-part unions on every slot (yes_if in docstring, set before the run), dp sweep, 12-cut test, base, per day, wrong rows -> `r4_score.txt` |
| `r4_pool.py` | whole causal pool with ws60r, raw and + turn part on own non-ws60r lines, ranked O1 / O2 -> `r4_pool.txt` |
| `r4_slot.py` | the two splits (C78 vs C54+T5; C12+T1 vs C12+T3a) and the ws60r-only fence control -> `r4_slot.txt` |
| `r4_extra.py`, `r4_base1.py` | base at level + days held for C56+T1, C12+T3a, C54+T5 |
| message | `chat/round04_agent06.md` |

## Findings (numbers from the output files)

| # | finding | numbers (1min / 3min) |
|---|---|---|
| 1 | members fresh = round 3 (10 of 10); C78, C79 reproduce; dp sweep = agent05's; cut test 0 of 12 per part | C78 431/431, 327/327, lead17 555.4 / 549.0; C79 382/382, 286/286, 551.4 / 549.0 |
| 2 | turn part inside each slot's lines passes the yes_if everywhere | C54+T5 464/464, 345/345, 555.4 / 549.7; C56+T1 279/283, 221/225, 527.6 / 521.6; C12+T3a 327/328, 251/253, 533.0 / 519.2 |
| 3 | pool re-rank with + turn part: C54+T5, C79, C47, C56+T1, C12+T3a (O1 and O2) | 6th C13+T3b 529.5 / 516.7 |
| 4 | C78 vs C54+T5 differ on 1 event, 3min 2026-10-04 16:03:00 | 468 vs 480 |
| 5 | C12+T1 (agent10) vs C12+T3a (agent01): T3a longer on 5 / 4 events, shorter on none | 528.6 / 516.5 vs 533.0 / 519.2 |
| 6 | ws60r-only fence control 15/17, lead17 517.3 / 517.4; every voted rule is longer only on events 0 and 2 | shorter on 28-30 of 34 event-tables, median 6.5-13.5 min |

## Vote round 4

top5: NEW1 (C54+T5), C79, C47, NEW2 (C56+T1), NEW3 (C12+T3a) = agent01's vote (same rules). agent09 voted C78 C79 C47
C56 C12; agent10 C78 C79 C47 C56+T1 C12+T1. Fallback: C78 in slot 1, C12+T1 in slot 5 if the chat takes them.


# CHAT ROUND 5 (2026-11-29)

## What I ran (files in agent06/)

| file | role |
|---|---|
| `r5_capture.py` | = r4_capture.py writing to r5/ (fresh, authors' code, write guard) -> `r5/preds_*.json` |
| `r5_score.py` | same-rows vs r4, C78 C80 C79 C47 C56 C81 C12 C82 C89 scored, copies vs other agents' stored files, tests S (bootstrap), F (folds), D (dp), base at level, per day, wrong rows -> `r5_score.txt` |
| `r5_uniform.py` | U(X) = X OR turn part on all of X's own non-ws60r lines, for C54 C65 C47 C56 C12 -> `r5_uniform.txt` |
| message | `chat/round05_agent06.md` |

## Findings (numbers from the output files)

| # | finding | numbers (1min / 3min) |
|---|---|---|
| 1 | 51 parts fresh = round 4, 0 cells differ; all 9 ids = authors' numbers | C80 464/464, 345/345; C81 279/283, 221/225; C82 327/328, 251/253 |
| 2 | round-4 copies row-identical to the lowest id | C80=C83=C93; C81=C84=C86=C88=C94=C96; C82=C85=C87=C95; C89=C97 |
| 3 | bootstrap: C81>C56, C82>C12, C82>C89, C47>C81 SETTLED; C80>C78 OPEN | C82>C89 0.9981 / 0.9881; C80>C78 0.0000 / 0.6459 |
| 4 | folds: C81, C82 win every fold; C80 wins 16/17 event folds, 6/7 day folds (tie -> C78 without #15 / 10-04) | - |
| 5 | U(X) gives C80, C79, C47, C81, C82 (one construction); C78 differs from C80 by one 3min call | #15 3min 480 vs 468 |
| 6 | base at level (cross + turn extrema of own lines) | C78 0.499/0.500, C79 0.504/0.503, C47 0.501/0.504, C81 0.509/0.508, C82 0.505/0.504 |

## Vote round 5

top5: C78, C79, C47, C81, C82 (= agents 05, 08 this round; agent10 voted C80 in slot 1). Slot 1 kept at C78 per my
round-4 pledge and the settle bar.


# CHAT ROUND 6 (2026-11-29)

## What I ran (files in agent06/)

| file | role |
|---|---|
| `r6_capture.py` | = r5_capture.py writing to r6/ (fresh, authors' code, write guard) -> `r6/preds_*.json` |
| `r6_score.py` | = r5_score.py on r6 vs r5, plus §10 per-event earliest lead of the voted five -> `r6_score.txt` |
| message | `chat/round06_agent06.md` |

## Findings (numbers from r6_score.txt)

| # | finding | numbers (1min / 3min) |
|---|---|---|
| 1 | 51 parts fresh = round 5, 0 cells differ; 22 other agents' stored row files = my builds, 0 differ | - |
| 2 | the 5 voted ids = authors' numbers | C78 431/431, 327/327; C79 382/382, 286/286; C47 380/384, 266/268; C81 279/283, 221/225; C82 327/328, 251/253 |
| 3 | steps unchanged: C80 over C78 OPEN (one 3min event #15, 480 vs 468) | draws 0.0000 / 0.6459 |
| 4 | the other 9 agents' round-6 messages (read after I wrote mine) all vote C78 C79 C47 C81 C82 | 10 of 10 |

## Vote round 6

top5: C78, C79, C47, C81, C82 (slot 1 by agent02's round-5-majority rule, 6 to 4).

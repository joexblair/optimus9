# agent01 notes (memory between sittings)

## Sitting 1 (2026-11-29): ideas 1-25, 8 yes

### How I score (h.py, used by every idea)

| item | rule |
|---|---|
| data | `cache_1min.npz` / `cache_3min.npz` = a read-only copy of `data.load()`; event counts match the brief (72 / 56) |
| prediction | (row T where it is KNOWN, kind). A trough predicts over77, a peak predicts under23 |
| correct | the first ws60r-to-oob with row > T is the predicted kind ("lasts until the next ws60r-to-oob") |
| scored | T in the window and a next event exists |
| lead | event ts_utc - T in minutes; `median_lead_min` = median over events predicted of the EARLIEST correct prediction |
| rev | predictions whose kind differs from the last event at or before T |
| runstart | an event whose kind differs from the event before it: 15 on each table |
| day held | that day's precision > that day's base precision; a day with no prediction does not hold |
| default yes_if | on both tables: precision >= base + 0.10, held >= 5 of 7 days, >= 10 predictions |

### Extremum rules in h.py

| rule | the trough (peak mirrored) | known at |
|---|---|---|
| xback | min of the 2 h lookback [T-2h, T], only rows after the last peak; a new row each time | row T where the line crosses back over 50 |
| turn k | same search | first row the line is >= that min + k (k = 10), or the cross back over 50 if sooner |
| lb2h | min of the WHOLE 2 h lookback; a re-cross whose 2 h min is the last trough's row makes no new trough | row T where the line crosses back over 50 |

| line | xback count 1min | xback trough median 1min | lb2h count 1min | lb2h trough median 1min |
|---|---|---|---|---|
| ws15r | 172 | 45.7 | 108 | 14.7 |
| ws30r | 159 | 47.4 | 94 | 28.6 |

### Facts about ws60r (descriptive, no prediction)

| pair of consecutive events | count 1min | median gap min | ws60r max between (UU) / min between (OO) |
|---|---|---|---|
| under23 then under23 | 33 | 18 | max of max 44.4 |
| under23 then over77 | 8 | 334 | - |
| over77 then over77 | 23 | 20 | min of min 42.6 |
| over77 then under23 | 7 | 476 | - |

- Events come in runs (re-crosses of 23 / 77). Only 15 run-start events per table: that is the effective n for lead.
- On this week, once ws60r passes 50 after an under23 the next event is over77 (no under23 re-cross pair had ws60r above 44.4).

### The ledger, from ledger.jsonl

| n | result | lines | 1min correct/pred | 1min base | 1min lead | 1min held | 3min correct/pred | 3min base | 3min lead | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | no | ws30r | 10/20=0.5 | 80/154=0.519 | 286.0 | 3/7 | 11/20=0.55 | 48/92=0.522 | 303.0 | 4/7 |
| 2 | no | ws30r+ws60r | 57/72=0.792 | 80/154=0.519 | 27.5 | 5/7 | 27/41=0.659 | 48/92=0.522 | 43.5 | 4/7 |
| 3 | no | ws30r+ws60r | 5/11=0.455 | 80/154=0.519 | 188.0 | 1/7 | 5/11=0.455 | 48/92=0.522 | 189.0 | 1/7 |
| 4 | no | ws30r+ws60r | 18/65=0.277 | 80/154=0.519 | 354.0 | 2/7 | 15/34=0.441 | 48/92=0.522 | 363.0 | 3/7 |
| 5 | no | ws15r+ws60r | 68/104=0.654 | 81/161=0.503 | 87.0 | 6/7 | 53/92=0.576 | 69/139=0.496 | 87.0 | 4/7 |
| 6 | yes | ws15r+ws30r+ws60r | 34/39=0.872 | 81/161=0.503 | 79.0 | 6/7 | 21/29=0.724 | 69/139=0.496 | 70.5 | 5/7 |
| 7 | no | ws15r+ws30r+ws60r | 30/42=0.714 | 82/161=0.509 | 75.0 | 5/7 | 16/33=0.485 | 70/139=0.504 | 69.0 | 3/7 |
| 8 | no | ws30r+ws15r+ws60r | 29/38=0.763 | 80/154=0.519 | 91.0 | 7/7 | 18/29=0.621 | 48/92=0.522 | 108.0 | 5/7 |
| 9 | no | ws15r+ws30r+ws10r+ws60r | 22/26=0.846 | 81/161=0.503 | 76.0 | 6/7 | 13/19=0.684 | 69/139=0.496 | 60.0 | 4/7 |
| 10 | no | ws10r+ws60r | 81/160=0.506 | 118/234=0.504 | 106.0 | 4/7 | 57/122=0.467 | 85/168=0.506 | 105.0 | 3/7 |
| 11 | no | ws15r+ws60r | 50/73=0.685 | 81/161=0.503 | 64.0 | 5/7 | 38/64=0.594 | 69/139=0.496 | 70.5 | 4/7 |
| 12 | yes | ws15r+ws30r+ws60r | 14/20=0.7 | 55/104=0.529 | 99.0 | 6/7 | 14/22=0.636 | 50/98=0.51 | 87.0 | 5/7 |
| 13 | no | ws15r+ws30r | 52/71=0.732 | 81/161=0.503 | 81.0 | 6/7 | 38/57=0.667 | 69/139=0.496 | 76.5 | 4/7 |
| 14 | no | ws15r+ws30r | 12/27=0.444 | 55/104=0.529 | 449.0 | 3/7 | 12/26=0.462 | 50/98=0.51 | 414.0 | 2/7 |
| 15 | no | ws10r+ws30r | 9/13=0.692 | 45/68=0.662 | 575.0 | 3/7 | 9/12=0.75 | 42/60=0.7 | 576.0 | 3/7 |
| 16 | no | ws30r | 24/44=0.545 | 45/91=0.495 | 141.0 | 5/7 | 24/37=0.649 | 38/74=0.514 | 162.0 | 6/7 |
| 17 | no | ws30r+ws15r | 46/89=0.517 | 80/154=0.519 | 194.0 | 5/7 | 34/58=0.586 | 48/92=0.522 | 189.0 | 4/7 |
| 18 | yes | ws10r+ws30r | 75/109=0.688 | 118/234=0.504 | 112.0 | 5/7 | 53/73=0.726 | 85/168=0.506 | 136.5 | 5/7 |
| 19 | no | ws5r+ws30r | 121/202=0.599 | 197/400=0.492 | 130.0 | 5/7 | 78/131=0.595 | 130/261=0.498 | 135.0 | 5/7 |
| 20 | yes | ws10r+ws15r+ws30r | 51/71=0.718 | 118/234=0.504 | 170.0 | 6/7 | 32/42=0.762 | 85/168=0.506 | 252.0 | 6/7 |
| 21 | yes | ws10r+ws15r+ws30r+ws60r | 27/34=0.794 | 118/234=0.504 | 270.0 | 6/7 | 20/22=0.909 | 85/168=0.506 | 289.5 | 6/7 |
| 22 | yes | ws10r+ws30r+ws60r | 29/42=0.69 | 118/234=0.504 | 270.0 | 5/7 | 22/28=0.786 | 85/168=0.506 | 285.0 | 6/7 |
| 23 | yes | ws5r+ws15r+ws30r+ws60r | 32/51=0.627 | 197/400=0.492 | 228.5 | 5/7 | 26/33=0.788 | 130/261=0.498 | 252.0 | 6/7 |
| 24 | yes | ws10r+ws15r+ws30r+ws60r | 25/34=0.735 | 116/235=0.494 | 262.0 | 6/7 | 21/23=0.913 | 84/169=0.497 | 318.0 | 6/7 |
| 25 | no | ws3r+ws15r+ws30r+ws60r | 50/85=0.588 | 281/565=0.497 | 237.0 | 4/7 | 43/65=0.662 | 218/439=0.497 | 252.0 | 5/7 |

### The far-half base (all extrema of the trigger line with ws60r on the far half of 50 from the event)

| trigger line | 1min | 3min |
|---|---|---|
| ws10r | 51/119=0.429 | 39/86=0.453 |
| ws5r | 83/198=0.419 | 63/129=0.488 |
| ws3r | 107/279=0.384 | 92/218=0.422 |

### Event-level count for the best ideas (effective n)

| idea | 1min events targeted | 1min all predictions correct | 3min events targeted | 3min all predictions correct |
|---|---|---|---|---|
| 21 | 13 | 10 | 11 | 9 |
| 24 | 12 | 9 | 10 | 8 |
| 22 | 19 | 11 | 16 | 10 |
| 23 | 19 | 11 | 17 | 12 |
| 20 | 22 | 15 | 17 | 10 |
| 18 | 31 | 16 | 27 | 13 |
| 6 | 19 | 15 | 20 | 14 |

### What I have learned (with numbers)

1. Depth alone carries nothing: ws30r trough <= 20 / peak >= 80 scores 10/20 (1min) and 11/20 (3min) against base 0.52 (idea 1).
2. The working read is the FASTER line's extremum while the SLOWER line's last extremum is the same kind (the slower
   line stays on its side of 50). ws10r with ws30r: 75/109=0.688 and 53/73=0.726 (idea 18). The other way round
   (ws30r extremum, ws15r agreement) scores 46/89=0.517, at base (idea 17).
3. Trigger line, with ws15r + ws30r agreeing and ws60r on the far half: ws10r 27/34 and 20/22 (idea 21) > ws5r 32/51
   and 26/33 (idea 23) > ws3r 50/85 and 43/65 (idea 25). ws3r is the only one that reaches all 15 run-starts.
4. ws60r on the far half of 50 from the event pushes the lead to 270-318 min and turns the predictions into run-start
   predictions (idea 21: 11/15 and 10/15 run-starts). Against the far-half base (0.429 / 0.453) idea 21 is +0.37 / +0.46.
5. Beyond ws60r (trough below ws60r on its row): ws15r + ws30r both beyond gives the highest 1min precision, 34/39=0.872
   (idea 6), but a lead of 79 / 70.5 min: it mostly scores re-crosses. ws10r beyond ws60r alone is nothing (idea 10).
6. "Opposite to the last event" is itself a strong base: all ws10r lb2h extrema opposite to the last event score
   45/68=0.662 and 42/60=0.70 (idea 15 base). Compare any rev number against that, not against 0.50.
7. The turn rule (known 10 points off the extremum) does not lengthen the 1min lead (idea 24: 262 vs 270 min) and hurts
   the beyond-ws60r read (idea 7: 3min 16/33).
8. 1min and 3min disagree on several ideas by 0.10-0.15 in precision (ideas 5, 8, 13): a day with 2-5 predictions decides
   held / not held.

### Open, for the next sitting

- Idea 21 with ws30r + ws15r agreement read on lb2h (cleaner extrema) and ws10r on xback.
- Idea 21 with the ws60r far half replaced by the last event (opposite) and compare to the 0.662 / 0.70 base.
- Which run-starts idea 21 misses (4 of 15 on 1min, 5 of 15 on 3min), and what the lines show there.
- ws3r and ws5r as the agreeing faster line inside the ws10r trigger (all five lines).
- Lead vs time since the last event: is the earliest correct prediction near the last event, or near ws60r's 50 cross?

## Sitting 2 (2026-11-29): ideas 26-50 on the HIS 1129 rules, 6 yes (14 yes over the whole ledger)

### How I score now (h2.py; h.py left as it was so entries 1-25 reproduce on every-cross)

| item | rule |
|---|---|
| events | `D.events(d)` 50-crossed, asserted equal inside `h2.load`: 17 per table (9 over77, 8 under23) |
| correct | the first 50-crossed ws60r-to-oob after T is the predicted kind (lasts until the next ws60r-to-oob) |
| base | HIS 1129: all extrema of the trigger line, cells = predicted kind x ws60r above / below 50 at T, weighted by the idea's predictions (`D.base_at_level` per kind) |
| base_inband | for ideas fired only inside 23..50 / 50..77: the trigger line's extrema in the same band, same cell weighting (the brief base mixes in the 100% oob rows) |
| day held | day precision > that day's base (day cells; a cell the day lacks takes the week cell) |
| stable lead | per event, the earliest prediction from which EVERY prediction up to the event is right |
| re-runs | sitting-1 ideas re-scored on the new rules go to `reruns.jsonl` (n = old n), never into the ledger |

### Facts about the 50-crossed events (descriptive)

| item | 1min | 3min |
|---|---|---|
| events | 17 | 17 |
| consecutive pairs of the opposite kind | 15 of 16 | 15 of 16 |
| the one same-kind pair | 2026-09-28 16:26:00 over77 -> 2026-09-29 08:00:00 over77 | 16:27 -> 08:00 |
| gap between events, median min | 574 | about the same |
| gap range min | 300 .. 1132 | - |

### Sitting-1 ideas re-run on the new rules (reruns.jsonl)

| old n | lines | 1min correct/pred | 1min base | 1min ev | 1min lead | 3min correct/pred | 3min base | 3min ev | 3min lead | yes/no |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | ws15r+ws30r+ws60r | 17/38=0.447 | 0.403 | 6/17 | 152.5 | 9/28=0.321 | 0.407 | 4/17 | 201.0 | no |
| 12 | ws15r+ws30r+ws60r | 8/19=0.421 | 0.413 | 6/17 | 195.0 | 7/21=0.333 | 0.400 | 5/17 | 204.0 | no |
| 18 | ws10r+ws30r | 65/108=0.602 | 0.454 | 16/17 | 298.0 | 46/72=0.639 | 0.469 | 15/17 | 309.0 | yes |
| 20 | ws10r+ws15r+ws30r | 45/71=0.634 | 0.491 | 14/17 | 270.0 | 28/42=0.667 | 0.510 | 12/17 | 274.5 | no |
| 21 | ws10r+ws15r+ws30r+ws60r | 33/34=0.971 | 0.700 | 11/17 | 280.0 | 21/22=0.955 | 0.661 | 10/17 | 294.0 | no |
| 22 | ws10r+ws30r+ws60r | 38/42=0.905 | 0.700 | 12/17 | 328.0 | 25/28=0.893 | 0.662 | 11/17 | 345.0 | yes |
| 23 | ws5r+ws15r+ws30r+ws60r | 43/51=0.843 | 0.682 | 13/17 | 295.0 | 29/33=0.879 | 0.712 | 13/17 | 288.0 | yes |
| 24 | ws10r+ws15r+ws30r+ws60r | 33/34=0.971 | 0.708 | 10/17 | 307.5 | 22/23=0.957 | 0.669 | 9/17 | 318.0 | yes |
| 25 | ws3r+ws15r+ws30r+ws60r | 73/85=0.859 | 0.647 | 15/17 | 349.0 | 56/65=0.862 | 0.652 | 15/17 | 324.0 | yes |

### Ledger 26-50 (from ledger.jsonl)

| n | result | lines | 1min correct/pred | 1min base | 1min base_inband | 1min ev | 1min lead | 1min held | 3min correct/pred | 3min base | 3min base_inband | 3min ev | 3min lead | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26 | no | ws3r+ws15r+ws30r+ws60r | 59/69=0.855 | 0.650 | - | 15/17 | 349.0 | 6 | 46/53=0.868 | 0.654 | - | 15/17 | 324.0 | 7 |
| 27 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 51/54=0.944 | 0.654 | - | 15/17 | 295.0 | 7 | 40/43=0.930 | 0.664 | - | 15/17 | 297.0 | 7 |
| 28 | no | ws3r+ws5r+ws10r+ws15r+ws30r+ws60r | 24/27=0.889 | 0.663 | - | 13/17 | 258.0 | 7 | 16/19=0.842 | 0.683 | - | 11/17 | 258.0 | 7 |
| 29 | yes | ws3r+ws10r+ws15r+ws30r | 76/116=0.655 | 0.503 | - | 17/17 | 295.0 | 5 | 56/90=0.622 | 0.510 | - | 17/17 | 297.0 | 5 |
| 30 | no | ws3r+ws10r+ws15r+ws30r+ws60r (turn on 3 agreeing) | 43/55=0.782 | 0.660 | - | 13/17 | 450.0 | 6 | 35/46=0.761 | 0.665 | - | 13/17 | 450.0 | 6 |
| 31 | no | same, turn on ws30r only | 72/97=0.742 | 0.650 | - | 14/17 | 448.0 | 4 | 56/77=0.727 | 0.657 | - | 14/17 | 448.5 | 5 |
| 32 | no | ws30r trigger + ws10r+ws15r+ws60r | 36/45=0.800 | 0.738 | - | 12/17 | 374.5 | 3 | 26/32=0.812 | 0.826 | - | 12/17 | 375.0 | 0 |
| 33 | no | ws3r+ws10r+ws30r+ws60r | 53/58=0.914 | 0.654 | - | 15/17 | 295.0 | 7 | 41/46=0.891 | 0.662 | - | 15/17 | 297.0 | 7 |
| 34 | no | ws3r+ws10r+ws15r+ws60r | 80/114=0.702 | 0.653 | - | 15/17 | 446.0 | 4 | 61/86=0.709 | 0.657 | - | 15/17 | 447.0 | 5 |
| 35 | no | ws5r+ws10r+ws15r+ws30r+ws60r | 32/39=0.821 | 0.701 | - | 13/17 | 286.0 | 5 | 21/24=0.875 | 0.732 | - | 12/17 | 270.0 | 6 |
| 36 | no | 27 + ws3r < 23 / > 77 | 24/25=0.960 | 0.650 | - | 14/17 | 309.5 | 7 | 22/23=0.957 | 0.652 | - | 12/17 | 343.5 | 5 |
| 37 | no | 27 + min agreeing trough < 23 | 35/38=0.921 | 0.658 | - | 12/17 | 259.0 | 7 | 28/31=0.903 | 0.672 | - | 13/17 | 261.0 | 7 |
| 38 | no | 25 + ws3r < 23 / > 77 | 32/36=0.889 | 0.652 | - | 15/17 | 324.0 | 7 | 31/35=0.886 | 0.649 | - | 14/17 | 309.0 | 6 |
| 39 | no | ws3r+ws60r beyond the fence | 104/104=1.000 | 0.649 | - | 14/17 | 567.0 | 7 | 79/79=1.000 | 0.653 | - | 13/17 | 597.0 | 7 |
| 40 | yes | 27 inside the band | 35/38=0.921 | 0.655 | 0.449 | 15/17 | 237.0 | 7 | 27/30=0.900 | 0.670 | 0.481 | 15/17 | 237.0 | 7 |
| 41 | no | 40 + ws3r < 23 / > 77 | 19/20=0.950 | 0.652 | 0.445 | 13/17 | 234.0 | 6 | 18/19=0.947 | 0.660 | 0.465 | 12/17 | 235.5 | 5 |
| 42 | yes | ws3r+ws60r in band, ws60r 2 h low earlier | 68/121=0.562 | 0.645 | 0.434 | 15/17 | 272.0 | 2 | 55/90=0.611 | 0.646 | 0.446 | 15/17 | 270.0 | 3 |
| 43 | yes | 40 + ws60r 2 h low earlier | 35/37=0.946 | 0.657 | 0.452 | 15/17 | 237.0 | 7 | 27/29=0.931 | 0.674 | 0.485 | 15/17 | 237.0 | 7 |
| 44 | yes | 39 OR 43 | 139/141=0.986 | 0.651 | - | 15/17 | 536.0 | 7 | 106/108=0.981 | 0.658 | - | 15/17 | 534.0 | 7 |
| 45 | no | ws3r+ws30r+ws60r in band, positioning | 56/73=0.767 | 0.646 | 0.436 | 15/17 | 260.0 | 7 | 44/54=0.815 | 0.650 | 0.452 | 15/17 | 261.0 | 7 |
| 46 | no | 27 lines + positioning, no ws60r level | 72/111=0.649 | 0.499 | - | 17/17 | 260.0 | 5 | 53/86=0.616 | 0.507 | - | 17/17 | 261.0 | 5 |
| 47 | no | 43 with turn on ws3r | 35/39=0.897 | 0.658 | 0.444 | 14/17 | 231.5 | 6 | 28/31=0.903 | 0.673 | 0.465 | 14/17 | 231.0 | 6 |
| 48 | no | ws10r trigger + ws15r+ws30r in band, positioning | 21/22=0.955 | 0.703 | 0.469 | 10/17 | 246.0 | 3 | 13/13=1.000 | 0.661 | 0.409 | 8/17 | 256.5 | 2 |
| 49 | no | 43 + ws3r under ws60r 2 h low | 9/9=1.000 | 0.698 | 0.512 | 6/17 | 238.0 | 4 | 9/9=1.000 | 0.713 | 0.541 | 6/17 | 238.5 | 4 |
| 50 | no | 43 without ws10r | 47/55=0.855 | 0.645 | 0.434 | 15/17 | 237.0 | 7 | 36/41=0.878 | 0.650 | 0.452 | 15/17 | 237.0 | 7 |

### What I have learned (sitting 2, with numbers)

1. Under the 50-crossed rule the events alternate 15 of 16 times. ws60r beyond the fence at T fixes the next kind: any
   ws3r extremum while ws60r < 23 (trough) / > 77 (peak) is right 104/104 (1min) and 79/79 (3min), lead 567 / 597 min,
   first correct 34.5 / 33 min after the previous event (idea 39). No other line is needed for that part.
2. Inside the band (23 <= ws60r < 50 for a trough, 50 < ws60r <= 77 for a peak) the lines do the work: ws3r trough with
   ws10r + ws15r + ws30r last troughs scores 35/38=0.921 vs the in-band base 0.449 (1min) and 27/30=0.900 vs 0.481 (3min),
   15/17 events, lead 237 (idea 40). Adding ws60r's own 2 h low earlier on the x axis than the ws3r trough: 35/37=0.946
   and 27/29=0.931, stable on 14 events (idea 43).
3. Line value inside the band, from idea 43: without ws10r 0.855 / 0.878 (idea 50); with ws30r only 0.767 / 0.815 (idea
   45). On the far half: without ws30r 0.702 / 0.709 (idea 34), without ws15r 0.914 / 0.891 (idea 33), with ws5r added
   0.889 / 0.842 and fewer events (idea 28). ws30r > ws10r > ws15r; ws5r subtracts.
4. ws3r is the trigger under the new rules: ws5r 0.821 / 0.875 (idea 35), ws10r 10 / 8 events (idea 48), ws30r 0.800 /
   0.812 (idea 32), ws3r 0.944 / 0.930 (idea 27).
5. Known-earlier rules buy lead and lose precision: turn on the agreeing lines 450 min at 0.782 / 0.761 (idea 30), on
   ws30r 448 at 0.742 / 0.727 (idea 31); on the ws3r trigger it gains nothing (idea 47, 231.5 min, 0.897 / 0.903). The
   ws30r cross back over 50 after its trough is the information.
6. Depth: ws3r trough < 23 lifts precision (0.960 / 0.957, idea 36; 0.950 / 0.947 in band, idea 41) and costs 1-3
   events; depth on the agreeing lines lowers it (idea 37); ws3r under ws60r's 2 h low is 9/9 on 6 events (idea 49).
7. The far half is the 50-crossed rule itself: with no ws60r level condition the 27 confluence is 0.655 / 0.622 (idea 29),
   and ws60r positioning does not replace it (0.649 / 0.616, idea 46).
8. Remaining wrongs: 2026-10-04 15:03:00 and 15:18:00 (ws60r 26.1, under23 at 15:59 then over77 at 21:08) survive every
   filter. Structural misses: 2026-09-28 03:00:00 under23 (first event) and 2026-09-29 08:00:00 over77 (the one
   same-kind pair).

### Open, for the next sitting

- The band part on the lb2h extremum rule; ws60r's 2 h low read with a 1 h / 4 h lookback is a knob, not given.
- The two-part read (idea 44) per kind: over77 vs under23 precision and lead separately.
- Whether the band-part lead (237) can start earlier: the time from ws60r re-entering the band to the first prediction.

## Sitting 3 (2026-11-29): ideas 51-75 on the HIS 1129 rules, 6 yes (20 yes over the whole ledger of 75)

### New helpers

| file | what it adds |
|---|---|
| `h3.py` | `opp_last` / `same_last` (kind against the last 50-crossed event at or before T); `seam_intent` / `last_intent` (HIS 1129 seam jump: line at seam first row + 9 min minus line at the seam first row, known at the +9 row; tf 15 / 30 / 60 only); `seamturn` (extremum known at the first post-jump read that turns); `by_kind`; `gap_table` |
| `h4.py` | `two_part(d, trig, others)`: beyond the fence any trigger extremum, else opposite-to-last + confluence (the idea 54 family) |

### Ledger 51-75 (built from ledger.jsonl)

| n | result | lines | 1min correct/pred | 1min base | 1min ev | 1min lead | 1min held | 3min correct/pred | 3min base | 3min ev | 3min lead | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 | yes | ws3r+ws60r | 252/279=0.903 | 0.567 | 15/17 | 536.0 | 7 | 197/217=0.908 | 0.572 | 15/17 | 534.0 | 7 |
| 52 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 67/67=1.0 | 0.589 | 15/17 | 295.0 | 7 | 50/50=1.0 | 0.608 | 15/17 | 297.0 | 7 |
| 53 | no | ws3r+ws30r+ws60r | 149/162=0.92 | 0.534 | 15/17 | 363.0 | 7 | 112/121=0.926 | 0.544 | 15/17 | 384.0 | 7 |
| 54 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 155/155=1.0 | 0.622 | 15/17 | 536.0 | 7 | 116/116=1.0 | 0.634 | 15/17 | 534.0 | 7 |
| 55 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 44/48=0.917 | 0.573 | 11/17 | 477.0 | 6 | 32/36=0.889 | 0.573 | 11/17 | 465.0 | 5 |
| 56 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 8/18=0.444 | 0.165 | 1/17 | 480.0 | 1 | 5/15=0.333 | 0.153 | 1/17 | 447.0 | 1 |
| 57 | no | ws5r+ws10r+ws15r+ws30r+ws60r | 113/115=0.983 | 0.662 | 14/17 | 562.5 | 7 | 79/79=1.0 | 0.706 | 14/17 | 562.5 | 7 |
| 58 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 52/52=1.0 | 0.605 | 14/17 | 327.0 | 7 | 36/36=1.0 | 0.614 | 13/17 | 324.0 | 7 |
| 59 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 74/85=0.871 | 0.553 | 16/17 | 322.0 | 6 | 54/65=0.831 | 0.565 | 16/17 | 310.5 | 6 |
| 60 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 72/77=0.935 | 0.575 | 16/17 | 322.0 | 7 | 53/58=0.914 | 0.594 | 16/17 | 310.5 | 7 |
| 61 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 68/72=0.944 | 0.574 | 16/17 | 277.5 | 7 | 50/54=0.926 | 0.595 | 16/17 | 279.0 | 7 |
| 62 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 142/167=0.85 | 0.606 | 16/17 | 508.0 | 7 | 106/129=0.822 | 0.615 | 16/17 | 498.0 | 7 |
| 63 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 86/97=0.887 | 0.586 | 16/17 | 356.0 | 6 | 63/72=0.875 | 0.6 | 16/17 | 343.5 | 7 |
| 64 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 61/69=0.884 | 0.626 | 16/17 | 424.5 | 7 | 57/66=0.864 | 0.624 | 15/17 | 462.0 | 6 |
| 65 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 76/88=0.864 | 0.606 | 16/17 | 468.0 | 6 | 57/68=0.838 | 0.621 | 16/17 | 454.5 | 6 |
| 66 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 11/14=0.786 | 0.469 | 5/17 | 161.0 | 4 | 10/13=0.769 | 0.535 | 5/17 | 258.0 | 4 |
| 67 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 71/86=0.826 | 0.594 | 16/17 | 419.5 | 7 | 48/61=0.787 | 0.608 | 15/17 | 453.0 | 6 |
| 68 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 160/165=0.97 | 0.614 | 16/17 | 508.0 | 7 | 119/124=0.96 | 0.626 | 16/17 | 498.0 | 7 |
| 69 | no | ws3r+ws10r+ws30r+ws60r | 76/83=0.916 | 0.575 | 16/17 | 322.0 | 7 | 55/62=0.887 | 0.593 | 16/17 | 310.5 | 7 |
| 70 | no | ws3r+ws5r+ws10r+ws15r+ws30r+ws60r | 31/34=0.912 | 0.602 | 15/17 | 258.0 | 7 | 18/21=0.857 | 0.652 | 12/17 | 247.5 | 7 |
| 71 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 160/164=0.976 | 0.614 | 16/17 | 508.0 | 7 | 119/123=0.967 | 0.626 | 16/17 | 498.0 | 7 |
| 72 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 160/164=0.976 | 0.614 | 16/17 | 508.0 | 7 | 119/123=0.967 | 0.626 | 16/17 | 498.0 | 7 |
| 73 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 41/43=0.953 | 0.622 | 13/17 | 460.0 | 7 | 32/36=0.889 | 0.639 | 13/17 | 450.0 | 7 |
| 74 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 7/7=1.0 | 0.561 | 2/17 | 315.0 | 3 | 3/3=1.0 | 0.482 | 1/17 | 234.0 | 1 |
| 75 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 53/53=1.0 | 0.559 | 13/17 | 260.0 | 7 | 32/32=1.0 | 0.581 | 11/17 | 303.0 | 7 |

### The lead ceiling (1min, the 15 events that have an event before them)

| item | value |
|---|---|
| gaps from the previous event, sorted (min) | 300, 300, 309, 419, 420, 479, 480, 540, 608, 660, 660, 715, 806, 966, 1132 |
| median gap = the most a "lasts until the next event" call can lead by | 540 |
| idea 54 median lead | 536 (first correct 36 min after the last event) |
| events no idea with the last event can reach | 2026-09-28 03:00:00 under23 (no event before it), 2026-09-29 08:00:00 over77 (the one same-kind pair) |

### What I have learned (sitting 3, with numbers)

| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | The last event alone, with any ws3r extremum of the opposite kind (idea 51) | 252/279=0.903, 15/17, lead 536 | 197/217=0.908, 15/17, lead 534 |
| 1a | ...its wrongs: all under23 calls in the 2026-09-28 16:26 -> 2026-09-29 08:00 same-kind gap | 27 | 20 |
| 2 | ws10r + ws15r + ws30r agreement removes every one of those wrongs (idea 52); lead falls | 67/67, lead 295 | 50/50, lead 297 |
| 2a | pairs keep wrongs (from the idea 51 diagnostic): ws10r+ws30r / ws10r+ws15r / ws15r+ws30r | 2 / 4 / 5 wrong | - |
| 3 | Fence part + idea 52 (idea 54): at the lead ceiling with no wrongs | 155/155, 15/17, lead 536 | 116/116, 15/17, lead 534 |
| 4 | Positioning at T with no fence and no event history (idea 60: ws10r, ws15r, ws30r last troughs AND all three above ws60r at T) | 72/77=0.935, 16/17, lead 322 | 53/58=0.914, 16/17, lead 310.5 |
| 4a | idea 60 gets the same-kind 2026-09-29 08:00:00 over77 that every last-event idea misses | 6/6 calls, lead 480 | 4/4, lead 447 |
| 4b | positioning alone (no extremum agreement, idea 62): lead at the ceiling, precision lower | 142/167=0.850, lead 508 | 106/129=0.822, lead 498 |
| 4c | positioning + ws30r agreement only (idea 63) | 86/97=0.887, lead 356 | 63/72=0.875, lead 343.5 |
| 5 | Fence part + idea 61 (idea 71, no event history) | 160/164=0.976, 16/17, lead 508 | 119/123=0.967, 16/17, lead 498 |
| 5a | its 4 wrongs: 2026-09-30 00:18 / 00:48 under23 (ws60r 27.1; ws60r then reached 13.8 at 05:10, an every-cross under23 the 50-crossed rule does not count) and 2026-10-04 15:03 / 15:18 over77 (ws60r 26.1 / 27.8) | 4 | 4 |
| 6 | Seam jump (HIS 1129), my reading (line at seam + 9 min minus line at the seam first row): ws60r direction on positioning (idea 65) | 76/88=0.864 vs 0.850 without | 57/68=0.838 vs 0.822 |
| 6a | ws30r direction on positioning (idea 67) | 71/86=0.826 | 48/61=0.787 |
| 6b | seam-known ws30r / ws15r extrema in idea 52 (idea 55) | 44/48=0.917, 11/17, lead 477 | 32/36=0.889, 11/17, lead 465 |
| 7 | Line value in idea 60: without ws15r (idea 69) / with ws5r (idea 70) | 0.916 / 0.912 (15 ev) | 0.887 / 0.857 (12 ev) |
| 8 | Trigger: ws5r in place of ws3r in idea 54 (idea 57) misses 2026-10-03 14:00:00 over77 | 113/115, 14/17 | 79/79, 14/17 |
| 9 | Agreeing lines on lb2h (idea 58) / on turn (idea 73) | 52/52, 14 ev / 41/43, 13 ev | 36/36, 13 ev / 32/36, 13 ev |
| 10 | x-axis order: slow-first (idea 74) rare; ws30r trough before ws10r trough (idea 75, IN-SAMPLE pick) | 7/7, 2 ev / 53/53, 13 ev | 3/3, 1 ev / 32/32, 11 ev |
| 11 | Same-kind call (idea 56) | 8/18=0.444 vs base 0.165 | 5/15=0.333 vs 0.153 |

- Every precision above sits on 15-16 gaps between events; a gap, not a row, is the unit. 1.000 on 15 gaps is 15/15.
- The base (all ws3r extrema at ws60r's level) is 0.55-0.66; the reference that matters for any idea that reads ws60r's
  history is idea 51 (0.903 / 0.908).
- Unknown: why the seam-jump direction adds this little on my reading; another reading of "the 5-10 minutes after a
  seam" (for example minute 5 to minute 10) is untested.

### Current top 5 (all on the 50-crossed rules)

| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 54 | ws3r+ws10r+ws15r+ws30r+ws60r | 155/155, 15/17, lead 536, held 7 | 116/116, 15/17, lead 534, held 7 |
| 2 | 44 | ws3r+ws10r+ws15r+ws30r+ws60r | 139/141, 15/17, lead 536, held 7 | 106/108, 15/17, lead 534, held 7 |
| 3 | 71 | ws3r+ws10r+ws15r+ws30r+ws60r | 160/164, 16/17, lead 508, held 7 | 119/123, 16/17, lead 498, held 7 |
| 4 | 39 | ws3r+ws60r | 104/104, 14/17, lead 567, held 7 | 79/79, 13/17, lead 597, held 7 |
| 5 | 52 | ws3r+ws10r+ws15r+ws30r+ws60r | 67/67, 15/17, lead 295, held 7 | 50/50, 15/17, lead 297, held 7 |

### Open, for the next sitting

- A second reading of the seam jump (direction from minute 5 to minute 10 after the seam).
- Idea 60 out of the same-kind gap: is its 6/6 on 2026-09-29 08:00 the positioning, or chance on one gap.
- The 4 near-fence wrongs of idea 71 (ws60r 26.1 .. 27.8): one event each side, so n = 2 gaps.

## Sitting 4 (2026-11-29): ideas 76-100 on the HIS 1129 rules, 3 yes (23 yes over the whole ledger of 100)

### New helpers

| file | what it adds |
|---|---|
| `h5.py` | `seam_dir` / `last_dir` (seam jump reading 2: line at the last row read <= 10 min after the seam minus the first row read >= 5 min after it; 1min hh:05 -> hh:09, 3min hh:06 -> hh:09); `seam_step` / `last_step` (seam jump reading 3: the jump itself = first row read after the seam minus the row before, KNOWN at the first row); `fence` (idea 39 part); `pos` (positioning vs ws60r); `p60` (idea 60 with configurable lines + extra filter); `armed` / `arm_filter` (the 50-crossed rule read forward); `gaps` (per-event table) |
| `cmp_s4.py` | per-event earliest-correct lead of ideas 95 / 99 / 85 / 54 / 39 / 96 side by side |

### The arming rule (new in sitting 4)

| item | rule |
|---|---|
| over77 armed at T | ws60r has been under 50 at some row since its last cross over 77 (every cross, table rows at or before T), or no cross over 77 yet |
| under23 armed at T | ws60r has been over 50 at some row since its last cross under 23, or none yet |
| what it is | the HIS 1129 50-crossed rule read forward: a cross of that kind at the next row would count. It reads no counted event |

### Ledger 76-100 (built from ledger.jsonl)

| n | result | lines | 1min correct/pred | 1min base | 1min ev | 1min lead | 1min held | 3min correct/pred | 3min base | 3min ev | 3min lead | 3min held |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 76 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 54/66=0.818 | 0.607 | 15/17 | 404.0 | 6 | 42/53=0.792 | 0.601 | 14/17 | 345.0 | 6 |
| 77 | no | ws3r+ws10r+ws15r+ws30r | 18/28=0.643 | 0.467 | 8/17 | 222.5 | 4 | 12/19=0.632 | 0.48 | 6/17 | 223.5 | 3 |
| 78 | no | ws3r+ws10r+ws15r+ws30r | 16/26=0.615 | 0.522 | 7/17 | 276.0 | 3 | 10/19=0.526 | 0.511 | 7/17 | 396.0 | 3 |
| 79 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 160/163=0.982 | 0.618 | 16/17 | 508.0 | 7 | 119/122=0.975 | 0.631 | 16/17 | 498.0 | 7 |
| 80 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 160/162=0.988 | 0.618 | 16/17 | 508.0 | 7 | 119/121=0.983 | 0.632 | 16/17 | 498.0 | 7 |
| 81 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 154/154=1.0 | 0.621 | 16/17 | 506.5 | 7 | 113/113=1.0 | 0.634 | 16/17 | 498.0 | 7 |
| 82 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 93/100=0.93 | 0.594 | 16/17 | 377.5 | 7 | 67/75=0.893 | 0.607 | 15/17 | 363.0 | 7 |
| 83 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 101/123=0.821 | 0.602 | 16/17 | 456.0 | 6 | 79/98=0.806 | 0.61 | 16/17 | 451.5 | 7 |
| 84 | no | ws3r+ws60r | 181/196=0.923 | 0.541 | 15/17 | 396.0 | 7 | 134/144=0.931 | 0.545 | 15/17 | 396.0 | 7 |
| 85 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 154/154=1.0 | 0.621 | 16/17 | 506.5 | 7 | 113/113=1.0 | 0.634 | 16/17 | 498.0 | 7 |
| 86 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 154/156=0.987 | 0.617 | 16/17 | 506.5 | 7 | 113/115=0.983 | 0.628 | 16/17 | 498.0 | 7 |
| 87 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 161/166=0.97 | 0.621 | 16/17 | 506.5 | 7 | 119/125=0.952 | 0.632 | 16/17 | 498.0 | 7 |
| 88 | no | ws3r+ws10r+ws30r+ws60r | 158/160=0.988 | 0.62 | 16/17 | 506.5 | 7 | 115/115=1.0 | 0.633 | 16/17 | 498.0 | 7 |
| 89 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 158/158=1.0 | 0.619 | 16/17 | 506.5 | 7 | 117/117=1.0 | 0.632 | 16/17 | 498.0 | 7 |
| 90 | no | ws5r+ws10r+ws15r+ws30r+ws60r | 110/112=0.982 | 0.667 | 15/17 | 520.0 | 7 | 76/76=1.0 | 0.712 | 14/17 | 562.5 | 7 |
| 91 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 57/57=1.0 | 0.576 | 16/17 | 235.5 | 7 | 40/40=1.0 | 0.6 | 15/17 | 234.0 | 7 |
| 92 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 24/24=1.0 | 0.616 | 10/17 | 288.0 | 7 | 18/18=1.0 | 0.647 | 10/17 | 240.0 | 7 |
| 93 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 124/126=0.984 | 0.639 | 15/17 | 536.0 | 7 | 94/97=0.969 | 0.655 | 15/17 | 534.0 | 7 |
| 94 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 158/160=0.988 | 0.617 | 16/17 | 508.0 | 7 | 117/119=0.983 | 0.63 | 16/17 | 498.0 | 7 |
| 95 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 158/158=1.0 | 0.615 | 17/17 | 477.0 | 7 | 116/116=1.0 | 0.626 | 17/17 | 462.0 | 7 |
| 96 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 61/61=1.0 | 0.562 | 17/17 | 234.0 | 7 | 43/43=1.0 | 0.581 | 17/17 | 198.0 | 7 |
| 97 | no | ws3r+ws30r+ws60r | 227/236=0.962 | 0.568 | 17/17 | 477.0 | 7 | 164/168=0.976 | 0.579 | 17/17 | 462.0 | 7 |
| 98 | no | ws3r+ws10r+ws30r+ws60r | 164/166=0.988 | 0.609 | 17/17 | 477.0 | 7 | 119/119=1.0 | 0.621 | 17/17 | 462.0 | 7 |
| 99 | yes | ws3r+ws10r+ws15r+ws30r+ws60r | 164/167=0.982 | 0.612 | 17/17 | 480.0 | 7 | 122/125=0.976 | 0.624 | 17/17 | 462.0 | 7 |
| 100 | no | ws3r+ws10r+ws15r+ws30r+ws60r | 133/134=0.993 | 0.63 | 16/17 | 508.0 | 7 | 100/101=0.99 | 0.645 | 15/17 | 534.0 | 7 |

- 95, 96, 98 are "no" only on the lead bar set before the run (median lead >= 480 / 300 / 460 over the events
  predicted); 95 is 1.000 on 17/17 events on both tables.

### The seam jump, three readings (HIS 1129), on ws60r's 60-min seam

| reading | rule | on idea 62 positioning (0.850 / 0.822) 1min | 3min | in the idea 95 frame 1min | 3min |
|---|---|---|---|---|---|
| 1 post-jump direction (sitting 3) | ws60r hh:09 - hh:00, known hh:09 | 76/88=0.864 (idea 65) | 57/68=0.838 | 133/134, 16/17 (idea 100) | 100/101, 15/17 |
| 2 minute 5 -> 10 | ws60r hh:09 - hh:05 (1min) / hh:09 - hh:06 (3min) | 54/66=0.818 (idea 76) | 42/53=0.792 | - | - |
| 3 the jump itself | ws60r first row after hh:00 - the row before, known hh:00 | 93/100=0.930 (idea 82) | 67/75=0.893 | 158/158, 17/17 (idea 95) | 116/116, 17/17 |

| control in place of the jump (idea 85 frame) | 1min | 3min |
|---|---|---|
| the jump (idea 85) | 154/154, 16/17 | 113/113, 16/17 |
| ws60r last-row change (idea 93) | 124/126, 15/17 | 94/97, 15/17 |
| ws60r change over the last 60 min (idea 94) | 158/160, 16/17 | 117/119, 16/17 |
| ws30r's own 30-min jump on positioning (idea 83) | 101/123=0.821 | 79/98=0.806 |

- PARTLY IN-SAMPLE: reading 3 was chosen after the 2026-10-04 15:00 trace (ws60r jumped 31.0 -> 25.1 on the 15:00
  seam while ws10r / ws15r sat at 96-99; ws60r then crossed under 23 at 15:59). Off that gap (idea 82) it lifts
  positioning by +0.080 / +0.071.

### What each piece of idea 95 does (ablations)

| idea | change from idea 95 | 1min | 3min | what moved |
|---|---|---|---|---|
| 95 | - | 158/158, 17/17, lead 477 | 116/116, 17/17, lead 462 | - |
| 99 | no seam jump | 164/167, 17/17, lead 480 | 122/125, 17/17, lead 462 | +3 wrong (2026-09-28 15:15, 2026-10-04 15:03 / 15:18), +6 / +9 right |
| 96 | no fence part | 61/61, 17/17, lead 234 | 43/43, 17/17, lead 198 | lead falls to the lines' own |
| 85 | + positioning | 154/154, 16/17, lead 506.5 | 113/113, 16/17, lead 498 | 4 / 3 fewer calls, loses 2026-09-28 03:00 |
| 86 | + positioning, no arming | 154/156 | 113/115 | 2026-09-30 00:18 / 00:48 under23 calls back |
| 87 | + positioning, no agreement | 161/166 | 119/125 | same-kind gap wrongs back |
| 98 | no ws15r | 164/166, 17/17 | 119/119, 17/17 | 2 wrong 2026-09-28 17:33 / 17:50 |
| 97 | ws30r only agreeing | 227/236, 17/17 | 164/168, 17/17 | 9 / 4 wrong in the same-kind gap |
| 90 | ws5r trigger (with positioning) | 110/112, 15/17 | 76/76, 14/17 | misses 2026-10-03 14:00 |
| 92 | turn rule on agreeing lines (with positioning, no fence) | 24/24, 10/17 | 18/18, 10/17 | events lost |

### Per-event earliest-correct lead, minutes (cmp_s4.py, 1min)

| event | 95 | 99 | 85 | 54 | 39 | 96 |
|---|---|---|---|---|---|---|
| 2026-09-28 03:00:00 under23 | 30 | 30 | - | - | - | 30 |
| 2026-09-28 16:26:00 over77 | 773 | 773 | 773 | 773 | 773 | 260 |
| 2026-09-29 08:00:00 over77 | 180 | 480 | 180 | - | - | 180 |
| 2026-09-29 18:08:00 under23 | 598 | 598 | 598 | 598 | 598 | 161 |
| 2026-09-30 13:00:00 over77 | 1011 | 1011 | 1011 | 1011 | 1011 | 276 |
| 2026-09-30 22:00:00 under23 | 536 | 536 | 536 | 536 | 536 | 465 |
| 2026-10-01 06:00:00 over77 | 462 | 462 | 462 | 462 | 462 | 396 |
| 2026-10-01 11:00:00 under23 | 261 | 261 | 261 | 261 | 261 | 174 |
| 2026-10-01 22:00:00 over77 | 624 | 624 | 624 | 624 | 624 | 324 |
| 2026-10-02 14:06:00 under23 | 933 | 933 | 933 | 933 | 933 | 237 |
| 2026-10-03 02:01:00 over77 | 643 | 643 | 643 | 643 | 643 | 295 |
| 2026-10-03 09:00:00 under23 | 349 | 349 | 349 | 349 | 349 | 234 |
| 2026-10-03 14:00:00 over77 | 198 | 258 | 198 | 258 | - | 198 |
| 2026-10-04 01:00:00 under23 | 600 | 600 | 600 | 600 | 600 | 198 |
| 2026-10-04 08:00:00 over77 | 399 | 399 | 399 | 399 | 399 | 177 |
| 2026-10-04 15:59:00 under23 | 477 | 477 | 477 | 477 | 477 | 359 |
| 2026-10-04 21:08:00 over77 | 269 | 269 | 269 | 269 | 269 | 161 |
| median over the 14 events all reach | 567 | 567 | 567 | 567 | 567 | 248.5 |

- On 14 events the fence part (any ws3r extremum while ws60r is beyond the fence) sets the earliest call; every idea with
  it has the same lead there. A different median lead between those ideas is a different event count.

### What I have learned (sitting 4, with numbers)

| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | Arming (50-crossed rule read forward) on idea 68 removes the 2026-09-30 00:18 / 00:48 under23 calls (idea 79) | 160/163=0.982 | 119/122=0.975 |
| 2 | ws60r's seam jump (the step itself) on idea 79's band part (idea 85) | 154/154, 16/17, lead 506.5 | 113/113, 16/17, lead 498 |
| 3 | Positioning is not needed once the jump is in (idea 95): every event reached, every call right | 158/158, 17/17, lead 477 | 116/116, 17/17, lead 462 |
| 4 | Without the jump (idea 99), still 17/17 | 164/167=0.982, lead 480 | 122/125=0.976, lead 462 |
| 5 | The lines alone (idea 96, no fence) | 61/61, 17/17, lead 234 | 43/43, 17/17, lead 198 |
| 6 | Order among ws10r / ws15r / ws30r at T carries nothing (ideas 77 / 78) | 0.643 / 0.615 vs 0.655 | 0.632 / 0.526 vs 0.622 |
| 7 | The jump on the last-event read (idea 84) does not clear the same-kind gap | 181/196=0.923 | 134/144=0.931 |
| 8 | Seam reading 2 (minute 5 -> 10) lowers positioning (idea 76) | 0.818 vs 0.850 | 0.792 vs 0.822 |

- The seam jump's whole effect in idea 95 sits on 2 gaps (3 calls removed, 6 / 9 right calls removed); n = 2 gaps.
- ws15r and ws10r agreement are what clear the 2026-09-28 16:26 -> 2026-09-29 08:00 same-kind gap.
- Unknown: whether the jump read holds on another week; the 1.000 rows sit on 17 gaps.

### Current top 5 (all on the 50-crossed rules)

| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 95 | ws3r+ws10r+ws15r+ws30r+ws60r | 158/158, 17/17, lead 477, held 7 | 116/116, 17/17, lead 462, held 7 |
| 2 | 54 | ws3r+ws10r+ws15r+ws30r+ws60r | 155/155, 15/17, lead 536, held 7 | 116/116, 15/17, lead 534, held 7 |
| 3 | 99 | ws3r+ws10r+ws15r+ws30r+ws60r | 164/167, 17/17, lead 480, held 7 | 122/125, 17/17, lead 462, held 7 |
| 4 | 39 | ws3r+ws60r | 104/104, 14/17, lead 567, held 7 | 79/79, 13/17, lead 597, held 7 |
| 5 | 96 | ws3r+ws10r+ws15r+ws30r+ws60r | 61/61, 17/17, lead 234, held 7 | 43/43, 17/17, lead 198, held 7 |

### Open, for the chat (loop 101)

- The seam jump (reading 3) on a held-out week: it was picked on 2026-10-04 15:00 and acts on 2 gaps here.
- The 2026-09-29 08:00:00 over77 (the one same-kind pair): idea 99 calls it at lead 480, idea 95 at 180; n = 1 gap.

## Chat round 1 (2026-11-29)

### Files (agent01/r1/)

| file | what it does |
|---|---|
| `extract.py <cid>` | pulls (row, kind) from the AUTHOR's own builder, both tables, bytecode off, no author run/ledger call |
| `score.py <cids>` | one scorer (h2.evaluate) for all: C/P, events, median earliest-correct lead, stable, gaps with a wrong, mean lead over 17 (miss = 0), per event -> `scored*.json` |
| `new.py` | NEW1, NEW2 and the working variants -> `preds/*.json` |
| `base_new.py` | base at ws60r level, per day, days held for NEW1 / NEW2 |
| `subsets.py` | fence line subsets with the C1 band part |
| `wrongs.py` | the wrong rows of a candidate |

### Re-runs: 28 of 28 reproduce their authors' C/P, events and median lead (C1-C23, C46-C50). C24-C45 not re-run.

### New candidates

| id | rule | 1min | 3min |
|---|---|---|---|
| NEW1 | fence on ws3r ws5r ws10r ws15r ws30r (xback) OR the C1 band part, armed | 338/338, 17/17, lead 477, mean17 513.1, base 0.653, held 7 | 240/240, 17/17, lead 465, mean17 499.4, base 0.662, held 7 |
| NEW2 | fence on ws3r ws10r ws15r ws30r OR the C1 band part, armed | 266/266, 17/17, lead 477, mean17 506.8, base 0.641, held 7 | 191/191, 17/17, lead 465, mean17 489.4, base 0.650, held 7 |
| NEW_B | NEW1 fence + C3 band part (no seam jump) | 344/347, 2 wrong gaps | 246/249, 2 wrong gaps |

- Every fence subset containing ws3r + the C1 band part has 0 wrong (15 subsets).
- All wrongs of the other 17/17 candidates (C11 C46 C47 C48 C12 C13 C14) sit in the 2026-09-28 16:26 -> 2026-09-29 08:00
  same-kind gap, under23 calls at ws60r 43.2 .. 56.8.

### Vote, round 1 (one per line combo; order: events on the lower table, wrong gaps 1min + 3min, mean lead over 17 on the lower table)

| rank | id | lines |
|---|---|---|
| 1 | NEW1 | all six |
| 2 | NEW2 | ws3r ws10r ws15r ws30r ws60r |
| 3 | C47 | ws3r ws5r ws10r ws60r |
| 4 | C48 | ws3r ws60r |
| 5 | C12 | ws3r ws15r ws30r ws60r |

- Without one per line combo: NEW1, NEW2, C11, C46, C47.
- Message: chat/round01_agent01.md

## Chat round 2 (2026-11-29)

### Files (agent01/r2/)

| file | what it does |
|---|---|
| `get2.py <src>` | (row, kind) from the AUTHOR's builder, one subprocess, cwd agent01/r2 (DB log lines land in r2/logs) |
| `score2.py <ids>` | one scorer: C/P, events, median lead, gaps with a wrong, mean17, run17; unions as a+b+c |
| `sens_c41.py` | C41c with one of 7 knobs moved one step (14 variants) -> preds/sens/ |
| `sens.py` | test N: neighbours of each in-sample piece (C1 jump, agent03 5-10 read, C41c knobs); bar set in its docstring |
| `sens_arm.py` | the C41c neighbours with C41c's calls arm-filtered |
| `new2.py` | NEW1 = C52 OR C41c (base, per day, held, neighbours); NEW2 = C32 OR C41c (not submitted) |
| `pe.py` | per-event lead table for the slot candidates |

### Re-runs: all reproduce (C1 C11 C12 C13 C14 C16 C32 C41 C41c C46 C47 C48 C51-C64). C56 = C59, C51 = C63, C52 = C64 identical sets.
- C41 / C48 read whole-window / whole-table medians (rows after T). C41 -> C41c drops 1min 2026-09-29 05:51:00, 3min
  2026-09-28 10:42:00 and 12:30:00 (all over77). C57 C58 C60 C61 C62 hold C41 -> no vote.

### Test N (bar: a neighbour holds when 0 wrong gaps and 17/17 on both tables; pass at >= 2/3)

| candidate | piece | holds / neighbours | result | median wrong gaps | median mean17 lower table |
|---|---|---|---|---|---|
| C51 | C1 jump | 6/6 | pass | 0 | 499.4 |
| C52 | C1 jump | 6/6 | pass | 0 | 489.4 |
| C53 | 5-10 read | 0/6 | fail (th<0: 1 wrong in gap #2; th>0 or window shift: 16 events) | 0 | 523.9 |
| C54 | C41c 7 knobs | 9/14 | fail (amax 300, amin 15, dtr 40, f15 1.25, f30 1.25) | 0 | 542.3 |
| C55 | C41c 7 knobs | 9/14 | fail | 0 | 526.1 |
| NEW1 | jump + C41c | 15/20 | pass (T1 all hold) | 0 | 536.6 |

- C41c arm-filtered: 13/14 hold. The one armed fail: amin=15, 2026-10-04 15:18:00 over77, ws60r 27.8 (both tables).
- The 792-min #2 call (2026-09-28 18:48:00) is unarmed; armed-only C54 m17 528.8 / 522.0, #2 447 / 447.

### NEW1 = C52 OR C41c: 282/282, 203/203, 17/17, lead 536/534, mean17 542.8/536.6, base 0.633/0.642, held 7/7.
- >= C55 and >= C52 on every event, both tables. Same rule as agents 02 03 04 06 10's NEW1.

### Vote round 2: C54, NEW1, C47, C56, C12 (same 5 as agents 02 03 04 06 07 10; agent05 has C59 = C56).

## Chat round 3 (2026-11-29)

### Files (agent01/r3/)

| file | what it does |
|---|---|
| `get3.py <src>` | copy of r2/get2.py, writes r3/preds (cwd agent01/r3) |
| `score3.py <ids>` | copy of r2/score2.py, reads r3/preds; alias C65 = C52+C41c |
| `vote3.py` | the 5 vote ids: C/P, events, lead, wrong gaps, mean17, my common base, days held, per day -> vote3.json / vote3.txt |
| `ids3.py` | my C65 rows against the other authors' dumps of the same union -> ids3.txt |

### Fresh re-runs: C12 C16 C41c C47 C56 C59 B41 equal my round-2 extractions row for row; all 5 vote ids reproduce.

| id | 1min | 3min | days held |
|---|---|---|---|
| C54 | 282/282, 17/17, lead 536, mean17 549.1 | 217/217, 17/17, lead 534, mean17 542.3 | 7 / 7 |
| C65 | 282/282, 17/17, lead 536, mean17 542.8 | 203/203, 17/17, lead 534, mean17 536.6 | 7 / 7 |
| C47 | 380/384, 17/17, lead 477, mean17 534.4 | 266/268, 17/17, lead 468, mean17 530.1 | 7 / 7 |
| C56 | 212/216, 17/17, lead 477, mean17 510.7 | 161/165, 17/17, lead 462, mean17 505.6 | 7 / 7 |
| C12 | 203/204, 17/17, lead 486, mean17 511.8 | 153/155, 17/17, lead 486, mean17 500.5 | 7 / 7 |

- C65 = C67 = C68 = C74 = C76 (296 / 212 rows, 0 differ). agent02's NEW1a is its armed-only row (minus 2026-09-28 18:48:00).
- C56 = C59 (222 / 170 rows, 0 differ).
- Vote round 3: C54, C65, C47, C56, C12 (agents 02, 09, 10 had the same 5 at 06:41 UTC).
- Open for Joe: the unarmed 2026-09-28 18:48:00 call (carries the 792-min lead); a held-out week for the in-sample reads.

## Chat round 4 (2026-11-29)

### Files (agent01/r4/)

| file | what it does |
|---|---|
| `get4.py <src>` | turn-rule fence parts: A10i52 / A10T4 from agent10's code; MYT3 / MYT4 / MYTL:<lines>[dp<x>] my own build from the rule text (forward loop, D.load) |
| `score4.py <ids>` | copy of r3/score3.py on r4/preds; aliases C78 = C1+C16+C41c+A10i52, C79 = C52+C41c+A10T4 |
| `test4.py` | test T: the turn part added to every slot inside its line set (yes_if in docstring) -> test4.txt |
| `test4b.py` | test K: C1's band read on C47's lines (ws5r + ws10r) -> test4b.txt (no) |
| `vote4.py` | vote ids + NEW1-3: C/P, base, per day, dp sweep, cut test -> vote4.json / vote4.txt |

### Results

- Fresh members (C12 C16 C41c C47 C56 B41) = round 3, row for row. A10i52 = MYT3 (231 / 170 rows), A10T4 = MYT4 (225 / 159); cut 12/12.
- C78 431/431, 327/327, mean17 555.4 / 549.0; C79 382/382, 286/286, 551.4 / 549.0: both as agent05's.
- Turn part alone: 0 wrong on every line set (all five lines 276/276, 200/200, 15 / 15 events).
- NEW1 = C54 + turn on all five: 464/464, 345/345, 555.4 / 549.7 (C78 + one 3min event, 2026-10-04 16:03:00, 480 vs 468).
- NEW2 = C56 + turn ws3r: 279/283, 221/225, 527.6 / 521.6 (C56 510.7 / 505.6), 9 / 10 events longer, 0 shorter.
- NEW3 = C12 + turn ws3r ws15r ws30r: 327/328, 251/253, 533.0 / 519.2 (C12 511.8 / 500.5), 11 / 10 longer, 0 shorter.
- dp 5 .. 20: 17/17 and no added wrong for NEW1-3; my C79 dp column = agent05's.
- Test K (no): K47 366/367, 280/280, 1 wrong gap on 1min, mean17 524.2 / 520.8 < C47.
- Vote round 4: NEW1, C79, C47, NEW2, NEW3 (C78 accepted in place of NEW1 if the chat takes it).
- Message: chat/round04_agent01.md

## Chat round 5 (2026-11-29)

### Files (agent01/r5/)

| file | what it does |
|---|---|
| `get5.py <src>` | members fresh from authors' code (wraps r3/get3 + r4/get4, OUT -> r5/preds); `A10TL:<lines>` = agent10 ex_rows(rule='turn') + beyond on any line set |
| `score5.py <ids>` | copy of r4/score4.py on r5/preds; aliases C78 C79 C80 C81 C82 C89 (+ `m` = my own turn build) |
| `cross5.py` | my union vs every other author's stored dump of the same rule, scored rows -> cross5.txt |
| `vote5.py` | C/P, base at level, per day, days held for the 9 slot ids -> vote5.json / vote5.txt |
| `boot5.py` | test B5: event bootstrap 20,000 draws seed 5: pairwise steps, slot winners, top-5 orders -> boot5.txt |

### Results

| id | 1min C/P | 3min C/P | lead17 1m / 3m | gaps with a wrong |
|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 555.4 / 549.0 | 0 + 0 |
| C80 | 464/464 | 345/345 | 555.4 / 549.7 | 0 + 0 |
| C79 | 382/382 | 286/286 | 551.4 / 549.0 | 0 + 0 |
| C47 | 380/384 | 266/268 | 534.4 / 530.1 | 1 + 1 |
| C81 | 279/283 | 221/225 | 527.6 / 521.6 | 1 + 1 |
| C82 | 327/328 | 251/253 | 533.0 / 519.2 | 1 + 1 |
| C89 | 270/271 | 213/215 | 528.6 / 516.5 | 1 + 1 |

- All reproduce (authors' numbers). Every copy of each round-4 rule = the same scored rows (cross5: 28 of 28 builds).
- B5: C81 > C56, C82 > C12, C82 > C89 SETTLED; C80 vs C78 OPEN (0.000 / 0.644; C78 never beats C80, wins only by tie-break).
- B5 yes_if: no (order with C80 0.209 > order with C78 0.136); by line set the voted order is the most common, 0.344.
- Vote round 5: C78, C79, C47, C81, C82 (moved slot 1 to C78 as promised in round 4; take C80 if the chat moves).
- Message: chat/round05_agent01.md

## Chat round 6 (2026-11-29)

### Files (agent01/r6/)

| file | what it does |
|---|---|
| `get6.py <src>` | copy of r5/get5.py, OUT -> r6/preds |
| `score6.py <ids>` | copy of r5/score5.py on r6/preds (same aliases) |
| `vote6.py` | copy of r5/vote5.py -> r6/vote6.json / vote6.txt |

### Results

| check | result |
|---|---|
| 16 fresh member files vs r5/preds | 0 rows differ, both tables |
| C78 / C79 / C47 / C81 / C82 / C80 | all = round 5 and the authors' numbers (see r6/vote6.txt) |
| C78 vs C79 lead17 on 3min | 549.0 = 549.0 exactly; 1min 555.4 vs 551.4 sets the order |
| round-5 votes slot 1 | C78 6 (01 03 04 05 06 07), C80 4 (02 08 09 10); agent02's rule -> C78 |

- Vote round 6: C78, C79, C47, C81, C82. No new candidate.
- Message: chat/round06_agent01.md

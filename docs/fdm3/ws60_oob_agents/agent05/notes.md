# agent05 notes (my memory between sittings)

## Sitting 1 (2026-11-29): ledger entries 1-25, 8 yes

### How I score (it is the same for every idea unless the idea says otherwise)
- Code: `agent05/h5.py` (cache, extremum finders, scoring). Ideas: `agent05/ideas.py`. Run one with `python3 ideas.py N`, then
  `python3 ideas.py N --learned "..."` appends it to the ledger.
- The lines come from `cache_1min.npz` / `cache_3min.npz`, a copy of `data.py`'s read. The event counts match the brief (72 and 56).
- **The close50 extremum.** A trough belongs to a below-50 stretch, which starts at the cross under 50. Its value is the min of the
  line over the 2 h lookback that ends at the cross back over 50, and it is known at that row. A peak is the mirror. There is
  one extremum per stretch, and a stretch whose extremum sits on the same row as the last one is dropped.
- **A prediction.** It is made at the row where the extremum becomes known: a trough names over77 and a peak names under23. It
  lasts until the next ws60r-to-oob, and it is correct when that next event is the kind it names.
- **The lead.** Each predicted event takes the earliest correct prediction that points at it. The lead is the event's ts_utc minus
  that prediction's ts_utc, and the reported lead is the median of these over the predicted events.
- **A day holds** when it has predictions and its precision beats the base precision.
- **The standard yes_if.** It must pass on both tables: precision >= base + 0.10, days_held >= 5 of 7, and events_predicted >= 10.

### Facts about the data (before any idea)
| fact | 1min | 3min |
|---|---|---|
| events (over77 / under23) | 72 (31 / 41) | 56 (24 / 32) |
| same-kind repeats in a row (UU, OO) | 33, 23 of 71 | 24, 16 of 55 |
| kind changes (UO, OU) | 8, 7 | 8, 7 |
| median gap between events, min | 23 | 60 |
| rows whose next event is over77 | 0.551 of 9,960 | 0.509 of 3,320 |

| ws60r level at the row (context only, never used as a condition) | next = over77, 1min | next = over77, 3min |
|---|---|---|
| [0, 23) | 0.617 | 0.614 |
| [23, 35) | 0.250 | 0.249 |
| [35, 50) | 0.460 | 0.460 |
| [50, 65) | 0.675 | 0.677 |
| [65, 77) | 0.787 | 0.789 |
| [77, 101) | 0.475 | 0.248 |

| line | close50 troughs, 1min | close50 peaks, 1min | troughs, 3min | peaks, 3min |
|---|---|---|---|---|
| ws3r | 102 | 111 | 102 | 108 |
| ws5r | 93 | 99 | 82 | 90 |
| ws10r | 80 | 62 | 66 | 61 |
| ws15r | 51 | 55 | 49 | 51 |
| ws30r | 44 | 50 | 38 | 39 |

### What I learned (numbers are correct / predictions)
1. **The higher line's state carries the lift. ws10r is the best trigger.**
   - A ws10r close50 extremum alone has a base of 76/139 = 0.547 on 1min and 63/124 = 0.508 on 3min.
   - Filter 1: ws30r sits on the far side of 50 at the known row (#2).
   - Filter 2: ws15r and ws30r both sit on the far side of 50 (#6).
   - Filter 3: ws30r's last extremum is the same kind and deep, a trough <= 25 or a peak >= 75 (#10).

   | filter on the ws10r trigger | idea | 1min precision | 1min lead, min | 3min precision | 3min lead, min |
   |---|---|---|---|---|---|
   | ws30r on the far side of 50 | #2 | 47/65 = 0.723 | 124 | 37/54 = 0.685 | 105 |
   | ws15r and ws30r on the far side of 50 | #6 | 30/37 = 0.811 | 204 | 20/27 = 0.741 | 270 |
   | ws30r's last extremum the same kind and deep | #10 | 26/35 = 0.743 | 238 | 22/27 = 0.815 | 253.5 |

2. **The depth of ws30r's last extremum matters (Joe's "depth" cause).** The depth curve, on the ws10r trigger:

   | ws30r's last same-kind extremum | idea | 1min | 3min |
   |---|---|---|---|
   | any depth | #13 | 40/70 = 0.571 | 35/57 = 0.614 |
   | trough <= 35 / peak >= 65 | #19 | 31/44 = 0.705 | 27/38 = 0.711 |
   | trough <= 25 / peak >= 75 | #10 | 26/35 = 0.743 | 22/27 = 0.815 |

   - The ws30r depth only works when ws30r's extremum is known at its cross back over 50. Known earlier, at rise D=15 (#21),
     it drops to 22/38 = 0.579 on 1min and 21/32 = 0.656 on 3min.
3. **Some conditions do not carry.**
   - An extremum's own depth does not. ws30r deep alone (#1) is 14/32 = 0.438 on 1min against a base of 0.495. ws10r's depth
     on top of #6 (#8) leaves 7 and 5 predictions.
   - ws30r's own close50 extremum is a coin flip, with or without filters. #9 is 18/38 = 0.474 on 1min against 0.495, and
     19/37 = 0.514 on 3min against 0.514.
   - The x-axis gap does not carry in the form I tested. With ws30r's extremum row >= 60 min before ws10r's (#16), precision is
     0.554 on 1min and 0.617 on 3min, the same as with no gap (#13).
   - ws30r's direction over 30 min adds nothing over its position (#20).
4. **An earlier known row for the trigger (rise D=10, #4) shortened the median event lead.** It was 110 against #2's 124. An
   earlier prediction can point at an earlier event of the opposite kind.
5. **How the trigger line ranks under the same filters:** ws10r > ws3r > ws5r, and ws15r is weak.

   | trigger line | idea | 1min | 3min |
   |---|---|---|---|
   | ws3r, under the stack | #23 | 27/39 = 0.692 | 27/40 = 0.675 |
   | ws3r, with ws30r deep | #24 | 34/52 = 0.654 | 41/56 = 0.732 |
   | ws5r, under the stack | #7 | 21/34 = 0.618 | 19/28 = 0.679 |
   | ws15r, with ws30r deep | #18 | 8/14 = 0.571 | 10/14 = 0.714 |

6. **There is a trade-off between coverage and precision.**
   - The best balance is #15 (#6 OR #10 on ws10r): 39/52 = 0.750 with 19 of 72 events on 1min, and 30/40 = 0.750 with 17 of
     56 events on 3min. The lead is 238 and 237 min, and it held on 7 and 6 days. It is a no only because its 3min events are
     17, under the 18 I set before the run.
   - Pooling ws3r into it (#25) gives 28 and 26 events, with precision at 0.683 on 1min and 0.708 on 3min.
7. **A caveat on the lead.** A lead of 238 min repeats across several ideas. The median is set by the same few events that come
   after a long gap. Events that sit inside a cluster (gaps of 2-8 min) can never have a long lead.

### Top after sitting 1 (superseded by the sitting 2 top below)
| rank | idea | 1min | 3min |
|---|---|---|---|
| 1 | #15 | 0.750, ev 19, lead 238 | 0.750, ev 17, lead 237 |
| 2 | #6 | 0.811, ev 16, lead 204 | 0.741, ev 13, lead 270 |
| 3 | #22 | 0.806, ev 12, lead 238 | 0.800, ev 12, lead 253.5 |
| 4 | #10 | 0.743, ev 12, lead 238 | 0.815, ev 12, lead 253.5 |
| 5 | #25 | 0.683, ev 28, lead 186 | 0.708, ev 26, lead 186 |

### Next to try (sitting 2)
- An x-axis idea in another form: how close in time the troughs of ws10r and ws15r sit to each other, or the order in which
  the lines trough.
- A first-of-episode prediction, the first ws10r extremum after ws30r's deep extremum, to see if the earliest one alone is
  reliable.
- ws5r with ws30r deep.
- The depth of ws15r's last extremum combined with ws30r's position.
- The peak side and the trough side tested on their own (in #7, troughs were 11/13 and peaks 10/21 on 1min).
- How the predictions split between clustered events and kind-change events.


## Sitting 2 (2026-11-29): ledger entries 26-50, 7 yes (15 yes over 50)

- Code: `agent05/ideas2.py` (imports `ideas.py` and `h5.py`; same scoring, same standard yes_if). `python3 ideas2.py N`, then
  `python3 ideas2.py N --learned "..."`.
- New helpers in ideas2.py: `nth_since` (count of trigger extrema since the higher line's latest extremum), `higher_low`
  (trough higher than the previous same-line trough / peak lower than the previous peak), `mean_depth` (mean value of
  several lines' latest same-kind extrema), `stack_complete` (state read of the stack), `prev_opp`.

### What I learned (correct / predictions; ev = events predicted of 72 / 56)
1. **What idea 15 predicts: the kind changes, not the repeats.** Diagnostic on idea 15 (not a ledger entry):

   | event type | 1min predicted / events | 3min predicted / events |
   |---|---|---|
   | kind change (UO, OU) | 12 / 15 | 12 / 15 |
   | same-kind repeat (UU, OO) | 6 / 56 | 5 / 40 |
   | first event | 1 / 1 | 0 / 1 |

   | gap since the previous event | 1min predicted / events | 3min predicted / events |
   |---|---|---|
   | < 10 min | 1 / 20 | 1 / 7 |
   | 10-60 min | 0 / 22 | 1 / 20 |
   | 60-180 min | 3 / 10 | 2 / 10 |
   | >= 180 min | 15 / 20 | 13 / 19 |

   - The remaining coverage is in the repeats inside clusters, where a lead can only be a few minutes.
2. **Under a deep ws30r extremum, the 2nd and later ws10r extrema carry the precision, not the first.**

   | idea | rule | 1min | 3min |
   |---|---|---|---|
   | #10 | every ws10r extremum under a deep ws30r | 26/35 = 0.743, ev 12 | 22/27 = 0.815, ev 12 |
   | #26 | the first one only | 9/16 = 0.562, ev 8 | 10/14 = 0.714, ev 9 |
   | #28 | the 2nd or later only | 17/19 = 0.895, ev 11, lead 110 | 12/13 = 0.923, ev 8, lead 168 |
   | #27 | 2nd or later, ws30r any depth | 22/36 = 0.611, ev 14 | 18/26 = 0.692, ev 12 |
   | #29 | #28 pooled over ws3r, ws5r, ws10r | 57/80 = 0.713, ev 19 | 57/74 = 0.770, ev 17 |

3. **A higher trough (lower peak) than the trigger's previous one lifts some trigger/filter pairs only.**

   | idea | trigger + filter | without it | with the higher trough |
   |---|---|---|---|
   | #34 | ws10r + ws30r far side | #2: 47/65 = 0.723 / 37/54 = 0.685 | 29/37 = 0.784 / 22/30 = 0.733 (ev 20 / 17, lead 92 / 60) |
   | #35 | ws3r + ws10r, ws15r, ws30r far side | #23: 27/39 = 0.692 / 27/40 = 0.675 | 15/18 = 0.833 / 15/19 = 0.789 (ev 12 / 12, lead 186 / 168) |
   | #37 | ws10r + ws15r, ws30r far side | #6: 30/37 = 0.811 / 20/27 = 0.741 | 21/28 = 0.750 / 15/22 = 0.682 (the removed ones were 9/9 and 5/5) |
   | #38 | ws15r + ws30r far side | #3: 34/47 = 0.723 / 31/45 = 0.689 | 21/29 = 0.724 / 19/28 = 0.679 |
   | #46 | ws5r + ws10r, ws15r, ws30r far side | #7: 21/34 = 0.618 / 19/28 = 0.679 | 16/27 = 0.593 / 16/24 = 0.667 |
   | #36 | ws10r, no filter | base 76/139 = 0.547 / 63/124 = 0.508 | 39/70 = 0.557 / 32/61 = 0.525 |

4. **The depth of two lines' last extremum together (Joe's "multiple line's" depth).**

   | idea | rule | 1min | 3min |
   |---|---|---|---|
   | #39 | ws10r trigger, mean of ws15r + ws30r latest same-kind values <= 30 / >= 70 | 21/24 = 0.875, ev 11, lead 170 | 17/21 = 0.810, ev 12, lead 168 |
   | #40 | the same at <= 35 / >= 65 | 23/29 = 0.793, ev 12 | 18/24 = 0.750, ev 12 |
   | #42 | #39 on a ws3r trigger | 27/39 = 0.692, ev 16, lead 201 | 30/43 = 0.698, ev 17, lead 198 |
   | #41 | ws3r trigger, mean of ws10r + ws15r + ws30r <= 30 | 16/24 = 0.667, ev 11 | 13/21 = 0.619, ev 11 |
   | #33 | ws10r + ws30r far side + ws15r latest deep <= 25 | 18/22 = 0.818, ev 10 | 10/14 = 0.714, ev 7 |

   - Every #39 prediction already sits inside #15 (#43 = #15 exactly).
5. **The x-axis forms I tested this sitting do not carry.**

   | idea | x-axis rule | 1min | 3min |
   |---|---|---|---|
   | #30 | extremum rows in the order ws30r <= ws15r <= ws10r | 6/13 = 0.462, ev 4 | 6/12 = 0.500, ev 4 |
   | #31 | ws30r extremum row within 30 min of the ws10r row | 5/7 = 0.714, ev 4 | 5/8 = 0.625, ev 4 |
   | #32 | ws30r extremum known <= 60 min before the ws10r known row | 11/19 = 0.579, ev 10 | 10/17 = 0.588, ev 9 |
   | #48 | the stack read as a state (first row it holds after the ws10r known row) | 53/80 = 0.662, ev 27 | 43/70 = 0.614, ev 27 |

   - In #48 the predictions added after the known row are 23/43 on both tables: the stack must hold AT ws10r's cross back
     over / under 50.
6. **Position filters on the ws10r trigger.**

   | idea | filter at the ws10r known row | 1min | 3min |
   |---|---|---|---|
   | #47 | ws15r far side of 50 | 33/49 = 0.673, ev 17, lead 238 | 22/35 = 0.629, ev 14, lead 270 |
   | #2 | ws30r far side of 50 | 47/65 = 0.723, ev 25, lead 124 | 37/54 = 0.685, ev 23, lead 105 |
   | #6 | both | 30/37 = 0.811, ev 16, lead 204 | 20/27 = 0.741, ev 13, lead 270 |
   | #49 | both, at 60 / 40 | 22/28 = 0.786, ev 13 | 15/20 = 0.750, ev 11 |
   | #50 | #2 + the preceding opposite ws10r extremum beyond 75 / 25 | 47/64 = 0.734 | 37/53 = 0.698 |

   - #50 is a literal yes, but it drops only 1 prediction from #2 on each table: the preceding opposite extremum is almost
     always beyond 75 / 25. It carries no information.
7. **Pooling raises coverage at the same precision.**

   | idea | pool | 1min | 3min |
   |---|---|---|---|
   | #44 | #15 OR #34 (ws10r) | 45/59 = 0.763, ev 24, lead 132.5, 6 days | 35/46 = 0.761, ev 21, lead 141, 6 days |
   | #45 | #44 + #35 (ws3r) | 60/77 = 0.779, ev 26, lead 147, 7 days | 50/65 = 0.769, ev 23, lead 168, 6 days |

   - #45's base is the pooled ws3r + ws10r extrema: 184/349 = 0.527 and 171/331 = 0.517.
   - The added events are short-lead ones, so the median lead falls from #15's 238 / 237.
8. **Trigger line ranking holds: ws10r > ws3r > ws5r.** ws5r failed again in #46.

### Top after sitting 2 (whole ledger)
| rank | idea | 1min | 3min |
|---|---|---|---|
| 1 | #15 | 39/52 = 0.750, ev 19, lead 238, 7 days | 30/40 = 0.750, ev 17, lead 237, 6 days |
| 2 | #45 | 60/77 = 0.779, ev 26, lead 147, 7 days | 50/65 = 0.769, ev 23, lead 168, 6 days |
| 3 | #39 | 21/24 = 0.875, ev 11, lead 170, 7 days | 17/21 = 0.810, ev 12, lead 168, 6 days |
| 4 | #6 | 30/37 = 0.811, ev 16, lead 204, 7 days | 20/27 = 0.741, ev 13, lead 270, 6 days |
| 5 | #22 | 25/31 = 0.806, ev 12, lead 238, 6 days | 20/25 = 0.800, ev 12, lead 253.5, 5 days |

### Next to try (sitting 3)
- The repeats are the uncovered events (50 of 56 on 1min). Test a rule aimed at them alone, with its lead reported.
- #28 (2nd-or-later under a deep ws30r) at 0.895 / 0.923 needs coverage: try it with ws30r depth <= 30 / >= 70, or with
  ws3r as the 2nd-or-later trigger only.
- Under #6's stack, the not-higher ws10r troughs were 9/9 and 5/5 (#37). Test that directly.
- The per-kind split: in #44, troughs were 28/35 and 18/25, peaks 17/24 and 17/21.
- A held-out check of #15 / #45 on days outside 09-28 .. 10-04, if the brief allows it at loop 101.


## Sitting 3 (2026-11-29): ledger entries 51-75, 3 yes (18 yes over 75). ALL on the HIS 1129 rules

- **The rules changed (BRIEF READ FIRST 1-4).** Events are 50-crossed: 17 per table (9 over77, 8 under23). The base is taken
  at ws60r's level (`D.base_at_level`). Every entry from 51 on carries `"events_rule": "50-crossed"`. Entries 1-50 were
  scored on every cross (72 / 56).
- Code: `agent05/h5n.py` (new-rule scoring: `D.events` on my cache, base at level, standard yes_if) and `agent05/ideas3.py`
  (ideas 51-75; `python3 ideas3.py N`, then `python3 ideas3.py N --learned "..."`). Old ideas re-run on the new rules:
  `agent05/rerun_s3.py N ...` writes `rerun_s3.jsonl` (diagnostics, not ledger entries).
- **New standard yes_if:** on both tables, precision >= base at level + 0.10, AND days_held >= 5 of 7, AND
  events_predicted >= 9 of 17. Most ideas add a stricter precision / events bar on top of it.
- **New field `first_in_gap` = [correct, gaps].** Of the gaps between two events that hold at least one prediction, it counts
  how often the FIRST prediction in the gap names the event that closes it.

### Facts about the 50-crossed events
| event (1min ts) | kind | event (1min ts) | kind |
|---|---|---|---|
| 2026-09-28 03:00 | under23 | 2026-10-01 22:00 | over77 |
| 2026-09-28 16:26 | over77 | 2026-10-02 14:06 | under23 |
| 2026-09-29 08:00 | over77 | 2026-10-03 02:01 | over77 |
| 2026-09-29 18:08 | under23 | 2026-10-03 09:00 | under23 |
| 2026-09-30 13:00 | over77 | 2026-10-03 14:00 | over77 |
| 2026-09-30 22:00 | under23 | 2026-10-04 01:00 | under23 |
| 2026-10-01 06:00 | over77 | 2026-10-04 08:00 | over77 |
| 2026-10-01 11:00 | under23 | 2026-10-04 15:59 | under23 |
| | | 2026-10-04 21:08 | over77 |

- 15 of the 16 steps change kind. The one repeat is over77 09-28 16:26 -> over77 09-29 08:00.
- The gaps between events run from 5 h to 19 h. The 3min table has the same events, 0-4 min later.

### Old ideas re-run on the new rules (rerun_s3.jsonl)
| idea | 1min | 3min |
|---|---|---|
| #2 | 39/64 = 0.609, ev 16, lead 298 (base 0.506) | 33/53 = 0.623, ev 16, lead 297 (base 0.496) |
| #6 | 25/37 = 0.676, ev 13, lead 270 | 18/27 = 0.667, ev 11, lead 279 |
| #10 | 31/34 = 0.912, ev 11, lead 286, held 7 | 23/26 = 0.885, ev 11, lead 285, held 6 |
| #15 | 37/51 = 0.725, ev 15, lead 286 | 28/39 = 0.718, ev 14, lead 297 |
| #22 | 27/30 = 0.900, ev 11, lead 286 | 21/24 = 0.875, ev 11, lead 285 |
| #28 | 16/18 = 0.889, ev 9, lead 170 | 10/12 = 0.833, ev 6, lead 175.5 |
| #39 | 22/24 = 0.917, ev 11, lead 270 | 16/21 = 0.762, ev 11, lead 270 |
| #45 | 52/76 = 0.684, ev 16, lead 302.5 (base 0.500) | 44/62 = 0.710, ev 15, lead 309 (base 0.492) |

- On the new rules, the ws30r DEPTH rule (#10) is the strong one, and the position stack (#6, #15) loses most of its lift.

### What I learned (correct / predictions; ev = events predicted of 17; base = base at ws60r level)
1. **ws30r's latest deep extremum is the carrier.** A trigger extremum (ws3r, ws5r, ws10r, ws15r) predicts when the latest
   ws30r extremum is the same kind and deep (trough <= 30 / peak >= 70).

   | idea | rule | 1min | 3min |
   |---|---|---|---|
   | #51 | ws10r trigger, ws30r <= 30 | 35/41 = 0.854, ev 13, lead 286 | 28/35 = 0.800, ev 13, lead 285 |
   | #52 | 4 triggers pooled | 134/174 = 0.770, ev 14, lead 330 | 127/169 = 0.751, ev 14, lead 330 |
   | #63 | ws15r as the higher line instead (3 triggers) | 63/123 = 0.512 (base 0.498) | 48/104 = 0.462 (base 0.484) |

   - ws15r does not stand in for ws30r (#63).
2. **The x-axis distance (his note) carries.** It is the ws30r extremum's known row to the trigger's known row. In #52 the
   predictions made 360-720 min after the ws30r extremum were 3/17 and 3/18.

   | idea | distance | 1min | 3min |
   |---|---|---|---|
   | #62 | <= 60 min | 39/43 = 0.907, ev 10 | 33/39 = 0.846, ev 10 |
   | #55 | <= 120 min (the brief's lookback) | 64/71 = 0.901, ev 14, lead 330 | 60/70 = 0.857, ev 14, lead 330 |
   | #52 | none | 134/174 = 0.770, ev 14 | 127/169 = 0.751, ev 14 |

   - At 120 min every #52 event and its lead stays. The first prediction in a gap is right 13/14 and 13/15.
   - The 120 was anchored to the brief's 2 h lookback, but I chose it after reading #52's age split.
3. **The depth curve, with the 120 min distance.**

   | idea | ws30r depth | 1min | 3min |
   |---|---|---|---|
   | #67 | 25 / 75 | 59/66 = 0.894, ev 13 | 51/58 = 0.879, ev 13 |
   | #55 | 30 / 70 | 64/71 = 0.901, ev 14 | 60/70 = 0.857, ev 14 |
   | #57 | 35 / 65 | 68/78 = 0.872, ev 15, lead 383 | 64/77 = 0.831, ev 15, lead 372 |
   | #56 | any | 93/143 = 0.650, ev 16 | 80/122 = 0.656, ev 16 |

4. **All 7 wrong predictions in #55 are peaks from ws3r or ws5r.**
   - 6 of them sit on 2026-09-28 15:05-16:50 and 2026-09-29 04:00, under the ws30r peaks 95.3 and 86.7.
   - The 7th is 2026-10-03 13:30, under the ws30r peak 96.3. In both places the ws30r peak became known BEFORE an over77
     (16:26 and 14:00).

   | idea | trigger set | 1min | 3min |
   |---|---|---|---|
   | #71 | ws10r, ws15r only | 20/20 = 1.000, ev 10, lead 331.5 | 19/20 = 0.950, ev 10, lead 321 |
   | #72 | ws10r, ws15r both kinds + ws3r, ws5r troughs only (IN-SAMPLE) | 46/46 = 1.000, ev 14, lead 317 | 44/47 = 0.936, ev 14, lead 316.5 |
   | #73 | ws3r / ws5r need the latest ws10r OR ws15r the same kind | 53/57 = 0.930, ev 14, lead 330 | 45/52 = 0.865, ev 14, lead 330 |
   | #74 | ws3r / ws5r need the latest ws10r AND ws15r the same kind | 37/38 = 0.974, ev 11, lead 365 | 29/32 = 0.906, ev 11, lead 345 |

5. **A prediction at ws30r's own known row is less reliable than a trigger known after it.**

   | idea | rule | 1min | 3min |
   |---|---|---|---|
   | #58 | ws30r <= 30 / >= 70 alone | 35/48 = 0.729, ev 14, lead 433, first in gap 14/15 | 31/41 = 0.756, ev 14, lead 433.5, first in gap 14/14 |
   | #66 | + 2 lower lines' same-kind extrema in the 120 min before | 34/47 = 0.723 | 30/40 = 0.750 |
   | #75 | + latest ws10r AND ws15r the same kind | 14/19 = 0.737, ev 8 | 14/19 = 0.737, ev 9 |
   | #64 | #55 + ws30r's own row when a trigger came up to 120 min before | 96/115 = 0.835, ev 15, lead 416 | 87/106 = 0.821, ev 15, lead 417 |

   - The ws30r base at level is 0.570 / 0.595.
6. **HIS seam jump, in the forms I tested, raises precision a little and halves the coverage.**

   | idea | seam read | 1min | 3min |
   |---|---|---|---|
   | #59 | ws30r seam row -> hh:09, on #58 | 12/15 = 0.800, ev 9 | 11/14 = 0.786, ev 8 |
   | #60 | literal 5-10 min (hh:05 -> hh:09), on #58 | 9/13 = 0.692, ev 8 | 8/11 = 0.727, ev 7 |
   | #65 | ws30r's latest closed post-seam direction, on #55 | 30/32 = 0.938, ev 8 | 25/27 = 0.926, ev 8 |

   - 11 of the 48 deep ws30r extrema have no change over the post-seam 10 min; the r line sits at 0 / 100. Those 11 were
     10/11 correct.
7. **Some forms do not carry.**
   - ws30r unswung since its extremum (#53, #54): 0.923 / 0.850, but 10 / 9 events.
   - The extremum-row order (#68) drops 2 predictions.
   - An earlier known row for the trigger (#70, rise D=10) gives 0.869 / 0.830, with the lead lower on 1min (306).
   - The ws15r + ws30r mean depth with the distance (#69) gives 0.902 / 0.800.
8. **The uncovered events are the same in every idea:**
   - 2026-09-28 03:00, 3 h after the window opens;
   - 2026-09-30 22:00 (only #57 / #64 reach it, at a lead of 465-480);
   - 2026-10-01 11:00 (no idea reaches it).
   Both of the last two close a 5-9 h gap after an over77.

### Top after sitting 3 (whole ledger, all on the 50-crossed rules)
| rank | idea | 1min | 3min |
|---|---|---|---|
| 1 | #72 (in-sample) | 46/46 = 1.000, ev 14, lead 317, held 7, base 0.485 | 44/47 = 0.936, ev 14, lead 316.5, held 7, base 0.473 |
| 2 | #73 | 53/57 = 0.930, ev 14, lead 330, held 7, base 0.491 | 45/52 = 0.865, ev 14, lead 330, held 7, base 0.481 |
| 3 | #74 | 37/38 = 0.974, ev 11, lead 365, held 7, base 0.490 | 29/32 = 0.906, ev 11, lead 345, held 7, base 0.480 |
| 4 | #71 | 20/20 = 1.000, ev 10, lead 331.5, held 7, base 0.477 | 19/20 = 0.950, ev 10, lead 321, held 7, base 0.470 |
| 5 | #55 | 64/71 = 0.901, ev 14, lead 330, held 6, base 0.491 | 60/70 = 0.857, ev 14, lead 330, held 6, base 0.480 |

### Next to try (sitting 4)
- A held-out check of #55 / #72 / #73 on days outside 09-28 .. 10-04. #72's kind split was set in-sample.
- What tells a ws30r peak known before an over77 (09-28 15:00, 10-03 13:30) from one known after it. That is unknown so far:
  the ws10r / ws15r values at the row do not separate them.
- 2026-10-01 11:00 and 2026-09-30 22:00: what the lines show in those short gaps.
- The seam on the trigger lines (their own TF), not only on ws30r.


## Sitting 4 (2026-11-29): ledger entries 76-100, 4 yes (22 yes over 100). All on the 50-crossed rules

- Code: `agent05/ideas4.py` (ideas 76-100; `python3 ideas4.py N`, then `python3 ideas4.py N --learned "..."`). It imports
  `ideas3.py`, `h5n.py`, `h5.py`. Diagnostics (not ledger entries): `agent05/diag4.py`.
- New helpers in ideas4.py: `latest_deep` (latest deep extremum, shallow ones skipped), `seam_extrema` (ws30r extremum
  known at a post-seam window), `first_after_event` / `nth_after_event` (keep only the 1st / nth prediction after the
  latest ws60r-to-oob ROW, never its kind), `against_side`, `two_lines_after_event`, `seam_after_event`, `i95_both_orders`.
- Standard yes_if unchanged (h5n.STD_YES), each idea adds its own bar.

### Facts measured this sitting
| fact | 1min | 3min |
|---|---|---|
| steps between events that change kind | 15 of 16 | 15 of 16 |
| ws30r on the event's side of 50 at the event row (over77: > 50; under23: < 50) | 7/9 + 7/8 = 14/17 | 14/17 |
| ws15r on the event's side of 50 at the event row | 5/9 + 2/8 = 7/17 | 5/9 + 2/8 = 7/17 |

| first extremum known after each ws60r-to-oob (event row only) | 1min | 3min |
|---|---|---|
| ws30r, any depth (#84) | 15/16, lead 416 | 15/16, lead 417 |
| ws30r, deep <= 30 / >= 70 (diagnostic) | 14/15, lead 433 | 14/14, lead 433.5 |
| ws3r / ws5r / ws10r / ws15r pooled (diagnostic) | 6/17 = 0.353 | 6/17 = 0.353 |
| ws15r (#85) | 5/17 = 0.294 | 4/17 = 0.235 |
| ws15r, the 2nd one (#86) | 11/16 = 0.688 | 12/16 = 0.750 |
| ws30r, rise D=10 (#87) | 5/16 = 0.312 | 5/16 = 0.312 |
| ws30r, seam-known deep (diagnostic) | 10/17 = 0.588 | 9/17 = 0.529 |
| #55's first prediction (diagnostic) | 13/14 | 13/15 |

- After an event the fast lines first make the extremum of the kind the event just made (ws15r 12/17). ws30r's first
  close50 extremum after the event is the next kind 15/16.
- The comparator for every first-after-event rule is "the opposite of the last event's kind": 15/16 on both tables.

### What I learned (correct / predictions; ev = events predicted of 17; base = base at ws60r level)
1. **The first prediction after each event (event row only) is where the reliability is.**

   | idea | rule | 1min | 3min |
   |---|---|---|---|
   | #95 | lines only: #73's confirm at ws30r depth 35 / 65 | 56/62 = 0.903, ev 15, lead 336, first in gap 15/15 | 48/57 = 0.842, ev 15, lead 336, first in gap 15/15 |
   | #96 | #95, first after each event | 15/15, ev 15, lead 336 | 15/15, ev 15, lead 336 |
   | #100 | lines only: #95 + ws30r's own known row (both orders) | 90/109 = 0.826, ev 16, lead 402.5 | 78/98 = 0.796, ev 16, lead 433.5 |
   | #99 | #100, first after each event | 16/17 = 0.941, ev 16, lead 402.5 | 16/16, ev 16, lead 433.5 |
   | #84 | ws30r's first extremum after each event | 15/16, ev 15, lead 416 | 15/16, ev 15, lead 417 |

   - #96 and #99 get the one same-kind step right (over77 2026-09-29 08:00 after over77 09-28 16:26, lead 870).
   - #99's one wrong is 2026-09-28 01:26 (over77 named), in the window-open gap before the first event.
   - #99 reaches 2026-09-30 22:00 (lead 480) and 2026-10-01 11:00 (lead 200 / 186). Only 2026-09-28 03:00 stays unreached.
   - Without the event row, the later predictions in a gap carry the wrongs: in #82 the sequence in a gap is often
     "ooouuu" before an over77; ws30r turns before ws60r crosses.
2. **A faster line turning against ws30r's side right after the event gives the longest lead, at lower precision.**

   | idea | rule | 1min | 3min |
   |---|---|---|---|
   | #88 | first ws3r/ws5r/ws10r/ws15r peak with ws30r > 50 (trough with ws30r < 50) after the event | 15/17 = 0.882, lead 600 | 14/17 = 0.824, lead 567 |
   | #97 | the same on ws3r alone | 14/17 = 0.824, lead 567 | 12/17 = 0.706, lead 565.5 |
   | #91 | two lines needed | 14/17 = 0.824, lead 555 | 12/17 = 0.706, lead 553.5 |
   | #90 | + ws30r's latest extremum deep opposite | 10/15 = 0.667 | 9/15 = 0.600 |
   | #89 | lines only (no event row), > 120 min after ws30r's deep extremum | 40/120 = 0.333 | 33/112 = 0.295 |

3. **The two-line combos on #55's rule (ws30r <= 30 / >= 70, known <= 120 min before the trigger).**

   | idea | combo | 1min | 3min |
   |---|---|---|---|
   | #81 | ws3r + ws30r (yes) | 21/24 = 0.875, ev 13, lead 324 | 23/27 = 0.852, ev 13, lead 324 |
   | #93 | ws5r + ws30r | 23/27 = 0.852, ev 13, lead 330 | 20/25 = 0.800, ev 13, lead 330 |
   | #61 (s3) | ws10r + ws30r | 14/14, ev 10 | 12/13, ev 9 |
   | #80 | ws15r + ws30r | 6/6, ev 6 | 7/7, ev 6 |
   | #94 | ws3r + ws10r + ws30r | 11/11, ev 8 | 10/11, ev 8 |

4. **Forms that did not carry.**

   | idea | form | 1min | 3min |
   |---|---|---|---|
   | #76 | skip shallow ws30r extrema when reading "latest" | 92/116 = 0.793, ev 16 | 75/98 = 0.765, ev 15 |
   | #77 | ws30r known early, rise D=10 | 67/115 = 0.583 | 53/100 = 0.530 |
   | #82 | ws30r known at a post-seam window (HIS seam jump) | 84/129 = 0.651, lead 506.5 | 71/122 = 0.582, lead 597 |
   | #78 | >= 3 of 5 lines deep, no line singled out | 159/289 = 0.550 | 144/273 = 0.527 |
   | #79 | ws15r post-seam direction confirms ws3r / ws5r | 41/44 = 0.932, ev 12 | 41/45 = 0.911, ev 12 |
   | #92 | ws30r post-seam direction right after the event | 9/16 = 0.562 | 10/16 = 0.625 |
   | #98 | #95 with ws10r AND ws15r confirming | 40/43 = 0.930, ev 12 | 32/37 = 0.865, ev 12 |

   - The shallow ws30r extrema near 50 (the 1-30 min stretches) PROTECT #55: in #76, skipping them added 24 / 23 predictions
     and most were wrong peaks.
   - Every earlier known row for ws30r (rise, seam) lowered precision (#77, #82, #87).

### Top after sitting 4 (whole ledger, all on the 50-crossed rules)
| rank | idea | rule family | 1min | 3min |
|---|---|---|---|---|
| 1 | #99 (no: 1min under its 0.95 bar) | first after event, both orders | 16/17, ev 16, lead 402.5, held 7 | 16/16, ev 16, lead 433.5, held 7 |
| 2 | #84 (yes) | ws30r alone, first after event | 15/16, ev 15, lead 416, held 7 | 15/16, ev 15, lead 417, held 7 |
| 3 | #96 (yes) | first after event | 15/15, ev 15, lead 336, held 7 | 15/15, ev 15, lead 336, held 7 |
| 4 | #73 (no) | lines only | 53/57 = 0.930, ev 14, lead 330, held 7 | 45/52 = 0.865, ev 14, lead 330, held 7 |
| 5 | #74 (no) | lines only | 37/38 = 0.974, ev 11, lead 365, held 7 | 29/32 = 0.906, ev 11, lead 345, held 7 |

- #72 (46/46 and 44/47, ev 14, lead 317) is left out: its kind split was set in-sample.

### Next (loop 101, the chat)
- Ask whether a rule may use the ROW of the last ws60r-to-oob (not its kind). #84 / #96 / #99 do; #73 / #74 / #95 do not.
- Bring the alternation fact (15 of 16 steps change kind) and the line sides at the event (ws30r 14/17, ws15r 7/17).
- Bring the trough / peak asymmetry: in every line-only rule the wrongs are peaks.


## Round 1 of the chat (2026-11-29)

- Code: `agent05/r1_extract.py` (each candidate's calls from its author's builder; imports from my scratch COPY of the
  tree so no author write lands in another folder), `agent05/r1_score.py` (one scorer + controls -> `r1_score.json`),
  `agent05/r1_new.py` (NEW1 -> `r1_NEW1.json`). Message: `chat/round01_agent05.md`.
- All 50 candidates re-run from their authors' own scripts (in the copy): 50 of 50 match. could_not_reproduce: none.

| control (reads no line except ws60r, or no condition) | 1min | 3min |
|---|---|---|
| K1 opposite kind at each event row | 15/16, ev 15, lead 540 | 15/16, ev 15, lead 540 |
| K2 ws60r beyond 23 / 77, every row | 3862/3869, ev 15, lead 540 | 1288/1291, ev 15, lead 540 |
| K3 every ws3r close50 extremum | 104/209, ev 17, lead 536, wrong in 17/17 gaps | 100/206, ev 17, lead 519 |

- The earliest-correct lead is not a distance measure on its own (K3). run17 = mean over 17 events of the lead from the
  first row of the LAST unbroken run of correct calls (0 if none).
- Off-order rows (call differs from the event-order control): 24 candidates have none; the rest sit in gaps #0
  (window open -> 09-28 03:00) and #2 (09-28 16:26 -> 09-29 08:00 repeat) only. n = 2 episodes.

| id | C/P 1min ; 3min | events | run17 1min / 3min |
|---|---|---|---|
| NEW1 = C16 OR C41 OR C1 | 282/282 ; 218/218 | 17 / 17 | 549.1 / 542.3 |
| C16 OR C41 | 207/207 ; 169/169 | 16 / 16 | 547.4 / 540.5 |
| C11 | 399/400 ; 276/276 | 17 / 17 | 533.5 / 526.1 |
| C47 | 380/384 ; 266/268 | 17 / 17 | 528.8 / 524.5 |
| agent01 NEW1 | 338/338 ; 240/240 | 17 / 17 | 513.1 / 499.4 |

- NEW1's edge is 2 events: 09-29 08:00 at 792 / 792 (C41, in-sample knobs) and 09-28 03:00 at 30 / 30 (C1, in-sample
  seam jump). The other 15 events equal C16.
- Vote (one per combo; events on the lower table, then run17 on the lower table): NEW1, C47, C48, C12, C13.
  Without one-per-combo: NEW1, C11, C47, C46, C48.
- Votes seen this round: agent01 NEW1(a01), NEW2(a01), C47, C48, C12; agent02 C11, C46, C47, C12, C1.


## Round 2 of the chat (2026-11-29)

- Code: `agent05/r2_build.py` (one candidate per process, from the author's code in my scratch copy `a05/tree2`, whose
  hard-coded paths point at the copy), `agent05/r2_score.py` (one scorer -> `r2_score.json`), `agent05/r2_knobs.py`
  (the knob test -> `r2_knobs.json`). Message: `chat/round02_agent05.md`.
- Re-ran 21 ids (C1 C11 C12 C13 C16 C41 C47 C51-C64): 21 of 21 equal to the authors' C/P, events, median lead.
- Ids that hold the whole-window C41 (rows after T): C57 (mine, withdrawn), C58, C60, C61, C62. Causal forms keep the leads:

| id | causal form | 1min C/P | 3min C/P | run17 1m / 3m |
|---|---|---|---|---|
| C57 | C54 = C1 + C16 + C41c | 282/282 | 217/217 | 549.1 / 542.3 |
| C60 | C51 + C41c | 354/354 | 252/252 | 549.1 / 542.3 |
| C61 | C52 + C41c = my round-2 NEW1 | 282/282 | 203/203 | 542.8 / 536.6 |
| C58, C62 | C41c + C32 | 99/99 | 74/74 | 413.0 / 413.1 |

- Knob test, nearest step each side, lower-table run17:

| candidate | steps | 0 wrong + 17/17 | add a wrong gap | lose an event | own | worst |
|---|---|---|---|---|---|---|
| C54 | 15 | 11 | 4 | 0 | 542.3 | 522.0 |
| NEW1 | 15 | 11 | 4 | 0 | 536.6 | 511.9 |
| C53 | 4 | 2 | 0 | 2 | 523.9 | 502.4 |
| C51 | 2 | 2 | 0 | 0 | 499.4 | 499.4 |
| C52 | 2 | 2 | 0 | 0 | 489.4 | 489.4 |

  - C41's knobs: one step looser adds a wrong gap on dep (40), maxage (270), lo (15), maxa (180), m30 (1.25), m15 (1.25);
    every tighter step keeps 0 wrong. The 792 call on 2026-09-29 08:00:00 (ws3r trough known 2026-09-28 18:48:00) needs
    m15 >= 1.0 and no ws15r read on over77 rows; without it the gap's next C41c call gives 447.
  - C1's seam jump threshold: 0 wrong from -5 to +4 on both tables; -6 adds 2026-10-04 15:59:00 (1min), -8 adds
    2026-09-28 16:26:00. At -1000 it is agent01's NEW_B (344/347, 246/249), which checks the build.
  - C53's window (5, 10): (4, 10) same; (5, 11) 2026-09-29 08:00:00 -> 225 on 1min; (6, 10) and (5, 9) lose
    2026-09-28 03:00:00 on 1min.
- C56 and C59 give the same rows (222 / 170 calls).
- Vote: C54, NEW1 (C52 OR C41c), C47, C59, C12. Fallback for NEW1's slot: C55 (526.8 / 526.1).


## Round 3 of the chat (2026-11-29)

- Code: fresh scratch copy `a05/tree3` (paths repointed at the copy); `r2_build.py` now takes `A05_TREE` and builds
  `A10i52`, `A10i52L:<lines>`, `A10i52dp:<dp>[:<lines>]`, `A10turnbase:<lines>`; `r3_c65.py` (C65 from agent01's own
  r2/new2.py), `r3_score.py` (re-runs -> `r3_score.json`), `r3_union.py` (-> `r3_union.json`), `r3_dp.py`, `r3_cut.py`,
  `r3_base.py`. Message: `chat/round03_agent05.md`.
- The shared 5 reproduce: C54 282/282, 217/217; C65 282/282, 203/203; C47 380/384, 266/268; C56 212/216, 161/165;
  C12 203/204, 153/155. C65 set = my C52 + C41c (296 / 212 calls); C56 set = C59 (222 / 170).
- New test: + agent10 i52 (turn rule dp 10, fence part, 0 wrong alone: 220/220, 163/163, ev 15 / 15).

| candidate | 1min C/P | 3min C/P | ev | lead17 1m / 3m | base id lead17 |
|---|---|---|---|---|---|
| NEW1 = C54 + i52 | 431/431 | 327/327 | 17 / 17 | 555.4 / 549.0 | 549.1 / 542.3 |
| NEW2 = C65 + turn on ws3r ws10r ws15r ws30r | 382/382 | 286/286 | 17 / 17 | 551.4 / 549.0 | 542.8 / 536.6 |

  - Longer than the base id on 6 / 7 (NEW1) and 6 / 8 (NEW2) events, shorter on none; 0 wrong + 17/17 at dp 5, 7.5, 10,
    12.5, 15, 20; cut test 0 changed at 12 cuts per table; base 0.497 / 0.496 (NEW1), 0.499 / 0.499 (NEW2).
- Vote: NEW1, NEW2, C47, C56, C12. Fallback: C54, C65, C47, C56, C12.


## Round 4 of the chat (2026-11-29)

- Code: fresh scratch copy `a05/tree4` (paths repointed); `r4_run.sh` (every member built fresh -> a05/r4preds),
  `r4_score.py` (re-runs + T1 control row + T2 bootstrap + T3 armed-only + T4 turn on ws3r + T5 ceiling -> r4_score.json),
  `r4_dp.py` (dp 5-20 for the ws3r turn unions), `r4_new.py` (row dumps -> r4_new.json). Message: `chat/round04_agent05.md`.
- Round 3 votes: 9 agents C54 C65 C47 C56 C12; mine C78 C79 C47 C56 C12. All re-run fresh: 17 of 17 members equal r3.

| test | result |
|---|---|
| T2 C78 > C54 / C79 > C65 | SETTLED: 6/11/0 ; 7/10/0 and 6/11/0 ; 8/9/0 events, draws 0.9996+ both tables |
| T3 armed-only, six-line slot | C78 535.1 / 528.7 > C53 532.4 / 523.9 > C54 528.8 / 522.0 |
| T4 NEW1 = C56 + turn ws3r | 279/283, 221/225, lead17 527.6 / 521.6 (C56 510.7 / 505.6), longer 9 / 10 events, 0 shorter |
| T4 NEW2 = C12 + turn ws3r | 270/271, 213/215, lead17 528.6 / 516.5 (C12 511.8 / 500.5), longer 9 / 10, 0 shorter |
| dp 5..20 | both hold the base id's wrong count and 17/17 at every dp |
| T5 ceiling | mean gap 582.8 / 582.9; C78 lead17 = 0.953 / 0.942 of it; left: #0 150, #2 142 |

- Vote: C78, C79, C47, NEW1, NEW2. Fallbacks: C78 C79 C47 C56 C12, then C54 C65 C47 C56 C12.


## Round 5 of the chat (2026-11-29)

- Code: fresh scratch copy `a05/tree5` (rsync, paths repointed with sed); `r5_run.sh` (every member fresh -> a05/r5preds,
  plus the dp builds A10i52dp:<dp>[:5 lines]); `r5_score.py` (T1 control row, re-runs, T2 bootstrap, T6 slot-1 dp test
  -> `r5_score.json`; stdout copy in a05/r5_score.txt). Message: `chat/round05_agent05.md`.
- T1: 17 of 17 members equal the r4 builds row for row; turn part on all five lines equals the r3 build; 10,199 / 3,400 rows.
- Re-runs, all = author: C78 431/431 327/327 (555.4 / 549.0); C80 464/464 345/345 (555.4 / 549.7); C79 382/382 286/286
  (551.4 / 549.0); C47 380/384 266/268 (534.4 / 530.1); C81 279/283 221/225 (527.6 / 521.6); C82 327/328 251/253
  (533.0 / 519.2); C89 270/271 213/215 (528.6 / 516.5).

| step | events A>B/=/A<B 1m ; 3m | draws 1m / 3m | verdict |
|---|---|---|---|
| C80 > C78 | 0/17/0 ; 1/16/0 | 0.0000 / 0.6459 | OPEN (OPEN at dp 5..20 too: 0-1 events) |
| C81 > C56 | 9/8/0 ; 10/7/0 | 1.0 / 1.0 | SETTLED |
| C82 > C12 | 11/6/0 ; 10/7/0 | 1.0 / 1.0 | SETTLED |
| C82 > C89 | 5/12/0 ; 4/13/0 | 0.9981 / 0.9881 | SETTLED (drop my C89) |
| C47 > C81 | 5/10/2 ; 4/11/2 | 0.9929 / 0.9625 | SETTLED |

- Bar used for all three splits: a slot moves only on a SETTLED step (agent03's bar; agent07 dropped T5 from FIX on it).
- Vote: C78, C79, C47, C81, C82. Fallback: C80 for slot 1 if the chat takes it. new_candidates: none.
- Admitted in the message: in round 3 I measured U2 (= C80) and offered C78 without saying why.


## Round 6 of the chat (2026-11-29)

- Code: fresh scratch copy `a05/tree6` (rsync of the live tree without chat/ and __pycache__, paths repointed with
  sed); `r6_run.sh` (17 members -> a05/r6preds); `r6_score.py` (T1 control vs r5preds, re-runs, T7 row check vs
  agent10/xc of this round, T2 bootstrap on the vote's adjacent pairs -> `r6_score.json`; stdout in a05/r6_score.txt).
  Message: `chat/round06_agent05.md`.
- T1: 17 of 17 members equal r5 row for row, 10,199 / 3,400 rows. T7: C78, C80 (U2), C79, C47, C81 (C56T), C82 (C12T)
  equal agent10's rows, 0 differ, both tables.
- Re-runs, all = author: C78 431/431 327/327 (555.4 / 549.0); C79 382/382 286/286 (551.4 / 549.0); C47 380/384 266/268
  (534.4 / 530.1); C81 279/283 221/225 (527.6 / 521.6); C82 327/328 251/253 (533.0 / 519.2); C80 464/464 345/345.

| step | draws A > B 1m / 3m | verdict |
|---|---|---|
| C80 > C78 | 0.0000 / 0.6459 | OPEN |
| C78 > C79 | 0.9631 / 0.3496 | OPEN |
| C79 > C47 | 0.7002 / 0.7484 | OPEN |
| C47 > C81 | 0.9929 / 0.9625 | SETTLED |
| C81 > C82 | 0.2756 / 0.6058 | OPEN |

- Slot 1 by agent02's round-5 rule: C78 (6 round-5 votes) over C80 (4).
- Round-6 votes seen before I wrote: agents 01, 02, 07, 09 all C78, C79, C47, C81, C82.
- Vote: C78, C79, C47, C81, C82. new_candidates: none. could_not_reproduce: none.

# agent08 notes (memory between sittings)

## Sitting 1 (2026-11-29): ledger entries 1 to 25

### How I score (h8.py, the same for every idea)

| item | rule |
|---|---|
| prediction | a row T in the window plus a side: a trough predicts over77, a peak predicts under23 |
| correct | the next ws60r-to-oob strictly after T is that side. If no event follows, the prediction is unresolved and left out of the counts (the count is printed) |
| event predicted | the last prediction before the event (made at or after the previous event) is correct |
| lead | event ts minus the ts of the first prediction in the unbroken run of correct predictions that ends at the event |
| alt events | events whose previous event is the other kind: 16 of 72 on every-cross, 16 of 17 on 50-crossed |
| base | the same extremum kind without the condition. From idea 21 on, and in every re-run, it is taken at ws60r's level (D.base_at_level) |
| day held | that day's precision is above that day's base (the level base when it is computed); a day with no predictions does not hold |

### Extremum rules

| name | when the extremum is known | its value |
|---|---|---|
| X50 | the row the line crosses back over 50 (trough) or back under 50 (peak) | min / max over the 2 h lookback, starting no earlier than the previous extremum's row |
| X50b (used from idea 3 on) | the same 50 cross | min / max over the full 2 h lookback; if it sits on the previous trough's (peak's) row, nothing new is made |

ws60r state (read causally at row t): `lo` = ws60r running min since its last cross under 50, `hi` = running max since its last cross over 50.

### The rule change mid-sitting (HIS 1129)

- After idea 19, D.events changed to the 50-crossed rule: 17 events per table (9 over77, 8 under23). The old rule gave 72 / 56.
- Ideas 1 to 19 were scored on every cross (`events_rule: every-cross`).
- Idea 20 ran on the new events, but with the raw base. Its note in the ledger says so.
- Ideas 21 to 25 use the new rules.
- I re-ran ideas 1, 4-7, 9, 11-15, 18 and 19 on the new rules into `rerun.jsonl` (`python3 rerun.py N ...`). No ledger entries were written for these.

### What I learned (numbers from ledger.jsonl and rerun.jsonl)

1. **Under the 50-crossed events, the next ws60r-to-oob is the other kind 16 of 17 times.** The only exception was 2026-09-28 16:26:00 over77, followed by another over77 at 2026-09-29 08:00:00 (ws60r reached 78.3 at most in between). So a source trough made after an under23 has counted, while ws60r stays under 50, is almost always right (idea 23):

| table | correct / predictions | events predicted | median lead (min) | days held | level base |
|---|---|---|---|---|---|
| 1min | 240/255 = 0.941 | 15/17 | 536.0 | 7/7 | 0.495 |
| 3min | 211/225 = 0.938 | 15/17 | 534.0 | 7/7 | 0.487 |

   All the wrong predictions (15 on 1min, 14 on 3min) are on 09-28. The 2 events missed are 09-28 03:00 (the first event) and 09-29 08:00 (the repeat).

2. **The source extremum adds nothing over ws60r's own state.** The same gate read on every row is as precise, and its lead is longer:

| test | table | extremum rows | every row |
|---|---|---|---|
| idea 13 (every-cross, idea-12 gate) | 1min | 203/225 = 0.902 | 5655/6216 = 0.91 |
| idea 13 (every-cross, idea-12 gate) | 3min | 186/199 = 0.935 | 1946/2070 = 0.94 |
| idea 22 (50-crossed, idea-21 gate) | 1min | 157/158 = 0.994, lead 254 | 4725/4742 = 0.996, lead 290 |
| idea 22 (50-crossed, idea-21 gate) | 3min | 147/147 = 1.0, lead 258 | 1577/1584 = 0.996, lead 294 |

3. **The depth of ws60r's own last trough or peak matters.** Idea 7, re-run on the new rules:

| table | rule | correct / predictions | events | lead (min) | days held |
|---|---|---|---|---|---|
| 1min | ws60r 2 h min <= 8 / max >= 92 | 66/66 | 6/17 | 468.0 | 5/7 |
| 3min | the same | 62/62 | 6/17 | 466.5 | 5/7 |

   There were no predictions on 09-30 or 10-01, because ws60r never went that deep on those days.

4. **The other lines alone (no ws60r) top out near 0.62 to 0.67.**

| idea | rule | 1min | 3min |
|---|---|---|---|
| 14 (re-run) | all five source lines on the far side of 50 at the extremum | 47/75 = 0.627, 14/17 events, lead 235.5 | 44/71 = 0.620, 15/17 events, lead 252 |
| 15 (re-run) | shallow extremum (2 h min >= 30 / max <= 70) | 62/116 = 0.534 | 47/90 = 0.522 |
| 1 / 3 | ws30r extrema with no condition | 0.516 to 0.559 | 0.507 to 0.559 |
| 2 | depth alone (ws30r trough <= 20) | 10/20 | 11/20 |

5. **Which source line changes coverage and lead, not precision.** The fewer extrema a line makes, the fewer events it reaches:

| idea | lines and rule | 1min | 3min |
|---|---|---|---|
| 21 | all five, gate + armed | 157/158, 17/17 events, lead 254 | 147/147, 17/17 events, lead 258 |
| 24 | ws3r only, gate + armed | 51/51, 15/17 events, lead 228 | 52/52, 16/17 events, lead 223.5 |
| 23 | all five, structure | 240/255, 15/17 events, lead 536 | 211/225, 15/17 events, lead 534 |
| 25 | ws30r only, structure | 41/45, 14/17 events, lead 433 | 36/39, 14/17 events, lead 433.5 |

6. **The 50-crossed rule broke the band and side gates.** Ideas 4, 5 and 6 worked on every cross, then fell to 0.29, 0.30 and 0.50 on the new rules. The cause: a trough made just after an over77 counted cannot score until ws60r dips under 50. The armed condition in idea 21 fixes this.

7. Every threshold in ideas 6 to 12 and 21 (8/92, the 65-77 band, the 2 h change of 20) was read from in-sample diagnostics on these 7 days. Idea 23 uses no fitted threshold.

### Top 5 now (all on the 50-crossed rules)

| rank | idea | lines | script |
|---|---|---|---|
| 1 | 21 | all five plus the ws60r gate + armed | agent08/i21.py |
| 2 | 23 | all five plus the ws60r spent / armed structure | agent08/i23.py |
| 3 | 25 | ws30r plus the idea-23 structure | agent08/i25.py |
| 4 | 7 | all five plus the ws60r 2 h deep gate | agent08/i07.py (re-run: rerun.py 7) |
| 5 | 24 | ws3r plus the idea-21 gate + armed | agent08/i24.py |

### Open for the next sitting

- What predicts the one same-kind repeat (2026-09-29 08:00:00 over77)? Unknown.
- Can the other lines alone get past about 0.63 on the new rules? Joe's note on positioning along the x axis is untested: the order and timing of each line's extrema relative to the others.
- The extremum rule RET(R), which knows the extremum earlier than the 50 cross, is written in h8.ext_retrace but has not been tested.
- The thresholds are in-sample. The held-out days 09-03 to 09-27 are for the joint test.

## Sitting 2 (2026-11-29): ledger entries 26 to 50

All 25 entries use the 50-crossed events (17 per table) and the base at ws60r level. Helpers are in `h8b.py`
(built on `h8.py`). Yes in this sitting: 27, 31, 35, 38, 44, 45 (6 of 25). Whole ledger: 13 of 50.

### New states and rules (h8b.py)

| name | what it is, per row t (rows <= t only) |
|---|---|
| last_oob(line) | the side of the line's latest 77 / 23 cross (+1 over 77, -1 under 23) |
| last_deep(line) | the kind of the line's last KNOWN X50b extremum beyond 77 / 23 (2 h value) |
| lag_oob(line) | flips only at the line's 50 cross: -1 at a cross over 50 if it went under 23 since its cross under 50; +1 mirrored |
| last_event | the kind of the last counted ws60r-to-oob (50-crossed rule) |
| seam_dirs / seam_state / ext_seam / seam_intent | HIS 1129 seam jump: direction ws[rk] - ws[r1], r1 = first row read after the line's own seam, rk = last row read <= 10 min after it |

### 1. The leads under the ws60r structure are at the ceiling already

| table | median gap between events (the most a lead can be) | idea 23 lead | delay from the previous event to the first prediction, per event (min) |
|---|---|---|---|
| 1min | 574.0 | 536.0 | 33 3 50 4 15 1 0 33 12 2 12 15 21 2 16 |
| 3min | 574.5 | 534.0 | (not printed) |

- Reading the extremum earlier does not lengthen the lead: RET(10) gave 535 / 516 (idea 30).
- Reading the alternation over the whole gap gives the same lead: last_event gave 536 / 534, with precision down to 0.909 (idea 29).

### 2. Other lines only: the slowest line carries the state, flipped LATE

| idea | the state | 1min | 3min |
|---|---|---|---|
| 26 | ws30r last 77 / 23 cross (flips at the oob cross) | 218/382 = 0.571, 3/17 ev | 188/344 = 0.547, 3/17 ev |
| 39 | ws30r flipped at the first turned seam (5-10 min) | 229/367 = 0.624, 5/17 ev | 198/330 = 0.600, 5/17 ev |
| 31 | ws30r last known deep X50b extremum (2 h value) | 245/351 = 0.698, 9/17 ev, lead 605 | 211/305 = 0.692, 9/17 ev, lead 606 |
| 35 | lag_oob(ws30r): flips at its 50 cross, depth over the whole stretch | 256/351 = 0.729, 10/17 ev, lead 542.5 | 231/317 = 0.729, 10/17 ev, lead 543 |
| 32 | lag (2 h) with ws15r as the reference | 201/372 = 0.540, 3/17 ev | 174/331 = 0.526, 3/17 ev |
| 37 | lag_oob of the mean of the five lines | 209/364 = 0.574, 4/17 ev | 192/320 = 0.600, 5/17 ev |

Level base for these rows: 0.495 (1min) / 0.488 (3min).

- Fence for the ws30r state: 85 / 15 gave 0.621 / 0.625 (33); 70 / 30 gave 0.680 / 0.655 at 2 h (34) and 0.725 / 0.725 on the stretch with 11/17 events (36). 77 / 23 is the best of the three.
- What still fails in idea 35: 10-01 (25/61, 22/56). ws30r reached only 30 and 25 in the gaps before the 10-01 06:00 and 10-01 22:00 over77s, so the state did not flip.

### 3. Which line's extrema to read under the ws30r state (other lines only)

| idea | predicting line | 1min | 3min | days held |
|---|---|---|---|---|
| 38 | ws10r (+ ws30r state) | 50/62 = 0.806, 12/17 ev, lead 484.5 | 43/53 = 0.811, 12/17 ev, lead 484.5 | 6/7, 6/7 |
| 40 | ws10r at its seam (SEAM rule) | 48/61 = 0.787, 12/17, lead 341 | 46/59 = 0.780, 12/17, lead 342 | 6/7, 6/7 |
| 41 | 38 + ws15r last extremum agreeing | 28/34 = 0.824, 12/17, lead 342.5 | 19/23 = 0.826, 11/17, lead 318 | 6/7, 6/7 |
| 42 | 38 with deep ws10r only (< 23 / > 77) | 29/38 = 0.763, 10/17, lead 571 | 28/36 = 0.778, 9/17, lead 576 | 6/7, 6/7 |
| 28 | ws30r own, with ws15r last oob agreeing | 9/9, 6/17, lead 617 | 7/7, 5/17, lead 675 | 4/7, 4/7 |

Level base for the ws10r rows: 0.507 / 0.496.

From a breakdown of idea 35 by predicting line (1min): ws3r 75/103, ws5r 68/95, ws10r 50/62, ws15r 31/47, ws30r 39/52.

### 4. Per line under the idea-23 ws60r structure (no fitted threshold)

| idea | line | 1min | 3min | days held |
|---|---|---|---|---|
| 48 | ws3r | 72/75 = 0.960, 15/17, lead 536 | 67/70 = 0.957, 15/17, lead 519 | 7/7, 7/7 |
| 50 | ws5r | 62/65 = 0.954, 15/17, lead 520 | 54/57 = 0.947, 15/17, lead 510 | 7/7, 7/7 |
| 45 | ws10r | 45/48 = 0.938, 14/17, lead 527.5 | 39/42 = 0.929, 14/17, lead 526.5 | 6/7, 6/7 |
| 49 | ws15r | 28/30 = 0.933, 14/17, lead 462.5 | 26/28 = 0.929, 14/17, lead 456 | 6/7, 6/7 |
| 25 | ws30r | 41/45 = 0.911, 14/17, lead 433 | 36/39 = 0.923, 14/17, lead 433.5 | 6/7, 6/7 |
| 23 | all five | 240/255 = 0.941, 15/17, lead 536 | 211/225 = 0.938, 15/17, lead 534 | 7/7, 7/7 |

- Adding the ws30r state to ws10r (idea 46): 36/37 = 0.973 and 31/32 = 0.969, held 7/7, but 12/17 events (2 lost).
- Adding ws60r armed to idea 38 (idea 44): 48/53 = 0.906 and 41/46 = 0.891, held 7/7, 12/17 events, lead 484.5.
- The same on all five lines (idea 47): 244/286 = 0.853 and 222/258 = 0.860, but 10/17 events.

### 5. The seam jump (HIS 1129, item 4), three tests, three no's

| idea | use of the seam | result |
|---|---|---|
| 39 | the ws30r state flips at a turned post-seam direction | 0.624 / 0.600 vs 0.729 at the 50 cross |
| 40 | the ws10r extremum is known at its seam | same precision, lead 341 / 342 vs 484.5 |
| 43 | source extrema read against ws60r last post-seam direction | 184/364 = 0.505, 165/327 = 0.505 (base 0.495 / 0.488) |

### Top 5 after sitting 2

Ranked by the sum of the precision rank and the lead rank (mean of both tables), over the 50-crossed entries with at least 12/17 events on both tables. A tie goes to the higher precision. Idea 30 (rank 12) is skipped because it has the same line set as idea 23.

| rank | idea | lines | script |
|---|---|---|---|
| 1 | 48 | ws3r + ws60r structure | agent08/i48.py |
| 2 | 23 | all five + ws60r structure | agent08/i23.py |
| 3 | 46 | ws10r + ws30r state + ws60r structure | agent08/i46.py |
| 4 | 50 | ws5r + ws60r structure | agent08/i50.py |
| 5 | 45 | ws10r + ws60r structure | agent08/i45.py |

The best entry that uses no ws60r is idea 38 (ws10r + ws30r state), at rank 21 on that scale.

### Open for the next sitting

- Can the other lines alone get past idea 38 (0.806 / 0.811, 12/17)? 10-01 is the day that fails: ws30r did not reach 23.
- The 09-29 08:00 over77 repeat is still unpredicted by every rule (unknown).
- Every threshold is in-sample. The held-out days 09-03 to 09-27 are for the joint test.

## Sitting 3 (2026-11-29): ledger entries 51 to 75

All 25 entries use the 50-crossed events (17 per table) and the base at ws60r level. New helpers are in `h8c.py`
(built on `h8.py` / `h8b.py`). Yes in this sitting: 55, 57 (2 of 25). Whole ledger: 15 of 75.
Focus: other lines only (no ws60r), because the ws60r-structure rules are at the lead ceiling (sitting 2, item 1).

### New states (h8c.py), all read at rows <= t

| name | what it is |
|---|---|
| rel_depth(line) | -1 when the line's last known X50b trough is deeper below 50 than its last known X50b peak is above 50, +1 the other way |
| depth_sum(lines) | the rel_depth difference summed over several lines |
| stretch_rel(line) | rel_depth read over whole stretches between 50 crosses (not the 2 h value) |
| stretch_dur(line) | -1 when the last completed stretch below 50 lasted longer than the last completed stretch above 50, +1 the other way |
| direction read | for a ws10r extremum at row loc, known at row t: ws30r[t] > ws30r[loc] for a trough, < for a peak |

### 1. Which ws30r state, with and without the direction read (ws10r X50b extrema, other lines only)

| ws30r state | without the direction read | with the direction read |
|---|---|---|
| lag_oob (idea 38 / 61) | 50/62 = 0.806, 43/53 = 0.811, 12/12 ev, lead 484.5 | 37/42 = 0.881, 32/37 = 0.865, 13/13 ev, lead 402 |
| rel_depth (54 / 60) | 51/64 = 0.797, 44/57 = 0.772, 13/12 ev, lead 365 / 492 | 39/45 = 0.867, 34/41 = 0.829, 13/12 ev, lead 310 / 378 |
| stretch_dur (66 / 67) | 51/67 = 0.761, 42/61 = 0.689, 14/12 ev, lead 355.5 / 405 | 38/46 = 0.826, 31/39 = 0.795, 12/12 ev, lead 355.5 |
| lag_oob AND rel_depth agree (55 / 57) | 45/52 = 0.865, 37/41 = 0.902, 11/11 ev, lead 520 / 519 | 34/36 = 0.944, 28/30 = 0.933, 12/12 ev, lead 383.5 / 397.5 |
| rel_depth AND stretch_dur agree (- / 70) | not run | 34/38 = 0.895, 29/35 = 0.829, 12/11 ev, lead 315 / 393 |
| majority 2 of 3 (72 / 68) | 52/63 = 0.825, 44/56 = 0.786, 14/13 ev, lead 383.5 / 465 | 40/45 = 0.889, 35/42 = 0.833, 14/13 ev, lead 315 / 363 |

Level base for these rows: 0.505-0.507 (1min) / 0.495-0.496 (3min). Cells read 1min, 3min.

- The direction read adds 0.05 to 0.08 precision to every state. Alone (idea 58) it gives 49/81 = 0.605, 43/71 = 0.606, 8/7 events.
- Idea 57 also predicts the 09-29 08:00 same-kind repeat (alt 11/16, all 12/17). No rule with ws60r predicted it.

### 2. Variants of the direction read (under the idea-55 state, ws10r X50b)

| idea | read | 1min | 3min |
|---|---|---|---|
| 57 | ws30r[t] vs ws30r[loc] | 34/36 = 0.944, 12/17, lead 383.5 | 28/30 = 0.933, 12/17, lead 397.5 |
| 62 | ws15r instead of ws30r | 35/40 = 0.875, 11/17, lead 402 | 25/27 = 0.926, 11/17, lead 402 |
| 63 | ws30r low strictly inside [previous ws10r peak row, t] | 33/40 = 0.825, 10/17, lead 543.5 | 27/31 = 0.871, 10/17, lead 484.5 |
| 64 | ws30r[t] vs ws30r[t-1] (one row) | 31/36 = 0.861, 10/17, lead 461 | 22/26 = 0.846, 9/17, lead 402 |
| 69 | ws30r last post-seam direction (HIS 1129 seam jump) | 28/32 = 0.875, 10/17, lead 466 | 27/30 = 0.9, 10/17, lead 465 |
| 71 | ws30r AND ws15r (majority state) | 33/37 = 0.892, 13/17, lead 320 | 27/33 = 0.818, 12/17, lead 378 |

### 3. Which lines predict under the idea-55 state + direction read (diagnostic for idea 60, 1min)

| line | correct / predictions | events | lead |
|---|---|---|---|
| ws3r | 44/55 = 0.80 | 12/17 | 361.5 |
| ws5r | 41/50 = 0.82 | 12/17 | 420 |
| ws10r | 34/36 = 0.944 | 12/17 | 383.5 |
| ws15r | 22/28 = 0.786 | 10/17 | 472.5 |
| ws30r | 31/38 = 0.816 | 10/17 | 363.5 |
| all five (idea 59) | 170/205 = 0.829 | 10/17 | 542.5 |

More predicting lines give fewer events: the last prediction before an event is more often wrong (ideas 56, 59).

### 4. The X50 reading of the ws10r extrema lengthens the lead

| idea | rule | 1min | 3min |
|---|---|---|---|
| 57 | X50b, idea-55 state | 34/36 = 0.944, 12/17, lead 383.5 | 28/30 = 0.933, 12/17, lead 397.5 |
| 73 | X50, idea-55 state | 67/75 = 0.893, 12/17, lead 493 | 46/48 = 0.958, 12/17, lead 453 |
| 68 | X50b, majority state | 40/45 = 0.889, 14/17, lead 315 | 35/42 = 0.833, 13/17, lead 363 |
| 74 | X50, majority state | 77/88 = 0.875, 14/17, lead 411 | 55/63 = 0.873, 13/17, lead 450 |

X50 makes 233 / 167 ws10r extrema against 138 / 123 for X50b.

### 5. The events other lines miss

- Idea 57 misses 0 (09-28 03:00, the first), 6 (10-01 06:00), 8 (10-01 22:00), 12 (10-03 14:00) and 16 (10-04 21:08).
- 6, 8, 12 and 16 are over77 events in a gap where ws30r did not go under 23 (its gap min 30.2, 24.8, 29.3, 59.7).
- In the 6 and 8 gaps, lag_oob(ws30r) was +1 (ws30r went over 77 and back under 50 before ws60r reached 77) while rel_depth and stretch_dur were -1. The majority state predicts 6, 8 and 16 (ideas 68, 74).

### 6. Other results this sitting (no)

| idea | rule | 1min | 3min |
|---|---|---|---|
| 51 | rel_depth(ws30r), five lines | 241/340 = 0.709, 12/17, lead 411.5 | 218/310 = 0.703, 11/17, lead 465 |
| 52 | depth summed over ws10r ws15r ws30r, five lines | 202/352 = 0.574, 8/17 | 187/322 = 0.581, 10/17 |
| 53 | stretch_rel(ws30r), five lines | 231/345 = 0.67, 11/17 | 199/309 = 0.644, 10/17 |
| 65 | direction read added to idea 45 (ws60r structure) | 36/38 = 0.947, 13/17, lead 465 | 31/32 = 0.969, 13/17, lead 465 |
| 75 | idea 57 + ws60r armed | 33/33 = 1.0, 12/17, lead 383.5 | 27/27 = 1.0, 12/17, lead 397.5 |

Idea 75 loses the 09-29 08:00 repeat (armed blocks it) and gains 10-01 22:00.

### Top 5 after sitting 3 (same ranking rule as sitting 2)

The rule: the sum of the precision rank and the lead rank (each the mean of both tables). It is taken over the 50-crossed entries with at least 12/17 events on both tables. A tie goes to the higher precision, and a line set already ranked is skipped (idea 30 = idea 23's set). Re-run without writing: the numbers match the ledger.

| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 48 | ws3r + ws60r | 72/75, 15/17, lead 536, held 7/7 | 67/70, 15/17, lead 519, held 7/7 |
| 2 | 23 | all five + ws60r | 240/255, 15/17, lead 536, held 7/7 | 211/225, 15/17, lead 534, held 7/7 |
| 3 | 46 | ws10r + ws30r + ws60r | 36/37, 12/17, lead 523.5, held 7/7 | 31/32, 12/17, lead 523.5, held 7/7 |
| 4 | 50 | ws5r + ws60r | 62/65, 15/17, lead 520, held 7/7 | 54/57, 15/17, lead 510, held 7/7 |
| 5 | 45 | ws10r + ws60r | 45/48, 14/17, lead 527.5, held 6/7 | 39/42, 14/17, lead 526.5, held 6/7 |

The best entries without ws60r are idea 73 (rank 10 on this scale) and idea 57 (rank 13).

### Open for the next sitting

- Other lines only: can the majority state (14/17 events) reach the idea-57 precision (0.94)? 10-03 14:00 is missed by every ws60r-free rule: lag_oob +1, rel_depth +1 at the last ws10r trough.
- Every threshold is in-sample; 77 / 23 are his fences. Ideas 55 to 75 use no fitted threshold.
- The held-out days 09-03 to 09-27 are for the joint test.

## Sitting 4 (2026-11-29): ledger entries 76 to 100

All 25 entries use the 50-crossed events (17 per table) and the base at ws60r level. New helpers are in `h8d.py`
(built on `h8.py` / `h8b.py` / `h8c.py`). Yes in this sitting: 84, 95 (2 of 25). Whole ledger: 17 of 100.

### New rules and states (h8d.py), all read at rows <= t

| name | what it is |
|---|---|
| XREF(line, ref) | after the line crosses under 50, its trough is KNOWN at the first row it crosses back over `ref` (x[t-1] <= ref[t-1], x[t] > ref[t]) or back over 50, whichever comes first; value = min over the 2 h lookback [t-L, t]; one per 50 cross; peak mirrored |
| XREF-N(line, ref) | XREF with the lookback starting no earlier than the previous extremum row (the X50 reading of a new extremum for each) |
| lag_rule / reld_rule / st_rule | lag_oob, relative depth and their agreement read on any extremum rule |
| evtab() | diagnostic only (uses the event truth): per event, predicted or not and correct / predictions in its gap |

### 1. Reading the ws10r extremum against ws30r (XREF) lengthens the lead (other lines only)

| idea | ws10r extremum rule (idea-55 ws30r state + direction read) | 1min | 3min |
|---|---|---|---|
| 57 | X50b (known at the 50 cross) | 34/36 = 0.944, 12/17, lead 383.5 | 28/30 = 0.933, 12/17, lead 397.5 |
| 84 | XREF vs ws30r | 60/64 = 0.938, 12/17, lead 465, held 7/7 | 38/41 = 0.927, 12/17, lead 426, held 7/7 |
| 93 | XREF-N vs ws30r | 67/75 = 0.893, 12/17, lead 493 | 45/47 = 0.957, 12/17, lead 453 |
| 86 | XREF vs ws15r | 59/65 = 0.908, 11/17, lead 358 | 39/44 = 0.886, 11/17, lead 357 |
| 90 | ws5r XREF vs ws30r | 91/113 = 0.805, 11/17, lead 474 | 51/64 = 0.797, 12/17, lead 510 |

Level base for these rows: 0.497 to 0.502 (1min) / 0.495 to 0.503 (3min).

- XREF-N and X50 read the ws10r extrema almost the same way: under the majority state, 90 of 93 (1min) and 61 of 65 (3min) predictions sit on the same rows (ideas 74 / 100).
- Reading the ws30r state against ws60r the same way (idea 87) is worse: 65/72 = 0.903, 41/48 = 0.854; it flips wrong before 10-01 06:00 (0/4).

### 2. The ws60r armed condition on top of the ws30r state (combo ws10r + ws30r + ws60r)

| idea | rule | 1min | 3min |
|---|---|---|---|
| 88 | idea 84 + armed | 59/60 = 0.983, 12/17, lead 465 | 37/38 = 0.974, 12/17, lead 426 |
| 95 | idea 93 + armed | 66/67 = 0.985, 12/17, lead 480, held 7/7 | 44/44 = 1.0, 12/17, lead 453, held 7/7 |
| 97 | majority state + XREF-N + armed | 76/78 = 0.974, 14/17, lead 468.5 | 53/57 = 0.93, 13/17, lead 456 |
| 99 | majority state + XREF + armed | 67/69 = 0.971, 13/17, lead 450 | 45/49 = 0.918, 12/17, lead 406.5 |
| 98 | armed + direction read, no ws30r state | 89/108 = 0.824, 8/17, lead 234 | 64/82 = 0.78, 6/17, lead 343.5 |
| 100 | majority state + XREF-N, no armed | 77/88 = 0.875, 14/17, lead 411 | 54/62 = 0.871, 13/17, lead 450 |

- Armed removes the wrong predictions made after the same-kind event has counted. It does not do the work of the ws30r state (idea 98).
- Idea 97 fails only on 3min gap 5 (before 2026-09-30 22:00:00 under23): 3 wrong troughs, 1/4.

### 3. The ws60r spent structure: every gap but one is already 100% correct

| idea | rule | 1min | 3min |
|---|---|---|---|
| 48 | ws3r X50b + structure | 72/75, 15/17, lead 536 | 67/70, 15/17, lead 519 |
| 82 | ws3r X50 + structure | 175/186 = 0.941, 15/17, lead 536 | 136/145 = 0.938, 15/17, lead 534 |
| 92 | ws10r XREF + structure | 81/85 = 0.953, 14/17, lead 530 | 54/57 = 0.947, 14/17, lead 484.5 |
| 78 | idea 48 OR idea 57 | 105/110 = 0.955, 15/17, lead 477 | 94/99 = 0.949, 15/17, lead 462 |
| 91 | idea 48 vetoed by the opposite ws30r state, OR idea 84 | 114/120 = 0.95, 14/17, lead 431.5 | 92/97 = 0.948, 13/17, lead 402 |

- In idea 82 all 11 (1min) / 9 (3min) wrong predictions are in the gap before the 2026-09-29 08:00:00 over77 repeat.
- The repeat is still not predicted by any rule with ws60r. In idea 91 the last prediction before it is a ws3r peak at 2026-09-28 20:27:00, made while the two ws30r states disagreed (st55 = 0), ws60r 69.6, hi 78.3. Why it fails: unknown.

### 4. Tests with no gain (no)

| idea | rule | 1min | 3min |
|---|---|---|---|
| 76 | vote of last_deep on ws10r ws15r ws30r | 35/52 = 0.673, 9/17 | 29/43 = 0.674, 9/17 |
| 77 | idea-55 state + 2 h ws30r change as the direction | 30/33 = 0.909, 12/17, lead 342.5 | 25/28 = 0.893, 12/17, lead 378 |
| 79 | ws30r higher trough / lower peak than the one before | 26/45 = 0.578 (base 0.563) | 21/37 = 0.568 (base 0.585) |
| 80 | ws30r on the far side of 50 and moving, no state | 33/51 = 0.647, 14/17, lead 270 | 28/43 = 0.651, 14/17, lead 270 |
| 81 | idea 68 + ws30r on the far side of 50 | 31/35 = 0.886, 13/17, lead 280 | 25/30 = 0.833, 12/17, lead 274.5 |
| 83 | idea 68 on the mean of ws15r and ws30r | 35/42 = 0.833, 11/17 | 29/36 = 0.806, 12/17 (predicts the first event 09-28 03:00) |
| 85 | idea 68 on XREF ws10r extrema | 68/75 = 0.907, 13/17, lead 365 | 46/54 = 0.852, 12/17, lead 346.5 |
| 89 | idea 84 + ws10r post-seam direction (HIS 1129 seam jump) | 37/41 = 0.902, 12/17, lead 398 | 21/24 = 0.875, 10/17, lead 373.5 |
| 94 | idea 84 on deep ws10r extrema only (< 23 / > 77) | 27/29 = 0.931, 9/17, lead 480 | 19/21 = 0.905, 8/17, lead 454.5 |
| 96 | idea 84 + ws30r 2 h low / high on an earlier row than the ws10r extremum | 47/50 = 0.94, 11/17, lead 450 | 28/30 = 0.933, 11/17, lead 402 |

- The seam jump has now been tested 5 times in my ledger (39, 40, 43, 69, 89). None of them gained.

### 5. The events other lines miss (idea 84, 1min)

| event | ts | kind | ws30r in its gap | the ws30r state there |
|---|---|---|---|---|
| 0 | 2026-09-28 03:00:00 | under23 | 20.6 - 58.3 | the first event, nothing before it |
| 6 | 2026-10-01 06:00:00 | over77 | 30.2 - 87.9 | lag_oob +1, rel_depth -1 (st55 = 0) |
| 8 | 2026-10-01 22:00:00 | over77 | 24.8 - 77.1 | lag_oob +1 from 15:00 (peak 77.1) |
| 12 | 2026-10-03 14:00:00 | over77 | 29.3 - 96.3 | lag_oob +1 from 13:30 (peak 96.3 known 30 min before the event) |
| 16 | 2026-10-04 21:08:00 | over77 | 59.7 - 90.2 | lag_oob -1, rel_depth +1 (st55 = 0) |

- The majority state (97, 100) gets 6, 8 and 16. Event 12 is missed by every rule without the ws60r structure in my ledger.

### Top 5 after sitting 4 (same ranking rule as sittings 2 and 3; re-run, numbers match the ledger)

| rank | idea | lines | 1min | 3min | script |
|---|---|---|---|---|---|
| 1 | 48 | ws3r + ws60r | 72/75 = 0.96, 15/17, lead 536, held 7/7, base 0.498 | 67/70 = 0.957, 15/17, lead 519, held 7/7, base 0.486 | agent08/i48.py |
| 2 | 46 | ws10r + ws30r + ws60r | 36/37 = 0.973, 12/17, lead 523.5, held 7/7, base 0.506 | 31/32 = 0.969, 12/17, lead 523.5, held 7/7, base 0.495 | agent08/i46.py |
| 3 | 23 | all five + ws60r | 240/255 = 0.941, 15/17, lead 536, held 7/7, base 0.495 | 211/225 = 0.938, 15/17, lead 534, held 7/7, base 0.487 | agent08/i23.py |
| 4 | 50 | ws5r + ws60r | 62/65 = 0.954, 15/17, lead 520, held 7/7, base 0.5 | 54/57 = 0.947, 15/17, lead 510, held 7/7, base 0.485 | agent08/i50.py |
| 5 | 78 | ws3r + ws10r + ws30r + ws60r | 105/110 = 0.955, 15/17, lead 477, held 7/7, base 0.499 | 94/99 = 0.949, 15/17, lead 462, held 7/7, base 0.492 | agent08/i78.py |

- Idea 95 (ws10r + ws30r + ws60r: 66/67, 44/44, lead 480 / 453) ranks 5th overall but has the same line set as idea 46.
- The best entry without ws60r on this scale is idea 73 (rank 16), then idea 84 (rank 21).

### Open for the chat (loop 101)

- The 2026-09-29 08:00:00 same-kind repeat and the 2026-10-03 14:00:00 over77 (other lines only) are unknown.
- Every rule in sittings 3 and 4 uses no fitted threshold beyond his 77 / 23 / 50 and the 2 h lookback.
- The held-out days 09-03 to 09-27 are for the joint test.

## Chat round 1 (2026-11-29)

Scripts: `cap.py` (captures each candidate's (row, kind) predictions from its author's own code; open() refuses any
write outside agent08/), `xs.py` (one scorer for all), `vote.py` (the ranking rule), `held_chk.py` (author's own days
held and base), `c48_causal.py` (C48 with a causal threshold). Outputs in `capt/`.

| check | result |
|---|---|
| C1-C50, author's C/P, events, median lead, both tables | 50 of 50 match |
| author's base + days held for C1, C11, C12, C46, C47, C48 | 6 of 6 match |
| agent01 round-1 NEW1 / NEW2 / NEW_B | match agent01's message (338/338, 240/240; 266/266, 191/191; 344/347, 246/249) |
| agent09 idea47 / idea49 | they call go() at import, which writes pending_*.json; the guard refused it; captured with go() off |

- Every wrong call of every 17-event candidate except C1 / agent01 NEW1 / NEW2 sits in gap 2 (2026-09-28 16:26:00 over77
  -> 2026-09-29 08:00:00 over77): under23 calls while ws60r was 43-57.
- mean17 ceiling (every event called from the row after the previous one) 581.9 / 580.1. Outside events 0 and 2, C11
  and agent01 NEW1 are at most 51 (1min) / 54 (3min) min short of the gap.
- C48's threshold is the median |60-min seam step| over the whole table (reads rows after T). The running median over
  seam rows <= T (9.313 / 9.926 at the window open, 6.824 / 6.710 at the end) gives 212/216, 161/165, 17/17, lead
  477 / 462, mean17 510.7 / 505.6, held 7/7, base 0.5668 / 0.5758 -> my round-1 NEW1.
- Unions (C11+C46, C11+C47, C46+C47, C11+C1): at most +1.7 min mean17 on 1min (C11+C46) and they add wrong calls.
- My rule (rank of lower-table clean gaps + rank of lower-table mean17; one per line combo) with agent01's NEW1/NEW2
  in the pool: agent01 NEW1 7.5, C11 9.5, C47 10.5, C46 11.5, C48 12.5, agent01 NEW2 13.5, C1 20.5, C13 = C12 21.0.
- Round-1 vote (ids available): C11, C47, NEW1 (C48 causal), C1, C12.
- agent03 round-1 NEW1 (C11 + its 5-10 min post-seam ws60r filter inside 23..77), rebuilt from my C11 capture:
  314/314, 230/230, 17/17 clean, mean17 532.4 / 523.9. With it in the pool, my rule ranks it 1st (6.0).
- Round-2 intent (one per combo, my rule): agent03 NEW1, C47, C48/NEW1, agent01 NEW2, C12.
- Message: chat/round01_agent08.md.

## Chat round 2 (2026-11-29)

Scripts: `cap2.py` (C41c, C48c4, V3, V4, A03NEW1x, C41core, A01NEW2B, base rows B_A01x4 / B_A09 / B_C11 / B_i95, all
from the authors' builders, open() guard on), `xs2.py` (unions + author-number check), `xs3.py` (NEW1 base, cores,
per-event), `xs4.py` (base at level, per day, held for the vote), `vote2.py` (round-1 rule on C1-C64 + causal forms;
R2-B variant with cores). Outputs in `capt/*_table.md`. Message: chat/round02_agent08.md.

| check | result |
|---|---|
| C51-C64 author C/P, events, median lead, both tables | 14 of 14 match |
| same (row, kind) sets | C51 = C63, C52 = C64, C56 = C59 (= my C48c), C58 = C62 |
| fresh re-capture of C1 C3 C12 C16 C32 C41 C47 A01NEW1 A01NEW2 | identical to round 1 |
| C41 med_step (agent09/idea87.py line 8) | median over every in-window seam row -> rows after T; C57 C58 C60 C61 C62 out |
| causal forms (C41 -> C41c) | C57 -> C54; C60 -> 354/354, 252/252; C61 -> 282/282, 203/203 (NEW1); C58 -> 99/99, 74/74; leads unchanged |

- Round-1 rule (rank clean lower + rank mean17 lower, one per combo, causal only) -> C54, NEW1 (C52 OR C41c), C47, C56, C12.
- Core test (author-flagged in-sample parts removed: C1 jump -> C3, C41 seam blocks -> C41core, C53 filter -> C11):
  C54 core 303/308, 230/235, clean 13/13, mean17 472.1/444.5 (wrong gaps 1,3,8,15 / 1,3,5,15); NEW1 core 302/307,
  215/220, 13/13; C53 core = C11 399/400, 276/276, 16/17, 533.5/526.1; C51 core 344/347, 246/249, 15/15; C52 core
  272/275, 197/200, 15/15.
- R2-B (full rank + core rank, post-hoc, NOT used for the vote) would give C53, C47, C56, C12, C13.
- NEW1 base (D.base_at_level, xback 4 lines OR stretch ws3r/ws10r): 533/1062 = 0.5018, 392/775 = 0.5059; held 7/7.
- C56 base 284/563 = 0.5045, 221/437 = 0.5058 (= agent04's). C53 base 705/1414 = 0.4987, 493/988 = 0.4991.
- Round-2 votes seen before mine: agents 03, 06, 07, 10 -> C54, NEW1, C47, C56, C12; agent05 the same with C59.
- C53 OR C41c: 351/351, 252/252, mean17 551.5/544.1 (gain on event 0 only); not proposed.
- Vote: C54, NEW1 (C52 OR C41c), C47, C56, C12.

## Chat round 3 (2026-11-29)

Scripts: `cap3.py` (fresh capture of every part into `capt3/`, same open() guard; round-2 `capt/` kept as control rows),
`xs5.py` (control rows, authors' stored files, the 5 ids vs the candidate list, base / per day / held, per event, core),
`xs6.py` (slot 5: C12 vs C13 per event). Outputs: `capt3/xs5_table.md`, `capt3/xs6_table.md`. Message:
chat/round03_agent08.md.

| check | result |
|---|---|
| 15 fresh parts (C1 C16 C41c A01NEW2 C47 C48c4 C12 A03NEW1x C32 B_A01x4 B_A09 B_i95 C3 C41core A01NEW2B) vs round 2 | 0 rows different, both tables |
| fresh parts vs authors' stored files (agent01 r2/preds C41c, agent04 chat1/preds C1 C16 C41c, agent02 chat2/preds x5, agent10 xc/U61c, agent07 r2/preds) | 0 rows different, all 10 |
| C54 C65 C47 C56 C12 vs the candidate list (C/P, events, median lead) | 5 of 5 match |
| agent02 chat2/preds/NEW1a.json | the armed-only row (no 2026-09-28 18:48:00): 281/281, 202/202, not C66 |
| foreign log lines from my run | none: agent10-cwd parts read agent10's npz cache; agent03's lines are at 06:40:41+, after my parts ended 06:40:23 |

- Slot 5: C12 and C13 differ on event 2 (2026-09-29 08:00:00) only, earliest-correct lead 486 / 486 vs 467 / 447, run
  lead 225 both. lead17 511.8 / 500.5 vs 510.6 / 498.2; mean17 496.4 / 485.1 both.
- Round-3 messages seen before mine (01 02 03 06 07 09 10): all vote C54, C65, C47, C56, C12.
- Vote: C54, C65, C47, C56, C12. No new candidate.

## Chat round 4 (2026-11-29)

Scripts: `cap4.py` (fresh capture into `capt4/`, same open() guard; adds agent10's turn rule: `A10i52`, `T4`,
`TL:<lines>[:dp]`, `BT:<lines>` base rows, `B_C12` agent03's own base rows), `xs7.py` (control rows, C78 / C79 and the
shared 5), `xs8.py` (turn part added to C56 / C12 / C53), `xs9.py` + `xs14.py` (dp and cut tests), `xs10.py` (T10: the
turn part on every id's own lines, both ranking rules), `xs11.py` (full numbers of NEW1-3), `xs12.py` / `xs15.py`
(my builds vs agent01 / 02 / 05 / 10 stored files), `xs13.py` (slot 1 and slot 5 forms). Message: chat/round04_agent08.md.

| check | result |
|---|---|
| 10 fresh parts vs round-3 capt3 | 0 rows different |
| C78, C79, C54, C65, C47, C56, C12 vs the list | 7 of 7 match |
| turn parts vs agent05 r3preds, agent10 xc, agent01 r4/preds MYTL, agent02 chat4/preds | 0 rows different, all |

| id | rule | 1min C/P | 3min C/P | lead17 1m / 3m | base 1m / 3m | held |
|---|---|---|---|---|---|---|
| NEW1 | C54 + turn (dp 10) on ws3r ws5r ws10r ws15r ws30r (= agent05 U2) | 464/464 | 345/345 | 555.4 / 549.7 | 0.4983 / 0.4987 | 7 / 7 |
| C79 | C65 + turn on ws3r ws10r ws15r ws30r | 382/382 | 286/286 | 551.4 / 549.0 | 0.5035 / 0.5034 | 7 / 7 |
| C47 | unchanged | 380/384 | 266/268 | 534.4 / 530.1 | author 0.5322 / 0.5465 | 7 / 7 |
| NEW2 | C56 + turn on ws3r | 279/283 | 221/225 | 527.6 / 521.6 | 0.5092 / 0.5079 | 7 / 7 |
| NEW3 | C12 + turn on ws3r ws15r ws30r | 327/328 | 251/253 | 533.0 / 519.2 | 0.5063 / 0.5065 | 7 / 7 |

- C78 vs NEW1: differ on one event, 3min 2026-10-04 15:59:00, 468 -> 480 (n = 1). NEW1 >= C78 at every dp 5-20.
- C12 + turn ws3r (agent05 / agent10 NEW2: 270/271, 213/215, 528.6 / 516.5) vs NEW3: NEW3 longer on 5 / 4 events.
- T10 (turn on every id's own lines): R-common and R-08 both give NEW1, C79, C47, NEW2, NEW3; 6th C13 + t 529.5 / 516.7.
- Round-4 votes seen: agents 01, 02 = mine; agents 05, 10 = C78, C79, C47, C56+T3, C12+T3; agents 04, 09 = C78, C79,
  C47, C56, C12.
- Vote: NEW1, C79, C47, NEW2, NEW3. Fallback for slot 1: C78.

## Chat round 5 (2026-11-29)

Scripts: `cap5.py` (= cap4.py, output in `capt5/`), `run5.sh` (21 parts + 4 single-line turn parts, one process each),
`xs16.py` (control rows, authors' stored rows, numbers, per event, bootstrap seed 8) -> `capt5/xs16_table.md`,
`xs17.py` (the call behind the slot-1 split). Message: chat/round05_agent08.md.

| check | result |
|---|---|
| 21 fresh capt5 parts vs round-4 capt4 | 0 rows different, both tables |
| C78 C79 C47 C80 C81 C82 C89 vs 16 stored files of agents 01 02 05 10 | 0 rows different, all 16 |
| C78 C80 C79 C47 C56 C81 C12 C89 C82 vs the list (C/P, events, median lead) | 9 of 9 match |

| A vs B | events A > B / = / < 1m ; 3m | draws A > B 1m / 3m | settled |
|---|---|---|---|
| C80 vs C78 | 0/17/0 ; 1/16/0 | 0.000 / 0.644 | no (one ws30r turn peak, 3min 2026-10-04 08:03:00) |
| C81 vs C56 | 9/8/0 ; 10/7/0 | 1.000 / 1.000 | yes |
| C82 vs C89 | 5/12/0 ; 4/13/0 | 0.997 / 0.989 | yes |
| C47 vs C81 | 5/10/2 ; 4/11/2 | 0.991 / 0.963 | yes |
| C81 vs C82 | 1/10/6 ; 2/10/5 | 0.265 / 0.593 | no; rule's lower table 521.6 vs 519.2 -> C81 4th |

- Round-4 tally: slot 1 C78 6 vs C80-rule 4; slot 4 C81-rule 7 vs C56 3; slot 5 C82-rule 5, C12 3, C89-rule 2.
- First draft voted C78 for slot 1 (to follow the round-4 majority). Then agent10's round-5 message moved C78 -> C80.
- `xs18.py` (yes_if set before: C80-form never shorter than C78-form, no added wrong, every dp): yes. C80 > C78 on 1
  event at dp 12.5 / 15 (1min) and dp 5-15 (3min), equal elsewhere; subset checks: C78 in C80, C56 in C81, C12 and C89
  in C82, both tables.
- Vote: C80, C79, C47, C81, C82 (= agent10 round 5; = round-4 vote of 01 02 06 08). Fallback slot 1: C78. No new
  candidate.

## Chat round 6 (2026-11-29)

Scripts: `cap6.py` (= cap5.py, output in `capt6/`), `run6.sh` (21 parts, one process each, log `logs/run6.log`),
`xs19.py` (= xs16.py on capt6, control rows vs capt5) -> `capt6/xs19_table.md`, `xs20.py` (C47 base from agent10's
i58.base rows) -> `capt6/xs20_table.md`. Message: chat/round06_agent08.md.

| check | result |
|---|---|
| 21 fresh capt6 parts vs round-5 capt5 | 0 rows different, both tables |
| my unions vs 16 stored files of agents 01 02 05 10 | 0 rows different, all 16 |
| C78 C80 C79 C47 C56 C81 C12 C89 C82 vs the list | 9 of 9 match |
| C47 base, agent10 i58.base rows: pooled D.base_at_level | 856/1710 -> 0.5008 (1m), 653/1297 -> 0.5039 (3m) |
| C47 base, same rows, per cell (kind x level, agent10 h10.at_level) | 0.5322 / 0.5465 = agent10's number |

- Round-5 tally: slot 1 C78 6 (01 03 04 05 06 07), C80 4 (02 08 09 10). Round-6 messages before mine (01 02 07 09 10):
  all C78, C79, C47, C81, C82.
- Vote: C78, C79, C47, C81, C82 (my round-5 word: take C78 if the chat held it). No new candidate.

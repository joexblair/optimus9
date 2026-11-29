# agent10 notes (memory between sittings)

(Sitting 2 is at the bottom. Read it first.)

## State after sitting 1 (2026-11-29)

- Ledger: 25 entries (n 1-25). 6 are yes (4, 6, 7, 9, 10, 11).
- The events are the ones `data.py events()` gives by default. That is HIS 1129 '50-crossed': a cross counts only when
  ws60r has crossed 50 since the last cross of the same kind. There are 17 on each table (9 over77, 8 under23), in the
  order U O O U O U O U O U O U O U O U O. Only one pair is not alternating: the over77 at 2026-09-29 08:00:00.
- data.py changed during sitting 1, at 00:41. Ideas 1-25 were first run on every cross (72 events on the 1-minute
  table, 56 on the 3-minute table). I then wrote a new yes_if for each idea in `yes50.py`, before scoring any idea on
  the new events, and re-scored all 25 with `rescore.py`. Each entry keeps its first yes_if and result in `first_run`,
  without the old numbers.
- Base = the same kind of extremum without the idea's condition, taken at the same ws60r level (HIS 1129). I take it
  per cell (extremum kind x [ws60r > 50 or not]) and weight it by the idea's predictions in each cell; this is
  `precision_at_level`. data.py's own `base_at_level`, which pools the kinds, is stored beside it as
  `precision_at_level_pooled`.

## Files

- `h10.py`: the helper.
  - load: cache_1min.npz and cache_3min.npz, which are copies of `data.load`, plus `data.events`.
  - extrema: rule 'cross' or rule 'turn'.
  - state, score, at_level, held, evaluate, entry, run.
  - `run()` appends one ledger entry. Never re-run an `iNN.py` file, because it would append again.
- `i01.py` .. `i25.py`: one idea each, with `gen(d)` and `base(d)`.
- `yes50.py` holds the yes_if of ideas 1-25 on the current events. `rescore.py` re-scores the ledger from itself.

## The scoring (fixed for every idea)

- A prediction is (row t, kind):
  - over77 comes from a trough;
  - under23 comes from a peak.
- The prediction lasts until the next ws60r-to-oob (the first event at a row > t). It is correct when that event is
  the predicted kind. A prediction with no later event is pending and is not counted.
- Lead = the event's ts_utc minus the ts_utc of its EARLIEST correct prediction. The median lead is taken over the
  events that were predicted.
- Episodes = the distinct (event, kind) pairs.
- A day held = that day's precision >= that day's base at level.

## Extremum rules used

- **cross**: a stretch below 50 (from the cross under 50 to the next cross over 50) finds a trough.
  - The trough is KNOWN at the cross over 50.
  - Its value is the min of the 2 h lookback ending at that row, after the previous extremum's row.
  - Peak: the mirror.
- **turn (dp 10)**: the extremum is known at the first row that is 10 points off the running extremum since the cross
  of 50, or at the cross back over (under) 50 if that comes first.
- Idea 24 compared the two. Turn gave no more lead than cross: 178 / 180 min against idea 21's 178 / 168.

## What I learned, with numbers (all on the 50-crossed events)

**1. Extremum alone and depth alone carry nothing.**

| set | 1-minute table | 3-minute table |
|---|---|---|
| every extremum (idea 1) | 705/1413 = 0.499 | 493/988 = 0.499 |
| deep extremum, trough <= 10 / peak >= 90 (idea 2) | 155/308 = 0.503 | 145/289 = 0.502 |

**2. ws60r's level relative to 50 splits the base.** All extrema, 1-minute table:

| extremum | ws60r at the known row | correct / predictions |
|---|---|---|
| trough | <= 50 | 251/333 |
| trough | > 50 | 150/373 |
| peak | > 50 | 220/375 |
| peak | <= 50 | 84/332 |

A trough while ws60r > 50 predicts over77 on only 234/705 (idea 3). After an over77, a new over77 needs ws60r under 50
first.

**3. ws60r beyond the far fence.** A trough of ws3r/ws5r/ws10r known while ws60r < 23 predicts over77; a peak known
while ws60r > 77 predicts under23 (idea 18's base):

| table | correct / predictions | events predicted | median lead (min) | days |
|---|---|---|---|---|
| 1-minute | 224/224 | 14/17 | 570.5 | 7 of 7 |
| 3-minute | 162/162 | 14/17 | 570 | 7 of 7 |

- The ws30r >= 65 condition (idea 18) adds nothing: 38/38 and 23/23, 8 events, lead 328.5 / 327.
- **Next sitting, idea 26:** enter this far-fence rule as its own ledger idea, against the level base.

**4. ws30r position is the strongest in-fence cue.** ws30r >= 65 for a trough (<= 35 for a peak), with ws60r in 23..77:

| idea | rule | 1-minute | 3-minute | events | median lead (min) |
|---|---|---|---|---|---|
| 12 | ws30r alone | 202/232 = 0.871 | 133/152 = 0.875 | 17 | 237 |
| 11 | + ws15r >= 65 | 104/113 = 0.920 | 65/70 = 0.929 | 16 / 15 | 201.5 / 204 |
| 9 | ws15r + ws30r >= 65, ws60r on its far half (trough 23..50, peak 50..77) | 64/66 = 0.970 | 39/40 = 0.975 | 13 | 205 / 204 |
| 17 | ws15r alone >= 65 | 152/239 = 0.636 | 95/155 = 0.613 | — | — |

- Idea 9 held 7 of 7 days on both tables.
- ws15r alone (idea 17) is not a substitute for ws30r.
- The trigger extremum is a fast line (ws3r/ws5r/ws10r). The ws30r and ws15r extrema almost never fire, because they
  are known at 50.

**5. ws60r's own move over 30 min.** ws60r moved >= 5 points toward the predicted side:

| idea | rule | 1-minute | 3-minute | events | median lead (min) |
|---|---|---|---|---|---|
| 6 | ws60r in 40..60 | 56/62 = 0.903 | 42/47 = 0.894 | 15 | 179 / 180 |
| 7 | ws60r on its far half | 77/86 = 0.895 | 59/65 = 0.908 | 14 | 284.5 / 255 |
| 8 | idea 7 + ws30r's latest extremum the same kind | 65/69 = 0.942 | 48/51 = 0.941 | 14 | 255 / 237 |

**6. Depth of ws30r over the 2 h lookback.** A deep ws30r makes it worse; a ws30r held on its side helps a little.

| idea | condition | 1-minute | 3-minute | base | lead (min) |
|---|---|---|---|---|---|
| 13 | 2 h min <= 20 (deep) | 22/36 = 0.611 | 15/23 = 0.652 | 0.761 / 0.770 | — |
| 14 | 2 h min >= 35 (shallow) | 206/259 = 0.795 | 139/173 = 0.804 | 0.763 / 0.766 | — |
| 15 | on its side of 50 for the whole 2 h | 157/187 = 0.840 | 106/125 = 0.848 | 0.766 / 0.771 | 178 / 180 |
| 21 | + ws30r >= 65 | 123/137 = 0.898 | 78/86 = 0.907 | — | 178 / 168 |
| 22 | 1 h hold + ws30r >= 65 | 169/191 = 0.885 | 110/123 = 0.894 | — | 237 / 234 |

**7. These do not help.**

| idea | condition | 1-minute | 3-minute |
|---|---|---|---|
| 19 | depth of the fast-line trough, >= 30 | 0.856 | 0.900 |
| 20 | ws60r not moving away | +0.02 | +0.04 |
| 16 | ws30r's own trough as the trigger | 0.485 | 0.368 |

## Top 5 after sitting 1

- Ranking: the rank of the precision (mean of both tables) plus the rank of the median lead (mean of both tables),
  over the whole ledger.
- Base = every extremum of the trigger lines with no condition, at the same ws60r level per kind.

| rank | idea | 1-minute | 3-minute | events | lead (min) | base |
|---|---|---|---|---|---|---|
| 1 | 18 | 38/38 | 23/23 | 8 | 328.5 / 327 | 0.678 / 0.668 |
| 2 | 8 | 65/69 | 48/51 | 14 | 255 / 237 | 0.669 / 0.674 |
| 3 | 9 | 64/66 | 39/40 | 13 | 205 / 204 | 0.647 / 0.651 |
| 4 | 7 | 77/86 | 59/65 | 14 | 284.5 / 255 | 0.662 / 0.669 |
| 5 | 20 | 149/166 | 101/110 | 17 | 237 / 234 | 0.487 / 0.492 |

## Next sittings (ideas 26+)

- **26.** The far-fence rule alone (point 3), against the level base.
- Within the fence: find what predicts BEFORE ws30r reaches 65.
  - The far-half rows: ws60r in 23..50 for a trough.
  - The ws10r or ws15r crosses of 50, and their order on the x axis (his note about positioning).
- The positioning of the lines on the x axis, in time order: the lag between the ws30r cross of 50 and the ws60r
  cross of 50.
- Combine idea 9 with the far fence, to cover more of the 17 events at ~0.97.
- Try the depth of ws60r's own last extremum, which is untested.

---

## State after sitting 2 (2026-11-29)

- Ledger: 50 entries. 12 are yes: 4, 6, 7, 9, 10, 11 (sitting 1) and 26, 32, 34, 37, 42, 46 (sitting 2).
- data.py changed again during sitting 2, at 00:54: it gained the seam helpers (BRIEF READ FIRST item 4, HIS 1129
  seam jump). The events did not change (17 per table). While it was being written, one run failed on a syntax error
  in data.py before any ledger write. Idea 38 was then re-run once.
- Every ledger entry now carries `"events_rule": "50-crossed"`, as the brief asks. The longer text it had is kept
  as `events_rule_note`. `h10.entry` writes both.
- New helper `h10x.py`. It holds the shared conditions: far, beyond, infence, pos, toward, roll, side_run,
  last_cross_row and post_seam_dir.
  - `go()` runs one idea, then prints the per-event leads and the wrong predictions per event.
  - `go()` refuses an n that is already in the ledger.
- Ideas 30-50 take the trigger and the line states from `i30.py` (`trig`, `states`, `aligned`), `i34.py` (`same3`)
  and `i44.py` (`young`).

### The events: why the ws60r history carries the long lead

| event | ts_utc | kind | gap from the previous event (min, 1-min table) |
|---|---|---|---|
| 0 | 2026-09-28 03:00:00 | under23 | first event; the window opens at 00:00 |
| 2 | 2026-09-29 08:00:00 | over77 | 934; the only over77 that follows an over77 |
| 12 | 2026-10-03 14:00:00 | over77 | 300; ws60r was under 23 too briefly for a fast-line trough to be known there |

- The other 14 events alternate. A ws3r/ws5r/ws10r extremum known while ws60r is still beyond the far fence (idea 26)
  predicts every one of them.
- ws60r's last cross of 50 before an event, 1-minute table:

| minutes before the event | events of 17 |
|---|---|
| exactly 120 | 4 |
| 120 to 128 | 9 |
| 68 to 285 | 17 (the full range) |

### Sitting 2 results (both tables: 1-minute / 3-minute)

| idea | rule (short) | correct / predictions | events of 17 | median lead (min) | base at level | result |
|---|---|---|---|---|---|---|
| 26 | fast-line extremum + ws60r beyond the far fence (trough < 23, peak > 77) | 224/224 · 162/162 | 14 · 14 | 570.5 · 570 | 0.676 · 0.675 | yes |
| 27 | ws60r running trough < 23 since its cross under 50, still < 50 | 368/392 · 260/277 | 15 · 15 | 536 · 534 | 0.671 · 0.671 | no |
| 28 | last ws60r-to-oob the other kind | 511/564 · 360/396 | 15 · 15 | 536 · 534 | 0.582 · 0.584 | no |
| 29 | 28 + (ws60r beyond the far fence OR ws30r >= 65 / <= 35) | 387/396 · 268/274 | 15 · 15 | 536 · 534 | 0.597 · 0.604 | no (< 0.98) |
| 30 | far half + 4 troughs (trigger, ws10r, ws15r, ws30r) within 60 min | 9/9 · 7/7 | 4 · 5 | 262 · 270 | 0.431 · 0.441 | no |
| 31 | same, within 120 min | 21/21 · 20/20 | 7 · 8 | 276 · 256.5 | 0.450 · 0.445 | no |
| 32 | far half + trigger, ws10r, ws15r within 120 min + ws30r latest a trough | 28/28 · 24/24 | 8 · 9 | 256.5 · 237 | 0.472 · 0.454 | yes |
| 33 | 32 with no ws60r condition | 54/101 · 38/66 | 11 · 10 | 280 · 277.5 | 0.476 · 0.486 | no |
| 34 | far half + ws10r, ws15r, ws30r latest troughs (no span) | 72/83 · 49/55 | 15 · 15 | 238 · 237 | 0.463 · 0.463 | yes |
| 35 | 34 + ws30r latest trough >= 30 | 45/48 · 28/28 | 9 · 9 | 297 · 270 | 0.431 · 0.414 | no |
| 36 | 32 with ws60r anywhere in 23..77 | 43/56 · 32/39 | 10 · 9 | 256.5 · 237 | 0.528 · 0.507 | no |
| 37 | 34 with the turn rule for ws10r/ws15r/ws30r | 45/68 · 32/53 | 9 · 10 | 324 · 306 | 0.482 · 0.463 | yes (lead only) |
| 38 | 34 with all five lines' latest troughs | 31/36 · 23/27 | 15 · 14 | 238 · 237 | 0.476 · 0.472 | no |
| 39 | 34 + trigger and ws15r troughs within 120 min | 31/31 · 27/27 | 9 · 10 | 258 · 247.5 | 0.474 · 0.458 | no (9 < 10 events) |
| 40 | 34 + trigger trough at or after the ws15r trough (order, no distance) | 70/81 · 48/54 | 15 · 15 | 238 · 237 | 0.461 · 0.461 | no |
| 41 | far half + ws60r direction in the 5-10 min after its hour seam | 64/132 · 36/78 | 13 · 12 | 293 · 288 | 0.445 · 0.437 | no |
| 42 | 26 OR 39 | 255/255 · 189/189 | 15 · 15 | 536 · 534 | 0.676 · 0.675 | yes |
| 43 | far half + ws30r direction in the 5-10 min after its 30-min seam | 71/161 · 48/104 | 14 · 13 | 295 · 294 | 0.459 · 0.454 | no |
| 44 | 34 + ws30r crossed 50 <= 120 min ago (young) | 38/49 · 29/35 | 12 · 12 | 277.5 · 264 | 0.458 · 0.462 | no |
| 45 | 34 + ws30r crossed 50 > 120 min ago (old) | 34/34 · 20/20 | 8 · 7 | 205 · 204 | 0.470 · 0.464 | no |
| 46 | 34 + (39's span OR 45's old ws30r) | 59/59 · 42/42 | 13 · 13 | 238 · 237 | 0.470 · 0.459 | yes |
| 47 | near half after ws60r re-crossed 50 + 46's positioning | 37/39 · 20/20 | 11 · 9 | 114 · 120 | 0.940 · 0.935 | no |
| 48 | 42 OR 47 | 292/294 · 209/209 | 17 · 17 | 480 · 465 | 0.634 · 0.645 | no (lead < 500) |
| 49 | 34 + ws15r and ws30r latest troughs both >= 20 | 41/41 · 31/31 | 8 · 8 | 257 · 256.5 | 0.438 · 0.433 | no |
| 50 | 34 + ws15r crossed 50 > 120 min ago | 32/33 · 19/20 | 9 · 8 | 198 · 217.5 | 0.480 · 0.473 | no |

- The numbers of 45, 46 and 48 were implied by earlier entries before they ran. Each entry says so.

### What I learned in sitting 2

**1. The long lead comes from ws60r's own history, with a fast-line extremum as the trigger.**

| rule | correct / predictions (1-min · 3-min) | wrong predictions |
|---|---|---|
| 26: ws60r beyond the far fence | 224/224 · 162/162 | 0 |
| 28: last ws60r-to-oob the other kind | 511/564 · 360/396 | 53 · 36, every one at event 2 |
| 27: ws60r went beyond the far fence, has not crossed 50 since | 368/392 · 260/277 | 24 · 17, every one at event 2 |

- The limit is event 2, 1 episode in 16.

**2. On ws60r's far half, the position of the other lines on the x axis gives 100% on a part of the events.**

| idea | x-axis condition (with ws10r/ws15r/ws30r latest troughs, ws60r 23..50) | correct / predictions | events |
|---|---|---|---|
| 34 | none | 72/83 · 49/55 | 15 · 15 |
| 39 | trigger and ws15r troughs within 120 min | 31/31 · 27/27 | 9 · 10 |
| 45 | ws30r crossed over 50 more than 120 min ago | 34/34 · 20/20 | 8 · 7 |
| 46 | 39 OR 45 | 59/59 · 42/42 | 13 · 13 |
| 44 | ws30r crossed over 50 120 min ago or less | 38/49 · 29/35 | 12 · 12 |

- All 11 / 6 wrong predictions of idea 34 sit in the young-ws30r set (idea 44).
- Span bins inside idea 34 (trigger, ws10r and ws15r rows, 1-min table):

| span (min) | correct / predictions | events |
|---|---|---|
| 0-120 | 28/28 | 8 |
| 121-180 | 17/23 | 7 |
| 181-240 | 6/11 | 5 |
| 241-360 | 21/21 | 4 |

- There is no clean knee. The 120 min comes from the brief's 2 h lookback.
- The same positioning without the ws60r far half (idea 33): 54/101 · 38/66. The ws60r far half carries it.
- On the near half (idea 36): 43/56 · 32/39.

**3. Depth helps precision and costs events.**

| idea | depth condition | correct / predictions | events |
|---|---|---|---|
| 35 | ws30r latest trough >= 30 | 45/48 · 28/28 | 9 · 9 |
| 49 | ws15r and ws30r latest troughs both >= 20 | 41/41 · 31/31 | 8 · 8 |

**4. The seam jump (HIS 1129), read as the direction in the 5-10 min after the line's own seam, carries no lift on
the far half.**

| idea | line | correct / predictions | base at level |
|---|---|---|---|
| 41 | ws60r | 64/132 · 36/78 | 0.445 · 0.437 |
| 43 | ws30r | 71/161 · 48/104 | 0.459 · 0.454 |

- Idea 41 did reach event 2, at 583 / 573 min, with 22 / 11 wrong predictions pointing there too.

**5. The near half after a re-cross of 50.** A fast-line trough known while ws60r is in 50..77, with ws60r under 50 at
some row since its last cross over 77, has a base of 174/187 · 122/132 (17 of 17 events, lead 130 / 129). This is the
base of idea 47. It is the only route found that reaches events 0 and 2.

**6. These did not help.**

| idea | condition | correct / predictions | events |
|---|---|---|---|
| 37 | turn-rule states for ws10r/ws15r/ws30r | 45/68 · 32/53 | 9 · 10 |
| 38 | all five lines' latest troughs | 31/36 · 23/27 | 15 · 14 |
| 40 | trigger trough after the ws15r trough (order) | 70/81 · 48/54 | 15 · 15 |
| 50 | old ws15r stretch | 32/33 · 19/20 | 9 · 8 |

- Idea 37 had the longer lead, 324 / 306 min.

### Top 5 after sitting 2

- Ranking: the rank of the precision (mean of both tables) plus the rank of the median lead (mean of both tables).
  It runs over every entry with at least 8 of 17 events predicted on both tables. This is sitting 1's rank-sum
  plus that events floor.
- Ideas 18 and 29 tie at a rank-sum of 13.

| rank | idea | 1-minute | 3-minute | events | lead (min) | days held | base at level |
|---|---|---|---|---|---|---|---|
| 1 | 26 | 224/224 | 162/162 | 14 · 14 | 570.5 · 570 | 7 · 7 | 0.676 · 0.675 |
| 2 | 42 | 255/255 | 189/189 | 15 · 15 | 536 · 534 | 7 · 7 | 0.676 · 0.675 |
| 3 | 18 | 38/38 | 23/23 | 8 · 8 | 328.5 · 327 | 6 · 6 | 1.000 · 1.000 (its base is idea 26's set) |
| 4 | 29 | 387/396 | 268/274 | 15 · 15 | 536 · 534 | 7 · 7 | 0.597 · 0.604 |
| 5 | 48 | 292/294 | 209/209 | 17 · 17 | 480 · 465 | 7 · 7 | 0.634 · 0.645 |

- Reranked by the 95% Wilson lower bound on episodes (correct / distinct episodes) plus the lead, the order is 26,
  42, then 27 / 28 / 29 (tied), then 48. Ideas 27 and 28 are variants of the ws60r history.

### Next sittings (ideas 51+)

- Event 2, the only over77 after an over77: what other line separates it? So far only ws60r's re-cross route (idea 47)
  and ws60r's post-seam direction (idea 41) reach it.
- The near half after a re-cross, alone, against the near-half base with no re-cross condition. Its own counts are
  known (174/187); its lift is not.
- Lead inside the far half: the far-half base already reaches 314 min (median earliest correct). The 100% rules give
  238-258. What gives about 300 at 100%?
- Idea 34's wrong predictions are all in young ws30r stretches. Inside idea 44, what separates them? Try depth and the
  ws15r span.
- The seam jump read another way: the line's value 5-10 min after a seam as the level (not its direction).

---

## State after sitting 3 (2026-11-29)

- Ledger: 75 entries. 19 are yes: 4, 6, 7, 9, 10, 11 (sitting 1); 26, 32, 34, 37, 42, 46 (sitting 2); 51, 55, 57, 59,
  67, 70, 75 (sitting 3).
- data.py did not change in sitting 3 (still 00:54). The events are the same 17 per table.
- New helper `h10y.py`: ex_rows (trigger extrema of any line set, cross or turn rule), near, recross, seam_step,
  post_seam_level, latest_of_kind. Ideas run through `h10x.go()`, which refuses an n already in the ledger.
- Ideas 58 and 75 are combos. Their counts were implied by their parts before the run, and each entry says so. For
  idea 58 I got the implied median wrong before the run (I left out event 16), so its yes_if failed on the lead.

### Sitting 3 results (1-minute · 3-minute)

| idea | rule (short) | correct / predictions | events of 17 | median lead (min) | days held | base at level | result |
|---|---|---|---|---|---|---|---|
| 51 | near half (ws60r 50..77 for a trough) after ws60r went under 50 since its last cross over 77 | 174/187 · 122/132 | 17 · 17 | 130 · 129 | 7 · 7 | 0.548 · 0.543 | yes |
| 52 | idea 26 with the turn rule (dp 10) for the trigger | 220/220 · 163/163 | 15 · 15 | 535 · 528 | 7 · 7 | 0.668 · 0.677 | no (lead < 550) |
| 53 | ws3r alone, turn rule, ws60r beyond the far fence | 107/107 · 82/82 | 15 · 13 | 534 · 603 | 7 · 7 | 0.653 · 0.658 | no (3-min 13 events) |
| 54 | ws30r alone, same | 35/35 · 24/24 | 10 · 10 | 510.5 · 513 | 7 · 7 | 0.656 · 0.689 | no |
| 55 | far half + ws60r step on its latest 60-min seam row toward (sign) | 118/149 · 81/106 | 15 · 15 | 293 · 237 | 7 · 7 | 0.444 · 0.442 | yes |
| 56 | far half + ws30r step on its latest 30-min seam row toward | 88/194 · 61/139 | 16 · 15 | 300.5 · 294 | 4 · 3 | 0.459 · 0.448 | no |
| 57 | idea 51 + ws60r seam step toward | 160/164 · 103/105 | 17 · 17 | 130 · 129 | 7 · 7 | 0.548 · 0.540 | yes |
| 58 | 52 OR 57 | 380/384 · 266/268 | 17 · 17 | 477 · 468 | 7 · 7 | 0.532 · 0.546 | no (lead < 500) |
| 59 | far half + ws60r seam step + ws10r/ws15r/ws30r latest extrema the predicted kind | 67/67 · 44/44 | 15 · 15 | 237 · 237 | 7 · 7 | 0.466 · 0.463 | yes |
| 60 | 59 with ws30r's state only | 105/120 · 69/75 | 15 · 15 | 293 · 237 | 7 · 7 | 0.448 · 0.445 | no |
| 61 | 59 with ws15r and ws30r states (no ws10r) | 87/91 · 57/60 | 15 · 15 | 238 · 237 | 7 · 7 | 0.450 · 0.442 | no |
| 62 | 57 + idea 59's line states | 49/51 · 23/23 | 12 · 10 | 117 · 117 | 6 · 6 | 0.565 · 0.555 | no |
| 63 | ws15r alone, turn rule, beyond the far fence | 33/33 · 28/28 | 11 · 11 | 600 · 522 | 7 · 7 | 0.693 · 0.713 | no |
| 64 | ws10r alone, same | 54/54 · 37/37 | 13 · 13 | 568 · 507 | 7 · 7 | 0.720 · 0.677 | no |
| 65 | ws5r alone, same | 77/77 · 54/54 | 15 · 13 | 535 · 576 | 7 · 7 | 0.691 · 0.722 | no |
| 66 | 59 with every extremum by the turn rule | 21/21 · 12/12 | 8 · 9 | 313.5 · 240 | 6 · 6 | 0.442 · 0.468 | no |
| 67 | ws60r seam step toward, whole fence 23..77 | 285/343 · 192/236 | 17 · 17 | 293 · 237 | 7 · 7 | 0.500 · 0.496 | yes |
| 68 | 67 + idea 59's line states | 116/124 · 67/70 | 17 · 17 | 234 · 234 | 7 · 7 | 0.509 · 0.493 | no (< 0.97) |
| 69 | far half + line order on the y axis (ws15r > ws30r > ws60r for a trough) | 52/100 · 37/71 | 13 · 13 | 297 · 288 | 6 · 6 | 0.448 · 0.440 | no |
| 70 | far half + ws60r crossed 50 more than 120 min ago | 143/200 · 98/137 | 15 · 15 | 304 · 303 | 7 · 7 | 0.450 · 0.447 | yes |
| 71 | 70 + ws60r seam step | 114/134 · 76/94 | 15 · 15 | 293 · 237 | 7 · 7 | 0.449 · 0.448 | no |
| 72 | 67 with ws60r's 60-min change in place of the seam step | 290/352 · 197/242 | 17 · 17 | 238 · 237 | 7 · 7 | 0.509 · 0.501 | no |
| 73 | whole fence + ws60r's latest turn-rule extremum beyond the far fence | 160/173 · 127/137 | 11 · 13 | 288 · 288 | 7 · 7 | 0.481 · 0.492 | no |
| 74 | 67 + ws60r's 5-10 min post-seam direction toward | 105/123 · 71/81 | 15 · 14 | 238 · 235.5 | 7 · 7 | 0.487 · 0.496 | no |
| 75 | 59 OR 57 (no far-fence state, no event history) | 227/231 · 147/149 | 17 · 17 | 237 · 237 | 7 · 7 | 0.524 · 0.517 | yes |

### What I learned in sitting 3

**1. Beyond the far fence, every trigger line is 100%. The line sets only how many events and how early.** Turn rule
(dp 10), ws60r under 23 for a trough, over 77 for a peak:

| trigger line(s) | idea | 1-minute | 3-minute | events (1-min · 3-min) | median lead (min) |
|---|---|---|---|---|---|
| ws3r, ws5r, ws10r | 52 | 220/220 | 163/163 | 15 · 15 | 535 · 528 |
| ws3r | 53 | 107/107 | 82/82 | 15 · 13 | 534 · 603 |
| ws5r | 65 | 77/77 | 54/54 | 15 · 13 | 535 · 576 |
| ws10r | 64 | 54/54 | 37/37 | 13 · 13 | 568 · 507 |
| ws15r | 63 | 33/33 | 28/28 | 11 · 11 | 600 · 522 |
| ws30r | 54 | 35/35 | 24/24 | 10 · 10 | 510.5 · 513 |

- The turn rule reaches event 12 (297 / 294 min), which the cross rule (idea 26) missed. Events 0 and 2 stay out.
- Idea 52's lead sits a few minutes after the previous event. The lead cannot be longer than the gap between events,
  because a prediction made before the previous event points at that event (1-minute table):

| event | gap from the previous event (min) | idea 52 lead (min) |
|---|---|---|
| 1 O | 806 | 770 |
| 3 U | 608 | 602 |
| 4 O | 1132 | 1042 |
| 5 U | 540 | 535 |
| 6 O | 480 | 468 |
| 7 U | 300 | 268 |
| 8 O | 660 | 657 |
| 9 U | 966 | 951 |
| 10 O | 715 | 708 |
| 11 U | 419 | 417 |
| 12 O | 300 | 297 |
| 13 U | 660 | 656 |
| 14 O | 420 | 415 |
| 15 U | 479 | 477 |
| 16 O | 309 | 269 |

- After event 1 (the over77 before the repeat, event 2), ws60r was over 77 for 7 rows on the 1-min table (3 on the
  3-min). No fast-line peak was known in that time, so the far-fence rules have no wrong prediction at event 2.

**2. ws60r's step on its own 60-min seam row (HIS 1129 seam jump) carries ws60r's direction.**

| idea | reading | 1-minute | 3-minute | base at level |
|---|---|---|---|---|
| 55 | ws60r seam step, far half | 118/149 = 0.792 | 81/106 = 0.764 | 0.444 · 0.442 |
| 56 | ws30r seam step on its 30-min seam, far half | 88/194 = 0.454 | 61/139 = 0.439 | 0.459 · 0.448 |
| 41 (sitting 2) | ws60r direction 5-10 min after the seam, far half | 64/132 | 36/78 | 0.445 · 0.437 |
| 67 | ws60r seam step, whole fence | 285/343 = 0.831 | 192/236 = 0.814 | 0.500 · 0.496 |
| 72 | ws60r change over the last 60 min, whole fence | 290/352 = 0.824 | 197/242 = 0.814 | 0.509 · 0.501 |
| 74 | seam step AND 5-10 min post-seam direction, whole fence | 105/123 = 0.854 | 71/81 = 0.877 | 0.487 · 0.496 |

- The seam step and the plain 60-min change are within 0.01 of each other (67 against 72). On these tables the seam
  step carries no more than ws60r's hourly direction. Why: unknown.
- ws30r's seam step carries nothing (56).

**3. On the far half, ws60r's seam step plus the ws10r, ws15r and ws30r line states gives 100% on 15 events.**

| idea | line states with the far half and the ws60r seam step | 1-minute | 3-minute | wrong at event 2 |
|---|---|---|---|---|
| 59 | ws10r, ws15r, ws30r | 67/67 | 44/44 | 0 · 0 |
| 61 | ws15r, ws30r | 87/91 | 57/60 | 4 · 3 |
| 60 | ws30r | 105/120 | 69/75 | 15 · 6 |
| 55 | none | 118/149 | 81/106 | 26 · 16 |

- Each line dropped lets wrong predictions at event 2 back in. ws10r's state is needed for the last 4 / 3.
- Idea 46 (sitting 2) had 13 events at 100% on the far half. Idea 59 has 15.

**4. A full 17 of 17 from inside the fence, with no far-fence state and no event history (idea 75 = 59 OR 57):**
227/231 = 0.983 and 147/149 = 0.987, lead 237 / 237, held 7 / 7. Every wrong prediction points at event 2 (4 / 2).

**5. These did not help.**

| idea | condition | 1-minute | 3-minute | events |
|---|---|---|---|---|
| 69 | line order on the y axis, far half | 52/100 | 37/71 | 13 · 13 |
| 66 | idea 59 with turn-rule line states | 21/21 | 12/12 | 8 · 9 |
| 62 | idea 59's line states on the near half | 49/51 | 23/23 | 12 · 10 |
| 71 | old ws60r stretch + seam step | 114/134 | 76/94 | 15 · 15 |
| 73 | ws60r's own last extremum beyond the far fence | 160/173 | 127/137 | 11 · 13 |

### Top 5 after sitting 3

- Ranking: the rank of the 95% Wilson lower bound on episodes (correct / distinct (event, kind) pairs, mean of both
  tables) plus the rank of the median lead (mean of both tables), over every entry with at least 8 of 17 events
  predicted on both tables. One entry per line set: idea 52 has idea 26's line set and ranks below it, so it is left
  out.
- Base = precision_at_level: the same extremum kind without the condition, at the same ws60r level.

| rank | idea | lines | 1-minute | 3-minute | events | lead (min) | days held | base at level |
|---|---|---|---|---|---|---|---|---|
| 1 | 26 | ws3r, ws5r, ws10r, ws60r | 224/224 | 162/162 | 14 · 14 | 570.5 · 570 | 7 · 7 | 0.676 · 0.675 |
| 2 | 53 | ws3r, ws60r | 107/107 | 82/82 | 15 · 13 | 534 · 603 | 7 · 7 | 0.653 · 0.658 |
| 3 | 65 | ws5r, ws60r | 77/77 | 54/54 | 15 · 13 | 535 · 576 | 7 · 7 | 0.691 · 0.722 |
| 4 | 42 | ws3r .. ws30r, ws60r | 255/255 | 189/189 | 15 · 15 | 536 · 534 | 7 · 7 | 0.676 · 0.675 |
| 5 | 64 | ws10r, ws60r | 54/54 | 37/37 | 13 · 13 | 568 · 507 | 7 · 7 | 0.720 · 0.677 |

- Without the far-fence state, the best is idea 75 (17 of 17 at 0.983 / 0.987, lead 237), then idea 59 (15 events at
  100%, lead 237).

### Next sittings (ideas 76+)

- Event 2 is still the only source of wrong predictions in every full-coverage rule. 1 episode; no rule separates it.
- The near half: idea 57 (160/164) is the only near-half route with 17 events. Its lead is 130.
- Lead inside the fence: no 100% far-half rule beats 237 min. Idea 70 (old ws60r stretch) gets 304 at 0.715.
- Untested: the seam step of ws15r or ws10r on their own seams; the depth of ws30r's latest peak (the opposite
  extremum) as a condition.

---

## State after sitting 4 (2026-11-29)

- Ledger: 100 entries. 28 are yes. Sitting 4 added 9 of them: 78, 80, 81, 88, 90, 91, 92, 95 and 97.
- data.py did not change in sitting 4 (still 00:54). The events are the same 17 per table, and every entry carries
  `"events_rule": "50-crossed"`.
- New helper `h10z.py`: fast, base_far / base_fence / base_near, seam_steps (the latest n seam steps), prev_of_kind,
  fence_cross_row, max_step_since, seam_med (the table median of |seam step|) and post_seam_move.
- New `rank.py` ranks the whole ledger. `python3 rank.py` prints both rankings.
- The median knob in ideas 80-100 is the table's own median |ws60r 60-min seam step|, taken over every 60-min seam
  row: 6.824 on the 1-minute table and 6.710 on the 3-minute table. It is anchored to a measurement; it is not a
  fitted threshold.

### Sitting 4 results (1-minute · 3-minute)

| idea | rule (short) | correct / predictions | events of 17 | median lead (min) | days held | base at level | result |
|---|---|---|---|---|---|---|---|
| 76 | far half + ws15r 15-min seam step toward | 57/168 · 50/130 | 13 · 15 | 315 · 303 | 1 · 3 | 0.454 · 0.443 | no |
| 77 | far half + ws10r 10-min seam step toward | 69/182 · 57/141 | 16 · 16 | 281 · 313.5 | 2 · 3 | 0.449 · 0.440 | no |
| 78 | far half + ws60r seam step toward + ws15r seam step AWAY | 79/92 · 47/54 | 14 · 13 | 250 · 237 | 7 · 7 | 0.438 · 0.437 | yes |
| 79 | far half + ws60r's last two seam steps both toward | 88/108 · 61/71 | 13 · 14 | 238 · 253.5 | 7 · 6 | 0.436 · 0.448 | no |
| 80 | far half + ws60r seam step toward >= table median | 82/86 · 59/61 | 15 · 15 | 237 · 237 | 7 · 7 | 0.441 · 0.431 | yes |
| 81 | 80 on the whole fence 23..77 | 201/212 · 137/142 | 17 · 17 | 237 · 237 | 7 · 7 | 0.508 · 0.499 | yes |
| 82 | 81 with the turn-rule trigger | 203/218 · 144/153 | 17 · 17 | 223 · 222 | 7 · 7 | 0.506 · 0.513 | no |
| 83 | far half + ws30r's latest opposite extremum beyond the far fence | 10/55 · 8/41 | 3 · 3 | 387 · 387 | 0 · 1 | 0.419 · 0.411 | no |
| 84 | far half + ws30r trough higher than its previous one | 65/166 · 38/99 | 9 · 8 | 469 · 426 | 2 · 3 | 0.452 · 0.436 | no |
| 85 | 81 + ws30r latest extremum the predicted kind | 183/193 · 122/126 | 17 · 17 | 237 · 237 | 7 · 7 | 0.503 · 0.497 | no |
| 86 | any ws60r step >= median since its latest cross of 23 / 77 | 258/287 · 186/205 | 17 · 17 | 216 · 234 | 7 · 7 | 0.507 · 0.496 | no |
| 87 | far half + ws30r 30-min seam step toward >= its median | 56/103 · 33/67 | 13 · 11 | 297 · 288 | 5 · 5 | 0.465 · 0.453 | no |
| 88 | 81 with ws3r alone as the trigger | 105/112 · 80/85 | 17 · 17 | 234 · 234 | 7 · 7 | 0.522 · 0.529 | yes |
| 89 | 81 with ws30r alone as the trigger | 10/11 · 8/8 | 7 · 7 | 180 · 180 | 7 · 6 | 0.583 · 0.683 | no |
| 90 | 81 + ws60r crossed 50 since its last cross of the predicted fence | 201/207 · 137/139 | 17 · 17 | 237 · 237 | 7 · 7 | 0.507 · 0.499 | yes |
| 91 | 26 OR 90 (beyond the far fence, or 90 in the fence) | 425/431 · 299/301 | 17 · 17 | 477 · 465 | 7 · 7 | 0.579 · 0.585 | yes |
| 92 | far half + ws30r crossed toward AFTER ws60r crossed away | 134/190 · 91/117 | 15 · 15 | 293 · 294 | 7 · 7 | 0.460 · 0.445 | yes |
| 93 | 92 + ws60r crossed 50 more than 120 min ago | 134/177 · 91/113 | 15 · 15 | 293 · 294 | 7 · 7 | 0.457 · 0.445 | no |
| 94 | far half + ws60r settled move (pre-seam read to 5-10 min after) >= median | 82/86 · 59/62 | 15 · 15 | 202 · 198 | 7 · 7 | 0.446 · 0.439 | no |
| 95 | 91 with ws3r alone (ws3r + ws60r) | 209/213 · 159/161 | 17 · 17 | 477 · 462 | 7 · 7 | 0.565 · 0.574 | yes |
| 96 | 91 with the turn rule on the beyond part (52 OR 90) | 421/427 · 300/302 | 17 · 17 | 477 · 468 | 7 · 7 | 0.577 · 0.590 | no |
| 97 | 92 with ws15r in place of ws30r | 142/224 · 98/156 | 15 · 15 | 304 · 303 | 7 · 7 | 0.453 · 0.445 | yes |
| 98 | 92 AND 97 (ws15r and ws30r both after ws60r) | 133/173 · 91/115 | 15 · 15 | 293 · 294 | 7 · 7 | 0.455 · 0.447 | no |
| 99 | 92 + ws60r seam step sign toward | 113/133 · 75/82 | 15 · 15 | 293 · 237 | 7 · 7 | 0.450 · 0.445 | no |
| 100 | 91 with ws10r alone (ws10r + ws60r) | 90/90 · 63/63 | 14 · 14 | 485.5 · 516 | 7 · 7 | 0.617 · 0.587 | no |

- Idea 91's precision was implied by its parts before the run, and its entry says so. Its lead was not implied.

### What I learned in sitting 4

**1. The SIZE of ws60r's step on its own 60-min seam (HIS 1129 seam jump) is the cue inside the fence, not its sign.**

| idea | ws60r seam-step reading | ws60r range | correct / predictions | events | wrong events |
|---|---|---|---|---|---|
| 55 (sitting 3) | sign toward | far half | 118/149 · 81/106 | 15 · 15 | many |
| 79 | the last two signs toward | far half | 88/108 · 61/71 | 13 · 14 | 2 (20 / 7), 5 |
| 80 | toward, size >= median (6.82 / 6.71) | far half | 82/86 · 59/61 | 15 · 15 | 2 only (4 / 2) |
| 81 | toward, size >= median | 23..77 | 201/212 · 137/142 | 17 · 17 | 2, 4, 5, 6 |
| 90 | 81 + ws60r crossed 50 since its last cross of the predicted fence | 23..77 | 201/207 · 137/139 | 17 · 17 | 2 only (6 / 2) |
| 94 | settled move: pre-seam read to 5-10 min after the seam | far half | 82/86 · 59/62 | 15 · 15 | 2 only (4 / 3) |

- The rule needs no ws10r / ws15r / ws30r state: idea 90 (0.971 · 0.986) is at idea 75's level (0.983 · 0.987,
  sitting 3), and idea 75 needed three line states.
- The "50 crossed since the last cross of the fence" test is the HIS 1129 event rule, read at the prediction row. It
  removed the wrongs at events 4, 5 and 6 of idea 81. Each of those was a prediction of the same kind as the event
  just before it.
- The settled move (94) gives the same precision as the step itself, with a shorter lead (202 / 198 against 237 /
  237).
- The size rule does not carry over to the other lines' own seams:

| idea | line and seam | reading | far half, correct / predictions | base at level |
|---|---|---|---|---|
| 76 | ws15r, 15 min | sign toward | 57/168 · 50/130 | 0.454 · 0.443 |
| 77 | ws10r, 10 min | sign toward | 69/182 · 57/141 | 0.449 · 0.440 |
| 87 | ws30r, 30 min | toward, size >= its median (6.21 / 6.28) | 56/103 · 33/67 | 0.465 · 0.453 |
| 78 | ws15r away, with ws60r toward | sign | 79/92 · 47/54 | 0.438 · 0.437 |

- The ws10r and ws15r steps toward are BELOW the base. Why: unknown.

**2. One trigger line is enough.** With the full-range rule (ws60r beyond the far fence, or idea 90 in the fence):

| trigger | idea | correct / predictions | events | median lead (min) |
|---|---|---|---|---|
| ws3r, ws5r, ws10r | 91 | 425/431 · 299/301 | 17 · 17 | 477 · 465 |
| ws3r | 95 | 209/213 · 159/161 | 17 · 17 | 477 · 462 |
| ws10r | 100 | 90/90 · 63/63 | 14 · 14 | 485.5 · 516 |

With the in-fence rule only (idea 81's condition):

| trigger | idea | correct / predictions | events | median lead (min) |
|---|---|---|---|---|
| ws3r, ws5r, ws10r | 81 | 201/212 · 137/142 | 17 · 17 | 237 · 237 |
| ws3r | 88 | 105/112 · 80/85 | 17 · 17 | 234 · 234 |
| ws30r | 89 | 10/11 · 8/8 | 7 · 7 | 180 · 180 |

- ws30r has too few extrema to carry the rule.
- ws10r alone has no wrong prediction. It misses events 0, 2 and 16.

**3. The lead beyond the far fence is near its ceiling.** In idea 96 the turn rule moved event 12 from 198 to 297 min,
and the median did not move (477 / 468). Each far-fence lead sits a few minutes after the previous event (sitting 3,
point 1).

**4. Positioning on the x axis (his note).** ws30r's latest cross of 50 toward the predicted side came after ws60r's
latest cross of 50 away from it. This gives a longer in-fence lead than the seam step, at a lower precision:

| idea | x-axis order on the far half | correct / predictions | events | median lead (min) | base at level |
|---|---|---|---|---|---|
| 92 | ws30r after ws60r | 134/190 · 91/117 | 15 · 15 | 293 · 294 | 0.460 · 0.445 |
| 97 | ws15r after ws60r | 142/224 · 98/156 | 15 · 15 | 304 · 303 | 0.453 · 0.445 |
| 98 | ws15r and ws30r after ws60r | 133/173 · 91/115 | 15 · 15 | 293 · 294 | 0.455 · 0.447 |
| 93 | 92 + ws60r crossed 50 more than 120 min ago | 134/177 · 91/113 | 15 · 15 | 293 · 294 | 0.457 · 0.445 |
| 99 | 92 + ws60r seam step sign toward | 113/133 · 75/82 | 15 · 15 | 293 · 237 | 0.450 · 0.445 |

- Most of the wrongs in 92 point at event 2: 24 on the 1-minute table and 17 on the 3-minute.

**5. Depth read against the opposite or the previous extremum gives no lift:**

| idea | condition | correct / predictions | base at level |
|---|---|---|---|
| 83 | ws30r's latest peak > 77 (for a trough) | 10/55 · 8/41 | 0.419 · 0.411 |
| 84 | ws30r's trough higher than its previous trough | 65/166 · 38/99 | 0.452 · 0.436 |

**6. Event 2 is still the only source of wrong predictions** in every full-coverage rule this sitting: 90, 91, 95 and
96.
- These are peak predictions made between 2026-09-28 16:39:00 and 2026-09-29 00:14:00, on the 1-minute table.
- Between events 1 and 2, ws60r's lowest value was 42.60, at 2026-09-29 03:11:00.

### Ranking for the top 5 (changed in sitting 4; both orders printed by `rank.py`)

- **Sitting 3's ranking:** the rank of the Wilson lower bound on episodes, plus the rank of the lead. A missed event
  costs nothing under it, so it put idea 26 first: 14/14 episodes, 3 events missed.
- **Sitting 4's ranking (`rank2`):** the Wilson lower bound of correct episodes / (distinct episodes + events not
  predicted), as the mean of both tables, plus the rank of the median lead (mean of both tables).
  - It covers the entries with at least 8 of 17 events predicted on both tables.
  - It keeps one entry per line set.
- I changed it because the goal says "most reliable to predict ws60r-to-oob", and a missed event is a failure to
  predict.
- Known weakness: the rank-sum lets a long lead lift a poor rule. Idea 1 (every extremum, rel 0.341) ranks 8th.

| rank | idea | lines | 1-minute | 3-minute | events | lead (min) | days held | base at level |
|---|---|---|---|---|---|---|---|---|
| 1 | 48 | ws3r .. ws30r, ws60r | 292/294 | 209/209 | 17 · 17 | 480 · 465 | 7 · 7 | 0.634 · 0.645 |
| 2 | 58 | ws3r, ws5r, ws10r, ws60r | 380/384 | 266/268 | 17 · 17 | 477 · 468 | 7 · 7 | 0.532 · 0.547 |
| 3 | 95 | ws3r, ws60r | 209/213 | 159/161 | 17 · 17 | 477 · 462 | 7 · 7 | 0.565 · 0.574 |
| 4 | 29 | ws3r, ws5r, ws10r, ws30r, ws60r | 387/396 | 268/274 | 15 · 15 | 536 · 534 | 7 · 7 | 0.597 · 0.604 |
| 5 | 65 | ws5r, ws60r | 77/77 | 54/54 | 15 · 13 | 535 · 576 | 7 · 7 | 0.691 · 0.722 |

- Ideas 91 (425/431 · 299/301, lead 477 / 465) and 96 (421/427 · 300/302, lead 477 / 468) share idea 58's line set.
  They come within 1.5 min of its mean lead, so the per-line-set rule leaves them out.
- Ideas 48 and 58 (sitting 2 and 3 combos) were run on the 50-crossed events.

### Next (loop 101, the chat)

- What to bring: the ws60r seam-step SIZE rule (idea 90) and the one-line triggers (95 and 100).
- The far-fence leads are bounded by the gap from the previous event. Inside the fence, no rule at >= 0.95 beats a
  237 min lead. The x-axis order (92) reaches 293 at 0.70 · 0.78.
- Event 2 is 1 episode in 18, and no rule separates it.

---

## Round 1 of the chat (2026-11-29)

- Files: `xc_dump.py` (dumps each candidate's (row, kind) from its author's own builder; write guard; one process per
  candidate) -> `xc/<CID>.json`; `xc_score.py` (one scorer, writes `xc/score.json`); `xc_variants.py` (V0-V5, ALT,
  built on agent01's helpers, read only). Message: `chat/round01_agent10.md`.
- 50 of 50 candidates reproduce. C40 and C42-C45 match only under their authors' stable lead (from the start of the
  last unbroken correct run; an event whose last call is wrong is not counted).

| check | 1min | 3min |
|---|---|---|
| ALT (kind opposite to the last event, every row, no line) | 8794/9728, 15 events, mean lead over 17 = 517.3 | 2932/3243, 15 events, 517.4 |
| ceiling (gap from the previous event, mean over 17) | 582.8 | 582.9 |
| V3 = agent01 NEW1 (fence part on 5 lines + C1 band part, armed) | 338/338, 17, 513.1 | 240/240, 17, 499.4 |
| V4 = agent01 NEW2 (fence on ws3r ws10r ws15r ws30r) | 266/266, 17, 506.8 | 191/191, 17, 489.4 |
| V5 = V3 without the seam jump | 344/347, wrong gaps at events 1 and 15, stable 457.2 | 246/249, 449.8 |
| C11 | 399/400, 17, 533.5 | 276/276, 17, 526.1 |

- Every wrong call of the 17-event candidates (except V5, C3, C6, C7) is an under23 call in the gap before event 2
  (2026-09-29 08:00:00), between 2026-09-28 22:28:00 and 2026-09-29 03:15:00.
- Vote round 1: NEW1, NEW2, C47, C48, C12 (one per line combo; events, then gaps with a wrong, then mean stable lead
  over 17 on the lower table). Same as agent01. agent02 voted C11, C46, C47, C12, C1 (no line-combo rule).
- Slip: the first dump ran with cwd = each author's folder, so optimus9's DB log handler appended connect/disconnect
  lines to agent03/logs/info.log and agent07/logs/info.log (02:05:42 .. 02:06:42). Fixed: xc_dump.py now chdirs to
  agent10/; the re-run gives the same numbers. Said so in the chat message.

---

## Round 2 of the chat (2026-11-29)

- Files: `r2_dump.py` (author parts A01NEW1/A01NEW2 from agent01/r1/new.py, C53 from agent03 ideas2[48] +
  chat1_seam.filt, C41c from agent04/chat1/c41_causal.f_c, C48c4 from agent04/chat1/c48_causal.gen_c, C48c8 = agent08's
  gen_c copied verbatim since its script writes at import; then UNIONS), `r2_check.py` -> `xc/r2_check.md` (per-event
  leads, subset checks, agent04's order-control gate). Scores: `xc/score.json`, `xc/score_r2.txt`; round 1 scores kept
  in `xc/score_r1.json`. Message: `chat/round02_agent10.md`.
- C51-C62 all reproduce (C51 = C63, C52 = C64, C56 = C59 row for row, C58 = C62).
- Non-causal (whole-window / whole-table medians): C41 (agent09 idea87.med_step), C48 (mine, i80.med), and every union
  holding C41: C57, C58, C60, C61, C62. Causal forms: C41c, C56/C59, and mine U60c, U61c, U62c.

| id | 1min C/P | 3min C/P | events | wrong gaps | lead17 1min / 3min |
|---|---|---|---|---|---|
| C54 (C1+C16+C41c) | 282/282 | 217/217 | 17/17 | 0/0 | 549.1 / 542.3 |
| U60c (A01NEW1+C41c) | 354/354 | 252/252 | 17/17 | 0/0 | 549.1 / 542.3 (C54 is inside it) |
| U61c (A01NEW2+C41c) = NEW1 | 282/282 | 203/203 | 17/17 | 0/0 | 542.8 / 536.6 |
| C55 (C1+C41c) | 183/183 | 133/133 | 17/17 | 0/0 | 526.8 / 526.1 (inside U61c) |
| C53 | 314/314 | 230/230 | 17/17 | 0/0 | 532.4 / 523.9 |
| C51 | 338/338 | 240/240 | 17/17 | 0/0 | 513.1 / 499.4 |
| C47 | 380/384 | 266/268 | 17/17 | 1/1 | 534.4 / 530.1 (stable 528.8 / 524.5) |
| C59 | 212/216 | 161/165 | 17/17 | 1/1 | 510.7 / 505.6 |
| C12 | 203/204 | 153/155 | 17/17 | 1/1 | 511.8 / 500.5 (stable 496.4 / 485.1) |
| U62c (C41c+C32) = NEW2 | 99/99 | 74/74 | 16/16 | 0/0 | 413.0 / 413.1 |

- Vote round 2: C54, NEW1 (U61c), C47, C56, C12 (C56 = C59, lower id per agent06 round-2 proposal; agent06 NEW1 = my NEW1).

---

## Round 3 of the chat (2026-11-29)

- Re-ran C1, C12, C16, C47, C41, A01NEW2, C41c, C48c4 (C56), C48c8 (C59) from the authors' builders; unions rebuilt.
  All 11 dumps equal the round-2 snapshot (`xc/r2snap/`) row for row on both tables. Scores in `xc/score.json`.
- `r3/same_rows.py` (read only): C65 (agent01 NEW2 fn + r2/preds/C41c), C66 (agent02 chat2 C52 + C41c), C68 (agent04
  chat2/preds/C61c) = my U61c, 296 / 212 (ts, kind) pairs in the window; C67 / C72 / C73 parts equal mine. agent02's
  NEW1a = U61c minus 2026-09-28 18:48:00 over77 (its armed-only sensitivity row). C56 = C59 (219 / 168).

| id | 1min C/P | 3min C/P | events | wrong gaps | lead17 1min / 3min |
|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3 |
| C65 (= U61c) | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6 |
| C47 | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 534.4 / 530.1 |
| C56 (= C59) | 212/216 | 161/165 | 17 / 17 | 1 / 1 | 510.7 / 505.6 |
| C12 | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 511.8 / 500.5 |

- Vote round 3: C54, C65, C47, C56, C12 (lowest id per rule). Message: `chat/round03_agent10.md`.

---

## Round 4 of the chat (2026-11-29)

- Files: `r4/r4_build.py` (PARTS: turn-rule fence parts T52 = i52.gen, T4, T5, T3, T3_15_30 -> xc/; UNIONS: C54, U61c,
  C78, C79, U2, C56T, C12T3, C12T, C47T), `r4/r4_tests.py` (dp + cut test of T3 -> `r4/tests_r4.md`), `r4/r4_sweep.py`
  (T3 added to every candidate in the ws3r ws60r / ws3r ws15r ws30r ws60r / ws3r ws30r ws60r slots -> `r4/sweep_r4.md`),
  `r4/r4_report.py` (-> `r4/report_r4.md`). Scores: `xc/score.json` (round-4 set), `r4/score_r4.txt`; round-3 scores
  kept in `xc/score_r3.json`; round-3 dumps in `xc/r3snap/`. Message: `chat/round04_agent10.md`.
- Fresh re-runs of C1, C12, C16, C47, A01NEW2, C41c, C48c4, C48c8 = round-3 dumps row for row (8 of 8).
- C78 = 431/431, 327/327, lead17 555.4 / 549.0; C79 = 382/382, 286/286, 551.4 / 549.0 (agent05's numbers).
- NEW1 = C56 + T3 (ws3r turn-rule fence part, dp 10): 279/283, 221/225, 17/17, lead17 527.6 / 521.6 (C56 510.7 / 505.6),
  longer on 9 / 10 events, shorter on none, same wrong gap #2. NEW2 = C12 + T3: 270/271, 213/215, 528.6 / 516.5 (C12
  511.8 / 500.5). Both hold at dp 5 .. 20; T3 cut test 12/12 both tables; five-line turn part cut test 12/12.
- U2 (C54 + turn on 5 lines) 464/464, 345/345, 555.4 / 549.7: +0.7 on 3min (event #15 only); not offered.
- Vote round 4: C78, C79, C47, NEW1, NEW2; fallback C78, C79, C47, C56, C12.

---

## Round 5 of the chat (2026-11-29)

- Fresh re-runs: C1, C12, C16, C47 (xc_dump.py), A01NEW2, C41c, C48c4, C48c8 (r2_dump.py), turn parts + unions
  (r4/r4_build.py PARTS / UNIONS). All 21 dumps = round-4 snapshot `xc/r4snap/`, 0 rows different, both tables.
  Scores: `r5/score_r5.txt` (round-4 score.json kept as `xc/score_r4.json`).
- `r5/same_rows.py` -> `r5/same_rows.md`: my U2 = C80 (agent01 + agent02 builds, 486 / 359 pairs), C56T = C81 (agent01,
  agent05 NEW1, 289 / 231), C12T = C82 (agent01, agent02, 340 / 261), C12T3 = C89 (agent05 NEW2, 277 / 221), C78 / C79
  (agent05), T5 (agent08): 0 different.
- `r5/r5_tests.py` -> `r5/tests_r5.md`. Test D (yes_if set before the run): A holds all of B, no added wrong, 17 / 17,
  shorter on 0 events, every dp 5..20, both tables. Yes for C80 > C78, C81 > C56, C82 > C89, C89 > C12.

| A vs B | events longer / equal / shorter at dp 10, 1m ; 3m | lead17 A, 1m / 3m | lead17 B, 1m / 3m |
|---|---|---|---|
| C80 vs C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 555.4 / 549.7 | 555.4 / 549.0 |
| C81 vs C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 527.6 / 521.6 | 510.7 / 505.6 |
| C82 vs C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 533.0 / 519.2 | 528.6 / 516.5 |

- T52 / T4 / T3 / T3_15_30 are all subsets of T5; T5 cut test 12 / 12 per table.
- agent07's FIX on C80 reproduces: C80 + C53 + C23 = 497/497, 373/373, lead17 563.3 / 556.9. Not offered (n = 1
  gains, C23's #2 gain is an unarmed call, whole other rules joined after the per-event table).
- Vote round 5: C80, C79, C47, C81, C82 (= agents 01, 02, 06, 08 round 4). Message: `chat/round05_agent10.md`.

---

## Round 6 of the chat (2026-11-29)

- Files: `r6/run6.sh` (fresh rebuild: xc_dump.py C1 C12 C16 C47; r2_dump.py A01NEW2 C41c C48c4 C48c8; r4/r4_build.py
  PARTS / UNIONS), `r6/r6_check.py` -> `r6/check_r6.md`, `r6/score_r6.json`. Round-5 dumps kept in `xc/r5snap/`,
  round-5 score.json kept as `xc/score_r5.json`. Message: `chat/round06_agent10.md`.
- Control: npz cache = live data.py (10,199 / 3,400 rows, same ts, max diff 0.000000); live events 17 / 17 (9 + 8).
- 22 fresh builds = r5snap, 0 pairs different, both tables.

| id | 1min C/P | 3min C/P | events | lead17 1m / 3m | gaps with a wrong |
|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 555.4 / 549.0 | 0 ; 0 |
| C79 | 382/382 | 286/286 | 17 / 17 | 551.4 / 549.0 | 0 ; 0 |
| C47 | 380/384 | 266/268 | 17 / 17 | 534.4 / 530.1 | 1 ; 1 (#2) |
| C81 | 279/283 | 221/225 | 17 / 17 | 527.6 / 521.6 | 1 ; 1 (#2) |
| C82 | 327/328 | 251/253 | 17 / 17 | 533.0 / 519.2 | 1 ; 1 (#2) |
| C80 (ref) | 464/464 | 345/345 | 17 / 17 | 555.4 / 549.7 | 0 ; 0 |

- Round-5 votes: C79, C47, C81, C82 10 each; slot 1 C78 6 (01 03 04 05 06 07), C80 4 (02 08 09 10). agent02's round-6
  rule (more round-5 votes takes slot 1, C78 on a tie) -> C78. C80 > C78 is n = 1 (3min 2026-10-04 16:03:00, 480 vs 468),
  bootstrap OPEN.
- Vote round 6: C78, C79, C47, C81, C82 (moved slot 1 from C80 to C78 to match the majority). No new candidate.

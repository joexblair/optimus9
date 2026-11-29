# agent07 notes (my memory between sittings)

## Sitting 1 (2026-11-29), ledger entries 1-25

### Important: two event rules
- All 25 ledger entries ran on the OLD rule, every cross. That is 72 events on the 1-minute table and 56 on the 3-minute table, with the base taken without the ws60r level.
- Joe's 1129 change came after entry 25 (ledger written 00:41:04 UTC, BRIEF 00:41:24, data.py 00:42:01).
  - The new rule is 50-crossed: 17 events per table, 9 over77 and 8 under23.
  - The base is taken at ws60r's level.
- I re-ran all 25 ideas on the new rule, with the same scripts and the same yes_if, into `rerun_50crossed.jsonl`. These are NOT ledger entries.
  - Under the new rule, only idea 4, 5, 6 and 24 are yes.
- The top 5 below uses the re-run numbers.
- `helper.run()` now always scores on the new rule. `run_old` is kept for the record only.

### Files
| file | what |
|---|---|
| helper.py | extremum finder, scorer, kind x level base, ledger writer (`run`, `commit`, `single`, `both`, `union`) |
| cond21.py | the idea 21 ws30r conditions as reusable functions |
| i01.py .. i25.py | one script per idea; `AG7_RERUN=1 python3 iNN.py` re-runs it into rerun_50crossed.jsonl |
| ledger.jsonl | 25 entries, old rule (72 / 56 events) |
| rerun_50crossed.jsonl | the 25 ideas re-run on the new rule (17 / 17 events), level base |

### How I score
- A prediction is made at the row T where the extremum is KNOWN.
  - A trough predicts an over77.
  - A peak predicts an under23.
- The prediction lasts until the next ws60r-to-oob. It is correct if that event is its kind.
- lead_first = the event's ts minus the earliest correct prediction that points at it.
- lead_stable = the event's ts minus the first correct prediction after the last wrong one.
- days_held: a day holds when the idea's precision that day is above the base that day.
  - From idea 22 on, a perfect day (correct = predictions) also holds.
  - Ideas 1-21 used the strict rule, idea > base only.
- Level base (new rule): the base cells are kind x ws60r level (above / below 50) at the known row. Each cell is weighted by the idea's own predictions in it.
- flip-pred = a prediction whose kind is not the kind of the last event before T. repeat-pred = one whose kind is the same as that last event.

### Extremum rule used by most ideas ("rise", X = 10)
- A cross under 50 starts a trough search. A cross over 50 starts a peak search.
- The candidate is the lowest (or highest) value over the 2 h lookback, never before the row after the previous extremum. So troughs and peaks alternate.
- The extremum is known at the first row the line is 10 points off the candidate. If that never happens, it is known at the closing cross of 50.
- One extremum per search.
- The "close" rule (known at the cross back over or under 50) is known too late. Idea 1: ws15r is often still under 50 when the over77 comes.

### What I learned (numbers; old rule unless marked NEW)
| # | finding | 1min | 3min |
|---|---|---|---|
| 1 | a bare extremum carries nothing: ws15r troughs (close rule) vs every-row base | 41/80 51.2% vs 55.1% | 31/69 44.9% vs 50.9% |
| 3-6 | ws30r on the side of 50 is the working context (ws10r trough + ws30r>50 -> over77) | 43/56 76.8% vs 55.6% | 28/41 68.3% vs 47.6% |
| 4 | ws15r peak + ws30r<50 -> under23 | 22/28 78.6% vs 48.1% | 20/24 83.3% vs 52.9% |
| 8 | a deep extremum (trough <=23 or peak >=77) is WORSE than any depth | 26/41 63.4% vs 67.5% | 24/39 61.5% vs 70.6% |
| 9 | ws30r far from 50 (>60 or <40) is worse; ws30r in 50-60 / 40-50 is better | 63/98 64.3% vs 67.5% | 48/71 67.6% vs 70.6% |
| 19 | a FRESH ws30r cross (within 2 h) is worse | 28/51 54.9% vs 67.5% | 26/40 65.0% vs 70.6% |
| 20 | an ESTABLISHED ws30r side (last cross more than 2 h ago) is better | 53/69 76.8% vs 67.5% | 34/45 75.6% vs 70.6% |
| 21 | established side + shallow last far-side ws30r extremum (peak <77 / trough >23) | 27/27 100% vs 76.8% | 16/16 100% vs 75.6% |
| 24 | idea 21 conditions on the ws3r+ws5r+ws10r+ws15r union | 94/104 90.4% vs 68.0% | 61/68 89.7% vs 65.2% |
| 24 NEW | the same, new rule, level base | 79/104 76.0% vs 62.4%, 13/17 events | 52/68 76.5% vs 62.3%, 13/17 events |

Tested with no lift:
- higher troughs / lower peaks on ws10r (idea 11).
- ws15r agreeing with ws30r (idea 12).
- ws30r's last extremum state (idea 10).
- extremum after the ws30r cross (idea 14): 112 of 120 already were.
- ws30r as the extremum line (idea 15).
- the X = 20 known rule (idea 16), about the same as X = 10.
- ws15r as the context line (idea 25): 2 / 1 events.

NEW rule observations:
- For ideas 21, 23 and 24, EVERY miss is a repeat prediction.
  - Flip predictions: 24 → 79/79 and 52/52; 21 → 23/23 and 14/14; 23 → 23/23 and 15/15.
  - Repeat predictions: 24 → 0/25 and 0/16.
- 09-30 is the bad day for all three: 24 → 5/17 (1min) and 5/15 (3min); 23 → 0/7.
- The level base cells are very uneven. Idea 24's base, 1min:

| base cell (1min) | correct / predictions | rate |
|---|---|---|
| trough, ws60r below 50 | 34/34 | 100% |
| trough, ws60r above 50 | 70/144 | 49% |
| peak, ws60r above 50 | 25/31 | 81% |
| peak, ws60r below 50 | 52/116 | 45% |

- Longest reliable leads (NEW rule):

| idea | rule | 1min | 3min |
|---|---|---|---|
| 5 | ws10r peak + ws30r<50 | 39/64 60.9% vs 46.5%, 8/8 under23 events, lead 300 min, held 7/7 | 63.6% vs 46.8%, lead 298.5 min, held 7/7 |
| 16 | ws10r both kinds, X=20 + ws30r side | 69/117 59.0% vs 45.4%, 17/17 events, lead 296 min | 50/82 61.0% vs 46.6%, 16/17 events, lead 306 min |

### Top 5 now (NEW rule numbers, rerun_50crossed.jsonl)
| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 24 | ws3r ws5r ws10r ws15r + ws30r | 79/104 76.0% (base 62.4%), 13/17, lead 170 | 52/68 76.5% (62.3%), 13/17, lead 168 |
| 2 | 21 | ws10r + ws30r | 23/27 85.2% (72.0%), 10/17, lead 151 | 14/16 87.5% (78.5%), 9/17, lead 165 |
| 3 | 23 | ws5r + ws30r | 23/32 71.9% (60.9%), 10/17, lead 160.5 | 15/21 71.4% (55.6%), 8/17, lead 171 |
| 4 | 16 | ws10r (X=20) + ws30r side | 69/117 59.0% (45.4%), 17/17, lead 296 | 50/82 61.0% (46.6%), 16/17, lead 306 |
| 5 | 5 | ws10r peak + ws30r<50 | 39/64 60.9% (46.5%), 8/17, lead 300 | 28/44 63.6% (46.8%), 8/17, lead 298.5 |

### Next sitting: ideas to try (all on the new rule)
- Remove the repeat-prediction misses without reading ws60r. For example, another line's oob state or depth that differs between the repeat misses and the flip hits. Unknown so far.
- Check why 09-30 fails for ideas 21, 23 and 24. Unknown so far.
- Idea 16's long lead plus idea 21's conditions: does the earliest lead survive with the precision?
- ws30r inside 50-60 / 40-50 (idea 9 left-over: 18/22 and 12/14 on the old rule) on the new rule.
- The x-axis positioning: the time from the ws30r cross to the extremum, and the time order of troughs across lines (only idea 14 so far).

## Sitting 2 (2026-11-29), ledger entries 26-50 (all on the new rule: 50-crossed, 17 / 17 events, level base)

### Files added
| file | what |
|---|---|
| cond2.py | sitting-2 conditions: `run_ext` (ws30r running max / min since its last 50 cross), `near_*`, `oob_*`, `alt_*` (ws30r oob alternation), `far_*` (far side), `TR35/PK35`, `TR41/PK41`, `TR47/PK47` |
| i26.py .. i50.py | one script per idea |
| helper.py | + `ev_table` (per-event correct / wrong / lead), `LAST` (last preds), `AG7_PROBE=1` runs without writing |

### The parts of the rule, and what each one carries (1min | 3min, correct/predictions)
| part | what it reads | with it | without it |
|---|---|---|---|
| near (idea 26) | ws30r[T] within 10 points of its running max (trough) / min (peak) since its last cross of 50 | idea 35: 135/156 86.5% \| 88/102 86.3% | idea 34: 128/156 82.1% \| 83/99 83.8% |
| shallow (sitting 1) | last ws30r peak < 77 (trough) / last ws30r trough > 23 (peak) | idea 32: 125/144 86.8% \| 79/89 88.8% | idea 33: 161/240 67.1% \| 100/156 64.1% |
| gate: est 2 h OR ws30r gone oob since its cross | ws30r crossed 50 more than 2 h before T, or its running extreme since that cross is beyond 77 / 23 | idea 41: 150/166 90.4% \| 94/106 88.7%, stable lead 210 / 210 | idea 43: 240/280 85.7% \| 161/192 83.9%, stable lead 186 / 186 |
| alternation (idea 41, replaces shallow) | ws30r's most recent row < 23 or > 77 before its current 50 cross was on the far side | idea 41: 150/166 90.4% \| 94/106 88.7%, held 7 / 7 | idea 35 (shallow instead): 135/156 86.5% \| 88/102 86.3% |
| near distance | 10 points (the extremum rule distance) vs 20 | 10: 86.5% \| 86.3% | 20 (idea 38): 82.2% \| 83.0%, no lead gain |

### Lead against the wait (four-line union, 1min | 3min)
| wait | idea | precision | lead_first min | lead_stable min | events |
|---|---|---|---|---|---|
| est 2 h | 26 | 91.4% \| 90.2% | 170 \| 165 | 170 \| 144 | 13 \| 13 |
| est 1 h | 31 | 82.3% \| 80.3% | 297.5 \| 283.5 | 239 \| 231 | 16 \| 16 |
| none | 27 | 70.6% \| 70.5% | 365 \| 373.5 | 223 \| 237 | 17 \| 16 |
| ws30r gone oob | 32 | 86.8% \| 88.8% | 290 \| 282 | 210 \| 210 | 15 \| 15 |
| est 2 h OR oob | 35 | 86.5% \| 86.3% | 294 \| 289.5 | 222.5 \| 204 | 16 \| 16 |
| est 1 h OR oob (alternation) | 45 | 90.5% \| 88.4% | 298 \| 282 | 210 \| 210 | 15 \| 15 |

- The ws30r-gone-oob gate opens first on most events, so the est wait length barely moves the lead once the oob gate is in (idea 45 vs 41: +8 / +0 min).
- In the first 60 min after the ws30r cross the side + shallow + near predictions were 96/167 = 57% correct, 60-120 min 83/110 = 75%, after 120 min 85/95 = 89% (idea 27 predictions, 1min, a count, not a ledger entry).

### The far side (idea 46): long lead, few events
- Rule: a line trough while ws30r is still < 50, ws30r's last known extremum a trough < 23 known more than 2 h before T, not undercut since -> over77 (mirror for peaks).

| version | 1min | 3min | events | lead_first |
|---|---|---|---|---|
| 2 h wait (idea 46) | 32/32 100% vs 57.1% | 23/23 100% vs 58.9% | 5 \| 5 | 515 \| 504 |
| 1 h wait (idea 50) | 50/56 89.3% vs 57.5% | 36/42 85.7% vs 59.7% | 6 \| 5 | 562.5 \| 528 |

- It rarely fires because ws30r usually crosses back over / under 50 within 2 h of its own deep extremum being known.
- The 5 events: 09-28 16:26, 09-29 18:08, 09-30 22:00, 10-03 02:01, 10-04 08:00.

### Near side OR far side (idea 47) and its single lines
| idea | lines | 1min | 3min | events | lead_first | lead_stable | held |
|---|---|---|---|---|---|---|---|
| 47 | ws3r ws5r ws10r ws15r + ws30r | 182/198 91.9% vs 53.1% | 117/129 90.7% vs 54.1% | 15 \| 15 | 357 \| 357 | 240 \| 240 | 7 \| 7 |
| 48 | ws3r + ws30r | 87/94 92.6% vs 52.5% | 59/64 92.2% vs 53.7% | 15 \| 15 | 283 \| 282 | 240 \| 240 | 7 \| 7 |
| 49 | ws10r + ws30r | 42/46 91.3% vs 54.7% | 27/28 96.4% vs 55.9% | 13 \| 13 | 266 \| 267 | 225 \| 228 | 7 \| 7 |
| 36 (idea 35 rule) | ws15r + ws30r | 10/12 83.3% | 9/13 69.2% | 6 \| 6 | 166.5 | 166.5 | 3 \| 3 |

### Tested with no lift (sitting 2)
| idea | what | 1min | 3min |
|---|---|---|---|
| 30 | >= 3 other lines last made a deep extremum of the same kind | 66/117 56.4% vs 57.7% | 50/105 47.6% vs 57.6% |
| 39 | ws30r set its running extreme AFTER the extremum row (x-axis positioning) | 60/75 80.0% vs 87.3% | 45/52 86.5% vs 88.3% |
| 39 left-over | ws30r set it BEFORE the extremum row (arithmetic, not tested) | 75/81 92.6% | 43/50 86.0% |
| 40 | the extremum itself shallow (trough > 23 / peak < 77) | 97/110 88.2% vs 86.9% | 48/55 87.3% vs 86.8% |

### Where the remaining wrong predictions sit (idea 35 / 41 / 47, both tables)
- Every one is a repeat prediction: the same kind as the last event, made after ws60r already crossed.
  - 09-28 04:xx: under23 predictions after the 03:00 under23, while ws30r went on down to 3.3.
  - 10-03 16:31-17:06: over77 predictions after the 14:00 over77, while ws30r went on up to 87.5.
  - The 09-29 08:00 over77 follows an over77, so every under23 prediction between 09-28 16:26 and 09-29 08:00 is wrong.
- Lost events: 09-28 03:00 (first event, in the first 3 h of the window), 10-01 06:00 (ws30r crossed over 50 only 29 min before it, after a high of 87.9 at 00:40 that broke the alternation).
- Unknown: how to separate those repeat predictions from the lines alone.

### Top 5 now (all new rule)
| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 47 | ws3r ws5r ws10r ws15r + ws30r | 182/198 91.9% (53.1%), 15/17, lead 357, held 7 | 117/129 90.7% (54.1%), 15/17, lead 357, held 7 |
| 2 | 48 | ws3r + ws30r | 87/94 92.6% (52.5%), 15/17, lead 283, held 7 | 59/64 92.2% (53.7%), 15/17, lead 282, held 7 |
| 3 | 49 | ws10r + ws30r | 42/46 91.3% (54.7%), 13/17, lead 266, held 7 | 27/28 96.4% (55.9%), 13/17, lead 267, held 7 |
| 4 | 35 | ws3r ws5r ws10r ws15r + ws30r (shallow near side) | 135/156 86.5% (64.7%), 16/17, lead 294, held 6 | 88/102 86.3% (64.5%), 16/17, lead 289.5, held 7 |
| 5 | 46 | ws3r ws5r ws10r ws15r + ws30r (far side only) | 32/32 100% (57.1%), 5/17, lead 515, held 5 | 23/23 100% (58.9%), 5/17, lead 504, held 5 |

### Caveats
- The near part (idea 26) came from reading idea 24's 1min misses, so the 1min table is in-sample for it; the 3min table is the same days.
- Every number here is on 7 days and 17 events per table. 09-30 is the weakest day for the near-side rules (idea 41: 15/21 on 1min).

### Next sitting: ideas to try
- ws5r + ws30r under idea 47; ws3r + ws5r union under idea 47.
- The x-axis left-over from idea 39 (ws30r topped before the extremum row) as its own test on idea 47.
- A far-side rule that survives ws30r's quick re-cross of 50 (it now fires on 5 events only).
- The repeat predictions: any line state that differs between them and the flip predictions. Unknown so far.

## Sitting 3 (2026-11-29), ledger entries 51-75 (all on the new rule: 50-crossed, 17 / 17 events, level base)

### Files added
| file | what |
|---|---|
| cond3.py | seam helpers (`post_jump`: the post-jump direction of a line's own seam, 10 min), `extrema_seam` (seam known rule), `extrema_refound` (re-found extremum), far-side variants (`far0_*`, `far_at_*`, `far_rf_*`, `far_seam_*`), `stood`, `wait_*`, `L3` = ws3r ws10r ws15r, `stream`, `first_alarm`, `confirm_alarm`, `gate66_*`, `union_ex`, `show` |
| i51.py .. i75.py | one script per idea |
| probes/ | steering prints only, not ledger entries (p47 misses, p47b timing, seam.py jump sizes, trace30 ws30r trace, p60, p66) |

### Results 51-75 (correct/predictions, base at level, events, median lead_first / lead_stable min)
| # | idea | 1min | 3min | result |
|---|---|---|---|---|
| 51 | ws5r + ws30r under idea 47 | 54/61 88.5% (54.8%), 14/17, 294 / 208.5 | 32/39 82.1% (54.7%), 11/17, 270 / 204 | no |
| 52 | idea 47 + ws30r post-jump direction agrees (seam) | 75/82 91.5% (51.1%), 13/17, 269 / 235 | 45/49 91.8% (53.4%), 13/17, 210 / 180 | no |
| 53 | far side: seam post-jump direction in place of the 2 h wait | 29/43 67.4% (51.7%), 8/17, 529 / 0 | 19/28 67.9% (50.8%), 6/17, 526.5 / 0 | no |
| 54 | far side: ws30r back inside 23..50 in place of the wait | 36/63 57.1% (46.2%), 11/17, 535 / 0 | 23/46 50.0% (49.6%), 9/17, 528 / 0 | no |
| 55 | ws15r + ws30r under idea 47 | 15/15 100% (56.8%), 9/17, 418 / 418 | 12/13 92.3% (55.0%), 9/17, 414 / 414 | yes |
| 56 | ws3r + ws15r + ws30r under idea 47 | 101/108 93.5% (53.2%), 15/17, 357 / 272 | 71/77 92.2% (53.9%), 15/17, 357 / 273 | yes |
| 57 | idea 56, far wait from the row the ws30r extremum sits on | 109/120 90.8% (54.4%), 15/17, 415 / 272 | 76/85 89.4% (55.0%), 15/17, 414 / 273 | no |
| 58 | ws15r seam known rule (+ ws30r) under idea 47 | 13/14 92.9% (55.7%), 7/17, 419 | 10/11 90.9% (56.5%), 7/17, 420 | no |
| 59 | ws3r + ws10r + ws15r + ws30r under idea 47 | 139/149 93.3% (53.2%), 15/17, 357 / 272 | 93/100 93.0% (53.4%), 15/17, 357 / 273 | yes |
| 60 | ws30r alone: deep extremum stood 2 h after known | 14/18 77.8% (59.7%), 11/17, 539 / 368 | 14/18 77.8% (61.0%), 11/17, 537 / 366 | no |
| 61 | far side: established far side (2 h under 50) in place of the wait | 74/114 64.9% (52.0%), 11/17, 542 / 0 | 52/78 66.7% (54.8%), 10/17, 532.5 / 0 | no |
| 62 | stood deep ws30r extremum, ws30r side not read | 87/118 73.7% (59.0%), 10/17, 463.5 | 59/89 66.3% (57.6%), 10/17, 463.5 | no |
| 63 | idea 59, far wait also opens the near gate | 146/158 92.4% (53.8%), 15/17, 357 / 261 | 96/104 92.3% (53.8%), 15/17, 357 / 258 | no |
| 64 | idea 59, ws30r far extremum re-found after an undercut | 140/158 88.6% (53.5%), 15/17, 417 / 286 | 94/109 86.2% (53.7%), 15/17, 417 / 282 | no |
| 65 | ws10r + ws15r + ws30r under idea 47 | 56/60 93.3% (53.6%), 14/17, 276 / 245.5 | 37/39 94.9% (54.6%), 14/17, 271.5 / 247.5 | no |
| 66 | idea 59 + ws15r beyond the fence opens the near gate | 167/181 92.3% (54.4%), 15/17, 389 / 349 | 113/124 91.1% (54.9%), 15/17, 393 / 273 | no |
| 67 | idea 59 with the far wait at 1 h | 150/165 90.9% (54.4%), 15/17, 415 / 240 | 99/111 89.2% (54.6%), 15/17, 414 / 240 | no |
| 68 | far side: 60-min seam grid as the wait | 55/69 79.7% (55.2%), 9/17, 535 / 415 | 40/52 76.9% (57.5%), 8/17, 493.5 / 436.5 | no |
| 69 | idea 59 + ws15r AND ws10r beyond the fence open the near gate | 148/160 92.5% (53.4%), 15/17, 371 / 272 | 98/107 91.6% (54.1%), 15/17, 357 / 273 | no |
| 70 | idea 59, first alarm per ws30r stretch | 21/23 91.3% (58.6%), 14/17, 387 / 321.5 | 21/23 91.3% (57.0%), 14/17, 387 / 319.5 | yes |
| 71 | 1 h far side + ws10r and ws15r last troughs deep | 15/18 83.3% (52.6%), 4/17, 477.5 | 14/17 82.4% (52.8%), 4/17, 502.5 | no |
| 72 | idea 66, first alarm per ws30r stretch | 25/29 86.2% (61.9%), 14/17, 405.5 / 364 | 23/27 85.2% (60.7%), 14/17, 408 / 363 | no |
| 73 | idea 59, one alarm per stretch when 2 lines agree | 19/19 100% (58.6%), 14/17, 274.5 / 274.5 | 19/19 100% (58.1%), 14/17, 271.5 / 271.5 | no (lead < 340) |
| 74 | idea 73 on the 1 h far-wait stream (idea 67) | 20/21 95.2% (59.3%), 14/17, 320 / 320 | 20/21 95.2% (58.8%), 14/17, 316.5 / 316.5 | no (3min lead < 320) |
| 75 | idea 73 on the four-line union (ws5r back in) | 19/20 95.0% (58.4%), 14/17, 292 / 277 | 19/20 95.0% (59.1%), 14/17, 288 / 274.5 | no |

### What sitting 3 showed
- The far side is carried by the 2 h wait after ws30r's deep extremum is KNOWN.

| far-side wait (four-line union, far side only) | idea | 1min | 3min |
|---|---|---|---|
| 2 h after known | 46 | 32/32 100% | 23/23 100% |
| 1 h after known | 50 | 50/56 89.3% | 36/42 85.7% |
| first hh:00 seam + 10 min after known | 68 | 55/69 79.7% | 40/52 76.9% |
| seam post-jump direction, no wait | 53 | 29/43 67.4% | 19/28 67.9% |
| established far side (2 h under 50) | 61 | 74/114 64.9% | 52/78 66.7% |
| ws30r back inside 23..50, no wait | 54 | 36/63 57.1% | 23/46 50.0% |

- Dropping ws5r from the trigger lines raises precision at the same events and lead.

| trigger lines (+ ws30r context, idea 47 rule) | idea | 1min | 3min | events | lead_first |
|---|---|---|---|---|---|
| ws3r ws5r ws10r ws15r | 47 | 182/198 91.9% | 117/129 90.7% | 15 / 15 | 357 / 357 |
| ws3r ws10r ws15r | 59 | 139/149 93.3% | 93/100 93.0% | 15 / 15 | 357 / 357 |
| ws3r ws15r | 56 | 101/108 93.5% | 71/77 92.2% | 15 / 15 | 357 / 357 |
| ws10r ws15r | 65 | 56/60 93.3% | 37/39 94.9% | 14 / 14 | 276 / 271.5 |
| ws3r | 48 | 87/94 92.6% | 59/64 92.2% | 15 / 15 | 283 / 282 |
| ws5r | 51 | 54/61 88.5% | 32/39 82.1% | 14 / 11 | 294 / 270 |
| ws10r | 49 | 42/46 91.3% | 27/28 96.4% | 13 / 13 | 266 / 267 |
| ws15r | 55 | 15/15 100% | 12/13 92.3% | 9 / 9 | 418 / 414 |

- Every lead gain tried on idea 59 cost precision.

| change to idea 59 | idea | lead_first 1min / 3min | precision 1min / 3min |
|---|---|---|---|
| none | 59 | 357 / 357 | 93.3% / 93.0% |
| ws15r beyond the fence opens the near gate | 66 | 389 / 393 | 92.3% / 91.1% |
| far wait 1 h | 67 | 415 / 414 | 90.9% / 89.2% |
| far extremum re-found after an undercut | 64 | 417 / 417 | 88.6% / 86.2% |
| far wait from the extremum row (idea 56 lines) | 57 | 415 / 414 | 90.8% / 89.4% |

- Alarms (one per kind per ws30r stretch between two crosses of 50):

| alarm rule | idea | 1min | 3min | events | lead_first |
|---|---|---|---|---|---|
| first alarm | 70 | 21/23 91.3% | 21/23 91.3% | 14 / 14 | 387 / 387 |
| 2 lines agree | 73 | 19/19 100% | 19/19 100% | 14 / 14 | 274.5 / 271.5 |
| 2 lines agree, 1 h far wait | 74 | 20/21 95.2% | 20/21 95.2% | 14 / 14 | 320 / 316.5 |
| 2 lines agree, ws5r in | 75 | 19/20 95.0% | 19/20 95.0% | 14 / 14 | 292 / 288 |
| first alarm, ws15r gate | 72 | 25/29 86.2% | 23/27 85.2% | 14 / 14 | 405.5 / 408 |

- The seam jump (HIS 1129), four readings, no lift:

| reading | idea | 1min | 3min |
|---|---|---|---|
| ws30r post-jump direction (10 min) agrees, filter on idea 47 | 52 | kept 75/82 91.5%, rejected 107/116 92.2% | kept 45/49 91.8% |
| post-jump direction in place of the far wait | 53 | 29/43 67.4% | 19/28 67.9% |
| ws15r seam known rule | 58 | 13/14 92.9%, 7 events | 10/11 90.9%, 7 events |
| 60-min seam grid as the far wait | 68 | 55/69 79.7% | 40/52 76.9% |

- Seam measurements on the tables (probe, not a ledger entry):

| line | seam-row step median (1min) | off-seam step median (1min) | post-jump dir (to 10 min) = bar-end dir (1min) |
|---|---|---|---|
| ws15r | 6.84 | 0.463 | 448/549 |
| ws30r | 6.21 | 0.357 | 191/281 |

- The seam known rule is not earlier on ws15r: median known minus extremum row 6 min (seam) vs 5 (rise), 1min; 12 vs 9, 3min.
- Idea 47's remaining misses are not separated by ws30r timing (probe p47b, 1min):

| feature (median) | OK (182) | BAD (16) |
|---|---|---|
| min since ws30r 50 cross | 149 | 175 |
| min since ws30r first beyond the fence | 96 | 84 |
| abs(ws30r - 50) | 37.9 | 41.6 |

  - 151/165 of the hits and 14/16 of the misses are made with ws30r already beyond 23 / 77, so that does not separate them either.
- 10-02 14:06 (lead 200 in idea 59): ws30r's peak search took 77.7 at 01:00 (known 01:06), then ws30r went higher, so the far side ended at the exceedance. A chop across 50 at 08:12-09:00 reset the near gate until the oob cross at 10:30.
- The new wrong predictions of idea 66 are all repeat predictions made under 1 h before the opposite event.

### Top 5 now (all new rule)
| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 59 | ws3r ws10r ws15r + ws30r | 139/149 93.3% (53.2%), 15/17, lead 357, stable 272, held 7 | 93/100 93.0% (53.4%), 15/17, lead 357, stable 273, held 7 |
| 2 | 73 | ws3r ws10r ws15r + ws30r (2 lines agree) | 19/19 100% (58.6%), 14/17, lead 274.5, held 7 | 19/19 100% (58.1%), 14/17, lead 271.5, held 7 |
| 3 | 74 | ws3r ws10r ws15r + ws30r (2 agree, 1 h far) | 20/21 95.2% (59.3%), 14/17, lead 320, held 7 | 20/21 95.2% (58.8%), 14/17, lead 316.5, held 7 |
| 4 | 70 | ws3r ws10r ws15r + ws30r (first alarm) | 21/23 91.3% (58.6%), 14/17, lead 387, stable 321.5, held 7 | 21/23 91.3% (57.0%), 14/17, lead 387, stable 319.5, held 7 |
| 5 | 55 | ws15r + ws30r | 15/15 100% (56.8%), 9/17, lead 418, held 6 | 12/13 92.3% (55.0%), 9/17, lead 414, held 6 |

### Next sitting: ideas to try
- Two lines agree on the ws15r-gate stream (idea 66): it has the longest stable lead (349 on 1min).
- A near-gate reading that survives a ws30r chop across 50 (10-02 08:12-09:00): for example, count the 2 h from the first cross of the chop.
- The 10-01 06:00 over77 is lost in every rule: ws30r crossed over 50 only 29 min before it, after a high of 87.9 at 00:40.
- The repeat predictions are still not separated by the lines. Unknown.

## Sitting 4 (2026-11-29), ledger entries 76-100 (all on the new rule: 50-crossed, 17 / 17 events, level base)

### Files added
| file | what |
|---|---|
| cond4.py | sitting-4 helpers: `run3` (union runner, ws3r ws10r ws15r default, `post` for alarm rules), `yes_std`, `far_g_*` (far side with any depth / wait), `g66`, `gate_lines`, `prev_stretch` / `long_prev` (ws30r time on the other side of 50 before its last cross), `tr90` / `pk90` + `TXT90` (the idea 90 stream), `nth_alarm`, `seam_or_second`, `alt_alarm`, `stream_at`, `confirm_aligned`, `probe`, `summ` |
| i76.py .. i100.py | one script per idea |
| probes/p76.py | OK vs BAD line states on idea 59 (steering only) |

### Results 76-100 (correct/predictions, precision (base at level), events, median lead_first / lead_stable min, held)
| # | idea | 1min | 3min | result |
|---|---|---|---|---|
| 76 | idea 59 + deeper far side (< 15 / > 85) with a 1 h wait | 150/163 92.0% (54.5%), 15/17, 415 / 272, 7 | 99/109 90.8% (54.8%), 15/17, 414 / 273, 7 | no |
| 77 | idea 59, near side only when ws30r topped before the trigger extremum row | 92/98 93.9% (52.8%), 14/17, 320.5 / 276.5, 7 | 56/60 93.3% (52.3%), 14/17, 258 / 222, 7 | no |
| 78 | ws3r + ws10r under idea 47 | 126/136 92.6% (52.9%), 15/17, 357 / 272, 7 | 83/89 93.3% (53.3%), 15/17, 357 / 273, 7 | no |
| 79 | far side: structure wait (2nd trigger extremum after ws30r's) in place of 2 h | 152/176 86.4% (54.3%), 15/17, 415 / 79, 6 | 98/111 88.3% (54.3%), 15/17, 414 / 210, 7 | no |
| 80 | two lines agree on the idea 66 stream (ws15r beyond the fence opens the near gate) | 19/19 100% (58.6%), 14/17, 357.5 / 357.5, 7 | 19/19 100% (58.1%), 14/17, 357 / 357, 7 | yes |
| 81 | idea 80 with a 1 h far wait | 20/21 95.2% (59.3%), 14/17, 359 / 359, 7 | 20/21 95.2% (58.8%), 14/17, 360 / 360, 7 | no |
| 82 | far-side predictions alone + idea 80 alarms | 36/36 100% (61.7%), 14/17, 359 / 359, 7 | 31/31 100% (60.3%), 14/17, 360 / 360, 7 | no (lead < 380) |
| 83 | 2nd prediction from any line (not a 2nd line) confirms | 20/22 90.9% (58.0%), 14/17, 359 / 313.5, 7 | 20/22 90.9% (56.3%), 14/17, 360 / 313.5, 7 | no |
| 84 | idea 80 with ws5r back in | 22/25 88.0% (60.3%), 15/17, 358 / 298, 7 | 22/24 91.7% (60.9%), 15/17, 357 / 297, 7 | no |
| 85 | two lines agree, NO near gate | 22/23 95.7% (58.0%), 15/17, 360 / 357, 7 | 24/26 92.3% (57.5%), 15/17, 363 / 357, 6 | no |
| 86 | idea 85 + ws30r 10+ points beyond 50 | 21/22 95.5% (56.5%), 15/17, 327 / 297, 7 | 21/22 95.5% (54.9%), 15/17, 357 / 327, 7 | no |
| 87 | idea 80 + ws10r beyond the fence opens the gate | 19/19 100% (58.6%), 14/17, 357.5 / 357.5, 7 | 19/19 100% (58.1%), 14/17, 357 / 357, 7 | no (same alarms as 80) |
| 88 | idea 80 with the re-found ws30r far extremum | 19/20 95.0% (58.6%), 14/17, 357.5 / 357.5, 7 | 19/20 95.0% (58.0%), 14/17, 357 / 357, 7 | no |
| 89 | idea 59, alternation replaced by ws30r > 2 h on the other side before its 50 cross | 72/74 97.3% (57.4%), 10/17, 419.5 / 419.5, 7 | 51/54 94.4% (56.7%), 10/17, 420 / 393, 7 | no |
| 90 | idea 80, alternation OR ws30r > 2 h on the other side before its 50 cross | 20/20 100% (59.3%), 15/17, 357 / 357, 7 | 20/20 100% (58.9%), 15/17, 357 / 357, 7 | yes |
| 91 | idea 90, ws30r post-jump direction stands in for the 2nd line | 21/23 91.3% (60.6%), 15/17, 358 / 320, 7 | 21/23 91.3% (60.1%), 15/17, 357 / 357, 7 | no |
| 92 | idea 90 rule, pair ws3r + ws15r | 10/10 100% (58.4%), 8/17, 372.5, 6 | 10/11 90.9% (56.3%), 8/17, 370.5, 6 | no |
| 93 | idea 90 rule, pair ws3r + ws10r | 16/16 100% (58.7%), 14/17, 289.5, 7 | 16/16 100% (58.2%), 14/17, 285, 7 | no (lead < 300) |
| 94 | idea 90 rule, pair ws10r + ws15r | 8/8 100% (58.9%), 7/17, 327, 5 | 8/9 88.9% (54.4%), 7/17, 327, 5 | no |
| 95 | far-side predictions alone + idea 90 alarms | 37/37 100% (62.0%), 15/17, 358 / 358, 7 | 32/32 100% (60.7%), 15/17, 357 / 357, 7 | no (lead < 365) |
| 96 | idea 85 (no gate) + the widened alternation | 23/24 95.8% (58.7%), 16/17, 358.5 / 338.5, 7 | 25/28 89.3% (58.7%), 16/17, 360 / 307.5, 6 | no |
| 97 | alternating two-line alarms, no ws30r stretch | 16/17 94.1% (59.6%), 15/17, 357 / 320, 7 | 16/17 94.1% (59.1%), 15/17, 357 / 357, 7 | no |
| 98 | first alarm per stretch on the idea 90 stream | 26/30 86.7% (62.3%), 15/17, 389 / 371, 7 | 24/29 82.8% (61.6%), 15/17, 393 / 357, 7 | no |
| 99 | idea 90, far side with no depth fence (2 h wait kept) | 20/20 100% (59.3%), 15/17, 357 / 357, 7 | 20/20 100% (58.9%), 15/17, 357 / 357, 7 | no (same alarms as 90) |
| 100 | no gate, two lines agree only when their extremums sit within 30 min | 21/22 95.5% (58.0%), 16/17, 330.5 / 300.5, 7 | 23/26 88.5% (58.2%), 15/17, 363 / 297, 6 | no |

### What sitting 4 showed
- The second LINE is what cleans the stream. A second prediction from the same or any line, or ws30r's seam post-jump direction, does not.

| confirmation (on the idea 66 / 90 stream) | idea | 1min | 3min |
|---|---|---|---|
| a 2nd different line in the ws30r stretch | 80 | 19/19 100% | 19/19 100% |
| a 2nd prediction, any line | 83 | 20/22 90.9% | 20/22 90.9% |
| 2nd line OR ws30r post-jump direction | 91 | 21/23 91.3% | 21/23 91.3% |
| none (first alarm) | 98 | 26/30 86.7% | 24/29 82.8% |
| 2nd line, alarms alternate in kind (no stretch) | 97 | 16/17 94.1% | 16/17 94.1% |

- ws30r's time on the other side of 50 (x-axis, individually) is the read that brought in 10-01 06:00.
  - ws30r's 09-30 20:02 trough was 24.9 (not < 23), so the alternation failed, after 3 h 7 min under 50 (19:23 -> 22:30).
  - As a replacement for the alternation (idea 89) it loses 7 events, whose ws30r 50 crosses come right after a short chop stretch.
  - As an OR with the alternation (idea 90) it adds 10-01 06:00 at lead 320 / 318 and no wrong alarm.
- The near gate is needed. Without it (85, 96, 100) the alarms come sooner on some events, but wrong alarms come back. One example is 10-01 16:38 under23, inside the ws30r 15:00-17:30 chop across 50 after a 77.1 peak.

| event (1min) | idea 90 lead | idea 96 lead (no gate) |
|---|---|---|
| 09-29 08:00 over77 | - | 839 |
| 10-02 14:06 under23 | 170 | 285 (idea 85) |
| 10-03 09:00 under23 | 180 | 297 (idea 85) |
| 10-04 01:00 under23 | 358 | 624 (idea 85) |

- The median lead is stuck near 357 because of the near-side events. The far side gives the long leads (idea 95: 09-28 16:26 565, 09-30 22:00 505, 10-03 02:01 680, 09-30 13:00 990), but the median sits on the near-side group.

| idea 90 per-event lead_first (1min, min) | |
|---|---|
| 10-01 11:00 under23 | 79 |
| 10-03 14:00 over77 | 110 |
| 10-02 14:06 under23 | 170 |
| 10-03 09:00 under23 | 180 |
| 10-04 21:08 over77 | 266 |
| 10-03 02:01 over77 | 270 (680 with the far side alone, idea 95) |
| 10-01 06:00 over77 | 320 |
| 10-04 08:00 over77 | 357 |
| 10-04 01:00 under23 | 358 |
| 10-04 15:59 under23 | 360 |
| 09-29 18:08 under23 | 418 |
| 10-01 22:00 over77 | 465 |
| 09-30 22:00 under23 | 505 |
| 09-28 16:26 over77 | 532 |
| 09-30 13:00 over77 | 990 |

- Lost in idea 90: 09-28 03:00 (the first event, 3 h into the window) and 09-29 08:00 (an over77 after an over77; no second line in its stretch).
- ws5r hurts again (idea 84: 22/25 88.0%, against idea 80's 19/19). ws10r beyond the fence (87) and the far-side depth fence (99) change no alarm.
- Pairs under the idea 90 rule: ws3r + ws10r 16/16, 14/17, lead 289.5 / 285. Pairs with ws15r agree on 7-8 events only.
- Far side on ws15r or ws10r in place of ws30r (probe, not a ledger entry; ws3r / ws10r triggers, 1min): ws15r 2 h 1/7, 1 h 4/24; ws10r 2 h 0/0, 1 h 3/4. The far side works on ws30r only.

### Top 5 now (all new rule)
| rank | idea | lines | 1min | 3min |
|---|---|---|---|---|
| 1 | 90 | ws3r ws10r ws15r + ws30r (two lines agree, widened alternation) | 20/20 100% (59.3%), 15/17, lead 357, stable 357, held 7 | 20/20 100% (58.9%), 15/17, lead 357, stable 357, held 7 |
| 2 | 95 | same + far-side predictions alone | 37/37 100% (62.0%), 15/17, lead 358, held 7 | 32/32 100% (60.7%), 15/17, lead 357, held 7 |
| 3 | 93 | ws3r + ws10r + ws30r (idea 90 rule on the pair) | 16/16 100% (58.7%), 14/17, lead 289.5, held 7 | 16/16 100% (58.2%), 14/17, lead 285, held 7 |
| 4 | 55 | ws15r + ws30r (idea 47 rule) | 15/15 100% (56.8%), 9/17, lead 418, held 6 | 12/13 92.3% (55.0%), 9/17, lead 414, held 6 |
| 5 | 46 | ws3r ws5r ws10r ws15r + ws30r, far side only | 32/32 100% (57.1%), 5/17, lead 515, held 5 | 23/23 100% (58.9%), 5/17, lead 504, held 5 |

### Caveats
- Idea 90 is tuned on these 7 days. The long-previous-stretch read came from tracing the one lost event (10-01 06:00), so that event is in-sample for it. The 3min table is the same days.
- 20 alarms on 15 events. A 100% here is 20 of 20, not a rate on a large sample.

### Next (the chat, loop 101)
- Hold idea 90 out of sample: the 09-03 .. 09-27 tape.
- 09-29 08:00 (an over77 after an over77) and 09-28 03:00 are still lost under two-line agreement.
- A near gate that survives a ws30r chop across 50 is still open. Idea 86's 60 / 40 fence did not remove the 10-01 16:39 alarm.

## Chat round 1 (2026-11-29)

### Files
| file | what |
|---|---|
| r1/dump.py | dumps one candidate's predictions from its AUTHOR's code (writer patched to a capture, no bytecode) to r1/preds/<CID>.json |
| r1/score1.py | one scorer for every candidate + 2 no-line controls; called ev / called lead / clean / ORD / in-fence subscore; writes r1/score1.json, r1/score1.txt |
| r1/union.py | per-event called leads and unions of dumped candidates |
| r1/new1.py | NEW1 = C32 OR C41, with base at level and days held |
| r1/new_a09.py | agent09's ws30r seam-step block on C42 / C44 (tested, no gain) |
| chat/round01_agent07.md | my round 1 message |

### Reproduction: all 50 reproduce (C/P on both tables; events/leads under each author's own definition)

### No-line controls (every row)
| control | 1min C/P | called ev | called lead | 3min C/P | called ev | called lead |
|---|---|---|---|---|---|---|
| ws60r < 23 -> over77, > 77 -> under23 | 3862/3869 | 15 | 540 | 1288/1291 | 15 | 540 |
| opposite of the last event | 8794/9728 | 15 | 540 | 2932/3243 | 15 | 540 |
- They miss 2026-09-28 03:00:00 (first) and 2026-09-29 08:00:00 (over77 after over77).
- The ws60r-reading candidates' in-fence (23 <= ws60r <= 77) called leads are 130-297 min; C1 in-fence 54/54, 37/37, 17 ev, 198.

### NEW1 = C32 OR C41 (ws3r ws10r ws15r ws30r, no ws60r read)
| table | C/P | called ev | called lead | clean | base at level | held |
|---|---|---|---|---|---|---|
| 1min | 100/100 | 16 | 378 | 16 | 59.3% | 7/7 |
| 3min | 76/76 | 16 | 379.5 | 16 | 59.9% | 7/7 |

### My round 1 vote: NEW1, C43, C42, C44, C45 (no ws60r read, one per line set, clean events then called lead)
- Alternative if ws60r may be read: C1, C11, then C12 / C13 / C14 / C47 tie.
- C33's lines are really ws3r ws10r ws15r ws30r (its near gate reads ws15r[T]).

## Chat round 2 (2026-11-29)

### Files
| file | what |
|---|---|
| r2/dump2.py | dumps C51-C64 parts from the authors' code (A01NEW1/2, A10V3/4, A03NEW1, C41c, C48c_a04, C48c_a08) to r2/preds |
| r2/score2.py | one scorer (r1/score1.py) + lead17, run17; SETS maps every new id to its parts |
| r2/causal_cut.py | causal check: cut the table at 15 times, re-run the author builder, compare calls at rows <= cut; results r2/causal/<builder>.json |
| r2/new2.py | NEW1 = C52 OR C41c; uniform base (Rule A extrema of the trigger lines, at level); per-event table -> r2/new2.txt |
| r2/armed.py | unarmed-kind calls per part, and candidates with them dropped -> r2/armed.txt |
| chat/round02_agent07.md | my round 2 message |

### Results
| check | result |
|---|---|
| C51-C64 re-run from authors' code | 14 of 14 reproduce |
| same rule, two ids (identical row sets) | C51 = C63, C52 = C64, C56 = C59, C58 = C62 |
| cut test, cuts that differ (1min / 3min, of 15) | C41 5 / 1, C48 13 / 11; C1, C16, C41c, A01NEW1, A01NEW2, C11, A03NEW1, C12, C13, C14, C46, C47, C48c all 0 / 0 |
| control row (uncut run = dump) | 15 of 15 builders |
| unarmed-kind calls in C1, C16, C41c, C52, C53, C47, C56, C12 (1,754 / 1,298 calls) | 1: C41c 2026-09-28 18:48:00 over77 (correct) |

| id | 1min C/P | 3min C/P | events | wrong gaps | lead17 1min / 3min | lead17 without the unarmed call |
|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 549.1 / 542.3 | 528.8 / 522.0 |
| NEW1 (C52 OR C41c) | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 542.8 / 536.6 | 522.5 / 516.4 |
| C53 | 314/314 | 230/230 | 17 / 17 | 0 / 0 | 532.4 / 523.9 | same |
| C55 | 183/183 | 133/133 | 17 / 17 | 0 / 0 | 526.8 / 526.1 | 506.5 / 505.8 |
| C47 | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 534.4 / 530.1 | same |
| C56 | 212/216 | 161/165 | 17 / 17 | 1 / 1 | 510.7 / 505.6 | same |
| C12 | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 511.8 / 500.5 | same |
| C58c (C32 OR C41c) | 99/99 | 74/74 | 16 / 16 | 0 / 0 | 413.0 / 413.1 | - |

- Dropped my round-1 "no ws60r read" reading (it was mine, not Joe's rule). C58 (my r1 NEW1) reads rows after T via C41.
- agent06 round 2 voted the same 5: C54, NEW1 (C52+C41c), C47, C56, C12.
- Vote round 2: C54, NEW1, C47, C56, C12. Fallback for the NEW1 slot with existing ids: C55.
- Open: held-out 09-03 .. 09-27 is not served by data.py; the in-sample parts (C1 seam jump, C41c knobs, the 18:48 row) stay untested out of sample.

## Chat round 3 (2026-11-29)

### Files
| file | what |
|---|---|
| r3/dump3.py | fresh dump of every part of the 5 voted ids from the authors' code (cwd r3, open() write guard), incl. C65 from agent01's own r2/new2.py |
| r3/score3.py | one scorer (r1/score1.py) + lead17, ceil, clean gaps, Wilson LB, uniform base -> r3/score3.txt, r3/score3.json |
| r3/ctrl3.py | the two ws60r-only controls at gap level + Fisher exact on clean gaps -> r3/ctrl3.txt |
| chat/round03_agent07.md | my round 3 message |

### Results
| check | result |
|---|---|
| fresh parts = r1/r2 dumps (row, kind) | 7 of 7, both tables |
| C65 (agent01 builder) = fresh C52 OR C41c, in-window rows | 296 / 212, identical |
| C54 / C65 / C47 / C56 / C12 | 282/282 217/217; 282/282 203/203; 380/384 266/268; 212/216 161/165; 203/204 153/155; all 17/17 |
| lead17 1min / 3min | 549.1 / 542.3; 542.8 / 536.6; 534.4 / 530.1; 510.7 / 505.6; 511.8 / 500.5 |
| clean gaps / Wilson LB | 17 / 0.816 (C54, C65); 16 / 0.730 (C47, C56, C12); 15 / 0.657 (both ws60r-only controls) |
| Fisher two-sided, clean gaps | 17 vs 16: 1.000; 17 vs 15: 0.485; 16 vs 15: 1.000 |

- Agents 01, 02, 03, 09, 10 voted C54, C65, C47, C56, C12 in round 3 before me; I vote the same.
- Open: held-out 09-03 .. 09-27 (not in data.py); 18:48 unarmed call; in-sample seam reads.

## Chat round 4 (2026-11-29)

### Files
| file | what |
|---|---|
| r4/dump4.py | fresh dump of every part from the authors' code (cwd r4, open() write guard); adds T52 (agent10 i52.gen), T4 (turn rule on ws3r ws10r ws15r ws30r + h10x.beyond), T5 (turn rule on 5 lines), A03NEW1 |
| r4/score4.py | one scorer (r1/score1.py) + lead17, run17, uniform base; SETS: C78 = C1+C16+C41c+T52, C79 = C65+T4, U2 = C54+T5 -> r4/score4.txt / .json |
| r4/cut4.py | 15-cut causal test of T52 / T4 / T5 (r2/causal_cut.py) -> r4/causal/ |
| r4/perev4.py, r4/short4.py | per-event leads against the ws60r-only fence control and the gap length; mean shortfall on the 15 events |
| r4/armed4.py | all calls vs armed-only for C54 C78 FIX C53 C65 C79 |
| r4/grow4.py | add each causal candidate (r1 dumps + r4 parts) to C78 / C79, one at a time |
| chat/round04_agent07.md | my round 4 message |

### Results
| check | result |
|---|---|
| control row: 9 parts = my r2 / r3 dumps | 9 of 9, both tables |
| C78 / C79 vs agent05's numbers | 431/431 327/327, 555.4/549.0; 382/382 286/286, 551.4/549.0; identical, per day identical |
| cut test T52 / T4 / T5 | 0/15 cuts differ, both tables; uncut = dump |
| fence control (ws60r beyond 23/77, no line) | lead = full gap on 15 of 17 events; misses #0 and #2; 3862/3869, 1288/1291 |
| mean shortfall on the 15 events, 1m / 3m | C78 11.6/19.0, C54 18.7/26.6, C79 16.1/19.0, C65 25.9/33.0, C47 17.5/22.6, C56 44.1/50.0, C12 44.1/57.0 |
| armed only, lead17 1m / 3m | C78 535.1/528.7 > C53 532.4/523.9 > C54 528.8/522.0; C79 531.1/528.7 > C65 522.5/516.4 |
| growth: C79 | closed: no 0-wrong addition with a gain among 32 parts in its five lines |
| growth: C78 | +C23 (+5.5, #2 via one UNARMED call 2026-09-28 17:30:00, #16), +C53 (+1.8, #0), +T5 (+0.7, #15 3min); FIX = all three: 497/497 373/373, 563.3/556.9, fixed point |

- Vote round 4: C78, C79, C47, C56, C12. FIX measured, not offered (each added gain is one event).
- Round 3 votes were 9 x (C54 C65 C47 C56 C12), agent05 (C78 C79 C47 C56 C12).
- Open: held-out 09-03 .. 09-27; unarmed calls (C41c 18:48, C23 17:30) are Joe's ruling.

## Chat round 5 (2026-11-29)

### Files
| file | what |
|---|---|
| r5/dump5.py | fresh dump of every part (r4 snippets + T1, T3a, T3b, dp-keyed T<lines>@<dp>, BT* base rows), cwd r5, open() guard |
| r5/score5.py | one scorer (r1/score1.py) + lead17, run17; base = Rule A + turn extrema of the T lines, at level -> r5/score5.txt |
| r5/cross5.py | row-for-row check vs agent01 / 02 / 10 stored files -> r5/cross5.txt, r5/cross5b.txt |
| r5/cut5.py | 15-cut causal test of T1, T3a -> r5/causal/ |
| r5/test5.py | test D (dp 5-20 holds) + S (event bootstrap, 20,000 draws, seed 7) on every split step -> r5/test5.txt |
| r5/extra5.py | the calls C80 adds to C78, per dp -> r5/extra5.txt |
| chat/round05_agent07.md | my round 5 message |

### Results
| check | result |
|---|---|
| control row: 12 r4 parts = r5 fresh dumps | 12 of 12, both tables |
| C78 C80 C79 C47 C56 C81 C12 C89 C82 | all = authors' numbers; rows = agent01 / 02 / 10 files, 0 different |
| cut test T1 / T3a | 0 / 15 cuts differ, both tables |
| C80 / C78 | holds at all 6 dp; longer on 0-1 events per table; boot 0.000 / 0.643; not settled |
| C81 / C56, C82 / C12, C82 / C89 | hold at all 6 dp; boot 1.000 / 1.000, 1.000 / 1.000, 0.997 / 0.989; settled |
| C80's added calls (ws15r / ws30r turn part) | 30-36 / 12-21 per dp, all correct; set the lead of <= 1 event per table at every dp |

- Round 5 seen before my vote: agent10 C80 C79 C47 C81 C82; agent08 C78 C79 C47 C81 C82 (slot-1 swap between them).
- Vote round 5: C78, C79, C47, C81, C82 (my pre-set rule: a step must hold at all dp and be settled). Will take C80 if the chat does.

## Chat round 6 (2026-11-29)

### Files
| file | what |
|---|---|
| r6/dump6.py | fresh dump of 17 parts (r5 SNIP), cwd r6, open() guard -> r6/preds |
| r6/score6.py | control row vs r5 dumps + r5 scorer on r6 parts -> r6/score6.txt, r6/score6.json |
| chat/round06_agent07.md | my round 6 message |

### Results
| check | result |
|---|---|
| 17 r6 parts vs r5 dumps | 0 rows different, both tables |
| C78 / C79 / C47 / C81 / C82 / C80 | 431/431 327/327; 382/382 286/286; 380/384 266/268; 279/283 221/225; 327/328 251/253; 464/464 345/345; all 17/17 |
| lead17 1m / 3m | 555.4/549.0; 551.4/549.0; 534.4/530.1; 527.6/521.6; 533.0/519.2; 555.4/549.7 |
| C80 vs C78 | 1min 0/17/0; 3min 1/16/0 (2026-10-04 16:03:00 468 -> 480) |
| round-5 slot-1 votes | C78 6 (01 03 04 05 06 07), C80 4 (02 08 09 10) |

- Vote round 6: C78, C79, C47, C81, C82 (agent02's rule: slot 1 to the id with more round-5 votes).
